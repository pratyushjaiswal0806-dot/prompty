from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


Role = Literal["system", "user", "assistant", "tool"]


class Message(BaseModel):
    role: Role
    content: str
    metadata: dict[str, Any] | None = None


class RagChunk(BaseModel):
    content: str
    source: str | None = None
    metadata: dict[str, Any] | None = None


class ToolDefinition(BaseModel):
    name: str
    description: str | None = None
    schema: dict[str, Any] | None = None
    metadata: dict[str, Any] | None = None


class AnalyzeRequest(BaseModel):
    provider: str
    model: str
    messages: list[Message]
    rag_chunks: list[RagChunk] = Field(default_factory=list)
    tools: list[ToolDefinition] = Field(default_factory=list)
    session_id: str | None = None
    target_token_budget: int | None = Field(default=None, ge=1)


class AnalyzeComponent(BaseModel):
    component_type: str
    tokens: int
    cost: float | None
    pinned: bool
    source: str | None = None


class AnalyzeResponse(BaseModel):
    trace_id: str
    total_tokens: int
    pinned_tokens: int
    target_token_budget: int | None
    budget_utilization: float | None
    warnings: list[str]
    component_counts: dict[str, int]
    components: list[AnalyzeComponent]
    total_cost: float | None
    tokenizer: str
