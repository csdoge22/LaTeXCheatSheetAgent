"""Prompt templates for LLM generation (stubs)."""

from typing import Dict


DEFAULT_PROMPT = (
    "Generate a concise LaTeX cheat sheet with the given title and items."
)


def build_prompt(spec: Dict) -> str:
    title = spec.get("title", "Cheat Sheet")
    items = spec.get("content", [])
    items_text = "\n".join(f"- {i}" for i in items)
    return f"{DEFAULT_PROMPT}\nTitle: {title}\nItems:\n{items_text}"


__all__ = ["build_prompt", "DEFAULT_PROMPT"]
