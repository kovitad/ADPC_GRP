"""Prepare isolated, explicitly unreviewed Kok research inputs; never execute TRITON.

Requires GDAL Python bindings and NumPy. No application/database imports or credentials.
Run with the Homebrew GDAL Python on this Mac; see docs/kok-river-pilot-preparation.md.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import urllib.parse
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

BBOX = (99.75, 19.85, 99.95, 20.0)
CRS = 32647
CELL_SIZE_M = 30
CANDIDATES = (430500146, 430483763, 430480691)
DEM_URL = (
    "https://copernicus-dem-30m.s3.amazonaws.com/"
    "Copernicus_DSM_COG_10_N19_00_E099_00_DEM/"
    "Copernicus_DSM_COG_10_N19_00_E099_00_DEM.tif"
)
DEM_NORTH_URL = DEM_URL.replace("N19_00", "N20_00")
LAND_URL = (
    "https://esa-worldcover.s3.eu-central-1.amazonaws.com/"
    "v200/2021/map/ESA_WorldCover_10m_2021_v200_N18E099_Map.tif"
)
BLOCKERS = (
    "hydraulic_domain_unreviewed",
    "main_stem_and_tributary_boundary_mapping_unreviewed",
    "terrain_channel_structures_and_vertical_datum_unreviewed",
    "roughness_values_not_approved",
    "event_inflow_hydrographs_not_approved",
    "initial_and_downstream_conditions_missing",
    "independent_observations_missing",
    "scientific_acceptance_criteria_missing",
    "real_domain_compute_benchmark_missing",
)


def snapped_bounds(bounds: tuple[float, float, float, float], cell: int) -> list[int]:
    """Expand projected bounds to an exact metre-grid multiple, never shrink coverage."""
    if cell <= 0 or not all(math.isfinite(v) for v in bounds):
        raise ValueError("Finite bounds and a positive cell size are required")
    xmin, ymin, xmax, ymax = bounds
    if xmin >= xmax or ymin >= ymax:
        raise ValueError("Bounds must have positive extent")
    return [
        math.floor(xmin / cell) * cell,
        math.floor(ymin / cell) * cell,
        math.ceil(xmax / cell) * cell,
        math.ceil(ymax / cell) * cell,
    ]


def validate_stats(data: dict[str, Any], reach: int) -> dict[str, Any]:
    """Check response identity, timestamps, missingness and quantiles, not forecast skill."""
    if data.get("metadata", {}).get("river_id") != reach:
        raise ValueError("Unexpected reach identity")
    if data.get("metadata", {}).get("units", {}).get("short") not in ("cms", "m3/s"):
        raise ValueError("Unsupported discharge units")
    keys = ("datetime", "flow_25p", "flow_med", "flow_75p")
    arrays = [data.get(k) for k in keys]
    if not all(isinstance(a, list) and a for a in arrays):
        raise ValueError("Missing forecast arrays")
    if len({len(a) for a in arrays}) != 1:
        raise ValueError("Forecast array lengths differ")
    times = [datetime.fromisoformat(t.replace("Z", "+00:00")) for t in arrays[0]]
    if any(t.utcoffset() is None for t in times):
        raise ValueError("Forecast times require a timezone")
    if any(a >= b for a, b in zip(times, times[1:], strict=False)):
        raise ValueError("Forecast times must be unique and ordered")
    complete = 0
    for values in zip(*arrays[1:], strict=True):
        if any(v in ("", None) for v in values):
            continue
        if not all(
            isinstance(v, (int, float)) and not isinstance(v, bool)
            and math.isfinite(v) and v >= 0 for v in values
        ) or not values[0] <= values[1] <= values[2]:
            raise ValueError("Invalid forecast quantiles")
        complete += 1
    if not complete:
        raise ValueError("No complete forecast statistics")
    return {"timestamp_positions": len(times), "complete_statistics": complete}


def write_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")


def fetch(url: str, path: Path) -> Any:
    request = urllib.request.Request(url, headers={"User-Agent": "GRP-Kok-research/1.0"})
    with urllib.request.urlopen(request, timeout=45) as response:
        raw = response.read(2_000_001)
    if len(raw) > 2_000_000:
        raise ValueError("Research metadata exceeds the two MB response limit")
    data = json.loads(raw)
    if isinstance(data, dict) and data.get("error"):
        raise ValueError("Upstream returned an error")
    path.write_bytes(raw)
    return data


def prepare(output: Path) -> dict[str, Any]:
    # Refuse to overwrite even an incomplete previous run; each bundle gets its own directory.
    output.mkdir(parents=True, exist_ok=False)
    import numpy as np
    from osgeo import gdal, osr

    gdal.UseExceptions()
    gdal.SetConfigOption("GDAL_HTTP_TIMEOUT", "30")
    gdal.SetConfigOption("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
    gdal.SetConfigOption("CPL_VSIL_CURL_ALLOWED_EXTENSIONS", ".tif")
    write_json(output / "state.json", {"status": "preparing", "simulation_allowed": False})
    wgs = osr.SpatialReference()
    wgs.ImportFromEPSG(4326)
    wgs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    target = osr.SpatialReference()
    target.ImportFromEPSG(CRS)
    target.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    project = osr.CoordinateTransformation(wgs, target)
    xmin, ymin, xmax, ymax = BBOX
    # Densify all edges rather than treating a transformed geographic box as a rectangle.
    edge_points = []
    for i in range(21):
        x = xmin + (xmax - xmin) * i / 20
        y = ymin + (ymax - ymin) * i / 20
        edge_points.extend([(x, ymin), (x, ymax), (xmin, y), (xmax, y)])
    points = [project.TransformPoint(x, y) for x, y in edge_points]
    bounds = snapped_bounds((min(p[0] for p in points), min(p[1] for p in points),
                             max(p[0] for p in points), max(p[1] for p in points)), CELL_SIZE_M)
    raster_info = {}
    for name, urls, algorithm, dtype, nodata in (
        ("terrain_candidate", [DEM_URL, DEM_NORTH_URL], "bilinear", gdal.GDT_Float32, -9999),
        ("landcover_classes", [LAND_URL], "near", gdal.GDT_Byte, 0),
    ):
        ds = gdal.Warp(
            str(output / f"{name}.tif"), ["/vsicurl/" + url for url in urls],
            dstSRS=f"EPSG:{CRS}", outputBounds=bounds, xRes=CELL_SIZE_M,
            yRes=CELL_SIZE_M, resampleAlg=algorithm, outputType=dtype,
            dstNodata=nodata, creationOptions=["TILED=YES", "COMPRESS=DEFLATE"],
            warpMemoryLimit=64,
        )
        band = ds.GetRasterBand(1)
        values = band.ReadAsArray()
        valid = (band.GetMaskBand().ReadAsArray() > 0) & np.isfinite(values)
        if not valid.all():
            raise ValueError(f"{name}: missing/nonfinite cells; do not silently fill terrain")
        raster_info[name] = {
            "source_urls": urls, "size": [ds.RasterXSize, ds.RasterYSize],
            "transform": list(ds.GetGeoTransform()), "valid_cells": int(valid.sum()),
            "min": float(values[valid].min()), "max": float(values[valid].max()),
            "resampling": algorithm,
        }
        if name == "terrain_candidate":
            asc = gdal.Translate(str(output / "terrain_candidate.asc"), ds, format="AAIGrid")
            asc.FlushCache()
            del asc
        else:
            classes = sorted(int(c) for c in np.unique(values[valid]))
            lines = ["worldcover_class,manning_n,reviewer,rationale"]
            lines.extend(f"{c},,," for c in classes)
            (output / "roughness_review.csv").write_text("\n".join(lines) + "\n")
        ds = None
    if (raster_info["terrain_candidate"]["transform"]
            != raster_info["landcover_classes"]["transform"]):
        raise ValueError("Output raster grids differ")
    sources = []
    for reach in CANDIDATES:
        url = f"https://geoglows.ecmwf.int/api/v2/forecaststats/{reach}?format=json"
        data = fetch(url, output / f"forecast_candidate_{reach}.json")
        sources.append({"url": url, "review_status": "unreviewed",
                        "validation": validate_stats(data, reach)})
    url = ("https://geoglows.ecmwf.int/api/v2/retrospective/430500146"
           "?format=json&start_date=20240901&end_date=20240930")
    history = fetch(url, output / "historical_simulated_daily_candidate_430500146.json")
    history_values = history.get("430500146", [])
    if (history.get("metadata", {}).get("river_id") != 430500146
            or len(history_values) != 30 or len(history.get("datetime", [])) != 30
            or not all(isinstance(v, (int, float)) and math.isfinite(v) and v >= 0
                       for v in history_values)):
        raise ValueError("Unexpected historical discharge response")
    sources.append({"url": url, "role": "simulated_history_not_observations"})
    base = ("https://livefeeds3.arcgis.com/arcgis/rest/services/GEOGLOWS/"
            "GlobalWaterModel_Medium/MapServer/0/query?")
    url = base + urllib.parse.urlencode({
        "f": "json", "where": "comid IN (430500146,430483763,430480691)",
        "outFields": "comid,upstreamarea,streamorder,vpu", "returnGeometry": "true",
        "outSR": "4326",
    })
    lines = fetch(url, output / "candidate_model_lines.json")
    features = lines.get("features", [])
    if ({f.get("attributes", {}).get("comid") for f in features} != set(CANDIDATES)
            or not all(f.get("geometry", {}).get("paths") for f in features)):
        raise ValueError("Incomplete model reach geometry")
    sources.append({"url": url, "review_status": "unreviewed_geometry"})
    (output / "README.md").write_text(
        "# Kok / Chiang Rai research input candidates\n\n"
        "Not an approved hydraulic domain, flood forecast, or TRITON-ready case.\n"
        "No model has run. No inflow, roughness or boundary values are approved.\n"
        "The ASCII terrain is a format conversion, not hydraulic conditioning.\n"
        "Land cover is categorical, NOT a Manning raster. Fill the review CSV only\n"
        "with scientific approval; missing values deliberately block simulation.\n"
        "GEOGLOWS candidates are not confirmed Kok reaches. Daily simulated history\n"
        "is not independent validation or necessarily adequate event forcing.\n\n"
        "Attribution: Copernicus DEM (Copernicus DEM licence), ESA WorldCover 2021\n"
        "v200 (CC BY 4.0), GEOGLOWS v2 (CC BY 4.0). Visualization-service terms\n"
        "and all source versions must be reviewed before production reuse.\n"
        "See docs/kok-river-pilot-preparation.md for review gates and commands.\n"
    )
    manifest = {
        "schema": "grp-kok-research-inputs/1", "prepared_at_utc": datetime.now(UTC).isoformat(),
        "status": "research_inputs_prepared_not_model_ready", "simulation_allowed": False,
        "bbox_wgs84": list(BBOX), "domain_review": "unreviewed_city_sample_not_basin",
        "horizontal_crs": f"EPSG:{CRS}", "cell_size_m": CELL_SIZE_M,
        "projected_bounds": bounds, "blockers": list(BLOCKERS),
        "terrain_vertical_reference": "source_EGM2008_local_datum_compatibility_unreviewed",
        "rasters": raster_info, "sources": sources,
        "files": {p.name: {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                            "bytes": p.stat().st_size}
                  for p in sorted(output.iterdir()) if p.is_file() and p.name != "state.json"},
    }
    write_json(output / "manifest.json", manifest)
    write_json(output / "state.json", {"status": manifest["status"], "simulation_allowed": False})
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    existed = args.output_dir.exists()
    try:
        manifest = prepare(args.output_dir)
    except Exception as error:
        if not existed and args.output_dir.is_dir():
            write_json(args.output_dir / "state.json", {
                "status": "preparation_failed", "simulation_allowed": False,
                "error": str(error),
            })
        raise
    print(json.dumps({"output": str(args.output_dir), "status": manifest["status"],
                      "simulation_allowed": False}, indent=2))


if __name__ == "__main__":
    main()
