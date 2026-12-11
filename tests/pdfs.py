"""A tiny PDF writer for tests."""
from fpdf import FPDF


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
