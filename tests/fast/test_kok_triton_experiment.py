"""Offline research safeguards; no Docker/GDAL execution and no scientific golden values."""

import copy
import hashlib
import json

import pytest

from scripts.prepare_kok_triton_experiment import IMAGE, prepare, research_hydrograph
from scripts.run_kok_triton_research import validate_case


def forecast():
    return {"metadata": {"river_id": 430480691, "units": {"short": "cms"},
                         "start_date": "2026-11-16T00:00:00+00:00"},
            "datetime": [f"2026-11-16T{h:02d}:00:00+00:00" for h in [0, 3, 6, 9]],
            "flow_med": [100, 90, 80, 70]}


def test_hydrograph_uses_relative_hours_not_seconds():
    assert research_hydrograph(forecast()) == [(0, 100), (3, 90), (6, 80), (9, 70)]


def test_hydrograph_retains_lookahead_beyond_duration():
    raw = forecast()
    raw["datetime"].pop()
    raw["flow_med"].pop()
    with pytest.raises(ValueError, match="lookahead"):
        research_hydrograph(raw)


@pytest.mark.parametrize("flow", [-1, float("nan"), float("inf"), True])
def test_invalid_discharge_is_refused(flow):
    raw = forecast()
    raw["flow_med"][0] = flow
    with pytest.raises(ValueError, match="Invalid flow"):
        research_hydrograph(raw)


def test_reach_and_units_cannot_be_swapped():
    raw = forecast()
    for metadata in [{"river_id": 123}, {"units": {"short": "m"}}]:
        changed = copy.deepcopy(raw)
        changed["metadata"].update(metadata)
        with pytest.raises(ValueError):
            research_hydrograph(changed)


def test_missing_quantile_positions_do_not_become_zero_forcing():
    raw = forecast()
    raw["datetime"].insert(1, "2026-11-16T01:00:00+00:00")
    raw["flow_med"].insert(1, "")
    assert len(research_hydrograph(raw)) == 4


def test_preparation_requires_acknowledgement_before_creating_files(tmp_path):
    output = tmp_path / "new-case"
    with pytest.raises(ValueError, match="acknowledgement"):
        prepare(tmp_path, output, .04, False)
    assert not output.exists()


@pytest.mark.parametrize("manning,factor", [(float("nan"), 4), (-.1, 4), (.04, 3)])
def test_invalid_assumptions_are_refused_before_gis_import(tmp_path, manning, factor):
    output = tmp_path / "new-case"
    with pytest.raises(ValueError):
        prepare(tmp_path, output, manning, True, factor)
    assert not output.exists()


@pytest.fixture
def case(tmp_path):
    (tmp_path / "input").mkdir()
    (tmp_path / "output").mkdir()
    content = b"fixture only; not a runnable solver configuration"
    (tmp_path / "input/scenario.cfg").write_bytes(content)
    record = {"image": IMAGE, "operational_use_allowed": False, "scientifically_validated": False,
              "input_files": {"scenario.cfg": hashlib.sha256(content).hexdigest()}}
    (tmp_path / "experiment.json").write_text(json.dumps(record))
    return tmp_path, record


def test_run_requires_explicit_research_acknowledgement(case):
    folder, _ = case
    with pytest.raises(ValueError, match="acknowledgement"):
        validate_case(folder, False)
    assert validate_case(folder, True)["scientifically_validated"] is False


def test_input_hash_change_blocks_execution(case):
    folder, _ = case
    (folder / "input/scenario.cfg").write_text("changed")
    with pytest.raises(ValueError, match="hash mismatch"):
        validate_case(folder, True)


def test_previous_output_cannot_be_overwritten(case):
    folder, _ = case
    (folder / "output/partial.out").write_text("partial")
    with pytest.raises(ValueError, match="overwrite"):
        validate_case(folder, True)


@pytest.mark.parametrize("change", [{"operational_use_allowed": True},
                                   {"scientifically_validated": True}, {"image": "unpinned"}])
def test_operational_or_unpinned_manifest_is_refused(case, change):
    folder, record = case
    record.update(change)
    (folder / "experiment.json").write_text(json.dumps(record))
    with pytest.raises(ValueError, match="allowed research"):
        validate_case(folder, True)
