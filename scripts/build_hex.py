"""Build the hexagon table of one study area: one row per H3 cell, one column per layer (K-075, docs/35).

    python scripts/build_hex.py kadikoy [--res 9] [--layers nufus_hrsl,bina,arazi,topografya]   (areas: data/areas.json)

Writes data/lake/<area>/hex_r<res>.parquet (+ .csv and provenance .json), registers it in data/manifest.json and
draws reports/hex_<area>_r<res>.png (population, roof area, energy balance).
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from build_area import boundary  # noqa: E402

from pedx import hexgrid  # noqa: E402
from pedx.store import manifest, schema  # noqa: E402


def draw(T, area, res, out):
    import geopandas as gpd
    import h3
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from shapely.geometry import Polygon

    g = gpd.GeoDataFrame(T.reset_index(), geometry=[Polygon([(lo, la) for la, lo in h3.cell_to_boundary(c)]) for c in T.index], crs="EPSG:4326")
    panels = [("nufus", "Nüfus (kişi / hücre)", "Blues", None), ("bina_taban_m2", "Bina tabanı (m² / hücre)", "Greys", None),
              ("denge", "Enerji dengesi (çatı FV ÷ konut talebi)", "RdYlGn", (0, 2))]
    panels = [p for p in panels if p[0] in g]
    fig, axes = plt.subplots(1, len(panels), figsize=(5.2 * len(panels), 5.6))
    for ax, (col, title, cmap, lim) in zip(axes if len(panels) > 1 else [axes], panels):
        kw = {"vmin": lim[0], "vmax": lim[1]} if lim else {}
        g.plot(column=col, cmap=cmap, ax=ax, legend=True, edgecolor="white", linewidth=0.2,
               missing_kwds={"color": "#dddddd"}, legend_kwds={"shrink": 0.6}, **kw)
        ax.set_title(title, fontsize=10)
        ax.set_axis_off()
    fig.suptitle(f"{area} · H3 r{res} · {len(g)} hücre", fontsize=11)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)


def main(area, res=9, layers=None):
    cfg = json.loads((ROOT / "data" / "areas.json").read_text())[area]
    out = ROOT / "data" / "lake" / area
    out.mkdir(parents=True, exist_ok=True)
    bnd = boundary(area, cfg, out)
    T, prov = hexgrid.build(bnd, res, layers=layers)
    probs = schema.validate(T.reset_index(), "hex")
    f = out / f"hex_r{res}.parquet"
    T.reset_index().to_parquet(f, index=False)
    T.round(4).to_csv(out / f"hex_r{res}.csv")
    stats = hexgrid.summary(T)
    prov["summary"] = stats
    (out / f"hex_r{res}.json").write_text(json.dumps(prov, ensure_ascii=False, indent=1, default=str))
    manifest.register(f"lake/{area}/hex_r{res}", f, "hex", schema.HEX.version, len(T),
                      inputs=[{"source": v.get("source", k), "licence": v.get("licence")} for k, v in prov.items() if isinstance(v, dict) and "source" in v],
                      params={"h3_resolution": res, **{k: v for k, v in prov.get("enerji", {}).items() if k in ("roof_utilization", "module_efficiency")}},
                      stats={**stats, "problems": probs, "failed_layers": [k for k, v in prov.items() if isinstance(v, dict) and v.get("ok") is False]})
    (ROOT / "reports").mkdir(exist_ok=True)
    draw(T, cfg["name"], res, ROOT / "reports" / f"hex_{area}_r{res}.png")
    print(area, len(T), "cells; schema", probs or "ok")
    print({k: (v.get("ok"), v.get("error", "")[:120]) for k, v in prov.items() if isinstance(v, dict) and "ok" in v})
    print(stats)


if __name__ == "__main__":
    res = int(sys.argv[sys.argv.index("--res") + 1]) if "--res" in sys.argv else 9
    layers = sys.argv[sys.argv.index("--layers") + 1].split(",") if "--layers" in sys.argv else None
    main(sys.argv[1], res, layers)
