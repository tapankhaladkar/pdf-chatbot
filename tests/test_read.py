from pathlib import Path

import pytest
from fpdf import FPDF
from pypdf import PdfWriter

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


def label_pages(path, **label):
    """Give a PDF's pages their own numbering, as books often do."""
    writer = PdfWriter(clone_from=path)
    writer.set_page_label(0, len(writer.pages) - 1, **label)
    writer.write(path)
    return path


def test_pages_are_numbered_by_their_labels(tmp_path):
    path = make_pdf(tmp_path / "chapter.pdf", ["One", "", "Three"])
    label_pages(path, style="/D", start=53)
    assert read_pages(path) == ([(53, "One"), (55, "Three")], [54])


def test_labels_that_are_not_numbers_are_kept_as_written(tmp_path):
    path = make_pdf(tmp_path / "preface.pdf", ["One", "Two"])
    label_pages(path, style="/r")
    assert read_pages(path)[0] == [("i", "One"), ("ii", "Two")]


def test_repeated_labels_fall_back_to_positions(tmp_path):
    path = make_pdf(tmp_path / "repeats.pdf", ["One", "Two"])
    writer = PdfWriter(clone_from=path)
    for index in (0, 1):
        writer.set_page_label(index, index, style="/D", start=1)
    writer.write(path)
    assert read_pages(path)[0] == [(1, "One"), (2, "Two")]


def test_default_guide_is_the_committed_chapter():
    pages, blank = read_pages(read_settings({}).pdf_path)
    assert [number for number, _ in pages] == list(range(53, 96))
    assert blank == []


def test_settings_defaults():
    settings = read_settings({})
    assert settings.pdf_path == PROJECT / "data" / "guide.pdf"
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
