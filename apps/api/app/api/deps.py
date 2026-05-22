from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import get_key_prefix, hash_api_key
from app.core.settings import get_settings
from app.db.session import get_db
from app.models import ApiKey, Organization, Project

security_scheme = HTTPBearer(auto_error=False)


@dataclass
class ApiKeyContext:
    api_key: ApiKey
    organization: Organization
    project: Project

    @property
    def scopes(self) -> set[str]:
        return set(self.api_key.scopes or [])


def get_api_key_context(
    credentials: HTTPAuthorizationCredentials | None = Depends(security_scheme),
    db: Session = Depends(get_db),
) -> ApiKeyContext:
    if credentials is None or not credentials.credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API key",
            headers={"WWW-Authenticate": "Bearer"},
        )

    settings = get_settings()
    raw_key = credentials.credentials
    key_prefix = get_key_prefix(raw_key, settings.api_key_prefix_length)
    key_hash = hash_api_key(raw_key, settings.api_key_pepper)

    api_key = db.scalar(
        select(ApiKey).where(
            ApiKey.key_prefix == key_prefix,
            ApiKey.key_hash == key_hash,
            ApiKey.revoked_at.is_(None),
        )
    )
    if api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
            headers={"WWW-Authenticate": "Bearer"},
        )

    organization = db.scalar(
        select(Organization).where(Organization.id == api_key.organization_id)
    )
    project = db.scalar(select(Project).where(Project.id == api_key.project_id))
    if organization is None or project is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
            headers={"WWW-Authenticate": "Bearer"},
        )

    api_key.last_used_at = datetime.now(timezone.utc)
    db.add(api_key)
    db.commit()

    return ApiKeyContext(api_key=api_key, organization=organization, project=project)


def require_scopes(*required: str) -> Callable[[ApiKeyContext], ApiKeyContext]:
    required_set = {scope for scope in required}

    def dependency(
        context: ApiKeyContext = Depends(get_api_key_context),
    ) -> ApiKeyContext:
        if not required_set.issubset(context.scopes):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient scope",
            )
        return context

    return dependency
