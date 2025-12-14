"""Tests for refiner module."""
from cheat_agent.refiner.refiner import refine


def test_refine_appends_feedback():
    src = "\\documentclass{article}\\begin{document}x\\end{document}"
    out = refine(src, feedback="Please shorten")
    assert "% Refinement feedback:" in out
