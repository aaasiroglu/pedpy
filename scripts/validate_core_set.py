"""Energy-balance case–control on the core validation set (K-073).

Same protocol as scripts/validate_ped_sites.py (K-041, docs/17) — only the set of sites changes:
* cases    — data/inventory/ped_sites.csv, selection == 'dogrulama_cekirdek' (docs/33), at the inventory coordinates
* grid     — 16 × 16 km window, H3 r10; HRSL population, Overture building footprints, PVGIS yield, UNSD/OWID
             residential electricity per capita (the same functions as pedx.citygrid; other layers not needed)
* sites    — k = 2 discs (19 cells ≈ 0.28 km²) around the site cell and around control cells
* controls — 30 per site, centre cell inhabited (HRSL ≥ 20) and built (footprint > 0), ≥ 1.5 km from the site;
             one generator with seed 20261108, sites in site_id order
* metric   — percentile of the case balance among its controls; mean = stratified AUC; sign test;
             95 % bootstrap interval over sites; density-matched sensitivity (controls within ×/÷ 2 of the case density)

    python scripts/validate_core_set.py [selection] [--pop hrsl|ghspop|worldpop]   (defaults: dogrulama_cekirdek, hrsl)

Population sources (K-074): hrsl = Meta HRSL 1″ (gaps, e.g. Estonia); ghspop = JRC GHS-POP R2023A E2020 3″ (global,
CC BY 4.0); worldpop = WorldPop 2020 constrained, UN-adjusted, 100 m (the product Sony CSL uses; Bondarenko et al.).
The population column keeps the name vul_pop_hrsl so that the shared disc/control functions are unchanged.
"""

import json
import math
import sys
from pathlib import Path

import h3
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_ped_sites import SEED, percentile, sample_controls, sign_p  # noqa: E402

from pedx.citygrid import _cells_of, city_bbox, disc_features  # noqa: E402
from pedx.datalake import overture as ov  # noqa: E402
from pedx.datalake.raster import fetch_ghsl_tile, zonal_h3  # noqa: E402
from pedx.datalake.vulnerability import hrsl_h3  # noqa: E402
from pedx.params import PARAMS  # noqa: E402
from pedx.service import country_of, pv_yield, residential_kwh_per_capita  # noqa: E402

CACHE = ROOT / "data" / "cache"
VAL = ROOT / "data" / "validation"


WORLDPOP = "https://data.worldpop.org/GIS/Population/Global_2000_2020_Constrained/2020/{sub}/{iso}/{iso_l}_ppp_2020_UNadj_constrained.tif"


def population_h3(pop, bbox, res, lat, lon):
    """People per H3 cell from the chosen source, as a frame with one column 'vul_pop_hrsl'."""
    w, s, e, n = bbox
    if pop == "hrsl":
        H, prov = hrsl_h3(bbox, res, layers=("general",))
        return H[["vul_pop_hrsl"]], {"source": "Meta HRSL (general), 1 arc-second", **(prov or {})}
    if pop == "ghspop":
        (CACHE / "ghsl").mkdir(parents=True, exist_ok=True)
        tiles = sorted({fetch_ghsl_tile("pop_2020", la, lo, CACHE / "ghsl") for la in (s, n) for lo in (w, e)})
        P = pd.concat([zonal_h3(t, (s, w, n, e), res, "sum", name="vul_pop_hrsl") for t in tiles]).groupby(level=0).sum()
        return P.to_frame(), {"source": "JRC GHS-POP R2023A E2020, 3 arc-second", "tiles": [t.name for t in tiles]}
    if pop == "worldpop":
        import rasterio
        from rasterio.windows import from_bounds
        from pedx.spatial.h3grid import assign_cells
        iso = country_of(lat, lon, CACHE)["iso3"]
        last = None
        for sub in ("BSGM", "maxar_v1"):
            url = WORLDPOP.format(sub=sub, iso=iso, iso_l=iso.lower())
            try:
                with rasterio.Env(GDAL_HTTP_TIMEOUT=120, GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR"):
                    with rasterio.open("/vsicurl/" + url) as src:
                        win = from_bounds(w, s, e, n, transform=src.transform).round_offsets().round_lengths()
                        a = src.read(1, window=win).astype(float)
                        tr, nod = src.window_transform(win), src.nodata
                break
            except Exception as exc:  # noqa: BLE001
                last = exc
        else:
            raise RuntimeError(f"WorldPop not reachable for {iso}: {last}")
        ok = np.isfinite(a) & (a > 0) & ((a != nod) if nod is not None else True)
        r, c = np.nonzero(ok)
        cells = assign_cells(tr.f + (r + 0.5) * tr.e, tr.c + (c + 0.5) * tr.a, res)
        P = pd.Series(a[r, c], index=cells).groupby(level=0).sum().rename("vul_pop_hrsl")
        return P.to_frame(), {"source": "WorldPop 2020 constrained UN-adjusted 100 m", "url": url}
    raise ValueError(pop)


def energy_grid(key, lat, lon, half_km=8.0, res=10, pop="hrsl"):
    out = CACHE / "citygrid" / (f"energy_{key}_r{res}.csv" if pop == "hrsl" else f"energy_{pop}_{key}_r{res}.csv")
    meta = out.with_suffix(".json")
    if out.exists() and meta.exists():
        return pd.read_csv(out, index_col=0), json.loads(meta.read_text())
    bbox = city_bbox(lat, lon, half_km)
    H, p_h = population_h3(pop, bbox, res, lat, lon)
    df, p_b = ov.read_bbox("buildings", "building", bbox, ["id", "height", "num_floors", "sources"], cache_dir=CACHE)
    B = ov.building_features(df, sorted(set(H.index) | set(_cells_of(df, res))), res)
    F = H.join(B, how="outer")
    for c in ("vul_pop_hrsl", "ov_bld_n", "ov_bld_footprint_m2"):
        F[c] = F[c].fillna(0.0)
    c = country_of(lat, lon, CACHE)
    d = residential_kwh_per_capita(c, CACHE)
    y = pv_yield(lat, lon, CACHE)
    u, eta = PARAMS["roof_utilization"]["value"], PARAMS["module_efficiency"]["value"]
    F["energy_demand_res_kwh"] = F["vul_pop_hrsl"] * d["kwh_per_capita"]
    F["energy_pv_kwh"] = F["ov_bld_footprint_m2"] * u * eta * y["kwh_per_kwp"]
    F.index.name = "cell"
    prov = {"key": key, "lat": lat, "lon": lon, "bbox": bbox, "population": p_h, "country": c, "demand": d, "pv_yield": y,
            "overture": p_b, "roof_utilization": u, "module_efficiency": eta}
    out.parent.mkdir(parents=True, exist_ok=True)
    F.round(5).to_csv(out)
    meta.write_text(json.dumps(prov, default=str, indent=1))
    return F, prov


def boot(v, n=10000, seed=0):
    v = np.asarray([x for x in v if np.isfinite(x)])
    b = np.random.default_rng(seed).choice(v, (n, len(v))).mean(axis=1)
    return [round(float(np.quantile(b, 0.025)), 3), round(float(np.quantile(b, 0.975)), 3)]


def main(selection="dogrulama_cekirdek", n=30, pop="hrsl"):
    S = pd.read_csv(ROOT / "data" / "inventory" / "ped_sites.csv")
    S = S[S.selection == selection].sort_values("site_id")
    rng = np.random.default_rng(SEED)
    rows, res = [], []
    for s in S.itertuples():
        F, prov = energy_grid(s.site_id, s.lat, s.lon, pop=pop)
        site_cell = h3.latlng_to_cell(s.lat, s.lon, 10)
        case = disc_features(F, site_cell)
        ctl_cells = sample_controls(F, site_cell, n, rng)
        ctl = pd.DataFrame([disc_features(F, c) for c in ctl_cells])
        for r, role, cell in [(case, "case", site_cell)] + [(r, "control", c) for r, c in zip(ctl.to_dict("records"), ctl_cells)]:
            rows.append({"site_id": s.site_id, "role": role, "centre": cell, **{k: r.get(k) for k in
                         ("vul_pop_hrsl", "ov_bld_footprint_m2", "energy_pv_kwh", "energy_demand_res_kwh", "energy_balance", "pop_density_per_ha")}})
        d = case["pop_density_per_ha"]
        m = ctl[(ctl.pop_density_per_ha >= d / 2) & (ctl.pop_density_per_ha <= d * 2)] if len(ctl) else ctl
        res.append({"site_id": s.site_id, "name": s.name, "country": s.country, "structure": s.structure, "in_old16": bool(s.in_core16),
                    "case_balance": case["energy_balance"], "case_population": case["vul_pop_hrsl"], "case_density_per_ha": d,
                    "controls_n": len(ctl), "controls_median_balance": float(ctl.energy_balance.median()) if len(ctl) else np.nan,
                    "percentile": percentile(case["energy_balance"], ctl.energy_balance) if len(ctl) else np.nan,
                    "controls_matched_n": len(m),
                    "percentile_matched": percentile(case["energy_balance"], m.energy_balance) if len(m) >= 5 else np.nan,
                    "pv_kwh_per_kwp": prov["pv_yield"]["kwh_per_kwp"], "demand_kwh_per_capita": prov["demand"]["kwh_per_capita"]})
        r = res[-1]
        print(f"{s.site_id:12s} {s.name[:40]:40s} balance {r['case_balance']:.2f} vs median {r['controls_median_balance']:.2f} "
              f"pct {r['percentile']:.2f} controls {r['controls_n']}", flush=True)
    R = pd.DataFrame(res)
    tag = ("core" if selection == "dogrulama_cekirdek" else selection) + ("" if pop == "hrsl" else f"_{pop}")
    pd.DataFrame(rows).to_csv(VAL / f"{tag}_case_control.csv", index=False)
    R.to_csv(VAL / f"{tag}_validation.csv", index=False)
    old = pd.read_csv(VAL / "ped_validation.csv")
    summ = {"selection": selection, "population_source": pop, "n_sites": int(R.percentile.notna().sum()), "n_controls_per_site": n, "seed": SEED,
            "sites_above_median": int((R.percentile > 0.5).sum()), "auc": round(float(R.percentile.mean()), 3), "auc_ci95": boot(R.percentile),
            "sign_test_p_one_sided": sign_p(R.percentile),
            "auc_density_matched": round(float(R.percentile_matched.mean()), 3), "n_density_matched": int(R.percentile_matched.notna().sum()),
            "auc_density_matched_ci95": boot(R.percentile_matched),
            "by_structure": R.groupby("structure").percentile.agg(["mean", "count"]).round(3).to_dict("index"),
            "sites_with_few_controls": R.loc[R.controls_n < 20, "site_id"].tolist(),
            "previous_16": {"auc": round(float(old.percentile.mean()), 3), "sites_above_median": int((old.percentile > 0.5).sum()),
                            "auc_density_matched": round(float(old.percentile_matched.mean()), 3)},
            "parameters": {"roof_utilization": PARAMS["roof_utilization"]["value"], "module_efficiency": PARAMS["module_efficiency"]["value"],
                           "disc_k": 2, "h3_resolution": 10, "window_km": 16, "control_min_hrsl": 20, "control_min_distance_km": 1.5}}
    (VAL / f"{tag}_validation_summary.json").write_text(json.dumps(summ, indent=1, ensure_ascii=False, default=str))
    print(json.dumps(summ, indent=1, ensure_ascii=False, default=str))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pop = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--pop=")), None) or \
        (sys.argv[sys.argv.index("--pop") + 1] if "--pop" in sys.argv else "hrsl")
    args = [a for a in args if a != pop]
    main(*(args[:1] or ["dogrulama_cekirdek"]), pop=pop)
