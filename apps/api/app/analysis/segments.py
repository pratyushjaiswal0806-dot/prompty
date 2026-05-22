from dataclasses import dataclass

from app.analysis.pin import is_pinned
from app.schemas.analyze import AnalyzeRequest, RagChunk, ToolDefinition


@dataclass(frozen=True)
class Segment:
    component_type: str
    content: str
    pinned: bool
    source: str | None = None


def _rag_source(chunk: RagChunk) -> str | None:
    if chunk.source:
        return chunk.source
    if chunk.metadata and isinstance(chunk.metadata.get("source"), str):
        return chunk.metadata.get("source")
    return None


def _tool_payload(tool: ToolDefinition) -> str:
    parts: list[str] = [tool.name]
    if tool.description:
        parts.append(tool.description)
    if tool.schema:
        parts.append(str(tool.schema))
    return "\n".join(parts)


def parse_segments(request: AnalyzeRequest) -> list[Segment]:
    segments: list[Segment] = []

    for message in request.messages:
        pinned = is_pinned(message.content, message.metadata)
        segments.append(
            Segment(
                component_type=message.role,
                content=message.content,
                pinned=pinned,
                source=message.role,
            )
        )

    for chunk in request.rag_chunks or []:
        pinned = is_pinned(chunk.content, chunk.metadata)
        segments.append(
            Segment(
                component_type="rag",
                content=chunk.content,
                pinned=pinned,
                source=_rag_source(chunk),
            )
        )

    for tool in request.tools or []:
        content = _tool_payload(tool)
        pinned = is_pinned(content, tool.metadata)
        segments.append(
            Segment(
                component_type="schema",
                content=content,
                pinned=pinned,
                source=tool.name,
            )
        )

    return segments
