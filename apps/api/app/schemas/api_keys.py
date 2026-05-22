from pydantic import BaseModel, field_validator

from app.core.security import DEFAULT_SCOPE_SET, normalize_scopes


class ApiKeyCreateRequest(BaseModel):
    name: str
    scopes: list[str]
    project_id: str | None = None

    @field_validator("scopes")
    @classmethod
    def validate_scopes(cls, value):
        normalized = normalize_scopes(value)
        if not normalized:
            raise ValueError("At least one scope is required")
        invalid = [
            scope for scope in normalized if scope not in DEFAULT_SCOPE_SET]
        if invalid:
            raise ValueError(f"Invalid scopes: {', '.join(invalid)}")
        return normalized


class ApiKeyCreateResponse(BaseModel):
    id: str
    key: str
    key_prefix: str
    name: str
    scopes: list[str]
