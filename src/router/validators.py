"""Regex, schema, and structural format checks.

Validators inspect task inputs and outputs to determine whether the local
model's response is acceptable or should be re-routed.
"""

import re
from typing import Any


def is_valid_json(text: str) -> bool:
    """Return True if *text* is parseable JSON."""
    import json
    try:
        json.loads(text)
        return True
    except (json.JSONDecodeError, TypeError):
        return False


def contains_code_block(text: str) -> bool:
    """Detect the presence of a fenced code block."""
    return bool(re.search(r"```[\w]*\n", text))


def is_safe_html(text: str) -> bool:
    """Reject obvious XSS patterns (very basic check)."""
    dangerous = re.findall(r"<script[^>]*>|on\w+\s*=|javascript\s*:", text, re.I)
    return len(dangerous) == 0


def validate_output_format(expected_schema: dict[str, type], actual: dict[str, Any]) -> bool:
    """Structural check: every expected key exists and is of the right type."""
    for key, expected_type in expected_schema.items():
        if key not in actual:
            return False
        if not isinstance(actual[key], expected_type):
            return False
    return True
