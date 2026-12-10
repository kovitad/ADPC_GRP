# First actual TRITON experiments on Chiang Rai terrain

## Result

On 17 November 2026, after the owner explicitly requested research execution, completed three actual TRITON runs on real Chiang Rai surface terrain with saved GEOGLOWS candidate discharge and explicit hypothetical hydraulic assumptions.

**These demonstrate numerical execution under assumptions, not an accurate Kok flood forecast or a historical event reproduction.** No independent Kok observations were used for validation. The original research-input bundle's blockers remain unchanged.

Open the protected 30 m result:

<http://127.0.0.1:8000/api/v1/pilot/kok-research/experiment>

Or open <http://127.0.0.1:8000/kok-research.html> and select **View actual TRITON experiment and animation**. Same ADPC Hub Admin/Platform Admin access as the input explorer.

## Cases executed

Each case simulates six hours, saves 12 depth frames at 30-minute intervals and starts with a dry grid. Cases share a 21 km × 16.68 km rectangular extent, cropped from the prepared area to allow exact grid comparisons. The fine case uses 700 × 556 cells (389,200); coarse cases use 175 × 139 (24,325). This is not an approved basin or hydraulic domain.

| Case folder under `.local/kok-river-pilot/experiments/` | Cell size | Uniform Manning n | Measured wall time | Final saved-frame maximum depth | Final area with simulated depth ≥0.1 m |
|---|---:|---:|---:|---:|---:|
| `point-inflow-n004-v1` | 120 m | 0.04 | 2.67 s | 4.905 m | 0.8784 km² |
| `point-inflow-n008-v1` | 120 m | 0.08 | 2.78 s | 4.909 m | 0.8784 km² |
| `point-inflow-30m-n004-v1` | 30 m | 0.04 | 97.83 s | 3.309 m | 1.1475 km² |

Wall times include Docker start/exit overhead and are not operational forecast latency commitments. All three exit codes were 0, no OOM occurred, and each log records `Simulation ends` at 21,600 simulated seconds. The fine case completed 12 correctly shaped saved-depth frames; all saved depths across all cases were finite and nonnegative.

The table's depth/area values are **experimental numerical outputs**, not observed/expected community flooding. The 0.1 m threshold is arbitrary display/reporting logic, not an approved alert threshold. Coarse/fine differences show sensitivity, not accuracy: the source cell area changes with grid size and terrain is averaged differently, so this is not a clean grid-convergence test. The weak response to doubling roughness in these particular six-hour coarse cases does not show roughness is generally unimportant.

## Inputs and assumptions

- Terrain: the prepared Copernicus DSM in EPSG:32647, preserving the original source vertical reference; no observed local datum alignment, surveyed river bed or hydraulic conditioning.
- Forcing: saved GEOGLOWS candidate **430480691**, from the run starting 16 November 2026 00:00 UTC. Median discharge at relative hours 0/3/6/9 is 96.7/87.8/79.5/72.3 m³/s. The nine-hour value brackets the solver's lookahead beyond the six-hour end. This is not a current/rolling forecast or observed historical hydrograph.
- Pinned solver source review confirmed comma-separated source coordinates, hydrograph time expressed in **hours** then converted internally to seconds, discharge in m³/s added to one source cell, and the meaning of `open_boundaries=1` in this build. Supplying seconds in that hydrograph would have been wrong.
- Source placement: the westernmost in-grid vertex of that unreviewed model segment, snapped to the simulation cell centre. Fine-grid point is approximately 99.787902°E, 19.914608°N; coarse-grid point approximately 99.787759°E, 19.914744°N. This is an **interior point injection without prescribed momentum**, not an agency-reviewed upstream boundary or proof of modelled flow direction.
- Uniform hypothetical Manning coefficients 0.04/0.08; WorldCover-derived coefficients were not invented or claimed calibrated.
- Initially dry everywhere, zero initial discharge, no observed initial river water; no downstream stage, rainfall/runoff, tributary forcing, releases/gates/pumps or channel carving.
- Open-edge behavior follows the pinned solver's boundary/ghost-cell implementation, not measured local boundary conditions.

Artificial pooling and incorrect hydraulic connectivity remain possible even where the result visually follows a river. These omissions prevent an operational interpretation.

## Pinned runtime and isolation

- Image: `grnydawn/triton-mpich@sha256:41da4e26052cf5d4f8a08805a5f147b08988bd5b4286b82d2ac8b140a44ebe67`.
- Source revision inspected inside that image: `8d32d83f2f8f421633c8d0b4e0ae7979ef89e9d1`.
- Native ARM64, two MPI ranks, `OMP_NUM_THREADS=1`, CPU execution.
- Per-run limits: two CPUs, 2 GB memory and 2 GB total memory/swap, 256 processes, no network, capabilities dropped, no-new-privileges, solver timeout 300 s with a 10 s kill grace.
- Mounted only case inputs read-only and a dedicated case output directory. No GRP database, managed baseline data, secrets or Docker socket mounted into model containers.
- First coarse case was launched with an equivalent bounded wrapper; subsequent runs use the reusable guarded runner. Execution records preserve commands, times, exit/OOM state and logs.

This inspection does not finish production source/licence/build approval. It is bounded local research only.

## Output checks and artifacts

Each case contains:

- `experiment.json`: preparation record, explicit assumptions, source/grid details and input hashes.
- `input/`: terrain TIFF/ASCII, hydrograph, source/observation coordinates and actual configuration.
- `execution.json`, `solver.log`, `output/`: execution evidence and raw solver output.
- `results/`: 12 georeferenced depth TIFFs and Web-Mercator PNG previews, `maximum_saved_depth.tif`, checked summary, self-contained animation HTML and artifact hashes. The maximum is across saved 30-minute frames, not every solver timestep.

The six-hour linearly interpolated nominal injected volume is 1,899,720 m³. Final retained minus nominal input is approximately +70.18 m³ / +69.76 m³ / +19.11 m³ for the cases in table order. No saved boundary cell reached 0.0001 m. These are useful consistency checks, **not** independently validated mass balance; integration, rounding and any unmeasured boundary flux remain relevant.

An initial visualization-only pass hit a NumPy-integer/GDAL argument-type mismatch while building display bounds. It was fixed with explicit scalar conversion; incomplete analysis artifacts remain at coarse case `analysis-incomplete-v1/` and were not published. Solver runs did not need repeating. All final `results/` packages passed the checks.

The displayed fine-case report is packaged under `point-inflow-30m-n004-v1/report-package/` and privately installed as `experiment_report.html` plus `experiment_report.json` in `/srv/grp/data/research/kok/current/`. Its hash, successful execution metadata and explicit unvalidated status are checked by the protected API. It is not served as an anonymous static asset. No model runs occur on GET requests.

## Reproduce

Run module commands from the active deployment worktree. Its `.local` symlink resolves to the shared ignored local artifacts. Use fresh case/output directories; existing execution/results are never overwritten.

```bash
cd .local/latest-app

/opt/homebrew/opt/python@3.13/bin/python3.13 -m scripts.prepare_kok_triton_experiment \
  --bundle .local/kok-river-pilot/city-research-v2 \
  --output .local/kok-river-pilot/experiments/research-next \
  --coarsening-factor 1 --manning-n .04 \
  --acknowledge-unvalidated-research

python3 -m scripts.run_kok_triton_research \
  --case .local/kok-river-pilot/experiments/research-next \
  --acknowledge-unvalidated-research

/opt/homebrew/opt/python@3.13/bin/python3.13 -m scripts.analyze_kok_triton_research \
  --case .local/kok-river-pilot/experiments/research-next

/opt/homebrew/opt/python@3.13/bin/python3.13 -m scripts.analyze_kok_triton_research \
  --case .local/kok-river-pilot/experiments/research-next \
  --report-output .local/kok-river-pilot/experiments/research-next/report-package
```

Input generation and analysis require GDAL/NumPy; runner itself uses only Python standard library/Docker. This is workstation tooling, not deployment of a production model runner.

## Validation and rollout

- 1,361 fast/contract/golden tests passed; 2 PostgreSQL-only tests skipped; 12 unittest subtests passed.
- Ruff clean on changed Python. The new report operation is included in the permission matrix. Tests cover enabled cross-Hub denial, feature/dev gates, research acknowledgement, input hashes, overwrite refusal, wrong units/reach, invalid forcing and failed/approved-looking report rejection.
- Built API image validates the actual protected report. Browser opens it via the actual input-page link, loads the PNG overlay, reaches the six-hour frame, animates and pauses correctly. Desktop/390 px layouts verified, no horizontal overflow, no page/CSP errors or failed local requests. Anonymous report request returns 401.
- Screenshots: `.local/kok-river-review/browser/triton-experiment-desktop.png` and `triton-experiment-phone.png` (ignored).
- Only API recreated, preserving runtime substitutions; no migrations or worker/DB/volume recreation. API restart may require reconnecting Global Risk. No external submissions or public warnings.

## Native-cell depth inspection added

The deployed animation now supports mouse hover and touch/click inspection. A tooltip and persistent readout show **simulated depth**, selected frame elapsed time and 30 m model-cell identity. A stationary selected location updates with the slider/playback.

The analyzer embeds all positive native raster values, including shallow values hidden by the 0.1 m map-colour cutoff. Missing sparse entries are zero only within the explicitly verified complete grid. Browser Proj4 2.12.1 converts pointer WGS84 coordinates to the actual EPSG:32647 model grid. It selects the containing cell without interpolating or reading image colours. Outside/unavailable states are withheld, not zero. This is not a measured river level, ground elevation or safety finding.

Updated immutable analysis/report artifacts are at fine case `results-hover-v3/` and `report-package-hover-v3/`; original results/raw solver files remain intact. Older hover v1/v2 packages are superseded. No model rerun occurred. Regeneration uses:

```bash
/opt/homebrew/opt/python@3.13/bin/python3.13 -m scripts.analyze_kok_triton_research \
  --case .local/kok-river-pilot/experiments/point-inflow-30m-n004-v1 \
  --analysis-output .local/kok-river-pilot/experiments/point-inflow-30m-n004-v1/results-next

/opt/homebrew/opt/python@3.13/bin/python3.13 -m scripts.analyze_kok_triton_research \
  --case .local/kok-river-pilot/experiments/point-inflow-30m-n004-v1 \
  --results-dir .local/kok-river-pilot/experiments/point-inflow-30m-n004-v1/results-next \
  --report-output .local/kok-river-pilot/experiments/point-inflow-30m-n004-v1/report-next
```

Run from the active worktree; use fresh directories. Package was validated with the running image's existing reader, then only report bytes/metadata replaced in private managed storage. Original pre-hover report backup: `experiment_report.before-hover-v2.{html,json}`. API/worker/DB were not restarted, and the private response remains bounded to 2 MB (current report 268,748 bytes).

Validation: **1,367 fast/contract/golden tests passed, 2 PostgreSQL-only skipped**, plus 12 unittest subtests. Dependency-free Node checks pass at `tests/browser/test_kok_depth_probe.cjs`; Python encoding tests retain sub-cutoff values and reject invalid grids. Real browser checks compare against raw solver cells: a cell reads 3.31 m at +6 h and 1.80 m at +0.5 h; a shallow cell reads 0.02 m, a dry cell 0.00 m, and outside has no depth. Mobile tap works, no phone overflow or page/CSP errors. Screenshots: `.local/kok-river-review/browser/triton-depth-hover-{desktop,phone}.png`.

## On-page review pack for Daniel

The protected experiment page now includes a technical/scientific review pack, reachable through the top section links. It contains live-rendered run facts and forcing table, seven construction steps, actual data/execution/API/hover/validation-gate diagrams (HTML/SVG, not Mermaid source), references, a gap/data-request checklist, actual solver configuration, reproduction commands and whitelisted input/raw-output/code hashes.

It explicitly states that this implementation has **no TRITON HTTP model API**. GEOGLOWS provides dated discharge through HTTP; the offline Docker executable computes depths; GRP serves saved inputs/report bytes. The dated source example `forecaststats/430480691?format=json&date=20261116` was read-only checked and returned the expected start date/first median. Public documentation/data links were checked; online docs are not a guarantee of alignment with the pinned inspected runtime.

Run facts come from `scripts/kok_review_metadata.py` and the checked execution/inputs/results, not a manually asserted scientific approval. Config text is size-bounded and input hashes checked; raw execution commands/environment are excluded. Source-code hashes identify a local uncommitted implementation, not a certified release. The visible checklist requests scientific review of domain/reach, terrain/channel/structures, initial/downstream conditions, flows/controls, roughness, independent historical observations and pre-agreed acceptance metrics. Operational warning approval is a separate future gate.

Use **Print / save as PDF** to share a static review copy. The localhost address is not externally accessible and cookies must not be shared. Printing opens technical details and includes reference URLs, configuration and hashes, but records no review approval. An actual generated 12-page A4 copy is available locally at `.local/kok-river-review/daniel-review.pdf`; it is not an anonymous web download and was not sent to anyone.

Current fine-case artifacts: `results-review-v3/` and `report-package-review-v3/`; older review v1/v2 packages are superseded, raw model outputs remain unchanged. Only the private managed report pair was replaced, current HTML 305,557 bytes. Backup before review changes: `experiment_report.before-review-v1.{html,json}`. No model execution, API restart, migration, new route or public feed was added.

Validation: **1,376 fast/contract/golden tests passed, 2 PostgreSQL-only skipped**, plus 12 unittest subtests. Ruff/Node checks pass. Actual browser verified six review sections, 14 reference links, four forcing rows, 28 input/depth/code hash rows, correctly placed conceptual source marker, mobile layout without overflow, no page/CSP errors, anonymous 401, and preserved native hover. PDF extraction confirms reference/diagram labels, all review sections, configuration and commands. Screenshots: `.local/kok-river-review/browser/daniel-review-diagrams.png` and `daniel-review-phone.png`. ADR-0072 amended; no sharing or scientific acceptance occurred.

## Next research work

Review main-stem/tributary geometry and source placement, supply realistic initial water/channel conditions, evaluate boundary and source-footprint sensitivity, and obtain independent event observations. A historical replay and forecast-skill evaluation remain separate future milestones; none is proved by these runs.
