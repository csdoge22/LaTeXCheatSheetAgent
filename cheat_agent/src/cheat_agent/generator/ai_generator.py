"""LLM-backed content generation (stub).

This module provides a small, testable stub for generating LaTeX content.
"""
from __future__ import annotations

from typing import Dict
import textwrap


def generate(spec: Dict) -> str:
    """Generate LaTeX source based on a spec.

    This is a simple stub used for tests and local runs. Replace with
    an API-backed implementation when integrating a real LLM.
    """
    title = spec.get("title", "Cheat Sheet")
    content = spec.get("content", ["Item 1", "Item 2"]) 
    body = "\\\n".join(f"\\item {x}" for x in content)
    latex = textwrap.dedent(f"""
    % Auto-generated LaTeX
    \\documentclass{{article}}
    \\begin{{document}}
    \\section*{{{title}}}
    \\begin{{itemize}}
    {body}
    \\end{{itemize}}
    \\end{{document}}
    """)
    return latex


__all__ = ["generate"]
