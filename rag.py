"""The chatbot's logic. It grows one stage at a time."""
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

from pypdf import PdfReader

PROJECT = Path(__file__).resolve().parent
MAX_PAGES = 100


# --- Settings -------------------------------------------------------------

@dataclass(frozen=True)
class Settings:
    pdf_path: Path
    min_score: float
    device: str
    threads: int


def read_settings(env: Mapping[str, str]) -> Settings:
    """Build settings from environment variables, filling in defaults."""
    raw_score = env.get("MIN_SCORE", "0.10")
    try:
        min_score = float(raw_score)
    except ValueError:
        min_score = None
    if min_score is None or not -1 <= min_score <= 1:
        raise ValueError(f"MIN_SCORE must be a number between -1 and 1, not {raw_score!r}.")
    return Settings(
        # Joining with an absolute PDF_PATH keeps the absolute path.
        pdf_path=PROJECT / env.get("PDF_PATH", "data/sample.pdf"),
        min_score=min_score,
        device=env.get("MODEL_DEVICE", "cpu"),
        threads=max(1, int(env.get("TORCH_THREADS", "4"))),
    )


# --- Stage 1: read the PDF ------------------------------------------------

def read_pages(path: Path) -> tuple[list[tuple[int, str]], list[int]]:
    """Return (page number, text) for pages with text, and the blank page numbers."""
    if not Path(path).is_file():
        raise ValueError(f"No PDF found at {path}")
    try:
        reader = PdfReader(path)
        page_count = len(reader.pages)
        if page_count <= MAX_PAGES:
            # split() + join collapses line breaks and repeated spaces.
            texts = [" ".join((page.extract_text() or "").split()) for page in reader.pages]
    except Exception as error:  # pypdf raises many types for damaged or locked files
        raise ValueError(f"Could not read {path} as a PDF: {error}") from error
    if page_count > MAX_PAGES:
        raise ValueError(f"{path} has {page_count} pages; the limit is {MAX_PAGES} pages.")

    pages = [(number, text) for number, text in enumerate(texts, start=1) if text]
    blank = [number for number, text in enumerate(texts, start=1) if not text]
    if not pages:
        raise ValueError(f"No readable text in {path}. Scanned pages need OCR first.")
    return pages, blank
