from datetime import datetime, timezone

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import ApiKeyContext, get_api_key_context, require_scopes
from app.db.session import get_db
from app.models import OrganizationSettings
from app.schemas.organization_settings import (
    OrganizationSettingsResponse,
    OrganizationSettingsUpdate,
)

router = APIRouter(prefix="/org/settings")


def _get_or_create_settings(db: Session, organization_id: str) -> OrganizationSettings:
    settings = db.scalar(
        select(OrganizationSettings).where(
            OrganizationSettings.organization_id == organization_id
        )
    )
    if settings is None:
        settings = OrganizationSettings(organization_id=organization_id)
        db.add(settings)
        db.commit()
        db.refresh(settings)
    return settings


@router.get("", response_model=OrganizationSettingsResponse)
def read_settings(
    context: ApiKeyContext = Depends(get_api_key_context),
    db: Session = Depends(get_db),
) -> OrganizationSettingsResponse:
    settings = _get_or_create_settings(db, context.organization.id)
    return OrganizationSettingsResponse(
        organization_id=settings.organization_id,
        default_compression_mode=settings.default_compression_mode,
        default_target_token_budget=settings.default_target_token_budget,
        pinned_token_cap_ratio=settings.pinned_token_cap_ratio,
        zero_retention_enabled=settings.zero_retention_enabled,
        layer2_eval_enabled=settings.layer2_eval_enabled,
        layer2_sample_rate=settings.layer2_sample_rate,
        cache_enabled=settings.cache_enabled,
        policy_version=settings.policy_version,
        updated_at=settings.updated_at.isoformat() if settings.updated_at else None,
    )


@router.patch("", response_model=OrganizationSettingsResponse)
def update_settings(
    payload: OrganizationSettingsUpdate,
    context: ApiKeyContext = Depends(require_scopes("admin")),
    db: Session = Depends(get_db),
) -> OrganizationSettingsResponse:
    settings = _get_or_create_settings(db, context.organization.id)

    if payload.default_compression_mode is not None:
        settings.default_compression_mode = payload.default_compression_mode
    if payload.default_target_token_budget is not None:
        settings.default_target_token_budget = payload.default_target_token_budget
    if payload.pinned_token_cap_ratio is not None:
        settings.pinned_token_cap_ratio = payload.pinned_token_cap_ratio
    if payload.cache_enabled is not None:
        settings.cache_enabled = payload.cache_enabled

    settings.policy_version += 1
    settings.updated_at = datetime.now(timezone.utc)
    db.add(settings)
    db.commit()
    db.refresh(settings)

    return OrganizationSettingsResponse(
        organization_id=settings.organization_id,
        default_compression_mode=settings.default_compression_mode,
        default_target_token_budget=settings.default_target_token_budget,
        pinned_token_cap_ratio=settings.pinned_token_cap_ratio,
        zero_retention_enabled=settings.zero_retention_enabled,
        layer2_eval_enabled=settings.layer2_eval_enabled,
        layer2_sample_rate=settings.layer2_sample_rate,
        cache_enabled=settings.cache_enabled,
        policy_version=settings.policy_version,
        updated_at=settings.updated_at.isoformat() if settings.updated_at else None,
    )
