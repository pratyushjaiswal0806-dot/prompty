from datetime import datetime
from uuid import uuid4

from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    JSON,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class RequestTrace(Base):
    __tablename__ = "request_traces"
    __table_args__ = (
        Index("ix_request_traces_org_created",
              "organization_id", "created_at"),
        Index("ix_request_traces_project_created", "project_id", "created_at"),
    )

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid4()))
    organization_id: Mapped[str] = mapped_column(
        ForeignKey("organizations.id"), nullable=False
    )
    project_id: Mapped[str] = mapped_column(
        ForeignKey("projects.id"), nullable=False)
    provider: Mapped[str | None] = mapped_column(String(64))
    model: Mapped[str | None] = mapped_column(String(128))
    mode: Mapped[str | None] = mapped_column(String(64))
    session_id: Mapped[str | None] = mapped_column(String(128))
    original_token_count: Mapped[int | None] = mapped_column(Integer)
    optimized_token_count: Mapped[int | None] = mapped_column(Integer)
    total_tokens: Mapped[int | None] = mapped_column(Integer)
    pinned_tokens: Mapped[int | None] = mapped_column(Integer)
    target_token_budget: Mapped[int | None] = mapped_column(Integer)
    budget_utilization: Mapped[float | None] = mapped_column(Float)
    tokenizer: Mapped[str | None] = mapped_column(String(32))
    total_cost: Mapped[float | None] = mapped_column(Float)
    warnings: Mapped[list[str] | None] = mapped_column(JSON)
    cache_status: Mapped[str | None] = mapped_column(String(64))
    evaluation_status: Mapped[str | None] = mapped_column(String(64))
    zero_retention: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    components = relationship("PromptComponent", back_populates="trace")
