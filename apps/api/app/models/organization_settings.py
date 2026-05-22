from datetime import datetime

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class OrganizationSettings(Base):
    __tablename__ = "organization_settings"

    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id"), primary_key=True
    )
    default_compression_mode: Mapped[str] = mapped_column(
        String(64), default="balanced", nullable=False
    )
    default_target_token_budget: Mapped[int] = mapped_column(
        Integer, default=4096, nullable=False
    )
    pinned_token_cap_ratio: Mapped[float] = mapped_column(
        Float, default=0.9, nullable=False
    )
    zero_retention_enabled: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )
    layer2_eval_enabled: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )
    layer2_sample_rate: Mapped[float] = mapped_column(
        Float, default=0.0, nullable=False
    )
    cache_enabled: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )
    policy_version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    organization = relationship("Organization", back_populates="settings")
