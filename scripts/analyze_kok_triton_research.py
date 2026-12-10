"""Check and visualize a completed exploratory run. No observation-based validation is claimed."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
from pathlib import Path

from scripts.kok_review_metadata import build_review_metadata
from scripts.package_kok_research_view import png_bytes


def sparse_depth_cells(values) -> list[list[int | float]]:
    """Retain all positive native-cell depths, including values below the colour cutoff."""
    import numpy as np

    if values.ndim != 2 or not np.isfinite(values).all() or values.min() < 0:
        raise ValueError("Only complete finite nonnegative native depth grids may be encoded")
    flat = values.ravel()
    return [[int(i), round(float(flat[i]), 6)] for i in np.flatnonzero(flat > 0)]


def analyze(case: Path, analysis_output: Path | None = None) -> dict:
    import numpy as np
    from osgeo import gdal, osr

    gdal.UseExceptions()
    experiment = json.loads((case / "experiment.json").read_text())
    execution = json.loads((case / "execution.json").read_text())
    if execution["exit_code"] != 0 or execution["oom_killed"]:
        raise ValueError("Do not present a failed run as completed")
    for name, expected in experiment["input_files"].items():
        if hashlib.sha256((case / "input" / name).read_bytes()).hexdigest() != expected:
            raise ValueError("Input provenance changed")
    files = sorted((case / "output/asc").glob("H_*.out"))
    interval = experiment["snapshot_interval_seconds"]
    expected_count = experiment["duration_seconds"] // interval
    expected_names = [f"H_{i:02d}_00.out" for i in range(1, expected_count + 1)]
    if [p.name for p in files] != expected_names:
        raise ValueError("Missing or unexpected depth frames")
    log = re.sub(r"\x1b\[[0-9;]*m", "", (case / "solver.log").read_text())
    times = [float(t) for t in re.findall(r"File written at time ([\d.eE+-]+) seconds", log)]
    if times != [interval * i for i in range(1, expected_count + 1)]:
        raise ValueError("Unexpected output times")
    if "Simulation ends" not in log:
        raise ValueError("Missing solver completion marker")
    terrain = gdal.Open(str(case / "input/terrain.tif"))
    gt = terrain.GetGeoTransform()
    cell = experiment["grid"]["cell_size_m"]
    cols, rows = experiment["grid"]["size"]
    target = terrain.GetSpatialRef()
    target.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    wgs = osr.SpatialReference()
    wgs.ImportFromEPSG(4326)
    wgs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    project = osr.CoordinateTransformation(target, wgs)
    mercator = osr.SpatialReference()
    mercator.ImportFromEPSG(3857)
    mercator.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    to_mercator = osr.CoordinateTransformation(target, mercator)
    # Densify grid boundary for the preview envelope.
    edge = []
    for i in range(21):
        edge.extend([gdal.ApplyGeoTransform(gt, cols * i / 20, y) for y in (0, rows)])
        edge.extend([gdal.ApplyGeoTransform(gt, x, rows * i / 20) for x in (0, cols)])
    transformed = [to_mercator.TransformPoint(x, y) for x, y in edge]
    bounds = [min(p[0] for p in transformed), min(p[1] for p in transformed),
              max(p[0] for p in transformed), max(p[1] for p in transformed)]
    to_wgs = osr.CoordinateTransformation(mercator, wgs)
    west, south, _ = to_wgs.TransformPoint(bounds[0], bounds[1])
    east, north, _ = to_wgs.TransformPoint(bounds[2], bounds[3])
    output = analysis_output or case / "results"
    output.mkdir(exist_ok=False)
    max_saved = np.zeros((rows, cols), dtype=np.float32)
    stats, frames = [], []
    for path, seconds in zip(files, times, strict=True):
        array = np.loadtxt(path, dtype=np.float32)
        if array.shape != (rows, cols) or not np.isfinite(array).all() or array.min() < 0:
            raise ValueError("Invalid depth output")
        max_saved = np.maximum(max_saved, array)
        tif = output / (path.stem + ".tif")
        raster = gdal.GetDriverByName("GTiff").Create(
            str(tif), cols, rows, 1, gdal.GDT_Float32,
            options=["COMPRESS=DEFLATE", "TILED=YES"])
        raster.SetGeoTransform(gt)
        raster.SetProjection(terrain.GetProjection())
        raster.GetRasterBand(1).WriteArray(array)
        raster.FlushCache()
        preview = gdal.Warp("", raster, format="MEM", dstSRS="EPSG:3857",
                            outputBounds=bounds, width=1000, height=800, resampleAlg="near")
        values = preview.ReadAsArray()
        rgba = np.zeros((*values.shape, 4), dtype=np.uint8)
        for mask, color in [((values >= .1) & (values < .5), [162, 215, 239, 230]),
                            ((values >= .5) & (values < 2), [53, 144, 204, 235]),
                            (values >= 2, [20, 56, 130, 240])]:
            rgba[mask] = color
        image = png_bytes(rgba)
        (output / (path.stem + ".png")).write_bytes(image)
        frames.append({"seconds": seconds, "depth_cells": sparse_depth_cells(array),
                       "image": "data:image/png;base64," + base64.b64encode(image).decode()})
        edges = np.r_[array[0], array[-1], array[:, 0], array[:, -1]]
        stats.append({"seconds": seconds, "maximum_saved_depth_m": float(array.max()),
                      "cells_at_least_0_1m": int((array >= .1).sum()),
                      "area_at_least_0_1m_km2": float((array >= .1).sum() * cell ** 2 / 1e6),
                      "retained_volume_m3": float(array.sum(dtype=np.float64) * cell ** 2),
                      "edge_has_depth_at_least_0_0001m": bool((edges >= .0001).any())})
        raster = None
    rows_wet, cols_wet = np.where(max_saved >= .1)
    if len(rows_wet):
        wet_corners = [project.TransformPoint(*gdal.ApplyGeoTransform(gt, float(c), float(r)))
                       for c in (cols_wet.min() - 4, cols_wet.max() + 5)
                       for r in (rows_wet.min() - 4, rows_wet.max() + 5)]
        zoom = [[min(p[1] for p in wet_corners), min(p[0] for p in wet_corners)],
                [max(p[1] for p in wet_corners), max(p[0] for p in wet_corners)]]
    else:
        zoom = [[south, west], [north, east]]
    # This maximum samples saved 30-minute frames; it is not an every-timestep maximum.
    maximum = gdal.GetDriverByName("GTiff").Create(
        str(output / "maximum_saved_depth.tif"), cols, rows, 1, gdal.GDT_Float32,
        options=["COMPRESS=DEFLATE", "TILED=YES"])
    maximum.SetGeoTransform(gt)
    maximum.SetProjection(terrain.GetProjection())
    maximum.GetRasterBand(1).WriteArray(max_saved)
    maximum.FlushCache()
    maximum = None
    hydro = experiment["forcing"]["values_hours_m3s"]
    duration_hours = experiment["duration_seconds"] / 3600
    nominal = sum((b[0] - a[0]) * 3600 * (a[1] + b[1]) / 2
                  for a, b in zip(hydro, hydro[1:], strict=False) if b[0] <= duration_hours)
    summary = {
        "kind": experiment["kind"], "scientifically_validated": False,
        "operational_use_allowed": False, "case": case.name, "grid_cell_m": cell,
        "grid_size": [cols, rows], "duration_seconds": experiment["duration_seconds"],
        "wall_seconds": execution["wall_seconds"], "depth_frames": len(files),
        "checks": "expected shape/times; all saved depths finite and nonnegative",
        "nominal_injected_volume_m3": nominal,
        "final_retained_minus_nominal_inflow_m3": stats[-1]["retained_volume_m3"] - nominal,
        "volume_note": ("Difference includes integration/rounding and any boundary flux; "
                        "not a scientific mass-balance approval"),
        "assumptions": experiment["assumptions"], "frames": stats,
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    display = {"frames": frames, "stats": stats, "bounds": [[south, west], [north, east]],
               "zoom": zoom, "source": experiment["source"], "case": case.name,
               "cell": cell, "assumptions": experiment["assumptions"],
               "review": build_review_metadata(case, experiment, execution, summary, files),
               "sampling_grid": {"crs": "EPSG:32647", "columns": cols, "rows": rows,
                                 "transform": list(gt), "all_cells_valid": True}}
    template = Path(__file__).parent / "templates" / "kok-triton-research.html"
    probe_script = template.with_name("kok-depth-probe.js").read_text()
    html = template.read_text().replace("__DEPTH_PROBE_SCRIPT__", probe_script)
    html = html.replace("__REVIEW_SECTION__",
                        template.with_name("kok-research-review.html").read_text())
    html = html.replace("__REVIEW_SCRIPT__",
                        template.with_name("kok-research-review.js").read_text())
    safe_json = json.dumps(display).replace("<", "\\u003c")
    (output / "index.html").write_text(html.replace("__DATA__", safe_json))
    (output / "sha256.json").write_text(json.dumps({
        p.name: hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(output.iterdir()) if p.is_file()}, indent=2) + "\n")
    print(json.dumps({k: summary[k] for k in ("case", "grid_cell_m", "depth_frames",
                     "nominal_injected_volume_m3", "final_retained_minus_nominal_inflow_m3")},
                     indent=2))
    return summary


def package_report(case: Path, output: Path, results_dir: Path | None = None) -> None:
    results = results_dir or case / "results"
    summary = json.loads((results / "summary.json").read_text())
    execution = json.loads((case / "execution.json").read_text())
    if (summary["scientifically_validated"] is not False or execution["exit_code"] != 0
            or execution["oom_killed"] or summary["depth_frames"] != 12):
        raise ValueError("Not a completed unvalidated research case")
    hashes = json.loads((results / "sha256.json").read_text())
    for name, expected in hashes.items():
        if Path(name).name != name:
            raise ValueError("Unexpected result filename")
        if hashlib.sha256((results / name).read_bytes()).hexdigest() != expected:
            raise ValueError("Result hash mismatch")
    content = (results / "index.html").read_bytes()
    if len(content) > 2_000_000:
        raise ValueError("Report exceeds protected response limit")
    output.mkdir(parents=True, exist_ok=False)
    (output / "experiment_report.html").write_bytes(content)
    (output / "experiment_report.json").write_text(json.dumps({
        "kind": "unvalidated_triton_research_report", "case": case.name,
        "scientifically_validated": False, "execution_exit_code": 0, "oom_killed": False,
        "sha256": hashlib.sha256(content).hexdigest(),
    }, indent=2) + "\n")
    print(f"Packaged protected research report: {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", type=Path, required=True)
    parser.add_argument("--report-output", type=Path,
                        help="Package existing checked results instead of analyzing again")
    parser.add_argument("--analysis-output", type=Path,
                        help="Write a fresh results directory without changing previous artifacts")
    parser.add_argument("--results-dir", type=Path,
                        help="Existing checked results to package with --report-output")
    args = parser.parse_args()
    if args.report_output:
        package_report(args.case, args.report_output, args.results_dir)
    else:
        if args.results_dir:
            parser.error("--results-dir requires --report-output")
        analyze(args.case, args.analysis_output)


if __name__ == "__main__":
    main()
