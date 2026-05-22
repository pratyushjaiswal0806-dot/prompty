from app.analysis.tokenizer import TokenizerRouter


def test_tokenizer_router_fallback_for_unknown_provider():
    router = TokenizerRouter()
    tokens, tokenizer = router.count_tokens("hello world", "custom", "model-x")
    assert tokens > 0
    assert tokenizer == "approx"


def test_tokenizer_router_openai_returns_tokens():
    router = TokenizerRouter()
    tokens, tokenizer = router.count_tokens(
        "hello world", "openai", "gpt-4o-mini")
    assert tokens > 0
    assert tokenizer in {"tiktoken", "approx"}
