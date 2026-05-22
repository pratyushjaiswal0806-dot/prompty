from __future__ import annotations

from typing import Optional

PRICING_PER_1K = {
    "openai": {
        "gpt-4o-mini": 0.15,
        "gpt-4o": 5.0,
    }
}


def get_input_cost_per_1k(provider: str, model: str) -> Optional[float]:
    provider_key = provider.lower()
    model_key = model.lower()
    return PRICING_PER_1K.get(provider_key, {}).get(model_key)


def estimate_cost(provider: str, model: str, tokens: int) -> Optional[float]:
    cost_per_1k = get_input_cost_per_1k(provider, model)
    if cost_per_1k is None:
        return None
    return (tokens / 1000.0) * cost_per_1k
