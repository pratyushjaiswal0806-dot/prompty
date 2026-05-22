from __future__ import annotations

import math
from typing import Literal

try:
    import tiktoken
except ImportError:  # pragma: no cover - optional dependency
    tiktoken = None

TokenizerName = Literal["tiktoken", "approx"]


def approximate_token_count(text: str) -> int:
    if not text:
        return 0
    return max(1, math.ceil(len(text) / 4))


class TokenizerRouter:
    def count_tokens(self, text: str, provider: str, model: str) -> tuple[int, TokenizerName]:
        if provider.lower().startswith("openai") and tiktoken is not None:
            try:
                encoding = tiktoken.encoding_for_model(model)
            except KeyError:
                encoding = tiktoken.get_encoding("cl100k_base")
            return len(encoding.encode(text)), "tiktoken"
        return approximate_token_count(text), "approx"
