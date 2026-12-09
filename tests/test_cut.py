import pytest
from pypdf import PdfReader
from test_read import make_pdf

from scripts.cut_chapter import cut_pages


@pytest.fixture
def book(tmp_path):
    return make_pdf(tmp_path / "book.pdf", [f"Page {number}" for number in range(1, 6)])


def test_keeps_the_inclusive_range(book, tmp_path):
    output = tmp_path / "out" / "chapter.pdf"
    assert cut_pages(book, 2, 4, output) == 3
    texts = [page.extract_text().strip() for page in PdfReader(output).pages]
    assert texts == ["Page 2", "Page 3", "Page 4"]


def test_pages_keep_their_numbers_from_the_book(book, tmp_path):
    cut_pages(book, 2, 4, tmp_path / "chapter.pdf")
    assert PdfReader(tmp_path / "chapter.pdf").page_labels == ["2", "3", "4"]


def test_images_are_left_out(tmp_path):
    from fpdf import FPDF
    from PIL import Image

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.cell(0, 10, "Caption text")
    pdf.image(Image.new("RGBA", (40, 40), (255, 0, 0, 128)), x=10, y=30)
    pdf.output(str(tmp_path / "pictured.pdf"))
    assert len(PdfReader(tmp_path / "pictured.pdf").pages[0].images) == 1

    cut_pages(tmp_path / "pictured.pdf", 1, 1, tmp_path / "plain.pdf")

    reader = PdfReader(tmp_path / "plain.pdf")
    assert len(reader.pages[0].images) == 0
    assert reader.pages[0].extract_text().strip() == "Caption text"
    # Not even an unreferenced copy of the picture is left inside the file.
    assert b"/Subtype /Image" not in (tmp_path / "plain.pdf").read_bytes()


def test_pages_sharing_one_image_list_have_nothing_left_dangling(tmp_path):
    from fpdf import FPDF
    from PIL import Image
    from pypdf import PdfWriter
    from pypdf.generic import NameObject

    pdf = FPDF()
    for colour in ("red", "blue"):
        pdf.add_page()
        pdf.image(Image.new("RGB", (40, 40), colour), x=10, y=30)
    pdf.output(str(tmp_path / "pictured.pdf"))
    writer = PdfWriter(clone_from=tmp_path / "pictured.pdf")
    shared = writer._add_object(writer.pages[0]["/Resources"].get_object())
    for page in writer.pages:
        page[NameObject("/Resources")] = shared
    writer.write(tmp_path / "shared.pdf")

    cut_pages(tmp_path / "shared.pdf", 1, 2, tmp_path / "plain.pdf")

    for page in PdfReader(tmp_path / "plain.pdf").pages:
        names = page["/Resources"].get("/XObject") or {}
        drawn = [args[0] for args, op in page.get_contents().operations if op == b"Do"]
        assert [name for name in drawn if name not in names] == []
    # Nothing unreferenced is left behind either: no picture data at all.
    assert b"/Subtype /Image" not in (tmp_path / "plain.pdf").read_bytes()


@pytest.mark.parametrize("first, last", [(0, 2), (4, 2), (2, 9)])
def test_bad_range(book, tmp_path, first, last):
    with pytest.raises(ValueError, match="pages"):
        cut_pages(book, first, last, tmp_path / "chapter.pdf")
    assert not (tmp_path / "chapter.pdf").exists()
