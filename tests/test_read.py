from pathlib import Path

import pytest
from fpdf import FPDF

from rag import read_pages, read_settings

PROJECT = Path(__file__).resolve().parents[1]


def make_pdf(path, page_texts):
    """Write a PDF with one page per string; an empty string makes a blank page."""
    pdf = FPDF()
    pdf.set_font("Helvetica", size=12)
    for text in page_texts:
        pdf.add_page()
        if text:
            pdf.multi_cell(0, 8, text)
    pdf.output(str(path))
    return path


def test_reads_pages_and_reports_blank(tmp_path):
    path = make_pdf(tmp_path / "three.pdf", ["Hello   World", "", "Bye"])
    assert read_pages(path) == ([(1, "Hello World"), (3, "Bye")], [2])


def test_missing_file(tmp_path):
    with pytest.raises(ValueError, match="nowhere.pdf"):
        read_pages(tmp_path / "nowhere.pdf")


def test_not_a_pdf(tmp_path):
    path = tmp_path / "notes.pdf"
    path.write_text("just some text")
    with pytest.raises(ValueError, match="notes.pdf"):
        read_pages(path)


def test_image_only_pdf(tmp_path):
    path = make_pdf(tmp_path / "scan.pdf", ["", ""])
    with pytest.raises(ValueError, match="No readable text"):
        read_pages(path)


def test_over_100_pages(tmp_path):
    path = make_pdf(tmp_path / "long.pdf", ["x"] * 101)
    with pytest.raises(ValueError, match="100 pages"):
        read_pages(path)


def test_settings_defaults():
    settings = read_settings({})
    assert settings.pdf_path == PROJECT / "data" / "sample.pdf"
    assert settings.min_score == 0.10
    assert settings.device == "cpu"
    assert settings.threads == 4


def test_relative_pdf_path_resolves_from_project():
    settings = read_settings({"PDF_PATH": "data/private/mine.pdf"})
    assert settings.pdf_path == PROJECT / "data" / "private" / "mine.pdf"


@pytest.mark.parametrize("value", ["2", "abc", "nan"])
def test_bad_min_score(value):
    with pytest.raises(ValueError, match="MIN_SCORE"):
        read_settings({"MIN_SCORE": value})
