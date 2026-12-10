"""Offline GIS packaging for the protected Kok input viewer; never runs in a web request.

Run with GDAL/NumPy Python. Raster/source bytes remain outside Git and the public web directory.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import struct
import zlib
from datetime import UTC, datetime, timedelta
from pathlib import Path

LAND_CLASSES = {
    10: ("Tree cover", "#006400"), 20: ("Shrubland", "#ffbb22"),
    30: ("Grassland", "#ffff4c"), 40: ("Cropland", "#f096ff"),
    50: ("Built-up", "#fa0000"), 60: ("Bare / sparse vegetation", "#b4b4b4"),
    70: ("Snow and ice", "#f0f0f0"), 80: ("Permanent water", "#0064c8"),
    90: ("Herbaceous wetland", "#0096a0"), 95: ("Mangroves", "#00cf75"),
    100: ("Moss and lichen", "#fae6a0"),
}
ROLES = {"shelter", "village_point", "volunteer_centre", "warning_resource"}


def png_bytes(array) -> bytes:
    def chunk(kind, content):
        return (struct.pack(">I", len(content)) + kind + content
                + struct.pack(">I", zlib.crc32(kind + content) & 0xFFFFFFFF))
    height, width, _ = array.shape
    rows = b"".join(b"\0" + row.tobytes() for row in array)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def verify_bundle(folder: Path) -> dict:
    manifest = json.loads((folder / "manifest.json").read_text())
    if manifest["simulation_allowed"] is not False:
        raise ValueError("Only non-simulation research inputs may be displayed")
    for name, item in manifest["files"].items():
        if Path(name).name != name:
            raise ValueError("Unexpected bundle filename")
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f"Bundle hash mismatch: {name}")
    return manifest


def package(bundle: Path, context_dir: Path, rp100: Path, output: Path) -> None:
    import numpy as np
    from osgeo import gdal, osr

    gdal.UseExceptions()
    manifest = verify_bundle(bundle)
    context_raw = (context_dir / "context.geojson").read_bytes()
    context_manifest = json.loads((context_dir / "manifest.json").read_text())
    if hashlib.sha256(context_raw).hexdigest() != context_manifest["context_geojson_sha256"]:
        raise ValueError("Context hash mismatch")
    context = json.loads(context_raw)
    bbox = manifest["bbox_wgs84"]
    if context["bbox"] != bbox:
        raise ValueError("Context scope differs from grid scope")
    output.mkdir(parents=True, exist_ok=False)
    wgs = osr.SpatialReference()
    wgs.ImportFromEPSG(4326)
    wgs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    mercator = osr.SpatialReference()
    mercator.ImportFromEPSG(3857)
    mercator.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER)
    transform = osr.CoordinateTransformation(wgs, mercator)
    xmin, ymin, xmax, ymax = bbox
    left, bottom, _ = transform.TransformPoint(xmin, ymin)
    right, top, _ = transform.TransformPoint(xmax, ymax)
    width = 900
    height = round(width * (top - bottom) / (right - left))
    layers = []
    for layer_id, path, algorithm in (
        ("terrain", bundle / "terrain_candidate.tif", "bilinear"),
        ("landcover", bundle / "landcover_classes.tif", "near"),
        ("rp100", rp100, "near"),
    ):
        ds = gdal.Warp("", str(path), format="MEM", dstSRS="EPSG:3857",
                       outputBounds=[left, bottom, right, top], width=width, height=height,
                       resampleAlg=algorithm)
        band = ds.GetRasterBand(1)
        values = band.ReadAsArray()
        valid = (band.GetMaskBand().ReadAsArray() > 0) & np.isfinite(values)
        rgba = np.zeros((height, width, 4), dtype=np.uint8)
        if layer_id == "terrain":
            lo, hi = float(values[valid].min()), float(values[valid].max())
            scaled = np.clip((values - lo) / max(hi - lo, 1), 0, 1)
            for channel, (light, dark) in enumerate([(239, 102), (234, 80), (208, 58)]):
                rgba[:, :, channel][valid] = (light + scaled[valid] * (dark - light)).astype(
                    np.uint8)
            rgba[:, :, 3][valid] = 255
            title = "Candidate terrain (Copernicus DSM)"
            note = "Surface elevation, not water depth or surveyed river-bed terrain."
            legend = [{"label": f"Lower surface elevation (~{lo:.0f} m)", "color": "#efead0"},
                      {"label": f"Higher surface elevation (~{hi:.0f} m)", "color": "#66503a"}]
        elif layer_id == "landcover":
            legend = []
            for code, (label, color) in LAND_CLASSES.items():
                cells = valid & (values == code)
                if cells.any():
                    rgba[cells] = [int(color[i:i + 2], 16) for i in (1, 3, 5)] + [255]
                    legend.append({"label": label, "color": color})
            title = "Land cover (WorldCover 2021)"
            note = "Categorical land cover; not approved roughness coefficients."
        else:
            for mask, color in [
                (valid & (values > 0) & (values < .5), [186, 220, 245, 255]),
                (valid & (values >= .5) & (values < 2), [80, 150, 220, 255]),
                (valid & (values >= 2), [25, 65, 135, 255]),
            ]:
                rgba[mask] = color
            title = "Static RP100 planning scenario"
            note = "Not a current forecast or TRITON output. Uncoloured areas are not proven safe."
            legend = [{"label": "Below 0.5 m", "color": "#badcf5"},
                      {"label": "0.5–2 m", "color": "#5096dc"},
                      {"label": "2 m or more", "color": "#194187"}]
        content = png_bytes(rgba)
        (output / f"{layer_id}.png").write_bytes(content)
        layers.append({"id": layer_id, "title": title, "note": note,
                       "sha256": hashlib.sha256(content).hexdigest(), "legend": legend})
    points = []
    for feature in context["features"]:
        props = feature["properties"]
        if props["role"] not in ROLES:
            raise ValueError("Unexpected context role")
        lon, lat = feature["geometry"]["coordinates"]
        points.append({"name": props["name"], "role": props["role"], "lon": lon, "lat": lat,
                       "dataset_version_id": props["dataset_version_id"]})
    forecasts = []
    for path in sorted(bundle.glob("forecast_candidate_*.json")):
        raw = json.loads(path.read_text())
        start = datetime.fromisoformat(raw["metadata"]["start_date"])
        end = start + timedelta(hours=72)
        series = []
        for i, when in enumerate(raw["datetime"]):
            time = datetime.fromisoformat(when)
            numbers = [raw[key][i] for key in ("flow_med", "flow_25p", "flow_75p")]
            if start <= time < end and all(isinstance(n, (int, float)) for n in numbers):
                series.append({"valid_at": when, "median": numbers[0],
                               "p25": numbers[1], "p75": numbers[2]})
        forecasts.append({"reach_id": raw["metadata"]["river_id"],
                          "window_start": start.isoformat(), "window_end": end.isoformat(),
                          "points": series})
    lines_raw = json.loads((bundle / "candidate_model_lines.json").read_text())
    lines = [{"reach_id": feature["attributes"]["comid"],
              "paths": feature["geometry"]["paths"]} for feature in lines_raw["features"]]
    snapshot = {
        "schema_version": 1, "owner_hub_code": "adpc", "simulation_run": False,
        "prepared_at": manifest["prepared_at_utc"],
        "packaged_at": datetime.now(UTC).isoformat(),
        "context_exported_at": context["exported_at_utc"],
        "bbox": bbox, "cell_size_m": 30,
        "grid_size": manifest["rasters"]["terrain_candidate"]["size"],
        "blockers": manifest["blockers"], "layers": layers, "context": points,
        "model_lines": lines, "forecasts": forecasts,
    }
    (output / "snapshot.json").write_text(json.dumps(snapshot, allow_nan=False) + "\n")
    provenance = {"source_bundle_manifest_sha256": hashlib.sha256(
        (bundle / "manifest.json").read_bytes()).hexdigest(),
        "local_context_sha256": hashlib.sha256(context_raw).hexdigest(),
        "rp100_sha256": hashlib.file_digest(rp100.open("rb"), "sha256").hexdigest(),
        "gdal_version": gdal.VersionInfo(),
        "preview_crs": "EPSG:3857", "preview_size": [width, height]}
    (output / "provenance.json").write_text(json.dumps(provenance, indent=2) + "\n")
    print(f"Packaged {len(points)} context points and {len(layers)} layers in {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--context", type=Path, required=True)
    parser.add_argument("--rp100", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    package(args.bundle, args.context, args.rp100, args.output)


if __name__ == "__main__":
    main()
