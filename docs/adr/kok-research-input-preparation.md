# Keep Kok input preparation isolated and explicitly unreviewed

## Status

Research-workflow decision, 17 November 2026. Owner authorized starting pilot preparation. This is not approval of a hydraulic method, domain, parameter set, model integration or public warning.

## Decision

Prepare candidate Kok/Chiang Rai inputs outside the deployed app and database, under ignored `.local/kok-river-pilot/`. Use a bounded city rectangle for input-format and grid checks, not as an asserted Kok basin or operational model domain. Preserve source/provenance, hashes, immutable local version references and explicit scientific blockers.

Project candidate elevation and categorical land cover onto one 30 m UTM 47N grid. Bilinear elevation resampling and nearest-neighbour class resampling are research preprocessing choices, not scientific validation. Reject uncovered/nonfinite cells rather than inventing elevations. ASCII elevation output proves format conversion only.

Leave Manning coefficients, model inflows, initial/downstream conditions and independent validation evidence unfilled until reviewed. Store GEOGLOWS reach candidates as unreviewed source responses, not approved TRITON forcing. No solver launch, public warning, score, receipt, database write or production integration is included.

Local context exports whitelist name, role, coordinates and immutable version identifiers; no volunteer contacts, raw attributes or population inference. Keep local RP100 scenario data separate from dynamic model inputs.

## Consequences

We can inspect and reproduce preparation artifacts without affecting current planning assessments. Prepared inputs deliberately remain `simulation_allowed: false`. A later reviewed ADR is required before integrating execution workers, forecast products or warning behavior into GRP. Existing architecture/service boundaries are unchanged.

See `docs/kok-river-pilot-preparation.md` and `docs/kok-river-triton-data-assessment.md`.
