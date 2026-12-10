"""Create a deliberately uncalibrated Kok-area research scenario, never an operational forecast.

Requires GDAL/NumPy; only generates local inputs. Solver execution remains a separate bounded step.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import UTC, datetime
from pathlib import Path

IMAGE = ("grnydawn/triton-mpich@sha256:"
         "41da4e26052cf5d4f8a08805a5f147b08988bd5b4286b82d2ac8b140a44ebe67")
SOURCE_COMMIT = "8d32d83f2f8f421633c8d0b4e0ae7979ef89e9d1"


def research_hydrograph(raw: dict, hours: int = 6) -> list[tuple[float, float]]:
    if raw["metadata"]["river_id"] != 430480691:
        raise ValueError("Unexpected candidate reach")
    if raw["metadata"].get("units", {}).get("short") != "cms":
        raise ValueError("Expected discharge in cubic metres per second")
    start = datetime.fromisoformat(raw["metadata"]["start_date"])
    if start.utcoffset() is None or hours <= 0:
        raise ValueError("An aware start time and positive duration are required")
    values = []
    for time, flow in zip(raw["datetime"], raw["flow_med"], strict=True):
        valid = datetime.fromisoformat(time)
        hour = (valid - start).total_seconds() / 3600
        if 0 <= hour <= hours + 3 and isinstance(flow, (int, float)):
            if isinstance(flow, bool) or not math.isfinite(flow) or flow < 0:
                raise ValueError("Invalid flow")
            values.append((hour, float(flow)))
    if not values or values[0][0] != 0 or values[-1][0] <= hours:
        raise ValueError("Forcing must bracket the whole scenario plus endpoint lookahead")
    if any(a[0] >= b[0] for a, b in zip(values, values[1:], strict=False)):
        raise ValueError("Forcing times are not increasing")
    return values


def prepare(
    bundle: Path, output: Path, manning: float, acknowledged: bool, factor: int = 4,
) -> None:
    if not acknowledged:
        raise ValueError("Explicit acknowledgement of unvalidated research is required")
    if factor not in (1, 2, 4):
        raise ValueError("Coarsening factor must be 1, 2 or 4")
    if not math.isfinite(manning) or not .01 <= manning <= .2:
        raise ValueError("Research Manning n must be finite and between .01 and .2")
    import numpy as np
    from osgeo import gdal, osr

    gdal.UseExceptions()
    manifest = json.loads((bundle / "manifest.json").read_text())
    for name in ["terrain_candidate.tif", "candidate_model_lines.json",
                 "forecast_candidate_430480691.json"]:
        expected = manifest["files"][name]["sha256"]
        if hashlib.sha256((bundle / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Source hash mismatch: {name}")
    raw = json.loads((bundle / "forecast_candidate_430480691.json").read_text())
    hydrograph = research_hydrograph(raw)
    output.mkdir(parents=True, exist_ok=False)
    inputs = output / "input"
    inputs.mkdir()
    (output / "output").mkdir()
    source = gdal.Open(str(bundle / "terrain_candidate.tif"))
    # All resolutions use the same cropped physical extent for comparison.
    fine_cols, fine_rows = source.RasterXSize // 4 * 4, source.RasterYSize // 4 * 4
    cols, rows = fine_cols // factor, fine_rows // factor
    cell_size = 30 * factor
    dem = gdal.Translate(str(inputs / "terrain.tif"), source, format="GTiff",
                         srcWin=[0, 0, fine_cols, fine_rows], width=cols, height=rows,
                         resampleAlg="average", outputType=gdal.GDT_Float32)
    band = dem.GetRasterBand(1)
    values = band.ReadAsArray()
    if not np.isfinite(values).all() or not (band.GetMaskBand().ReadAsArray() > 0).all():
        raise ValueError("Do not invent or fill missing terrain")
    asc = gdal.Translate(str(inputs / "terrain.asc"), dem, format="AAIGrid")
    asc.FlushCache()
    del asc
    gt = dem.GetGeoTransform()
    assert gt[1] == -gt[5] == cell_size
    wgs = osr.SpatialReference()
    wgs.ImportFromEPSG(4326)
    wgs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    target = dem.GetSpatialRef()
    target.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    project = osr.CoordinateTransformation(wgs, target)
    reverse = osr.CoordinateTransformation(target, wgs)
    lines = json.loads((bundle / "candidate_model_lines.json").read_text())
    line = next(f for f in lines["features"] if f["attributes"]["comid"] == 430480691)
    candidates = []
    for path in line["geometry"]["paths"]:
        for lon, lat in path:
            x, y, _ = project.TransformPoint(lon, lat)
            col, row = int((x - gt[0]) / gt[1]), int((gt[3] - y) / gt[1])
            if 1 <= col < cols - 1 and 1 <= row < rows - 1:
                candidates.append((x, y, row, col))
    if not candidates:
        raise ValueError("No candidate reach vertices inside the test grid")
    # Geometric placement only, NOT proof of flow direction or a reviewed upstream boundary.
    _, _, row, col = min(candidates)
    x, y = gdal.ApplyGeoTransform(gt, col + .5, row + .5)
    lon, lat, _ = reverse.TransformPoint(x, y)
    (inputs / "inflow.src").write_text(f"{x:.6f},{y:.6f}\n")
    (inputs / "inflow.hyg").write_text("\n".join(f"{h:.6f},{q:.6f}" for h, q in hydrograph)
                                      + "\n")
    observation_cells = [(row, col), (row, min(col + 600 // cell_size, cols - 2)),
                         (row, min(col + 1800 // cell_size, cols - 2))]
    (inputs / "observations.obs").write_text("\n".join(
        f"{gt[0] + (c + .5) * cell_size:.6f},{gt[3] - (r + .5) * cell_size:.6f}"
        for r, c in observation_cells) + "\n")
    config = {
        "dem_filename": '"/research/terrain.asc"', "input_format": "ASC",
        "input_option": "SEQ", "output_format": "ASC", "output_option": "SEQ",
        "outfile_pattern": '"%s/%s/%s_%02d_%02d"',
        "num_sources": 1, "hydrograph_filename": '"/research/inflow.hyg"',
        "src_loc_file": '"/research/inflow.src"', "n_infile": '""', "const_mann": manning,
        "num_runoffs": 0, "runoff_filename": '""', "runoff_map": '""',
        "num_extbc": 0, "extbc_dir": '""', "extbc_file": '""', "open_boundaries": 1,
        "observation_loc_file": '"/research/observations.obs"', "time_series_flag": 1,
        "print_option": "h", "sim_start_time": 0, "sim_duration": 21600,
        "checkpoint_id": 0, "time_increment_fixed": 0, "time_step": 1,
        "print_interval": 1800, "print_observation": 300, "it_print": 1000,
        "h_infile": '""', "qx_infile": '""', "qy_infile": '""',
        "it_count": 0, "courant": .4, "hextra": .0001, "gpu_direct_flag": 0,
        "domain_decomposition": "static", "factor_interval_domain_decomposition": 2,
    }
    (inputs / "scenario.cfg").write_text("\n".join(f"{k}={v}" for k, v in config.items())
                                        + "\n")
    result = {
        "kind": "unvalidated_real_terrain_point_inflow_experiment",
        "created_at_utc": datetime.now(UTC).isoformat(), "image": IMAGE,
        "image_source_commit": SOURCE_COMMIT, "operational_use_allowed": False,
        "scientifically_validated": False, "simulation_status": "prepared_not_run",
        "owner_authorization": "17 November 2026: owner requested trying research assumptions",
        "grid": {"crs": "EPSG:32647", "size": [cols, rows], "cell_size_m": cell_size,
                 "transform": list(gt)},
        "duration_seconds": 21600, "snapshot_interval_seconds": 1800,
        "source": {"unreviewed_reach_id": 430480691, "lon": lon, "lat": lat,
                   "x": x, "y": y, "row": row, "col": col,
                   "placement": "westernmost in-grid model vertex snapped to cell centre"},
        "forcing": {"role": "saved_model_forecast_not_observed_event",
                    "saved_start": raw["metadata"]["start_date"],
                    "relative_time_units_in_hyg": "hours; pinned code converts to seconds",
                    "discharge_units": "m3/s", "values_hours_m3s": hydrograph},
        "assumptions": [
            f"Uniform Manning n={manning}; arbitrary research parameter, not calibrated",
            "Initially dry grid and zero discharge; no observed initial river water",
            "Single interior cell injects flow without prescribed inflow momentum",
            "Open edges via pinned solver ghost-cell copying; no measured downstream stage",
            "No other inflows, rainfall/runoff, dam/gate/pump operation or channel carving",
            f"{cell_size} m surface terrain; no surveyed channel bed or hydraulic conditioning",
            "Grid comparison also changes the one-cell source footprint; not a convergence proof",
            "Coarse city rectangle, not reviewed Kok catchment or hydraulic domain",
        ],
        "observation_cells": observation_cells,
        "scientific_blockers_retained": manifest["blockers"],
        "input_files": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in sorted(inputs.iterdir()) if p.is_file()},
    }
    (output / "experiment.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"folder": str(output), "size": [cols, rows],
                      "source_lon_lat": [lon, lat], "hydrograph": hydrograph}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--manning-n", type=float, default=.04)
    parser.add_argument("--coarsening-factor", type=int, choices=(1, 2, 4), default=4)
    parser.add_argument("--acknowledge-unvalidated-research", action="store_true")
    args = parser.parse_args()
    prepare(args.bundle, args.output, args.manning_n, args.acknowledge_unvalidated_research,
            args.coarsening_factor)


if __name__ == "__main__":
    main()
