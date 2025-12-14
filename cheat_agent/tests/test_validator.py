"""Tests for validator module."""
from cheat_agent.validator.pdf_validator import validate_pdf


def test_validate_missing_file(tmp_path):
    res = validate_pdf(str(tmp_path / "nope.pdf"), expected_pages=1)
    assert res["exists"] is False


def test_validate_with_expected(tmp_path):
    f = tmp_path / "d.pdf"
    f.write_bytes(b"%PDF-1.4\n")
    res = validate_pdf(str(f), expected_pages=3)
    assert res["exists"] is True
    assert res["pages"] == 3
