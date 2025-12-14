"""Tests for generator module (basic smoke tests)."""
from cheat_agent.generator.ai_generator import generate


def test_generate_contains_documentclass():
    spec = {"title": "T", "content": ["a", "b"]}
    out = generate(spec)
    assert "\\documentclass" in out
