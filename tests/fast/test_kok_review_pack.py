"""Review facts must come from run evidence, not a fabricated approval or model API."""

import copy
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

import pytest

from scripts.kok_review_metadata import build_review_metadata


@pytest.fixture
def evidence(tmp_path):
    inputs = tmp_path / "input"
    inputs.mkdir()
    config = b"const_mann=0.04\nopen_boundaries=1\n"
    (inputs / "scenario.cfg").write_bytes(config)
    (tmp_path / "solver.log").write_text("Simulation ends")
    depths = [tmp_path / name for name in ("H_01_00.out", "H_02_00.out")]
    for depth in depths:
        depth.write_text("0 1\n")
    experiment = {
        "scientifically_validated": False, "operational_use_allowed": False,
        "image": "pinned-image", "image_source_commit": "inspected-source",
        "created_at_utc": "2026-11-17T00:00:00Z", "grid": {"cell_size_m": 30},
        "source": {"unreviewed_reach_id": 123}, "forcing": {"saved_start": "dated-run"},
        "duration_seconds": 3600, "snapshot_interval_seconds": 1800,
        "scientific_blockers_retained": ["domain_unreviewed"],
        "input_files": {"scenario.cfg": hashlib.sha256(config).hexdigest()},
    }
    execution = {"exit_code": 0, "oom_killed": False, "started_at": "2026-11-17T01:00:00Z",
                 "finished_at": "2026-11-17T01:00:03Z", "wall_seconds": 3,
                 "command": ["PRIVATE_ENV=do-not-include"]}
    summary = {"scientifically_validated": False, "depth_frames": 2,
               "nominal_injected_volume_m3": 100, "final_retained_minus_nominal_inflow_m3": 1}
    return tmp_path, experiment, execution, summary, depths


def test_review_uses_actual_evidence_and_excludes_environment(evidence):
    result = build_review_metadata(*evidence)
    assert result["wall_seconds"] == 3
    assert result["status"] == "completed_unvalidated_research"
    assert result["configuration"] == "const_mann=0.04\nopen_boundaries=1\n"
    assert result["scientific_blockers"] == ["domain_unreviewed"]
    assert len(result["depth_hashes"]) == 2
    assert len(result["code_hashes"]) == 8
    assert "PRIVATE_ENV" not in json.dumps(result)
    assert result["input_hashes"][0]["sha256"] == evidence[1]["input_files"]["scenario.cfg"]


@pytest.mark.parametrize("change", [{"exit_code": 1}, {"oom_killed": True}])
def test_failed_execution_cannot_get_a_completed_review(evidence, change):
    case, experiment, execution, summary, depths = evidence
    execution.update(change)
    with pytest.raises(ValueError, match="completed"):
        build_review_metadata(case, experiment, execution, summary, depths)


@pytest.mark.parametrize("field", ["scientifically_validated", "operational_use_allowed"])
def test_review_never_promotes_a_run_to_approval(evidence, field):
    case, experiment, execution, summary, depths = evidence
    experiment[field] = True
    with pytest.raises(ValueError, match="unvalidated"):
        build_review_metadata(case, experiment, execution, summary, depths)


def test_changed_input_blocks_review(evidence):
    case, *_ = evidence
    (case / "input/scenario.cfg").write_text("changed")
    with pytest.raises(ValueError, match="provenance"):
        build_review_metadata(*evidence)


def test_missing_output_cannot_be_presented_as_complete(evidence):
    case, experiment, execution, summary, depths = evidence
    with pytest.raises(ValueError, match="completed"):
        build_review_metadata(case, experiment, execution, summary, depths[:1])


def test_hash_names_cannot_escape_inputs(evidence):
    case, experiment, execution, summary, depths = evidence
    changed = copy.deepcopy(experiment)
    changed["input_files"] = {"../outside": "not-a-hash"}
    with pytest.raises(ValueError, match="provenance"):
        build_review_metadata(case, changed, execution, summary, depths)


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attributes):
        if tag == "a":
            self.links.append(dict(attributes).get("href"))


def test_review_has_visible_diagrams_references_and_honest_api_roles():
    templates = Path(__file__).resolve().parents[2] / "scripts/templates"
    html = (templates / "kok-research-review.html").read_text()
    script = (templates / "kok-research-review.js").read_text()
    for section in ["build-review", "diagrams-review", "steps-review", "apis-review",
                    "gaps-review", "references-review"]:
        assert f'id="{section}"' in html
    assert "There is no TRITON HTTP model API" in html
    assert "window.print()" in script
    assert "this localhost address is not" in html
    assert "No scientific acceptance is recorded" in html
    assert '<svg viewBox=' in html and 'aria-label="Actual offline execution' in html
    assert "initial" in html and "bathymetry" in html and "Independent validation" in html
    assert "innerHTML" not in script and "fetch(" not in script
    parser = References()
    parser.feed(html)
    external = [url for url in parser.links if url and not url.startswith("/")]
    assert len(external) >= 10
    assert all(urlsplit(url).scheme == "https" for url in external)
