"""Bounded, precomputed research artifacts only: no GIS, network or solver execution."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

LayerId = Literal["terrain", "landcover", "rp100"]
Role = Literal["shelter", "village_point", "volunteer_centre", "warning_resource"]
MAX_SNAPSHOT_BYTES = 2_000_000
MAX_PNG_BYTES = 2_000_000


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)


class ContextPoint(StrictModel):
    name: str = Field(max_length=500)
    role: Role
    lon: float = Field(ge=-180, le=180)
    lat: float = Field(ge=-90, le=90)
    dataset_version_id: UUID


class ModelLine(StrictModel):
    reach_id: int
    paths: list[list[tuple[float, float]]] = Field(max_length=20)


class ForecastPoint(StrictModel):
    valid_at: datetime
    median: float = Field(ge=0)
    p25: float = Field(ge=0)
    p75: float = Field(ge=0)

    @model_validator(mode="after")
    def ordered(self):
        if self.valid_at.utcoffset() is None or not self.p25 <= self.median <= self.p75:
            raise ValueError("Invalid forecast point")
        return self


class SavedForecast(StrictModel):
    reach_id: int
    window_start: datetime
    window_end: datetime
    points: list[ForecastPoint] = Field(min_length=2, max_length=200)

    @model_validator(mode="after")
    def window(self):
        if self.window_start.utcoffset() is None or self.window_end.utcoffset() is None:
            raise ValueError("Window requires timezone")
        times = [p.valid_at for p in self.points]
        if (any(a >= b for a, b in zip(times, times[1:], strict=False))
                or not self.window_start <= times[0] < times[-1] < self.window_end):
            raise ValueError("Invalid forecast window")
        return self


class LegendItem(StrictModel):
    label: str = Field(max_length=120)
    color: str = Field(pattern=r"^#[0-9a-fA-F]{6}$")


class ResearchLayer(StrictModel):
    id: LayerId
    title: str
    note: str
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    legend: list[LegendItem] = Field(max_length=20)


class ResearchSnapshot(StrictModel):
    schema_version: Literal[1]
    owner_hub_code: Literal["adpc"]
    simulation_run: Literal[False]
    prepared_at: datetime
    packaged_at: datetime
    context_exported_at: datetime
    bbox: tuple[float, float, float, float]
    cell_size_m: Literal[30]
    grid_size: tuple[int, int]
    blockers: list[str] = Field(min_length=1, max_length=30)
    layers: list[ResearchLayer] = Field(min_length=1, max_length=3)
    context: list[ContextPoint] = Field(max_length=2000)
    model_lines: list[ModelLine] = Field(max_length=10)
    forecasts: list[SavedForecast] = Field(max_length=10)

    @model_validator(mode="after")
    def spatial_scope(self):
        xmin, ymin, xmax, ymax = self.bbox
        if not -180 <= xmin < xmax <= 180 or not -90 <= ymin < ymax <= 90:
            raise ValueError("Invalid bounds")
        if len({layer.id for layer in self.layers}) != len(self.layers):
            raise ValueError("Duplicate layers")
        if any(not xmin <= p.lon <= xmax or not ymin <= p.lat <= ymax for p in self.context):
            raise ValueError("Context outside displayed domain")
        return self


class ExperimentReport(StrictModel):
    kind: Literal["unvalidated_triton_research_report"]
    case: str = Field(max_length=120)
    scientifically_validated: Literal[False]
    execution_exit_code: Literal[0]
    oom_killed: Literal[False]
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")


def load_experiment_report(folder: Path) -> bytes:
    """Serve only the explicitly packaged, hashed report of a completed research run."""
    try:
        metadata = folder / "experiment_report.json"
        report = folder / "experiment_report.html"
        if metadata.stat().st_size > 16_000 or report.stat().st_size > MAX_SNAPSHOT_BYTES:
            raise ValueError("Oversized report")
        record = ExperimentReport.model_validate_json(metadata.read_bytes())
        content = report.read_bytes()
        if hashlib.sha256(content).hexdigest() != record.sha256:
            raise ValueError("Report hash differs")
        return content
    except (OSError, ValidationError) as error:
        raise ValueError("Research report not available") from error


def load_snapshot(folder: Path) -> ResearchSnapshot:
    """Fail closed on incomplete snapshots; never expose raw properties or local paths."""
    path = folder / "snapshot.json"
    try:
        if path.stat().st_size > MAX_SNAPSHOT_BYTES:
            raise ValueError("Oversized research snapshot")
        return ResearchSnapshot.model_validate_json(path.read_bytes())
    except (OSError, ValidationError, ValueError, json.JSONDecodeError) as error:
        raise ValueError("Research data not available") from error


def load_image(folder: Path, snapshot: ResearchSnapshot, layer_id: LayerId) -> bytes:
    layer = next((item for item in snapshot.layers if item.id == layer_id), None)
    if layer is None:
        raise ValueError("Unknown layer")
    path = folder / f"{layer_id}.png"
    try:
        if path.stat().st_size > MAX_PNG_BYTES:
            raise ValueError("Oversized image")
        content = path.read_bytes()
        if not content.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("Invalid image")
        if hashlib.sha256(content).hexdigest() != layer.sha256:
            raise ValueError("Image hash differs")
        return content
    except OSError as error:
        raise ValueError("Research layer not available") from error
