"""Tests for compiler module."""
from pathlib import Path

from cheat_agent.compiler.latex_compiler import compile_latex


def test_compile_writes_pdf(tmp_path):
    latex = "\\documentclass{article}\\begin{document}Hi\\end{document}"
    out = tmp_path / "out.pdf"
    ok = compile_latex(latex, out)
    assert ok is True
    assert out.exists()
