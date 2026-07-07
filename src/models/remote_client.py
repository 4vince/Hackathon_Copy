"""(Fireworks teammate) API connector & token tracker.

Handles communication with the remote (Fireworks) model, tracks token usage,
and accumulates cost metrics for evaluation.
"""

import json
from typing import Any

import requests

from config.settings import FIREWORKS_API_KEY, REMOTE_MODEL_NAME


class RemoteClient:
    """Wrapper around the Fireworks AI inference API."""

    def __init__(self, api_key: str = FIREWORKS_API_KEY, model: str = REMOTE_MODEL_NAME) -> None:
        if not api_key:
            raise ValueError("FIREWORKS_API_KEY is not set")
        self.api_key = api_key
        self.model = model
        self._endpoint = "https://api.fireworks.ai/inference/v1/completions"
        self._total_tokens: int = 0
        self._request_count: int = 0

    def generate(self, prompt: str, **kwargs: Any) -> dict[str, Any]:
        """Send a completion request and return the response."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "prompt": prompt,
            "max_tokens": 1024,
            **kwargs,
        }
        resp = requests.post(self._endpoint, json=payload, headers=headers, timeout=120)
        resp.raise_for_status()
        data: dict[str, Any] = resp.json()

        # Track token usage
        usage = data.get("usage", {})
        self._total_tokens += usage.get("total_tokens", 0)
        self._request_count += 1

        return data

    @property
    def total_tokens_used(self) -> int:
        return self._total_tokens

    @property
    def request_count(self) -> int:
        return self._request_count

    def reset_stats(self) -> None:
        self._total_tokens = 0
        self._request_count = 0
