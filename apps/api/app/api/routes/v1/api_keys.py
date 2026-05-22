from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import ApiKeyContext, require_scopes
from app.core.security import generate_api_key, get_key_prefix, hash_api_key, validate_scopes
from app.core.settings import get_settings
from app.db.session import get_db
from app.models import ApiKey, Project
from app.schemas.api_keys import ApiKeyCreateRequest, ApiKeyCreateResponse

router = APIRouter(prefix="/admin/api-keys")


@router.post("", response_model=ApiKeyCreateResponse)
def create_api_key(
    payload: ApiKeyCreateRequest,
    context: ApiKeyContext = Depends(require_scopes("admin")),
    db: Session = Depends(get_db),
) -> ApiKeyCreateResponse:
    settings = get_settings()
    project_id = payload.project_id or context.project.id

    project = db.scalar(select(Project).where(Project.id == project_id))
    if project is None or project.organization_id != context.organization.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Project not found"
        )

    try:
        scopes = validate_scopes(payload.scopes)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)
        ) from exc
    raw_key = generate_api_key(prefix="pc_")
    key_prefix = get_key_prefix(raw_key, settings.api_key_prefix_length)
    key_hash = hash_api_key(raw_key, settings.api_key_pepper)

    api_key = ApiKey(
        organization_id=context.organization.id,
        project_id=project_id,
        key_prefix=key_prefix,
        key_hash=key_hash,
        name=payload.name,
        scopes=scopes,
    )
    db.add(api_key)
    db.commit()
    db.refresh(api_key)

    return ApiKeyCreateResponse(
        id=api_key.id,
        key=raw_key,
        key_prefix=api_key.key_prefix,
        name=api_key.name,
        scopes=api_key.scopes,
    )
