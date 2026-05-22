from app.analysis.segments import parse_segments
from app.schemas.analyze import AnalyzeRequest, Message, RagChunk, ToolDefinition


def test_segment_parser_with_rag_and_tools():
    request = AnalyzeRequest(
        provider="openai",
        model="gpt-4o-mini",
        messages=[
            Message(role="system", content="system @pin"),
            Message(role="user", content="hello"),
        ],
        rag_chunks=[RagChunk(content="rag context", metadata={"pin": True})],
        tools=[ToolDefinition(name="lookup", description="tool desc")],
    )

    segments = parse_segments(request)
    component_types = [segment.component_type for segment in segments]

    assert component_types == ["system", "user", "rag", "schema"]
    assert segments[0].pinned is True
    assert segments[2].pinned is True
