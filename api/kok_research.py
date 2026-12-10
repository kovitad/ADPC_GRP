"""Admin-only, ADPC-scoped display of offline Kok research inputs (ADR-0071)."""

from pathlib import Path
from typing import Any

from fastapi import APIRouter, Response

from api.errors import access_not_authorized, not_found
from api.permissions import AdminUser
from api.sessions import CurrentPrincipal
from api.settings import get_settings
from core.access_models import MembershipRole
from core.kok_research import LayerId, load_experiment_report, load_image, load_snapshot

router = APIRouter(prefix="/pilot/kok-research", tags=["pilot"])
PRIVATE = {"Cache-Control": "private, no-store", "X-Content-Type-Options": "nosniff"}


def _folder(principal: CurrentPrincipal) -> Path:
    settings = get_settings()
    if not settings.kok_research_enabled or settings.grp_env != "dev":
        raise not_found()
    if not principal.is_platform_admin and not any(
        m.hub_code == "adpc" and m.role == MembershipRole.ADMIN for m in principal.memberships
    ):
        raise access_not_authorized()
    return settings.storage_root / "research" / "kok" / "current"


@router.get(
    "", summary="Saved Kok research inputs, not a flood simulation",
    openapi_extra={"x-grp-access": "protected"},
)
def kok_research(principal: AdminUser, response: Response) -> dict[str, Any]:
    folder = _folder(principal)
    try:
        snapshot = load_snapshot(folder)
        # Do not show a partial snapshot whose declared image is missing or mismatched.
        for layer in snapshot.layers:
            load_image(folder, snapshot, layer.id)
    except ValueError as error:
        raise not_found() from error
    response.headers.update(PRIVATE)
    return snapshot.model_dump(mode="json")


@router.get(
    "/experiment", summary="Completed unvalidated TRITON research report, not a forecast",
    openapi_extra={"x-grp-access": "protected"},
)
def kok_experiment(principal: AdminUser) -> Response:
    try:
        content = load_experiment_report(_folder(principal))
    except ValueError as error:
        raise not_found() from error
    headers = {**PRIVATE, "Content-Security-Policy": (
        "default-src 'none'; script-src 'unsafe-inline' https://unpkg.com; "
        "style-src 'unsafe-inline' https://unpkg.com; "
        "img-src 'self' data: https://*.tile.openstreetmap.org https://unpkg.com; "
        "base-uri 'none'; frame-ancestors 'none'"
    )}
    return Response(content, media_type="text/html", headers=headers)


@router.get(
    "/layers/{layer_id}.png", summary="A pre-rendered Kok research input layer",
    openapi_extra={"x-grp-access": "protected"},
)
def kok_research_image(layer_id: LayerId, principal: AdminUser) -> Response:
    folder = _folder(principal)
    try:
        content = load_image(folder, load_snapshot(folder), layer_id)
    except ValueError as error:
        raise not_found() from error
    return Response(content, media_type="image/png", headers=PRIVATE)
