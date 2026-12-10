"""Build an auditable review payload from local run evidence, without running a model."""

from __future__ import annotations

import hashlib
from pathlib import Path


def sha256(path: Path) -> str:
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def build_review_metadata(
    case: Path, experiment: dict, execution: dict, summary: dict, depth_files: list[Path],
) -> dict:
    if (execution["exit_code"] != 0 or execution["oom_killed"]
            or experiment["scientifically_validated"] is not False
            or experiment["operational_use_allowed"] is not False
            or summary["scientifically_validated"] is not False
            or len(depth_files) != summary["depth_frames"]):
        raise ValueError("Review must describe a completed, explicitly unvalidated research run")
    for name, digest in experiment["input_files"].items():
        if Path(name).name != name or sha256(case / "input" / name) != digest:
            raise ValueError("Input provenance mismatch")
    config = case / "input" / "scenario.cfg"
    if config.stat().st_size > 32_000:
        raise ValueError("Unexpected configuration size")
    script_dir = Path(__file__).parent
    code = [
        script_dir / name for name in (
            "prepare_kok_triton_experiment.py", "run_kok_triton_research.py",
            "analyze_kok_triton_research.py", "kok_review_metadata.py",
            "templates/kok-triton-research.html", "templates/kok-research-review.html",
            "templates/kok-research-review.js", "templates/kok-depth-probe.js",
        )
    ]
    return {
        "schema_version": 1, "status": "completed_unvalidated_research",
        "image": experiment["image"], "image_source_commit": experiment["image_source_commit"],
        "prepared_at": experiment["created_at_utc"], "started_at": execution["started_at"],
        "finished_at": execution["finished_at"], "wall_seconds": execution["wall_seconds"],
        "exit_code": execution["exit_code"], "oom_killed": execution["oom_killed"],
        "grid": experiment["grid"], "source": experiment["source"],
        "forcing": experiment["forcing"], "duration_seconds": experiment["duration_seconds"],
        "snapshot_interval_seconds": experiment["snapshot_interval_seconds"],
        "nominal_injected_volume_m3": summary["nominal_injected_volume_m3"],
        "retained_minus_nominal_m3": summary["final_retained_minus_nominal_inflow_m3"],
        "scientific_blockers": experiment["scientific_blockers_retained"],
        "configuration": config.read_text(),
        "input_hashes": [{"file": name, "sha256": digest}
                         for name, digest in sorted(experiment["input_files"].items())],
        "depth_hashes": [{"file": path.name, "sha256": sha256(path)} for path in depth_files],
        "solver_log_sha256": sha256(case / "solver.log"),
        "code_hashes": [{"file": str(path.relative_to(script_dir)), "sha256": sha256(path)}
                        for path in code],
    }
