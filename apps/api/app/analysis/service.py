from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.analysis.pricing import estimate_cost
from app.analysis.segments import Segment, parse_segments
from app.analysis.tokenizer import TokenizerRouter
from app.core.settings import get_settings
from app.models import PromptComponent, RequestTrace
from app.schemas.analyze import AnalyzeComponent, AnalyzeRequest, AnalyzeResponse


def build_warning_list(
    *,
    used_approx: bool,
    missing_pricing: bool,
    total_tokens: int,
    pinned_tokens: int,
    target_budget: int | None,
) -> list[str]:
    warnings: list[str] = []
    if used_approx:
        warnings.append("Tokenizer fallback used; counts are approximate.")
    if missing_pricing:
        warnings.append(
            "Pricing not configured for provider/model; cost is omitted.")
    if target_budget:
        if total_tokens > target_budget:
            warnings.append("Total tokens exceed target budget.")
        if pinned_tokens > target_budget:
            warnings.append("Pinned tokens exceed target budget.")
    return warnings


def analyze_prompt(
    *,
    request: AnalyzeRequest,
    organization_id: str,
    project_id: str,
    db: Session,
) -> AnalyzeResponse:
    settings = get_settings()
    segments = parse_segments(request)
    router = TokenizerRouter()

    components: list[AnalyzeComponent] = []
    component_payloads: list[tuple[Segment, int, str, float | None]] = []
    component_counts: Counter[str] = Counter()
    total_tokens = 0
    pinned_tokens = 0
    total_cost = 0.0
    missing_pricing = False
    used_approx = False
    tokenizer_used: str | None = None

    for segment in segments:
        token_count, tokenizer_name = router.count_tokens(
            segment.content, request.provider, request.model
        )
        tokenizer_used = tokenizer_used or tokenizer_name
        used_approx = used_approx or tokenizer_name == "approx"
        cost = estimate_cost(request.provider, request.model, token_count)
        if cost is None:
            missing_pricing = True
        else:
            total_cost += cost

        component_counts[segment.component_type] += 1
        total_tokens += token_count
        if segment.pinned:
            pinned_tokens += token_count

        components.append(
            AnalyzeComponent(
                component_type=segment.component_type,
                tokens=token_count,
                cost=cost,
                pinned=segment.pinned,
                source=segment.source,
            )
        )

        component_payloads.append((segment, token_count, tokenizer_name, cost))

    budget_utilization = (
        total_tokens / request.target_token_budget
        if request.target_token_budget
        else None
    )
    warnings = build_warning_list(
        used_approx=used_approx,
        missing_pricing=missing_pricing,
        total_tokens=total_tokens,
        pinned_tokens=pinned_tokens,
        target_budget=request.target_token_budget,
    )
    tokenizer_value = tokenizer_used or "approx"

    trace = RequestTrace(
        organization_id=organization_id,
        project_id=project_id,
        provider=request.provider,
        model=request.model,
        mode="analyze",
        session_id=request.session_id,
        original_token_count=total_tokens,
        total_tokens=total_tokens,
        pinned_tokens=pinned_tokens,
        target_token_budget=request.target_token_budget,
        budget_utilization=budget_utilization,
        tokenizer=tokenizer_value,
        total_cost=None if missing_pricing else total_cost,
        warnings=warnings,
        cache_status="disabled",
        evaluation_status=None,
        zero_retention=False,
        created_at=datetime.now(timezone.utc),
    )

    db.add(trace)
    db.flush()

    for segment, token_count, tokenizer_name, cost in component_payloads:
        raw_text = segment.content if settings.store_raw_prompts else None
        db.add(
            PromptComponent(
                trace_id=trace.id,
                organization_id=organization_id,
                project_id=project_id,
                component_type=segment.component_type,
                source=segment.source,
                token_count=token_count,
                pinned=segment.pinned,
                cost=cost,
                tokenizer=tokenizer_name,
                raw_text=raw_text,
            )
        )

    db.commit()
    db.refresh(trace)

    return AnalyzeResponse(
        trace_id=trace.id,
        total_tokens=total_tokens,
        pinned_tokens=pinned_tokens,
        target_token_budget=request.target_token_budget,
        budget_utilization=budget_utilization,
        warnings=warnings,
        component_counts=dict(component_counts),
        components=components,
        total_cost=None if missing_pricing else total_cost,
        tokenizer=tokenizer_value,
    )
