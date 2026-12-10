# ADR-0072: Kok experiments use explicit unvalidated assumptions

## Status

Accepted for bounded local research, 17 November 2026. The owner explicitly requested trying the model for research despite unverified/missing inputs. This authorizes an experiment, not a forecast, scientific validation or warning service.

## Decision

Create separate experimental scenarios from the immutable prepared input bundle; do not clear its scientific blockers or change `simulation_allowed: false` in the original bundle. Require explicit `--acknowledge-unvalidated-research` for preparation and execution. Record provisional parameters, source placement, hydrological omissions, input hashes, solver image/source revision, execution resource limits and output checks.

The first experiments use real Copernicus surface terrain and a saved GEOGLOWS candidate median discharge series, with initially dry conditions, zero initial discharge, uniform hypothetical Manning coefficients, one interior-cell source and open edges without measured downstream stage. They omit channel carving, rainfall/runoff, additional inflows and operational controls. These are explicit scenario assumptions, not inferred or approved observations. Spatial matching to the intended Kok main stem remains unreviewed.

Execution is a separate workstation CLI invoking an isolated pinned TRITON Docker image with no network, no GRP/secret/database/socket mounts, 2 CPUs, 2 GB memory/no extra swap, 256-process limit, dropped capabilities, no-new-privileges and a five-minute timeout. The web API cannot start runs. Successful execution is not automatically publication or scientific approval.

Output analysis requires successful non-OOM termination, expected frame counts/shapes/times, finite nonnegative saved depths and input/result hashes. Depth rasters are georeferenced from the actual run grid. A saved-frame maximum is labelled as such, not an every-timestep maximum. The arbitrary 0.1 m display cutoff is not a warning threshold. Volume consistency is reported without claiming a complete numerical/scientific mass-balance validation.

## Viewing results

Extend ADR-0071 with one protected, fixed-path, precomputed HTML report:

`GET /api/v1/pilot/kok-research/experiment`

The same dev feature gate and ADPC Hub Admin/Platform Admin authorization apply. It serves only bounded, hashed report bytes with strict metadata indicating successful execution and **scientifically unvalidated** status. Reports claiming approval, failed/OOM runs, hash mismatches or missing data are withheld. Responses are private/no-store, nosniff and carry a content-security policy limited to the offline report's trusted inline code, Leaflet CDN, embedded PNGs and map tiles. There is no arbitrary filename, upload, public feed, source-raster route or runtime GIS/model execution.

The input explorer links to this separate report, rather than mixing simulated water into the input/scenario layer selector. Its obsolete global statement that no simulation has run is replaced with “Input layers, not TRITON results.” The report visibly identifies assumptions and explicitly denies forecast/warning use.

```mermaid
flowchart LR
    A[Immutable candidate inputs, blockers retained] --> B[Explicit research scenario and hashes]
    B --> C[Bounded offline Docker TRITON run]
    C --> D[Offline checks and georeferenced saved-depth frames]
    D --> E[Hashed unvalidated report in private managed storage]
    E --> F[Protected read-only report API]
    F --> G[Research animation, no warning actions]
```

## Native-cell depth readout amendment

At the owner's request, the report now shows simulated depth on mouse hover or tap. The offline analyzer embeds all positive native-cell depths from every saved frame, including values below the arbitrary 0.1 m colour cutoff, plus the actual grid transform. Sparse omissions represent zero only because complete finite nonnegative arrays are verified; unknown or out-of-domain locations are never treated as zero.

The browser projects WGS84 pointer coordinates to the native EPSG:32647 grid using pinned Proj4 2.12.1, selects the containing cell without interpolation and reads the selected frame. It does not estimate depth from PNG colours or a river gauge. Tooltip/readout includes scenario elapsed time and model-cell size; frame changes refresh a stationary probe. Zero, sub-cutoff, outside and unavailable states are distinct and carry no safety claim. No model rerun, server GIS, extra API route or service restart is needed. Hashed bounded private-report policy is unchanged.

## On-page scientific review pack amendment

At the owner's request, the protected simulation page now includes references, step-by-step construction, rendered HTML/SVG diagrams, actual run/configuration/provenance facts and a gap/data-request checklist for Daniel. It explicitly separates GEOGLOWS HTTP discharge access, offline TRITON executable invocation and GRP's saved-result APIs; no nonexistent TRITON HTTP service is implied.

Review facts are derived offline from the successful execution and checked inputs/outputs, not manually asserted approval. Whitelisted model configuration and hashes are included, but raw execution environment/commands, credentials and contacts are not. Code hashes identify a local uncommitted implementation, not a certified release. Mutable upstream documentation is distinguished from the pinned inspected runtime.

Diagrams are visible without a new rendering service or external Mermaid dependency. Print/PDF uses the browser, includes references/reproduction details, and records no approval or sharing action. The page warns that localhost is not accessible to an external reviewer and session cookies must not be shared. There is no public PDF endpoint, new API operation, runtime GIS, model rerun or service restart. Private bounded hashed-report delivery remains unchanged.

## Consequences

We can test model execution and explore sensitivity without pretending missing evidence exists. Grid comparisons also change the single-cell source footprint and cannot be presented as clean convergence tests. A visually plausible river-aligned result remains unvalidated. No affected-person estimates, shelter-safety labels, operational forecast or public warning is added. No database migrations or production model-runner integration.

Evidence and reproduction: `docs/pilot/kok-triton-first-experiments.md`.
