# Kok research input explorer

## Open the deployed page

Local app: <http://127.0.0.1:8000/kok-research.html>.

Navigation: **Live → Kok River research inputs**, or the link on River Watch. Sign in as an ADPC Hub Admin or Platform Admin. Planners and other Hub Admins cannot read this first research slice.

The input explorer displays prepared inputs, not simulation output. A separate protected report now shows an actual unvalidated 30 m TRITON experiment: use **View actual TRITON experiment and animation**, or open `/api/v1/pilot/kok-research/experiment`. See `docs/pilot/kok-triton-first-experiments.md` and ADR-0072 for the three completed research cases, assumptions, checks and reproduction.

The input layers remain:

- Candidate Copernicus surface elevation, not water depth.
- WorldCover 2021 classes, not Manning coefficients.
- Existing static RP100 scenario, explicitly separate from forecasting.
- Source locations: 20 shelters, 167 village points, 10 volunteer centres and 2 warning resources in the city research rectangle. Not whole-district or affected counts.
- Three unreviewed river candidates, with the first 72 hours of their saved run shown as discharge median/P25–P75, not a rolling forecast from now.
- Saved/exported times, source attribution and explicit scientific blockers.

No model-launch actions, public records, warning actions or AI interpretations are offered. Model runs were performed separately in isolated CLI containers; report GET requests only serve precomputed bytes. Source names appear as text, never HTML. No contact fields are packaged or served.

## Architecture annex

This is a local read-only display addition under GRP-ARC-001 v2.2 boundaries; ADR-0071 documents the decision and data-flow diagram. Existing assessment and worker architecture is unchanged.

| Boundary | Responsibility |
|---|---|
| Workstation research CLI | Grid preparation and offline raster preview reprojection/rendering |
| Managed storage | Bounded snapshot JSON and hashed PNGs, outside public web assets |
| `core/kok_research.py` | Strict snapshot schema and bounded file/hash verification; no GIS/network |
| `api/kok_research.py` | Dev feature gate, Admin and ADPC/Platform authorization, private responses |
| `web/kok-research.*` | Leaflet overlays, source controls, saved charts and research caveats |
| Future worker/model integration | Not implemented or authorized by this viewer |

`KOK_RESEARCH_ENABLED` defaults false and additionally requires `GRP_ENV=dev`. Desktop Compose enables it. Both API operations are protected and in the permission matrix. Missing/inconsistent snapshots return 404 with no partial result; other-Hub Admins get 403 when enabled. Anonymous requests receive 401. Image names are a fixed enum, never filesystem paths. Data responses are `private, no-store`.

No database changes or migrations. No source rasters are copied into the application image or public `web/` directory.

## Build the display package

From the original Mac workspace root (which contains the `.local/latest-app` deployment worktree):

```bash
/opt/homebrew/opt/python@3.13/bin/python3.13 \
  .local/latest-app/scripts/package_kok_research_view.py \
  --bundle .local/kok-river-pilot/city-research-v2 \
  --context .local/kok-river-pilot/local-context-v1 \
  --rp100 .local/data-in/floods/flood_depth_rp100/ID201_N20_E90_RP100_depth.tif \
  --output .local/kok-river-pilot/web-view-next
```

Use a fresh output folder. Input artifact hashes and context scope are checked before packaging. The previews are rendered in EPSG:3857 to align with Leaflet's image bounds; previews do not alter the prepared UTM model grid. Source image resolution and palette are documented in the package/provenance. Live forecast bytes are not fetched by this packaging command: it uses saved candidate files.

Current installed package: `.local/kok-river-pilot/web-view-v1/`, copied into the API's shared managed-data volume at `/srv/grp/data/research/kok/current/`. The directory is readable by the application user but is not publicly mounted. Future replacements should be validated off to the side and moved into place only as a complete package, not edited while being served. Any exposure-data import change requires a new reviewed context export/package; this page does not silently follow the newest dataset versions.

## Local rollout and rollback

The active source is `.local/latest-app`, now preserved on `codex/kok-triton-research-review`, based on GitHub `main` at `36fbc5d` plus the local River Watch/bank-outlook commits and Kok research implementation. Do not rebuild from the older root source. The worktree's `.local` symlink reuses ignored local artifacts and source secrets; never stage it.

Desktop Compose's build definition belongs to the **migrate** service:

```bash
docker compose -p grp-desktop \
  -f .local/latest-app/deploy/compose.desktop.yml build migrate
```

This builds the image; it does not run a migration. `build api` alone does not build an image because that service has no build definition. Recreate API only, preserving current runtime substitutions (particularly SERVIR client ID, feed publishing switches and observability configuration) through the approved launcher or equivalent environment-preserving deployment. Do not print secret values. Worker, DB and managed volumes need no recreation.

The API restart can drop in-memory Global Risk credentials; reconnect SERVIR/Global Risk if needed. GRP's local session secret and database are preserved.

Rollback: disable `KOK_RESEARCH_ENABLED` in the local Compose environment and recreate API with preserved settings, or deploy the previous API image with its matching source. Do not delete/reinitialize volumes. The package can remain private on disk while disabled.

The Dockerfile now makes `/app` source readable for the non-root application user, carrying forward the already-documented Mac file-permission fix.

## Validation evidence

17 November 2026:

- Python 3.12 offline fast/contract/golden suite: **1,329 passed, 2 PostgreSQL-only skipped**; 12 unittest subtests passed.
- Ruff clean for all touched Python files. `node --check` passed for new/shared JavaScript.
- Protected package/schema and image hashes checked using the built image.
- Real authenticated browser: three backgrounds load; three reaches each show 24 forecast rows; volunteer toggle adds exactly 10 markers; navigation works.
- 390 px phone layout has no horizontal overflow. No page errors or failed local requests. Anonymous page has no visible data and API returns 401.
- Screenshots remain ignored at `.local/kok-river-review/browser/`.
- API health `ok`; current Thailand baseline remains active; worker/database were not restarted. No Kok simulation was run.
