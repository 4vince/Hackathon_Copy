"""Unit tests for your decision logic."""

import pytest

from src.router.policy import should_escalate, select_model
from src.router.validators import is_valid_json, contains_code_block


class TestShouldEscalate:
    def test_low_confidence_escalates(self):
        assert should_escalate(confidence=0.3, estimated_tokens=100) is True

    def test_high_confidence_stays_local(self):
        assert should_escalate(confidence=0.9, estimated_tokens=100) is False

    def test_high_token_budget_escalates(self):
        assert should_escalate(confidence=0.9, estimated_tokens=10_000) is True

    def test_force_remote_always_escalates(self):
        assert should_escalate(confidence=0.99, estimated_tokens=10, force_remote=True) is True

    def test_edge_boundary(self):
        # Exactly at threshold — should escalate (confidence < threshold)
        assert should_escalate(confidence=0.7, estimated_tokens=100, force_remote=False) is False


class TestSelectModel:
    def test_select_local(self):
        model = select_model(confidence=0.9, estimated_tokens=100)
        assert "llama3.2" in model

    def test_select_remote(self):
        model = select_model(confidence=0.3, estimated_tokens=100)
        assert "fireworks" in model


class TestValidators:
    def test_is_valid_json_ok(self):
        assert is_valid_json('{"a": 1}') is True

    def test_is_valid_json_bad(self):
        assert is_valid_json("{bad}") is False

    def test_contains_code_block_true(self):
        assert contains_code_block("```python\nprint('hi')\n```") is True

    def test_contains_code_block_false(self):
        assert contains_code_block("No code here") is False
