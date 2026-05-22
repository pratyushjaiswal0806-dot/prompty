import hashlib
import secrets
from typing import Iterable

DEFAULT_SCOPE_SET = {"analyze", "compile", "admin", "read_metrics"}


def generate_api_key(prefix: str = "pc_dev_") -> str:
    return f"{prefix}{secrets.token_urlsafe(32)}"


def get_key_prefix(raw_key: str, prefix_length: int) -> str:
    return raw_key[:prefix_length]


def hash_api_key(raw_key: str, pepper: str) -> str:
    payload = f"{pepper}{raw_key}".encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def normalize_scopes(scopes: Iterable[str]) -> list[str]:
    return sorted({scope.strip() for scope in scopes if scope and scope.strip()})


def validate_scopes(scopes: Iterable[str]) -> list[str]:
    normalized = normalize_scopes(scopes)
    invalid = [scope for scope in normalized if scope not in DEFAULT_SCOPE_SET]
    if invalid:
        raise ValueError(f"Invalid scopes: {', '.join(invalid)}")
    return normalized
