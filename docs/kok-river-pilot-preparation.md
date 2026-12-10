# Kok River research pilot: first preparation slice

## Completed on 17 November 2026

Started isolated input preparation after the owner's authorization. No Kok TRITON simulation, public warning or deployed-app change was made.

Prepared bundle: `.local/kok-river-pilot/city-research-v2/`.

- City research rectangle: 99.75–99.95°E, 19.85–20.00°N; **not an approved hydraulic domain**.
- Projected grid: EPSG:32647 (UTM 47N), 30 m, 702 columns × 558 rows, 391,716 cells.
- Two Copernicus DSM tiles mosaicked/reprojected into a candidate elevation GeoTIFF and an ASCII-grid conversion. Elevation is not surveyed bare earth or river bathymetry. Vertical-reference compatibility remains unreviewed.
- WorldCover 2021 classes reprojected with nearest-neighbour sampling to the same grid. This is a class raster, **not a Manning roughness map**.
- All output cells are mask-valid and finite. Terrain and land-cover grid transforms agree. ASCII terrain round-trips to exactly the same float32 pixel values as the prepared GeoTIFF.
- Saved forecast-statistics responses for three unreviewed model reaches: 430500146, 430483763 and 430480691. Each has 280 timestamp positions and 120 complete quantile positions; missing statistics are not zeros.
- Saved September 2024 daily historical *simulated* discharge for candidate 430500146 and candidate model-line geometries. These are not observed validation data or approved event hydrographs.
- Manifest hashes cover 12 files; roughness-review CSV intentionally contains blank coefficients. A nine-item blocker list and `simulation_allowed: false` prevent any claim of a model-ready case.

## Local context from the active database

Separate read-only export: `.local/kok-river-pilot/local-context-v1/context.geojson`.

Inside the **city rectangle**, the active immutable datasets contain:

| Role | Point records |
|---|---:|
| Shelters | 20 |
| Village points | 167 |
| Volunteer centres | 10 |
| Warning resources | 2 |

These are neither whole-district counts nor affected counts. The larger Mueang Chiang Rai district has 56/293/17/2 respectively. GeoJSON contains only coordinates, source name, role and immutable version reference; no contact or raw attribute fields. A separate manifest records its hash. Query is retained alongside the export for replay against the pinned dataset versions. No rows were changed.

## Preparation failure caught and resolved

The first attempt, `city-research-v1`, used only N19/E099 elevation. Projecting and snapping the rectangle expanded the grid slightly north of the source tile's coverage. The finite/mask gate rejected uncovered terrain rather than filling it.

That folder is explicitly marked `preparation_failed`. The successful `city-research-v2` includes N20/E099 as well. Do not use the incomplete first attempt. New runs refuse existing output directories, including failed ones.

## Reproduce input preparation

On this Mac, GDAL/NumPy are available through Homebrew's GDAL-compatible Python:

```bash
/opt/homebrew/opt/python@3.13/bin/python3.13 \
  scripts/prepare_kok_research_bundle.py \
  --output-dir .local/kok-river-pilot/city-research-next
```

Use a fresh output directory. This is a workstation research utility; application Python remains 3.12. The script imports GDAL only when actually preparing inputs; pure rule tests also run under the deployed Python 3.12 interpreter.

Source URLs are pinned to the named public tile products, but upstream forecast responses change. The saved bytes and SHA-256 manifest support replay; refetching later is not expected to reproduce identical live forecast bytes. Full source-tile hashes, software/build pinning and a complete scientifically approved input manifest remain future work.

## Validation performed

- Ten offline preparation-rule tests passed locally and on Python 3.12.16 inside the API container, using the new source in memory without modifying the container/app.
- Ruff passed for the new script and test file.
- Verified all 12 prepared-file hashes, matching raster grids/CRS, complete cell coverage and exact float32 ASCII round-trip.
- Read-only local GeoJSON export checked for allowed properties and 20 city-rectangle shelter points.
- Full application test suite was not rerun; this slice does not modify application modules.

```bash
python3 -m unittest discover -s tests/fast -p test_kok_research_preparation.py -v
uvx ruff check scripts/prepare_kok_research_bundle.py \
  tests/fast/test_kok_research_preparation.py
```

## Next work, in order

1. Hydrologist reviews the candidate network lines, chooses a real Kok corridor and identifies main-stem/tributary inflow and outflow boundaries. Do not combine routed reach flows blindly.
2. Obtain event-specific measured river levels/discharge and confirm station identity, units and vertical datum. Current local hydro station/observation tables are empty.
3. Assess terrain, channel bathymetry, bridges, embankments and control structures; decide whether public DSM is sufficient for the intended experiment.
4. Approve roughness values and initial/downstream boundary conditions. The blank CSV must not be auto-filled to force a run.
5. Obtain/process independent historical inundation evidence. Previously discovered September 2024 radar acquisitions do not directly validate depth or precise peak/arrival time.
6. Prepare proper TRITON configuration/forcing, pin the solver build, then run and benchmark a clearly labelled historical research replay. Scientific acceptance criteria must be agreed before evaluation.

The existing standalone `.local/kok-river-review/index.html` remains a **data-context preview**, not a viewer of new TRITON simulation results.

Decision record: `docs/adr/kok-research-input-preparation.md`.
