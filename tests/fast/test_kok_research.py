"""Offline research viewer rules: scope, private access, completeness and safe schema."""

import hashlib
import json
from types import SimpleNamespace
from uuid import uuid4

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

import api.kok_research as routes
from api.errors import register_error_handlers
from api.permissions import admin_user
from api.settings import Settings
from core.kok_research import MAX_SNAPSHOT_BYTES, load_snapshot

PNG = b"\x89PNG\r\n\x1a\nfixture-image"


def sample_snapshot():
    return {
        "schema_version": 1, "owner_hub_code": "adpc", "simulation_run": False,
        "prepared_at": "2026-11-17T01:00:00Z", "packaged_at": "2026-11-17T02:00:00Z",
        "context_exported_at": "2026-11-17T01:30:00Z",
        "bbox": [99.75, 19.85, 99.95, 20.0], "cell_size_m": 30, "grid_size": [702, 558],
        "blockers": ["independent_observations_missing"],
        "layers": [{"id": "terrain", "title": "Candidate terrain", "note": "Not water depth",
                    "sha256": hashlib.sha256(PNG).hexdigest(), "legend": []}],
        "context": [{"name": "Source place", "role": "volunteer_centre", "lon": 99.8,
                     "lat": 19.9, "dataset_version_id": str(uuid4())}],
        "model_lines": [], "forecasts": [{"reach_id": 123,
            "window_start": "2026-11-16T00:00:00Z", "window_end": "2026-11-19T00:00:00Z",
            "points": [{"valid_at": "2026-11-16T00:00:00Z", "median": 2, "p25": 1, "p75": 3},
                       {"valid_at": "2026-11-16T03:00:00Z", "median": 3, "p25": 2, "p75": 4}]}],
    }


@pytest.fixture
def viewer(tmp_path, monkeypatch):
    settings = Settings(storage_root=tmp_path, grp_env="dev", kok_research_enabled=True)
    monkeypatch.setattr(routes, "get_settings", lambda: settings)
    folder = tmp_path / "research" / "kok" / "current"
    folder.mkdir(parents=True)
    (folder / "terrain.png").write_bytes(PNG)
    report = b"<!doctype html><html>Unvalidated research only</html>"
    (folder / "experiment_report.html").write_bytes(report)
    (folder / "experiment_report.json").write_text(json.dumps({
        "kind": "unvalidated_triton_research_report", "case": "fixture",
        "scientifically_validated": False, "execution_exit_code": 0, "oom_killed": False,
        "sha256": hashlib.sha256(report).hexdigest(),
    }))
    data = sample_snapshot()
    (folder / "snapshot.json").write_text(json.dumps(data))
    application = FastAPI()
    register_error_handlers(application)
    application.include_router(routes.router, prefix="/api/v1")
    actor = SimpleNamespace(is_platform_admin=True, memberships=())
    application.dependency_overrides[admin_user] = lambda: actor
    with TestClient(application) as client:
        yield client, folder, data, actor, settings


def test_snapshot_has_private_cache_and_explicit_research_status(viewer):
    client, _, _, _, _ = viewer
    result = client.get("/api/v1/pilot/kok-research")
    assert result.status_code == 200
    assert result.headers["cache-control"] == "private, no-store"
    assert result.json()["simulation_run"] is False
    assert result.json()["context"][0]["role"] == "volunteer_centre"


def test_precomputed_image_has_private_headers(viewer):
    result = viewer[0].get("/api/v1/pilot/kok-research/layers/terrain.png")
    assert result.status_code == 200
    assert result.content == PNG
    assert result.headers["content-type"] == "image/png"
    assert result.headers["cache-control"] == "private, no-store"
    assert result.headers["x-content-type-options"] == "nosniff"


@pytest.mark.parametrize("path", ["", "/layers/terrain.png", "/experiment"])
@pytest.mark.parametrize("hub,role,allowed", [
    ("adpc", "admin", True), ("other", "admin", False), ("adpc", "planner", False),
])
def test_enabled_viewer_denies_other_hub_admin_and_nonadmin_members(
    viewer, path, hub, role, allowed,
):
    client, _, _, actor, _ = viewer
    actor.is_platform_admin = False
    actor.memberships = (SimpleNamespace(hub_code=hub, role=role),)
    assert client.get("/api/v1/pilot/kok-research" + path).status_code == (200 if allowed else 403)


@pytest.mark.parametrize("path", ["", "/layers/terrain.png", "/experiment"])
@pytest.mark.parametrize("env,enabled", [("dev", False), ("production", True)])
def test_feature_defaults_closed_and_never_runs_on_servers(viewer, path, env, enabled):
    client, _, _, _, settings = viewer
    settings.grp_env = env
    settings.kok_research_enabled = enabled
    assert client.get("/api/v1/pilot/kok-research" + path).status_code == 404


@pytest.mark.parametrize("path", ["", "/layers/terrain.png"])
def test_missing_or_corrupt_image_cannot_become_a_partial_view(viewer, path):
    client, folder, _, _, _ = viewer
    (folder / "terrain.png").write_bytes(b"not a PNG")
    response = client.get("/api/v1/pilot/kok-research" + path)
    assert response.status_code == 404
    assert str(folder) not in response.text


def test_completed_report_is_private_and_refuses_corruption(viewer):
    client, folder, _, _, _ = viewer
    result = client.get("/api/v1/pilot/kok-research/experiment")
    assert result.status_code == 200
    assert result.headers["cache-control"] == "private, no-store"
    assert "frame-ancestors 'none'" in result.headers["content-security-policy"]
    (folder / "experiment_report.html").write_text("changed")
    assert client.get("/api/v1/pilot/kok-research/experiment").status_code == 404


@pytest.mark.parametrize("change", [{"execution_exit_code": 1},
                                   {"scientifically_validated": True}, {"oom_killed": True}])
def test_report_cannot_claim_validation_or_hide_failure(viewer, change):
    client, folder, _, _, _ = viewer
    path = folder / "experiment_report.json"
    data = json.loads(path.read_text())
    data.update(change)
    path.write_text(json.dumps(data))
    assert client.get("/api/v1/pilot/kok-research/experiment").status_code == 404


def test_hash_mismatch_is_refused(viewer):
    client, folder, _, _, _ = viewer
    (folder / "terrain.png").write_bytes(PNG + b"changed")
    assert client.get("/api/v1/pilot/kok-research").status_code == 404


@pytest.mark.parametrize("mutation", ["contact", "owner", "simulated", "outside", "quantiles"])
def test_unsafe_or_misleading_snapshot_is_refused(viewer, mutation):
    client, folder, data, _, _ = viewer
    if mutation == "contact":
        data["context"][0]["TEL"] = "not allowed"
    elif mutation == "owner":
        data["owner_hub_code"] = "other"
    elif mutation == "simulated":
        data["simulation_run"] = True
    elif mutation == "outside":
        data["context"][0]["lon"] = 100.5
    else:
        data["forecasts"][0]["points"][0]["p25"] = 100
    (folder / "snapshot.json").write_text(json.dumps(data))
    assert client.get("/api/v1/pilot/kok-research").status_code == 404


def test_unknown_layer_cannot_select_a_file(viewer):
    client = viewer[0]
    assert client.get("/api/v1/pilot/kok-research/layers/private.png").status_code == 422
    assert client.get("/api/v1/pilot/kok-research/layers/landcover.png").status_code == 404


def test_oversized_snapshot_is_refused_before_parsing(viewer):
    _, folder, _, _, _ = viewer
    (folder / "snapshot.json").write_bytes(b" " * (MAX_SNAPSHOT_BYTES + 1))
    with pytest.raises(ValueError, match="not available"):
        load_snapshot(folder)


def test_new_page_uses_safe_dom_and_preserves_research_labels():
    from pathlib import Path

    web = Path(__file__).resolve().parents[2] / "web"
    script = (web / "kok-research.js").read_text()
    html = (web / "kok-research.html").read_text()
    assert "innerHTML" not in script
    assert "Input layers, not TRITON results" in html
    assert "/api/v1/pilot/kok-research/experiment" in html
    assert "not the next 72 hours from now" in html
    assert "safe shelters" in html
    assert "kok-research.html" in (web / "grp-common.js").read_text()
