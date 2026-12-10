# Kok River / Chiang Rai: model and data assessment

## Verdict

Checked on 17 November 2026 using local source files, public endpoints, the deployed-worktree source and TRITON documentation/artifacts.

**We can begin a Chiang Rai research pilot and show actual local exposure context plus exploratory river-flow charts. We cannot yet produce a validated Kok River depth/arrival forecast.** Public terrain and land-cover pixels are accessible, and historical modelled discharge and radar acquisitions make a historical-replay investigation plausible. Required boundary conditions, reach approval, channel/terrain suitability and independent gauge observations remain unresolved.

A static, standalone evidence preview is at `.local/kok-river-review/index.html`. It contains the real local RP100 scenario, source shelter points, public model river lines and a real forecast for an explicitly unreviewed candidate reach. **It is not a TRITON result or an implemented GRP feature.** No browser rendering acceptance was performed.

## Same-day research follow-up

After this initial data-readiness assessment, the owner authorized explicit unvalidated assumptions. Three actual six-hour TRITON experiments subsequently completed, including a 30 m case. The original scientific blockers remain; these runs do not establish forecast accuracy. See `docs/pilot/kok-triton-first-experiments.md` for results and `/api/v1/pilot/kok-research/experiment` in the local app for the protected animation. Earlier statements below about no Kok run describe the initial assessment, not the later execution.

## Scope and runtime limitation

- Local inputs: `.local/data-in/`; active deployment source identified in handover: `.local/latest-app/`.
- After the owner started Docker, rechecked the active `grp-desktop` stack: API/database healthy, worker running; `/api/v1/healthz` returns `ok`. Database is at migration `20261005_0028`. Bootstrap status confirms all nine categories active, `ready: true`, `assessment_core_ready: true`, release `thailand-mvp1-complete-v2`. Read-only PostgreSQL spatial queries independently confirm the district counts below. No runtime restart, migration or data modification was performed.
- Chiang Rai province, Mueang Chiang Rai district and the city sample rectangle are different scopes. None is asserted to be the Kok basin or a scientifically approved hydraulic domain.
- City sample rectangle: 99.75–99.95°E, 19.85–20.00°N. A real domain must include necessary upstream/cross-border influences and downstream control; administrative borders are not hydraulic boundaries.

## Local data actually inspected

GDAL/OGR successfully opened the source shapefiles and rasters. Point counts use geometry intersection with delivered administrative polygons, without exporting contacts or household/person records.

| Local layer | Chiang Rai province | Mueang Chiang Rai district |
|---|---:|---:|
| Shelters | 423 | 56 |
| Village points | 1,818 | 293 |
| Civil-defence volunteer centres | 159 | 17 |
| Early-warning resource points | 31 | 2 |

The active database independently confirms the district's 56 shelters, 293 villages, 17 volunteer centres and 2 warning resources. Supporting point rows have populated longitude/latitude but null `geom_postgis`; the check therefore constructs WGS84 points from their coordinate columns instead of misreporting null geometries as missing data. Both `hydro_station_version` and `hydro_observation` are empty, so those tables currently supply no Kok gauge records. This does not prove external ThaiWater data are unavailable.

The delivered province contains 18 districts and 124 sub-district records. The smaller city preview rectangle contains 20 shelter points. These counts do not establish facility operation, capacity availability, warning-system connectivity or flooding. Volunteer centres and warning equipment are not substitute evacuation places. Village coordinates elsewhere in the source have known defects; spatial counts are not a complete census.

### Local flood and vulnerability rasters

- `ID201_N20_E90_RP100_depth.tif` overlaps the city sample. Its EPSG:4326 pixel spacing is approximately 0.00083333 degrees (roughly 90 m). The inspected source-grid window has 43,621 pixels, of which 17,537 are mask-valid with finite values; depth values range approximately 0.10–7.05 m.
- That range is **static RP100 scenario data across a sample rectangle**, not current water, a Kok historical event measurement, a forecast or a validated model error range. Missing pixels must not be interpreted as safe/dry.
- Child and older-person rasters have finite sample values in the area. They remain display-only relative indices, not counts or hydraulic inputs. Disability has class values present locally but remains withheld from planner display under the existing governance decision. No vulnerability field is introduced into a forecast score or assessment.
- The inventoried baseline categories provide exposure/scenario context, not a configured terrain/roughness/boundary-condition bundle for TRITON.

## Open data checks for this area

### Forecasts and reach identity

All four exploratory coordinate lookups and their forecast/historical REST queries returned HTTP 200:

| Research point, not an official gauge | Latitude, longitude | Returned reach | Full returned forecast median range, m³/s |
|---|---|---:|---:|
| City vicinity | 19.922, 99.835 | 430397749 | 0.7–2.0 |
| West of city | 19.956, 99.700 | 430489906 | 26.3–71.7 |
| East of city | 19.947, 99.980 | 430328114 | 0.0–0.2 |
| Thaton vicinity | 20.060, 99.357 | 430304558 | 0.1–0.5 |

The public Esri GEOGLOWS model-line service returned all four geometries/attributes. The tiny flows at several points reinforce that approximate coordinate matching can select a small watercourse rather than the intended main river. None of these is approved as the Kok main stem or a TRITON boundary.

A separate bounding-box query returned larger-network candidates, including `430500146`, `430483763` and `430480691`. Forecasts for all three returned HTTP 200. These are candidates selected by network size/intersection, **not confirmed river identities**.

For candidate `430500146`, the first 72 hours of the returned 16 November 2026 run contain 24 complete three-hourly statistics:

- First median: 160.2 m³/s at 16 November 00:00 UTC.
- Last median: 67.8 m³/s at 18 November 21:00 UTC.
- Median peak within that window: 160.2 m³/s at the first timestep.
- Final P25–P75 spread: 65.4–71.7 m³/s.

This is an actual downloaded forecast example, not a reviewed Kok finding. A run-relative first-72-hour window is not the same as the next 72 hours from the retrieval time. Falling discharge does not establish absence of flooding, and ensemble spread is not calibrated local flood probability.

The network geometry query uses:
`https://livefeeds3.arcgis.com/arcgis/rest/services/GEOGLOWS/GlobalWaterModel_Medium/MapServer/0/query`

That service supplies exploratory geometry evidence; production should pin approved open GEOGLOWS geometry/provenance and review service terms rather than relying on a visualization endpoint without review.

### Historical forcing

`GET https://geoglows.ecmwf.int/api/v2/retrospective/430500146?format=json&start_date=20240901&end_date=20240930` returned 30 daily simulated flow values. Its highest daily value is 4,899.5 m³/s on 13 September 2024. This is **modelled historical flow, not a measured flood peak or independent validation evidence**.

Daily averages may smooth short-lived flood peaks; adequate temporal resolution and bias evaluation are required for event-arrival modelling. A retrospective replay does not measure forecast lead-time skill; that requires archived forecasts/reforecasts and observations.

Current PyPI `geoglows` 2.2.0 constants point historical daily data to `s3://geoglows-v2/retrospective/daily.zarr`, unlike the older separate-bucket registry path checked earlier. A GET of `https://geoglows-v2.s3.amazonaws.com/retrospective/daily.zarr/.zmetadata` returned HTTP 200. The earlier separate-bucket listing 403 therefore must not be described as historical-data unavailability. Pin service/package/product versions before implementation.

A model metadata Parquet schema was remotely readable. A subsequent filtered row lookup timed out and is not used as verification evidence.

### Terrain and land cover: actual pixel reads

- Copernicus N19/E099 and N20/E099 bucket prefixes return tile listings. These are samples around the proposed area, not an exhaustive upstream/domain inventory.
- An actual 128 × 128 pixel sample around 99.835°E, 19.922°N from N19/E099 returned 16,384 valid elevation values, approximately 388.76–445.07 m. Horizontal CRS EPSG:4326, approximately 30 m spacing. This proves readable pixels, not correct bare-earth/channel elevations or local vertical-datum agreement.
- An actual 128 × 128 pixel WorldCover N18E099 sample returned 16,384 valid class values, including tree cover, shrubland, grassland, cropland, built-up, bare/sparse land and water. Approximately 10 m spacing. This is a source for roughness classification, not measured Manning coefficients.
- Elevation and land-cover samples represent different physical extents because the resolutions differ. They were not yet reprojected/aligned as TRITON inputs.

Sources:

- `https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N19_00_E099_00_DEM/Copernicus_DSM_COG_10_N19_00_E099_00_DEM.tif`
- `https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N18E099_Map.tif`

Copernicus is a DSM including vegetation/buildings. WorldCover 2021 land cover can be outdated relative to a 2024 event or future operations. Licence/version and vertical reference must be pinned and retained.

### Satellite evidence for September 2024

A public Copernicus Data Space catalog GET searched Sentinel-1 GRD products intersecting the city rectangle during September 2024. It returned 12 product records representing six unique acquisition times, with original/COG representation pairs:

- 3 September, approximately 23:16 UTC.
- 6 September, approximately 11:30 UTC.
- 15 September, approximately 23:16 UTC.
- 18 September, approximately 11:30 UTC.
- 27 September, approximately 23:16 UTC.
- 30 September, approximately 11:30 UTC.

Catalog endpoint: `https://catalogue.dataspace.copernicus.eu/odata/v1/Products`.

These are radar acquisition discovery results, **not six independent flood maps**. Products intersect the rectangle; complete pixel coverage, usable geometry, access/download credentials, terrain effects and flood classification remain to check. The listed dates do not coincide with the 13 September modelled daily peak; they cannot alone validate peak depth, peak extent or precise arrival time. Suitable gauge records and additional event evidence remain necessary.

The Global Flood Database ends in 2018 and cannot validate a September 2024 event directly.

### Observations, controls and thresholds

The northern RID public site responds, but no usable Kok station time series, station/reach pairing, rating curve, datum, threshold or operational release/gate history was retrieved. The guide's existing ThaiWater pilot is Bangkok–Nonthaburi, not demonstrated Kok coverage. No credentials were used. These dependencies remain open, not confirmed unavailable.

## Model check

### GEOGLOWS

Can provide discharge forecasts and historical simulations. It cannot by itself turn discharge into a local depth map, prove bank overtopping, determine which shelters flood or issue an official warning. Local skill, bias and controlled-flow influences need investigation.

### TRITON

Current upstream documentation was accessible at:

- `https://triton-ornl.readthedocs.io/latest/introduction.html`
- `https://triton-ornl.readthedocs.io/latest/simulation_setup.html`
- `https://triton-ornl.readthedocs.io/latest/configuration_reference.html`

The previously recorded `/en/latest/` paths now return a missing-version page; use the working documentation path and pin a model release rather than assuming a moving documentation site matches the tested image.

The documentation confirms full 2D shallow-water modelling, uniform Cartesian terrain grids, streamflow/runoff forcing, Manning roughness, boundaries and initial conditions. Raster inputs must share extent/resolution/alignment; supported raster inputs are ASCII or TRITON binary, not raw GeoTIFF. Output configuration can write depth alone or depth plus qx/qy and observation time series; GDAL-enabled builds can write GeoTIFF.

The local `.local/triton-pilot/` artifacts and `docs/triton-local-smoke-test.md` document a successful synthetic 200 × 200 Paraboloid run on the pinned ARM64 image. They do not establish Kok accuracy, real-domain runtime or feature/build equivalence with current docs. After Docker started, image inspection independently confirmed that the pinned ARM64 image remains installed. No Kok input bundle or run was created. QX/QY must not be labelled velocity without checking units and conversion.

A real pilot could produce depth snapshots, maximum-depth maps and point series. Arrival/duration products require documented wetness thresholds, timestep/output cadence and validation. Uncertainty maps require designed multiple runs; one deterministic run is not an ensemble probability forecast.

### Existing GRP source

- `.local/latest-app/core/river_watch.py`: exploratory reach allow-list and Bangkok-specific captured mappings.
- `.local/latest-app/api/river_outlook.py`: district summary mapping handles Bangkok and selected Nonthaburi districts; no Chiang Rai district mapping. `5701` falls through to no reach.
- No TRITON references were found in the deployed-worktree API, worker or core Python modules.
- Existing HAND practice code is separate and must not be presented as a real Kok hydraulic result.

Therefore a Kok chart/map is not automatically available merely because public inputs can be fetched. Reviewed mapping, adapters, queued execution, output packaging and UI integration remain work.

## Honest outcome by stage

| Stage | Displayable outcome | Readiness |
|---|---|---|
| Existing source context | Local RP100 scenario, shelter/village/resource locations and boundaries | Source data and active district DB counts verified; API healthy |
| Exploratory outlook | Saved model discharge chart with reach identity/freshness caveats | Public data works; Kok reach mapping and app integration pending |
| Historical TRITON research replay | Depth animation and point series, with comparisons to observed flood evidence | Blocked by prepared hydraulic inputs and independent observations |
| Operational flood forecast | Validated future depth/arrival/impact products with monitoring and uncertainty | Not ready |
| Public warning | Authorized thresholds, review and dissemination | Not authorized or implemented |

No affected-village count, flooded-shelter count, safe route, water-level forecast or future flood-arrival estimate is established by this assessment.

## Next concrete gate

Nominate a scientifically appropriate Kok corridor and historical event, then obtain/verify: (1) main-stem/tributary boundary mapping; (2) terrain/channel/structure adequacy and vertical datum; (3) event hydrographs and initial/downstream conditions; (4) independent gauge/flood observations. September 2024 is a candidate because historical model series and radar acquisitions exist, not an approved validation choice. Preserve RP100 screening unchanged and isolate any future TRITON worker.

## Evidence locations

Public responses, source-file summary and remote raster-sample results are retained in ignored `.local/kok-river-review/evidence/`. Raw contact fields and original shapefiles are not copied. The standalone preview contains no external scripts or map-tile requests. No application code, database, secrets, public contributions or operational warning state was changed.
