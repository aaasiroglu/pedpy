"""pedx.hexgrid — one grid, many layers (K-075, docs/35).

The simplest possible structure for processing open data hexagon by hexagon:

  Step 1  area → H3 cells (resolution 9 ≈ 10.5 ha, the unit Sony CSL's Opportunity Atlas also uses)
  Step 2  every data source is ONE layer function: context → value(s) per cell, with its unit, source and licence
  Step 3  all layers are joined into ONE table: one row per cell, one column per quantity
  Step 4  derived quantities (rooftop PV, residential demand, energy balance) are computed from that table

A layer that fails is reported in the provenance and left empty; nothing is filled with invented values.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence

import numpy as np
import pandas as pd

from .params import PARAMS

CACHE = Path(__file__).resolve().parents[2] / "data" / "cache"


@dataclass(frozen=True)
class Layer:
    key: str
    columns: Dict[str, str]  # column → unit
    source: str
    licence: str
    fn: Callable[[dict], pd.DataFrame]
    extensive: bool = True  # counts and sums: an empty cell is 0; shares and means: an empty cell is unknown


# ---------------------------------------------------------------- Step 2: one function per data source
def _population(ctx: dict) -> pd.DataFrame:
    from .datalake.raster import fetch_ghsl_tile, zonal_h3
    w, s, e, n = ctx["bbox"]
    (ctx["cache"] / "ghsl").mkdir(parents=True, exist_ok=True)
    tiles = sorted({fetch_ghsl_tile("pop_2020", la, lo, ctx["cache"] / "ghsl") for la in (s, n) for lo in (w, e)})
    P = pd.concat([zonal_h3(t, (s, w, n, e), ctx["res"], "sum", name="nufus") for t in tiles]).groupby(level=0).sum()
    return P.to_frame()


def _population_hrsl(ctx: dict) -> pd.DataFrame:
    from .datalake.vulnerability import hrsl_h3
    H, _ = hrsl_h3(ctx["bbox"], ctx["res"], layers=("general",))
    return H[["vul_pop_hrsl"]].rename(columns={"vul_pop_hrsl": "nufus"})


def _buildings(ctx: dict) -> pd.DataFrame:
    from .datalake import overture as ov
    df, _ = ov.read_bbox("buildings", "building", ctx["bbox"], ["id", "height", "num_floors", "sources"], cache_dir=ctx["cache"])
    B = ov.building_features(df, ctx["cells"], ctx["res"])
    return B.rename(columns={"ov_bld_n": "bina_sayisi", "ov_bld_footprint_m2": "bina_taban_m2"})[["bina_sayisi", "bina_taban_m2"]]


def _non_residential(ctx: dict) -> pd.DataFrame:
    from .datalake.raster import fetch_ghsl_tile, zonal_h3
    w, s, e, n = ctx["bbox"]
    la, lo = ctx["lat"], ctx["lon"]
    tot = zonal_h3(fetch_ghsl_tile("built_s_2020", la, lo, ctx["cache"] / "ghsl"), (s, w, n, e), ctx["res"], "sum", name="t")
    nres = zonal_h3(fetch_ghsl_tile("built_s_nres_2020", la, lo, ctx["cache"] / "ghsl"), (s, w, n, e), ctx["res"], "sum", name="n")
    return (nres.reindex(tot.index).fillna(0) / tot.where(tot > 0)).rename("konut_disi_pay").to_frame()


def _land_cover(ctx: dict) -> pd.DataFrame:
    from .datalake.eo import worldcover_h3
    W, _ = worldcover_h3(ctx["bbox"], ctx["res"])
    return W.rename(columns={"env_wc_green_share": "yesil_pay", "env_wc_built_share": "yapili_pay",
                             "env_wc_water_share": "su_pay"})[["yesil_pay", "yapili_pay", "su_pay"]]


def _terrain(ctx: dict) -> pd.DataFrame:
    from .datalake.eo import dem_h3
    D, _ = dem_h3(ctx["bbox"], ctx["res"])
    return D.rename(columns={"env_elev_m": "yukseklik_m", "env_slope_deg": "egim_derece"})[["yukseklik_m", "egim_derece"]]


LAYERS: List[Layer] = [
    Layer("nufus", {"nufus": "kişi"}, "JRC GHS-POP R2023A, 2020, 3″", "CC BY 4.0", _population),
    Layer("nufus_hrsl", {"nufus": "kişi"}, "Meta HRSL (genel nüfus), 1″", "CC BY 4.0", _population_hrsl),
    Layer("bina", {"bina_sayisi": "adet", "bina_taban_m2": "m²"}, "Overture Maps buildings", "ODbL 1.0", _buildings),
    Layer("konut_disi", {"konut_disi_pay": "0–1"}, "JRC GHS-BUILT-S (toplam ve konut dışı) 2020", "CC BY 4.0", _non_residential, extensive=False),
    Layer("arazi", {"yesil_pay": "0–1", "yapili_pay": "0–1", "su_pay": "0–1"}, "ESA WorldCover 2021", "CC BY 4.0", _land_cover, extensive=False),
    Layer("topografya", {"yukseklik_m": "m", "egim_derece": "°"}, "Copernicus DEM GLO-30", "Copernicus DEM lisansı", _terrain, extensive=False),
]
DEFAULT = ("nufus", "bina", "konut_disi", "arazi", "topografya")  # one population source at a time
DERIVED = {"fv_kwh": "kWh/yıl", "talep_kwh": "kWh/yıl", "denge": "üretim ÷ talep"}


# ---------------------------------------------------------------- Step 1: area → cells
def cells_of(boundary, res: int) -> List[str]:
    """H3 cells whose centre lies inside the boundary (a shapely Polygon/MultiPolygon in lon/lat)."""
    import h3
    import shapely

    return sorted(h3.geo_to_cells(shapely.geometry.mapping(boundary), res))


def _bbox_of(cells: Sequence[str], pad_deg: float = 0.003):
    import h3
    pts = np.array([p for c in cells for p in h3.cell_to_boundary(c)])
    return (float(pts[:, 1].min() - pad_deg), float(pts[:, 0].min() - pad_deg),
            float(pts[:, 1].max() + pad_deg), float(pts[:, 0].max() + pad_deg))


# ---------------------------------------------------------------- Step 3 and 4: one table, then derived quantities
def build(boundary, res: int = 9, layers: Optional[Sequence[str]] = None, cache: Path = CACHE):
    """Return (table, provenance). table: index = H3 cell, columns = layer quantities + derived energy columns."""
    from .service import country_of, pv_yield, residential_kwh_per_capita

    cells = cells_of(boundary, res)
    c = boundary.representative_point()
    ctx = {"cells": cells, "res": res, "bbox": _bbox_of(cells), "lat": c.y, "lon": c.x, "cache": Path(cache)}
    T = pd.DataFrame(index=pd.Index(cells, name="h3"))
    prov: Dict[str, dict] = {"grid": {"h3_resolution": res, "cells": len(cells),
                                      "cell_area_ha": round(float(np.mean([__import__("h3").cell_area(x, "m^2") for x in cells[:50]])) / 1e4, 2)}}
    for L in LAYERS:
        if L.key not in (layers or DEFAULT):
            continue
        try:
            D = L.fn(ctx).reindex(T.index)
            for col in L.columns:
                T[col] = D[col].fillna(0.0) if L.extensive else D[col]
            prov[L.key] = {"source": L.source, "licence": L.licence, "units": L.columns, "ok": True}
        except Exception as exc:  # noqa: BLE001  (reported; the columns stay absent rather than invented)
            prov[L.key] = {"source": L.source, "licence": L.licence, "ok": False, "error": f"{type(exc).__name__}: {exc}"[:300]}
    # Step 4: energy balance, from the same formulas the validation uses (K-041)
    try:
        country = country_of(ctx["lat"], ctx["lon"], ctx["cache"])
        d = residential_kwh_per_capita(country, ctx["cache"])
        y = pv_yield(ctx["lat"], ctx["lon"], ctx["cache"])
        u, eta = PARAMS["roof_utilization"]["value"], PARAMS["module_efficiency"]["value"]
        if "bina_taban_m2" in T:
            T["fv_kwh"] = T["bina_taban_m2"] * u * eta * y["kwh_per_kwp"]
        if "nufus" in T:
            T["talep_kwh"] = T["nufus"] * d["kwh_per_capita"]
        if {"fv_kwh", "talep_kwh"} <= set(T):
            T["denge"] = T["fv_kwh"] / T["talep_kwh"].where(T["talep_kwh"] > 0)
        prov["enerji"] = {"country": country.get("name"), "pv_kwh_per_kwp": round(y["kwh_per_kwp"], 1),
                          "demand_kwh_per_capita": round(d["kwh_per_capita"], 1), "demand_basis": d.get("basis"),
                          "roof_utilization": u, "module_efficiency": eta, "units": DERIVED, "ok": True}
    except Exception as exc:  # noqa: BLE001
        prov["enerji"] = {"ok": False, "error": f"{type(exc).__name__}: {exc}"[:300]}
    return T, prov


def summary(T: pd.DataFrame) -> Dict[str, float]:
    """A few figures for the whole area (population-weighted where it matters)."""
    out = {"cells": int(len(T))}
    if "nufus" in T:
        out["nufus"] = round(float(T["nufus"].sum()))
    if {"fv_kwh", "talep_kwh"} <= set(T):
        out["toplam_denge"] = round(float(T["fv_kwh"].sum() / T["talep_kwh"].sum()), 3) if T["talep_kwh"].sum() > 0 else math.nan
        inhabited = T[T["nufus"] > 0]
        out["dengede_yasayan_nufus_payi"] = round(float(inhabited.loc[inhabited["denge"] >= 1, "nufus"].sum() / inhabited["nufus"].sum()), 3)
        out["denge_1_ustu_hucre"] = int((T["denge"] >= 1).sum())
    return out
