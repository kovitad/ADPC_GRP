# ADR-0071: Kok research viewer serves only prepared inputs

## Status

Accepted for local research display, 17 November 2026. The owner requested seeing prepared Kok data inside the real web application. This does not approve a hydraulic domain, simulation method, parameter set, public warning or production deployment.

## Decision

Add a separate **Kok River research inputs** page under Live and a link from River Watch. Display offline-prepared terrain, land cover, an explicitly separate static RP100 scenario, source point context, unreviewed model lines and saved discharge charts. Keep the first-72-hours-of-saved-run interpretation visible; never label saved data as live or as a rolling next-72-hour forecast.

The page repeatedly states that no Kok simulation has run. It does not compute exposure results, water levels, safety, arrivals, risk scores or warnings. Source point counts are for a city research rectangle, not the basin or district and not affected counts. No sensitivity raster enters a calculation.

A workstation CLI renders georeferenced previews into EPSG:3857 offline and normalizes whitelisted fields into a strict bounded snapshot. Raw rasters, contacts and arbitrary attributes are never placed under `web/`. The package resides in managed storage at `research/kok/current`, separately from immutable baseline datasets. Each image has a SHA-256 reference. API requests perform only bounded file/schema/hash reads, not GIS, network calls or TRITON execution.

Protected read-only routes:

- `GET /api/v1/pilot/kok-research`
- `GET /api/v1/pilot/kok-research/layers/{layer_id}.png`

Both require an Admin principal and either ADPC Hub Admin membership or explicit Platform Admin authority. Other Hub Admins and planners are denied. Platform Admin read access is explicit, matching the existing research pilot policy; it does not grant a planning role or create assessments. `KOK_RESEARCH_ENABLED` defaults false, and routes also require `GRP_ENV=dev`. No anonymous/public feed or machine-service access is added.

Strict snapshot models reject extra/contact fields, invalid role/owner identifiers, out-of-domain context, misleading simulation status and malformed forecast quantiles/times. Images must be fixed allow-listed identifiers, bounded PNG files matching their recorded hashes. Missing/corrupt data is withheld rather than replaced with zeros or partial results. Responses use `Cache-Control: private, no-store` and image `nosniff`.

## Architecture and flow

```mermaid
flowchart LR
    A[Saved research bundle and local context] --> B[Offline GDAL packaging CLI]
    B --> C[Managed-storage snapshot and PNGs]
    C --> D[Protected read-only API: bounded validation and hashes]
    E[ADPC Hub Admin or Platform Admin] --> D
    D --> F[Kok input explorer: Leaflet map and saved chart]
    G[Future reviewed model execution] -. not implemented .-> F
```

There are no database migrations, new queue/service, external submissions, public records, runtime GIS or model executions. Existing assessment, Live provider and worker behavior stays unchanged. Future model execution must be isolated/queued and needs a separate reviewed architecture/scientific decision; this viewer is not that integration.

## Validation and rollout

Offline tests cover enabled cross-Hub denial, dev/feature gates, private caching, schema/contact rejection, missing/corrupt image handling and path allow-listing. Both operations are in the permission matrix. Full fast/contract/golden suite passes with the new routes. Browser acceptance checks the real authenticated page, all backgrounds, context controls, saved charts and phone layout.

The local deployment uses `.local/latest-app` source, not the older repository root. Build the desktop image using the Compose `migrate` service's build definition, but do not run migrations for this change. Import the prepared snapshot into the managed volume, then recreate API only while preserving existing environment settings. Worker/database/data volumes are not recreated. Rebuilding API can clear in-memory Global Risk authentication; owner may need to reconnect that service.
