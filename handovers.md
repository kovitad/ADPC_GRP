# GRP MVP 1 Project Handover

**Updated:** 17 November 2026 (active source preserved on `codex/kok-triton-research-review`; 1,376 tests pass, 2 skip).

### New feature branch pushed for this handover

At the owner's request, created and pushed `codex/kok-triton-handover-status` from
`codex/kok-triton-research-review`, including handover commit `e4678e7` and all its
research implementation ancestors. `.local/latest-app` now uses and tracks this new
branch. PR #2 still targets the original research-review branch; this new branch does
not replace or update that PR automatically. No new PR, merge, deployment or change to
GitHub `main` was performed. The earlier branch instructions below describe the original
review context; continue current handover work on `codex/kok-triton-handover-status`.

### Session summary and next-agent checklist

The Kok River/TRITON research pilot is at the **code and scientific review stage**.
Use feature branch `codex/kok-triton-research-review` in `.local/latest-app`; do not
create a replacement from the older root `main`. Draft PR
[#2](https://github.com/kovitad/ADPC_GRP/pull/2) contains the implementation and remains
unmerged. GitHub `main` has not been changed by this session.

Completed scope:

- Protected saved-input explorer for candidate terrain, land cover, separate RP100 context,
  local source points and saved GEOGLOWS discharge.
- Offline, explicitly acknowledged TRITON research preparation/execution/analysis tooling;
  API requests never execute GIS or the solver.
- Saved simulation animation, native-cell depth inspection and Daniel's technical review
  pack, with construction steps, rendered diagrams, references and scientific data gaps.
- Plain-language guide and worldwide TRITON use-case research, preserving the distinction
  between numerical execution, independent validation and operational readiness.
- Existing local GEOGLOWS outlook / illustrated river practice and protected bank-outlook
  commits preserved in the same review branch; see ADR-0070, ADR-0071 and ADR-0072.

Validation performed before the source commit: **1,376 fast/contract/golden tests passed,
2 PostgreSQL-only skipped**; Ruff, Node native-depth checks, JavaScript syntax checks,
whitespace checks and source-only/common-secret-pattern scans passed. These are software
checks, not hydrological validation. No new tests were needed for this handover-only update.
Raw inputs, solver outputs, generated reports/PDFs, secrets and the shared `.local` symlink
remain outside Git. The root checkout's unrelated pending files remain untouched.

**Deployment caveat:** the local server was subsequently started by restarting its existing
containers. No image was rebuilt and no container was recreated. The running image has
**not been verified to match the feature branch exactly**; a running server does not prove
that the latest committed code is deployed. No migration, configuration change, fresh model
run, public warning or external data submission was performed during that restart.

Next steps, in order:

1. Review PR #2, including its combined River Watch and Kok scope; do not merge automatically.
2. When authorized, rebuild from `.local/latest-app` and recreate only affected services,
   preserving current runtime configuration, authentication settings, data and volumes.
   Do not deploy from the old root checkout or run unnecessary migrations.
3. Verify health/readiness, login, protected inputs/report, cross-Hub denial, animation,
   depth inspection, review diagrams and mobile layout against the newly built image.
4. Obtain Daniel's review of domain/reach mapping, terrain/channel assumptions, inflow,
   initial/downstream conditions, roughness and independent observations. Agree missing
   inputs and acceptance criteria before further scientific claims or broader rollout.

The results remain **unvalidated research**, not an operational flood forecast, shelter
safety determination or early-warning service. No scientific approval has been recorded.

### Local server restarted after review branch preparation

At the owner's request, started Docker Desktop and the existing `grp-desktop-db-1`,
`grp-desktop-api-1` and `grp-desktop-worker-1` containers without recreation, rebuild,
migration or configuration changes. App: http://127.0.0.1:8000/ (HTTP 200).
`/api/v1/healthz` returns `ok`; `/api/v1/readyz` returns `ready` with database check true;
login returns HTTP 303. API and database container health checks are healthy.
This restarts the existing image, not a fresh deployment of the review branch.

### GitHub integration safety and review branch

The active `.local/latest-app` worktree is now on `codex/kok-triton-research-review`,
not detached. It contains GitHub `main` at `36fbc5d`, three existing local River Watch /
bank-outlook commits, and the pending Kok research implementation. This branch is for
review; do not merge or deploy automatically. ADR-0070/0071/0072 retain their scientific
and operational limitations. No database migrations or public warning behavior are added.

The older root `main` remains untouched: one local-only commit (`75c1d2a`) and 156
remote-only commits. A non-mutating merge simulation found 21 conflicting files; do not
force-push or blindly merge it. Its committed tip is also preserved as
`preserve/root-main-before-kok-pr-20261117`. Pending active-source files and tracked root
changes have local backups under ignored `.local/git-safety/kok-research-20261117/`.
Root untracked documents remain in place. Research inputs, solver outputs, private reports,
PDFs, credentials and the `.local` symlink are excluded from the review commit.

Fresh validation in an isolated Python 3.12 environment: **1,376 fast/contract/golden tests
passed, 2 PostgreSQL-only skipped** (no configured test database); Ruff, dependency-free
Node native-depth checks and diff whitespace checks passed. Docker Desktop is not running
in this session, so deployment/browser/model checks were not repeated; earlier checks below
are historical evidence. No service restart, data upload, model run or migration performed.
Pushed source commit `2490346` to `codex/kok-triton-research-review` and opened draft
PR [#2](https://github.com/kovitad/ADPC_GRP/pull/2) against `main`. GitHub `main` was not
modified; the active worktree now tracks the remote feature branch. Next: review PR #2,
obtain Daniel's scientific review and agree missing data.

### 17 November 2026: worldwide TRITON river-use research

Owner asked which rivers can use TRITON effectively and for actual use cases. Added
`docs/pilot/kok-triton-worldwide-use-cases.md`, mirrored at original-root `docs/pilot/`, and
cross-linked the plain-language guide. Inspected full primary papers for Brays Bayou
(2021), Conasauga (2021), Gaoping/Erren region Taiwan (2025) and Neuse (2026). DOI/OSTI
records and public full text accessed read-only; downloaded research PDFs/text remain in
`/tmp`, not repository data. Original model DOI/abstract checked as background only.

Important distinctions: Brays forecast-inundation scores compare to a modelled rainfall-driven
baseline; Conasauga compares to FEMA model mapping, not full ground truth; Taiwan uses
coarse historical extent/official model comparisons with no continuous flood-level observations
and noted levee limitations; Neuse compares external remote-sensing/hand-labelled evidence,
and model rankings change by flood stage/benchmark. No claimed universal best river, blanket
accuracy or proven live warning deployment. Recommends a reviewed Kok historical replay,
local hydraulic data/observations, independent validation, then separate forecast/operations
assessment. Brays/Neuse benchmark replication is proposed only; exact data/version/licence
availability still needs checking. No model run, code/deployment change or approval. Docs-only
mirror/link/whitespace checks; existing test count is unchanged, not freshly rerun.

### 17 November 2026: plain-language TRITON guide

Owner requested a beginner-friendly Markdown explanation of our simulation and why it cannot
yet be called suitable for early warning. Added `docs/pilot/kok-triton-plain-language-guide.md`
in this active worktree and mirrored the same file in the original workspace's `docs/pilot/`.
Covers basic model/input concepts, actual six-step workflow, depth-readout interpretation,
software success versus scientific accuracy, missing local hydraulic/observational evidence,
forecast lead time versus compute time, operational responsibilities and a next-step checklist
for Daniel. Includes safe wording and references. No new model run, app/runtime change or
scientific acceptance. Documentation-only checks: mirrors identical and Git diff whitespace
clean; existing 1,376-test result is unchanged, not a fresh test run for this documentation.

### 17 November 2026: on-page methods, references and diagrams for Daniel

Owner requested reference links, build steps, model/API explanations and diagrams on the
simulation page so Daniel can review suitability, gaps and data needs. Deployed on the SAME
protected URL http://127.0.0.1:8000/api/v1/pilot/kok-research/experiment. Top section links jump
to run facts, diagrams, steps, API roles, questions for Daniel and references. Native hover,
slider and animation retained. No model rerun, API/worker/DB restart, migration or new route.

Added offline `scripts/kok_review_metadata.py` and partial templates
`kok-research-review.html` / `kok-research-review.js`. Analyzer derives facts/configuration,
input/raw-depth/code hashes from checked run evidence, not hand-entered approval. Excludes
raw execution command/environment/cookies/contacts. Metadata tests enforce completed,
explicitly unvalidated status and input provenance. Original preparation-status field remains
an immutable before-run record; execution/output checks establish actual completion.

Page now includes actual 30 m case/forcing/image/source facts, seven build steps, rendered
pipeline/domain/source/hover/API/gate diagrams, source-reference links, exact configuration
and local reproduction, and an actionable gap/data-request table. Explicitly distinguishes
GEOGLOWS HTTP discharge, offline Docker TRITON executable (NO TRITON HTTP API here), and
GRP's saved-data/report GETs. Context-only WorldCover/GRP/RP100 data are not misrepresented
as model inputs. Dated source API request was checked read-only and matches saved first
median/start date. Public documentation links checked; mutable docs not pinned-build approval.

Print/save-PDF option includes references, all technical details, commands and hashes. Local
12-page A4 test export: `.local/kok-river-review/daniel-review.pdf` (ignored). Page warns
localhost is not externally accessible, do not share cookies, no approval/sharing is recorded.
No PDF/public feed endpoint or external transmission. Daniel needs a manual PDF/local review.

Current fine-case artifacts `results-review-v3/` / `report-package-review-v3/`; v1/v2 review
packages superseded. Original run results intact. Managed private HTML/metadata pair updated,
305,557-byte HTML; pre-review backup `experiment_report.before-review-v1.{html,json}`.
ADR-0072 and experiment guide amended. Implementation remains in this detached worktree,
uncommitted; never commit `.local` symlink, model artifacts, raw data or secrets.

Validation: **1,376 fast/contract/golden pass, 2 PostgreSQL-only skip**, 12 unittest subtests;
Ruff/Node pass. Browser verified six sections, 14 reference links, four forcing rows, 28 hash
rows, source marker inside conceptual grid, mobile/no overflow, preserved raw-cell hover,
zero page/CSP errors/failed local requests; anonymous report 401. PDF text confirms all review
sections, rendered diagram labels, references, config and commands. Screenshots
`.local/kok-river-review/browser/daniel-review-{diagrams,phone}.png`. Temporary test-cookie
file removed before handover. Original-root handover also updated. Still no scientific validation.

Next: owner review with Daniel, agree actual domain/event/acceptance criteria, request missing
hydraulic and independent observation data; do not treat reading/printing as model approval.

### 17 November 2026: simulation depth on hover and tap deployed

Owner requested flood depth when pointing at the river. Added native-cell depth inspection
to the existing protected experiment report at
http://127.0.0.1:8000/api/v1/pilot/kok-research/experiment. Hover or tap shows simulated
depth, frame elapsed time and cell size/identity; slider/playback updates the selected point.
It reads actual saved 30 m grid values, NOT PNG colours or a measured gauge. Zero,
sub-colour-cutoff depth, outside-domain and unavailable states are explicitly distinct.

Changed offline analyzer plus `scripts/templates/kok-triton-research.html`, added
`scripts/templates/kok-depth-probe.js`. All positive native depths are embedded sparsely
(including <0.1 m), with actual grid transform and verified all-cells-valid flag. Pinned
Proj4 2.12.1 projects WGS84 pointer to native EPSG:32647, containing-cell lookup only,
no interpolation. Unknown/outside locations never become zero or a safety finding.
No web GIS, model rerun or new API route.

Fine-case new artifacts: `results-hover-v3/` and `report-package-hover-v3/` under
`.local/kok-river-pilot/experiments/point-inflow-30m-n004-v1/`. Original solver outputs and
results retained. Superseded hover v1/v2 artifacts remain private/ignored. Validated with
existing running-image report reader; current private report is 268,748 bytes. Replaced only
`/srv/grp/data/research/kok/current/experiment_report.{html,json}`; original pre-hover backup
is `experiment_report.before-hover-v2.{html,json}`. NO API/worker/DB restart or migration.

Validation: **1,367 fast/contract/golden pass, 2 PostgreSQL-only skip**, 12 unittest subtests.
Ruff and dependency-free Node native-cell lookup checks pass. Real browser independently
compares raw solver cells: 3.31 m at +6 h → 1.80 m at +0.5 h, 0.02 m below colour cutoff,
0.00 m dry cell, outside has no depth. Tooltip visible, mobile tap works, no phone overflow,
page or CSP errors. Screenshots `.local/kok-river-review/browser/triton-depth-hover-{desktop,phone}.png`.
ADR-0072 amended and experiment guide updated. Temporary test-cookie file deleted before
handover; original-root handover updated. Model still unvalidated, never a warning/forecast.

### 17 November 2026: actual TRITON experiments completed and animation deployed

Owner explicitly requested trying the model for research despite unresolved inputs, then
asked to continue and finish. Completed **three actual six-hour TRITON runs on real Chiang Rai
surface terrain**, not merely the synthetic example or input viewer:

| Case in `.local/kok-river-pilot/experiments/` | Grid | Uniform n | Wall time | Final saved max depth | Final simulated area ≥0.1 m |
| --- | --- | --- | --- | --- | --- |
| `point-inflow-n004-v1` | 120 m, 175×139 | 0.04 | 2.67 s | 4.905 m | 0.8784 km² |
| `point-inflow-n008-v1` | 120 m, 175×139 | 0.08 | 2.78 s | 4.909 m | 0.8784 km² |
| `point-inflow-30m-n004-v1` | 30 m, 700×556 | 0.04 | 97.83 s | 3.309 m | 1.1475 km² |

These are **uncalibrated point-inflow scenarios, NOT a Kok forecast or historical validation**.
Saved candidate GEOGLOWS 430480691 median Q = 96.7/87.8/79.5 m³/s at 0/3/6 h, with
9 h lookahead. Initially dry/zero discharge, uniform hypothetical roughness, a single interior
cell source, simplified open edges, no downstream stage, surveyed bed, other inflows or
operations. Grid/source-footprint changes confound comparison; not a convergence proof.
Original candidate-bundle scientific blockers remain unchanged. No warning/safety claims.

**Open in app:** http://127.0.0.1:8000/kok-research.html → **View actual TRITON experiment
and animation**, or http://127.0.0.1:8000/api/v1/pilot/kok-research/experiment.
ADPC Hub Admins/Platform Admins only. The input page now correctly says “Input layers, not
TRITON results”; its separate report shows the actual fine-grid run, 12 frames/30-minute
slider and Play/pause, depth legend, explicit assumptions and no-forecast label.

Implementation in this active detached worktree: new scripts
`prepare_kok_triton_experiment.py`, `run_kok_triton_research.py`,
`analyze_kok_triton_research.py`, template `scripts/templates/kok-triton-research.html`,
new fast safeguards, protected report route/core validation/permission-matrix extension.
All preprocessing/execution stays offline; GET only serves bounded hashed HTML. Default-off,
dev-only research gate and cross-Hub denial retained; private/no-store/nosniff/CSP headers.
ADR-0072 and full evidence/reproduction: `docs/adr/0072-kok-experiments-use-explicit-unvalidated-assumptions.md`,
`docs/pilot/kok-triton-first-experiments.md`. No database migrations or runtime model launcher.

Pinned model image unchanged, source revision inspected as
`8d32d83f2f8f421633c8d0b4e0ae7979ef89e9d1`. Confirmed pinned code expects hydrograph
hours (converts internally), coordinate CSVs and adds Q to one cell. Each run isolated:
no network/GRP/secrets/socket mounts, 2 CPU/2 GB/no extra swap, 2 MPI ranks, 300 s timeout,
all capabilities dropped. Exit 0/no OOM for all; 12 frames each, correct shapes/times,
all saved depths finite/nonnegative; logs/config/inputs/execution metadata/hashes retained.
Each `results/` has georeferenced TIFFs, previews, maximum-over-saved-frames and HTML.
All input/result hashes rechecked. Nominal inflow volume 1,899,720 m³; final retained minus
nominal approximately +70.18/+69.76/+19.11 m³—consistency evidence, not scientific approval.
Incomplete first coarse visualization pass is under `analysis-incomplete-v1/` (NumPy scalar
conversion fixed); completed `results/` only used. Trial containers removed; image retained.

Fine-case `report-package/` privately imported into managed storage as
`/srv/grp/data/research/kok/current/experiment_report.{html,json}`. API image rebuilt with
`compose build migrate` (build only), API alone recreated preserving prior substitutions.
Worker/DB/volumes not recreated, all nine active baseline IDs verified unchanged, health `ok`.
Previous input-viewer API image retained as `grp-api:kok-inputs-before-experiment` for rollback.
API restart may require reconnecting Global Risk; no external submissions/public warnings.

**Validation:** 1,361 fast/contract/golden tests pass, 2 PostgreSQL-only skip, 12 unittest
subtests pass; Ruff clean, JS parses. Real signed-in browser opened the app link and report,
verified six-hour frame/image change, animation advance/pause, 390 px phone/no overflow,
zero page/CSP errors or failed local requests; anonymous report 401. Screenshots:
`.local/kok-river-review/browser/triton-experiment-{desktop,phone}.png`. Temporary test-cookie
file deleted. Changes uncommitted in this worktree; do not commit `.local` symlink or data.
Original-root handover also updated.

**Next research:** owner inspect animation, then review source/reach placement, channel and
initial/downstream conditions, source-footprint/boundary sensitivity, and acquire independent
observations for a historical replay. Do not promote these runs to flood predictions.

### 17 November 2026: Kok research inputs integrated into the local app

Owner requested seeing the prepared Kok data inside the real web app. Implemented and
locally deployed **http://127.0.0.1:8000/kok-research.html**. Access via Live → Kok River
research inputs or the River Watch link. ADPC Hub Admins and Platform Admins only;
planners/other-Hub Admins are denied. This is an **input explorer, not a Kok simulation**.

- Code lives in this detached `.local/latest-app` deployment worktree (base `36fbc5d`),
  not the older original-root API source. Changes are uncommitted; do not commit the
  untracked `.local` symlink or ignored datasets/secrets.
- New protected snapshot/image routes in `api/kok_research.py`, bounded strict schema/hash
  reader in `core/kok_research.py`, page `web/kok-research.*`; permission matrix updated.
  `KOK_RESEARCH_ENABLED` defaults false and also requires dev; desktop Compose enables it.
  Explicit ADPC Admin/Platform authorization and private/no-store responses. No GIS,
  external requests or solver runs in web requests; no public feed/download route.
- Offline `scripts/package_kok_research_view.py` packages source terrain, land cover and
  static RP100 into correctly reprojected Web-Mercator PNGs. Normalized context fields
  exclude contacts/raw attributes. Viewer displays 20 shelters, 167 village points,
  10 volunteer centres, 2 warning resources inside the city rectangle—not flooded counts.
  Saved charts show three unreviewed reaches, with 24 first-72-hour values each, not
  a rolling next-72-hour forecast. Research/no-simulation caveats and blockers stay visible.
- Current package `.local/kok-river-pilot/web-view-v1/` installed privately at
  `/srv/grp/data/research/kok/current/` in the existing managed-data volume. No source data
  copied into Git/image/public web. Preparation script/tests and research-assessment docs
  from the original workspace were copied into this worktree for a coherent handoff.
- **Build trap:** `compose build api` is a no-op because API has no build definition;
  use `compose build migrate` to build the shared image, without running migrations.
  API alone recreated with prior runtime substitutions preserved (no values printed).
  Worker, database and volumes left untouched; all nine baseline IDs independently
  verified unchanged and active after rollout. API health `ok`, migration remains 0028.
- Carried forward Mac non-root permission fix: `chmod -R a+rX /app` in Dockerfile.
  API restart may clear in-memory Global Risk authentication; reconnect if needed.
- **Validation:** 1,329 fast/contract/golden tests pass, 2 PostgreSQL-only skip; Ruff clean
  on touched Python; JS parses. Real authenticated Playwright browser verified all three
  backgrounds, three reach charts, point toggle, navigation, 390 px phone layout (no
  horizontal overflow), no page errors or failed local requests. Anonymous page/API denied.
  Screenshots: `.local/kok-river-review/browser/`. Temporary test-session file deleted.
- ADR-0071: `docs/adr/0071-kok-research-viewer-serves-only-prepared-inputs.md`.
  Architecture, deployment and reproduction guide: `docs/pilot/kok-research-viewer.md`.
  Original-root `handovers.md` also updated. No migrations, external submissions, public
  records, warnings, forecast-impact scores or Kok model runs.

**Next:** owner opens page; then hydrologist approves actual Kok domain/reach-boundary
mapping and obtains independent observed event/gauge evidence, suitable channel/structure
terrain, roughness and initial/downstream conditions. Never treat RP100 as a current
forecast or auto-fill missing coefficients to make a model run.

- **12 November 2026 (evening): committed on branch `feat/geoglows-3day-infographic`** (not
  pushed; the owner pushes). Commit 1 holds the GEOGLOWS 72-hour window, the outlook
  infographic, the illustrated village and the geoglow plan and concept art. Commit 2 holds the
  protected `GET /api/v1/pilot/flood/{pilot_id}/bank-outlook` route
  (`core/flood_evidence/bank_outlook.py`), now in the permission matrix as `flood_bank_outlook`
  (401 anonymous, 200 Bangkok admin/Hub, 403 cross-Hub). Full suite: **1,292 passed, 2 skipped**,
  and Ruff is clean on the touched files. Left uncommitted on purpose because it is other work:
  the planning-chat changes (`api/planning.py`, `web/planning.*`,
  `tests/fast/test_planning_chat.py`) and the untracked docs and deliverables. Never commit
  `client_secret_*.json`. **Gaps:** ADR-0070 (`docs/adr/0070-bank-outlook-keeps-observed-level-and-forecast-flow-separate.md`)
  now records the bank-outlook decision, and the branch is pushed. The route has no behaviour tests yet,
  only the permission-matrix contract. The signed-in Admin browser check of `pilot.html` is
  still the owner's acceptance step.
- **12 November 2026 (afternoon): GEOGLOWS infographic and illustrated village, approved by the
  owner and built in.** The look was first prototyped and approved on a Claude design canvas
  (private artifact `https://claude.ai/artifact/9dfNmGKvRT5fp7YsDMzcAn`, two boards: the 3-day
  outlook from the Mekong CSV example, and the interactive village). Ported into the Pilot page:
  `web/pilot.js` adds `renderOutlook`, a trend hero with an arrow and the server's
  `rise`/`steady`/`fall` word, first → last median, and four "water glass" checkpoints. The
  glasses show the first stored median at or after window start, +24 h, +48 h, plus the last
  value, all scaled to the chart's own top. This is read from the series only, and no new
  statistic is computed. The peak dot and "rise" chip are no longer red, because red is
  reserved for errors and warnings. `web/pilot-practice.js` `renderProfile` is now an
  illustrated SVG scene in the concept-art style. It has a monotone-cubic bank through the row-4
  cell values (so it cannot overshoot), soil and grass, Thai stilt houses and trees. Water is
  filled only over cells the server marked `wet`, so `edge` cells stay dry. Unknown columns stay
  hatched. House labels and the selection ring are drawn above the water, and the fictional-data
  badge is drawn inside the SVG. New `info.*` strings are in `pilot-i18n.js` (th/en), and asset
  versions were bumped to `20261112b`. Also fixed: a pre-existing phone overflow, where the
  village grid's `1fr` let the tile map widen the page to 739 px (now `minmax(0, 1fr)`, so the map
  pans in its own box and the page is 375 px wide at a 390 px viewport); a selected cell from
  another map row now marks only its column in the side view; trend chips and the peak label are
  neutral. Validation: full suite 1,286 passed, 2 skipped, 1 failed. The failure is
  `test_permission_matrix`: the uncommitted `GET /pilot/flood/{id}/bank-outlook` route from the
  earlier bank-outlook work (`api/flood_pilot.py`, untracked `core/flood_evidence/bank_outlook.py`)
  is not in the permission matrix, which is unrelated to this UI work. `node --check` passes. The
  browser check used `.local/adhoc/river_village_preview.py` at desktop width and a real 390 px
  viewport through CDP. Screenshots are
  `.local/screenshots/geoglows-infographic-{desktop,mobile}.png`. `web/` is bind-mounted into
  `grp-main-api-1`, so the signed-in page already serves this version. Still open: the signed-in
  Admin check, matrix entry for bank-outlook, and commit (nothing committed; keep the untracked
  `client_secret_*.json` out of any commit).
- **Local ThaiWater shadow capture enabled and bounded feasibility window completed:** the ignored
  `.env` now keeps `THAIWATER_SHADOW_ENABLED=true`; the existing secret file was used without
  printing or copying its value. The `grp-main` stack was rebuilt and three read-only source pulls
  ran at a temporary five-minute cadence before restoring the configured cadence to 15 minutes.
  Both products succeeded 3/3 with immutable raw parsing: water level returned 826 national
  features and normalized 12 pilot stations across 10 districts; 24-hour rainfall returned 2,366
  national features but currently normalized only 2 pilot stations across 2 districts. The window
  stored 35 valid water-level states and 2 valid rainfall states, with zero missing configured
  measurements, corrections or future clocks. All quality flags were unreported. Rainfall bytes
  were unchanged across the three pulls, correctly creating no duplicate states after the first
  pull. Protected readiness reports `state=ok`; publication remains false and `flood.html` still
  shows health/coverage only. Khlong San has no placed water-level station. The nearest captured
  station is provider station `G23069-CPY015` (Chao Phraya 15), about 2.7 km from the district
  centroid; at the latest checked state it reported 1.25 m MSL and provider metadata said 0.91 m
  below the bank at that station, but supplied no quality flag. This is feasible as nearby observed
  station context, not enough to convert GEOGLOWS discharge to level or predict Khlong San flooding:
  the system still lacks a reviewed station-to-reach mapping, same-point rating curve, verified
  bank/datum interpretation and tide/gate/pump treatment. No public route, warning or measurement
  UI was enabled.
- **Riverside-village Pilot implementation completed locally:** the protected River Watch page now
  leads its synthetic HAND practice with a code-rendered side-view river village: fixed terrain,
  low/high banks, two fictional houses, a fixed metre scale and a horizontal water surface driven
  only by the existing 0–5 m practice control. The existing server-calculated 12 × 20 fixture still
  supplies every state, depth and count. A matching scrollable tile village supports touch/click
  and roving-arrow-key selection, keeps the chosen source cell highlighted in both views, explains
  ground/water/depth in plain Thai, hatches missing/outside cells and hides cell elevations behind
  “ดูตัวเลขแต่ละช่อง”. Rapid requests discard stale responses; a failed request retains and labels
  the last confirmed scene instead of pairing new controls with old results. The persistent badge
  reads “แบบฝึก • พื้นดินและบ้านสมมติ”. GEOGLOWS remains independent discharge evidence, but its
  existing path, Pilot chart, flood coverage copy and district-summary wording now consistently use
  a deterministic 72-hour window and net first-to-last trend. No rating curve, flood threshold,
  warning or Q-to-H link was introduced. The supplied generated artwork was inspected as concept
  reference only; it was not treated as a calibrated scene or production sprite atlas. Validation:
  full suite **1,287 passed, 2 PostgreSQL-only tests skipped**; focused Ruff, JavaScript syntax and
  whitespace checks pass. Browser QA used a secret-free ignored localhost fixture server because
  the real `http://127.0.0.1:8000/pilot.html?mode=bbt` correctly redirected the isolated browser to
  sign-in. It covered equal H/ground wording and zero wet-depth behavior, unknown hatching,
  map/cross-section selection, arrow keys, rapid changes, failed-request consistency, 390 px layout
  and reduced motion. Screenshots are in `.local/screenshots/river-village-desktop-final.png`,
  `river-village-map-final.png`, `river-village-mobile-final.png` and
  `geoglows-72-hour-outlook.png`. Remaining acceptance item:
  repeat the same browser checks against the protected Docker page in a signed-in Admin session.
- **12 November 2026 — GEOGLOWS community visual design handoff updated:** the existing
  three-day developer plan now includes a riverside-village theme, Thai lay-reader copy,
  a side-view low/high-bank and house concept, a transparent 4-by-4 tile concept sheet,
  interaction/rendering rules, accessibility and comprehension checks, and generation prompts.
  Assets are under `docs/enhancement/geoglow/assets/`. Keep the synthetic HAND practice
  separate from the 72-hour discharge outlook. Generated art is a visual reference and must be
  normalized before quantitative/atlas use. The localhost pilot redirected to sign-in, so visual
  review used the supplied screenshots and existing ADR-0037. This session delivered design and
  documentation assets. Running application/browser acceptance remains outstanding.
- **MVP 2 GEOGLOWS three-day developer plan completed:**
  `docs/enhancement/geoglow/2026-11-09_GEOGLOWS_3_Day_River_Flow_Outlook_Developer_Plan.md`
  reviews all 12 slides and notes in the latest MVP 2 story deck, the 17-page downloaded
  GEOGLOWS report, the 51-member CSV, the current prototype River Watch/HAND implementation and
  the private developer monorepo at `496c3cc`. Read-only live checks on 9 November confirmed
  `/dates`, `forecaststats` and `forecastensembles`; the REST `returnperiods` route still returns
  500. The plan defines the honest GEOGLOWS-only outcome as a reviewed-reach, deterministic
  72-hour **river-discharge outlook** (run/valid/retrieval times, median, P25–P75, peak, net trend,
  freshness and provenance), not observed live water, flood occurrence, water level, depth,
  extent, impacts or warning. It includes the Q→rating curve→H→HAND concept boundary, a worked
  three-day calculation from the downloaded Mekong/Vietnam fixture, target-monorepo modules,
  persistence/API/UI/AI contracts, staged work, tests, acceptance criteria and unresolved owner/
  hydrology decisions. No implementation or publication was authorised. Existing River Watch and
  HAND focused validation remains clean: 59 tests pass; whitespace checks pass.
- **Developer monorepo AI interaction inspected:** the private `SERVIRSEA/risk-servir-adpc`
  repository has no `main` branch; its default `master` at `496c3cc` was cloned read-only into
  ignored `.local/adhoc/risk-servir-adpc`. No source was changed and no credential was copied or
  printed. The initial report is `.local/adhoc/risk-servir-adpc-ai-interaction-review.md`. It
  confirms the reported failure is architectural, not just prompt wording: the React client
  intercepts every Thai-script message for district-only geocoding (even greetings and questions
  about an existing selection), proposed places create only a free map marker, general AI text
  cannot update structured `area_code`, backend matching strips Thai characters and cannot name
  sub-districts except by explicit UI selection, and direct shelter list/count has no deterministic
  lane. The ignored clone's dependencies were not installed and its tests were not run.
- **Planning location continuity improved:** natural-language requests such as `change the location
  to ตำบลพระลับ อำเภอเมือง จังหวัดขอนแก่น` now resolve the unique supported bilingual boundary,
  return its ID and make the browser select it explicitly instead of merely claiming that it can
  switch. Follow-ups including “how many evacuation center here” and the shorthand
  “evacuation-centre” now use that selected area's managed shelter catalogue directly, with no AI
  or Global Risk call. Ambiguous and unsupported names fail closed and ask for an exact map
  selection/full name and province. Validation: 1,285 tests pass with 2 PostgreSQL-only skips;
  focused Ruff, JavaScript syntax and whitespace checks pass. The Docker Desktop engine was not
  running, so rebuilding the stack and signed-in browser acceptance for Phra Lap remain to do.
- **Global Risk evidence stop diagnosed:** the live Chiang Yuen question trace
  `c1fd824734910fcc92d1f6be379d04d4` proves the router and MCP `assemble_pack` completed, but no
  draft ran. Stored pack `c9d3e982c985c3bc` names Chiang Yuen in target/stats, while Global Risk
  now spills its 2,533-character trace to
  `servirplatform://pack/c9d3e982c985c3bc/trace` instead of returning the inline trace list
  `check_area()` requires. GRP therefore fails closed and truthfully reports that it could not
  verify the AOI; the lookup itself did not fail. Repair requires a bounded, exact-URI MCP
  `resources/read` in the same session followed by the unchanged admin-boundary gate. Do not trust
  target/stats alone, weaken the gate or re-gather with `detail=full`. This contract repair is
  diagnosed and added to the conversation proposal but not yet implemented.
- **Exact local population/flood chat route fixed:** the reported KU THONG sub-district question
  no longer depends on the probabilistic AI router or a Global Risk AOI. When a selected or
  uniquely named supported area is asked for managed population and/or people inside the modelled
  flood extent, Planning reads that exact area's precomputed `AreaPopulationSummary` and
  `AreaFloodExposure`, preserves their source/missing-data/safety caveats, and returns explicit
  unavailable text rather than inventing zero. It bypasses stale answer cache, model allowance and
  SIG; it never promotes a sub-district to parent-district values. The local-first route now also
  recognizes impact wording such as “How badly could people there be affected if a big flood
  comes?”, resolves a confirmed full district/sub-district name back to the exact managed boundary,
  and reports the available RP100 exposure with its extent, missing-data and safety caveats.
  Global Risk is used only when explicitly requested for this class of question. A synthetic KU
  THONG regression proves its
  fixture's local totals can be returned with no model or MCP call; it is not a claim about the
  real area's values. Validation:
  1,284 tests pass with 2 PostgreSQL-only skips; Ruff, JavaScript syntax and whitespace checks pass.
  The supported Desktop launcher rebuilt the `grp-main` API/worker image; database, API and worker
  are healthy at `http://127.0.0.1:8000`, and the running API recognizes the flood-extent intent.
  Signed-in browser acceptance against the real KU THONG rows remains to do.
- **LLM-led Planning conversation proposal drafted:**
  `docs/proposals/planning-assistant-llm-tool-conversation-plan.md` records the gap between the
  current JSON router and the requested natural LLM conversation with governed internal tools.
  It proposes a bounded native Responses API tool loop rather than LangChain, keeps menus as
  optional discovery aids, separates GRP internal tools from Global Risk MCP, preserves
  deterministic fallback, and stages greeting/help, centre-list, structured follow-up, evidence
  and assessment integration. No implementation is authorized. The primary formal blocker is
  ADR-0028's unresolved AI-09 accounting decision for multiple provider calls; the plan also
  requires decisions on slow background MCP work, action confirmation, structured memory,
  provider compatibility, prompt injection and fallback behavior. It now also records the failed
  “How badly could people there be affected if a big flood comes?” follow-up and defines a human
  conversation policy: reuse validated area IDs, distinguish scenario/current/severity meanings,
  ask one focused clarification before tools, prefer exact local facts, preserve partial answers,
  and offer server-approved next steps. Product Owner and Technical Lead review questions are at
  the end of the proposal.
- **Direct evacuation-centre chat answers completed:** Planning now recognizes direct English
  requests to list evacuation centres/shelters and reads the current managed catalogue for the
  explicitly named or selected supported area instead of asking the model to rediscover local
  records. It reports source-row and distinct facility/community-label counts, collapses the
  importer's final numeric disambiguators for repeated source labels, preserves the data-gap
  distinction, and states that capacity, condition and route safety were not assessed. Cached
  model answers cannot shadow this path, ambiguous/missing areas fail closed with a selection
  prompt, and assessment/result-explanation questions still follow their existing governed paths.
  The direct path consumes no model tokens, AI-request allowance or SIG call. Validation: 1,283
  tests pass with 2 PostgreSQL-only skips; focused Ruff, JavaScript syntax and whitespace checks
  pass. Browser acceptance against the running stack remains to do.
- **Development OpenTelemetry debug tracing implemented:** `main` now groups each Planning
  question into one `grp-planning-question` trace with hashed user/session references, generation,
  MCP tool and sanitized AI/MCP HTTP observations. The allow-listed local tester receives bounded
  question, answer, instruction, prompt and recursively redacted tool summaries; every other user
  remains metadata-only and production fails closed. HTTP observations retain host/path without
  query values, status/size/duration and connect/read/write/pool timeout classes; headers, cookies,
  tokens, MCP session IDs, binary values and raw uploads are never exported. Context continuity is
  tested across async tasks and threads. FastAPI-wide tracing and W3C worker/service propagation
  remain deliberately deferred because no current AI request crosses those boundaries. The rebuilt
  `grp-main` stack has content capture on for one local allow-listed account. A synthetic
  four-observation trace was read back from GRP Evaluation in `development`; a secret canary was absent. Validation:
  1,279 tests pass with 2 PostgreSQL-only skips; tracked Ruff and whitespace checks are clean. See
  `docs/proposals/langfuse-opentelemetry-debug-tracing-plan.md` and the 9 November amendment to
  ADR-0035.
- **Main Langfuse v4 repair:** active work is now on `main`. Commit `862adca` ports the
  reviewed OTel exporter from `4d80a5a`, replacing the legacy `/api/public/ingestion` events that
  Langfuse 4.59 rejected in `events_only` mode. The Docker Desktop `grp-main` stack was rebuilt
  against the project-bound GRP Evaluation credentials. A metadata-only
  `grp-main-otel-proof` generation exported through the actual `api.langfuse.send_ai_call` path
  and was read back from `/api/public/v2/observations` with environment `development` and a trace
  ID. No model call or prompt/answer content was used. Validation: 1,271 tests pass with 2
  PostgreSQL-only skips; tracked Python Ruff and whitespace checks are clean. The broad Ruff scan
  sees pre-existing style errors only in the untracked supplied coastal starter kit. The app is at
  `http://127.0.0.1:8000` on separate `grp-main` volumes because the preserved earlier Desktop
  database is already at coastal migration `20261023_0029`.
- **Local Langfuse MCP connector helper:** `web/langfuse-mcp-connector.html` now generates and
  copies the Basic Authorization value for the GRP Evaluation Langfuse MCP endpoint without
  displaying, transmitting or storing either project key. The controls start disabled and are
  enabled only on localhost, loopback or a local file; a page CSP denies network connections.
  Successful generation clears both fields. The page then explicitly tells the user to choose
  **No sign-in**, add an `Authorization` request header, paste the generated `Basic …` value, save,
  and overwrite the clipboard. The local procedure and Claude connector settings are in
  `docs/guides/generate-langfuse-mcp-connector-locally.md`. Browser acceptance used fake keys,
  confirmed clipboard success and cleared fields; focused tests, Ruff, JavaScript syntax and
  whitespace checks pass. Do not enter real keys on a deployed host or commit/share generated
  headers.
- **Foundation/contribution kit extended through 10:** owner clarified that numbered folders are
  first for a developer's isolated Global Risk foundation and should remain reusable for a later
  governed `contribute_submit`. The local ignored kit now uses `07_evacuation_centres`,
  `08_child_sensitivity`, `09_older_person_sensitivity` and
  `10_disability_support_indicator`; every folder has data, a validated manifest and a test sheet.
  08/09 use the existing compact EPSG:4326 flood-grid quintile rasters (1.2/1.3 MiB), not the
  575–580 MiB source-native indexes. 10 retains the 65 MiB source ordinal raster and the compliant
  layer name `vulnerability_disability_class_th`. The indicators remain separate display layers,
  never person counts or an unapproved composite. Foundation loading is allowed; later public
  contribution still requires metadata confirmation, and 07 requires removal of the duplicate
  test layer first. The reproducible preparation script, Markdown and generated Word guides match.
- **Nationwide-boundary memory incident and fix:** after core activation, several Planning and
  Assessment tabs loaded all detailed district geometry concurrently. On the 909 MiB host the API
  grew to about 359 MiB, swap reached 2.7/3 GiB, synchronous request threads stalled and sign-in
  appeared frozen. There was no OOM kill or evidence of unauthorized SSH access. Restarting only
  the API restored health. The catalogue now omits geometry by default and, critically, does not
  even select it from PostgreSQL for label-only indexes. Narrow province/parent requests explicitly
  fetch full outlines; Planning's nationwide map requests a topology-preserving 0.01-degree
  PostGIS overview. Asset versions are bumped and missing geometry is handled defensively. This
  changes display transfer only; assessment geometry and pinned results remain exact. Commit
  `2f046e7` passed 1,267 tests (2 PostgreSQL-only skips), Ruff and JavaScript syntax checks, and is
  deployed. Live PostGIS verification returns all 928 district labels in 384,381 bytes/1.36 s and
  the simplified nationwide overview in 1,191,752 bytes/2.96 s. After deployment the API used
  about 105 MiB, swap fell to 206 MiB, external health answered in 0.33 s, sign-in initiation
  returned 303 in 2.0 s, current assets were served, and no new API errors appeared.
- **Resource-bounded Thailand assessment core:** the Lightsail host has 909 MiB RAM, 3 GiB swap
  and 26 GiB free. A verified 194 MiB archive (258 MiB extracted) containing the hierarchy without
  villages, DDPM shelters and six RP100 tiles is staged at `/srv/grp/bootstrap-data`; SHA-256
  `caf97d3212309a37b8750cdf0ff7d0e187f53437917cdf7fbf45fccff84c8bab`. Bootstrap 1.7.0 adds
  `--bootstrap-thailand-assessment-core`, backed by CLI `--assessment-core-only`. It imports and
  activates only boundaries, shelters, RP100 and the approved method. Vulnerability remains
  display-only and optional; volunteer, warning and village context remain visibly unavailable.
  Data Library distinguishes **Assessment core ready** from a complete release. The full installer
  is unchanged, and the two deployment profiles are mutually exclusive.
- **Production Share Data switch:** the `kovitad.com` contribution page loaded its static UI but
  every backend request returned the deliberate generic 404 because contribution availability was
  coupled to local-only Planning chat. Bootstrap 1.6.0 adds
  `--enable-global-risk-contributions`; it enables only the protected contribution MCP routes and
  in-memory session token retention, not AI, draft methods, data inspection or Planning chat.
  Defaults remain false. Existing Hub-role, CSRF, validation, duplicate-name, rate-limit, audit and
  no-blind-retry controls remain. Users must sign out/in after deployment. Deployment verification
  may use **Check** but must not confirm/send: this Global Risk instance may auto-approve globally.
- **Developer call guide:** `docs/guides/call-global-risk-assemble-pack-from-grp.md` gives the
  direct MCP `assemble_pack` arguments, authenticated background GRP API contract, polling flow,
  stored-pack/`refresh=true` behavior and commit-pinned GitHub links to every relevant GRP source
  location plus the upstream Global Risk repository. It distinguishes upstream AOI/exposure/risk
  trace lines from GRP's own trace and warns that the quoted Phaya Thai result reused a stored pack.
- **Clean local main deployed:** a separate clean `main` worktree at `15b1224` was rebuilt with
  `scripts/docker-desktop.ps1` for `kovitad.janlakhon@adpc.net`, reusing the existing ignored local
  configuration and data without touching the dirty pilot checkout. Database, API and worker are
  healthy at `http://127.0.0.1:8000`; the Platform Admin and ADPC Hub already existed, SERVIR auth
  is configured and the protected camera relay is enabled. A direct camera-250 check from the new
  API container currently fails with BMA `RemoteProtocolError`, confirming the provider outage is
  external rather than a stale local build. ThaiWater shadow remains disabled in this local run.
- **Camera pilot exception approved:** the Product Owner approved in-page camera pictures on the
  temporary Lightsail pilot, including BMA Traffic and other already-supported municipal snapshot
  cameras. Bootstrap 1.5.0 adds the explicit `--enable-camera-relay` switch while the repository
  default remains false. The protected relay keeps the existing registry allowlist, per-person and
  upstream limits, transient in-memory handling, attribution and `no-store`; it does not publish,
  retain or analyse pictures. The API may retrieve BMA's picture over HTTP, but signed-in browsers
  receive it through GRP's same-origin HTTPS route, so there is no mixed-content embed.
  District-summary Word generation may include up to four credited BMA Traffic or allow-listed
  municipal snapshot pictures and stores no copy; video-only sources are not converted into stills.
  Deploy the next successful immutable image with the new flag, then browser-check one BMA Traffic
  camera, one supported municipal snapshot camera and both kinds of Word summary. The first remote
  test exposed why a fresh Lightsail camera session failed while localhost could still work:
  BMA changed its canonical home path so `/index.aspx` now returns 404, while `/` returns 200 and
  sets the required session cookie. The relay now initializes at `/`; a real bounded check fetched
  camera 184 as a 14,998-byte JPEG. Validation before this follow-up: **1,265 passed, 2
  PostgreSQL-only tests skipped**; Ruff, Bash syntax and whitespace checks pass.
- **Public pilot feeds deployed:** the Product Owner confirmed provider publication was discussed
  and approved for the temporary pilot. ADR-0068 adds a fail-closed, rate-limited, database-only
  ThaiWater latest-observation feed at
  `/api/v1/public/flood/bangkok/government-observations/feed.json`; the existing PM2.5 feed remains
  `/api/v1/public/aq/sea/feed.json`. Image `sha-3985efd` is deployed and both anonymous endpoints
  return 200: ThaiWater has 143 latest pilot observations and PM2.5 has 351 province forecasts.
  The general flood feed and Global Risk submission remain off. ThaiWater remains separate from
  warnings, confidence and calculations. Caddy's CSP now permits the pinned Leaflet CDN and OSM
  tiles; the previous policy blocked map startup and left the flood page layout empty. A subsequent
  OSM “Access blocked” tile exposed the global `no-referrer` mismatch with OSM's usage policy;
  Caddy now sends only the public origin via `strict-origin-when-cross-origin`, never paths or query
  values. `deploy/LIGHTSAIL_REDEPLOY.md` provides copy-safe, single-line commands because line continuation
  and `sudo` handling in the Lightsail browser terminal caused repeated operator confusion.
  `docs/pilot/2026-10-07_Claude_Desktop_Public_Feed_Test_Prompt.md` now provides copy-ready,
  one-attempt-only Claude Desktop prompts for normalized PM2.5, ThaiWater and a separately named
  direct-upstream PM2.5 diagnostic, plus read-only preflight, status checks and post-submit
  questions. The direct source keeps forecast times at the top level, intentionally exposing the
  generic reader's validation/order/staleness behavior for a team issue report. The guide now
  separates declared product cadence, HTTP cache duration and Global Risk's previously observed
  six-hour fetched-copy cache. It handles auto-approval, timeout ambiguity and failed validation
  without retries or public answer receipts. It also includes a comprehensive Bang Sue risk-pack
  report prompt that separates district flood exposure, incident reports, pilot-wide ThaiWater
  observations and province-level PM2.5 context while requiring timestamps, units, lineage, cache
  state and localization gaps. Its cadence table also includes the previously approved
  `bangkok_flood_districts_live` contribution and prominently marks its expired tunnel/currently
  disabled permanent route so an old cached result is never presented as live. At the owner's
  request it includes one separately named Lightsail diagnostic submission, plus strict gates
  before any future `...live_v2` replacement. The diagnostic was run once: endpoint preflight 404,
  then Global Risk declined it after about 9.9 seconds with the exact `generic_json` HTTP 404
  problem. Nothing was stored, approved, retried or published; the old contribution was untouched.
  Production header inspection afterward showed the host still serves `Referrer-Policy:
  no-referrer`, proving the `d29b465` OSM map-header fix exists on `main` but was not applied to
  Caddy on the host. Rerun bootstrap with the next approved immutable image, then require
  `strict-origin-when-cross-origin` externally before retesting map tiles. At the owner's request,
  ADR-0069 now adds `--enable-public-flood-feed`: it enables Floodboard pulls and the district
  route together, but the anonymous route returns `503 FLOOD_FEED_NOT_READY` until a successful
  roads snapshot supplies `checked_at`, `as_of` and `valid_until`. This prevents 56 unfetched zero
  rows from being accepted as a live feed.
- **Today:** Stage 0 shadow capture and the protected readiness endpoint are now proven against
  three real local ThaiWater pulls over about 48 minutes. A metadata-only CLI now makes stored
  shadow windows repeatably auditable. An internal four-page Word briefing now explains the actual
  observations for a lay reader, including a Dusit worked example. Live now shows the protected
  ThaiWater shadow capture state and pilot-wide station/district coverage in its source table,
  without measurements. The persistent switch remains false. There is still no measurement
  API/UI, confidence change, watch or warning. Generated assessment-summary DOCX files now carry
  the Global Risk receipt-bound hazard-map URL as a real clickable hyperlink; the URL is omitted
  when there is no published receipt. The local Global Risk issue brief now also records the
  auto-approved-feed retirement gap, the tested public feed URLs/statuses, the cadence-versus-cache
  discrepancy, and a proposed operational health catalog. A companion MCP platform-tools guide now
  records the governed tool sequence, tool-specific client rules, contribution lifecycle, confirmed
  issues, observability, regression tests and release gates in the ignored issue-pack folder and the
  owner-requested `06Oct2026` handoff folder. An illustrated beginner DOCX now explains MCP versus
  APIs, Claude Desktop versus a custom host, where model/tool/presentation quality comes from, and
  how to trace and benchmark the client with Langfuse in a deployment pipeline. A reviewed plan now
  stages a reversible AWS free-tier trial at `servir-risk.kovitad.com`: immutable GHCR image, Caddy
  HTTPS, swap/resource gates, a protected PM2.5 read and controlled 6-hour ThaiWater shadow window
  before any national baseline import. Bootstrap now records the permanent feed base address while
  both anonymous publication switches remain explicitly false. The container workflow now publishes
  `main` and immutable seven-character SHA tags only after the complete `CI` workflow succeeds for
  that exact main commit. The Ubuntu bootstrap has explicit `--small-host`, callback client-ID and
  interactive ThaiWater-shadow options, so no key belongs in GitHub or shell history. PM2.5 public
  redistribution still waits for the AQ Tracker licence/credit confirmation; no ThaiWater
  measurement feed is approved. The first real Lightsail migration exposed a dedicated-Compose
  capability bug: the entrypoint transferred its mode-0700 tmpfs directory to UID 10001 before
  copying secrets, while `CAP_DAC_OVERRIDE` was intentionally absent. It now populates the
  root-owned tmpfs, transfers each file, and transfers the directory last; a regression test pins
  that order. The failed first run created only the internal database volume and can be resumed by
  rerunning bootstrap with the corrected immutable image. While tracing that path, `.env.example`
  was corrected to point the ThaiWater key
  at the entrypoint's non-root `/run/grp-secrets` copy; a deployment regression test enforces that
  every runtime secret-file setting uses the tmpfs copy. The owner provisioned the 1 GB Lightsail
  host and pointed `servir-risk.kovitad.com` at its static IPv4. The first bootstrap created swap,
  installed Docker/Caddy, pulled the image and started PostGIS, then stopped safely at migration on
  the entrypoint error above. The corrected image then deployed successfully over HTTPS and made a
  real shadow pull: 795 national water-level records yielded 12 new pilot observations, and 2,071
  national 24-hour-rainfall records yielded 131. API/database/worker remained healthy on 1 GB RAM
  with no restart or OOM. Callback client registration then succeeded, but Admin provisioning found
  a second privilege-boundary issue: `docker compose exec` defaults to image user root and bypasses
  the entrypoint's `gosu`; root intentionally lacks permission to UID-10001's mode-0400 tmpfs files.
  Bootstrap now runs all CLI commands inside an existing API container explicitly as `10001:10001`.
  OAuth sign-in and protected UI acceptance remain next; public feeds remain off. The Docker Desktop
  stack was then rebuilt
  with the supported launcher and SERVIR sign-in was
  restored and browser-proven for the ADPC Hub Admin account.
- **ThaiWater access:** the Product Owner reports HII confirmed the website API key is public for
  everyone. It is now stored only in ignored local `.env`/Desktop secret files and was accepted by
  TWA. Never print, commit or return it.
- **Branch/deployment:** the AWS pilot is deployed from direct `main` releases at
  `servir-risk.kovitad.com`; use the newest successful immutable GHCR SHA, never the moving `main`
  tag. The local development checkout may still be on `pilot/river-watch-and-bangkok-flood` with
  user-owned changes; do not discard or mix them into an operational hotfix.
- **Next agent:** read Section 0, "7 October: first AWS Lightsail deployment and live ThaiWater
  pull", first.

**Repository:** <https://github.com/kovitad/ADPC_GRP>

**Delivery status:** The complete Thailand Hub bootstrap is implemented and proven against the
real local bundle. `python -m grpcli.bootstrap install-thailand` hashes all nine supported source
collections, queues them in dependency order, waits for the worker and activates one compatible
immutable release. The successful local release contains **77 provinces, 928 supported districts,
7,436 supported sub-districts, 10,303 shelters, 8,199 volunteer centres, 1,533 early-warning
resources, 80,397 village points, RP100, and separate child, older-person and disability display
layers**. Re-running the installer reuses completed imports and safely retries only failed,
unpublished jobs. The Data Library shows the activation state of every source. The assessment and
Planning selectors now group one exact **Recommended · Ready** shelter version above clearly
labelled previous versions, with bilingual title, record count and short immutable version ID.
The current real shelter version is `a18b19dd` (`grp-shelters/7`, assessment-ready, 10,303 records); on 28 September the older identical copies, including `61a17773`, were deleted from the sandbox (Section 0).
It correctly maps the delivered `สถา` column to facility name, `สถ_1` to supporting unit and `รอง`
to capacity. A fresh Chiang Yuen assessment `01a0d226-8c97-7278-8b2e-f4f1cd947e71` completed with
all nine real names, including `อบต.นาทอง`; older versions remain immutable for reproducibility.

Claude's `claude/vibrant-tesla-5iarzt` through `12a3fa7` is integrated by reviewed merge `2ecc733`.
This includes the bounded background SIG queue, lookup timeout cleanup, resilient profiler,
baseline-loader support reference, label-length guard and safer Docker reset. The merge preserved
the user-owned untracked planning documents. Its shelter-field ADR originally reversed two
truncated Thai columns; that was corrected against the real source and proven by re-import and a
fresh assessment. The nine-source installer remains the deployment path for the complete release.
**457 tests pass, 2 PostgreSQL-only tests skip, Ruff is clean, and the local API/database/worker
stack is healthy.**

**Latest planning integration fix:** short assessment labels are no longer sent directly to SIG.
The selected catalogue boundary supplies administrative level, province and country (for example,
`KANTHARAROM District, SI SA KET, Thailand`), while the returned SIG AOI must still pass the exact
area gate. The decision panel now reports area-scoped volunteer centres, early-warning resources
and villages, exposes the three local vulnerability rasters as display-only context, and shows
reported shelter capacity/supporting-unit details. Volunteer contact fields are excluded from map
API responses. Supporting context never changes a locked assessment or creates a risk score.
For Kanthararom, the current local data resolves to 34 evacuation centres, 18 civil-defence volunteer centres, no
early-warning resource records and 175 village locations; the three national vulnerability
indicator maps are available as display context.

**VM deployment readiness:** both Ubuntu modes now carry the data workflow. The shared-host
launcher uses ignored `.local/data-in`; the dedicated staging Compose mounts
`/srv/grp/bootstrap-data` read-only at `/srv/grp/data-in` for API/worker. The dedicated bootstrap
accepts `--admin-email` plus `--bootstrap-thailand-data`, provisions the Platform Admin/ADPC Hub,
runs the installer, and prints its status. Worker raster scratch is disk-backed at `/srv/grp/tmp`
rather than the previous 64 MB in-memory `/tmp`. This is implemented and Compose/shell validated,
but has not yet been executed on the staging VM or pushed from the current branch.

**Implemented point-data decision:** `.local/data-in/evacuation_centers` contains three different operational
point sources, not three interchangeable shelter files: 10,303 shelters, 8,199 civil-defence
volunteer centres and 1,533 early-warning resources. They are imported as three explicit,
independently versioned roles. Only shelters appear in the assessment input selector; volunteer
centres and early-warning equipment are separately labelled optional map layers. See
[`docs/preparedness-point-data-design.md`](docs/preparedness-point-data-design.md).

**Multi-level planning implementation:** the administrative delivery contains 77 province, 928 district
and 7,436 sub-district polygons from edition `2025-10`. District and sub-district are now
user-selectable levels inside one version-pinned hierarchy. The importer derives the Thailand
country outline from the 77 provinces because the delivered `nation` file contains only Samut
Songkhram; the original file is retained for provenance and never presented as national coverage.
The 80,397 village records remain point context, not boundaries. When GRP analyzes a sub-district,
optional SIG evidence remains parent-district-wide context; its totals are never disaggregated or
combined. See
[`docs/multi-level-boundary-planning-design.md`](docs/multi-level-boundary-planning-design.md).

**Thailand Hub bootstrap implementation:** ADR-0022 defines importing the complete ~2.1 GB Thailand source
tree from a checksum-pinned external bundle during deployment: boundaries/hierarchy, all three
preparedness-point roles, RP100 and three separate vulnerability rasters. Source bytes stay out of
Git/images/database. An idempotent CLI validates, converts and activates one compatible baseline
release for the ADPC Hub; future Hub uploads remain immutable explicit overrides. The hierarchy,
three point roles, RP100 and three vulnerability display conversions are now implemented and
activated locally. `release.yaml` authority metadata, admin-settings export/apply and production
Hub-local approval remain next.
The local bundle
becomes the primary planning evidence, while SIG is optional for missing schools/hospitals/roads,
documents/feeds and explicit cross-Hub/public exchange. A demo database may be rebuilt without a
backup after exporting only allow-listed admin/Hub/AI/approved-recipe configuration; secrets remain
in protected files. See
[`docs/thailand-hub-bootstrap-data-plan.md`](docs/thailand-hub-bootstrap-data-plan.md).

**External flood scenarios:** the supplied runbook itself names only regional RP100, but the
reviewed SIG implementation at `6479521` registers JRC regional RP10, RP20, RP50, RP100, RP200 and
RP500 layers (no RP25). ADR-0023 treats these 1 km, 2016-11 layers as optional district-wide
screening, discovered from live capabilities and fetched with an exact `assemble_pack` hazard.
They are not local assessment inputs and their counts are not merged with ADPC RP100. A read-only
lookup creates no receipt; `ui_embed(hazard_map)` remains behind explicit public-record confirmation.
See [`docs/adr/0023-sig-return-period-layers-are-external-screening.md`](docs/adr/0023-sig-return-period-layers-are-external-screening.md).

**Handing over:** first execute the reviewed shared-SIG proof in [`docs/shared-sig-contribution-e2e-plan.md`](docs/shared-sig-contribution-e2e-plan.md). The local preview proved file compatibility only; it did not write to the shared service. Before the external write, replace the placeholder direct URL and confirm the licence, vintage, source-name mapping and repeated-coordinate decision. Then record one real contribution ID, test its contributor-only preview, obtain SIG review, prove `live=true`, and repeat `assemble_pack` as a fresh user. Do not retry a timed-out submit blindly and do not send the raw Shapefile or contact fields. In parallel, restart Docker Desktop only if its CLI is still unresponsive, rebuild API/worker, sign in again, then run the local Data library → Planning browser acceptance. Production Hub-local ownership/approval is still deferred. The Ubuntu launcher still needs its first host execution.

The three point roles and multi-level hierarchy are now implemented. Keep volunteer centres and
early-warning resources out of the evacuation-place selector, and never expose volunteer `TEL`,
`FAX`, `EMAIL` or full address. Villages remain point context rather than boundary coverage. The
next data-governance work is a signed release manifest, production Hub approval and a generic
role-aware upload flow; browser boundary uploads remain behind the existing upload security gate.

For the next deployment-data slice, add the secret-free signed/approved `release.yaml` authority
manifest on top of the runtime byte inventory; do not copy `.local/data-in` into Git or the
container image. The three vulnerability rasters are registered separately and remain display-only
until DEP-07 supplies an approved calculation method. Add the allow-listed admin settings export/apply command
before rehearsing a destructive blank-database reset. The no-backup rule applies only to this
rebuildable demo, not production.

For additional return periods, implement ADR-0023 after recording the live risk-pack capability
fixture. Offer only layers reported live, under **External SIG screening**. The likely requirement
is RP20 and RP50, not RP25. Keep local shelter assessment on the imported RP100 until approved local
RP20/RP50 rasters and methods exist.

**Baseline:** `GRP-ARC-001` v2.2. The secure copy `2026-09-15_GRP-ARC-001_MVP1_Solution_Architecture_Specification_v2.2.docx` is at the repo root and ignored by Git. On top of it sit the ADRs and product-owner decisions in Section 6.

> **Start here if you are a new agent:** read Sections 1, 3, 4 and 10, then `AGENTS.md`. Do not merge `experiment/planning-chat`. Do not store secrets, and do not print the `.env` values.

---

## 0. Start here (sessions of 24 September-7 October 2026)

### 7 October: approved temporary public pilot feeds

- The owner confirmed that publication was discussed with the providers and approved for this
  temporary pilot. ADR-0068 records the bounded decision; it is not automatic approval to submit a
  Global Risk contribution.
- ThaiWater now has an anonymous latest-valid-observation contract. It publishes current pilot-area
  station values, units, datum, coordinates, agency attribution and freshness only. It excludes the
  key, raw responses, internal hashes and history. It remains operational evidence, not a warning.
- Repository defaults remain off. Deploy with `--enable-thaiwater-shadow` and
  `--enable-public-pilot-feeds` to capture ThaiWater and enable both ThaiWater/PM2.5 public routes.
- The empty flood-page layout also exposed a Caddy CSP mismatch: production blocked Leaflet from
  `unpkg.com` before `flood.js` initialized. The policy now permits that pinned CDN and OSM tiles.
- Validation: full suite **1,263 passed, 2 PostgreSQL-only tests skipped**; Ruff and `bash -n` pass.
- Deployment completed with image `sha-3985efd`, checkout `3985efd`, bootstrap 1.3.0 and healthy
  database/API/worker. External checks returned 200 for health and both public feeds. ThaiWater
  returned 143 latest pilot observations (about 89 KB); PM2.5 returned 351 forecasts (about 122 KB).
  Both advertise `Cache-Control: public, max-age=300`. The production CSP also contains the
  approved Leaflet and OSM sources.

### 7 October: first AWS Lightsail deployment and live ThaiWater pull

#### Current external state

- The owner created an AWS Lightsail Ubuntu **24.04.4 LTS AMD64** instance named `global-risk`
  with **1 GB RAM, 2 vCPUs and 40 GB SSD**, attached a stable public IPv4 address, and created the
  GoDaddy `A` record `servir-risk.kovitad.com`. Do not add an `AAAA` record until IPv6 is deliberately
  configured. Lightsail allows inbound SSH, HTTP 80 and HTTPS 443; PostgreSQL 5432, FastAPI 8000 and
  Docker ports remain private.
- DNS now resolves publicly. Caddy obtained a valid certificate automatically. The static website
  returns HTTP 200, `/api/v1/healthz` returns `{"status":"ok"}`, public `/readyz` returns 404,
  anonymous protected PM2.5/ThaiWater requests return 401, and the anonymous PM2.5 route remains
  deliberately off with 404.
- The application/database/worker stack is running image
  `ghcr.io/kovitad/adpc_grp:sha-3150954`. The database is healthy, API binds only to
  `127.0.0.1:8000`, and all three containers reported zero restarts and `OOMKilled=false`.
- Resource measurements after the complete stack started were 909 MiB total RAM, 578 MiB used,
  331 MiB available and 58 MiB of 3 GiB swap used. After the first ThaiWater capture they were
  586 MiB used, 322 MiB available and 69 MiB swap used. This passes the bounded trial gate but is
  not production capacity. Stop and resize if normal use causes OOM, repeated restarts, health
  failures or continuously increasing swap.
- ThaiWater shadow capture is enabled at a 15-minute cadence. The root-owned key is only at
  `/srv/grp/secrets/thaiwater_api_key`, mode `0600`; the entrypoint copies it to a container-only
  tmpfs. The first AWS pull succeeded without logging values or credentials: water level returned
  795 national records and 12 new pilot observations; 24-hour rainfall returned 2,071 national
  records and 131 new pilot observations. This is shadow evidence only—no public measurements,
  warning, confidence change or Global Risk contribution.
- A callback-specific public PKCE client was successfully registered for
  `https://servir-risk.kovitad.com/api/v1/auth/callback`. The ID is stored persistently at
  `/srv/grp/data/servir_client_id` and configured in `.env`; it is non-secret but should not be
  copied into prose unnecessarily. `/api/v1/auth/login` now redirects correctly to the SERVIR
  staging issuer with the exact callback and MCP resource audience.
- Platform Admin/ADPC Hub provisioning is the remaining deployment step. It stopped on the second
  permission issue below. The email variable was unset by the caller's command block; prompt for it
  again. No account or Hub was partially created by that failed CLI invocation.

#### Release and CI behavior

- The owner chose direct updates to `main` for these deployment hotfixes. Do not ask for another PR
  during this live bootstrap unless the owner changes that decision.
- `.github/workflows/container.yml` now runs only after the complete `CI` workflow succeeds on the
  exact `main` commit. It checks out `workflow_run.head_sha`, then publishes `main` and an immutable
  seven-character SHA tag. Never deploy `main`; copy the SHA tag shown by the successful container
  run. The GHCR package is public at
  <https://github.com/kovitad/ADPC_GRP/pkgs/container/adpc_grp>.
- `6cfa1e0` was the first merged deployment release. Its image reached migration but failed on the
  first secret-copy bug. `3150954` contains that fix and is the currently running image.
  `074ca2a` fixes the second `docker compose exec` issue. At this handover update its CI/image may
  still be running; check GitHub Actions and deploy the newest successful immutable tag, not an
  assumed tag.
- The browser-based Lightsail terminal did not execute the script directly reliably even after
  mode `0755`; `sudo bash /srv/grp/bootstrap/bootstrap-ubuntu.sh ...` works. The owner also prefers
  no shell line-continuation backslashes. Use one-line commands or a Bash array pasted as one block.
- The bootstrap is idempotent. Reruns preserve `/srv/grp/secrets`, `.env`, the PostGIS volume,
  Caddy configuration/certificate and `/srv/grp/data`; they fast-forward a clean checkout, apply
  migrations, and restart API/worker. Never delete `/srv/grp`, the Compose database volume or
  secrets to recover from these errors.

#### Two privilege-boundary defects found and fixed

1. **Secret tmpfs ownership order (`fd6d43a`).** Dedicated Compose drops all capabilities except
   `CHOWN`, `SETGID` and `SETUID`. The old entrypoint created `/run/grp-secrets` as UID 10001 mode
   `0700` and then tried to copy into it as root. Because `CAP_DAC_OVERRIDE` is intentionally absent,
   migration failed with `install: cannot stat '/run/grp-secrets/database_url': Permission denied`.
   The fix keeps the directory/files root-owned while copying, transfers each file to 10001, then
   transfers the directory last. Do not weaken host secret permissions or add broad capabilities.
2. **Existing-container CLI user (`074ca2a`).** The entrypoint's `gosu` changes only the main
   process; Docker's image user remains root. `docker compose exec api ...` therefore bypassed the
   privilege drop. Root lacks access to UID-10001's mode-0400 tmpfs file, so Admin provisioning
   failed reading `/run/grp-secrets/database_url`. Bootstrap and its runbook now add
   `--user 10001:10001` to all Admin/bootstrap CLI commands executed in an existing API container.
   Migration uses `docker compose run`, enters through the entrypoint and was already correct.

Regression tests pin both boundaries in `tests/fast/test_staging_deployment.py`. Keep the least-
privilege model; do not “fix” either issue with `chmod 644`, world-readable secrets,
`privileged: true` or `CAP_DAC_OVERRIDE`.

#### Exact continuation after the `074ca2a` image succeeds

1. Download the updated bootstrap again because the host copy is the old, already-running shell
   program; updating the checkout during a run cannot change that process:

   ```bash
   sudo curl -fsSL https://raw.githubusercontent.com/kovitad/ADPC_GRP/main/deploy/bootstrap-ubuntu.sh -o /srv/grp/bootstrap/bootstrap-ubuntu.sh
   ```

2. Read the existing client ID into a shell variable and prompt for the Admin email. Do not print
   either or save the email in Git:

   ```bash
   SERVIR_CLIENT_ID=$(sudo cat /srv/grp/data/servir_client_id)
   read -r -p "Platform Admin email: " GRP_ADMIN_EMAIL
   ```

3. Rerun the updated bootstrap with the newest successful immutable image, domain, small-host
   option, client ID and email. A Bash array avoids line continuations:

   ```bash
   deploy_command=(sudo bash /srv/grp/bootstrap/bootstrap-ubuntu.sh --deploy-mode image --image ghcr.io/kovitad/adpc_grp:sha-<new-sha> --domain servir-risk.kovitad.com --small-host --servir-client-id "$SERVIR_CLIENT_ID" --admin-email "$GRP_ADMIN_EMAIL")
   "${deploy_command[@]}"
   unset SERVIR_CLIENT_ID GRP_ADMIN_EMAIL
   ```

4. Require successful `bootstrap-platform-admin` and `ensure-hub`, then open
   `https://servir-risk.kovitad.com`, complete SERVIR sign-in, and verify the exact person, Platform
   Admin flag and ADPC Hub Admin role. Check Planning, Data Library, Live and the protected
   government-observation status. Anonymous access must remain denied.
5. Recheck `free -h`, container restart/OOM state, API health and worker logs. Let the planned
   six-hour ThaiWater window run only with a named monitor, then disable capture and execute the
   metadata-only analyzer with explicit UTC bounds. Do not display or publish measurements.
6. Test the protected PM2.5 endpoint after sign-in. Keep `AIR_QUALITY_FEED_PUBLIC=false` until AQ
   Tracker redistribution/licence and credit wording are confirmed. Keep both Global Risk public
   feed submissions blocked until the approved-feed retirement/version issue is resolved.
7. Defer the 2.1 GB Thailand baseline import. HTTPS, authentication, live-source behavior and
   free-tier resource measurements must pass first. See
   [`docs/pilot/2026-10-06_AWS_Free_Tier_Deployment_Plan.md`](docs/pilot/2026-10-06_AWS_Free_Tier_Deployment_Plan.md)
   for all acceptance and resize gates.

### 6 October: Global Risk live-feed issue pack

- The owner-requested issue folder is `.local/data-out/global-risk-platform-issues/` (ignored local
  output). Its main brief is ready to share with the Global Risk team; a separate checklist makes
  future feed/release testing repeatable.
- Findings were revalidated against `SERVIR-AI/global-platform` commit `acc7b9d` (5 October). The
  AQ Tracker public URL is the good reproducible example: 351 anonymous province rows, one
  document-level forecast time and highest-PM2.5-first order.
- Confirmed platform gaps: no document-to-record field mapping or relevance sort; `valid_until` is
  returned but not enforced; generic feeds inherit a six-hour monthly-data cache; empty lists are
  failures; generic JSON/CSV queries support `limit` but no lookup filters; risk-pack selection uses
  hazard but not country/place; live receipts lack selected-row bytes/hash; approved feed specs
  have no contributor version/repoint workflow.
- The brief explicitly recommends retaining anonymous fetches rather than accepting contributor
  secrets. No upstream code was changed, no public switch was enabled and nothing was submitted.

### 6 October: local live-feed examples

- The owner-requested guide is at
  `.local/data-out/live_feed/GRP_Live_Feed_Examples.md` (ignored local output). It gives complete
  Share data form values for serving PM2.5 through a permanent ADPC GRP domain, a generic direct
  JSON example and the deployment/external-read checklist.
- It records why ThaiWater cannot be submitted directly: Global Risk fetches anonymously while the
  source requires a key, and shadow access does not establish public redistribution, retention,
  freshness or measurement-display approval. It sketches a future GRP adapter but labels the route
  and manifest as nonexistent and not approved.
- Follow-up against `docs/adhoc/AQ Tracker API_ Brief for AI2 Agent Pilot.docx` distinguishes the
  keyed `mapclient` API from AQ Tracker's separate anonymous province response, which GRP already
  calls. A live check returned 351 rows, top-level-only forecast time and highest-first ordering.
  Direct Global Risk use would lose per-row freshness and return the cleanest tail by default, so
  GRP currently adds per-row time/expiry/category and reverses the order. Prefer the source directly
  once AQ Tracker makes those changes and confirms redistribution/credit wording.
- The local anonymous PM2.5 route currently returns HTTP 404 as designed because the public switch
  is off. A permanent public base URL, route switch, outside read, AQ Tracker redistribution/credit
  confirmation and explicit send approval are still required. No route was enabled and nothing was
  contributed.

### 6 October: table contribution Check feedback restored

- The owner reported that **Share data → Table → Check** appeared to do nothing. API logs showed the
  authenticated page/list calls but no preview POST from that click, so Global Risk had not received
  anything and this was not a silent contribution failure.
- Check now immediately disables itself, says `Checking…`, marks the form busy and keeps an inline
  live status beside the button. Success, validation problems, duplicate names and request failures
  all end with visible inline text; the old top-of-page banner remains supplementary. Clear also
  clears stale checked state. Assets are versioned `20261006a`.
- A browser acceptance with a mocked local API selected Table, entered a complete CSV table, clicked
  Check, observed the POST, inline completion message and exact-manifest confirmation; nothing was
  sent. **522 focused contribution, permission and browser-contract tests pass**; Ruff, JavaScript
  syntax and whitespace checks are clean. Reload the real signed-in page and repeat with the owner's
  draft; inspect the now-visible message before any confirmation/send action.

### 6 October: ThaiWater shadow health shown in Live

- ADR-0067 adds **ThaiWater government observations (shadow)** to Live's existing source-coverage
  table. It reads only the protected ADR-0066 status endpoint; the browser never contacts ThaiWater.
- The row shows capture state plus each product's pilot-wide station count, covered-district count
  and age of the last stored pull. English and Thai labels distinguish water level from 24-hour
  rainfall.
- It returns no measurement values, district averages or map layer and explicitly says publication
  is not approved. It changes no incident, confidence, watch or warning. Replays do not borrow live
  status, and a failed optional request does not break the flood page.
- Validation: **1,254 passed, 2 PostgreSQL-only tests skipped**; 503 focused ThaiWater, permission
  and browser-contract tests passed; Ruff, JavaScript syntax and whitespace checks are clean.
  `web/` is bind-mounted in the healthy Desktop stack, but the signed-in row still needs a browser
  check and reload for the `20261006a` assets.

### 6 October: 3D Planning experiment removed

- The owner rejected the optional perspective-map experiment after the first signed-in view mixed
  poorly with Planning. Commits `184b692` and `5f14f19` fully revert it, including MapLibre,
  OpenFreeMap, the controls, tests and ADR-0067. Planning is back to its prior 2D Leaflet behavior.
- Do not resume 3D work. Continue with the gated ThaiWater work described below instead.

### 6 October: Bangkok observation data briefing

- The owner-requested Word briefing is at
  `deliverables/thaiwater/ThaiWater_Bangkok_Observation_Data_Brief_2026-10-06.docx`. It is an
  internal, untracked deliverable; do not publish or treat it as evidence that display or
  redistribution rights are approved.
- The four-page document explains the two products and field meanings in plain language, lists all
  six retrieval records with lineage, summarizes Bangkok coverage, shows the ten districts with
  the most station examples, and explains limitations and recommended next review.
- Bangkok in the three-pull sample has 8 water-level stations across 7 districts (23 stored states)
  and 122 rainfall stations across 49 districts (235 stored states). Provider quality is
  unreported for every observation.
- Dusit was selected as the worked example because it is tied for the most combined station
  examples and includes both products: 2 water-level and 5 rainfall stations, with 15 stored states
  shown individually. The document explicitly explains that the wide water-elevation range is not
  flood depth and must not be compared across stations without datum/hydrology review.
- The briefing repeatedly states that it is a short exploratory shadow sample, not a warning,
  district average, threshold, safety finding or approved public product. Rain does not prove
  flooding and no value is inferred where a station is absent.
- Validation: the DOCX opens through `python-docx`, its ZIP package is valid, Word successfully
  opened and repaginated it as four pages, and its extracted tables/text were reviewed. This work
  changed no code, database, API, UI or capture setting.

### 6 October: metadata-only ThaiWater window analysis

- `core/flood_evidence/thaiwater_analysis.py` and `python -m grpcli.thaiwater analyze` review a
  selected stored retrieval window without contacting ThaiWater or returning measurement values.
- The JSON report covers fetch outcomes/cadence, distinct raw responses and changes, feature and
  missing-measurement counts, station/version churn, corrected station-times, observation lag,
  clock states, provider-quality coverage and area-coverage counts. It explicitly records
  `publication_approved=false`, `contains_measurement_values=false` and
  `network_requests_made=false`.
- Missingness fails closed: if a successful fetch's retained raw object is missing or invalid, the
  aggregate is `null`, not zero. Correction detection includes an original state before the chosen
  window when its correction arrives inside the window.
- The real three-pull window from `02:00Z` through `03:10Z` reports three successful attempts per
  product, no configured missing measurement, no corrected station-time, no future clock and no
  reported provider quality. The report is local and ignored under
  `.local/thaiwater-shadow-analysis.json`.
- This slice adds no API/UI, source call, background capture, assessment input, confidence effect,
  watch or warning. Persistent capture remains disabled. The CLI was exercised against the real
  three-pull PostgreSQL/storage window and returned the documented metadata-only result.
- Validation: **1,253 passed, 2 PostgreSQL-only tests skipped**; Ruff and whitespace checks are
  clean. Commit `e687475`; the Desktop image was rebuilt with the supported launcher, API/database
  are healthy, the worker is running, the CLI passed again from the rebuilt worker image, and the
  signed-in browser remained on Planning after reload. Longer observation, origin mapping,
  licence/retention and hydrology/product decisions still gate a measurement layer.

### 6 October: local SERVIR sign-in restored

- The running API had been started without `SERVIR_AUTH_CLIENT_ID`, although the ignored local
  client-registration file existed and OIDC discovery was reachable. This caused every
  `/api/v1/auth/login` attempt to return `?auth=unavailable`.
- Re-running `scripts/docker-desktop.ps1` rebuilt and recreated the stack through the supported
  path, injecting the existing client ID without printing it. API, worker and database started;
  `/api/v1/healthz` returned HTTP 200.
- Browser acceptance completed with `kovitad.janlakhon@adpc.net`: SERVIR password sign-in returned
  to `/workspace.html`, showed Kovitad Janlakhon as an active ADPC Hub Admin, and remained signed in
  after a reload. Data Library and Planning both loaded from the signed-in navigation with the
  active baseline visible and no browser console errors. The interactive browser session is
  `grp-login`.
- Full post-capture validation: **1,249 passed, 2 PostgreSQL-only tests skipped**; Ruff and
  whitespace checks are clean. The focused ThaiWater/permission run passed 478 tests. Code/report
  stabilization is commit `54e6742`; the bounded third-capture analysis is commit `5a165c1`.
- Do not start this Desktop stack with raw `docker compose up`; use the launcher so local auth and
  other configuration are passed correctly.

### 6 October: first real ThaiWater shadow captures (latest; read this first)

- Full report:
  [`docs/pilot/2026-10-06_ThaiWater_Shadow_Capture_Report.md`](docs/pilot/2026-10-06_ThaiWater_Shadow_Capture_Report.md).
- The confirmed website key is in ignored local configuration only. Both approved endpoints
  returned HTTP 200. Never print or commit the key; do not move it into URLs or API responses.
- The live v2 envelope is `{meta, data}` with `meta.updatedDate=null`, not the older
  `{result: "OK", data}` fixture shape. The strict adapter now recognizes and validates both
  envelopes; arbitrary `data` objects and invalid metadata still fail closed.
- Migration `20261005_0028` is applied to the running Desktop PostgreSQL database. Controlled
  captures succeeded at `02:17Z`, `02:22Z` and `03:05Z`; the persistent switch is false and cadence
  is 15 minutes. API, database and worker are healthy.
- First pull: 798 national water-level features produced 12 pilot stations/states; 2,944 rainfall
  features produced 125 pilot stations/states. Second pull: water changed to 800 features and added
  10 new pilot states; rainfall bytes were identical and added zero, proving idempotence. The third
  pull had 799 water features/11 new pilot states and 2,963 rainfall features/118 new pilot states.
- Final stored totals are 33 water-level states and 243 rainfall states. Rainfall gained one new
  Department of Bangkok station (126 station identities; 94 sub-districts); this was not a metadata
  change. Every national feature in all three pulls had a parseable measurement. There are no future
  clocks or corrected duplicate station/time states. Provider quality flags are absent for every
  placed observation, which must not be interpreted as good quality.
- Coverage is sparse for water level (7 Bangkok and 3 Nonthaburi districts) and broad for rainfall
  (49 Bangkok and 3 Nonthaburi districts), but **neither product has a station in Bang Bua Thong
  (`1204`)**. Never infer local values from adjacent stations.
- Exact origin deduplication remains blocked: Floodboard retains `bma_sensor`/`bma_dds` lineage but
  no normalized originating station code, while ThaiWater has provider station IDs/codes. Do not
  count nearby records as independent corroboration.
- A post-commit logging-only `DetachedInstanceError` was found after the first successful storage
  pass. `worker/main.py` now snapshots log fields while ORM rows remain attached; the second capture
  logged both products successfully.
- `scripts/docker-desktop.ps1` now passes the repository `.env` explicitly to Compose interpolation.
  Previously the key secret was copied but `THAIWATER_SHADOW_ENABLED` remained false because
  Compose resolved implicit `.env` relative to `deploy/`.
- Next: collect a longer reviewed shadow window only when deliberately enabled; define per-product
  display freshness; resolve sensor origins; and obtain licence/retention review. Do not add a
  measurement layer until these gates pass, and do not build a watch without hydrology approval.

### 6 October: ThaiWater readiness read contract

- ADR-0066 adds the protected endpoint
  `/api/v1/pilot/flood/{pilot_id}/government-observations/status`. It uses the existing pilot
  membership rules and reads the database only; a web request never contacts ThaiWater.
- `core/flood_evidence/government_observations.py` reports capture/credential readiness, each
  product's latest attempt and success, raw SHA-256 lineage, feature/state counts, latest observed
  and retrieval times, clock/quality counts, and latest-version station coverage by worker-derived
  district/sub-district, originating agency and identity basis.
- The endpoint returns no measurement value and explicitly reports `publication_approved=false`.
  It calculates no area average and changes no incident, confidence, watch or warning. Replays
  return `not_available_in_replay` rather than borrowing live evidence.
- States distinguish `capture_disabled`, `credential_missing`, `awaiting_first_fetch`, `ok`,
  `degraded` and `offline`. Key presence is a boolean; key value/path/headers are never returned.
- At implementation time neither ignored secret location contained a key. The key was later added
  locally and the controlled-run results are documented in the section above.
- Tests cover read-model lineage/counts, no measurement field, disabled/missing/awaiting/failure
  states, and the full role/Hub permission matrix. Full validation: **1,246 passed, 2 skipped**;
  Ruff and whitespace checks are clean. No user-facing browser test is needed because this slice
  adds no UI.
- This gate has now run locally; see the section above and the capture report. Measurement display
  remains blocked by the documented coverage, quality, origin and time-window questions.

### 6 October: ThaiWater Stage 0 shadow capture

- Commit `03aa63b` implements the first architecture slice under ADR-0065 and is pushed to
  origin. It deliberately makes no operator-facing UI change.
- `core/flood_evidence/thaiwater.py` strictly parses TWA map responses for water level and 24-hour
  rainfall, stores every attempt/raw response through the existing fetch ledger, and normalizes
  only stations spatially inside the Bangkok/Nonthaburi pilot.
- Migration `20261005_0028` adds `hydro_station_version` and `hydro_observation`. Station metadata
  changes create versions; repeated observation states are idempotent; corrected states remain in
  history. Source administrative labels are retained separately from worker-derived GRP district
  and sub-district codes.
- `THAIWATER_SHADOW_ENABLED` is false by default. The worker reads
  `THAIWATER_API_KEY_FILE`, applies a configurable 15-minute cadence, 20 MB caps and existing
  bounded timeouts. Docker Desktop copies `THAIWATER_API_KEY` from ignored `.env`, but enables
  capture only when explicitly requested.
- Missing sentinels/nulls create no numeric observation; malformed responses fail closed; negative
  rain is refused; observations over five minutes ahead are retained as `clock_status=future` and
  are not approved for current-state use.
- No key was present when Stage 0 was implemented, so no TWA request was issued. Stage 0 itself
  added no API or UI; the later ADR-0066 endpoint exposes health/coverage only, with no measurement,
  map-layer, incident-confidence, watch or warning effect.
- Stage 0 validation at implementation was **1,239 passed, 2 skipped**; the later readiness and
  live-capture changes have their current validation in the newest section above.
- **Current UI impact: none.** Live, Planning and Assessments have no ThaiWater marker, layer,
  card, watch or confidence change.
- Key configuration, migration, three-pull capture, schema inspection and the health report are now
  complete locally. Remaining order: collect a longer deliberate shadow window; resolve origin
  identity and licence/retention; approve per-product freshness and station display semantics; then
  consider a protected station-measurement contract and separate **Government observations** layer.
  Do not build a GRP watch until the data-science/hydrology workshop chooses its exact target,
  threshold, action, labels and acceptance metrics. Public warning remains a later gate.

### 6 October: multi-source early-warning proposal

- Proposed architecture:
  [`docs/pilot/2026-10-05_Thailand_Multi_Source_Early_Warning_Architecture_Proposal.md`](docs/pilot/2026-10-05_Thailand_Multi_Source_Early_Warning_Architecture_Proposal.md).
  It is a workshop/design input, not approval to issue public warnings or implement an unvalidated
  flood-risk score.
- Keep sources separate by meaning: Floodboard is observed/reported impact; ThaiWater is
  consolidated government observation and attributed provider warnings; GEOGLOWS is river-flow
  forecast; Longdo is rain/radar context; RP100 is a planning scenario; officer/CCTV reviews are
  labels. The same BMA sensor arriving through two channels is one evidence family.
- Proposed flow: bounded worker adapters → immutable raw-fetch lineage → canonical observations,
  forecasts, impacts, official-source warnings and static context → origin-aware deduplication →
  worker spatial placement and time-window features → deterministic rules → human publication
  gate. A later calibrated model uses the privacy-safe research archive and reviewed labels.
- First product is an internal **GRP operator watch**, not a statutory warning: source unavailable,
  rapid rise, verified near/above-bank level, measured road flooding, observed heavy rain,
  GEOGLOWS river rise and relayed official-source warning. Every watch names its rule/version,
  evidence, times, freshness, quality and expiry.
- Data-science stages: profile sources; shadow deterministic rules; event-based retrospective
  validation; experimental calibrated nowcast; then operational promotion. Required measures
  include event recall, precision, false alarms per area/month, lead-time distribution, Brier
  score/calibration, availability and subgroup performance. Random row splits and accuracy alone
  are explicitly rejected.
- The document includes a Mermaid flow chart, canonical data contracts, feature/label plans,
  publication ladder, 22 workshop decisions, 90-day delivery plan and acceptance gates.
- Owner-reported access update: HII confirmed the website key is public and available for everyone.
  ADR-0064 and the ThaiWater research plan now permit bounded shadow capture, while keeping the key
  value out of Git/logs and retaining licence, cadence, training and redistribution gates.

### 6 October: ThaiWater/HII research complete

- Commit `a616af8` records the initial research and phased plan:
  [`docs/pilot/2026-10-05_ThaiWater_HII_Integration_Research_and_Plan.md`](docs/pilot/2026-10-05_ThaiWater_HII_Integration_Research_and_Plan.md).
  Integration gate: ADR-0064. It is pushed to origin.
- The current TWA application has a public Swagger UI and technically relevant rainfall,
  river/canal level, discharge, gate/weir, Bangkok road-flood/flow, flood-product and CCTV
  contracts. Data calls without credentials return 401. The browser application's embedded
  `x-api-key` was not copied, recorded or reused.
- The initial research found no documented external-use process, API data licence, attribution,
  quota, rate-limit behavior, retention right or redistribution right. The later owner-reported
  HII confirmation clears public-key use for bounded shadow capture, but not those other rights.
- HII's separate CKAN API exposes 36 open-data packages. All carry an ambiguous
  “Creative Commons Attribution Non-Commercial” label without a licence URL/version. Actual
  water/rain archives are openly browsable, but July 2026 was the newest non-empty monthly folder
  found on 5 October, so they are historical/replay candidates rather than Live feeds.
- Actual resource validation found 11 Bangkok stations (10 water level, one rainfall) and three
  Nonthaburi stations (two water level, one rainfall) in the mixed open station inventory; none is
  labelled Bang Bua Thong. The monthly water station metadata also has more row values than its
  header, which must fail closed rather than be silently remapped.
- Next actions are to retain the HII confirmation, document endpoint cadence/quota and terms, and
  implement a minimal worker-only shadow capture plus catalogue parser/coverage spike. Neither may
  appear as live evidence initially.
- Shadow capture must use separate source/observation/retrieval times, quality and clock
  validation, station versioning, conservative freshness, stored replay, and unavailable/stale UI.
  Rain and forecasts never prove flooding; every higher evidence use needs a product-specific
  decision.

### 6 October: sub-district rollout complete

- Completed all seven steps in
  [`docs/pilot/2026-10-05_Subdistrict_Level_Plan.md`](docs/pilot/2026-10-05_Subdistrict_Level_Plan.md).
  The decision is recorded in ADR-0063.
- Commits, oldest first: `4655969`/`101cf2e` (area API and tests), `a73f007` (Planning
  picker), `a380c09` (Planning scope), `e48d682` (Planner live scope), `7362878`
  (Assessments), `8051223` (Live picker/filter), then `e0de28b` (browser checks, ADR and
  handover).
- Browser-checked signed in on the desktop stack at 1,440 px and 390 px:
  - Planning selects Khlong Sam Prawet with Bangkok › Lat Krabang context and switches between
    whole district and this sub-district;
  - Assessments shows Bangkok › Lat Krabang district › Khlong Sam Prawet sub-district;
  - Live restores `?area=1011&subdistrict=101103`, filters map/cards/incidents, and shows parent
    totals. Khlong Sam Prawet and all six Lat Krabang sub-districts produced distinct counts.
  No browser console errors were seen. A phone-width Planning action-row overflow found during the
  check was fixed.
- Validation: **1,222 passed, 2 skipped (1,224 collected)** after the final browser adjustments;
  Ruff, JavaScript syntax and whitespace checks are clean.
- The Docker rebuild was attempted but package download DNS retries exceeded ten minutes. To make
  the Python API changes live for browser acceptance, `api/flood_pilot.py`,
  `core/flood_evidence/areas.py` and the captured area JSON were copied into the API container and
  that container was restarted. **Run `scripts/docker-desktop.ps1` again when package networking
  is healthy** so the image itself contains the final commits. `web/` remains bind-mounted live.
- After the API-container restart, the owner briefly saw the sign-in-unavailable screen. It was
  transient. The SERVIR client ID is set, OIDC discovery resolves from the container,
  `/api/v1/auth/login` returns the AuthKit authorization redirect, and a clean headless browser
  reached the SERVIR **Sign in** page. Retry the login route directly if an old `?auth=unavailable`
  URL is still open; do not replace or print the stored client configuration.
- Both public feed switches report `false`. The unrelated untracked owner deliverables were left
  untouched. The 27-commit sub-district series was subsequently pushed through `3a2767f` and the
  branch was synchronized before the ThaiWater research began.

### 5 October: end-of-day summary

#### State of the machine

- **Docker Desktop stack:** up and rebuilt with `scripts/docker-desktop.ps1`, so the images
  include today's code. `web/` is a live bind mount.
- **Still running for the owner's Global Risk test:**
  - `scripts/feed-test-address.ps1` (relay on port 8090, plus a Cloudflare quick tunnel);
  - test address: `https://establishment-boot-jump-music.trycloudflare.com`;
  - the public routes are switched **on** (`AIR_QUALITY_FEED_PUBLIC` and `FLOOD_FEED_PUBLIC`).

  When the owner has finished testing: stop the script (Ctrl+C, or end its process), then run
  `.\scripts\docker-desktop.ps1` without those variables to switch the routes off.
- **Tests:** 1,206 pass and 2 skip; Ruff is clean. If a full run ever hangs, run with
  `-p no:cacheprovider`. One hang on 5 October did not repeat that way.

#### Commits on 5 October (oldest first, none pushed)

| Commit | What | Record |
| --- | --- | --- |
| `9850bdf` | Live flood feed for Global Risk: protected route, public route behind a switch, feed-only relay | ADR-0052 |
| `5958f80` | Record of the first Global Risk test: auto-approved, cannot be withdrawn | test plan |
| `51e64f0` | Top bar grouped into Live, Share data, Admin and the person's menu | nav plan |
| `6f7c586`, `c36871b` | Share data → Live feed: from this platform or another source, with Test the feed | ADR-0052 |
| `91d8bb0` | Office lock files untracked and ignored | |
| `692736e` | Southeast Asia PM2.5 republished from SERVIR-SEA's public feed | ADR-0061 |
| `6c7a119` | Feeds tested before preview and send; cards show "already sent" and outside reads | ADR-0052 |
| `ce16cca`, `a38097a` | PM2.5 test mode through a temporary address, under a `_test<n>` name | |
| `12957ef` | `residency` sent with every feed (Global Risk declined the first PM2.5 test without it) | |
| `ec35afa` | Planner map icon system | ADR-0062 |
| `2167a2a` | One map standard on every map page (`web/map-symbols.js` and `.css`), plus "you are here" | ADR-0062 amendment |
| `f526496` | Mixed clusters show their two main symbols, not a folder-like glyph | ADR-0062 |

#### On Global Risk now (the deployment auto-approves; nothing can be withdrawn by us)

- **`bangkok_flood_districts_live`** (contribution `47b51ee65c4659f9`). It points at a closed
  tunnel, so it serves stale data, then declines.
- **`sea_pm25_province_forecast_test1`.** The first attempt was declined (missing `residency`,
  now fixed). Whether the owner re-sent it is not recorded here: check
  `contribute_status()`. Once the test tunnel closes, it will also point at a dead address.
- Both names go in the maintainer note
  (`docs/pilot/2026-10-05_Global_Risk_Maintainer_Note_Feed_Repoint.md`). Add the PM2.5 test name
  before sending.

#### Owner actions

1. **Push the branch:** `git push`.
2. **Finish the PM2.5 test, then say so,** so the tunnel can be closed and the routes switched off.
3. **Send the maintainer note,** with both feed names.
4. **A permanent public host** (Lightsail, 2 GB RAM and 60 GB disk, static IP). Set
   `GRP_PUBLIC_FEED_BASE_URL` there, and the platform feeds become sendable.
5. **Ask the AQ Tracker team (SERVIR-SEA):**
   - confirm we may republish their feed, and the credit line;
   - add a per-row time and a lowest-first sort, so Global Risk can read their feed directly.
6. **Decide two wording questions** from the icon pack:
   - keep "N/A — no data" (the owner's 25 September choice, enforced by a test) or switch to
     the pack's "Unable to assess";
   - align the centre cards' "Lower mapped flood exposure" with the pack's "Not exposed under
     the selected scenario".
7. **Signed-in browser checks:**
   - the grouped menu;
   - Share data live feeds;
   - the Planner icons, clusters and "you are here";
   - the flood page pins;
   - the Assessments and Data preview maps.

#### Search and selected area (added late on 5 October)

- **Search a point of interest** (for example "Big C Wong Sawang"):
  - the map flies to street level and drops a red, named pin;
  - the district the point sits in is found from the district shapes and selected;
  - a "Near …" card lists live items within 1 km, nearest first, with "Show live data here".
- **The selected district or sub-district is now obvious:** a white-cased navy outline, the rest
  of the map lightly dimmed, and its name in readable case.
- **Search spelling is still OpenStreetMap's.** "big c wongsawang" finds nothing, while "Big C
  Wong Sawang" or the Thai name works. Forgiving Thai search needs a **Longdo Map** key (the rain
  key is refused for search).

#### Sub-district level (planned and decided late on 5 October)

- **Plan:** `docs/pilot/2026-10-05_Subdistrict_Level_Plan.md`.
- **The data is there:** 7,436 sub-districts with shapes (180 in Bangkok, 52 in Nonthaburi), and
  sub-district population and exposure for 7,255 areas (none for Bangkok). Assessments already
  run on sub-districts.
- **Gaps:**
  - Planning hides the level switch and dead-ends at sub-district level;
  - search does not find sub-districts in other districts;
  - the live layer rolls a sub-district up to its district;
  - the live page has districts only.
- **Decided:**
  - a click selects the sub-district and its district;
  - the default scope is the sub-district;
  - live counts what is inside, with the district total;
  - the order is Planning, then Live, then Assessments.

#### Next to build

1. Longdo Map search on the server, once the owner has a Longdo Map key.
2. Symbols for volunteer centres and early-warning resources (none in the icon pack yet).
3. An air-quality page, which turns on the Live ▾ entry. Then a Planner PM2.5 layer and a line in
   the district summary.
4. The earlier queue, still open:
   - retry the Nonthaburi OSM capture;
   - the camera check;
   - W3 DDPM reports.

### 5 October (evening): Planner map icon system (ADR-0062)

- **What:** the owner's icon pack (`docs/enhancement/GRP_Map_Icon_UX_Pack_v1.0`) on the Planner
  map:
  - shape is the feature, colour is the source, and a ring and badge are the assessment status;
  - every live point is a keyboard-focusable pin with a tooltip and an accessible name;
  - one shared cluster group shows the dominant symbol, or for a mixed cluster its two main
    symbols overlapped (the first neutral glyph looked like a folder; fixed in `f526496`), and
    points on one spot spread out (spiderfy);
  - legend rows are grouped, with the map's symbol, a short name, the source, the count and an
    "i" button for source, date and limits;
  - the status legend uses the same symbols.
- **Kept:** the owner's 25 September "N/A" wording instead of "Unable to assess".
- **Every map page now uses the same library** (`web/map-symbols.js` and `.css`): Planning, the
  flood pilot, Assessments, Data preview, Data inspector and River Watch. It sets the base map,
  the boundary style and the pins. Planning also has "you are here" after "Use my location".
- **Not yet:**
  - symbols for volunteer centres and early-warning resources;
  - a signed-in check.
- **Also running:** the PM2.5 test address (`scripts/feed-test-address.ps1`), started for the
  owner's Global Risk test. Close it and run `.\scripts\docker-desktop.ps1` to switch the public
  routes off afterwards.

### 5 October (later): menu, live-feed contributions, air quality (ADR-0061)

- **Global Risk test.** The flood districts feed was submitted through a temporary tunnel with
  the owner's yes. The deployment **auto-approves**, so it went live for everyone and cannot be
  withdrawn:
  - contribution `47b51ee65c4659f9`;
  - receipt `25e8f83c33fa518f`.

  The tunnel is now closed and the public switch is off.
  `docs/pilot/2026-10-05_Global_Risk_Maintainer_Note_Feed_Repoint.md` is a draft asking the
  maintainers to remove or re-point the feed; the owner sends it.
- **Top menu** (`51e64f0`):
  - Planning;
  - Assessments;
  - Live ▾, built from a pilot registry in `web/grp-common.js`;
  - Share data ▾;
  - Admin ▾;
  - the person's own menu (My access, Sign out);
  - ☰ on narrow screens.
- **Share data → Live feed** (`6f7c586`):
  - "From this platform" lists GRP's feeds, or says why one cannot be sent (no
    `GRP_PUBLIC_FEED_BASE_URL`, or the route is switched off);
  - "From another source" takes any JSON feed, and "Test the feed" reads it like Global Risk,
    through a pinned public address;
  - temporary tunnel, private and credentialed URLs are refused.
- **Air quality** (ADR-0061). AQ Tracker has a **public feed with no key**. GRP republishes it
  with the time on every row, worst last, and an indicative US EPA category:
  - routes: `GET /api/v1/air-quality/sea/latest` (protected) and
    `/api/v1/public/aq/sea/feed.json` (404 unless `AIR_QUALITY_FEED_PUBLIC`);
  - on 5 October 2026, Global Risk's own reader returned Nonthaburi 94.7 and Bangkok 83.1 µg/m³
    as the worst.
- **Live feed contributions finished:**
  - a feed is tested the way Global Risk reads it, on preview and again on send, so a dead
    address or an empty list never reaches Global Risk;
  - feed names share the dataset namespace with tables;
  - each "From this platform" card says whether GRP already sent it, and when its public route
    was last read from outside (in memory, since the API started);
  - "Fix and send again" works for feeds;
  - an approved feed shows `feeds_query("<name>")`.

  The districts feed sent through the MCP on 5 October is not in GRP's own records, so its card
  will not say "already sent". Global Risk's gate still refuses the name.
- **Test mode for the PM2.5 feed** (`ce16cca`):
  - the PM2.5 card in Share data has "Test it on Global Risk now";
  - `scripts/feed-test-address.ps1` switches the public routes on, starts the relay (which now
    also serves `/air-quality/feed.json`) and a quick tunnel, then prints the address;
  - a tunnel address is accepted only in test mode, under a `_test<n>` name.

  On 5 October the test address answered from outside: 351 provinces, sorted, with Nonthaburi and
  Bangkok the worst.
  The first send was declined for a missing `residency`; fixed in `12957ef`. The test feed stays on Global Risk after the tunnel closes; add its name to
  the maintainer note.
- **Next:**
  1. a permanent public host (Lightsail with a static IP), then share the flood districts and
     PM2.5 feeds from Share data;
  2. ask the AQ Tracker team to confirm redistribution and the credit line, and to add a per-row
     time and a lowest-first sort, so Global Risk could read them directly;
  3. an air-quality page, then flip the Live menu entry from "soon";
  4. send the maintainer note.

### 5 October: the live feed for Global Risk (ADR-0052)

- **Stack:** Docker Desktop had stopped at about 22:58 UTC on 4 October. It was restarted on
  5 October and rebuilt with `scripts/docker-desktop.ps1`, so the copied fixes are now in the
  images. 4.4 GB of memory was free.
- **Built:**
  - `core/flood_evidence/feed.py`;
  - the protected route `GET /api/v1/pilot/flood/{pilot_id}/feed.json`;
  - the public route `GET /api/v1/public/flood/{pilot_id}/feed.json`, which is 404 unless
    `FLOOD_FEED_PUBLIC=true`;
  - `grpcli/feed_relay.py`, which serves `/feed.json` only.

  Tests: `test_flood_feed`, `test_feed_relay`, the permission matrix and the public-route test.
- **Real data:** 65 incidents and 56 districts, 67 KB.
- **Checked against Global Risk's own code** at `a8a43c2`: the validator passes both manifests,
  and `generic_json` sorts by our timestamps. The manifests were fixed so `as_of` is mapped into
  `fields`, and they now cover Bangkok and Nonthaburi.
- **Next:** follow `docs/pilot/2026-10-05_Live_Feed_MCP_Test_Plan.md`. Each step needs the
  owner's yes at the time:
  1. install `cloudflared`;
  2. switch the public feed on;
  3. open the tunnel;
  4. stage the districts feed;
  5. run `feeds_query`, `assemble_pack(pack="risk", place="Bangkok", hazard="flood")` and
     `publish_answer`;
  6. withdraw.
- **Hosting:** a permanent feed needs a static IP. Lightsail with 2 GB RAM and 60 GB disk fits
  the whole stack (measured at rest: about 400 MB of memory, an 850 MB database and 5.9 GB of
  stored files). 1 GB or less fits a feed-only host.

### 4 October (evening): Nonthaburi, the Planner map and GEOGLOWS in the summary

Branch `pilot/river-watch-and-bangkok-flood`, **not pushed**: the owner runs
`git push -u origin pilot/river-watch-and-bangkok-flood` (the agent's push was blocked).
1,149 tests pass, 2 skip; Ruff is clean.

#### Commits this session (oldest first)

| Commit | What | Record |
| --- | --- | --- |
| `3f8eb43` | Nonthaburi live sources validated, and the expansion planned | `docs/pilot/` validation |
| `219bd01` | Live pilot extended to Nonthaburi (56 districts) with Pak Kret's 52 public cameras | ADR-0057 |
| `5ae53e6`, `f51d4b6` | Layers button fixes: a cached page, and a selector shared with the chat picker | ADR-0058 |
| `010f24d` | Planner "Live layer": 13 switches, one per source, all off by default, whole area | ADR-0058 |
| `defd13b` | District summary section 7: GEOGLOWS river outlook, labelled exploratory, in English and Thai | ADR-0059 |
| `01f4e3d`, `833d2f9` | Camera points could not be clicked; points are now SVG panes above the district shapes | ADR-0060 |
| `6f8818e` | One map dock (Layers, Details, Run) replaces the floating cards | ADR-0060 |

#### What the owner can see now

- **Planner map:**
  - Layers → "Live layer (Bangkok, Nonthaburi)", with 13 switches: roads with flooding reported,
    five report kinds, OSM facilities, DDPM centres, four camera providers and district outlines.
  - A click on any point opens its card in the dock's **Details** tab. Stacked points show a
    pick list.
  - The dock folds with `»` or Esc. Layers sections fold and are remembered.
  - Phones get a bottom sheet.
- **District summary (Word, English and Thai)**, nine sections:
  1. At a glance
  2. Map
  3. Evacuation centres
  4. People
  5. Global Risk evidence
  6. Live reported flooding, with bmatraffic pictures
  7. River outlook (GEOGLOWS, exploratory)
  8. What this cannot tell you
  9. Sources and versions
- **River outlook coverage:**
  - 28 of 50 Bangkok districts (their River Watch main reach);
  - Nonthaburi: 1204 uses the Bang Bua Thong canal, and 1201, 1202 and 1206 use the Chao Phraya;
  - other districts get a one-line gap.
- **Checked on real data on 4 October:**
  - Bang Phlat: falling, peak about 8,312 m³/s;
  - Bang Bua Thong: rising, peak about 1.2 m³/s.

#### How the running stack was updated (no rebuild)

- **Memory is tight** (about 1.4 GB free), so no image rebuild. `core/` and `api/` were copied
  into `grp-desktop-api-1` (and the worker where it mattered) with `docker cp`, then the
  container was restarted.
- **`web/` is a live bind mount**, so page changes need only Ctrl+F5. The page version tag is now
  `?v=20261004g`.
- **Rebuild the images** with `scripts/docker-desktop.ps1` when memory allows, so the copied
  files become permanent. Never use a raw `compose up`: it drops `SERVIR_AUTH_CLIENT_ID`.
- **Sign-in:** one "Sign-in is temporarily unavailable" screen on 4 October was a transient
  failure to reach the AuthKit staging issuer. The settings were intact and the next attempt
  signed in.

#### Owner actions

1. **Push the branch** (command above).
2. **Signed-in browser checks.** None of today's Planner changes has been checked signed in:
   - the dock;
   - a camera card under a selected district;
   - the pick list;
   - the district profile in Details;
   - the Run tab;
   - a summary download with section 7;
   - the Live layer switches.
3. **Send the drafts:**
   - the Floodboard credit note;
   - the Global Risk maintainer questions;
   - the BMA addition;
   - the Pak Kret request;
   - the Nakhon Nonthaburi feed request.
4. **Decide:**
   - D1 (DDPM sample reports);
   - D2 (who the live report is for, and the officer checks);
   - D3 (hydrologist-confirmed reaches; the summary says "not confirmed" until then);
   - D5;
   - the Ubuntu host;
   - where the archive backup goes;
   - how the baseline centres layer treats the 309 flagged DDPM records (recommended: show them
     marked "location doubtful", and report them to DDPM).

#### Next to implement (in order)

1. **Fix whatever the signed-in checks find** in the dock (ADR-0060). If panning is slow with
   every switch on (about 3,000 SVG points), give the dense camera and facility layers their own
   canvas pane with click forwarding, or cluster them by zoom.
2. **Retry the OSM capture for Nonthaburi.** Overpass returned 504s on 4 October:
   `python -m grpcli.osm_assets_capture --pilot bangkok`.
3. **Planner plan step 5:** the feed endpoint `GET /api/v1/pilot/flood/{pilot_id}/feed.json`
   (backlog E1-1, ADR-0052), on the same fact builder, protected until a host exists.
4. **W3, DDPM reports:** the shared fact bundle, then the live shift report.
5. **Camera check** (water, partial water or dry): after BMA's permission. Keep Pak Kret pictures
   on screen only, never in reports, until the municipality replies.
6. **Rebuild the images, then deploy to the Ubuntu host** when it exists.

#### Known gaps

- **Overpass:** the Nonthaburi OSM facilities are not captured yet.
- **BMA flood cameras** (872): their relay fails, so they have no picture in GRP; the card links
  to the official viewer.
- **GEOGLOWS reaches are chosen by rule** and not confirmed by a hydrologist. Bang Yai and Sai
  Noi have no reach. River Watch content is now visible to planners in the summary only
  (ADR-0059 widens ADR-0036).
- **Headless browser harness:** used for every page check today, with a stub server and real
  recorded data, kept in the session scratchpad. It cannot narrow a window below about 500 px,
  so phone checks ran at 500 px.

### 4 October (morning): roadmap input for the dev team

This repo is the owner's exploratory test bed. This section is written so the owner can turn it
into a roadmap for the dev team: what was proven, the workstreams, and the open decisions.
Branch `pilot/river-watch-and-bangkok-flood`, not pushed. 1,064 fast and contract tests pass,
2 skip; Ruff is clean. Stack rebuilt with `scripts/docker-desktop.ps1`.

#### Done and verified today

| What | Evidence | Record |
| --- | --- | --- |
| In-page bmatraffic camera pictures | checked by the owner in a signed-in browser | ADR-0051 |
| **Whole Bangkok:** 50 districts; rain stays on 4 to keep Longdo calls flat | first live run (03:24 UTC): **123 active incidents across 21 districts**, 878 ms; 1,067 OSM facilities | ADR-0053, `100931d` |
| **Research archive:** each finished UTC day saved as state-change tables, no personal data | first real day (3 Oct): 2.9 MB; 17,493 road states, 4,316 reports, 158 incidents, 784 incident events, 146 facility changes, 2 labels; no links or provider IDs | ADR-0055, `2e0adf9`, data card `docs/data/flood_research_archive_datacard.md` |
| Backup capture cleaned | `reports.csv` IDs and text hashed, links dropped; the 29 earlier files cleaned with the owner's yes; capture restarted (PID 11660) | ADR-0055 |
| Global Risk live-feed plan, revised against its source code | `SERVIR-AI/global-platform` at `a8a43c2` read | `docs/pilot/2026-10-03_Global_Risk_Live_Feed_Plan.md` |
| DDPM reports design | four reports by planning horizon from one fact bundle | `docs/pilot/2026-10-04_DDPM_Planner_Reports_Design.md` |

Facts that shape the roadmap:

- **Shared codes.** GRP's boundary codes and the flood pilot's are the same (Chatuchak `1030`,
  sub-districts `1030xx`), so live data joins the DDPM baseline directly.
- **No DDPM shelters in Bangkok.** The delivery names 75 provinces, not Bangkok. The 8 points first counted in Bangkok are records from other provinces whose coordinates land there, all flagged `district_name_mismatch` (309 such records nationwide); they are now left out. There are 55 volunteer centres
  in Bangkok, and no villages. That BMA holds the capital's local data is an inference, to
  confirm with DDPM.
- **Global Risk feeds have two traps.** `generic_json` feeds are cached for **6 hours**, and an
  **empty list counts as a failure**. Unknown manifest fields are refused, the URL must be
  anonymous, and staging and withdrawal work.
- **GEOGLOWS is rivers only.** It forecasts river flow, not Bangkok street flooding. It has no
  "high" threshold, because upstream return periods fail, and its 2 reaches are not confirmed.

#### Workstreams (for the roadmap)

**W1. Live flood monitoring, Bangkok** (built; Gate A local demo)
- **Has:**
  - Floodboard evidence, incidents and confidence;
  - facilities, cameras (bmatraffic relay locally) and officer checks;
  - replay, grounded answers and whole Bangkok.
- **Next:**
  - a downloadable **shift report** from the fact bundle;
  - the **camera check** (water, partial water or dry): up to 2 cameras per active incident every
    15 minutes, through `api/ai_gateway.py`, about $1.70 a day at worst (example priced with
    Claude Haiku 4.5). It needs BMA's permission first.
- **Blocked by:** BMA terms for cameras (request drafted); the relay is local only.

**W2. Global Risk live feed** (planned; drafts ready)
- **Has:** the plan; two manifest drafts (`docs/pilot/global_risk_manifests/`); maintainer
  questions; the Floodboard credit note.
- **Next:**
  - **Step 1:** the feed endpoint `GET /api/v1/pilot/flood/{pilot_id}/feed.json`, protected for
    now, with ADR-0052;
  - then the districts feed first (never empty), and incidents on a flooding day.
- **Blocked by:**
  - a **public HTTPS host** (the Ubuntu deployment, never run yet);
  - the maintainers' answers on the **6-hour cache** and **empty lists**;
  - sending the drafts.

**W3. DDPM planner reports** (designed)
- **Has:** the district Word document (ADR-0033); replay; grounded answers.
- **Next:**
  - the fact bundle shared by every output;
  - the live shift report;
  - a province pre-season roll-up;
  - an event (after-action) summary from the archive.
- **Blocked by:** DDPM sample reports (D1) and who the Bangkok live report is for (D2).

**W4. River forecasts (GEOGLOWS)** (Phase A built; since 4 October evening also in the district summary, labelled exploratory, ADR-0059)
- **Next:**
  - hydrologist-confirmed reaches and the districts each affects (D3);
  - a daily reach summary, which is the easiest first Global Risk contribution, since it is daily
    and never empty (D4);
  - HAND (Phase B) is still blocked on local hydrology data.
- **Rule:** any "high" threshold is a scientific-method change, so it needs an ADR and scientific
  approval.

**W5. Research archive for data scientists** (built today)
- **Next:**
  - add GEOGLOWS runs and camera-check labels once they run;
  - one external backup (it is a single copy on a laptop);
  - move to the Ubuntu host;
  - an optional GeoParquet copy;
  - read-only access for ADPC data scientists.
- **Watch:** the worker archives before retention every hour. `python -m grpcli.flood_pilot
  archive` does it by hand.

**W6. Insurance and partners** (future; nothing to build)
- **Already secured:** the archive and pinned rule versions.
- **Still needed:**
  - a GRP-side audit trail (Global Risk receipts keep no fetched rows);
  - licences for commercial use: OSM share-alike, DDPM permission, GEOGLOWS to confirm;
  - a separate partner channel.
- **Limits:** crowd reports are never a payout trigger, and no report states a loss.

**W7. Live flood evidence in the Planner, Bangkok** (steps 1-2 built 4 October: `5f18f81` stores `district_codes` in the worker, and was checked live with 145 of 145 active incidents coded; `75adfbf` adds the Planner live layer `GET /api/v1/maps/live-flood`; step 3 adds the `live_flood` answer mode (D7 rain yes, D8 wording approved, never cached; Lat Krabang checked on real data); step 4 adds DDPM evacuation centres to the facility check (read from the data library, not Git; flagged and synthetic records left out, so none in Bangkok); the district summary Word download gains section 6 "Live reported flooding" with up to 4 credited BMA camera pictures, and a Thai version (`lang=th`, button "ดาวน์โหลดสรุป (ไทย)"); the owner reports BMA said camera pictures are public data; pictures come only from bmatraffic cameras within 400 m of a listed incident (checked on real data: Suan Luang 2 pictures; Lat Krabang none, because its nearest cameras are BMA flood cameras whose relay fails); step 5, the feed endpoint, is next; nothing outside the code blocks
it, so do it before W2 submission)
- **Plan:** `docs/pilot/2026-10-04_Planner_Live_Flood_Integration_Plan.md`.
- **Steps:**
  1. district codes on incidents, in the worker;
  2. the live layer "Reported flooding on roads (live, not a flood map)";
  3. live facts in Planner answers, with `snapshot_at` in the cache key and fixed "no warnings"
     wording;
  4. DDPM shelters in the exposure run (none in Bangkok once misplaced records are left out);
  5. the feed endpoint on the same fact builder.
- **Rules:** live data never enters an assessment; sub-districts roll up to their district; no
  warnings. ADR-0056.

#### NEXT TO IMPLEMENT: facilities and cameras on the Planner's live map (W7b)

**Status:** BUILT on 4 October 2026 with the recommended answers (both on, cameras grouped,
"Live now" list included); see ADR-0056 item 6.
- On real data: Suan Luang 3 facilities and 16 cameras (3 with pictures); Lat Krabang 2
  facilities and 19 cameras.
- The running app was updated by copying the two Python files into the API container and
  restarting it. `web/` is a live bind mount, so page changes need no rebuild. Rebuild the image
  properly when memory allows.
- **Not yet checked in a browser** (the Chrome extension was not connected): the owner's check
  is the acceptance test.

Design:
`docs/pilot/2026-10-04_Planner_Live_Map_UX_Design.md`, which has ASCII mock-ups of every card.
The owner asked for "evacuation centres near flood points and cameras, and when I click each
point it details out, careful about UX".

**What the planner gets** (Bangkok areas, under the existing live switch):
- **Two sub-switches**, each with a count: "Facilities with flooding reported nearby" and
  "Cameras near reported flooding". The time shows beside the heading and turns amber after
  2 hours.
- **DDPM evacuation centres with flooding nearby:** the existing pin gets an orange ring and a
  wave badge, not a second pin.
- **Schools, hospitals and clinics:** ringed letter markers.
- **Cameras:** a glyph with a green dot when GRP can show a picture, grey otherwise. They are
  grouped per incident at district zoom and shown one by one from zoom 15.
- **Cards** all follow one pattern: title, plain meaning, facts, related-item buttons, "what this
  is not", source and time. They are at most 300 px wide, and a bottom sheet on a phone.
  - **Incident:** the confidence word with its reason in plain words, depth, reports, last
    report, and "nearby facilities/cameras" buttons.
  - **DDPM centre:** a separate "LIVE · as of" block above the existing assessment content; the
    two never mix.
  - **Facility:** the distance, and access "not confirmed" (amber when a frontage road is closed
    or risky).
  - **Camera:** a live picture through the relay, refreshing every 10 s while open, pausable,
    stopped on close or after 10 minutes; the official viewer link otherwise. The note says "an
    empty road is not proof it is dry".
- **A "Live now" list** in the panel, which can be used with a keyboard and flies to each item.
- **States:** loading, no incidents ("no report is not proof that it is dry"), stale, camera
  failure, sub-district roll-up.

**Build steps:**
1. **API** (`core/flood_evidence/planner_layer.py`, `GET /api/v1/maps/live-flood`). Add:
   - `facilities`: `potentially_exposed` in the district, with incident links and the computed
     access state; no officer-confirmed state (D2);
   - `cameras`: within 400 m of incident roads, deduplicated, at most 40, with the name in both
     languages, `picture_url` only for relay cameras, and the viewer link.

   Tests cover these. No new route.
2. **Map** (`web/planning.js`, `planning.html`, `planning.css`): sub-switches with counts, ringed
   markers, rings on DDPM pins, camera grouping by zoom, the grouped legend, and remembering
   choices.
3. **Cards:** incident, facility, the DDPM live block and camera, with picture refresh and pause.
   Built with DOM only, never raw HTML from data.
4. **"Live now" list** in the panel.
5. **Browser check** on Suan Luang (pictures) and Lat Krabang (none), at desktop and phone widths,
   with screenshots.
6. ADR-0056 amendment, then the handover.

**Rules:**
- not a flood map, not a warning;
- live data never enters the assessment;
- "flooding reported nearby", never "flooded";
- access is never assumed;
- no officer checks;
- credits for Floodboard, OSM, DDPM and BMA traffic cameras.

**Owner questions before building** (the recommended answer comes first):
- sub-switches on by default (yes / off);
- group cameras at district zoom (yes / always individual);
- include the "Live now" list now (yes / later).

**After W7b:** step 5 of the Planner plan (the Global Risk feed endpoint, backlog E1-1), then E3
(DDPM reports).

#### BUILT: one map dock replaces the floating cards (ADR-0060, 4 October 2026)

- **Why:** the owner reported cards floating, covering each other and not folding.
- **What:** a right-hand dock with three tabs (Layers, Details, Run).
  - Every card opens in Details, one at a time, with a ring on the point.
  - Stacked points show a pick list.
  - The district profile opens in the dock.
  - Layers fold into four remembered sections; "Live now" opens in Details.
  - Place messages are a toast.
  - Phones get a bottom sheet.
- **Also fixed:** camera points inside a selected district could not be clicked. Points are now
  SVG panes above the district shapes.
- **Design:** `docs/pilot/2026-10-04_Planner_Map_Panels_UX_Design.md`.
- **Checked:** in the headless harness (desktop and phone width). Not yet checked signed in,
  including the district profile and the Run tab.

#### BUILT: GEOGLOWS river outlook in the district summary (ADR-0059, 4 October 2026)

- **What:** section 7, "River outlook (GEOGLOWS, exploratory)", in English and Thai. It has:
  - the trend;
  - the median peak and band;
  - the peak and run times;
  - freshness;
  - a numpy-drawn chart;
  - fixed caveats.

  "What this cannot tell you" is now 8, and "Sources" is 9.
- **Coverage:**
  - 28 of 50 Bangkok districts, using their River Watch main reach;
  - Nonthaburi 1204 (canal), and 1201, 1202 and 1206 (Chao Phraya);
  - other districts get a one-line gap.
- **Code:** `api/river_outlook.py`, `_river_section` in `core/summary_docx.py`.
- **Checked:** real data for Bang Phlat and Bang Bua Thong, rendered through Word in both
  languages. Not yet checked through a signed-in download.
- **Open:** D3 (reaches confirmed by a hydrologist) still applies; the section says "not
  confirmed" until then.

#### BUILT: Planner "Live layer" with one switch per source (ADR-0058, 4 October 2026)

- **What:** Layers → "Live layer (Bangkok, Nonthaburi)", 13 switches, all off by default:
  - roads with flooding reported;
  - five report kinds;
  - OSM facilities and DDPM centres;
  - four camera providers;
  - outlines.

  Counts are shown, and the incident, facility and camera cards keep working.
- **Routes:** `GET /api/v1/maps/live-flood/summary` and `.../sources/{name}`, trimmed with no
  officer data.
- **Checked:** with real data in a headless test server. Not yet checked signed in.
- **Fixed today:**
  - the Layers button had opened the chat's Global Risk picker, because two elements shared
    `data-layers` since `894eca1`;
  - a cached page could break start-up;
  - version tags are now checked by a test.
  - live points did not open cards once a district was selected, because the centres' canvas
    covered the live canvas (`01f4e3d`). That was not enough: the selected district's filled
    shape also covered the canvas, so live points are now SVG in the live pane, above the district
    shapes, and clicks on empty space still reach the district.

#### BUILT: the live pilot covers Nonthaburi (ADR-0057, 4 October 2026)

- **Coverage:** 56 districts. Outlines come from `core/data/flood_pilot_bangkok_areas.json`;
  `in_pilot()` replaces the `10` prefix checks.
- **DDPM:** 64 evacuation centres in Nonthaburi.
- **Pak Kret:** 52 cameras, relayed on screen only. A live picture was checked through the relay.
- **Drafts to send:** the Pak Kret request and the Nakhon Nonthaburi feed request.
- **Follow-up:** run `python -m grpcli.osm_assets_capture --pilot bangkok` again when Overpass
  answers; it timed out on 4 October. Nonthaburi incidents start at the first snapshot after
  deployment.

The validation and plan below are kept for reference.

#### (Reference) expand the live pilot to Nonthaburi (validated 4 October 2026)

See `docs/pilot/2026-10-04_Nonthaburi_Expansion_Validation_and_Plan.md`. **Validated:**
- Floodboard already covers all six districts: 314 road segments and 82 reports in 24 hours.
- Pak Kret municipality has **52 working cameras** (JPEG, no login; a test picture was live).
- Longdo/iTIC has 21 Nonthaburi cameras, which are the same Pak Kret ones.
- **64 usable DDPM evacuation centres**, against none in Bangkok.

**Rejected:**
- the World Flood CCTV aggregator (cameras it doesn't own; automated use discouraged);
- the Nakhon Nonthaburi GIS (no public interface; would need reverse-engineering);
- the old BMA cpudapp link (404; bmatraffic.com is already used).

**Gap:** cameras exist only in Pak Kret.

**Code changes:** outlines from the GRP boundary table, area checks instead of the `10` prefix, a
Pak Kret camera registry and relay, OSM capture, and naming. About a day of work.

**Waiting on the owner:** go-ahead; how to handle Pak Kret's terms (none stated); whether to
request a feed from Nakhon Nonthaburi.

#### Open decisions (owner)

| ID | Decision | Unblocks |
| --- | --- | --- |
| D1 | Get one DDPM situation report and one pre-season plan as samples | W3 report formats |
| D2 | Who the Bangkok live report is for (DDPM central, BMA or both), and whether Planners see officer checks | W1/W3/W7 wording and access |
| D3 | Who confirms GEOGLOWS reaches and their districts (ADPC or RID hydrologist) | W4 |
| D4 | First Global Risk contribution: the GEOGLOWS daily summary, then Bangkok districts? | W2/W4 |
| D5 | Look for a Floodboard-like source outside Bangkok, or stay Bangkok-only | W1 scale |
| Host | Run the Ubuntu deployment and choose a permanent domain | W2, W5 |
| Send | Floodboard credit note, maintainer questions, BMA addition (all drafted, none sent) | W1, W2 |
| Model | Camera-check model (the gateway is OpenAI-style today) | W1 |
| Backup | Where the archive's external backup goes | W5 |
| D7 | ~~Rain for Planners~~ decided 4 Oct: yes, labelled as context. River Watch for Planners still waits on D3 | W7 |
| D8 | ~~Official warnings wording~~ approved 4 Oct (TMD, DDPM, BMA); in `core/flood_evidence/planner_answer.py` | W7 |

#### Decided today

- Feed: incidents plus districts; the route stays protected until a host exists; the Ubuntu host;
  the name `bangkok_flood_incidents_live`.
- Whole Bangkok.
- Archive: start now; local, then Ubuntu; strip report text and delete the old text; stable
  officer pseudonyms.
- D7: rain may appear in Planner answers, labelled as context. D8: the fixed "no warnings" text.

#### Why this work exists (the case, in short)

The full case is in the proposal for the dev team,
`docs/proposals/GRP_Live_Flood_Intelligence_Proposal_2026-10-04.docx`.

- **Problem.** GRP answers pre-season questions (RP100 scenario, shelters, population). It had no
  picture of flooding now and no days-ahead outlook. Bangkok flood information is spread across
  many systems. The spec v0.3 calls this "lack of a shared, current, evidence-linked
  interpretation of what the data means for a decision". DDPM planners, and later insurers, need
  evidence → incident → consequence → decision, with history to learn from.
- **Live data.**
  - Floodboard is the only usable open live source (CC BY 4.0). BMA's catalogue has no water-level
    data and no licence.
  - GRP turns it into incidents with confidence words, facility exposure, a "what changed" view,
    grounded answers and replay.
  - **It describes flooding now and never issues a warning (D8).**
- **GEOGLOWS.**
  - A free, global, daily 7-day river-flow forecast. It is the only days-ahead source we hold, for
    riverine provinces (Chao Phraya, Nonthaburi/Bang Bua Thong).
  - It is not street flooding, it has no "high" threshold (upstream return periods fail), and
    its reaches are unconfirmed.
  - HAND depth (Phase B) needs local hydrology.
- **Consolidation.** One fact bundle per (area, window, audience) feeds the Planner, DDPM
  reports, the Global Risk feed and the archive, so numbers agree everywhere.
- **History.** The daily research archive keeps state changes, labels and rule versions with no
  personal data, so models and insurance-grade event histories can be built later.

#### Developer detail (where things are)

| Area | Files and entry points | Notes |
| --- | --- | --- |
| Pilot config | `core/data/flood_pilot_bangkok.json` (`demo_corridor` = 50 districts, `rain_areas` = 4) | ADR-0053 |
| Ingest and incidents | `core/flood_evidence/ingest.py`, `incident_store.py` (`update_incidents` stores `district_codes`), `incidents.py`, `geo.district_codes` | worker only; ADR-0041, ADR-0056 |
| Facilities | `assets.py` (OSM), `ddpm_shelters.py` (`pilot_assets` = OSM plus the current DDPM shelter version, read from the DB), `exposure.py` | ADR-0040, ADR-0056 |
| Facts and answers | `briefing.build_facts`, `answer.py` (gate), `planner_answer.py` (`NO_WARNINGS`, officer fields removed) | ADR-0043, ADR-0056 |
| Planner | `GET /api/v1/maps/live-flood` (`api/maps.py` → `planner_layer.py`); `live_flood` mode in `api/planning.py`; `web/planning.js` (`syncLiveFlood`, `data-live-flood-toggle`) | live answers never cached |
| Archive | `archive.py` (`export_pending`, run by the worker before retention); `python -m grpcli.flood_pilot archive`; storage `research/flood/bangkok/v1/`; salt `private/flood-archive-salt` | ADR-0055; data card `docs/data/flood_research_archive_datacard.md` |
| Backup capture | `grpcli/floodboard_capture.py` (cleans `reports.csv`; `--clean-existing`); restart it after a reboot | PID changes on restart |
| Global Risk feed | plan `docs/pilot/2026-10-03_Global_Risk_Live_Feed_Plan.md`; manifests `docs/pilot/global_risk_manifests/`; endpoint **not built** (ADR-0052 reserved) | 6-hour cache and empty-list findings |
| Restart | `scripts/docker-desktop.ps1` only (keeps `SERVIR_AUTH_CLIENT_ID`); a rebuild took 10-15 minutes on 4 October | never a raw `compose up` |

Verified on 4 October 2026:
- 145 of 145 active incidents carried district codes (06:47 UTC run).
- The live layer: Lat Krabang 21 incidents and 112 roads; sub-district 103005 rolls up to
  Chatuchak; 3415 is refused.
- The live answer for Lat Krabang (computed path).
- 8 DDPM points found in Bangkok, later shown to be misplaced records from other provinces and left out.
- First archive day: 2.9 MB.
- Tests: 1,086 pass, 2 skip.

Not yet verified:
- an AI-worded live answer in a signed-in browser;
- DDPM centre exposure rows (they start at the first snapshot after the step 4 rebuild);
- the Planner layer seen in a browser.

### 3 October (latest): bmatraffic pictures inside the page (ADR-0051)

- **Window failed:** the small window stayed on bmatraffic's home page. Cutting its `opener`
  also stopped GRP from sending it on to the camera. It has been removed.
- **Owner's choice:** a relay for the local demo only.
  - `core/flood_evidence/camera_relay.py` and `GET .../cameras/{camera_id}/frame.jpg`.
  - On demand, shared, at most one picture a second per camera and 8 a second overall, kept in
    memory only.
  - `BMATRAFFIC_RELAY_ENABLED` is set only in `compose.desktop.yml`; when it is off, cameras keep
    the new-tab link.
  - The page refreshes an image inside the card and pauses after 10 minutes.
- **Live check:** camera 1362 gave a real 21.6 KB picture through the running app.
  Not yet checked in a browser (the Chrome extension was not connected).
- **Fix, same day:** every camera showed the same picture, because bmatraffic sends the session's
  last-opened camera. Now there is one session per watched camera (idle sessions are dropped
  after 30 seconds, at most 16). 1362 and 1108 checked live.
- **Checked by the owner (4 October):** the in-page bmatraffic pictures look good in a
  signed-in browser.
- **BMA request:** now says what the demo does and asks permission before wider use (Gate B).
- **Tests:** 1,089 passed, 2 skipped; Ruff clean.

### 3 October: camera fixes and source switches on the map

- **bmatraffic was blank in GRP:** its pictures need a bmatraffic session cookie (`SameSite=Lax`),
  which a browser never sends from inside our page. The cameras now open in a new tab. They are
  not proxied (see the ADR-0050 amendment). In-page players (Longdo HLS, BMA MP4) rank first.
- **BMA flood relay:** answers HTTP 500 upstream. The player gives up after 12 seconds with a
  clear message.
- **Map:** one switch per source (roads, reports by original source, facilities, cameras by
  provider, outline), remembered in `localStorage`.
- **Checked by the owner (3 October):** the layer switches work, and bmatraffic cameras open and
  play in a new tab.
- **Then:** bmatraffic cameras open in a small reused window beside the map. On the first click
  it opens bmatraffic's home page so the session is set, then moves to the camera (ADR-0050
  amendment 2). A new-tab link is kept as a fallback. Not yet checked in a browser.

### 3 October: Global Risk live-feed plan (plan only)

- **Written:** `docs/pilot/2026-10-03_Global_Risk_Live_Feed_Plan.md`. Nothing has been built,
  submitted or registered.
- **Key finding:** Global Risk already serves a contributed live feed (`usgs_quakes_m45_month`)
  as `generic_json` with an external call-out. That is the pattern to copy: GRP serves
  `feed.json` and Global Risk keeps only a manifest.
  - Global Risk must be able to reach the URL, so a public HTTPS host is the real blocker.
- **v1 scope:** incident records only, with confidence and reasons. No report text, usernames,
  camera links, Longdo events or rain.
- **Next:** the owner answers the 6 decisions at the end of the plan. Then Step 1 (the endpoint,
  tests and ADR-0052) can be built locally under Gate A.

### 3 October: bmatraffic.com cameras first (ADR-0050)

- **Requested:** the owner asked to use `bmatraffic.com`, which is faster.
- **Built:** `grpcli/bmatraffic_cameras_capture.py` keeps 520 Bangkok cameras, with internal IPs
  dropped. The new live kind `iframe` embeds `PlayVideo.aspx?ID=` in a sandbox.
  - The site is http only; `allow_http_links` is declared for this source only. This needs
    HTTPS or a proxy before Gate B.
  - Ranking is bmatraffic, then Longdo HLS, then the BMA relay. 1,413 cameras in all.
- **Next:** the owner asked for a **plan** (not built) to publish a live feed from this data to
  Global Risk and later serve it through MCP:
  `docs/pilot/2026-10-03_Global_Risk_Live_Feed_Plan.md`. Routing (Longdo part 3) is on hold.

### 3 October: Longdo APIs. Part 2, rain context (ADR-0049)

- **Built:** `core/flood_evidence/weather.py` and table `flood_weather` (migration
  `20261003_0027`).
  - A worker step that runs only when the radar time changes, for the 4 districts and the top 10
    incidents: rain now (`/area`) and +15/+30 minutes (`/forecast/area`).
  - `/polygon` answers 403 on this key, so districts use circles.
  - The key goes `.env` → launcher → `longdo_api_key` secret file → `LONGDO_API_KEY_FILE`, and
    is never logged (`httpx` logger at WARNING) or stored.
- **On the page:** a "Rain now" card, rain on each incident, a coverage row and fact `W`.
- **Next:** switch cameras to bmatraffic.com (the owner's request), then part 3, routing.

### 3 October: Longdo APIs. Part 1, flood events (ADR-0048)

- **Chosen:** the owner chose all three Longdo integrations: events, rain and forecast, and
  routing. The key is in `.env` as `LONGDO_API_KEY`; never print or log it.
- **Built:** source `longdo_events` (public feed, no key). It keeps flood events only, in Bangkok
  time, drops expired ones, skips points outside the region, and maps contributors to families
  (`doh`, `itic`, `longdo_user`). DOH is official, like BMA. The direct copy beats Floodboard's
  relay of the same `longdo:<eid>`.
- **Freshness** comes from `start`, so the morning DOH statuses age out of the 6-hour window.
- **Next:** part 2, rain now and the 30-minute forecast (Weather API, key server-side, live
  only, never evidence); part 3, routing access (read-only, a separate `route_check` field).

### 3 October: live camera views, BMA plus iTIC/Longdo (ADR-0047)

- **BMA stream hosts are not public** (no DNS). BMA's page plays them through its relay
  `/api/proxy?rtcUrl=…`, which returned HTTP 500 for every camera tried from here.
- **Added iTIC/Longdo:** the documented feed `camera.longdo.com/feed/?command=json`. 21 Bangkok
  cameras with HLS, live and playable by other sites. `grpcli/longdo_cameras_capture.py` writes
  `core/data/flood_pilot_bangkok_cameras_longdo.json`. The registry loads all camera files
  together (893 cameras).
- **On the page:** "▶ Play live here" (hls.js from jsDelivr, or MP4 through BMA's relay), one
  player at a time, a 15 s failure message, camera markers that open a camera card, and a credit
  line on each player.
- **Verified by the owner:** a Bang Sue iTIC/Longdo camera plays live in the page (3 October).
  The owner also reports that BMA's own page plays video ("all working fine"), so BMA's relay is
  up. The HTTP 500s seen here came from command-line requests, not a browser. Still to confirm:
  whether a BMA camera (for example `EB-LB-62-C1` near the top Lat Krabang incident) plays inside
  GRP. If it does not, ask BMA to allow GRP's page to use the relay.

### 3 October: real BMA cameras (ADR-0046)

- **Source:** BMA's flood site serves its camera list without a login. The owner approved it for
  the demo.
- **Built:** `grpcli/bma_cameras_capture.py` wrote 872 cameras inside Bangkok to
  `core/data/flood_pilot_bangkok_cameras.json`, with the source, SHA-256 and "terms not
  confirmed". The raw download is in `.local/bma_cameras.json`.
- **How cameras are used:** each is an `external_viewer` with a live-view link opened in a new
  tab, status unknown, never ingested. The page shows the BMA sensor each camera watches.
- **Live:** cameras sit 30 m from the top conflicting Lat Krabang incident (sensor `FL.LKB.01`).
- **The BMA request** is now about permission (terms, embedding, status, headings).
- **Tests:** 1,048 pass and 2 skip.

### 3 October: retention (ADR-0045), and the backup capture hung

- **Retention:**
  - raw downloads 14 days (whole UTC day folders, deleted only after the commit; fetch rows and
    SHA-256 kept);
  - report IDs 14 days, then `pruned:`;
  - facility states 7 days;
  - runs hourly in the worker, live pilots only.

  Replays refuse periods whose raw data has been removed. Raw storage is about 30 MB a day, so
  roughly 0.4 GB at 14 days.
- **Backup capture:** `grpcli/floodboard_capture.py` hung silently after 12:12 (its urllib call
  has no overall deadline). It was restarted at 14:40. The worker's own pulls kept saving, so
  nothing was lost. The capture is now only a backup; drop it once the worker has run cleanly
  for a day.
- **Tests:** 6 retention tests. 1,045 pass and 2 skip.

### 3 October: replay injections, slice 6b (ADR-0044)

- **Injections:** a synthetic report (source, depth or dry, time; placed at the map centre on the
  page), and a source outage. Synthetic IDs always parse as `synthetic_demo`, and incidents gain
  the reason `synthetic_evidence`.
- **Row locks** on `flood_replay`: worker steps use `SKIP LOCKED`, and changes wait. This fixed a
  real deadlock between the worker and a concurrent wipe.
- **Real check:** a synthetic 0 cm BMA reading turned a high-confidence incident conflicting, and
  a roads outage made health degraded. The test replays were deleted.
- **Tests:** 11 replay tests. 1,036 pass and 2 skip.

### 3 October: replay, slice 6a (ADR-0044)

- **Built:**
  - `core/flood_evidence/replay.py` and table `flood_replay` (migration `20261003_0026`).
  - `PilotConfig.base_id` and `clock`, with `now_for(config)` in every flood route.
  - A worker step: one stored fetch per idle pass.
  - Replay routes (list, create, read, advance, restart, delete).
  - On the page, `?replay=`: a purple REPLAY bar, the player, ages from the replay clock, officer
    writes off, and AI off.
- **Real check:** 10:00–11:40 replayed in 76 s and matched live runs exactly after 11:08. The
  test replay was deleted.
- **Tests:** 8 replay tests. 1,023 pass and 2 skip.
- **Next, slice 6b:** inject a synthetic report or a source outage into a replay.

### 3 October: grounded questions, slice 7b (ADR-0043)

- **Built:**
  - `core/flood_evidence/answer.py`: the prompt, the gate and the bilingual computed answer.
  - `POST /pilot/flood/{id}/ask`. It always returns the computed answer, with AI wording only
    when it passes the gate.
  - On the page: the "Ask about the situation" section.
- **Fixed before shipping:** the gateway's `channel` must be `web` or `mcp`.
- **Tests:** 17 tests with a fake provider. 985 pass and 2 skip.
- **Not verified:** a live AI answer. No provider call was made, to spare the owner's allowance.
- **Next:**
  - Slice 6, replay of the captured flood.
  - Real BMA and CCTV data once access is granted.
  - Retention for raw fetches before Gate B.

### 3 October: what changed and the fact bundle, slice 7a (ADR-0043)

- **Built:** `core/flood_evidence/briefing.py`, with tools named after the tweak and `build_facts`
  (labels S, C, I1–I15, F1…, L).
- **Routes:** `/changes` and `/facts`, with `area` and `since_minutes`.
- **On the page:** a "What changed" panel with windows of 30 minutes, 1 hour, 3 hours and
  6 hours.
- **The first incident run is a baseline,** at 11:08 Bangkok time on 3 October. Windows before it
  say so.
- **Tests:** 5 tests. 963 pass and 2 skip.
- **Next, slice 7b:** the AI question with a groundedness gate, falling back to the computed
  answer.

### 3 October: officer checks, slice 5b (ADR-0042)

- **Built:**
  - `core/flood_evidence/reviews.py` and table `flood_review` (migration `20261003_0025`).
  - `POST /pilot/flood/{id}/incidents/{incident_id}/reviews` with actions `flooding_seen`,
    `dry_seen` and `cannot_tell`.
  - `POST /pilot/flood/{id}/facilities/access` with actions `access_disrupted` and `withdraw`.
  - Audit events, typed bodies and notes of at most 500 characters.
- **Rules:**
  - Reviews count for 3 hours, and only while the incident still holds a reviewed road.
  - They never change the engine's confidence; they add `verification`.
  - "Officer saw dry" ranks first.
  - Facility `access_disrupted_confirmed` can only come from an officer and can be withdrawn.
  - A Platform Admin with no pilot-Hub membership is read-only. Placeholder cameras cannot be
    named in a review.
- **On the page:** the officer state, three buttons and a note on the incident card; the history;
  "Access is cut (I saw it)" and withdraw on the facility card; officer badges in the queue.
- **Tests:** 12 review tests. 948 pass and 2 skip. The stack is on `20261003_0025`.
- **Not verified:** a real signed-in POST. The owner should try one review after signing in.
- **Next:** slice 6, replay over the saved captures, or slice 7, grounded questions.

### 3 October: incidents, slice 5a (ADR-0041)

- **Built:**
  - `core/flood_evidence/incidents.py`, the pure grouping and assessment.
  - `core/flood_evidence/incident_store.py`, which keeps identity, merge and split, recession
    and events, and skips older snapshots.
  - `core/flood_evidence/geo.py`, shared distances and area tests.
  - Migration `20261003_0024`.
  - The worker runs it after exposure on each good roads snapshot.
  - Routes `/incidents` and `/incidents/{id}`.
  - On the page: a "Check first" queue and an incident card.
- **Rules:**
  - Families are BMA, Traffy and crowd. `cluster` and `news` never count.
  - Confidence: `conflicting` for fresh dry or 0 cm evidence within 100 m; `high` for BMA plus
    another family; `medium` for two families or BMA alone; otherwise `low`.
  - Freshness comes from the newest report.
- **Live at 11:15:** 58 open incidents in the four districts.
  - The first to check: Chao Khun Thahan and Lat Krabang roads, 92 segments, 36 reports, BMA
    readings, and three fresh "cleared" reports nearby.
  - The first pass took 4.8 s.
- **Tests:** 15 incident tests (spec A–D, merge, split, recede and close, out-of-order). 926 pass
  and 2 skip.
- **Next, slice 5b:** officer reviews and facility access confirmation.
  - Reviews are time-bound and store the road keys reviewed.
  - Every review is audited, with CSRF and the matrix covered.
  - Notes are capped and rendered as text only.

### 3 October: facilities near flooding, slice 4 (ADR-0040), and the sign-in fix

- **Demo area widened (later the same day):** the owner added Bang Kapi (1006) and Lat Krabang
  (1011) to `demo_corridor`, which now covers four districts. The OSM capture was re-run with one
  box per district and now holds 94 facilities. The BMA camera request now names all four
  districts.

- **Sign-in was "unavailable".** Restarting with raw `docker compose up` drops the shell-only
  `SERVIR_AUTH_CLIENT_ID`. **Always restart with `scripts/docker-desktop.ps1`.** After using the
  launcher, `/api/v1/auth/login` redirects to SERVIR again.
  - The only local account is `kovitad.janlakhon@adpc.net` (Platform Admin, adpc Hub Admin).
  - The owner wrote `janlakkon`. If that is a different SERVIR email, add it with
    `scripts/docker-desktop.ps1 -AdminEmail <email>`, but only once the owner confirms.
- **Facilities:**
  - `grpcli/osm_assets_capture.py` wrote `core/data/flood_pilot_bangkok_assets.json`: 52 OSM
    schools, hospitals and clinics in Bang Sue and Chatuchak, ODbL.
  - `core/flood_evidence/assets.py` sets two states per facility:
    - exposure: `potentially_exposed` within 150 m of flooding now, else `no_report_nearby`;
    - access: `access_under_review` when a closed or truck-risky road is within 60 m, else
      `access_unknown`. It is never "accessible".
  - The worker stores `flood_asset_exposure` rows after each roads snapshot (migration
    `20261003_0023`). `GET /pilot/flood/{id}/assets` reads them.
  - On the page: H, C and S markers, two cards, a facility card, facilities listed in the road
    card, and `?facility=` links.
- **Live result at 10:35:** Kasemrad Prachachuen Hospital is potentially exposed (78 m) and so is
  Atthamit School (69 m). Access for both is unknown.
- **Tests:** 11 facility tests, including tweak scenario 8. 901 pass and 2 skip, and Ruff is clean.
- **Next:**
  - Slice 5: incidents and the officer check, which is also where `access_disrupted_confirmed`
    is recorded.
  - Bring in a road network if access should move beyond "unknown".
  - Replace the placeholder cameras with BMA's list once it arrives.

### 3 October (later): CCTV P0 for the Bang Sue and Chatuchak corridor (ADR-0039)

- **Corridor:** the owner chose Bang Sue (1029) and Chatuchak (1030). It is `demo_corridor` in
  `core/data/flood_pilot_bangkok.json` and the page's default view. At 10:10 it had 15 roads with
  flooding reported, all from Traffy reports through Floodboard.
- **Camera list:** the owner will ask BMA for it. The request is drafted in Thai and English in
  `docs/pilot/2026-10-03_BMA_CCTV_Metadata_Request.md`; nothing has been sent from GRP.
- **Built:**
  - `core/flood_evidence/cameras.py`: a registry that fails closed, `frame_capable`,
    `corroboration_role` (at best "an officer can look") and `nearby_cameras`.
  - `core/data/flood_pilot_bangkok_cameras.json`: three labelled **placeholder** cameras near
    Pracha Chuen and Soi Phahon Yothin 37.
  - Routes `/cameras` and `/roads/{road_id}/cameras`.
  - On the page: camera markers (hollow for test entries), and a CCTV row in the evidence card
    giving distance, health, mode and every reason a camera cannot confirm.
  - A coverage row saying "test entries only".
- **Tests:** 23 camera tests, including tweak scenarios 4 (a camera facing away) and 5 (a
  viewer-only camera never reaches frame code). The road lookup is also tested.
- **Next:**
  - When BMA answers, replace the placeholders with real entries (`external_viewer` or `embed`,
    following BMA's permission). Then decide how camera health is checked.
  - Slice 4: OSM schools, hospitals and clinics in the corridor.

### 3 October: Bangkok Live Risk Intelligence, slices 1-2 (ADR-0038)

- **Branch `pilot/river-watch-and-bangkok-flood`, not pushed.**
  - `0d8c285` commits the 2 October Pilot work (River Watch, HAND practice, Thai).
  - The next commits add the Bangkok plan and this build.
- **Inputs, all in `docs/pilot/`:**
  - the owner's spec `Bangkok_Flood_GRP_Pilot_Development_Spec_v0.3.md`;
  - `GRP_Bangkok_Integration_Tweak_v0.1.md`;
  - `expected_outcome.docx` (Thai, four screens).
- **The plan** is `docs/pilot/2026-10-03_Bangkok_Flood_Pilot_Implementation_Plan.md`.
  - Section 2: live source checks.
  - Section 6a: the tweak refinements.
  - Section 6b: the expected-outcome mapping.
  - Section 7: the owner's decisions.
  - Slice order: 1 registry and Floodboard, 2 observe map, 3 CCTV P0, 4 exposure, 5 incidents,
    6 replay, 7 AI.
- **Owner decisions (3 October):** capture now; OSM for schools and hospitals; Hub operators can
  open the view; build slices 1 and 2 first.
  - **Demo corridor, decided later the same day:** Bang Sue and Chatuchak. It is `demo_corridor` in
    the pilot config and the page's default view. Its evidence was Traffy-only at 10:10.
- **Facts measured on 3 October:**
  - Floodboard's `roads.geojson` and `reports.csv` are CC BY 4.0 and need no key.
  - Roads have no IDs; GRP uses a geometry SHA-256.
  - `conf` and `current_weight` decay without a state change.
  - `stats.json` and `feed.json` return 404, and `robots.txt` disallows `/api/cam/`.
  - The BMA water-level entry on data.go.th has only a data dictionary and no licence.
  - The community CCTV list has no licence.
- **Built:**
  - `core/flood_evidence/`: config, Floodboard adapter, observation model, freshness, ingest,
    situation.
  - Migration `20261003_0022`.
  - Worker pulls behind `FLOOD_PILOT_PULLS_ENABLED`, which is on only in `compose.desktop.yml`.
  - `api/flood_pilot.py`: six protected read-only routes under `/api/v1/pilot/flood`.
  - `web/flood.html`, `flood.js`, `flood-i18n.js` and `flood.css`, with a Pilot nav item for
    non-admin `adpc` members.
  - `PilotText.extend` added to `pilot-i18n.js`.
  - The CLI `grpcli/flood_pilot.py`, with `ingest-capture` and `pull`.
  - Redacted fixtures in `tests/fixtures/floodboard/`.
- **Capture still running:** `grpcli/floodboard_capture.py` has been a detached local process
  since 09:28 on 3 October (PID 26672 and its child). It saves both exports every 20 minutes into
  the ignored `.local/capture/floodboard/`.
  - It will not survive a reboot. Restart it with
    `python -m grpcli.floodboard_capture --every-minutes 20`, or replace it with a Task Scheduler
    job.
  - Keep it until the worker pulls have run cleanly for a day.
- **Verified:**
  - 850 tests pass and 2 skip, and Ruff is clean. The permission matrix gives
    `(401, 200, 200, 403, 200)` for the flood routes.
  - The migration ran on the Desktop stack. The worker pulls live: 5,134 roads and 749 reports.
  - The captures were backfilled. Loading them after the live pull exposed an out-of-order bug,
    now fixed and tested.
  - At 09:50: 742 roads had flooding reported now, 129 were not passable by car according to
    Floodboard, 19 were closed, and there were 128 reports in the last hour.
  - The page was rendered headless from the real API answers with a stubbed sign-in: Thai,
    English, an evidence card (`?road=`), and Bang Khen at 504 px (`?area=1005`).
  - **Not verified:** a signed-in browser pass on the real stack.
- **Next:**
  1. Slice 3: manual CCTV `external_viewer` entries for Bang Sue and Chatuchak. Wait for the
     owner's answer on where the camera list comes from.
  2. (Corridor chosen: Bang Sue and Chatuchak.)
  3. Slice 4: OSM schools, hospitals and clinics, with states `potentially_exposed` and
     `access_unknown`.
  4. Add a retention rule for raw fetches before Gate B (about 43 MB a day gzipped).
  5. Add a Bang Bua Thong outline to the area picker from the Thailand hierarchy.

### 2 October: River Watch pilot tab (ADR-0036), committed on 3 October as `0d8c285`

- **What it is.** A new **Pilot** tab (`/pilot.html`), shown to Hub Admins and Platform Admins
  only, that reads the live, public GEOGLOWS river forecast and explains it in plain language:
  - a headline sentence ("expected to RISE until Tue 6 Oct, then go down again");
  - the peak in cubic metres per second, compared with Olympic pools or bathtubs;
  - the middle half of the forecasts, and the forecast run in Bangkok time;
  - the source line;
  - a seven-day SVG chart;
  - "What this is not" and "What to check next" boxes;
  - specialist provenance, with the exact GEOGLOWS response to download;
  - a feed preview that is **not sent** and is built from the same summary as the card.
- **Plans:**
  - `docs/pilot/2026-10-02_Bang_Bua_Thong_GEOGLOWS_River_Watch_Plan.md`, the owner's plan,
    version 2.1. Phase A is the River Watch card, built here. Phase B is a HAND flood-depth
    experiment from Daniel's workflow and the 11-slide architecture deck.
  - `docs/pilot/2026-10-02_Pilot_Tab_Phase_B_HAND_Plan.md`, the Phase B plan for the Pilot tab.
    **B1 is built** (ADR-0037, below); B2 to B4 are not.
    - Possible now, with no keys: B1, a synthetic depth demo with a slider; B2, a synthetic
      GeoTIFF pipeline in the worker; B3, a readiness panel.
    - Blocked: B4, real Q-derived depth. It needs a reviewed reach, HAND or bare-earth terrain, a
      Q-to-H curve on the same vertical reference, a hydraulic reviewer and validation evidence,
      which are data and decisions rather than API keys.
    - Copernicus GLO-30 is reachable without a key, but it is a surface model and poor in towns.
      No HAND tool is installed.
  - The earlier separate Phase A tab plan is no longer in `docs/pilot`; ADR-0036 records that
    build.
- **Owner choices:** show both exploratory reaches, `430537201` (near Nonthaburi) and
  `430392813` (near Bang Bua Thong town), labelled "not confirmed" and given no river name. The
  tab is for Admins only.
- **Code:**
  - `core/river_watch.py`: pure parsing, checks and the one summary shared by the card and the
    feed preview.
  - `api/river_watch.py`: four `protected` `AdminUser` routes under `/api/v1/pilot/river-watch`
    (`reaches`, the card, `feed-preview` and `raw/{run}`), an allow-list, a per-process cache per
    (reach, run) that keeps the raw bytes, a run-list check every 30 minutes, and a fall-back to
    the previous run when the newest fails and nothing is held.
  - `web/pilot.*`, plus the Pilot item in `grp-common.js`, now `?v=20261002a` on every page.
- **Facts measured on 2 October:**
  - the median series is blank at hourly steps and is never filled from `high_res`;
  - `/dates` answers CSV;
  - `gen_date` is the retrieval time;
  - the run is pinned with `date=YYYYMMDD`;
  - `returnperiods` is broken upstream, so there is no "high" line.
- **Verified:**
  - 757 tests pass and 2 skip, including 40 new River Watch tests and 4 new permission-matrix
    routes. Ruff is clean.
  - The API image was rebuilt and serves the routes (401 without a session).
  - Live fetches for both reaches succeeded.
  - The page was rendered in headless Chromium with the real API output and a stubbed sign-in,
    at desktop and 504 px widths, in the latest, older and unavailable states.
  - **Not verified:** a signed-in browser pass on the real stack. Minting a local session cookie
    was blocked, so the owner should open `/pilot.html` after signing in.
- **B1 practice slider (ADR-0037), built the same day:**
  - `core/hand_depth.py` holds the one depth rule: edge = 0 and not wet; missing, negative or
    outside = unknown; NumPy `depth_block` imported lazily.
  - The made-up 12 × 20 grid is served by `api/hand_demo.py` at `GET /api/v1/pilot/hand-demo`
    (`protected`, Admins).
  - `web/pilot-practice.js` draws the dashed "Practice example · made-up ground" section: a
    0-5 m slider, a colour grid with counts, a side view, the H = 3 m worked rule and a "why no
    real map" box.
  - 777 tests pass and 2 skip; ruff is clean.
  - The page was rendered headless with a stubbed sign-in at 1.2 m and 3.0 m, desktop and
    504 px. It has not been seen signed in.
- **Thai version (same day):** the whole Pilot page is now in Thai and English, with a ไทย/EN
  switch.
  - Text lives in `web/pilot-i18n.js` (`PilotText`): static elements use `data-t` or
    `data-t-html`, and the scripts call `say(...)`.
  - The default is Thai. The choice is remembered in `localStorage`, and `?lang=en` overrides it.
  - Dates, numbers and Thai day names use `th-TH`.
  - Server text (river spot names, worked-example places) is mapped by key on the client. The
    specialist scope note and GEOGLOWS error details stay in English.
  - Wording follows the owner's Thai Product Manager guide
    (`docs/pilot/2026-10-02_Bang_Bua_Thong_Flood_Pilot_Product_Manager_Guide_TH.docx`).
  - All 123 keys exist in both languages. Rendered headless in Thai and English.
  - The other improvements from that guide are agreed but not built yet:
    - a "flow, level, depth" explainer;
    - a "missing link" picture showing the flow-to-height step;
    - an example of why heights must share a reference point;
    - separate software and real-world status tags;
    - four plain caveats;
    - a glossary.
- **River map and plain names (same day, ADR-0036 amendment):**
  - "Where is this river spot?" draws the GEOGLOWS model line in orange over OpenStreetMap
    tiles, with the named canals nearby highlighted in blue, using Leaflet from unpkg as Planning
    does.
  - The line and canal geometry are stored in `core/data/river_watch_reaches.json`, which records
    its sources and is packaged through `package-data`. `/reaches` returns it as `map`.
  - `430537201` is now labelled "Big river near Nonthaburi: probably the Chao Phraya (not
    confirmed)". Its line sits on the wide river on the map, and its catchment is about
    148,000 km².
  - `430392813` is "Small canal near Bang Bua Thong town", about 147 km² over 10.6 km, near
    Khlong Lam Ri and Khlong Lak Khon.
  - Overpass was down, so the canal names came from Nominatim.
  - The terms of the Esri Living Atlas GEOGLOWS layer still need to be confirmed.
- **Bangkok by district (same day, ADR-0036 amendment):**
  - The Pilot page has two modes: "บางบัวทอง (2 จุด)" and "กรุงเทพฯ รายเขต".
  - The data was captured once with `python -m grpcli.river_watch_capture --province Bangkok`
    into `core/data/river_watch_bangkok.json`. It covers 50 districts and 58 GEOGLOWS segments:
    17 districts on the Chao Phraya, 11 with only small streams, and 22 with no model river.
  - New routes: `/pilot/river-watch/districts` and `/districts/{code}`.
  - The main river is the one draining the most land. Inland districts carry a red caution box.
  - Pitfall: in Git Bash, prefix `docker exec … /tmp/...` with `MSYS_NO_PATHCONV=1`. Otherwise
    the path is rewritten to a Windows path, and the capture fails only when it writes its output.
- **Not done, by design:** no feed registration, no public endpoint, no thresholds or warnings,
  and no link to Planning or RP100. Next:
  - a hydrologist picks one reach;
  - settle the GEOGLOWS licence (CC BY-NC-SA 4.0 or CC BY 4.0);
  - ask Global Risk how a feed's run time, valid time and reach scope are handled.

### 2 October (later): Mangrove Sprint Lab, a separate project

GRP's code was not changed in this session. The work was a new, independent repository for the
SERVIR mangrove sprint, built from the brief in `docs/adhoc/2026-10-02_Mangrove_Sprint_Lab_Claude_Code_Bootstrap.md`.
That brief is the owner's file and is still untracked here.

- **Where it is:**
  - Local: `D:\adpcworkspace\mangrove-sprint-lab`.
  - Remote: <https://github.com/SERVIRSEA/mangrove-sprint-lab>. The repo is **public**, so it
    holds no internal document links or people's names.
  - Commits: `b7e8b53` and `466d27e` on `main`, pushed.
  - Handover: the lab's own `CLAUDE.md`, with `docs/ACCEPTANCE.md` and `docs/SPRINT_NOTES.md`.
- **The owner's saved git login can push to SERVIRSEA.** Git Credential Manager pushed with
  no org access block. That repo has its own local git name and email, because none is set
  globally.
- **What it is:** a Python 3.12 / uv command-line client called `msl`.
  - It connects over the hosted contribution REST API (`POST /api/contribute`,
    `GET /api/contribute/<id>`) or over MCP streamable HTTP at `/mcp`. The transport is chosen
    explicitly and never falls back to the other.
  - The token comes from SIG's `grp-login.py` helper. The helper is not vendored because it
    states no licence; its SHA-256 on 2 October is recorded in the lab's `docs/CONNECTIONS.md`.
  - It previews manifests locally, sends behind explicit gates, follows status with bounded
    polling, and writes a JSONL trace per operation.
  - An offline demo runs on synthetic data near 0,0.
  - The official MCP SDK is pinned to 1.30, below 2.0, because the 2.x client was reworked.
- **Ported from GRP (from `14e4993`; GRP has no licence file):**
  - `core/contribution_rules.py`: required fields, the 3-40 character layer rule, Drive links,
    contact fields;
  - from `api/mcp_client.py`: the endpoint, the bearer token, and "401 means sign in";
  - from `api/sig_connection.py`: renewing a token shortly before it expires;
  - from `api/langfuse.py`: traces that hold only safe fields.
- **Verified:**
  - 58 tests pass with the network blocked, and ruff is clean.
  - A fresh clone from GitHub installs, passes its tests and runs the demo.
  - Live, with no real token:
    - both endpoints answer 401;
    - a real MCP SDK session with a fake token gives `sign_in_required`.
  - Adapters are tested against fake responses only. Sign-in, `discover`, the `trace-emit`
    resource and any live contribution have **not** been run.
- **Found while testing:**
  - The hosted REST 401 has **no `WWW-Authenticate` header**; the body is
    `{"detail":"login required"}`. The runbook says it does. MCP's 401 does have the header.
    GRP only uses MCP, so GRP is not affected.
  - Mangrove data has no published contract:
    - there is no mangrove pack;
    - `vector` accepts points only;
    - `raster` accepts hazard, risk or vulnerability classes, or population counts.

    The lab reports these as gaps and does not force the data to fit.
- **Cleanup:** only the two scratch folders this task created were deleted (the downloaded
  runbook and helper, and the fresh-clone check).

### 2 October: committed, pushed and rebuilt

- The 29 September-1 October work is committed in three commits:
  - `894eca1`: Share data's "On Global Risk now", the taken-name guard, the 40-character limit
    and the Planning layer picker. These share `api/global_risk_layers.py`, so they are one
    commit.
  - `ec18741`: the guides and the contribution test kit.
  - `e408f96`: the Langfuse plan and proposed ADR-0035.
- The desktop image was rebuilt. `/api/v1/contributions/on-global-risk` and
  `/api/v1/planning/global-risk-layers` are served, and return 401 without a session.
  697 tests pass, 2 skip, and ruff is clean. The staging VM is not deployed.
- Left untracked on purpose: `deliverables/`, the `docs/*_ex1.json` and `docs/receipt_*.json`
  scratch files, the Bang Bua Thong test prompt and report, and the Runbook HTML.

### Session of 1 October: Langfuse plan, and "On Global Risk now"

- **Langfuse plan (not built).** Written as `docs/langfuse-observability-plan.md`, with proposed
  ADR-0035.
  - The owner revised the task: development only; no new retries; question and answer text only
    for approved evaluation cases run by named test accounts; the free Hobby plan with two
    individual seats.
  - Ole is *proposed* as the acceptance reviewer, with Daniel supporting. This is not confirmed.
  - Key gaps found in the current code:
    - one trace per LLM call, not per question;
    - no MCP spans;
    - failed questions are probably never exported, because background tasks are skipped when
      the request raises;
    - missing usage is stored as 0.
  - Start at step L0 of the plan.
- **"On Global Risk now" on the Share data page** (ADR-0032, amendment 10).
  - It lists everything the person's SERVIR account contributed, including contributions sent
    from Claude Desktop. It uses `contribute_status {}` through
    `GET /api/v1/contributions/on-global-risk`.
  - The "Sent from" column reads "This page (GRP)" only for this person's own GRP rows. Global
    Risk does not record which app sent a contribution.
  - Checked live on 1 October: the account holds 3 approved, landed layers:
    - `civil_defence_volunteer_centres_ddpm` `9919c5b9ad4f9aef`
    - `early_warning_towers_test_kovitad` `212436d83e490738`
    - `evacuation_centres_th_test` `c66ade79bc2605ac`

    All three are auto-approved.
  - 697 fast, contract and golden tests pass; 2 are skipped; ruff is clean.
  - The API image must be rebuilt to serve the new route.

### Session of 30 September: Share data page guide

- **New guide:** `docs/guides/share-data-with-global-risk-guide.md`. It walks through GRP's
  Share data page step by step, with the Claude Desktop tool call beside each step. Appendix A
  has the value to type in every form field for each kit dataset. The kit's `drive` step now
  copies it into `.local/data-out/google-drive-upload/`, and `00_START_HERE.md` asks testers to
  pick one route per dataset.
- **Word version to share:** `docs/guides/share-data-with-global-risk-guide.docx`, 12 A4
  pages, also copied into the kit. `scripts/guides/build-guide-docx.js` is now generic: title
  from the `#` line, optional footer label, `###` headings, nested lists and code, links, and
  column widths fitted to the content. Rebuild with
  `NODE_PATH=<dir with docx@9> node scripts/guides/build-guide-docx.js <md> <docx> "Share data with Global Risk"`.
- **Guide v1.1, "Try it yourself":** the owner chose personal test copies for testers. Each
  copy uses `<layer>_test_<initials>`, is labelled TEST, and is withdrawn afterwards. The GRP team
  sends the first test copy and reads the reply before anyone else. If Global Risk
  auto-approves, testers use Check only. Ready-to-paste GRP fields and Claude blocks cover three
  owner-supplied Drive files: towers, volunteer centres, and the population grid. They are also
  in `LINKS.csv`. **On 30 September all three links returned Google's sign-in page, not the
  file**; the owner must set "Anyone with the link". Re-check with
  `curl -sL "https://drive.google.com/uc?export=download&id=<ID>"`.
- **Auto-approve confirmed (30 September).** The owner sent `early_warning_towers_test_kovitad`
  from Claude Desktop.
  - Global Risk replied `approved`, contribution `212436d83e490738`, 1,533 features, "auto-approved:
    this deployment lands contributions without review". Its `how_to_test` text still claims
    staging.
  - Live test layers from ADPC now: that one and `evacuation_centres_th_test`
    (`c66ade79bc2605ac`). Withdraw each before sending its real layer, or answers double count.
  - Whether `contribute_status(action="withdraw")` works on an approved row is **unverified**.
    Global Risk's docs say pending only; otherwise a reviewer must use `contribute_review`.
  - Guide v1.3: a new "Sending means publishing" section. "Try it yourself" is now no-send: Check
    on the page, a Claude **dry run**, and questions about the live test layer. Only the GRP team
    sends. The kit's `00_START_HERE.md` matches.
- **Global Risk limits layer names to 3-40 characters.** This was found on 30 September, when
  the 43-character `early_warning_towers_ddpm_test_yourinitials` was declined with
  "layer must be snake_case: lowercase letters, digits, underscores, 3-40 chars".
  - A declined submit creates no record and no `contribution_id`, and Global Risk had not yet
    fetched the file.
  - GRP now checks the same limit for `layer` on Check (`LAYER_NAME` in
    `core/contribution_rules.py`, with a test). The limit for a table's `dataset` name is still
    unknown.
  - Every real kit name fits; the longest is 36 characters.
  - Guide v1.2 uses short test names: `early_warning_towers_test_`, `volunteer_centres_test_` and
    `population_register_test_`, each followed by 2-6 lower-case initials.
  - The placeholder is now upper-case `YOURINITIALS`, so a copy where it was not replaced is
    refused by both GRP and Global Risk.
  - 689 fast, contract and golden tests pass; 2 are skipped.
- **Kit fixes** in `scripts/prepare_global_risk_contributions.py`, kit rebuilt, and `check`
  passes:
  - the villages `usage_notes` was cut off at 500 characters ("until they ar") and is
    rewritten to fit;
  - the sub-district table dropped `as_of_field: Pop_year`, which is not an output field, and
    maps `pop_year` in `columns` instead.
- **Still inconsistent (not changed):** the page's confirm warning and the old start sheet say
  that every contribution is auto-approved. Global Risk's `contribute_submit` says a clean one is
  staged for review. The guide says the first reply decides.
- **Gap:** the page has no withdraw button. A staged row is withdrawn from Claude Desktop with
  the same SERVIR account, then refreshed with **Check on Global Risk**.

### Session of 29 September (evening): a name is sent once, and planners choose layers

All uncommitted on `main`. 684 fast, contract and golden tests pass, and ruff is clean. The desktop
image was rebuilt.

- **Share data refuses a name Global Risk already holds** (ADR-0032, amendment 9).
  - Global Risk's runbook says "Contributions never overwrite existing entries", so a `layer` or
    `dataset` name that is taken is refused on Check and again on Send. A dialog says Global Risk
    cannot update a contribution and how to replace one. Nothing is sent.
  - A name is taken by any Hub's GRP row in `submitting`, `checking`, `staged` or `approved`, or
    `failed` with `SUBMIT_UNCONFIRMED`. It is also taken by a layer counted in the newest stored
    evidence for any place in the last 30 days, which catches layers sent from Claude Desktop.
  - Weights are exempt: re-sending weights is Global Risk's documented way to adjust them.
  - "Check on Global Risk" now works on approved rows, so a reviewer's withdrawal frees the name.
- **Planning layer picker** (ADR-0034).
  - "Global Risk layers" above the message box: a checkbox list of Global Risk's four
    OpenStreetMap layers, this Hub's contributed layers, and layers seen in your evidence.
  - "Write the question" writes a precise question for the selected district. A sub-district is
    asked as its district, and the question says so.
  - Chosen names go with every Global Risk question as `layers`. The server accepts only offered
    names (`UNKNOWN_LAYER` otherwise).
  - The choice steers the pack's `focus` and the draft (`planning-draft-v5`). It is stored as
    `selected_layers`, and the evidence card and section 5 of the Word summary show only those
    layers, with a "no count returned" row where Global Risk had none.
  - Citations are never filtered. The hazard stays `flood`.
- **Known limitation:** a layer removed by Global Risk's server command rather than a reviewer's
  `contribute_review` withdrawal may still read `approved`, which keeps its name refused. The
  dialog asks for a reviewer's withdrawal for that reason (ADR-0032, amendment 9).
- **The guard covers GRP's Share data page only.** `contribute_submit` called from Claude Desktop
  goes straight to Global Risk. GRP learns of such a layer only once a Planning lookup has counted
  it.
- **One module for layer names:** `api/global_risk_layers.py` is used by the summary labels, the
  picker and the guard.
- **Pitfall found:** `.pw-layers` was already the map's layer panel class. The picker uses
  `.pw-pick`.
- **Verified live on the desktop stack.** A local session for the one planning account was
  minted in the API container, and Chromium was driven headless with Playwright:
  - `evacuation_centres_th_test` (seen in stored evidence) is refused on preview and on send, with
    no row and nothing sent;
  - a fresh name passes;
  - the dialog renders;
  - the picker lists five layers, writes the Samko question, and has no page errors;
  - an unknown layer gives 422.
- **Not yet verified live:** a real Global Risk lookup with layers chosen, and its Word summary.
  Both need the owner's SERVIR sign-in, because the restart cleared SIG tokens. No receipt was
  published and no contribution was sent.
- **Web files are bind-mounted read-only** into the API container (`/app/web`). Edits to `web/`
  are live without a rebuild; Python changes need `.\scripts\docker-desktop.ps1`.

### Session of 29 September: local print artifacts only

Created two user-requested A4 claim-mailing PDFs under `deliverables/claim-mailing-final/`:
an envelope label and a separate contact sheet. They were later updated from the user's local
claim-notice image and visually rechecked as one A4 page each. No claim image was copied into the
repository. No GRP application code, architecture, data, configuration or deployment state changed
in this session. The contact sheet was finalized with the original receipt and contact sheet checked,
the optional damage-notice item left unchecked, and the claim-type note removed.

### Session of 29 September: Global Risk contribution test kit

- **The test files (git-ignored).** `scripts/prepare_global_risk_contributions.py` turns every
  `.local/data-in` dataset into a ready-to-submit contribution under `.local/data-out`. It uses
  the same folders, and each one holds a manifest, the converted file and a `TEST.md`. Nothing
  was submitted.
- **Documents:**
  - Gaps: `docs/global-risk-contribution-e2e.md`.
  - Business-user guide: `docs/guides/global-risk-contribute-guide.md` and `.docx`, built by
    `scripts/guides/build-guide-docx.js`.
- **Before any real submit:** a Global Risk reviewer must withdraw test layer `c66ade79bc2605ac`,
  or the centres are counted twice. Our account is not a reviewer.
- **Checked against GRP's engine:**
  - GRP's stored Samko assessment is 8 potentially exposed and 4 unable to assess; Global Risk
    said 12 of 12.
  - Tha Pla's DOPA polygon is 1,154 km²; Global Risk's is 1,784 km².
- **Source defects:**
  - 650 villages have male + female ≠ total. Summed naively, the villages give 128 million
    people; with GRP's rule the total is 56.6 million.
  - 80 villages have projected coordinates.
- **Open:**
  - Owner decisions: whether to contribute the sensitivity rasters, and the example
    `flood_thailand` weights.

### Session of 29 September (after the crash): Drive kit and summary labels

- **The kit to hand over (git-ignored):** `.local/data-out/google-drive-upload/`. It holds:
  - numbered folders 01-03 to submit, with 04-06 optional;
  - `HOLD_evacuation_centres_until_test_layer_withdrawn/`;
  - `LINKS.csv`, `00_START_HERE.md` and the guide `.docx`.

  It is built by the new `drive` step of `scripts/prepare_global_risk_contributions.py`, and every
  copied file passed `check`. Nothing was uploaded or submitted.
- **Guide:** `docs/guides/global-risk-contribute-guide.md` and `.docx` gained:
  - the folder order and the HOLD rule;
  - a results sheet;
  - questions that publish nothing;
  - Step 6: gather again in GRP, download the summary, and check section 5.

  Rebuild it with `NODE_PATH=<dir with docx@9> node scripts/guides/build-guide-docx.js ...`.
- **Gap 8 fixed (uncommitted):** `api/planning_summary.py` labels GRP-origin layers by exact name.
  The names come from `GRP_ORIGIN_LAYERS` plus the Hub's approved `sig_contribution` names. The
  change also:
  - keeps an unknown count shape as a row;
  - adds Global Risk's hazard and polygon area to section 5 (`core/summary_docx.py`).

  Tests are in `tests/fast/test_planning_summary.py`, and ADR-0033 is amended (item 10). Fast,
  contract and golden tests pass (651). **Rebuild the desktop image before testing** (`build
  migrate`, then `up -d --force-recreate api worker`).
- **New gaps, 21-23 in `docs/global-risk-contribution-e2e.md`:**
  - the summary uses only the downloader's own evidence;
  - GRP always asks for hazard `flood`;
  - the shape of a population count is unknown.
- **Gap 19 is a test-day step:** the one-hour pack reuse. Click "Gather again from Global Risk".
- **Later that day: the name is the key, and the staged case.**
  - The guide and every `TEST.md` open with the layer name and use it in every step.
  - Global Risk's main runbook (section 14) says "Contributions never overwrite existing
    entries". So a corrected file means asking Global Risk to remove the old layer, by name and
    `contribution_id`, before one new submit under the same name (gap 24).
  - The guide now covers all three replies: `approved` (public, only a reviewer can remove it),
    staged or preview (only the submitter and reviewers see it, and the submitter can withdraw
    it) and `declined`.
  - A staged layer reaches GRP's summary only if GRP's SERVIR sign-in is the submitting account.
  - Whether auto-approve is still on is unknown; the first reply will show it.

### Session of 28 September: where things stand

Everything below is pushed. The desktop stack runs it at Alembic `20260928_0021`,
`planning.js?v=20260928g`, `planning.css?v=20260928c`, `grp-common.js?v=20260928b`. **Every rebuild
signs the owner out of SERVIR**; they must sign in again before testing. Almost none of today's work
has been seen by the owner in a signed-in browser: their next report is the acceptance check.

| Commit | What | Detail |
| --- | --- | --- |
| `c5c3db6` | Evidence panel closes when the district changes | 0.0000 |
| `4a14119` | "No centre records" reply; "show global platform evidence" gathers for the selected district | 0.0000 |
| `611b99b` | Conversational chat (Markdown replies, Copy/Retry, follow-ups, one-line progress); fixes a restore fault from `c5c3db6` and the phone top bar on every page | 0.00000 |
| `cf45233` | Global Risk receipt map as a labelled unverified link; evidence CSV and map-link downloads (ADR-0031) | 0.000000 |
| `20fcecd` | **Share data** page: contribute vector/raster/table/document/weights to Global Risk (ADR-0032) | 0.0000000 |
| `16d4997` | **Download summary** (.docx) and centres CSV per district (ADR-0033) | 0.00000000 |
| `8566250` | Province list grouped by NSO region, Bangkok first | below |
| `c907c34` | Lookups survive leaving the page; clearer "no centres" wording; sandbox shelter clean-up | 0.000000000 |

**Province order (`8566250`).** `/api/v1/catalog/provinces` returns `regions` and a `region` per
province, sorted Bangkok, Central (incl. East 20-27 and West 70-77), North (50-67), Northeast
(30-49), South (80-96), A-Z inside each; derived from the province code (`province_region` in
`api/catalog.py`). Real data: 1/25/17/20/14. Assessments shows them as `<optgroup>`s.

**Owner decisions today:** planners (not only Hub Admins) may contribute to Global Risk, including
risk weights; Global Risk's map is offered as an unverified outside link; the sandbox keeps one
shelter version.

**Open, in priority order:**

1. Owner browser acceptance of today's work. In particular: the lookup-resume steps (0.000000000),
   Download summary opening in Word with Thai text and the map picture, the Share data flow, and
   the chat layout on the phone-width view the owner uses (their browser zoom gives a 617 px
   viewport).
2. Withdraw Global Risk test layer `c66ade79bc2605ac` (`evacuation_centres_th_test`) before any
   real centre upload: live for all Global Risk users, unreviewed, has the mislocated Bang Bua
   Thong record.
3. Data-owner questions: Bangkok (BMA) shelters and the other 256 districts with no records;
   sensitivity index meaning; disability classes.
4. Ask Global Risk for: a typed `displayed_layer` in `ui_embed`, a PNG/GeoTIFF export per receipt,
   and the defects D-01 to D-11 in `docs/GRP_Test_Report_BangBuaThong_2026-09-24.docx` (owner's
   file, untracked).
5. Engineering: ESLint `no-undef` in CI (a throwaway run found 0 errors all day; every change was
   checked that way); split `web/planning.js` (now about 4,100 lines); Playwright tests for the
   Planning page; a worker job for a sharp district flood map (the summary uses the ~1.9 km per
   pixel preview).

**Untracked on purpose:** the owner's runbook, Bang Bua Thong test prompt and report, and three
example JSON files in `docs/`. Ask before committing them.


### 0.000000000 One shelter version, and lookups survive leaving the page (28 September, latest)

**Shelter clean-up (sandbox, owner's request).** The owner kept switching shelter versions because
some districts showed no points. The versions were identical (10,303 points each), and every
switch gave the same count (Chanuman 0/0, Ban Dung 36/36): the zeros are the data gap (256 of 929
districts have no records). Kept **`a18b19dd`** (current, `grp-shelters/7`). Deleted the six old
copies (`37108d23`, `da769049`, `1a0adc50`, `61a17773`, `6ff9adda`, `8f47dff2`), with the
40 assessments that used them, their import jobs, file rows and storage folders. Backup first:
`/tmp/before-centre-cleanup.dump` in the db container (pg_dump -Fc). The synthetic test set
`01a0ce85` stays. The empty-district wording now says it is a data gap the same in every version
(Planning centre list; Assessments shows "No centres in the data").

**Lookups survive leaving the page.** The owner started a Global Risk lookup, switched page or tab,
and came back to find the conversation gone while the top bar showed jobs running. A running
lookup is now saved in `localStorage` (`grp.planning.pending`: job, question, start time, owner,
Hub). On load, Planning:
- appends any answers the server saved that this tab lacks (`syncTailFromServer`);
- then gives each still-running lookup its progress card back, with the real elapsed time, and
  shows its answer through the same `showAnswer` path as a live request (`resumeLookups`).

A job the server has already dropped (older than 30 min) falls back to the saved conversation.
`planning.js?v=20260928g`. **Not yet checked in a signed-in browser.**

### 0.00000000 District summary download (ADR-0033, 28 September)

The owner asked for everything about a district "in one docx" with a picture and the statistics
tables. **Download summary** (chat header, and the evidence panel's Download menu) gives a Word
document: at a glance, map, centres (where people could move and every centre), people, Global
Risk evidence, limits, and sources. **Evacuation centres (.csv)** gives the full table.

- `api/planning_summary.py` reads everything from the database via the page's own functions;
  `core/summary_docx.py` renders. `python-docx` is now a runtime dependency (image rebuilt).
- The map picture is drawn by the browser on a canvas from data (OSM tiles with CORS, flood
  preview, outline, centres by status, legend), because the map is hidden on phones.
- Only this district's own Global Risk evidence is included (canonical place match).
- Checked: tests (golden docx, CSV, fast evidence-matching, permission matrix), real reports
  generated in the container for Mueang Amnat Charoen and Bang Kapi, and the canvas drawing in a
  throwaway page with real OSM tiles. **Not checked:** the button in the signed-in page and opening
  the file in Word.
- Follow-up: the flood preview is ~1.9 km per pixel. A sharp district flood map needs a worker job
  that clips the full-resolution raster.

### 0.0000000 Share data with Global Risk (ADR-0032, 28 September)

The owner asked for planners to send data to Global Risk ("they will parse the Google Drive
link") and be told whether it landed, then use it. They pointed to the runbook
`docs/Adding your flood-preparedness sources — Runbook.html` and their Bang Bua Thong test
(`docs/GRP_Capability_Test_Prompt_BangBuaThong_v1.0.md`, `docs/GRP_Test_Report_BangBuaThong_2026-09-24.docx`,
untracked, owner's files). Owner choices: **planners too**, **include weights**.

- New page `web/contribute.html` ("Share data" in the top bar), `api/contributions.py`,
  `core/contribution_rules.py`, `core/contribution_models.py`, migration `20260928_0021`
  (applied on the desktop stack).
- Flow: Check (preview, nothing sent) → exact manifest + "public for every Global Risk user at
  once" warning + tick box → Send → background job → top-bar notice. Drive share links are
  converted to `uc?export=download&id=`; folders refused. Point files are downloaded from
  Drive/GitHub only and refused if they have contact fields. An unanswered submit is reconciled via
  `contribute_status`, never resent blindly.
- Required fields came from Global Risk's gate: four empty-manifest submits (vector, raster,
  table, document), all declined, no record left. A fifth for `weights` was blocked by the
  permission check, so weights fields come from the runbook.
- **Global Risk auto-approves right now**: a successful submit is live for everyone at once.
- **Decide first:** withdraw test layer `c66ade79bc2605ac` (`evacuation_centres_th_test`,
  live, unreviewed, has the mislocated Bang Bua Thong record) before uploading real centres.
- 633 passed, 2 skipped. **No real contribution was sent.** Browser: page layout checked signed
  out only; the send flow is covered by `tests/fast/test_contributions.py` with a fake Global Risk.
- The sensitivity drafts in `.local/contrib/manifest-draft.json` do not fit the raster gate
  (need `layer` `vulnerability_*`, `legend`, `declared`, classes 1-5, not 0-1 floats).

### 0.000000 Global Risk map link and downloads (ADR-0031, 28 September)

The owner asked to use the `ui_embed` link so planners can click and download it. A live
`ui_embed(hazard_map)` call showed the link is `/?embed=hazard_map&receipt_id=<id>`, which GRP's
`/embed/hazard_map/<id>` rule rejected, so **no real map link had ever reached a planner**. It also
names no displayed layer, so ADR-0014 still withholds the in-page embed (G-17: `severity` may be
risk). The owner chose "Link, labelled unverified":

- `embed_url` accepts the live form only when it names the receipt just published. The publish
  response adds `map_link` and `map_link_verified`; `map_url` (the embed) is unchanged.
- The chat answer and the evidence panel show "Open Global Risk map ↗" (new tab) with the caveat,
  plus Copy link. The Download menu adds **Evidence table (.csv)** (exposed of total, citations,
  gaps; no risk fields; spreadsheet-formula cells neutralised) and **Global Risk map link
  (.html)** (a small page that opens the live map).
- A map image is impossible from GRP. **Ask Global Risk** for a typed `displayed_layer` in
  `ui_embed` and a PNG or GeoTIFF export per receipt.
- `planning.js?v=20260928c`, `planning.css?v=20260928b`. 592 passed, 2 skipped. Stack rebuilt.
  **Not yet seen with a real receipt**: none has ever been published from this stack. To test,
  sign in with SERVIR, ask a district question, then "Verify & create public receipt" (this
  creates a public record on Global Risk).

### 0.00000 Conversational chat layout (28 September, later)

The owner said the chat looked "very dummy" and asked for something like Claude Cowork.
`planning.js?v=20260928b`, `planning.css?v=20260928a`, `styles.css?v=20260928a` on every page.

- Plain assistant replies were set with `textContent`, so `**bold**` and `- ` lists showed as raw
  symbols. They now go through `renderBrief` (numbered lists added; `[n]` stays text when there is
  no evidence to open). Replies have no bubble; user messages are soft right-hand bubbles.
- Evidence answers show the brief directly. Counts and the real `grp_trace` step times fold into one
  `details.pw-work` line. The badge, the no-live-source note, the restored warning and the label
  stay visible (governance signals).
- The live progress steps are **simulated** (the lookup status has no current step), so they are
  worded neutrally and never become a "worked for" record; only real timings do.
- Copy on every reply; Retry only on error rows. Follow-up chips on the latest answer only, and never
  with words matching `EXPLICIT_ASSESSMENT_PATTERN`. Restored messages get no animations or chips.
- **Bug from `c5c3db6`:** restore called `renderEvidence(undefined.payload)` when no panel was open,
  saving "Cannot read properties of undefined (reading 'payload')" into the tab on each reload.
  Fixed, and restore filters those saved rows.
- **Shared top bar:** a later `.grp-topbar { height: 56px }` in `styles.css` overrode the ≤900 px
  `height: auto`, so the wrapped menu overlapped the page on every screen. The owner's browser
  zoom (viewport 617 px) puts them in the phone layout, so check that layout first.
- Browser-checked on the desktop stack at both widths with one router-only question. A fresh Global
  Risk answer in the new layout is **not yet seen** (SERVIR was signed out).

### 0.0000 Evidence panel follows the district (28 September)

The owner selected Bang Kapi and still saw "Global Risk analysis area: aoi[Bang Phli District]
225 km²". That was the 26 September Bang Phli evidence, restored from the saved conversation
(ADR-0029, intended) but left open in the evidence panel after the district changed (the bug).
Changing district now closes an open Global Risk evidence panel (the chat card stays and reopens
it), and a tab restore only reopens evidence whose `area.requested` matches the selected district.
`planning.js?v=20260928a`. Not yet viewed in a browser.

**Follow-ups, done the same day:**

- **256 of 929 supported districts have no shelter records** in the then-current shelter data (every version identical)
  (44 of Bangkok's 50; Bangkok has 8 records in all, Nakhon Ratchasima is missing 25 of 32
  districts). That's a gap in the source data, not a bug. A finished result with `in_scope == 0` now
  gets a fixed reply saying the data has no records there and that this isn't a finding of no
  shelters. It points to Global Risk evidence and the data owner, and the model is never asked
  about an empty result. **Ask the data owner** whether Bangkok (BMA) shelters exist in another list.
- **"show global patform evidence"** with a district selected was routed `cannot`. Router
  `planning-router-v3` is told about it, and a server rule (`EVIDENCE_REQUEST_PATTERN`: show, get,
  gather, open, see or give, then evidence or Global Risk/platform) turns a placeless `cannot`
  into `sig_flood` for the selected district. "what is evidence?" and a request with no district
  selected are unchanged.
- 590 passed, 2 skipped, Ruff clean. Desktop stack rebuilt, so SERVIR sign-in is needed again.

### 0.000 Sensitivity indicators on the map (ADR-0030, 25 September, late)

The owner asked what the three vulnerability layers contain and chose "Full map treatment" and
"Prepare, you approve submit". Measured facts that drove it:

- Child and older-person sensitivity are continuous 0-1 **indices** with no nodata declared. The
  source writes **0 over the sea and neighbouring countries**; inside Thailand only about 2% of
  cells are 0. Clip to Thailand before using them for anything.
- **The index is one value per sub-district**, painted onto the 12.5 m grid: in each of
  Kanthararom's 16 sub-districts one value covers 95-100% of cells. A centre's value is its
  sub-district's value, and the UI says "Sub-district child sensitivity 0.40 · older-person
  sensitivity 0.45". A cleaner contribution may be a table keyed by sub-district code; ask the data
  owner whether that table exists. Disability is an ordinal class 1-4 and is **class 1 in all but
  1,234 of 40,951,275 sampled cells**, so it drew as one flat colour (preview stretch 1.0-1.000005).
- At the 10,303 current centres, 0.4% are NaN, 3.3% / 1.5% are exactly 0, and the point value
  agrees with the 250 m mean to 0.02 at every quartile. So a point sample is honest and needs no
  smoothing method.

| Commit | What |
| --- | --- |
| `679038b` | ADR-0030; Leaflet panes (`grpSensitivity` 350, `grpSensitivityMask` 380, flood and pins above); a mask dimming everything outside the selected district; a legend "lower to higher, relative index, not a number of people, about 1.4 km per pixel"; disability `planner_status: "withheld"` with its reason from `/maps/layers` |
| `a2d1678` | A question about children, older people, disability or vulnerability (English or Thai) carries one digit-free GRP citation saying which indicators exist and that no count exists. A plain flood question does not get it, so it keeps its receipt |
| `d259cb6` and the commit after it | Migration `20260925_0020` `centre_indicator_value`; `python -m grpcli.sensitivity build`; `POST /api/v1/maps/centres/indicator-values` (in the permission matrix); the centre list and popup show "Child sensitivity 0.42 · Older-person sensitivity 0.51 (relative index, 0 to 1; not a count)" |

**Rules a next agent must keep (ADR-0030 decision 3):** the per-centre value is display context. It
never enters an assessment, a centre status, sorting, filtering, a score or an AI prompt.
`test_no_assessment_chat_or_ai_path_reads_centre_values` fails if any other module reads the table.
This does **not** amend ADR-0015 or DEP-07.

**Done on the desktop stack** (10,261 of 10,303 centres have a value; rerun is idempotent at 20,606 rows). **After any future deploy,** run `docker compose -f deploy/compose.desktop.yml exec -T worker python -m
grpcli.sensitivity build` once, and again whenever a new centre or sensitivity version becomes
current. Until then the centre popups simply show no sensitivity line.

**Global Risk contribution: prepared, not submitted.** Two derived GeoTIFFs (EPSG:4326, 0.0025
degrees by area average, nodata -9999, COG with DEFLATE) plus `report.json` (SHA-256, size, bounds,
value range) and `manifest-draft.json` are in `.local/contrib/`, which is git-ignored. Both are
clipped to the Thailand outline, because the source's 0 padding would otherwise claim "lowest
sensitivity" for the sea, Myanmar and Cambodia. Child SHA-256 `acbb0d1a...`, 6.5 MB; older-person
`fbe09c44...`, 6.4 MB. Checked against the source at 3,000 random cells: 100% identical overall and
99.6% at coast and border cells (the rest are sub-pixel projection edges). Disability
was not prepared. **To submit:** the owner hosts both files at a public direct-download URL (no
login, no HTML interstitial), confirms or corrects the licence and vintage in the draft, and says
go. Then `contribute_submit(kind="raster", manifest=...)` once per layer; it lands **staged**
(only the contributor and reviewers see it, and it can be withdrawn with `contribute_status(action=
"withdraw")` until a reviewer approves). Test it with `assemble_pack` before asking for review. Do
not retry a timed-out submit: list with `contribute_status` first. Global Risk's embedded
`hazard_map` is not known to draw a contributed vulnerability layer, so the overlay with flood stays
on GRP's own map.

The files were first built by area average, which blended the source's 0 padding into coastal and
border cells; they were rebuilt with the nearest source cell and clipped on cell centres, and the
SHA-256 values in `report.json` and `manifest-draft.json` are the rebuilt ones.

**Two silent-failure lessons from this slice.** (1) Each district on the map is an `L.geoJSON`
group with no `getLatLngs`, so the first mask read nothing and never drew; it now reads
`state.selected.geometry`. (2) The map previews carry the unclipped wash outside Thailand (known gap,
ADR-0030). Neither the mask nor the legend nor the centre line has been viewed in a browser yet.

### Session of 25 September (evening): where things stand

`main` at `32bd818` plus this note, pushed; CI green through `22110e1`. 573 tests pass, 2 skip,
Ruff clean. Desktop stack rebuilt after every change, Alembic `20260925_0019`, serving
`planning.js?v=20260925l` and `planning.css?v=20260925g`. **Every redeploy drops the in-memory
SIG tokens, so the owner must sign in with SERVIR again before testing.**

| Commit | What | Owner said |
| --- | --- | --- |
| `3b221b2` | `grp` to `grpcli` rename proved on Linux CPython 3.12.14 (548 passed); install docs say `.[dev,gis]` like CI | — |
| `241313b`, `7a3ae55` | Durable assistant memory, ADR-0029 (Section 0.0) | "i ask same question he should not look up mcp again?" |
| `22110e1` | Planners see "Global Risk", not "SIG"; globe avatar instead of "AI" (Section 0.00) | "I dont like the word SIG call" |
| `cb00886` | "Show these N centres on the map" did nothing: the handler called an undefined `centresLayer` and an out-of-scope `centersToggle` | "when i click show these 2 cnters on the map .. it is nothing happen" |
| `32bd818` | The centre list and popup no longer print a bare "N/A" under an unassessed centre's name; pin, legend, filter and summary still mark it | "remove N/A from the tail of evacuation center name ... look like defect" |

**Owner has not yet re-tested any of these.** Their next report is the acceptance check. The
five-step memory test is in Section 0.0.

**How the map-button bug was found, and how to stop the next one.** The fast tier never executes
browser JavaScript, so an undefined name only fails when someone clicks. ESLint `no-undef`, with
browser globals plus `GRP` and `L` (Leaflet) declared, flags both names in the old file and finds
nothing across all eleven `web/*.js` today. It was run from a throwaway install outside the repo.
**Recommended next step, about 15 minutes:** add that check to CI. It needs a small Node step,
which is why it was not added without asking.

**Both owner questions are answered and done:** the sign-in, registration and admin sign-in pages
now say Global Risk too, and the chat header's allowance pill shows a globe instead of "AI" (its
spoken label is still "AI allowance"). `admin-login.js` and `register.js` had no `?v=`, so a browser
could keep the old text; both are now `?v=20260925a`.

**Still next, from the list above:** the data-owner questions (longest lead time), the G-16
approval record, `KNOWN_UNCOVERED` burn-down, and splitting `web/planning.js` (about 3,400 lines,
which is where the map-button bug hid).

### 0.00 Naming: planners see "Global Risk", not "SIG" (25 September)

The owner asked for "Global Risk" instead of "SIG", and a globe instead of the letters "AI" on the
assistant's avatar. Every planner-visible string on the Planning page, and the API text that reaches
the chat (labels, errors, area and map checks, lookup failures), now says Global Risk. The router and
brief prompts tell the model to use the name too, so their versions moved to `planning-router-v2` and
`planning-draft-v4`. The sign-in, registration and admin sign-in pages followed on the owner's
request, as did two chat error messages the first pass missed ("connect to SIG evidence", "SIG
evidence is not available"). **Unchanged on purpose:** identifiers (`sig_*`, the `sig_flood` mode),
error codes such as `SIG_REAUTH_REQUIRED`, audit action names, comments, docstrings, OpenAPI
summaries, and the admin/platform pages' AI settings wording. Asset versions are now `planning.js?v=20260925l` and `planning.css?v=20260925g`.

### 0.0 Latest: the assistant remembers (ADR-0029, `241313b` and `7a3ae55`, 25 September)

The owner asked: "the chat AI remember the context of user yet .. i ask same question he should not
look up mcp again?" Before this change it forgot after 5-10 minutes, on an API restart, on a new
sign-in and when the tab closed. Now:

| Situation | SIG called? | What the planner sees |
| --- | --- | --- |
| Identical question, same sign-in, within 60 min | No | Instant answer, "Answered immediately" |
| Any question about a place gathered in the last 60 min, even after a restart or a new sign-in, even with SERVIR disconnected | No, and no MCP connection is opened | ~40 s (brief only). The card says "SIG evidence gathered HH:MM, N min ago · reused, no new SIG call · Gather again from SIG" |
| Evidence older than 5 min | No | The brief is shown, but the badge reads "Gather again to publish" and the evidence panel offers "Gather fresh evidence to publish" instead of a receipt |
| New tab, closed tab, new sign-in | — | The conversation is drawn back from the server (newest 60 messages, 30 days) |
| "New conversation" (chat header, click twice) | — | Forgets the conversation **and** the reusable evidence for this person in this Hub |

Where it lives: `api/planning_memory.py` (constants, reuse and publish rules), `core/planning_memory_models.py`,
migration `20260925_0019`, and `GET/DELETE /api/v1/planning/conversation` in `api/planning.py`, both in
the permission matrix rather than `KNOWN_UNCOVERED`. The identical-question cache in
`api/planning_cache.py` stays in process memory because its answers carry a session-bound publish
token.

Verified: **573 passed, 2 skipped**, Ruff clean. The desktop stack was rebuilt with
`.\scripts\docker-desktop.ps1` and is at Alembic `20260925_0019`. The upsert, the aware-datetime age
check, the insert race (the savepoint rolls back and the session stays usable), expiry and pruning
were run directly against the desktop PostgreSQL and cleaned up. **Not yet verified in a browser
by the owner.** The restart dropped the in-memory SIG tokens, so the owner must sign in with SERVIR
again before testing.

**Owner acceptance test**, in order:

1. Sign in, ask a flood question about a district (about 3 minutes, one SIG gather).
2. Ask a *different* question about the same district. It should answer in under a minute, and the
   card should say "reused, no new SIG call".
3. Close the tab, open `/planning.html` again. The conversation should come back.
4. Wait more than 5 minutes after the first gather, then open that card's evidence panel (or ask
   another question and open the new one). It should offer "Gather fresh evidence to publish"
   instead of "Verify & create public receipt", and the badge should read "Gather again to
   publish". The server also refuses a stale draft at publish time (`PUBLISH_NEEDS_FRESH_EVIDENCE`).
5. "New conversation" twice: the chat empties, and the next question gathers from SIG again.

**Behaviour change to tell the owner:** the conversation now survives sign-out and is kept on the
server for up to 30 days. Only that person can see it, and "New conversation" deletes it. This amends
ADR-0004's "chat text is not stored". A restored "Confirm the district" message comes back without
its button (known gap, ADR-0029).

**If it misbehaves, look here first:** a card with no "gathered" line means `planning.js` is cached,
so check that `?v=20260925l` is served. A 422 on the first question after a restore means the
restored `history` broke `ChatTurn` validation, which `test_a_restored_history_always_validates`
should have caught. For a SIG call where reuse was expected, compare `place_key`: the pack is keyed on
the canonical SIG place, so a differently spelled place is a different key by design.

Read this section, then `AGENTS.md`, then Section 7. **Ignore `next-action-for-codex.md`** — it is an
untracked note from 21 September whose whole Slice 1 and Slice 3 are already delivered. Details and
evidence are in Section 7.

**State:** `main` at `7a3ae55`, pushed. 573 tests pass, 2 PostgreSQL-only skip, Ruff clean, on
**win32 Python 3.12** and (at `417e1d6`) on **Linux CPython 3.12.14**. Alembic head
`20260925_0019`, and the running desktop database is at the same revision. The stack was rebuilt and verified after every change below. Working tree clean apart from
two untracked user-owned planning notes, which must be left alone.

**Five things that will waste your time if you do not know them.**

1. **Never run pytest through a pipe before committing.** `python -m pytest -q | tail -3` returns
   `tail`'s exit code, so a `&&` chain pushes a red suite. That happened once this session (`5a1d4a4`,
   fixed in `acabeef`). Run it bare and read the summary.
2. **The web assets are cache-busted and the versions are pinned by a test.**
   `tests/fast/test_auth_entry.py` asserts the exact `?v=` of `planning.js`, `planning.css`,
   `assessments.js` and `styles.css`. Editing one of those files without bumping its query string in
   the HTML *and* the assertion means a browser keeps the old file, which looks exactly like a change
   that did not work. Current: `?v=20260925l` for `planning.js`, `?v=20260925g` for `planning.css`.
3. **Restart with `.\scripts\docker-desktop.ps1`, never bare `docker compose up`** — see 0.2 below.
4. **The fast tier runs on SQLite and cannot catch every SQL defect.** A `GROUP BY` over a
   `func.substr(...)` expression passed every fast test and failed on PostgreSQL, because SQLAlchemy
   binds the arguments separately in `SELECT` and `GROUP BY`. Any new aggregate query must be run
   against the desktop database before you believe it.
5. **Do not recreate the API while the owner is using it.** A SIG lookup takes about 200 s and
   `SessionTokenStore` keeps upstream tokens in process memory by design, so a restart kills the
   in-flight request ("Failed to fetch", with no trace, because the trace lives in the response) and
   drops every SIG token, forcing a SERVIR re-login. Ask first, or deploy when they are idle.

**Epic U (planner workspace UX) is complete**, U1-U5, all five raised by the Product Owner on
25 September. `docs/backlog.md` has each item struck through with its commit. The owner has **not yet
re-tested U3, U4 and U5** — treat their next report as the acceptance check, not these notes.

| Item | What changed | Commit |
| --- | --- | --- |
| U1 | People tab is a pure function of state, so it cannot flap between real figures and the raster fallback | `3652ad6` |
| U2 | Area picker is province → district → sub-district with a type-ahead; the catalogue call went from 63,180,918 to 384,708 bytes | `622f0f8` |
| U3 | Assessment history states the outcome in words, one action per row, latest five with a toggle | `1c55d83` |
| U4 | `.button--compact` at 2.2rem for utility actions; exactly one primary per page | `2d87f43` |
| U5 | Assessment → Planning resolves the area across levels, drops the stale selection, aligns the return period, and states the carry-over | `2d87f43` |

**After Epic U the owner reported four more things, all fixed on 25 September.** These are the
answers to "the assistant does not remember", "it calls SIG every time", "it has no history" and
"we don't have key-value pairs intelligent enough to show an answer on the map".

| What | Why it happened | Commit |
| --- | --- | --- |
| Every chat message loaded 8,365 boundaries with full GeoJSON: **8,778 ms**, now **205 ms** with `load_only` | A place-name match never needed geometry. Deferred, not dropped, so a missed `.geom` access still returns the right value | `7f28681` |
| A SIG pack is reused for five minutes per session and place (**superseded by ADR-0029**: 60 minutes, per person, in the database) | `assemble_pack` was **149 s of a 200 s** answer and ran again for every question about the same district, because the answer cache keys on exact message text and each chip phrases it differently | `7f28681`, `241313b` |
| The brief now receives the last six turns | Only the router got history, so the brief restated everything every time | `7f28681` |
| An answer's named centres resolve to feature ids | Name-string matching fails on a truncated or reworded name. GRP issues a ref per centre, the model marks them, `core/answer_references.py` resolves and validates | `6a76e05` |
| "Unable to assess" reads **N/A** everywhere a planner sees it | The phrase was on every pin, in the legend, the filter, the metric card and the chat. The stored status keeps its approved name | `23db1a0` |
| The chat panel is draggable, the area popup folds, an explanation can point at the centres it names | The popup stacked three tables and grew past the viewport; the panel was a fixed 360-440 px | `9bcd028` |
| A brief is no longer discarded for a missing heading | Any single preflight issue replaced it with a bullet dump. Only a brief that is **ungrounded** is replaced now; a badly structured one is shown and still refused a receipt | `5e4163f` |

Three of these changed a prompt, so the prompt versions moved: `DRAFT_VERSION` to `planning-draft-v3`
and `EXPLAIN_VERSION` to `result-explain-v2`. `llm_usage` records the version, so **bump it whenever
you change an instruction string** or two different prompts end up attributed to one version.

**The owner is planning a golden-question evaluation** (facts and evidence by code, meaning by a
judge model). `docs/backlog.md` Epic V records what the platform already exposes for the code lanes,
so the harness is not built around parsing prose: `focus.centers` and `focus.unresolved_references`
for facts, `_draft_issues` and the `trace` for evidence. Keep the judge out of those two lanes.

**Rebuild before testing.** The desktop image is `grp-api:desktop` and the `migrate` service
carries the build, so `docker compose -f deploy/compose.desktop.yml build api` reports "no services
to build". Use `build migrate`, then `up -d --force-recreate api worker`. A container quietly
running older code is the single most common way to conclude a change did not work. Confirm with
`docker compose ... exec -T api python -c "from core.local_evidence import cited_local_numbers"`.

**If `build migrate` produces no output and never finishes**, it is the BuildKit cache, not the
Dockerfile. This happened at 640 entries / 26 GB: the build hung before emitting a single line.
`docker buildx prune --filter until=24h -f` freed 5 GB and the same build then completed in 22
seconds. Prune cache only; leave images, volumes and the database alone.

**What this session changed, in dependency order:**

| # | Commit | Change |
|---|---|---|
| 1 | `84c4ff7` | `Boundary.country_name`, nullable, set by both importers; migration `..._0015` backfills only the two exactly-named Thai deliveries |
| 2 | `84521f3` | `_canonical_sig_place` reads the recorded country and declines when there is none; `_sig_context_boundary` logs a missing parent district instead of falling back silently |
| 3 | `d43630f` | ADR-0026, the code review in Section 7, and the docstring making `hub_dataset_selection` reserved-by-design |
| 4 | `a2f7e5c` | `docs/vulnerable-people-data-proof.md`: what the vulnerability data can and cannot say |
| 5 | `c6490e3` | Shapefile encoding recovery — a declared `.cpg` encoding is recovered, not abandoned for a guess |
| 6 | `79ea577` | Village population imported; per-area totals aggregated at import time into `area_population_summary` |
| 7 | `9365e83` | `GET /api/v1/catalog/areas/{id}/profile` and the Planning map click popup |
| 8 | `ec3672a` | ADR-0027 and the labelling it obliges |

**Three things a next agent will otherwise get wrong:**

1. **Do not add a local vulnerability calculation.** The approved 40/35/25 weights are display and
   evidence only; `DEFAULT_WEIGHTS` has no consumer outside `core/risk_recipe.py`, and
   `core/assessment_jobs.py` refuses any submission carrying a `vulnerability_version_id`. A
   vulnerable-person count is **not obtainable** from this delivery — see
   `docs/vulnerable-people-data-proof.md`. DEP-07 and ADR-0015 both have to move first. An earlier
   session was interrupted mid-way through acting on a chat approval for exactly this; it left
   nothing in the tree, and what actually remains is the G-16 **record**, not code.
2. **The village population numbers are real but their source columns are not confirmed.** They are
   labelled "Registered village population" with an explicit caveat, per ADR-0027. Never relabel them
   as vulnerability, age or disability. If the data owner corrects the column meanings, the label and
   the numbers change together under a new importer version.
3. **`read_vector_explicit` is shared by every importer and the inspector.** The encoding change is
   system-wide by design. Only `village.shp` takes the recovery path; the other seven delivered
   shapefiles decode on their first candidate.

**Recommended next work, smallest first:**

1. ~~**Prove the rename on Linux.**~~ **Done 25 September at `417e1d6`.** In a clean
   `python:3.12-slim` container (CPython 3.12.14, glibc, stdlib `grp` loaded from
   `lib-dynload/grp.cpython-312-x86_64-linux-gnu.so`), `import grpcli` resolved to the repo,
   `python -m grpcli.bootstrap --help` ran, and the suite gave **548 passed, 2 skipped**, the same
   as win32. Two setup facts it exposed: the fast tier needs the `gis` extra as well as `dev`
   (`pip install -e ".[dev,gis]"`, because `core/gis.py` imports numpy and rasterio at module
   level), and a `-slim` image needs `apt-get install libexpat1` for rasterio's wheel. To repeat:
   `git archive HEAD | docker run --rm -i python:3.12-slim sh -c '...'`.
2. **Send the data owner two asks in one message:** confirm the four village population columns
   (with the 385 identity violations and the fifteen implausible rows), and confirm whether any age
   or disability breakdown exists anywhere in the delivery. Both are in
   `docs/vulnerable-people-data-proof.md` ready to paste. Longest lead time, start today.
3. **Replace the G-16 placeholder approval** with a new audited recipe version carrying the formal
   SIG approval reference. Data task, not a calculation.
4. **Burn down `KNOWN_UNCOVERED`.** 18 protected operations are exempted from the permission matrix
   by name; the ratchet keeps the list honest but does not shrink it.
5. **Carry the country properly for a second Hub.** `country_name` is set from a per-module constant.
   A second Hub's delivery must set its own, and `Hub` still has only a code and a name.
6. **Split `web/planning.js` and `api/planning.py`** before adding more. Both grew again this session.

**Still deliberately not done:** dropping or using `hub_dataset_selection` (needs its own ADR, see
Section 7); any browser upload, real flood assessment or vulnerability raster import (ADR-0008,
DEP-05, DEP-07); staging deployment, which remains implemented and Compose-validated but never run
on the VM.

---

## 0.1 ADR-0028 slices 1-3 are implemented

A Planner asked whether six typical questions are answerable. Of the six, the risk-weights one
already worked; slices 1-3 below make three more answerable, and two stay refused by design.

| Slice | What it does | Where |
| --- | --- | --- |
| 1 | Appends GRP's own rows to the SIG citation list before the single draft call, so the brief can cite them | `core/local_evidence.py` |
| 2 | Derives a facility type from the delivered Thai name at import time and counts it per area | `core/facility_types.py`, migration `20260924_0017` |
| 3 | Samples village points against the hazard tiles outside the request path and stores one row per area | `core/village_flood_exposure.py`, `grpcli/exposure.py`, migration `20260924_0018` |

Verified on the desktop stack, not only in tests: migrations `0017` and `0018` applied to
PostgreSQL, `python -m grpcli.exposure build` wrote 8,133 area rows from the real 80,397 villages,
and a shelter re-import plus baseline activation classified 8,813 of 10,303 centres. Kanthararom
reads 7,176 residents in 19 villages inside the RP100 extent; Chiang Yuen reads 9 centres as 6
government offices, 2 schools and 1 unrecognised.

Three things a next agent should not redo from scratch:

- Do not add RAG. The questions are numeric aggregations over structured rows; embedding retrieval
  would supply approximate text where a Planner needs an exact count.
- Do not add a tool-calling loop without settling AI-09 first. `run_ai_call` reserves, calls once
  and settles one `request_id`; N provider calls per message has no representation in that ledger.
- `grpcli.exposure build` is not wired to anything automatic. Re-run it whenever a new village or
  hazard version becomes current, and note that a re-import lands as `technically_valid` and is
  invisible until `activate_mvp1_baseline` moves `is_current`. A superseded exposure table logs a
  warning naming the area rather than going quiet, so grep `grp.local_evidence` if an exposure
  figure disappears.
- A brief that quotes a GRP figure cannot be published as a SIG receipt, by design: SIG's
  groundedness gate holds only the SIG pack. The receipt is withheld with the reason shown. Do not
  "fix" this by sending GRP citations to `publish_answer`.

Still refused by design, and no table fixes them: which centres are good candidates as a safe
place, and where to install early-warning sensors. Both are suitability recommendations that
`DRAFT_INSTRUCTIONS` forbids and `api/assessments.py` disclaims. Buildings affected by RP100 needs
a `building_footprints` Data Library category that does not exist, so SIG remains the only path.

## 0.1.1 How to see slices 1-3 working

```bash
docker compose --env-file .env -f deploy/compose.desktop.yml build migrate
docker compose --env-file .env -f deploy/compose.desktop.yml up -d --force-recreate api worker
docker compose --env-file .env -f deploy/compose.desktop.yml run --rm migrate   # head 20260924_0018
```

Sign in again afterwards: recreating the API drops the session.

**Slice 2 and 3 in the map popup.** Open Planning, click a district. The popup now carries three
blocks: registered village population, people inside the RP100 extent, and recorded evacuation
centres broken down by kind of place. Switch the level selector to sub-district and click a polygon
for the same three at that level.

**Slice 1 in the chat box.** Ask *"How many people live in Kanthararom District, Si Sa Ket?"* The
brief should cite a GRP figure alongside SIG's, attributed to the GRP data library, and the receipt
button should be unavailable with the reason shown. Ask *"Which schools are exposed in Mueang Nan
District, Nan?"* and the receipt should still be offered, because that brief quotes SIG only.

**Without the browser**, which is faster when checking wording:

```bash
docker compose --env-file .env -f deploy/compose.desktop.yml exec -T worker python -c "
from sqlalchemy import select
from core.db import session_scope
from core.assessment_models import Boundary
from core.local_evidence import local_area_citations
with session_scope() as s:
    b = s.scalar(select(Boundary).where(Boundary.name == 'CHIANG YUEN',
                                        Boundary.admin_level == 'district',
                                        Boundary.is_supported))
    for c in local_area_citations(s, b):
        print(); print('[' + c['kind'] + ']'); print(c['text'])
"
```

**`Boundary.is_supported` is not optional in that query.** The table holds one row per district per
boundary collection, so `CHIANG YUEN` matches three rows and only the newest is supported. Querying
by name alone returns an orphan from a superseded collection with no centres linked to it, which
looks exactly like a regression and is not one. The product paths are safe: `api/catalog.area_profile`
404s a boundary that is not supported, and `_match_boundary` only searches supported rows.

**Expected on the current data** (this is the regression baseline, so a change here is a finding):
Kanthararom 85,568 residents in 175 villages, 7,176 in 19 villages inside the RP100 extent, and 34
evacuation centres. Chiang Yuen 57,197 residents, 0 inside the extent, 9 centres as 6 government
offices, 2 schools and 1 unrecognised. Nationally `area_flood_exposure` holds 8,133 rows and
`feature.facility_type` is set on 8,813 of 10,303 centres.

**Restart with `.\scripts\docker-desktop.ps1`, not with bare `docker compose up`.** The script
exports `SERVIR_AUTH_CLIENT_ID` from `.local\servir_auth_client_id` into its own environment before
calling compose; the compose file resolves `${SERVIR_AUTH_CLIENT_ID:-}` to empty without it and
sign-in then fails closed with "Sign-in is temporarily unavailable". The ID lives outside `.env` on
purpose. There is no `servir_auth_client_secret` file and none is needed: the client is public and
uses PKCE.

**If the popup shows no facility breakdown**, the shelter version is imported but not activated. A
re-import lands as `technically_valid` and is invisible until `activate_mvp1_baseline` moves
`is_current`. Check with:

```sql
select importer_version, is_current, readiness from dataset_version v
 join dataset d on d.id = v.dataset_id where d.type = 'evacuation_centers'
 order by v.created_at desc;
```

**If an exposure figure disappears**, the table is keyed on the hazard and village version pair and
an activation can supersede it without rebuilding. Grep the API log for `grp.local_evidence`: it
logs a warning naming the area, then re-run `python -m grpcli.exposure build` in the worker.

## 0.1.2 Where the UX work landed, and what is deliberately unfinished

All five Epic U items are frontend only: no migration, no API behaviour change except two additive
query parameters and one new read route (`GET /api/v1/catalog/provinces`, matrixed as
`(401, 200, 200, 200, 403)`).

Three decisions a next agent should not reverse without asking:

- **Provinces are derived from supported districts, never from the province boundary rows.** Those 77
  province polygons exist with `is_supported = false` and must stay that way: a province is not
  something an assessment runs on. Deriving the list from districts also guarantees every province
  offered contains a district a planner can pick.
- **The assessment history refuses to imply safety.** Where `unable_to_assess == in_scope` the row
  says "None of N centres could be assessed — no modelled flood depth there" rather than
  "0 of N may be exposed", because the delivered layer records a depth only where it floods (0.2).
  Do not "simplify" that back to the raw count.
- **The People tab shows GRP and SIG population side by side.** Earlier code let whichever rendered
  last win, and GRP silently suppressed SIG. Same bug class as the deterministic summary dropping GRP.

Not done, and not started:

- No JS test harness exists in this repo, so the UX behaviour is pinned only by string assertions in
  `tests/fast/test_auth_entry.py` (`test_assessment_to_planning_handoff_is_explicit`,
  `test_utility_buttons_do_not_use_the_hero_button_scale`). They catch deletion, not regression in
  behaviour. A real harness is the obvious next investment if this page keeps changing.
- `web/planning.js` is past 3,100 lines and `api/planning.py` past 1,200. Both were already flagged
  for splitting; this session made both longer.
- U2 left the sub-district picker optional and unsearchable: the type-ahead indexes districts only.

## 0.1.3 How to test the 25 September assistant changes

```powershell
.\scripts\docker-desktop.ps1 -AdminEmail kovitad.janlakhon@adpc.net
```

Use the script, not `docker compose up`: it exports `SERVIR_AUTH_CLIENT_ID` from `.local\` and
without it sign-in fails closed. Then sign in to GRP **and to SERVIR** again, because the restart
cleared the in-memory SIG tokens.

**Speed, which is the change you feel first.** Ask anything at all, even "what is hazard". Before,
every message paid 8.8 s to load boundary geometry it never used. Compare `Understood the question`
in the Trace tab: it should now be about a second rather than eight.

**The SIG pack is reused.** Ask a district question, wait for the answer, then ask a *different*
question about the **same** district. The second answer should take roughly 40 s rather than 200 s,
and its Trace tab should show **`assemble_pack_reused`** instead of `assemble_pack`. A pack lives
five minutes; the **Gather it again from SIG** chip forces a fresh one, and its trace shows
`assemble_pack` again. If the trace still says `assemble_pack`, either five minutes passed or the
place string differed.

**History.** After that second answer, ask a follow-up like "and the hospitals?". It should answer
the new question and refer back, not restate the whole brief.

**Map linking.** Open an assessment with centres, then ask "which centres could not be assessed?".
The answer should offer **Show these N centres on the map**, and the matching rows in the centre list
should be outlined. The link is by feature id: if the model names a centre without its marker there
is simply no chip, which is the intended failure.

**N/A.** Click an evacuation-centre pin. It should read N/A with no reason sentence, and no pin should
say "Unable to assess" anywhere.

**Layout.** Drag the divider between the chat and the map, or focus it and use the arrow keys;
double-click resets it. Reload and the width should persist. Click a district: the popup should be one
headline line with **Detail and caveats** folded.

**What cannot be checked offline.** Whether a brief now opens with `## In short` and reads as an
answer needs a real SIG call under a real session. The tests pin the prompt and the fallback split,
not the prose.

## 0.2 The flood layer has no dry value (measured, 24 September 2026)

The delivered RP100 tiles use nodata -9999, their lowest valid value is 0.1 m, and no cell holds 0.
Dry land is absent rather than zero. So of 80,397 villages, 13,000 carry a depth and every one of
them is inside the extent; 217 districts have no measured village at all.

Read every exposure figure accordingly: people inside the extent is assertable, a count of people
who are safe is not, and `no_data_village_count` mixes dry with outside-coverage. This is also why
`core/gis.classify_center` never returns `not_exposed_under_scenario` for this delivery: an
unflooded shelter comes back `unable_to_assess` / `NO_FLOOD_DATA`. That is existing method
behaviour with golden cases attached, so do not "fix" it to report safety without a layer that
distinguishes dry from unknown, and a method decision to go with it.

## 1. Where we are

| Area | State |
|---|---|
| Increment 0, servers ready | Done |
| Increment 2, access and admin | **Complete in code**: NDMO Planner, Hub Expert / GIS Specialist, Hub Admin and Platform Admin; security log, CSRF, session revocation, rate limits, AI usage limit, AI gateway, Langfuse |
| Increment 1, golden assessment | **Real baseline enabled under ADR-0015's approval assumption**: six-tile worker, 928 supported districts and 10,303 centres. Mueang Nan and Bang Bua Thong completed locally; the formal authority-signed Chiang Yuen artifact remains a production gate |
| Planner assistant and map (ADR-0004/0016/0019) | **Built, Docker Desktop only**: display-first OSM map, explicit accepted shelter-source selection, asynchronous assessment trace, district-scoped complete centre list synchronized with markers and locked assessment rows, deterministic planning summary, chat and optional SIG evidence |
| SIG live map embed | **Implemented**: receipt-bound `ui_embed(hazard_map)`, restricted SIG host/path and sandboxed iframe. Hazard layers remain hazard-only; an active ADR-0015 recipe additionally permits one exact declared SIG risk layer |
| Source data inspector (ADR-0006) | **Built, Docker Desktop only**: Admin-only page over the read-only `.local/data-in` mount; worker job, cached on a file fingerprint, neutral evidence-led confirmation points for the data team, points cross-checked against boundaries on a map |
| Thailand baseline (ADR-0009/0015/0020/0021/0022) | **Built, imported and locally activated**: 77 provinces, 928 districts, 7,436 sub-districts, 10,303 DDPM shelters, 8,199 volunteer centres, 1,533 warning resources, 80,397 village points, RP100 and three display-only vulnerability layers. Only shelters are assessment candidates; NoData is Unable to assess |
| Ubuntu deployment | **Built on current branch**: shared-host launcher keeps loopback port 8000; dedicated staging bootstrap/Caddy path now mounts the external Thailand bundle read-only, provisions Admin/Hub on request and runs the same idempotent installer; needs first VM execution |
| SIG risk/map contract (ADR-0014/0015) | **Built on current branch**: risk remains withheld without an approved recipe; the active versioned recipe enables cited SIG risk values and one explicitly declared risk layer, while missing/multiple/unknown layers still fail closed |
| UI shell | Shared left-aligned top bar, SERVIR Global Collaborative logo, one palette from the logo |
| Increment 3, SIG connection | Not started (needs DEP-01, DEP-08, DEP-09, DEP-13) |
| Increment 4, review and downloads | Not started (the evidence downloads in chat are not the Increment 4 PDFs) |
| Increment 5, seven scenarios and uploads | Developer-only shelter ZIP upload/reuse slice built; seven scenarios and production Hub uploads are not started |
| Increment 6, vulnerability and AI explain | AI explain exists; SIG population-by-age and approved recipe risk can be shown as labelled evidence. A local GRP vulnerability raster/result remains separate |
| Increment 7, pilot hardening | Not started |

**Product-owner browser testing is in progress.** The owner has seen and steered the Planning page (chat, SIG evidence, menu and professional theme) and authorized the stabilization plan. The stacked feature branch was merged to `main` after the 18 September validation pass.

---

## 2. Branches

The original feature branches were stacked through `feat/planning-chatbot-ux`; the complete stack through `codex/sig-embedded-flood-map` is now on `main`.

| # | Branch | Adds |
|---|---|---|
| — | `main` | Complete validated stack through the local baseline data library and display-only Thailand map layers |
| 1 | `feat/increment-2-complete` | Roles, SIG service login, Hub close, security log views, AI limit, manual reset, AI gateway, Langfuse, `/platform.html` |
| 2 | `feat/planner-chat-map` | ADR-0004 chat on SIG evidence, area check, opt-in receipts |
| 3 | `feat/increment-1-assessment` | Assessment tables, storage, method, worker, API, synthetic seed and golden test, `/assessments.html` |
| 4 | `feat/planning-map-workspace` | Map layers API, flood overlay picture, center points, explain API |
| 5 | `feat/planning-chatbot-ux` | Natural chat routing, chat-bot UI, SIG evidence panel and downloads, progress and timings, Thai place names, state kept across pages, shared top bar, SERVIR logo and theme |
| 6 | `codex/sig-embedded-flood-map` | Hardens the live SIG map embed; adds the local versioned data library and display-only real Thailand flood/shelter layers |

**Merge status:** `codex/sig-embedded-flood-map` was fast-forward merged into `main` and pushed at `b6b29ed`. Feature branches are retained temporarily for recovery. `experiment/planning-chat` is superseded; **never merge it**.

---

## 3. Run and test locally (Docker Desktop)

```powershell
# full start or rebuild (slow on this PC; was twice killed for low memory)
.\scripts\docker-desktop.ps1 -AdminEmail kovitad.janlakhon@adpc.net -HubAdminEmail kovitad.janlakhon@adpc.net

# faster: rebuild only API and worker after Python changes
$env:SERVIR_AUTH_CLIENT_ID = (Get-Content .local\servir_auth_client_id -Raw).Trim()
docker compose -f deploy/compose.desktop.yml up -d --build api worker

# stop (data stays in Docker volumes)
.\scripts\docker-desktop.ps1 -Down
```

**Important facts about the local stack:**
- `web/` is mounted from disk: HTML, JS and CSS changes need only a browser refresh. Pages are served with `Cache-Control: no-cache` in dev; current query strings are `planning.js?v=20260924c`, `assessments.js?v=20260924b` and `data-library.js?v=20260924b`. **Bump asset versions when changing shared CSS or JS.**
- **Python changes need an image rebuild.** The local `grp-api:desktop` image was successfully rebuilt on 18 September from the committed source, including `api/errors.py` and `api/rate_limits.py`; the API and worker were recreated from that image. No copied-file workaround remains.
- Local rate limit: `deploy/compose.desktop.yml` sets `RATE_LIMITS` with 300 API requests per person per minute, so quick menu switching does not hit 429. Servers keep the Section 13.1 value of 60.
- After any API restart, **sign in again**. The SIG MCP token and its refresh token live only in process memory (ADR-0002, ADR-0017). Within a running API they now renew themselves, so a session no longer stops working after an hour; only a restart ends it.
- The script copies `OPENAI_API_KEY` and `LANGFUSE_SECRET_KEY` from the ignored `.env` into `.local/docker/secrets/` without printing them. `LANGFUSE_BASE_URL` and `LANGFUSE_PUBLIC_KEY` pass through as environment variables. The model comes from `OPENAI_MODEL` (currently `gpt-5.2`).
- Desktop-only switches in `deploy/compose.desktop.yml`: `GRP_ENV=dev`, `AI_FEATURE_ENABLED=true`, `PLANNING_CHAT_ENABLED=true`, `DATA_INSPECTOR_ENABLED=true`, `ALLOW_DRAFT_METHODS=true`, `AI_MAX_OUTPUT_TOKENS=900`.
- **Background jobs in the browser** (`GRP.jobs` in `web/grp-common.js`): every page that starts a worker job (assessments on Planning and Assessments, Source data checks) calls `GRP.jobs.track({id, label, statusPath, href, ownerPath})`. The list is `grp.jobs.v1` in `localStorage`, shared by every tab and cleared on sign-out; every signed-in page polls it every 5 s, shows a top-bar pill while anything runs and a notice (plus a browser notification if allowed and the tab is hidden) when it ends. The owning page shows the result itself, so no notice there, and calls `GRP.jobs.done(id)`. Any new long job must use this, never make the user wait on the page.
- `.local/data-in` is bind-mounted **read-only** into the api and worker at `/srv/grp/data-in` (ADR-0006). Put the delivered files there; the app can never write to them. Adding or removing that mount needs `up -d` to recreate the containers, not a restart.

### Browser checklist

1. `http://127.0.0.1:8000/admin`: sign in with SERVIR (`kovitad.janlakhon@adpc.net` is Platform Admin and Hub Admin of `adpc`)
2. `/platform.html`: set a token limit (for example 50,000), AI **On**, Save; **Send test call**; **Reset now**; create, close and reopen a Hub; security log
3. `/planning.html`:
   - Select a district and open **Data & run**. Confirm the exact RP100, accepted shelter version and method, then start the job. The dark trace panel must advance through six persisted steps. On completion, the result opens the map, complete named-centre list and deterministic candidate/gap summary. **Add SIG context** is optional and must not affect the locked GRP result.
   - The page opens on Thailand with district boundaries and the available RP100 flood layer. It does **not** download all 10,303 centres. Select a managed district to load only its source records; the **Centres** tab must show every record as **Not assessed yet**, keep repeated names separate and focus the same marker when a row is selected. No assessment is required. RP20 and RP50 remain disabled because they are not imported.
   - "Which centers could not be assessed, and why?" explains the stored result
   - `show flood and population information for บางบัวทอง นนทบุรี`: confirm Bang Bua Thong and verify the map stays visible while SIG hazard, risk and population information opens in the right panel.
   - **Use my location**: allow the browser prompt; the map accepts only a real Thailand district returned by OpenStreetMap (not a city-wide or approximate result), focuses the managed local boundary when matched and offers **Check SIG flood exposure**. Location coordinates are not stored.
   - **Publish receipt & show SIG map** (two-step confirm, creates a public record): a declared hazard layer is shown; a declared recognized risk layer is shown only while an approved recipe is pinned
   - switch to Assessments and back: the conversation is kept
4. `/data-inspector.html` (**Source data** in the menu, Admins only): pick **All source data**. Expect a numbered set of evidence-led points asking the data team to confirm the interpretation, plus a map of shelters coloured by whether they sit in the district they name. The page and consultation exports do not label points as blockers, problems or known issues and do not approve or reject the accepted static delivery. A second visit to the same folder returns instantly from the cache. While it runs, switch to another menu: the top bar shows **Running: Source data check …** and a notice appears bottom-right when it is ready. Coming back to Source data picks up the same job (it does not start again). A finished report is shown straight away; pick the folder again to re-check for changed files.
5. `/data-preview.html` (**Preview one district** link on Source data, Admins only): press **Pua**. Expect the district outline, the flood picture hatched purple almost everywhere (99% no value), 29 purple shelters (on a no-value pixel), 1 orange shelter far away that names Pua, and a warnings panel led by the no-value blocker. **Mueang Nan** asks you to pick between districts only if the name is shared; **Bang Bua Thong** shows one shelter on a flooded pixel. A made-up name says it is not in the boundary file.
6. `/assessments.html`, `/workspace.html`: same top bar, same order
7. Langfuse Cloud: traces `planning-router-v1`, `planning-draft-v1`, `result-explain-v1`, `platform-test-v1`
8. After a SIG receipt: `hazard_flood` or `flood_rp10`–`flood_rp500` opens as hazard. With an active pinned recipe, exactly one recognized risk layer such as `risk_flood_l2` opens as SIG risk. Missing, multiple or unknown layer identifiers keep the receipt visible but withhold the iframe.

### Shared Ubuntu host (another application already uses port 80)

Use the demo launcher, not `deploy/bootstrap-ubuntu.sh`, when this is a test build sharing a host. It reuses `deploy/compose.desktop.yml`, binds only to `127.0.0.1:8000`, and does not install or modify Caddy:

```bash
chmod +x scripts/docker-ubuntu.sh
./scripts/docker-ubuntu.sh --register-sig-client --configure-ai --configure-langfuse \
  --admin-email <you> --hub-admin-email <you>
```

Reach it with a PuTTY local SSH tunnel from local port `8000` to VM destination `127.0.0.1:8000`; keep AWS port 8000 closed. The configure prompts collect the OpenAI model plus Langfuse URL, keys and environment. Raw keys go only into `.local/docker/secrets/` (mode `0600`), never `.env`; non-secret settings go into `.local/ubuntu-compose.env`. Use `--status` to check it and `--down` to stop only this Compose project while retaining volumes. Full instructions: [`deploy/UBUNTU_SHARED_HOST.md`](deploy/UBUNTU_SHARED_HOST.md).

---

## 4. Architecture map (what lives where)

### 4.0 Current shelter upload-to-assessment flow

The diagram below is the developer slice that works now. A Platform Admin uploads one shelter ZIP,
the API streams it to quarantine, the import worker validates and promotes it, and an explicit
acceptance makes that immutable version selectable. Planning pins the exact version into a queued
assessment and renders the locked worker result. The API never performs GIS work. SIG is optional
context and never receives the raw upload. See
[`docs/shelter-upload-assessment-architecture.md`](docs/shelter-upload-assessment-architecture.md)
for runtime boundaries, the six-step sequence, invariants and implementation file map.

```mermaid
flowchart LR
    ADMIN[Platform Admin uploads ZIP] --> API[API streams to quarantine]
    API --> IMPORT[Queued import worker]
    IMPORT --> DATA[Immutable shelter version and features]
    DATA --> ACCEPT[Platform Admin accepts exact version]
    ACCEPT --> PICK[Planner selects district, RP100, shelters and method]
    PICK --> JOB[Queued GIS assessment with six persisted steps]
    JOB --> RESULT[Locked feature rows and totals]
    RESULT --> MAP[GRP map, complete named-centre table and recommendation]
    MAP -. explicit optional context .-> SIG[SIG evidence and receipt-bound embed]
```

### 4.0.1 Target production extension (not implemented)

Production generalizes the candidate from Platform-owned to Hub-owned, requires Hub Admin
acceptance and records one current selection per category. It also adds object storage only when
measured upload size or multiple hosts require it. The same pinning and locked-result rules remain.

```mermaid
flowchart TD
    UPLOAD[Hub user uploads a candidate] --> QUAR[Quarantine]
    QUAR --> VALIDATE[Worker validation]
    VALIDATE --> DECIDE{Hub Admin accepts?}
    DECIDE -->|No| INACTIVE[Keep inactive or reject with reason]
    DECIDE -->|Yes| SELECT[Immutable Hub version and current selection]
    BASE[Immutable Platform baseline] --> RESOLVE[Resolve visible exact inputs]
    SELECT --> RESOLVE
    RESOLVE --> PIN[Show and pin IDs, versions and checksums]
    PIN --> WORKER[Queued GIS worker]
    WORKER --> PRIVATE[Immutable private GRP result]
    PRIVATE --> SHARE{Separately approved to share?}
    SHARE -->|No| GRP[Keep in protected GRP map]
    SHARE -->|Yes, eligible fields only| EVIDENCE[Restricted evidence/contribution mapping]
    EVIDENCE --> SIGMCP[SIG risk pack, gate and receipt]
```

```mermaid
flowchart LR
    subgraph GRP[ADPC GRP trust boundary]
      API[FastAPI]
      DB[(PostgreSQL and PostGIS)]
      QUEUE[(Leased job queues)]
      WORKERS[Assessment, import and export workers]
      STORE[(Managed file storage\nCOGs and originals)]
      API --> DB
      API --> QUEUE
      QUEUE --> WORKERS
      WORKERS --> DB
      WORKERS --> STORE
    end

    subgraph SIG[SIG trust boundary]
      MCP[SIG MCP Risk pack]
      GATE[Groundedness gate]
      UI[Receipt and map component]
      MCP --> GATE --> UI
    end

    DB -->|Explicitly shared result fields only\nNo raw files| MCP
```

Scale path: keep the modular monolith for the pilot; add lease renewal and separate job classes first,
then shared state and S3-compatible storage before multiple API/worker hosts, and a tile service only
when national raster browsing is measured as necessary.

Design notes to read before large changes:

- [`docs/architecture-scaling-design.md`](docs/architecture-scaling-design.md) — why GRP is a modular monolith with background jobs, what keeps it ready to split into services later, and the measured triggers for doing so.
- [`docs/shelter-upload-assessment-architecture.md`](docs/shelter-upload-assessment-architecture.md) — the implemented upload, acceptance, selection, background GIS, trace and result flow, plus a clearly separated production extension.
- [`docs/thailand-dataset-inventory.md`](docs/thailand-dataset-inventory.md) — what the delivered Thailand files actually contain (928 districts, 10,303 shelters, six 90 m flood tiles in metres, two 12.5 m vulnerability rasters in UTM) and the six decisions they force. ADR-0015 now resolves MVP 1 flood NoData as Unable to assess under an explicit approval assumption.
- [`docs/thailand-dataset-ingestion-plan.md`](docs/thailand-dataset-ingestion-plan.md) — how the real Thailand boundaries, evacuation centers, RP100 flood raster and vulnerability raster are brought in, and the two options for drawing flood depth on the map.
- [`docs/data-library-sig-assessment-design.md`](docs/data-library-sig-assessment-design.md) — proposed SIG screening, GRP detailed assessment, versioned platform baseline, Hub-level category overrides, import/upload lifecycle, technical stack and scaling triggers.
- [`docs/data-library-solution-review.md`](docs/data-library-solution-review.md) — senior review, mandatory safeguards and scale gates. Its P0 policy/model choices are closed in ADR-0008 for local baseline work; browser upload and server rollout remain gated.
- [`docs/baseline-data-library-implementation-plan.md`](docs/baseline-data-library-implementation-plan.md) — exact local execution order: schema, lease/idempotency controls, managed staging, boundaries, shelters, six-tile RP100 manifest, Data library UI and the plan after baseline completion.
- [`docs/GRP_Local_Data_Library_Implementation_and_Backlog.docx`](docs/GRP_Local_Data_Library_Implementation_and_Backlog.docx) — stakeholder/developer Word handover covering baseline data, the ADR-0013 decision package, bounded AI-agent flow, evidence contract, proposed records/APIs/modules, technology, reliability and current Ubuntu VM deployment, with seven embedded diagrams. Regenerate it with `python tools/build_data_library_design_doc.py` after installing the documentation-only `python-docx` package and Graphviz.
- [`docs/demo-mock-feature-implementation-plan.md`](docs/demo-mock-feature-implementation-plan.md) — feature-by-feature review of the seven mock-up/architecture images in the local ignored file `example/The_Demo_Mock_Version.docx`, mapped to current capability, data/scientific gaps and ordered increments M0–M8. Start with M1 plus the synthetic part of M3; do not implement the illustrative comparison, population or risk values.
- [`docs/evacuation-decision-agent-data-architecture.md`](docs/evacuation-decision-agent-data-architecture.md) — developer blueprint for ADR-0013, with system context, bounded-agent control flow, tool allow-list, evidence-envelope contract, logical data model, lineage, runtime sequence, proposed APIs/tables/modules, reliability requirements and phased delivery. Its editable five-page source is [`docs/GRP_Evacuation_Decision_Agent_and_Data_Architecture.drawio`](docs/GRP_Evacuation_Decision_Agent_and_Data_Architecture.drawio), regenerated by `python tools/build_agent_architecture_drawio.py`.
- [`docs/adr/0006-admin-data-inspector.md`](docs/adr/0006-admin-data-inspector.md) — the Admin **Source data** page: a read-only look at `.local/data-in`, run as a worker job, cached on a file fingerprint, and presented as neutral evidence and questions for data-team confirmation. Dev only; nothing it reports is a GRP result or approval decision.
- [`docs/adr/0007-delivered-data-acceptance.md`](docs/adr/0007-delivered-data-acceptance.md) — the Data Science delivery is accepted source data; ingestion registers its provenance and checksums. ADR-0015 supplies the later MVP 1 method/activation assumption.
- [`docs/dataset-proof-results.md`](docs/dataset-proof-results.md) — what `tools/prove_dataset.py` found when run on real districts: the datasets line up, but in Pua every shelter sits on a no-value pixel, shelter district names cannot be joined, and at least one shelter is in the wrong province. Read this before writing any loader.
- **District preview (backlog Epic P)** — `core/district_preview.py` (worker only) builds one district's outline, shelters and RP100 flood picture from `.local/data-in`, with warnings. It reuses the `dataset_inspection` job table: the `district` column (migration 0007) is part of the cache key, so a folder report and a preview are never confused. The preview remains descriptive: flood pixel / no-value pixel / outside tiles. The queued assessment applies ADR-0015's rule that no-value is Unable to assess. Admin-only, behind `DATA_INSPECTOR_ENABLED`, with no export and no SIG path.
- [`docs/development-plan.md`](docs/development-plan.md) — how we work: definition of done, test layers, CI gates to add, observability, security and documentation habits, eight phases with finish lines, and the technical-debt register.
- [`docs/backlog.md`](docs/backlog.md) — the ordered work items for the dev team (epics A to H, sized, with what blocks each), and a suggested first sprint that is blocked on nobody.
- [`docs/flood-hazard-exposure-embed-design.md`](docs/flood-hazard-exposure-embed-design.md) — the SIG receipt-bound hazard map embed.


### 4.1 Backend (FastAPI, Python 3.12)

| Area | Files | Notes |
|---|---|---|
| App, errors, settings | `api/main.py`, `api/errors.py`, `api/settings.py` | Appendix D errors; dev-only no-cache middleware for web files |
| Sessions and access | `api/sessions.py`, `api/auth.py`, `api/oidc.py`, `core/identity.py`, `api/permissions.py`, `api/planning_access.py` | CSRF header `X-CSRF-Token`; POST sign-out; revocation via `app_user.sessions_valid_after` |
| Admin and platform | `api/admin.py`, `api/platform.py`, `api/audit.py`, `grpcli/admin.py` | CLI: `bootstrap-platform-admin`, `ensure-hub`, `assign-member`, `list-access-requests`, `rotate-sig-token` |
| AI | `core/ai_models.py`, `core/ai_allowance.py`, `api/ai_gateway.py`, `api/langfuse.py`, `api/ai.py` | The gateway is the only provider caller; reserve, call, settle; Langfuse is best effort |
| Data library and shelter upload | `api/uploads.py`, `api/data_library.py`, `core/browser_uploads.py`, `core/data_import_jobs.py`, `core/shelter_import.py` | Developer-only Platform upload; API streams to quarantine and the worker validates/promotes before explicit acceptance |
| Assessment | `core/assessment_models.py`, `core/assessment_jobs.py`, `core/gis.py`, `core/result_rules.py`, `core/storage.py`, `core/validation.py`, `api/assessments.py`, `api/catalog.py`, `worker/main.py`, `grpcli/seed.py` | The API never imports GIS; the worker claims with `SKIP LOCKED` |
| Map | `api/maps.py`, `core/hazard_overlay.py` | Display-only flood PNG drawn at seed time |
| Planner assistant | `api/planning.py`, `api/sig_evidence.py`, `api/mcp_client.py`, `api/token_store.py`, `api/sig_connection.py` | See 4.3; `sig_connection` renews the SIG access token before a lookup (ADR-0017) |
| Shelter labels | `core/shelter_labels.py`, `core/shelter_import.py`, `tools/show_shelter_record.py` | ADR-0024: `สถา` is the name, `สถ_1` the supporting unit and `รอง` the capacity; labels composed and ambiguity counted |
| Background SIG lookups | `api/sig_jobs.py`, `api/planning.py` | ADR-0025: a gather runs as a task in the API process and the browser polls it, because SIG exceeds the 45 s client timeout |
| SIG service login | `api/integrations/sig.py` | Evidence endpoint returns 404 until Increment 3 |
| Migrations | `migrations/versions/20260916_0001`…`20260923_0013` | Forward-only; `0008` adds the data-library foundation; `0010` adds shelter district membership and indexed PostGIS points; `0013` adds persistent assessment run steps |

### 4.2 Frontend (static, no build step)

| File | Role |
|---|---|
| `web/grp-common.js` | `window.GRP`: `request()` (CSRF, Idempotency-Key, typed errors), `me()` (cached identity), **shared top bar** (`<header data-grp-topbar>`; fixed order Planning · Assessments · My access · Administration · Platform), sign-out that clears `sessionStorage` keys starting with `grp.`, formatting helpers, §10.6 allowance text |
| `web/styles.css` | Global styles. The **SERVIR palette tokens** (`--servir-grey/blue/blue-dark/navy/green/green-soft`) are in `:root`; the older `--forest-*` and `--lime-*` names map to them. Top bar styles are under `/* Shared top bar */` |
| `web/planning.html/.css/.js` | Chat bot plus map (details in 4.3). `planning.css` tokens `--pw-*` follow SERVIR blue |
| `web/assessments.*` | Form-based assessment run and full result table |
| `web/platform.*`, `web/workspace.*` | Platform Admin page; My access, members and Hub security log |
| `web/index.html`, `register.html`, `admin-login.html` | Sign-in pages (photo plus card; SERVIR logo) |
| `web/assets/servir-global-collaborative.png` | Official logo (full colour, transparent) |

Rules: no `innerHTML` with server or user text (tests check this). Build DOM with `textContent`.

### 4.3 Planner assistant flow (`POST /api/v1/planning/chat`)

1. Checks: `PLANNING_CHAT_ENABLED` and `GRP_ENV=dev`; Planner or Hub Admin of the Hub; 20 AI requests per hour.
2. **Router** AI call (`planning-router-v1`):
   - Context sent: selected area, whether a result is shown, supported area names.
   - The model returns `{mode, reply, place (English romanized), return_period_years}`.
   - Its place is a proposal only. An explicit `place`, a matching user-selected boundary or a supported boundary named in the message is required for a GIS/SIG action. The automatically highlighted area is not sent as a selection. GRP matches full names (including province when present) and refuses ambiguous boundary matches. Otherwise the API returns `needs_area_confirmation` with no GIS/SIG call; the chat shows a confirmation button. The choice survives page navigation in this tab.
3. By mode:
   - `explain_result`: `explain_stored_result()` (`result-explain-v1`) using only stored result fields.
   - `run_assessment`: matches supported areas or the map selection, then `create_assessment()` and returns `assessment_started`.
     - **If the place is not a GRP area, it falls through to `sig_flood` with a `note`.**
   - `sig_flood`:
     - MCP `assemble_pack(risk, place, flood)`.
     - `check_area()` requires `aoi[...] via admin boundary` with a matching name; otherwise `area_rejected`.
     - Draft (`planning-draft-v1`).
     - If `publish_receipt`: `publish_answer`, then `ui_embed(hazard_map)`; a blocked draft is withheld.
     - Response includes `evidence` (see `evidence_bundle()`): citations, gaps, stats, SIG trace, GRP trace with `duration_ms`, `total_ms`, summary counts, receipt.
   - `chat` returns a reply; `cannot` returns server text (vulnerable people, investment brief and the red/yellow/green map are "coming next").
4. Frontend (`planning.js`):
   - progress card with timer (steps advance on typical timings);
   - status card (note, counts, timings, draft/receipt badge), with the brief rendered as headings and `[n]` citation buttons;
   - evidence panel with tabs and downloads (.md, .json, .txt);
   - SIG area outline from Nominatim (orientation only); SIG live hazard-and-exposure component after publish. The API accepts only HTTPS URLs on the configured SIG host at `/embed/hazard_map/{id}`; the iframe is sandboxed and carries no token.
   - **Use my location** requests browser permission only after the user clicks it. Its coordinates go to Nominatim solely to identify a Thailand district, are held only in memory, and must be followed by an explicit SIG lookup click. Browser session storage uses `grp.planning.v2`, deliberately leaving prior synthetic-demo transcripts in the old v1 key.
   - Natural-language requests for **current location** use the already confirmed browser district. A Thai place mention is geocoded with Nominatim and requires an on-screen confirmation before it becomes the SIG location. The canonical result-explanation prompt is routed to the stored-result flow even if the router model returns `cannot`.
   - State (transcript, selection, result, pending job, open evidence) is saved in `sessionStorage["grp.planning.v2"]`, scoped to the user email and capped at 40 entries.

### 4.4 Tests

- `tests/fast`: sessions, OIDC rejections, identity, AI limit and gateway, Langfuse, SIG service, platform admin, planning chat with fake SIG and model, UI static checks.
- The AI allowance reserves the whole estimated request before a provider call. If it does not fit, `AI_LIMIT_REACHED` is returned; an already-running call can still exceed its estimate and its actual tokens are counted (AI-09).
- `tests/contract/test_permission_matrix.py`: every route × role.
- `tests/golden`:
  - `test_synthetic_rp100.py` compares against the hand-designed `synthetic_rp100/expected_*`;
  - `test_planning_map.py` covers layers, PNG, explain privacy and chat intents.
- Run: `python -m pytest` (needs `.[dev,gis]`) and `python -m ruff check .`.

---

## 5. What changed in the last session block (17 Sep)

| Commit | Change |
|---|---|
| `e0b219e` | SIG answers: status card in chat; evidence panel (Evidence / What is missing / How it was produced); downloads; SIG area outline |
| `1d28bed` | "Where could people move" in a non-GRP area falls back to SIG evidence with a note; the brief says plainly when there are no evacuation centers |
| `ac1ec4e` | Progress card with timer; per-step durations from the API; formatted brief with citation buttons; dev no-cache for web files |
| `e174dfd` | Planning conversation kept when switching menu pages (`sessionStorage`) |
| `6832dbb` | One shared, left-aligned top bar for all signed-in pages |
| `54c29d5` | SERVIR Global Collaborative logo; one palette across the app and sign-in pages |
| `19b3e2c` | Top bar tests updated; handover; `AGENTS.md` pointer |
| Codex, committed here | **Area confirmation:** an AI-proposed place never starts SIG work without an explicit choice (full-name match, `needs_area_confirmation`); **Use my location** uses browser permission and a Nominatim district, matches the local boundary when possible, and is not stored; available map layers display first (ADR-0016); explicit Hub roles **NDMO Planner** and **Hub Expert / GIS Specialist** (ADR-0005); the AI reservation must fit the remaining allowance; session key `grp.planning.v2` |
| Claude Code, committed here | **Thai place confirmation now answers:** **Use [district] and answer** confirms the district *and* re-sends the original question, so the evidence panel and map appear (before, it only picked the place and nothing ran) |
| Claude Code, committed here | **Rate limit on menu switching:** 429 replies carry `Retry-After`; `GRP.request` waits and retries a GET once (max 10 s); assessment polling every 5 s instead of 2–3 s; My access reuses `GRP.me()`; local Docker limit 300/min |
| `06cda24` | SIG hazard-map embed hardened: receipt-bound only, SIG host and path restricted, sandboxed iframe, hazard-and-exposure wording, design note `docs/flood-hazard-exposure-embed-design.md` |
| Claude Code, committed here | **District field rule:** OpenStreetMap stores the Thai district in `county` outside Bangkok and `suburb` inside it, while `city_district` is often the sub-district (tambon). The lookup now takes the first field that reads as a district and rejects sub-districts, so Bangkok positions resolve and Chiang Mai no longer picks a tambon. Verified against live reverse-geocode samples for Bangkok, Nonthaburi and Chiang Mai |
| Claude Code, committed here | **Location fixes:** the district lookup now tries the administrative zoom levels OpenStreetMap actually uses for Thai addresses (10, 12, 14, 8) and accepts `state_district`/`district` as well, so **Use my location** stops failing with "no administrative district"; a confirmed district is announced in chat with a **Check SIG flood exposure** action; **clicking anywhere on the map** picks that point's district for SIG evidence (a click on a supported area still selects the GRP boundary); asking about "my current location" without a known district now offers the map instead of repeating the same refusal |
| Codex + Claude Code review, committed here | **Publish the reviewed draft:** publishing no longer re-runs the model. The draft the person read is signed into a short-lived, session-bound token (`api/planning_publish.py`, 15 minutes, bound to user, session and Hub) and `publish_answer` checks that exact text. A local preflight (`_draft_issues`) catches missing headings, empty sections, a self-written Sources section, phantom or missing citations, and withholds an incomplete brief instead of publishing it. Gate refusals list SIG's reasons and offer a retry. A two-step confirmation panel explains what a public receipt does and does not prove. Oversized packs drop the token with a clear reason (`PUBLISH_TOKEN_MAX_CHARS`) |

Earlier on 16–17 Sep: Increment 2 completion, ADR-0004 chat, Increment 1, map workspace, natural routing, chat-bot redesign and Thai romanization (see `git log`).

### 18 Sep — training-deck review and SIG embed hardening

- Reviewed the local `docs/Vulnerability Platform Training Presentation.pptx` as product/training
  context. It is not treated as an approved GRP method and remains uncommitted pending a decision on
  whether training material belongs in the source repository.
- Added `docs/flood-hazard-exposure-embed-design.md`: terms, governed MCP sequence, four status
  outcomes, trust cues, security controls, tests and staging gates.
- Kept SIG as the renderer: after `publish_answer` returns `status="ok"` and a receipt, GRP calls
  `ui_embed(component="hazard_map")`; GRP does not redraw or copy the hazard cells.
- Tightened embed parsing to the configured SIG HTTPS host and `/embed/hazard_map/{id}` path.
- Changed UI language from ambiguous “flood risk map” to **flood hazard and asset exposure**, with a
  visible warning that vulnerability weighting and safety certification are not present.
- Added an unavailable-map state so a valid cited answer and receipt remain usable when SIG returns no
  valid embed; no illustrative fallback is substituted.
- Full validation at that point: 210 tests, Ruff and `node --check web/planning.js`; Docker Desktop API and worker
  rebuilt and restarted successfully. Sign in again because the in-memory SIG token was cleared.

### 19 Sep — background-job continuity and district preview

- Background assessment and inspection jobs are tracked in `localStorage`, survive navigation and
  other tabs, and report completion from the shared top bar.
- Added the Admin-only `/data-preview.html`: one delivered district's outline, shelters and RP100
  flood picture, with no-value hatching, warnings and preview counts. It is not an assessment,
  cannot start one and has no SIG route.
- Added migration `20260919_0007` so folder inspections and district previews have distinct cache
  keys, and made the worker persist safe failure reports for malformed layers.
- Preview-page polling now yields to the global background-job tracker after roughly three minutes,
  rather than polling forever in the foreground.
- The product owner confirmed that the Data Science delivery is accepted source data (ADR-0007).
  The UI no longer calls the files unapproved or treats acceptance as a blocker. Registration of
  provenance/checksums is ingestion setup; at that date DEP-05 no-value meaning still blocked
  classification. ADR-0015 later resolved MVP 1 NoData as Unable to assess under the approval assumption.
  A direct worker preview of Pua confirms the remaining findings are the no-value blocker, one
  misplaced-shelter problem and the two unconfirmed shelter columns as a known issue.
- Designed the next data-library increment before coding it: SIG screening, GRP assessment,
  immutable platform baselines, and category-by-category Hub overrides accepted by a Hub Admin
  rather than hidden per-user defaults. ADR-0008 now accepts the bounded local baseline scope;
  its implementation safeguards are mandatory. Browser upload, flood activation and server rollout
  remain gated. The reviewed diagrams are retained in Section 4.0 of this handover.
- CI now migrates an empty PostGIS database and runs the golden suite, and Gitleaks scans full Git
  history on pull requests and pushes to `main` (backlog D1 and D4). The CI sequence was reproduced
  locally against a fresh PostGIS 16 container (all seven migrations and 22 golden tests), and a
  full-history Gitleaks scan found no leaks.
- Automated browser acceptance reached the local OAuth sign-in, but the prior API session had expired.
  A person must complete SERVIR sign-in before the protected preview and live publish checks can run.
  No receipt was created. The public staging health URL reset the connection; staging remains undeployed.
- Began the accepted local baseline implementation. Migration `0008` adds explicit readiness states,
  data import jobs, immutable file manifests, boundary collection-version links and unique Hub data
  selections. Import jobs now use attempt numbers as fencing tokens: an expired stale worker cannot
  renew or finalize after another worker reclaims the job. Requests are idempotent and successful
  finalization can happen only once.
- Managed staging and atomic publication are built. Worker copies are verified after writing, manifests
  and final keys are immutable and deterministic, stale attempts cannot publish, and any materializer
  failure rolls the complete database version back. Handled failures clean their unreferenced bytes.
- Migration `0009` adds boundary datasets plus full and simplified GiST-indexed PostGIS geometry. The
  loader requires the complete shapefile set, validates EPSG:4326, required fields, unique codes and
  polygon validity, and leaves every imported district unsupported pending scientific approval.
- Full validation: 293 repository tests pass and Ruff is clean; two PostgreSQL-only tests prove spatial
  schema creation and that two workers cannot publish one import twice. A fresh PostGIS 16 database
  migrated through all nine revisions. A real isolated Docker import produced 928 boundary records,
  928 valid PostGIS geometries, six immutable file records and one manifest. The persistent Docker
  Desktop database is now at `0009`; API and worker were rebuilt, recreated and health-checked. The
  protected Data library API/UI is now built for the boundary category, including Platform Admin
  import, audit, status polling and shared completion notices. The accepted baseline was imported into
  the persistent local library: edition `2025-10`, 928 districts, six files and 928 valid PostGIS
  geometries. Open `/data-library.html` after signing in to see it. Recreation cleared the SIG token.

### 20 Sep — real baseline flood and evacuation-centre map layers

- Added migration `0010`, the DDPM shelter worker loader and geometry-based district membership. The real local import materialized 10,303 points, all with PostGIS geometry and a boundary ID; 1,139 source-name conflicts are reported and no point falls outside all districts. At import time `สถา` and `รอง` were excluded; the 21 September review below also identified `สถ_1` as unconfirmed.
- Added the six-tile RP100 worker loader. It validates CRS, resolution, manifest order, gaps and overlaps; preserves six originals; creates six COGs sequentially with a 256 MB GDAL cache; and creates one 1,200 px national map PNG. It remained `waiting_for_method` at that date and was activated later by ADR-0015.
- ADR-0009 separates `map_preview` from assessment activation. Planning shows **Flood depth · 100-year** and **Evacuation centers**, with explicit preview/not-assessed language, while Catalog continues to exclude the non-current versions.
- Expanded the Data library UI/API with shelter and hazard imports, counts, findings, progress and shared notices. The Planning point layer uses Leaflet canvas for the 10,303 points. Evacuation centres remain visible by default; ADR-0011 makes flood depth explicitly checkbox-controlled and exposes RP20/RP50 as disabled until real versions are imported.
- Added ADR-0010's ten-minute exact-question cache, bounded by user, login, Hub and place. A repeat avoids SIG and AI calls; login/logout evict it, API restart clears it, and **Retry brief generation** bypasses it. The incomplete-brief message now explains that SIG's receipt-bound map cannot open and that no school/hospital/road geometry was returned.
- Added ADR-0011's map/menu UX: smaller desktop tabs, visible wrapped menu rows at 900 px and below, an explicit Flood depth checkbox, and an RP20/RP50/RP100 selector. Only RP100 is enabled because it is the only imported source; RP20/RP50 have no fallback picture.
- Added ADR-0012's result-map behavior: a completed assessment supplies its pinned hazard display metadata, checks flood/centres, loads every page of assessed centres and fits the pinned boundary. Flood pictures and legends use light-to-dark red depth tones; red does not mean risk. RP100 was re-imported with importer v2 as version `02e40c73-8b41-54bc-ad82-37d4e67add0c`; its display PNG has 123,470 red and zero blue visible pixels. The retained v1 version remains immutable.
- Inspected the product screenshots in the local ignored `example/The_Demo_Mock_Version.docx` and added `docs/demo-mock-feature-implementation-plan.md`. It inventories AOI search, sub-districts, configuration/input resolution, multi-scenario comparison, vulnerability, proximity, risk, upload, localization and investment brief features. The added AI-agent diagram was reviewed too: current GRP is closest to controlled tool/retrieval architecture #3, not autonomous #5. The recommendation is a bounded evidence orchestrator that resolves policy/AOI first, runs approved local and SIG tools concurrently when needed, normalizes both into a typed evidence envelope, and keeps human-reviewed publication.
- ADR-0013 changes the primary product outcome to an **Evacuation Preparedness Decision Package**: candidate movement options for vulnerable people plus a traceable preparedness investment case. The browser now leads with that purpose and treats missing vulnerability, capacity, accessibility, route and cost evidence as explicit preparation/funding gaps. It never calls a candidate centre “safe” or lets AI invent missing figures. The safe next implementation slice remains workspace/AOI UX plus a server-resolved synthetic configuration.
- Added `docs/evacuation-decision-agent-data-architecture.md` as the developer handoff for that approach. Five Mermaid diagrams cover context, orchestration, logical data, lineage and runtime. It specifies the evidence envelope, allow-listed tools, proposed package/revision/evidence/gap records, API surface, module boundaries and phases A–F. The design remains a modular monolith with workers, not new microservices.
- Expanded the generated DOCX through Section 25 with the decision architecture, evidence coverage, data model, API/module blueprint, tech stack, reliability, detailed current Ubuntu VM layout/deployment commands and phase acceptance gates. Added a reproducible five-page `.drawio` file covering context/trust, bounded agent workflow, data/lineage, VM deployment and implementation/technology.
- Real Docker results: shelter import 5.55 s and 29,987,922 managed bytes; hazard import 31.64 s and 279,132,713 managed bytes; complete managed datasets tree 325 MB. Full details are in [`docs/baseline-map-implementation-report.md`](docs/baseline-map-implementation-report.md).
- Validation: 302 tests pass (two PostgreSQL-only skips in the normal run), Ruff and both JavaScript syntax checks are clean. Docker image rebuilt, migration head is `0010`, real imports succeeded and API health is green. The Dockerfile now gives pip a 300-second read timeout and ten retries after slow package downloads caused a rebuild failure. The rebuild cleared browser/SIG sessions, so a person must sign in for the final protected visual acceptance pass.

### 21 Sep — portable CLI package name

- Renamed the Python package `grp` to `grpcli` because `grp` is a standard-library module on Unix and can prevent the API and tests from importing on Linux interpreters where it takes precedence.
- Updated application imports, packaging, Docker, scripts, tests and documentation. The rebuilt Docker Desktop API imports `grpcli` while the standard-library `grp` module remains available, and `/api/v1/healthz` is green.
- Added the Data library and map operations to the role matrix. A completeness ratchet now accounts for all 42 protected operations: 27 in the matrix and 15 explicitly commented as covered elsewhere; any new unaccounted protected route fails the suite.
- Enforced the ADR-0009 current-or-explicit-`map_preview` rule at the hazard-image and centre-feature byte endpoints, not only in the layer listing.
- Confirmed from the delivered schema that `สถ_1` is GDAL's de-duplicated name for a second truncated `สถ...` field. Its values look name-like but DEP-06 has not confirmed the source mapping. Shelter importer v2 therefore uses generated labels, the map API returns those stored labels without renumbering, and importer/inspector district mismatch checks now share one field-selection rule. A real-source cross-check still selects `อำเ` and reproduces 1,139 mismatches across 10,303 points.
- Removed the 2.4 MB demo mock DOCX from Git and ignored its local path; the derived implementation plan remains tracked.
- Validation: 346 tests pass with two PostgreSQL-only skips in the normal run; both PostgreSQL/PostGIS contract tests pass separately against the Docker database. Ruff and both JavaScript syntax checks are clean.

### 21 Sep — decision-first Planning summary

- Started branch `codex/planning-decision-summary` from pushed `main` at `95344c0`.
- Added a prominent Planning summary for both locked GRP assessments and live SIG evidence. Locked results lead with scenario counts and named lower-exposure candidate centres; SIG summaries explicitly state that they cannot recommend a movement destination.
- Added a human-readable funding-case coverage checklist for hazard, centre locations, movement screening, capacity/services, routes/accessibility, vulnerable groups and intervention costs. Missing evidence stays visible as a preparation or funding gap.
- Retained Evidence, Gaps and Technical trace as secondary tabs for SIG verification. Assessment summaries link back to the full sources, limits and centre table.
- Kept the safety boundary explicit: teal means lower mapped exposure under the selected scenario, not certified safety; red map shading communicates flood depth/hazard rather than a risk or safety rating.
- Validation: 346 tests pass with two PostgreSQL-only skips; Ruff, JavaScript syntax and whitespace checks are clean. Browser acceptance with mocked authenticated API responses passed at desktop and mobile widths; the panel now stays above Leaflet controls. Live protected acceptance still requires an interactive signed-in session.

### 21 Sep — useful SIG fallback when AI formatting fails

- Started branch `codex/sig-deterministic-fallback` from the decision-summary commit `0102645` so this remains a separate reviewable slice.
- Replaced the empty answer produced by a failed AI heading/citation preflight with a non-publishable deterministic digest. It copies up to six numbered computed findings from the structured SIG citations, leads with movement-decision availability, discards all failed model text and retains the normal caveats.
- The fallback cannot create a publish token or SIG receipt. A retry still requests a fresh AI brief; successful grounded drafts retain the existing publication path.
- Planning now puts SIG findings before movement and funding gaps, distinguishes generic SIG vulnerability screening from approved GRP vulnerability inputs, labels restored browser evidence while SIG is disconnected, and rechecks connection status when the tab regains focus.
- Added an evidence-contract warning for the observed contradiction where a citation labels a hazard with a return period while the same pack declares that return-period metadata is absent. The warning appears in Summary, Gaps and trace downloads.
- Updated ADR-0013. Validation: 350 tests pass with two PostgreSQL-only skips; Ruff, JavaScript syntax and whitespace checks are clean. Docker API and worker were rebuilt and are healthy. Mocked browser acceptance passed at 1440×900 with no console errors.
- Claude review found three presentation edge cases. Follow-up now truncates at a sentence boundary where possible and always marks truncation with “full text in Evidence,” preserves inline citation cross-references while removing only a duplicated trailing self-citation, and states how many findings remain in Evidence after the six-item summary limit. Tests cover all three rules.
- The return-period contradiction detector is intentionally recorded as known debt: it matches current SIG gap prose until SIG supplies typed contradiction flags.
- A raw `docker compose up` rebuild omitted the shell-only `SERVIR_AUTH_CLIENT_ID` and temporarily made login unavailable. Restarted with `scripts/docker-desktop.ps1`; the client ID and session secret are present, `/api/v1/auth/login` redirects to SERVIR again, and health is green. Use the launcher for full starts.
- The sole developer requested direct integration after review. The decision-summary and deterministic-fallback commits were fast-forwarded to `main` and pushed; feature branches remain only as references.

### 21 Sep — flexible, shareable source-data validation

- Source data now asks for an explicit validation purpose: General GIS, GRP baseline, GRP flood depth, or points versus boundaries. The profile is stored on `dataset_inspection` by migration `20260921_0011` and included in cache identity. General GIS does not invent GRP EPSG:4326, flood-depth or membership requirements for an unrelated local dataset.
- The non-specialist page and downloads now lead with a request for data-team confirmation. They number each automated observation, show its evidence and ask for advice point by point without exposing internal blocker/problem/known classifications or approving/rejecting the accepted static delivery.
- Reports download as a standalone escaped HTML file suitable for emailing/printing and as structured consultation JSON. Both include the review scope, timestamp, folder fingerprint, observations, layer inventory and exact file fingerprints; neither export includes internal severity classes.
- Any new supported GIS dataset can be placed in its own folder under the read-only `.local/data-in` mount and checked with the General profile. Current supported formats are Shapefile, GeoJSON, GeoPackage and GeoTIFF; unsupported-only folders fail visibly instead of producing an empty clean report.
- Raster minimum and maximum are now exact full-resolution statistics read in bounded 1024×1024 windows, fixing the reviewed risk that a 512×512 decimation could miss rare deep-water extremes. No-data share remains explicitly approximate and sampled. DEP-05-dependent “mostly empty” and depth rules run only under flood-aware profiles.
- Vector reads now use explicit text encoding. A same-name `.cpg` (including delivered `.dbf.cpg` variants) is honoured first; otherwise the worker tries UTF-8, TIS-620 and CP874. An assumed encoding produces a visible confirmation point. Exhausted decoding and truncated/corrupt files produce different observations and requests for advice. Real shelter and district Shapefiles were confirmed readable as declared UTF-8.
- Updated ADR-0006. Migration `0011` is applied locally; API, worker and database are healthy, and SERVIR remains configured. Validation: 359 tests pass with two PostgreSQL-only skips; Ruff, both JavaScript checks and whitespace checks are clean. Mocked browser acceptance confirmed the neutral page wording and downloaded both consultation formats; the HTML contains numbered observations/evidence/advice and neither export contains internal grades.

### 22 Sep — approved SIG recipe and real Thailand assessment path

- Added ADR-0015 and migration `20260922_0012`. The database stores an active versioned SIG
  Thailand flood-risk recipe. The MVP 1 seed records population 0.40, building density 0.35 and
  road distance 0.25 under the Product Owner's explicit approval assumption. Platform Admin can
  record a replacement only with a science owner, SIG source reference and change reason; weights
  must total 100%, every change is audited and the Planning cache is cleared.
- The Platform page now has one science-configuration card and an explicit **Activate approved
  baseline** action. Activation advances the latest imported boundaries, shelters and RP100 to
  `assessment_ready`, makes them current, supports all 928 districts, approves
  `center-flood-overlay` 1.0.0 and preserves NoData as **Unable to assess**.
- The worker now validates and reads the imported RP100 version's six immutable COGs as one pinned
  logical input. Imported WKB boundary fingerprints and feature-content fingerprints are checked
  without weakening the original synthetic-file checks.
- Planning retains SIG risk citations/statistics when an active recipe exists, pins that recipe in
  the evidence/download/publish token, rejects stale publication after a recipe change, accepts
  only an explicitly declared recognized SIG risk layer, and labels population-by-age values as
  demographic evidence. Safety certification remains prohibited.
- Docker Desktop migration/rebuild succeeded. Real worker proofs succeeded: Mueang Nan had 46
  in-scope centres, all Unable to assess on NoData; Bang Bua Thong had one in-scope centre and it
  was Potentially exposed. These prove the software path, not the unsigned external golden case.
- Validation: 394 tests pass with two PostgreSQL-only skips; Ruff, JavaScript syntax, Compose
  configuration and whitespace checks are clean. The protected browser needs a fresh SERVIR sign-in
  after the rebuild for the final visual acceptance pass.

### 22 Sep — display-first requirement correction

- Added ADR-0016 after the Product Owner clarified that MVP 1 should show available information
  first and does not need a safe/not-safe or assessment-availability decision before display.
- Planning now defaults district boundaries, RP100 flood and evacuation centres on. Selecting a
  local district or using browser location focuses the data without prompting for an assessment.
- The initial centre popup shows source information; the exposed/not-exposed classification legend
  appears only after an optional explicit assessment. SIG summaries lead with returned hazard,
  exposure, risk and population data instead of an assessment or safety warning.
- Fixed the zero-data regression observed in result `GRP-7KYD-CA`: a real Bang Bua Thong boundary
  had pinned the simultaneously-current synthetic hazard and centre fixtures. Real districts now
  resolve only the managed Thailand dataset IDs, while the synthetic boundary resolves only the
  synthetic provider. Display requests cannot start a job unless the user explicitly says to run,
  calculate, assess, classify or screen. Browser state moved to `grp.planning.v3` so the bad result
  is not restored into the new UI.
- Connected the formerly separate Assessments and Planning flows after `GRP-2TLD-V4` exposed the
  remaining manual-selection gap (real AO Luek + synthetic hazard + real DDPM centres). Dataset
  options now filter with the selected area's real/synthetic class, and `pin_inputs` enforces the
  same rule before a job exists. Both pages accept and link `?assessment_id=<uuid>`, while legacy
  mismatched results display a red do-not-use warning. Planning state moved to `grp.planning.v4`.

### 22 Sep — complete evacuation-centre list and SIG session renewal

- Product Owner asked to use the real centre names already present and make Planning useful like the
  supplied reference UI. Investigation confirmed the active DDPM dataset has 10,303 named points;
  the assessment-centres API already returns name, feature ID, coordinates, classification, reason
  and flood depth. AO Luek has 38 in-scope records in the historical result, including legitimate
  repeated names at different coordinates—never deduplicate by name.
- Implemented [`docs/evacuation-centre-planning-ui-plan.md`](docs/evacuation-centre-planning-ui-plan.md).
  The feature endpoint accepts `boundary_id` and resolves points by stable `admin_code` (with the
  boundary UUID fallback), so Planning does not download the 10,303-point national collection.
  One complete searchable/filterable list and one marker layer share `feature_id`; before an
  assessment rows say **Not assessed yet**, and a locked result upgrades the same rows with its
  exact status, reason and flood depth. Population-by-age remains a cited district aggregate in a
  separate People view, never a centre or household map.
- Local database verification: AO Luek admin code `8105` has 38 current source records and 9
  distinct stored names. Mocked browser acceptance kept both repeated `Ban Klang School` rows,
  synchronized row selection with a marker popup, and upgraded the same three sample rows to
  exposed/lower-exposure/unable-to-assess statuses from a locked result.
- Merged Claude's SIG connection repair and ADR-0017. Initial SERVIR sign-in now requests
  `offline_access`; the refresh token is held only in the process-local session token store and
  renews the access token under a per-session lock before expiry. Planning shows remaining time or
  an actionable **Sign in again** link. An API restart still clears both tokens by design.
- Combined validation: 411 tests pass with two PostgreSQL-only skips; Ruff, JavaScript syntax and
  whitespace checks are clean. The focused Claude branch suite passed 79 tests before integration.
- Critical data safeguard: the active `grp-shelters/1` version contains real Thai names, while the
  current `grp-shelters/2` importer deliberately emits generic labels pending DEP-06 confirmation of
  `สถา`, `สถ_1` and `รอง`. Do not replace the active version merely to build this UI. Resolve and
  record the source-field mapping first.
- The reference screenshots are layout inspiration only. Capacity, vulnerability zones, shelter
  proximity, services, route safety and ranked candidates are not present in the current locked
  data and must not be fabricated.

---

## 6. Decisions and ADRs

| Record | Decision | Status |
|---|---|---|
| ADR-0002 | Interim SERVIR sign-in via a self-registered SIG MCP client; MCP token kept in memory for local chat | Proposed; remove before Beta (DEP-01) |
| ADR-0003 | Platform Admin manual reset of current-month AI usage | Accepted by owner; spec AI-11 text to update |
| ADR-0004 | Interim Planner chat and map on SIG generic evidence, Docker Desktop only | Accepted for local testing; Technical Lead review pending |
| ADR-0005 | Explicit NDMO Planner and Hub Expert / GIS Specialist roles | Accepted by product owner; local migration `20260917_0005` applied |
| ADR-0006 | Admin data inspector over a read-only source folder | Accepted for local Docker Desktop testing; browser acceptance pending |
| ADR-0007 | Data Science delivery is accepted source data; provenance is registered during ingestion | Accepted by Product Owner; ADR-0015 adds the explicit MVP 1 method/activation assumption |
| ADR-0008 | Immutable platform baseline plus Hub-level, category-by-category accepted overrides | Accepted for bounded local baseline implementation; browser upload, scientific activation and server rollout remain gated |
| ADR-0009 | Technically validated, non-current baseline versions may be display-only Planning map previews | Accepted for local validation; does not activate assessment inputs |
| ADR-0010 | Cache repeated SIG evidence answers for ten minutes within one user/login/Hub | Accepted for local validation; login, logout and API restart evict it; refresh bypasses it |
| ADR-0011 | Flood map is checkbox-controlled; RP20/RP50/RP100 availability is explicit; compact menu wraps on small screens | Accepted for local validation; unavailable scenarios never get illustrative fallback data |
| ADR-0012 | Completed assessment opens its pinned hazard picture and all in-scope assessed centres; flood depth uses sequential red tones | Accepted for local validation; red is depth, not vulnerability-weighted risk |
| ADR-0013 | Primary output is an Evacuation Preparedness Decision Package: candidate movement options plus a traceable investment case | Accepted by Product Owner; candidate never means certified safe and missing figures are not inferred |
| ADR-0014 | Withhold unapproved SIG risk levels and verify the exact `ui_embed` displayed layer | Superseded for an active approved recipe by ADR-0015; retained as the fail-closed fallback |
| ADR-0015 | Version the approved SIG recipe and explicitly activate the imported Thailand baseline | Accepted under the Product Owner instruction to presume the supplied data and current SIG recipe are approved for MVP 1 |
| ADR-0016 | Show available map and SIG data before any optional assessment | Accepted by Product Owner; data visibility no longer depends on assessment readiness or classification |

Owner decisions (16–17 Sep):
- remove the pending access list;
- Increment 2 includes the AI limit, gateway and Langfuse;
- the Data Science delivery in `.local/data-in` is accepted source data; do not call the files unapproved (ADR-0007);
- OpenStreetMap only;
- vulnerable people stays a placeholder;
- the Planning map before Increment 4;
- chat-bot UX with the opening question "What decision are you preparing for?";
- a natural language flow with no mode switches;
- SIG fallback for non-GRP areas;
- keep state across pages;
- fixed left-aligned menu;
- the SERVIR Global Collaborative logo and palette.

---

## 7. Known gaps, risks and technical debt

- **Staging is not deployed yet:** the validated build is running locally. Use the release/bootstrap workflow and staging secrets on the Ubuntu VM; do not copy the local `.env` or token files.
- **Shared-host launcher is not yet host-tested:** its Bash syntax, Compose model and offline tests pass on Windows, but the user must still run it on Ubuntu and report the first failing command/log if Docker, SIG registration or host permissions differ.
- **Live SIG embed metadata is not captured:** ADR-0014/0015 requires a typed displayed-layer identifier. Approved exact identifiers include `risk_flood_l2`; if the live response omits or changes the field, the public receipt works but the iframe is intentionally withheld. Record a sanitized response before extending the contract.
- **G-16 (risk recipe configuration) is implemented under an explicit assumption:** the active seed is population 0.40, building density 0.35 and road distance 0.25, with missing coverage kept Unable to assess. Platform Admin changes create a new version and audit event. Replace the placeholder science-owner/source wording with the formal SIG approval reference before production acceptance.
- **Rate limit is per process and per person:** a page load makes about 5–7 API calls. The 60/min spec value may be tight for real use; review it with the product owner before staging.
- **Live end-to-end not formally confirmed:** OpenAI, Langfuse and SIG MCP work was observed by the owner in the browser but is not captured in tests; there is no recorded SIG fixture for the chat.
- **Area check** relies on SIG trace wording `via admin boundary` (from the 14 Sep capture).
- **Area confirmation** blocks model-only locations before SIG/GRP work. It requires a browser pass with a real SERVIR account after rebuilding the API image; the Python tests use fake SIG and model responses.
- **First SIG requests can still be slow.** A Chiang Yuen request spent 138 of 151 seconds in external SIG MCP. ADR-0010 makes the same question in the same login immediate, but a new question still waits; true streaming (SSE) is not built and progress steps remain estimated.
- **SIG flood cells** appear only after publishing a receipt (the pack has no geometry). The outline before that comes from Nominatim, for orientation only.
- **SIG risk is screening evidence, not a GRP safety result.** With ADR-0015 active, GRP may show SIG's vulnerability-weighted classes and population-by-age values with the pinned recipe. GRP still does not locally calculate that risk or certify destinations.
- The embed URL shape is currently based on SIG's advertised `ui_embed` contract and the prototype
  fixture. Capture a sanitized live response before staging and adjust the allow-list only through a
  reviewed contract change.
- **External browser calls:** `unpkg.com` (Leaflet) and `openstreetmap.org` (tiles, Nominatim). Acceptable for local use only; vendor Leaflet and use a contracted tile and geocoder before staging.
- **Real assessment now runs under the approval assumption:** the latest imported boundary, shelter and RP100 versions are current; 928 districts are supported and the six COG tiles are one pinned input. Local proof: Mueang Nan `46 / 0 / 0 / 46` and Bang Bua Thong `1 / 1 / 0 / 0` for in-scope / potentially exposed / not exposed / unable. A signed external golden artifact is still required before production acceptance.
- **Single-process memory** holds rate limits, the planning answer cache and the SIG token store (access and refresh token); there is no lease renewal for long jobs. A restart still ends every SIG connection, and a second API instance would not see the first one's tokens.
- `web/planning.js` (~2,350 lines) and `api/planning.py` (~650 lines) are large. Split them before adding much more.
- **`_canonical_sig_place` hardcodes `"Thailand"`** (`api/planning.py:219`): correct for the only
  Hub with real data, wrong for the second one. `Boundary` has no country column. See the code
  review below.
- **`hub_dataset_selection` is a migrated table that no application code reads or writes**
  (`core/data_library_models.py:102`): either use it for the per-Hub override it was designed for
  or drop it, before a second activation mechanism grows beside `core/baseline_activation.py`. See
  the code review below.
- **A vulnerable-people count still cannot be produced from the data we hold.** The village
  encoding bug is fixed and per-district population is now imported and shown on click; see
  ADR-0027 below. The vulnerability question itself remains DEP-07. Proved with numbers in
  [`docs/vulnerable-people-data-proof.md`](docs/vulnerable-people-data-proof.md): the three
  rasters are a 0-1 index and a four-class ranking, SIG's age layers are weight layers outside
  the flood recipe (DEP-07 is still unanswered), and the village shapefile carries unimported,
  undocumented male/female/total/household columns that give a **population** table only.
  The product owner directed on 24 September that these be shown; they are labelled registered
  village population with the source columns named as unconfirmed
  ([`ADR-0027`](docs/adr/0027-village-population-is-shown-as-registered-population.md)). The
  data owner still owes confirmation of the four columns, the 385 identity violations and the
  fifteen implausible rows. Local result: village version `b3105413`, 8,133 area summaries
  (878 districts, 7,255 sub-districts), 79,373 of 80,397 villages counted, Kanthararom 175
  villages / 85,568 people / 23,594 households. Clicking a district or sub-district on the
  Planning map shows it.
- **Spec text** needs updating for ADR-0003, ADR-0004 and the Increment 2 scope change.
- **Phone layout** of the new top bar and sign-in pages is not visually verified.

### Code review of `main` at `5f4b8cd` (24 September 2026)

Read-only review. No code was changed. It covers HEAD against what this handover claims, the two
most recent `fix:` commits, and the standing `AGENTS.md` invariants (route access labels, permission
matrix coverage, fail closed).

**Verification actually performed.** `python -m pytest` on **win32, Python 3.12**: 457 passed,
2 skipped. `python -m ruff check .`: clean. The two skips are
`tests/contract/test_postgres_data_import.py`, which needs `GRP_POSTGRES_TEST_URL_FILE`. A green
Windows suite does **not** prove the `grp` to `grpcli` rename, because Windows has no standard
library `grp` module. It was re-proved on Linux CPython 3.12.14 on 25 September; see Section 0,
recommended work item 1.

**`next-action-for-codex.md` is stale and should not be worked from as written.** It is an untracked
review note from 21 September against `codex/sig-embedded-flood-map`. Its whole Slice 1 is already
done on `main`:

- Task 1, the rename: the package is `grpcli/`, `pyproject.toml:36` packages `grpcli*`, and no
  reference to the old `grp` package name remains in code, scripts, packaging or docs (the only
  surviving `grp` is the OS group in `deploy/Dockerfile`, which is correct and must stay).
- Task 2, data-library permission cases: present in `tests/contract/test_permission_matrix.py`.
- Task 3, the completeness ratchet:
  `test_every_protected_operation_is_matrixed_or_explicitly_deferred` asserts **equality** between
  the operations declaring `x-grp-access: protected` and `MATRIX_OPERATION_IDS | KNOWN_UNCOVERED`,
  so it bites in both directions — a new protected route with no entry fails, and a stale exemption
  fails too. `KNOWN_UNCOVERED` now holds **18** entries, not the 26 the note predicted, because the
  matrix itself grew; the matrix covers 40 routes.
- Its Slice 3, the activation path, also exists: `core/baseline_activation.py` with the
  `POST /api/v1/platform/mvp1/activate` route at `api/platform.py:125`, audited as
  `mvp1_baseline_activated`. The imported baseline described in Section 1 is reachable, which is
  what that note's Section 5 said was missing.

**Runnability check, 24 September 2026.** Nothing needs fixing to run the stack. `import api.main`
succeeds, `python -m alembic heads` is a single head `20260924_0014`, the running database reports
the same revision, `docker compose config` validates for both `deploy/compose.yml` and
`deploy/compose.desktop.yml`, and the live desktop stack answers `/api/v1/healthz` with
`{"status":"ok"}` with `api`, `worker` and `db` healthy. The working tree is clean apart from two
untracked planning notes. The three findings above are correctness and future-Hub concerns, not
start-up blockers.

**Where the interrupted risk-recipe session stopped.** A previous Codex session was working from a
product-owner approval to activate the documented vulnerability calculation and was compacted before
it finished. It left **nothing in the working tree** — no partial edit to recover. Its reading of the
code was correct and the state is:

- The approved weights exist exactly as stated — population 0.40, building density 0.35, road
  distance 0.25, missing cells Unable to assess — at `core/risk_recipe.py:29`.
- They are used for **display and evidence only**. `DEFAULT_WEIGHTS` has no consumer outside
  `core/risk_recipe.py`; the recipe reaches the planner through `api/planning.py` and
  `web/planning.js:1946`. GRP does not calculate this risk locally; SIG remains the calculator
  (ADR-0015).
- The boundary Codex was about to enforce **is already enforced, and more strictly than it assumed**.
  `core/assessment_jobs.py:219` refuses any submission carrying a `vulnerability_version_id` with
  "Vulnerability is not available until method 2", and nothing anywhere writes
  `AssessmentFeature.vulnerability_value`. The three delivered indicator rasters are separately typed
  as `vulnerability_child`, `vulnerability_elderly` and `vulnerability_disability`
  (`core/data_library_models.py:34`) and imported under `grp-vulnerability-display/1`
  (`core/thailand_full_import.py:109`), so the 40/35/25 weights cannot be applied to them.
- What genuinely remains is the **record, not the code**: the G-16 gap in the bullets above — replace
  the placeholder science-owner and source wording on the active recipe version with the formal SIG
  approval reference, as a new audited version rather than an edit. That is a data and DEP-07 task.
  Do not wire a local vulnerability calculation on the strength of a chat approval; ADR-0015 and
  DEP-07 both have to move first.

**Findings 1 and 2 are fixed; finding 3 is deliberately documentation only (24 September 2026).**

- **Finding 1 fixed.** `Boundary` now carries `country_name` (`core/assessment_models.py`, migration
  `20260924_0015_boundary_country.py`), nullable, set by both importers from a named constant
  (`core/boundary_import.py`, `core/thailand_full_import.py`). `_canonical_sig_place` reads the
  recorded country instead of a literal and returns `None` when none is recorded; callers then send
  the unenriched label, and the exact-area gate still decides whether SIG's answer is usable. The
  synthetic district has no country by design and stays `NULL`. The migration backfills only the two
  deliveries named exactly as Thai, so the existing 10,298 real boundaries keep the Kanthararom
  behaviour without a re-import; the live desktop database was upgraded and verified as
  8,442 + 1,856 `Thailand` with the one synthetic row `NULL`. `country_name` is also pinned into the
  assessment area record and returned in `area_detail`, which the existing key guard makes safe for
  assessments pinned before this change.
- **Finding 2 fixed.** `_sig_context_boundary` no longer falls back silently: a missing parent
  district is logged at warning level with both admin codes on `grp.planning`. It still returns the
  sub-district rather than refusing, because the area gate is the real guard and refusing would
  change planner-visible behaviour.
- **Finding 3 is intentionally not code.** `hub_dataset_selection` is referenced by
  `docs/adr/0019-reuse-approved-shelter-uploads.md`, `docs/data-library-solution-review.md` and four
  other design documents including the architecture diagram. Dropping it is an architecture change
  needing its own ADR, and using it means building the per-Hub override feature, which is not in
  scope. It now carries a docstring at `core/data_library_models.py` naming it reserved by design,
  pointing at the approved design, and telling the next agent not to grow a second activation
  mechanism beside it and not to drop it without an ADR.

The decision is recorded in
[`docs/adr/0026-boundary-country-and-hub-independent-places.md`](docs/adr/0026-boundary-country-and-hub-independent-places.md),
including why `hub_dataset_selection` stays reserved.

**Validation after the fixes:** 460 passed (three new cases prove the recorded country is used, a
non-Thai country works, a boundary with no country is declined, and the missing-parent fallback),
2 skipped, Ruff clean, on win32 Python 3.12. `alembic upgrade head` applied cleanly to the running
PostgreSQL stack and `/api/v1/healthz` stayed `ok`. The desktop image was then rebuilt and the
running code was confirmed to read the recorded country. The same hardcoded country was later found
and fixed in `web/planning.js` as well.

**Findings from the review, in order of weight.**

1. **`_canonical_sig_place` hardcodes `"Thailand"` for every Hub** (`api/planning.py:219`). It
   appends the literal country to the place string sent to SIG. `Boundary`
   (`core/assessment_models.py:56`) has no country column, so there is nothing to derive it from,
   and the function is not Hub-guarded. In the confirmed-place branch (`api/planning.py:791`) there
   is also no synthetic-source guard, so a confirmed synthetic boundary is labelled `Thailand` as
   well. Today only the Thailand Hub has real data, so this is not wrong in production yet; it
   becomes wrong the moment a second Hub is onboarded, and `AGENTS.md` requires failing closed on
   unknown Hubs. The fix is to carry the country on the boundary collection or the Hub, not to
   widen the string.
2. **`_sig_context_boundary` falls back open, not closed** (`api/planning.py:232`). When a selected
   sub-district has no parent district in the loaded list, `next(..., selected)` silently returns
   the sub-district, so a sub-district place is sent to SIG although the comment states SIG evidence
   is district-wide. The exact-area gate still applies afterwards, so this is a clarity and
   fail-closed concern rather than a data leak, but the silent fallback should either be logged or
   refused.
3. **`admin_code[:4]` as the district prefix is an accepted Thai convention, not a defect.** The
   same slice is used at `core/thailand_full_import.py:418` and `api/catalog.py:28`. Recording it
   here so it is not relitigated: it is a documented constraint of the TIS code layout and it will
   need revisiting with the country field in finding 1 when a non-Thai hierarchy arrives.
4. **`HubDatasetSelection` is still dead code.** It is declared at
   `core/data_library_models.py:102` and migrated in
   `migrations/versions/20260919_0008_data_library_foundation.py:140`, and no application code reads
   or writes it. Activation happens instead through `is_current` and `is_supported` in
   `core/baseline_activation.py`. Either give the table a use in the per-Hub override it was
   designed for, or remove it with a migration — an unused table with a unique constraint invites a
   second, divergent activation mechanism.
5. **`api/maps.py` no longer returns raw delivered attributes** and exposes only name, capacity,
   supporting unit, sub-district and village. This was verified as intended: volunteer contact
   fields are excluded and the shelter facts the decision panel needs are listed individually. No
   action.

---

## 8. Dependencies to chase

| ID | Needed | Owner | Blocks |
|---|---|---|---|
| DEP-01 | GRP registered as its own app in SIG WorkOS | SIG platform owner | Removing ADR-0002; Beta |
| DEP-04, DEP-06 | Formal Chiang Yuen signed golden artifact and final facility-field dictionary | Scientific and Data Authority | Production acceptance; MVP 1 implementation proceeds under ADR-0015's approval assumption |
| DEP-05 | Formal JRC licence/method record and any RP10–RP500 layers beyond imported RP100 | Scientific and Data Authority | Production evidence and additional scenarios; RP100 currently treats NoData as Unable to assess |
| DEP-07 | Formal local vulnerability-raster method/source record | Scientific and Data Authority | Local GRP vulnerability result; SIG risk/demographic evidence is already labelled separately |
| DEP-08, DEP-09, DEP-13 | Risk pack `assessment_ref`, SIG machine login | SIG platform owner | Increment 3 |
| DEP-11 | AI key per Hub, starting token limit | Product Owner, Technical Lead | AI outside local |
| DEP-12 | Summary and map download templates | Product Owner with planners | Increment 4 |

---

## 9. What to build next (recommended order)

Each item has a clear "done when". Keep the spec guardrails (Section 11).

> For a **team** rather than one agent, work from [`docs/backlog.md`](docs/backlog.md): the same work split into sized epics with what blocks each, plus a first sprint that needs no answers from anyone. This list stays as the single-threaded order for whoever picks the session up next.

### Current implementation track: local baseline data library

Execute [`docs/baseline-data-library-implementation-plan.md`](docs/baseline-data-library-implementation-plan.md) in order:

1. ~~Migration and readiness/domain states.~~ **Built:** migrations `0008`–`0009` pass from an empty PostGIS database.
2. ~~Safe import queue.~~ **Built:** idempotency, lease renewal, fencing and two-worker PostgreSQL publication test.
3. ~~Managed staging, checksums and atomic promotion.~~ **Built and tested.**
4. ~~Versioned district-boundary collection and PostGIS loader.~~ **Built and imported: all 928 real features are now visible in the Data library UI.**
5. ~~DDPM shelter loader with geometric membership and mismatch reporting.~~ **Built and imported:** 10,303 points, 1,139 reported name conflicts, zero outside all districts.
6. ~~One logical RP100 version containing the ordered six-tile manifest and bounded COG processing.~~ **Built, imported and activated under ADR-0015:** six originals, six COGs, one national preview; NoData remains Unable to assess.
7. ~~Extend Data library API/UI to shelters and hazard.~~ **Built:** import cards, status, counts, audit and notices for all baseline categories.
8. ~~District-scoped Planning display.~~ **Built:** the browser no longer renders 10,303 points;
   selection loads one district's complete named list and a locked result upgrades those rows.
   **Next:** signed-in owner acceptance of the Platform recipe/activation card, AO Luek list and one
   fresh real-district assessment. See [`docs/baseline-map-implementation-report.md`](docs/baseline-map-implementation-report.md).

Do not import the local vulnerability rasters merely to duplicate SIG risk. Real RP100 assessment
is enabled under ADR-0015 and must keep NoData as Unable to assess. Do not add browser raster upload
or deploy this feature to a server before its security gates pass.

### Existing product acceptance and release queue

0. **Browser acceptance of the publish flow** (small, do this first)
   - On Docker Desktop: ask a district question, open the evidence panel, then **Verify & create public receipt** and confirm.
   - Expect: the exact brief you read is gated, a receipt link and SIG's live hazard map appear, and the chat status card shows the receipt instead of "Unverified draft".
   - Also try a refusal path (ask again after the draft is stale, over 15 minutes) and check the message says to run the evidence check again.
   - *Done when* the owner accepts the publish, block and retry paths against live SIG.
1. **Prepare the staging release** (small)
   - Build and publish a versioned container package from `main`, then deploy with `deploy/bootstrap-ubuntu.sh` rather than building application code on the VM.
   - Configure staging secrets under `/srv/grp/secrets`, run migrations once and execute the Section 3 browser checklist against the staging URL.
   - *Done when* staging runs the exact `main` revision, health is green and the owner accepts the browser checklist.
2. **Record a SIG contract fixture for the chat and live map** (small)
   - Capture one real `assemble_pack`, `publish_answer` and `ui_embed(hazard_map)` response (public area, no secrets) under `tests/fixtures/sig/`, reviewed as a diff.
   - Replay it in tests of `sig_evidence`, `evidence_bundle` and the embed host/path allow-list.
   - *Done when* area check, counts, trace and map URL shape are tested against real SIG responses.
3. **Real streaming progress** (medium)
   - Server-Sent Events for `/planning/chat` (router done, pack gathering, area checked, draft, publish), replacing estimated steps.
   - *Done when* the progress card shows true step states and durations live.
4. **Increment 4: review and download** (medium to large; spec Section 16)
   - Job trace screen for Admin (`GET /admin/assessments/{id}/trace`).
   - One-page summary PDF and evacuation map PDF/PNG as export jobs (`assessment_export` table, `POST/GET /assessments/{id}/exports`).
   - *Done when* the synthetic case downloads match the locked result exactly (templates need DEP-12).
5. **Real Thailand data and data library — implemented locally under ADR-0015** (production acceptance still needs the formal authority records)
   - The files are inspected and proved already: see [`docs/thailand-dataset-inventory.md`](docs/thailand-dataset-inventory.md) and [`docs/dataset-proof-results.md`](docs/dataset-proof-results.md). Re-run the check any time with `python -m tools.prove_dataset --district "<name>"`.
   - Current choice: the worker reads six pinned COGs as one logical RP100 input; the national preview image remains the browser display layer.
   - **Shelter membership must be decided by geometry, not by the district name field** — the proof shows the name join loses almost every point.
   - PostGIS geometry, boundary and evacuation-centre loaders, COG conversion and provenance are complete; 928 districts are supported under the approval assumption.
   - Vulnerability raster deferred to a separate deployment-VM command and kept out of assessments until DEP-07.
   - Two workers claiming at once; lease renewal and idempotent import promotion.
   - *Done when* a real Thailand district is assessed end to end and the map shows real flood depth for it; full acceptance still needs the signed result (DEP-04).
6. **Increment 3: SIG connection** (medium; waits on SIG)
   - Sharing approval (Admin), evidence endpoint with the public field set, SIG machine login (client credentials), `assessment_ref` call, receipt linking, retry every 15 minutes for 24 hours, contract tests.
   - *Done when* the pack numbers equal the golden result, private items return 404, and one receipt is issued by hand.
7. **Planner assistant extensions** (as the owner prioritises)
   - "Which vulnerable people need support?" once DEP-07 lands.
   - Preparedness investment brief (a traceable document from the result and evidence; export .md/.pdf).
   - Red/yellow/green risk map (needs a risk-level method; SIG says L1/L2 is not in the pack yet).
8. **Hardening before any server**
   - Vendor Leaflet; move to a contracted tile and geocoder.
   - Replace in-memory limits and token store.
   - Split `planning.js`/`planning.py`.
   - Update spec text for the ADRs.

### After the local baseline is finished

1. Replace ADR-0015's approval assumption with formal science-owner, source/licence and method records.
2. Run the authority-signed Chiang Yuen case; never alter its expected values to match the implementation.
3. Prove one Hub shelter override without changing any old result.
4. Generalize the developer-only upload to a quarantined Hub-owned candidate with Hub Admin acceptance after security review.
5. Build the deployment-VM vulnerability conversion command; activate it only after DEP-07.
6. Build result exports, then the protected SIG `assessment_ref` evidence path for platform-input results only.
7. Move to S3-compatible storage/direct multipart upload only when a second host or measured size requires it.
8. Complete load, restore, security and alert rehearsals before pilot deployment.

### Shelter names and capacity confirmed (24 September 2026, ADR-0024)

- The real delivery and proven v4 import confirm **`สถา` as the evacuation-centre name, `สถ_1`
  as its responsible/supporting unit and `รอง` as capacity**. The briefly active v3 mapping had
  reversed the first two fields; v5 corrects it and has been re-imported and verified against a
  fresh real assessment.
- Measured evidence over all 10,303 records shows why the fields cannot be interchanged: the
  supporting unit is blank 792 times and repeats broad organisation categories, while the facility
  field carries the real school, temple, office or shelter name.
- `core/shelter_labels.py` composes the planner-facing label: the name where it is unique in the
  district, plus the village where it repeats, plus the source number where that is still not
  enough. On the delivery that is 2,447 villages and 942 numbers, and every label is unique
  inside its district. Nothing is invented, and the import report counts what stayed ambiguous.
- Capacity, supporting unit, subdistrict, village and the raw source name are kept as feature
  attributes and returned by `/api/v1/maps/...` beside the label. Capacity is missing on 1,688
  records and is reported as unknown, never as zero.
- `tools/show_shelter_record.py` profiles any delivery or contribution candidate through the
  importer's own reader, which is how the numbers above were measured.
- (Historical, superseded 28 Sep: now `a18b19dd`.) The accepted version was `61a17773` (`grp-shelters/5`). A fresh Chiang Yuen assessment
  `01a0d226-8c97-7278-8b2e-f4f1cd947e71` proved its real names end to end. For a blank sandbox,
  the fastest full reset remains:

  ```powershell
  .\scripts\docker-desktop.ps1 -Reset -AdminEmail you@example.org -HubAdminEmail you@example.org
  ```

  `-Reset` removes the database and object volumes after asking, then rebuilds and loads the
  baseline. Without a reset, run the loader alone against a running stack:

  ```powershell
  docker compose -f deploy/compose.desktop.yml exec api python -m grpcli.baseline load --actor-email you@example.org
  ```

  `grpcli/baseline.py` queues the three platform imports in order, waits on the worker, prints
  each report (feature counts, district mismatches, label statistics, missing capacity) and then
  calls `activate_mvp1_baseline`, which is the same activation the Platform page performs. It
  reuses an import that already succeeded, so it is safe to run twice.
- **Owed by DDPM before any public contribution:** province is wrong on about 22 records
  (`DDPM-SHELTER-119`–`-140` say จันทบุรี but sit in ชลบุรี districts); `#REF!` appears as a
  centre name; `DDPM-SHELTER-164` is about 100 km east of its stated subdistrict; 1,599 records
  share a coordinate with another record.

### Handing over to Codex (23 September 2026)

The historical work order is the user-owned, untracked `next-action-for-codex.md`; the measurements
behind it are [`docs/sig-platform-gaps.md`](docs/sig-platform-gaps.md). Its shelter re-import slice
is complete and proven in the live Docker Desktop stack. The external shared-SIG contribution
write remains intentionally pending.

### Shared SIG service, measured (23 September 2026)

- **`assemble_pack` takes about six minutes for a Thai district.** Measured end to end on
  23 September for Mueang Phitsanulok (728 km²): 2 s to understand the question, **347 s** for
  the SIG gather, 12 s to write the brief, **367 s** in total (pack `53b0ea5fd81baa6b`). It does
  complete, and the answer is good. Earlier calls that appeared to fail were a client giving up
  at 60 s, not the service failing. ADR-0025 moves the gather to a background task so no web
  request has to carry it; making it faster is SERVIR's, and nothing reports progress meanwhile.
- SIG resolves Mueang Nan as an OpenStreetMap admin boundary of **1,095 km²**. GRP's own
  district comes from the delivered file, so GRP and SIG counts must be reconciled, not assumed
  equal. The synthetic fixture in `tests/fast/test_planning_chat.py` says 41 km².
- The live flood recipe is `pop_all_total` 0.4, `blddensity` 0.35, `road` 0.25, crossing rule
  `clip(round(hazard * V / class_max), 1, class_max)`. SIG already publishes age-disaggregated
  vulnerability layers (`F/M_above60`, `F/M_infant`) that carry **no weight** today, so a
  vulnerable-weighted flood risk needs only a `weights` contribution, not a raster upload.
- The shared service carries no `evacuation_centres` layer; its assets are OSM via Overpass.
- Recorded, secret-free fixtures are in `tests/fixtures/sig/`.

### SIG evacuation-centre contribution preparation (23 September 2026)

- Refreshed the public `SERVIR-AI/global-platform` checkout to `6479521`. Its risk pack now
  accepts `population_*` count grids and sums people by flood class. It still does not calculate
  a vulnerable-person headcount (`population count × vulnerable share`).
- Inspected `.local/data-in/evacuation_centers`: `ddpm_shelters` (10,303 points) is the suitable
  evacuation-centre layer. Early-warning resources (1,533) and volunteer centres (8,199) are
  distinct datasets and must not be silently merged into it.
- Prepared an ignored, privacy-reduced structural candidate at
  `.local/data-out/sig/ddpm_shelters_upload_candidate.geojson` plus a YAML template and QA files.
  The real SIG point validator accepts its shape: EPSG:4326 Point FeatureCollection, 10,303
  features, Thailand bounds, 5.5 MB (under the 50 MB contribution cap).
- **Do not publish it yet.** The source has 1,599 extra records at repeated coordinates across
  961 groups; 70 groups span multiple districts and 22 span multiple provinces. SIG would accept
  and count these records, so the data owner must confirm/correct them first. Contact name/phone
  fields were intentionally excluded. The review list is
  `.local/data-out/sig/ddpm_shelters_repeated_coordinates.csv`.
- Ran the candidate through the actual SERVIR `contribute_submit(kind="vector")` implementation
  in an isolated local cache with local-only auto-approval. Run `20260923-105554` was accepted as
  contribution `31893e187f57b012`, landed `evacuation_centres`, and reported 10,303 features with
  bounds `[97.559352, 5.7409892, 105.596775, 20.437451]`. The full ignored result is
  `.local/data-out/sig/preview-runs/20260923-105554/contribution-result.json`; rerun with
  `.venv/Scripts/python .local/run_sig_shelter_manifest_preview.py`. This proves the contribution
  path, but it did **not** call or change the shared SIG service.
- Intended deployment flow: validate/clean locally → upload the one GeoJSON to a controlled
  direct-download S3 URL → replace the manifest URL and confirm licence/vintage → call
  `contribute_submit(kind="vector")` → verify `contribute_status` → test `assemble_pack` for one
  known district. No S3 credentials are currently configured in this workspace.

### Next proof: real shared SIG submit and Claude Desktop-level presentation

The executable plan and acceptance criteria are in
[`docs/shared-sig-contribution-e2e-plan.md`](docs/shared-sig-contribution-e2e-plan.md). The next
session must treat this as an external publication test, not repeat the isolated preview:

1. Freeze one approved, privacy-reduced GeoJSON release and record its GRP version, SHA-256,
   feature count, bounds, direct-download URL and confirmed provenance. Resolve the current
   placeholder URL plus the licence, vintage, field meanings and repeated-coordinate decision.
2. Preflight the public object from outside the application. It must return the expected GeoJSON
   bytes without login, cookies or an HTML interstitial.
3. Make exactly one authenticated `contribute_submit(kind="vector")` call and persist the safe
   response/contribution ID immediately. If the result is uncertain, inspect `contribute_status`
   before any retry so a timeout cannot create a duplicate contribution.
4. While staged, test `assemble_pack` as the contributor for Mueang Phitsanulok and require a real
   `evacuation_centres` finding/trace plus reconcilable district counts. Then obtain SIG human
   review; do not call a staged preview approved.
5. Require both approved status and `contribute_status(action="audit")` reporting the landed source
   live. Repeat `assemble_pack` from a fresh non-contributor session and capture a secret-free
   contract fixture.
6. Only after the response shape is proved, add GRP's Admin-only asynchronous contribution record
   and complete evidence renderer. Planner chat remains read-only and must never publish a source.

Why the current GRP experience is weaker than Claude Desktop: Claude Desktop is a full MCP host and
automatically exposes the complete tool result, MCP App panel and `next` guidance. GRP currently
calls only `assemble_pack`, reduces its response into a narrower custom schema and discards some
source, coverage, centre and display metadata. Fix the orchestration and deterministic renderer;
do not compensate with a freer LLM. The target UI shows **What SIG found**, **Where people could
move**, **People and vulnerability**, **What is missing or uncertain**, **Sources** and **Technical
trace** from one stored evidence package. The LLM explains those same facts, and a failed AI brief
must not hide them. Retrying the explanation must reuse cached structured evidence rather than
repeat the multi-minute SIG gather.

The operational map stays in GRP. Show local centre rows on it only when the GRP version is exactly
mapped to the approved SIG contribution. Do not claim that SIG's current
`ui_embed(hazard_map)` displays `evacuation_centres`: upstream still needs a receipt-bound asset
selector or dedicated component for that layer.

### Developer-only shelter ZIP upload and reusable assessment flow (23 September 2026)

- ADR-0018 chooses the existing shared `STORAGE_ROOT` volume for source bytes and PostgreSQL for
  job/provenance metadata. Do not put Shapefiles in database BLOBs. S3-compatible storage remains
  the scale-out option; Google Drive is not part of ingestion.
- The Data Library now shows **Upload a local shelter dataset** when `GRP_ENV=dev` and
  `SHELTER_BROWSER_UPLOAD_ENABLED=true` (enabled by `deploy/compose.desktop.yml`). A Platform Admin
  uploads one ZIP containing the exact `ddpm_shelters` Shapefile components. The version table
  states whether source names are confirmed or generated, and the acceptance confirmation repeats
  the generated-label warning before an Admin makes that version current.
- Shelter versions are shown as decision-oriented cards instead of a dense technical table. Each
  card identifies **Local upload**, **Platform baseline** or **Synthetic demo**, shows its centre and
  quality counts, and says **Used for real districts**, **Used for test district** or **Available to
  select**. Planning repeats the selected source type, filename/title, feature count, short version
  and generated-name warning; accepted uploads are reused without uploading again.
- `POST /api/v1/uploads/evacuation-centers` streams the ZIP under the 64 MB cap into a generated
  quarantine subtree. It refuses paths/folders, extra or duplicate files, links, encryption,
  suspicious expansion, more than 12 members, missing sidecars and over 128 MB extracted data.
  The API never runs GIS work. A repeated Idempotency-Key returns the same import ID, file list,
  byte count and support reference as the original request, with `reused=true`.
- The existing worker reads that generated quarantine source, validates/assigns districts, promotes
  immutable component files and removes quarantine after success or handled failure. The version
  stays non-usable until a Platform Admin chooses **Use in new assessments**. That action advances
  it to `assessment_ready`, records acceptance/audit metadata and makes it the recommended Platform
  shelter version. It never publishes to SIG.
- Planning's **Data & run** drawer lists every visible `assessment_ready` shelter version, pins the
  selected version into the assessment, reloads the same district features on the map, and submits
  the existing asynchronous worker job. Old accepted shelter versions remain selectable; hazards
  still require the current version.
- Migration `20260923_0013` adds six `assessment_run_step` rows per job. `GET
  /api/v1/assessments/{id}/trace` returns the safe progress shown in Planning. The result reuses the
  existing synchronized markers/table and deterministic candidate/caution summary.
- Real-file smoke proof: the delivered DDPM archive is 994,072 compressed bytes and 29,987,922
  extracted bytes across eight accepted components; the existing reader returned 10,303 points.
- Verification: Ruff and JavaScript syntax checks pass; `428 passed, 2 skipped` with PostgreSQL-only
  tests skipped because `GRP_POSTGRES_TEST_URL_FILE` is not configured. On this workstation, run the
  suite with a D: basetemp because the Windows C: temporary directory is full.

### ADR-0019 status and remaining hardening

- [`docs/adr/0019-reuse-approved-shelter-uploads.md`](docs/adr/0019-reuse-approved-shelter-uploads.md)
  is accepted for the developer-only Platform slice described above. The complete production
  decision still requires a Hub-local candidate model, Hub Admin acceptance and a
  `hub_dataset_selection` record.
- Chat-started assessments still use the recommended current Platform shelter version. A later
  production increment must pass an explicit Hub-selected version through chat as well as the
  direct **Data & run** form.
- Show uploaded centres directly on the protected GRP map. The public SIG source currently embeds
  only `hazard_map` and `provenance_graph`; an evacuation-centre `ui_embed` needs an upstream,
  receipt-bound contract and is not a prerequisite for the GRP MVP flow.
- Never send Hub-private uploads to SIG automatically. Optional contribution remains a separate
  Admin-approved export/contribute/receipt workflow.
- The Product Owner narrowed the first implementation to one district-level shelter-point vertical
  slice: choose an accepted shelter version, confirm automatically resolved boundary/RP100/method,
  run the background overlay, show a persisted six-step integration trace, and then display the
  locked markers, summary cards, complete centre table and a deterministic candidate/gap
  recommendation. Vulnerability, capacity, routes, proximity and AI recommendations are deferred.
- The combined operational map stays in GRP. SIG's current `ui_embed` cannot receive the private
  GRP shelter markers and remains a separate hazard/provenance evidence view. Its payload can carry
  one asset layer, but the current headline selector only chooses hospitals, schools or buildings;
  ask SIG for receipt-bound `evacuation_centres` asset selection rather than assuming the iframe
  shows the contributed centres.
- Maximize existing runbook features without coupling the local result to SIG: add structured SIG
  population-by-severity, schools/hospitals/buildings/roads, risk recipe and coverage, documents,
  citations, review status and declared gaps to separate result tabs. Use a GRP-version-to-SIG-
  contribution mapping before describing their centre counts as the same source. The runbook's
  temporary auto-approval behavior is not a GRP approval model.

---

## 10. Working rules for the next agent

- Follow `AGENTS.md`. Every route declares `x-grp-access`; the permission matrix test must cover new routes.
- Every new route uses the Appendix D error format, 404 for other Hubs, the CSRF header for state changes, and security log events where Section 13.3 requires.
- AI calls go **only** through `api/ai_gateway.run_ai_call`, and prompts contain only the fields allowed by Section 10.5.
- Numbers come from the worker's locked result (AD-03, AD-04). Never present SIG generic evidence as a GRP assessment. Never say "safe"; say "not exposed under this scenario".
- Never invent golden or scientific values; synthetic data must be labelled.
- Never commit `.env`, keys, tokens, `.local/`, captures with secrets, or the spec `.docx`.
- Commit messages: `feat:`, `fix:`, `docs:`, `test:`.

## 11. Architecture guardrails (spec summary)

- The GIS worker is the only calculator; every assessment is a background job with pinned inputs and fingerprints.
- Stop safely with typed errors; never substitute a fallback area, dataset, route or provider.
- SERVIR sign-in proves identity; GRP membership decides Hub and role; a Platform Admin flag is not a Hub role.
- Nothing goes to SIG unless an Admin shares it (Increment 3); receipts are public and prove traceability only.
- AI explains; it never decides. AI is off unless the build switch and the Platform Admin setting allow it.

## Resume commands

```powershell
git fetch; git switch main; git pull --ff-only
python -m venv .venv; .\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev,gis]"
python -m ruff check .
python -m pytest --basetemp .local/pytest-full  # expect 457 passed, 2 PostgreSQL-only skips
.\scripts\docker-desktop.ps1 -AdminEmail <you> -HubAdminEmail <you>
```
