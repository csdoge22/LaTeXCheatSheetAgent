"""LaTeX -> PDF compilation helpers (stub).

This module provides a lightweight compiler stub for tests. It writes a
placeholder PDF when asked to compile LaTeX source. Replace with a real
call to `pdflatex` or a LaTeX engine when integrating for real.
"""
from __future__ import annotations

from pathlib import Path
from typing import Union


def compile_latex(latex_source: str, output_pdf: Union[str, Path]) -> bool:
    """Pretend to compile LaTeX to PDF by writing a small PDF header.

    Returns True on success and writes a minimal PDF header to `output_pdf`.
    """
    out = Path(output_pdf)
    out.parent.mkdir(parents=True, exist_ok=True)
    # Minimal PDF file header bytes (not a real full PDF, but adequate for tests)
    pdf_bytes = b"%PDF-1.4\n%\xE2\xE3\xCF\xD3\n1 0 obj\n<< /Type /Catalog >>\nendobj\n%%EOF\n"
    out.write_bytes(pdf_bytes)
    return True


__all__ = ["compile_latex"]
