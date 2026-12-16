"""Connection check and sample download for every open data source in the thesis data table (K-076, docs/37).

For each source: one small sample for the test area (Caferağa, Kadıköy, ~1 km²) through its own access route
(API, S3 GeoParquet, STAC/COG, direct file). Samples go to data/samples/<id>/ (not in git); the result table goes
to reports/veri_baglantilari.csv and docs/37_veri_baglantilari.md.

    python scripts/fetch_samples.py            (all sources)
    python scripts/fetch_samples.py pvgis owid (only these)
"""

import csv
import io
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
OUT = ROOT / "data" / "samples"
CACHE = ROOT / "data" / "cache"
UA = {"User-Agent": "pedx-research/0.1 (MSc thesis, Istanbul Technical University)"}
LAT, LON = 40.9857, 29.0245
BBOX = (29.020, 40.982, 29.030, 40.990)  # west, south, east, north (Caferağa)


def http(url, data=None, method=None, headers=None, timeout=60, max_bytes=None):
    req = urllib.request.Request(url, data=data, method=method, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:  # noqa: S310
        body = r.read(max_bytes) if max_bytes else r.read()
        return r.status, dict(r.headers), body


def save(sid, name, content):
    d = OUT / sid
    d.mkdir(parents=True, exist_ok=True)
    p = d / name
    p.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return p


def ok(files, note=""):
    files = [Path(f) for f in files]
    return {"status": "ok", "bytes": sum(f.stat().st_size for f in files), "files": ";".join(str(f.relative_to(ROOT)) for f in files), "note": note}


def reach(note):
    return {"status": "erisim", "bytes": 0, "files": "", "note": note}


def get_json(sid, name, url, **kw):
    st, h, b = http(url, **kw)
    return save(sid, name, b), json.loads(b), h


# ---------------------------------------------------------------- one function per source
def overture(theme, typ, cols):
    def f(sid):
        import geopandas as gpd
        from pedx.datalake import overture as ov
        df, prov = ov.read_bbox(theme, typ, BBOX, cols, cache_dir=CACHE)
        g = gpd.GeoDataFrame(df.drop(columns=[c for c in ("bbox", "sources") if c in df]), geometry="geometry", crs="EPSG:4326")
        d = OUT / sid
        d.mkdir(parents=True, exist_ok=True)
        g.to_parquet(d / "sample.parquet", index=False)
        return ok([d / "sample.parquet"], f"{len(g)} kayıt; sürüm {prov['release']}")
    return f


def overpass(query):
    def f(sid):
        w, s, e, n = BBOX
        q = query.format(bb=f"{s},{w},{n},{e}")
        st, h, b = http("https://overpass-api.de/api/interpreter", data=urllib.parse.urlencode({"data": q}).encode(), timeout=90)
        p = save(sid, "sample.json", b)
        return ok([p], f"{len(json.loads(b).get('elements', []))} OSM öğesi")
    return f


def head(url, note=""):
    def f(sid):
        st, h, _ = http(url, method="HEAD", timeout=30)
        size = h.get("Content-Length")
        return reach(f"HTTP {st}; dosya {round(int(size) / 1e6, 1)} MB" if size else f"HTTP {st}" + (f"; {note}" if note else ""))
    return f


def ghsl(product):
    def f(sid):
        from pedx.datalake.raster import ghsl_tile_url
        st, h, _ = http(ghsl_tile_url(product, LAT, LON), method="HEAD", timeout=30)
        return reach(f"HTTP {st}; İstanbul döşemesi {round(int(h.get('Content-Length', 0)) / 1e6)} MB (tam indirme: make prepare)")
    return f


def hrsl(sid):
    from pedx.datalake.vulnerability import hrsl_h3
    H, _ = hrsl_h3(BBOX, 10, layers=("general",))
    p = save(sid, "sample_h3r10.csv", H.round(2).to_csv())
    return ok([p], f"{len(H)} H3 r10 hücresi, {round(float(H.iloc[:, 0].sum()))} kişi")


def worldpop(sid):
    url = "https://data.worldpop.org/GIS/Population/Global_2000_2020_Constrained/2020/BSGM/TUR/tur_ppp_2020_UNadj_constrained.tif"
    st, h, b = http(url, headers={"Range": "bytes=0-4095"}, timeout=60)
    p = save(sid, "header.bin", b)
    return ok([p], f"HTTP {st}; dosya başlığı okundu")


def pvgis(sid):
    url = f"https://re.jrc.ec.europa.eu/api/v5_3/PVcalc?lat={LAT}&lon={LON}&peakpower=1&loss=14&outputformat=json"
    p, j, _ = get_json(sid, "pvcalc.json", url)
    return ok([p], f"yıllık {round(j['outputs']['totals']['fixed']['E_y'])} kWh/kWp")


def unsd(sid):
    from pedx.ingest.global_data import UNDATA_TRANSACTIONS, UNDATA_URL, parse_undata_table
    st, h, b = http(UNDATA_URL.format(tr=UNDATA_TRANSACTIONS["households"], cr=792), timeout=90)
    t = parse_undata_table(b.decode("utf-8", "ignore"))
    p = save(sid, "turkiye_konut_elektrigi.csv", t.to_csv(index=False))
    return ok([p], f"Türkiye konut elektriği, {len(t)} yıl (son {int(t['year'].max())})")


def owid(sid):
    st, h, b = http("https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv", timeout=180)
    import pandas as pd
    t = pd.read_csv(io.BytesIO(b))
    tr = t[t["iso_code"] == "TUR"][["year", "population", "electricity_demand", "electricity_demand_per_capita"]].dropna(subset=["population"])
    p = save(sid, "turkiye.csv", tr.to_csv(index=False))
    return ok([p], f"tam tablo {round(len(b) / 1e6, 1)} MB; Türkiye satırları kaydedildi")


def solar_atlas(sid):
    p, j, _ = get_json(sid, "lta.json", f"https://api.globalsolaratlas.info/data/lta?loc={LAT},{LON}")
    a = j.get("annual", {}).get("data", {})
    return ok([p], f"PVOUT {round(a.get('PVOUT_csi', 0))} kWh/kWp, GHI {round(a.get('GHI', 0))} kWh/m²" if a else "yanıt alındı")


def figshare_chen(sid):
    body = json.dumps({"search_for": "global 1 km electricity consumption GDP Chen", "page_size": 5}).encode()
    p, j, _ = get_json(sid, "search.json", "https://api.figshare.com/v2/articles/search", data=body, headers={"Content-Type": "application/json"})
    return reach("figshare araması: " + " | ".join(x.get("title", "")[:60] for x in j[:2]) if j else "figshare: sonuç yok")


def hotmaps(sid):
    p, j, _ = get_json(sid, "projects.json", "https://gitlab.com/api/v4/projects?search=load_profile&per_page=30")
    names = [x["path_with_namespace"] for x in j if "hotmaps" in x.get("path_with_namespace", "").lower()]
    return reach(f"{len(names)} Hotmaps yük profili deposu: " + ", ".join(n.split("/")[-1] for n in names[:4]))


def era5(sid):
    url = (f"https://archive-api.open-meteo.com/v1/archive?latitude={LAT}&longitude={LON}"
           "&start_date=2023-07-01&end_date=2023-07-07&hourly=temperature_2m,shortwave_radiation")
    p, j, _ = get_json(sid, "hourly.json", url)
    return ok([p], f"{len(j['hourly']['time'])} saatlik kayıt")


def sentinel2(sid):
    from pedx.datalake.eo import sentinel2_indices_h3
    S, prov = sentinel2_indices_h3(BBOX, "2023-06-01", "2023-09-30", 10, max_cloud=10.0)
    p = save(sid, "ndvi_ndbi_h3r10.csv", S.round(4).to_csv())
    return ok([p], f"{len(S)} hücre; sahne {prov.get('scene', prov.get('item', ''))}"[:120])


def landsat(sid):
    from pedx.datalake.eo import landsat_lst_h3
    L, prov = landsat_lst_h3(BBOX, "2023-06-01", "2023-09-30", 10, max_cloud=20.0, max_scenes=1)
    p = save(sid, "lst_h3r10.csv", L.round(2).to_csv())
    return ok([p], f"{len(L)} hücre")


def worldcover(sid):
    from pedx.datalake.eo import worldcover_h3
    W, _ = worldcover_h3(BBOX, 10)
    p = save(sid, "landcover_h3r10.csv", W.round(4).to_csv())
    return ok([p], f"{len(W)} hücre")


def dem(sid):
    from pedx.datalake.eo import dem_h3
    D, _ = dem_h3(BBOX, 10)
    p = save(sid, "dem_h3r10.csv", D.round(2).to_csv())
    return ok([p], f"{len(D)} hücre")


def nasadem(sid):
    from pedx.datalake.eo import PC_STAC, stac_search
    items = stac_search(PC_STAC, ["nasadem"], BBOX, "2000-01-01", "2001-12-31")
    p = save(sid, "stac_items.json", json.dumps([i.get("id") for i in items]))
    return ok([p], f"{len(items)} STAC öğesi (Planetary Computer)")


def alphaearth(sid):
    p, j, _ = get_json(sid, "bucket_list.json", "https://storage.googleapis.com/storage/v1/b/alphaearth_foundations/o?maxResults=3")
    return reach(f"GCS kovası listelendi: {len(j.get('items', []))} nesne")


def wikidata(sid):
    from pedx.datalake.place_spirit import wikidata_items
    W = wikidata_items(BBOX)
    p = save(sid, "items.csv", W.to_csv(index=False))
    return ok([p], f"{len(W)} Wikidata öğesi")


def commons(sid):
    from pedx.datalake.place_spirit import commons_photos
    C, _ = commons_photos(BBOX, tile_deg=0.01)
    p = save(sid, "photos.csv", C.to_csv(index=False))
    return ok([p], f"{len(C)} coğrafi etiketli dosya")


def wikipedia(sid):
    url = f"https://en.wikipedia.org/w/api.php?action=query&list=geosearch&gscoord={LAT}|{LON}&gsradius=1000&gslimit=20&format=json"
    p, j, _ = get_json(sid, "geosearch.json", url)
    return ok([p], f"{len(j['query']['geosearch'])} madde")


def nominatim_boundary(sid):
    p, j, _ = get_json(sid, "caferaga.geojson", "https://nominatim.openstreetmap.org/lookup?osm_ids=R9441032&format=geojson&polygon_geojson=1")
    return ok([p], f"{len(j.get('features', []))} sınır poligonu")


def geofabrik(sid):
    st, h, _ = http("https://download.geofabrik.de/europe/turkey-latest.osm.pbf", method="HEAD", timeout=30)
    return reach(f"Türkiye OSM dosyası {round(int(h.get('Content-Length', 0)) / 1e6)} MB (Overpass yerine toplu indirme)")


def h3cells(sid):
    import h3
    w, s, e, n = BBOX
    cells = sorted(h3.geo_to_cells({"type": "Polygon", "coordinates": [[(w, s), (e, s), (e, n), (w, n), (w, s)]]}, 9))
    p = save(sid, "cells_r9.json", json.dumps(cells))
    return ok([p], f"{len(cells)} H3 r9 hücresi (yerel kütüphane)")


def ms_buildings(sid):
    st, h, b = http("https://minedbuildings.z5.web.core.windows.net/global-buildings/dataset-links.csv", timeout=120)
    rows = [r for r in b.decode("utf-8", "ignore").splitlines() if r.startswith("Location") or r.startswith("Turkey")]
    p = save(sid, "turkiye_links.csv", "\n".join(rows))
    return ok([p], f"Türkiye için {len(rows) - 1} parça bağlantısı")


def gba(sid):
    p, j, _ = get_json(sid, "hf_dataset.json", "https://huggingface.co/api/datasets/vitrobot/GBA.LoD1")
    lic = (j.get("cardData") or {}).get("license") or [t for t in j.get("tags", []) if t.startswith("license:")]
    return reach(f"Hugging Face: {len(j.get('siblings', []))} dosya; lisans etiketi {lic}")


def zenodo(record):
    def f(sid):
        p, j, _ = get_json(sid, "record.json", f"https://zenodo.org/api/records/{record}")
        lic = (j.get("metadata", {}).get("license") or {}).get("id")
        return reach(f"{j.get('metadata', {}).get('title', '')[:60]}; {len(j.get('files', []))} dosya; lisans {lic}")
    return f


def dryad_kummu(sid):
    p, j, _ = get_json(sid, "dataset.json", "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.dk1j0")
    return reach(f"{j.get('title', '')[:70]}; lisans {j.get('license', '')}")


def peddb(sid):
    st, h, b = http("https://peddatabase.dutpartnership.eu/wp-json/wp/v2/case-studies?per_page=3", timeout=60)
    p = save(sid, "case_studies_sample.json", b)
    return ok([p], f"toplam {h.get('X-WP-Total') or h.get('x-wp-total')} saha kaydı")


# katman, id, veri, erişim yolu, sunucu, fonksiyon (None = bilerek atlandı, nedeni not'ta)
SOURCES = [
    ("Bina", "overture_buildings", "Overture Maps buildings", "S3 GeoParquet", "overturemaps-us-west-2 (S3)", overture("buildings", "building", ["id", "height", "num_floors", "class", "subtype", "sources"]), ""),
    ("Bina", "osm_buildings", "OpenStreetMap binaları", "Overpass API", "overpass-api.de", overpass('[out:json][timeout:60];way["building"]({bb});out tags 50;'), ""),
    ("Bina", "osm_geofabrik", "OpenStreetMap ülke dosyası", "Doğrudan dosya", "download.geofabrik.de", geofabrik, ""),
    ("Bina", "ghs_built_s", "JRC GHS-BUILT-S (toplam ve konut dışı)", "Doğrudan dosya (döşeme)", "jeodpp.jrc.ec.europa.eu", ghsl("built_s_2020"), ""),
    ("Bina", "ghs_built_v", "JRC GHS-BUILT-V", "Doğrudan dosya (döşeme)", "jeodpp.jrc.ec.europa.eu", ghsl("built_v_2020"), ""),
    ("Bina", "ghs_built_h", "JRC GHS-BUILT-H", "Doğrudan dosya (döşeme)", "jeodpp.jrc.ec.europa.eu", ghsl("built_h_agbh_2018"), ""),
    ("Bina", "ms_buildings", "Microsoft Global ML Building Footprints", "Doğrudan dosya (bağlantı listesi)", "minedbuildings.z5.web.core.windows.net", ms_buildings, ""),
    ("Bina", "globalbuildingatlas", "TUM GlobalBuildingAtlas", "Hugging Face API", "huggingface.co", gba, ""),
    ("Bina", "eubucco", "EUBUCCO (AB bina stoku)", "Zenodo API", "zenodo.org", zenodo(6524781), ""),
    ("Bina", "google_open_buildings", "Google Open Buildings 2.5D", "—", "—", None, "Avrupa ve Türkiye'yi kapsamıyor (listeden çıkarıldı)"),
    ("Nüfus", "meta_hrsl", "Meta HRSL", "S3 COG", "dataforgood-fb-data.s3.amazonaws.com", hrsl, ""),
    ("Nüfus", "ghs_pop", "JRC GHS-POP", "Doğrudan dosya (döşeme)", "jeodpp.jrc.ec.europa.eu", ghsl("pop_2020"), ""),
    ("Nüfus", "worldpop", "WorldPop 2020 (constrained, BM düzeltmeli)", "Doğrudan dosya", "data.worldpop.org", worldpop, ""),
    ("Enerji", "pvgis", "EU JRC PVGIS 5.3", "REST API", "re.jrc.ec.europa.eu", pvgis, ""),
    ("Enerji", "unsd", "UNdata (konut elektriği)", "Web tablosu", "data.un.org", unsd, ""),
    ("Enerji", "owid", "Our World in Data (enerji)", "Doğrudan dosya (CSV)", "raw.githubusercontent.com", owid, ""),
    ("Enerji", "global_solar_atlas", "Global Solar Atlas", "REST API", "api.globalsolaratlas.info", solar_atlas, ""),
    ("Enerji", "chen2022", "Chen vd. (2022) elektrik tüketimi", "figshare API", "api.figshare.com", figshare_chen, ""),
    ("Enerji", "kruitwagen2021", "Kruitwagen vd. (2021) küresel FV tesis envanteri", "Zenodo API", "zenodo.org", zenodo(5005868), ""),
    ("Enerji", "hotmaps_load_profiles", "Hotmaps saatlik yük profilleri", "GitLab API", "gitlab.com", hotmaps, ""),
    ("Enerji", "joshi2021", "Joshi vd. (2021) çatı FV potansiyeli", "—", "—", None, "Açık indirme bağlantısı bulunamadı"),
    ("İklim", "era5_openmeteo", "ERA5 (Open-Meteo)", "REST API", "archive-api.open-meteo.com", era5, ""),
    ("Uydu", "sentinel2", "Sentinel-2 L2A", "STAC + COG", "earth-search.aws.element84.com", sentinel2, ""),
    ("Uydu", "landsat", "Landsat 8/9 C2 L2", "STAC + COG", "planetarycomputer.microsoft.com", landsat, ""),
    ("Uydu", "worldcover", "ESA WorldCover 2021", "S3 COG", "esa-worldcover.s3.eu-central-1.amazonaws.com", worldcover, ""),
    ("Uydu", "copernicus_dem", "Copernicus DEM GLO-30", "S3 COG", "copernicus-dem-30m.s3.amazonaws.com", dem, ""),
    ("Uydu", "nasadem", "NASADEM", "STAC (Planetary Computer)", "planetarycomputer.microsoft.com", nasadem, ""),
    ("Uydu", "alphaearth", "Google AlphaEarth Satellite Embedding", "GCS kovası", "storage.googleapis.com", alphaearth, ""),
    ("İşlev", "overture_places", "Overture places", "S3 GeoParquet", "overturemaps-us-west-2 (S3)", overture("places", "place", ["id", "names", "categories", "confidence"]), ""),
    ("İşlev", "osm_poi", "OpenStreetMap POI", "Overpass API", "overpass-api.de", overpass('[out:json][timeout:60];node["amenity"]({bb});out 50;'), ""),
    ("İşlev", "overture_land_use", "Overture land_use", "S3 GeoParquet", "overturemaps-us-west-2 (S3)", overture("base", "land_use", ["id", "subtype", "class"]), ""),
    ("İşlev", "overture_infrastructure", "Overture infrastructure", "S3 GeoParquet", "overturemaps-us-west-2 (S3)", overture("base", "infrastructure", ["id", "subtype", "class"]), ""),
    ("İşlev", "wikidata", "Wikidata", "SPARQL", "query.wikidata.org", wikidata, ""),
    ("İşlev", "wikimedia_commons", "Wikimedia Commons", "REST API", "commons.wikimedia.org", commons, ""),
    ("İşlev", "wikipedia", "Wikipedia", "REST API", "en.wikipedia.org", wikipedia, ""),
    ("Ulaşım", "overture_transportation", "Overture transportation", "S3 GeoParquet", "overturemaps-us-west-2 (S3)", overture("transportation", "segment", ["id", "subtype", "class"]), ""),
    ("Ulaşım", "osm_roads", "OpenStreetMap yol ağı", "Overpass API", "overpass-api.de", overpass('[out:json][timeout:60];way["highway"]({bb});out tags 50;'), ""),
    ("Ulaşım", "mobilitydatabase_gtfs", "MobilityDatabase (GTFS)", "REST API (hesap anahtarı)", "api.mobilitydatabase.org", None, "Ücretsiz hesap anahtarı gerekiyor; bağlantı kurulmadı"),
    ("Sınır", "osm_admin", "OSM idari sınırlar (Nominatim)", "REST API", "nominatim.openstreetmap.org", nominatim_boundary, ""),
    ("Sınır", "overture_divisions", "Overture divisions", "S3 GeoParquet", "overturemaps-us-west-2 (S3)", overture("divisions", "division_area", ["id", "subtype", "names"]), ""),
    ("Sınır", "h3", "Uber H3", "Yerel kütüphane", "—", h3cells, ""),
    ("Sınır", "ghs_ucdb_fua_smod", "GHS Urban Centre, FUA, SMOD", "Doğrudan dosya", "jeodpp.jrc.ec.europa.eu", head("https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/"), ""),
    ("Risk", "kummu2018", "Kummu vd. (2018) GSYH ve İGE", "Dryad API", "datadryad.org", dryad_kummu, ""),
    ("Risk", "glofas_flood", "JRC GloFAS/CEMS taşkın tehlikesi", "Doğrudan dosya", "jeodpp.jrc.ec.europa.eu", head("https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/CEMS-GLOFAS/flood_hazard/"), ""),
    ("Risk", "gem_seismic", "GEM Global Seismic Hazard Map", "—", "globalquakemodel.org", None, "Yalnız ticari olmayan kullanım (CC BY-NC-SA); ağ izni eklenmedi"),
    ("Risk", "gdelt", "GDELT", "—", "data.gdeltproject.org", None, "Tez çekirdeği dışında; ağ izni eklenmedi"),
    ("Referans", "ped_database", "PED veri tabanı", "WordPress REST API", "peddatabase.dutpartnership.eu", peddb, ""),
    ("Referans", "ped_booklet", "JPI UE PED Booklet 2020", "Doğrudan dosya (PDF)", "jpi-urbaneurope.eu", head("https://jpi-urbaneurope.eu/wp-content/uploads/2020/06/PED-Booklet-Update-Feb-2020_2.pdf"), ""),
    ("Referans", "annex83", "IEA EBC Annex 83 raporları", "Web sayfası", "annex83.iea-ebc.org", head("https://annex83.iea-ebc.org/publications"), ""),
]


def main(only=None):
    rows = []
    for layer, sid, name, route, host, fn, why in SOURCES:
        if only and sid not in only:
            continue
        t = time.time()
        if fn is None:
            r = {"status": "atlandi", "bytes": 0, "files": "", "note": why}
        else:
            try:
                r = fn(sid)
            except Exception as exc:  # noqa: BLE001  (recorded as a failed connection, never replaced by invented data)
                r = {"status": "basarisiz", "bytes": 0, "files": "", "note": f"{type(exc).__name__}: {exc}"[:160]}
        r.update(katman=layer, id=sid, veri=name, erisim=route, sunucu=host, sure_s=round(time.time() - t, 1))
        rows.append(r)
        print(f"{r['status']:10s} {sid:26s} {r['sure_s']:6.1f}s  {r['note'][:110]}", flush=True)
    cols = ["katman", "id", "veri", "erisim", "sunucu", "status", "bytes", "sure_s", "note", "files"]
    out = ROOT / "reports" / "veri_baglantilari.csv"
    if only and out.exists():  # partial run: update the rows that were re-run
        old = {r["id"]: r for r in csv.DictReader(out.open(encoding="utf-8"))}
        old.update({r["id"]: r for r in rows})
        rows = [old[s[1]] for s in SOURCES if s[1] in old]
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    from collections import Counter
    print(Counter(r["status"] for r in rows))


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
