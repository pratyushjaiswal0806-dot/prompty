import re
from typing import Any

PIN_PATTERN = re.compile(r"@pin\b", re.IGNORECASE)


def is_pinned(text: str, metadata: dict[str, Any] | None) -> bool:
    if text and PIN_PATTERN.search(text):
        return True
    if not metadata:
        return False
    for key in ("pin", "pinned", "is_pinned"):
        value = metadata.get(key)
        if isinstance(value, bool) and value:
            return True
    return False
