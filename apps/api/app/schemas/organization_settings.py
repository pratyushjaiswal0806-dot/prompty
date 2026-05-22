from pydantic import BaseModel, Field, field_validator


class OrganizationSettingsResponse(BaseModel):
    organization_id: str
    default_compression_mode: str
    default_target_token_budget: int
    pinned_token_cap_ratio: float
    zero_retention_enabled: bool
    layer2_eval_enabled: bool
    layer2_sample_rate: float
    cache_enabled: bool
    policy_version: int
    updated_at: str | None


class OrganizationSettingsUpdate(BaseModel):
    default_compression_mode: str | None = None
    default_target_token_budget: int | None = Field(default=None, ge=256)
    pinned_token_cap_ratio: float | None = None
    cache_enabled: bool | None = None

    @field_validator("pinned_token_cap_ratio")
    @classmethod
    def validate_ratio(cls, value):
        if value is None:
            return value
        if not 0.0 < value <= 1.0:
            raise ValueError("pinned_token_cap_ratio must be between 0 and 1")
        return value
