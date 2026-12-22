"""Reference boundaries for the 23 core validation sites (K-077, docs/38).

Step 1, by hand (table CHOICES): for each site, the open-data polygon that best represents it, found by name in
OpenStreetMap (Nominatim search) or in Overture Maps land use and divisions (both derived from OSM), with the reason.
Step 2, automatic: each polygon is checked against the inventory record (data/inventory/ped_sites.csv):

    name_match    the polygon carries the project or district name (set by hand in CHOICES)
    point_inside  the inventory point lies inside the polygon or within 100 m
    area_match    the polygon area is 0.5-2 x the declared area (only when an area is declared)

Classes: A = every available check passes (the polygon is the site); B = at least half pass (approximate site
boundary); C = a larger unit that contains the site (context only, not the PED); none = no open polygon, the
boundary has to be digitised from project documents.

    python scripts/build_ped_boundaries.py

Outputs: data/inventory/ped_boundaries.geojson and .csv (manifest: inventory/ped_boundaries), reports/ped_sinirlari.png
"""

import json
import math
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pedx.datalake import overture as ov  # noqa: E402
from pedx.store import manifest, schema  # noqa: E402

UA = "pedx-research/0.1 (MSc thesis, Istanbul Technical University)"
CACHE = ROOT / "data" / "cache"
INV = ROOT / "data" / "inventory"
NEAR_M = 100  # a point this close to the polygon counts as inside (digitising and geocoding error)
AREA_OK = (0.5, 2.0)  # polygon / declared area
SUSPECT_M = 1000  # an inventory point this far from its site polygon is flagged
PART_MAX_M = 2000  # parts of a multipart element farther than this from the point belong elsewhere (e.g. other campuses)

# kind: osm = one OSM element (Nominatim lookup, Overture land use if Nominatim does not index it)
#       osm_name = union of Overture land-use polygons whose name contains `name`
#       division = Overture division area with this name that contains the point
CHOICES = {
    "PEDDB-2653": {"kind": "osm_name", "name": "Reininghaus", "exclude": ("straße",), "role": "site", "name_match": True,
                   "note": "OSM'de adı 'Reininghaus' geçen parsellerin birleşimi (Quartier 1-18, park, okul); sokaklar dahil değil. "
                           "'Reininghausstraße' adlı anaokulu sokak adı olduğu için hariç."},
    "PEDDB-3031": {"kind": None, "note": "Proje alanını gösteren OSM nesnesi yok; 22 ha'lık mevcut mahalle proje belgesinden çizilmeli."},
    "PEDDB-2031": {"kind": "osm", "id": "W972283013", "role": "site", "name_match": True, "note": "Lippulaiva AVM ve konut bloğu (shop=mall)."},
    "PEDDB-2038": {"kind": "osm", "id": "W36813140", "role": "site", "name_match": True,
                   "note": "Sello AVM poligonu; beyan edilen 5,3 ha'lık bloğun bir bölümü."},
    "PEDDB-2562": {"kind": "osm", "id": "R18675231", "role": "context", "name_match": True,
                   "note": "Kaukovainio semt sınırı; 6 ha'lık PED bunun küçük bir parçası, yeri belgeyle belirlenmeli."},
    "PEDDB-3003": {"kind": "osm", "id": "W1348306734", "role": "site", "name_match": True,
                   "note": "ZAC de la Fleuriaye 2 (OSM yazımı 'Fleuriaye', kayıtta 'Fleuraye west')."},
    "PEDDB-1881": {"kind": "osm", "id": "W29288829", "role": "site", "name_match": True,
                   "note": "Leipziger Baumwollspinnerei yerleşkesi (landuse=commercial)."},
    "PEDDB-3044": {"kind": "division", "name": "San Giuseppe - Santa Chiara", "role": "context", "name_match": True,
                   "note": "Mahalle sınırı; 3,5 ha'lık Santa Chiara Open Lab bunun içinde, yeri belgeyle belirlenmeli."},
    "PEDDB-2932": {"kind": "osm", "id": "W26446097", "role": "site", "name_match": True,
                   "note": "Buiksloterham (landuse=industrial). PED-DB noktası Amsterdam merkezinde (Waterlooplein), mahallenin 2,2 km güneyinde."},
    "PEDDB-3008": {"kind": None, "note": "PED-DB kaynağı Fornebu'daki Oksenøya senter projesini (okul, spor salonu, yerel merkez) gösteriyor; "
                                         "OSM'de bunlar yalnız nokta (saha noktasına 63 m), proje alanı poligonu yok."},
    "PEDDB-3014": {"kind": None, "note": "Ydalir için OSM'de yalnız yer noktası var; 43 ha'lık plan alanı imar planından çizilmeli."},
    "PEDDB-3024": {"kind": None, "note": "Furuset için OSM'de yalnız yer noktası var; 87 ha'lık proje alanı belgeden çizilmeli."},
    "BKL-20": {"kind": "osm", "id": "R8466817", "role": "context", "name_match": False,
               "note": "Brattøra adası; saha noktası bunun içinde. +CityxChange blok sınırı belgeyle belirlenmeli."},
    "PEDDB-3028": {"kind": "osm", "id": "R7739053", "role": "context", "name_match": True,
                   "note": "NTNU'nun Bilgi Ekseni üzerindeki kampüsleri (Gløshaugen, Kalvskinnet); beyan edilen 13,6 ha bunların bir bölümü."},
    "PEDDB-3020": {"kind": None, "coord_suspect": True,
                   "note": "Nokta adsız tarım arazisinde; araştırma kampüsü (ELI-NP, IFIN-HH) 6 km kuzeyde. Koordinat şüpheli; "
                           "plan alanı belgeyle doğrulanmalı."},
    "PEDDB-3039": {"kind": "osm", "id": "W45074246", "role": "site", "name_match": False,
                   "note": "Adsız konut alanı (landuse=residential); saha noktasını içeriyor, alanı beyanla aynı."},
    "BKL-06": {"kind": "osm", "id": "R14020387", "role": "site", "name_match": True, "note": "Zorrotzaurre adası (place=islet)."},
    "PEDDB-2459": {"kind": "osm", "id": "R4055459", "role": "site", "name_match": True,
                   "note": "Brunnshög idari alt bölgesi; beyan edilen 150 ha bunun bir bölümü olabilir."},
    "PEDDB-2064": {"kind": "osm", "id": "W87876665", "role": "site", "name_match": True,
                   "note": "Ilokkaanpuisto konut alanı (landuse=residential)."},
    "PEDDB-2620": {"kind": "osm", "id": "W742624155", "role": "site", "name_match": True,
                   "note": "Universitetet i Innlandet, Evenstad kampüsü (amenity=university)."},
    "PEDDB-2299": {"kind": "osm", "id": "R23083600", "role": "context", "name_match": False,
                   "note": "Évora tarihi merkezi; 6,1 ha'lık PED bunun içinde, yeri belgeyle belirlenmeli."},
    "PEDDB-2098": {"kind": "division", "name": "Paddepoel-Noord", "role": "context", "name_match": False,
                   "note": "Paddepoel-Noord mahallesi; 6,2 ha'lık PED bunun içinde, yeri belgeyle belirlenmeli."},
    "PEDDB-2105": {"kind": "osm", "id": "R10121489", "role": "context", "name_match": False,
                   "note": "Europapark mahallesi; 4,5 ha'lık PED bunun içinde, yeri belgeyle belirlenmeli."},
}


def nominatim_lookup(osm_id):
    """Polygon and tag of one OSM element, or (None, None) if Nominatim does not index it (e.g. unnamed land use)."""
    from shapely.geometry import shape

    f = CACHE / "nominatim" / f"lookup_{osm_id}.json"
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        time.sleep(1.1)  # Nominatim usage policy: at most one request per second
        url = "https://nominatim.openstreetmap.org/lookup?" + urllib.parse.urlencode(
            {"osm_ids": osm_id, "format": "geojson", "polygon_geojson": 1})
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
            f.write_bytes(r.read())
    for ft in json.loads(f.read_text()).get("features", []):
        g = shape(ft["geometry"])
        if g.geom_type in ("Polygon", "MultiPolygon"):
            return g, f"{ft['properties'].get('category')}={ft['properties'].get('type')}"
    return None, None


def overture(theme, typ, lat, lon, d=0.03):
    cols = ["names", "sources", "class", "subtype"]
    df, prov = ov.read_bbox(theme, typ, (lon - 2 * d, lat - d, lon + 2 * d, lat + d), cols, cache_dir=CACHE)
    df["name"] = df["names"].map(lambda x: x.get("primary") if isinstance(x, dict) else None)
    df["rec"] = df["sources"].map(lambda s: str(s[0].get("record_id")).split("@")[0] if s is not None and len(s) else None)
    poly = df.geometry.map(lambda g: g is not None and g.geom_type in ("Polygon", "MultiPolygon"))
    return df[poly], prov["release"]


def polygon_for(site, c):
    """(geometry, source, source_id, osm_tag) for one CHOICES entry."""
    import shapely
    from shapely.geometry import Point

    if c["kind"] == "osm":
        g, tag = nominatim_lookup(c["id"])
        if g is not None:
            return g, "OpenStreetMap (Nominatim)", c["id"], tag
        df, rel = overture("base", "land_use", site.lat, site.lon)
        hit = df[df.rec == c["id"].lower()]
        if hit.empty:
            raise RuntimeError(f"{c['id']} found neither in Nominatim nor in Overture land use")
        x = hit.iloc[0]
        return shapely.union_all(hit.geometry.tolist()), f"OpenStreetMap via Overture land_use {rel}", c["id"], f"{x['subtype']}={x['class']}"
    if c["kind"] == "osm_name":
        df, rel = overture("base", "land_use", site.lat, site.lon, d=0.012)
        nm = df["name"].fillna("")
        hit = df[nm.str.contains(c["name"]) & ~nm.map(lambda s: any(e in s for e in c.get("exclude", ())))]
        return (shapely.union_all(hit.geometry.tolist()), f"OpenStreetMap via Overture land_use {rel} (union)",
                ";".join(sorted(hit.rec.str.upper())), f"{len(hit)} parcels")
    if c["kind"] == "division":
        df, rel = overture("divisions", "division_area", site.lat, site.lon)
        hit = df[(df["name"] == c["name"]) & df.geometry.map(lambda g: g.contains(Point(site.lon, site.lat)))]
        if hit.empty:
            raise RuntimeError(f"division '{c['name']}' containing the site not found")
        x = hit.iloc[0]
        return x.geometry, f"OpenStreetMap via Overture divisions {rel}", str(x["rec"]).upper(), f"division={x['subtype']}"
    raise ValueError(c["kind"])


def measure(g, lat, lon):
    """Polygon area (ha) and point-to-polygon distance (m) in a local equidistant projection."""
    import numpy as np
    import shapely
    from pyproj import Geod, Transformer
    from shapely.geometry import Point

    area = abs(Geod(ellps="WGS84").geometry_area_perimeter(g)[0]) / 1e4
    tr = Transformer.from_crs("EPSG:4326", f"+proj=aeqd +lat_0={lat} +lon_0={lon} +units=m", always_xy=True)
    local = shapely.transform(g, lambda xy: np.column_stack(tr.transform(xy[:, 0], xy[:, 1])))
    return area, local.distance(Point(0, 0))


def near_parts(g, lat, lon):
    """Drop the parts of a multipart polygon that lie more than PART_MAX_M from the site point."""
    import shapely

    parts = list(getattr(g, "geoms", [g]))
    keep = [q for q in parts if measure(q, lat, lon)[1] <= PART_MAX_M]
    return (shapely.union_all(keep) if keep else g), len(parts) - len(keep)


def classify(c, ratio, dist, declared):
    checks = {"name_match": bool(c["name_match"]), "point_inside": bool(dist <= NEAR_M)}
    if not math.isnan(declared):
        checks["area_match"] = bool(AREA_OK[0] <= ratio <= AREA_OK[1])
    passed = sum(checks.values())
    if c["role"] == "context":
        return "C", checks
    return ("A" if passed == len(checks) else "B" if passed * 2 >= len(checks) else "C"), checks


def draw(G, S, out):
    import matplotlib.pyplot as plt

    colours = {"A": "#1a7f37", "B": "#d97706", "C": "#2563eb"}
    n = len(G)
    fig, axes = plt.subplots(5, 5, figsize=(20, 21))
    for ax, (_, r) in zip(axes.flat, G.iterrows()):
        site = S.loc[r.site_id]
        g = r.geometry
        if g is not None and not g.is_empty:
            w, s, e, n_ = g.bounds
            w, s, e, n_ = min(w, site.lon), min(s, site.lat), max(e, site.lon), max(n_, site.lat)
        else:
            w = e = site.lon
            s = n_ = site.lat
        pad = max(0.004, 0.15 * max(e - w, n_ - s))
        bbox = (w - pad, s - pad / 2, e + pad, n_ + pad / 2)
        try:
            b, _ = ov.read_bbox("buildings", "building", bbox, ["id"], cache_dir=CACHE)
            for geom in b.geometry:
                if geom is not None and geom.geom_type in ("Polygon", "MultiPolygon"):
                    for p in getattr(geom, "geoms", [geom]):
                        ax.fill(*p.exterior.xy, color="#c8c8c8", lw=0)
        except Exception as exc:  # noqa: BLE001  (background only)
            print("  buildings", r.site_id, exc)
        if g is not None and not g.is_empty:
            for p in getattr(g, "geoms", [g]):
                ax.fill(*p.exterior.xy, color=colours[r.boundary_class], alpha=0.18, lw=0)
                ax.plot(*p.exterior.xy, color=colours[r.boundary_class], lw=1.8)
        ax.plot(site.lon, site.lat, "o", color="#dc2626", ms=6, mec="white", mew=1)
        ax.set_xlim(bbox[0], bbox[2])
        ax.set_ylim(bbox[1], bbox[3])
        ax.set_aspect(1 / max(0.2, math.cos(math.radians(site.lat))))
        ax.set_xticks([])
        ax.set_yticks([])
        area = f"{r.polygon_ha:.1f} ha" if r.polygon_ha == r.polygon_ha else "—"
        decl = f"{r.declared_ha:g} ha" if r.declared_ha == r.declared_ha else "yok"
        cls = {"A": "A: saha", "B": "B: yaklaşık saha", "C": "C: bağlam", "none": "sınır yok"}[r.boundary_class]
        ax.set_title(f"{site['name'][:38]}\n{cls}  |  poligon {area}, beyan {decl}", fontsize=9.5,
                     color=colours.get(r.boundary_class, "#555555"))
        if r.coord_suspect:
            ax.text(0.02, 0.03, "koordinat şüpheli", transform=ax.transAxes, color="#dc2626", fontsize=8.5)
    for ax in list(axes.flat)[n:]:
        ax.axis("off")
    fig.suptitle("Çekirdek doğrulama kümesi: açık veriden saha sınırları (kırmızı nokta: envanter koordinatı; gri: Overture binaları)",
                 fontsize=13, y=0.995)
    fig.tight_layout()
    fig.savefig(out, dpi=110)
    plt.close(fig)


def main(map_=True):
    import geopandas as gpd
    import pandas as pd

    S = pd.read_csv(INV / "ped_sites.csv").set_index("site_id")
    core = S[S.selection == "dogrulama_cekirdek"].sort_values(["country", "name"])
    assert set(core.index) == set(CHOICES), set(core.index) ^ set(CHOICES)
    rows, geoms = [], []
    for sid, site in core.iterrows():
        c = CHOICES[sid]
        rec = {"site_id": sid, "name": site["name"], "declared_ha": site.area_ha, "note": c["note"],
               "coord_suspect": bool(c.get("coord_suspect", False))}
        g = None
        if c["kind"] is None:
            rec["boundary_class"] = "none"
        else:
            g, src, src_id, tag = polygon_for(site, c)
            g = g.buffer(0) if not g.is_valid else g
            g, dropped = near_parts(g, site.lat, site.lon)
            area, dist = measure(g, site.lat, site.lon)
            ratio = area / site.area_ha if not math.isnan(site.area_ha) else float("nan")
            cls, checks = classify(c, ratio, dist, site.area_ha)
            rec.update(boundary_class=cls, role=c["role"], source=src, source_id=src_id, osm_tag=tag, polygon_ha=round(area, 2),
                       area_ratio=round(ratio, 2), point_distance_m=round(dist), **checks)
            rec["coord_suspect"] = rec["coord_suspect"] or (c["role"] == "site" and dist > SUSPECT_M)
            if dropped:
                rec["note"] += f" OSM nesnesinin {PART_MAX_M / 1000:g} km'den uzak {dropped} parçası çıkarıldı."
        print(f"{sid:12s} {site['name'][:34]:34s} {rec['boundary_class']:5s} {rec.get('polygon_ha', float('nan')):8.1f} ha "
              f"(beyan {site.area_ha}) uzaklık {rec.get('point_distance_m', '-')} m")
        rows.append(rec)
        geoms.append(g)
    cols = [c.name for c in schema.PED_BOUNDARIES.cols]
    T = pd.DataFrame(rows).reindex(columns=cols)
    for b in ("name_match", "point_inside", "area_match"):
        T[b] = T[b].map(lambda v: v if isinstance(v, bool) else None).astype(object)
    G = gpd.GeoDataFrame(T, geometry=geoms, crs="EPSG:4326")
    problems = schema.validate(T, "ped_boundaries")
    f_csv, f_geo = INV / "ped_boundaries.csv", INV / "ped_boundaries.geojson"
    T.to_csv(f_csv, index=False, encoding="utf-8")
    G[G.geometry.notna()].to_file(f_geo, driver="GeoJSON")
    stats = {"by_class": T.boundary_class.value_counts().to_dict(), "coord_suspect": T.loc[T.coord_suspect, "site_id"].tolist()}
    manifest.register("inventory/ped_boundaries", f_csv, "ped_boundaries", schema.PED_BOUNDARIES.version, len(T), inputs=[
        {"source": "openstreetmap_nominatim", "detail": "lookup by OSM id, polygon_geojson", "licence": "ODbL 1.0"},
        {"source": "overture_maps", "detail": f"base/land_use and divisions/division_area, release {ov.resolve_release()}", "licence": "ODbL 1.0"},
        {"source": "inventory/ped_sites", "file": "data/inventory/ped_sites.csv"}],
        params={"near_m": NEAR_M, "area_ok": list(AREA_OK), "suspect_m": SUSPECT_M, "part_max_m": PART_MAX_M, "geometry_file": str(f_geo.relative_to(ROOT))},
        stats=stats)
    print(stats, "schema:", problems or "ok")
    if map_:
        draw(G, S, ROOT / "reports" / "ped_sinirlari.png")


if __name__ == "__main__":
    main(map_="--no-map" not in sys.argv)
