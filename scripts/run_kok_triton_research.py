"""Run a prepared, explicitly acknowledged local research case in a bounded isolated container."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import time
from pathlib import Path
from uuid import uuid4

from scripts.prepare_kok_triton_experiment import IMAGE


def validate_case(case: Path, acknowledged: bool) -> dict:
    if not acknowledged:
        raise ValueError("Explicit acknowledgement of unvalidated research is required")
    data = json.loads((case / "experiment.json").read_text())
    if (data["image"] != IMAGE or data["operational_use_allowed"] is not False
            or data["scientifically_validated"] is not False):
        raise ValueError("Not an allowed research scenario")
    if (case / "execution.json").exists() or any((case / "output").iterdir()):
        raise ValueError("Never overwrite a previous execution; prepare a new case")
    for filename, expected in data["input_files"].items():
        if Path(filename).name != filename:
            raise ValueError("Invalid input name")
        if hashlib.sha256((case / "input" / filename).read_bytes()).hexdigest() != expected:
            raise ValueError("Research input hash mismatch")
    return data


def run(case: Path, acknowledged: bool) -> dict:
    case = case.resolve()
    validate_case(case, acknowledged)
    name = f"grp-kok-research-{uuid4().hex[:12]}"
    command = [
        "docker", "run", "--name", name, "--network", "none", "--cpus", "2",
        "--memory", "2g", "--memory-swap", "2g", "--pids-limit", "256",
        "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
        "-e", "OMPI_ALLOW_RUN_AS_ROOT=1", "-e", "OMPI_ALLOW_RUN_AS_ROOT_CONFIRM=1",
        "-e", "OMP_NUM_THREADS=1", "-v", f"{case / 'input'}:/research:ro",
        "-v", f"{case / 'output'}:/app/triton/build/output", IMAGE,
        "timeout", "--signal=TERM", "--kill-after=10s", "300s", "./triton_run.sh",
        "/research/scenario.cfg", "mpirun -n 2",
    ]
    started = time.monotonic()
    exit_code = None
    record = {"command": command, "status": "failed", "scientifically_validated": False}
    try:
        with (case / "solver.log").open("wb") as log:
            try:
                completed = subprocess.run(
                    command, stdout=log, stderr=subprocess.STDOUT, timeout=330,
                )
                exit_code = completed.returncode
            except subprocess.TimeoutExpired:
                subprocess.run(["docker", "kill", name], check=False, capture_output=True)
                exit_code = 124
        inspected = json.loads(subprocess.check_output(["docker", "inspect", name]))[0]
        state = inspected["State"]
        record.update({"exit_code": exit_code, "wall_seconds": time.monotonic() - started,
                       "oom_killed": state["OOMKilled"], "started_at": state["StartedAt"],
                       "finished_at": state["FinishedAt"],
                       "status": "solver_completed_unvalidated" if exit_code == 0 else "failed"})
    finally:
        (case / "execution.json").write_text(json.dumps(record, indent=2) + "\n")
        subprocess.run(["docker", "rm", "-f", name], check=False, capture_output=True)
    if exit_code != 0:
        raise RuntimeError("Research run failed; inspect the retained execution record/log")
    return record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", type=Path, required=True)
    parser.add_argument("--acknowledge-unvalidated-research", action="store_true")
    args = parser.parse_args()
    record = run(args.case, args.acknowledge_unvalidated_research)
    print(json.dumps({k: v for k, v in record.items() if k != "command"}, indent=2))


if __name__ == "__main__":
    main()
