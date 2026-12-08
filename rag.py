"""The chatbot's logic. It grows one stage at a time."""
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from pypdf import PdfReader

PROJECT = Path(__file__).resolve().parent
MAX_PAGES = 100
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHUNK_TOKENS = 180
OVERLAP_TOKENS = 30
MAX_MATCHES = 3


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


# --- Stage 2: split into chunks -------------------------------------------

def split_text(text: str, tokenizer, size: int = CHUNK_TOKENS,
               overlap: int = OVERLAP_TOKENS) -> list[str]:
    """Cut text into pieces of up to `size` tokens, repeating up to `overlap` of them.

    The tokenizer is only used to find where tokens start and end. The pieces are
    cut from the original text, so capitals and punctuation are unchanged, and cuts
    fall between words (unless a single word is longer than a whole piece).
    """
    if not 0 <= overlap < size:
        raise ValueError("Overlap must be at least 0 and smaller than the chunk size.")
    offsets = tokenizer(
        text, add_special_tokens=False, return_offsets_mapping=True, verbose=False,
    )["offset_mapping"]

    def starts_word(index: int) -> bool:
        position = offsets[index][0]
        return position == 0 or text[position - 1].isspace()

    chunks = []
    start = 0
    while start < len(offsets):
        end = min(start + size, len(offsets))
        if end < len(offsets):
            # Move the cut back to the start of the word it would split.
            cut = end
            while cut > start and not starts_word(cut):
                cut -= 1
            if cut > start:
                end = cut
        # From the first character of the first token to the end of the last one.
        chunks.append(text[offsets[start][0]:offsets[end - 1][1]])
        if end == len(offsets):
            break
        # Step back for the overlap, then forward to the next word start.
        following = max(end - overlap, start + 1)
        while following < end and not starts_word(following):
            following += 1
        start = following
    return chunks


def build_chunks(pages: list[tuple[int, str]], tokenizer) -> list[dict]:
    """Split each page separately, so every chunk belongs to exactly one page."""
    return [
        {"page": number, "text": chunk}
        for number, text in pages
        for chunk in split_text(text, tokenizer)
    ]


# --- Stage 3: search ------------------------------------------------------

def select_matches(vectors: np.ndarray, query: np.ndarray, cutoff: float,
                   limit: int = MAX_MATCHES) -> list[int]:
    """Indexes of the rows most similar to the query, best first.

    All vectors have length 1, so the dot product is the cosine similarity:
    1 means same direction, around 0 means unrelated.
    """
    scores = vectors @ query
    best_first = np.argsort(-scores, kind="stable")
    return [int(i) for i in best_first if scores[i] >= cutoff][:limit]


def load_embedder(threads: int):
    """Load the search model. Imported here so that tests start quickly."""
    import torch
    from sentence_transformers import SentenceTransformer

    torch.set_num_threads(threads)
    return SentenceTransformer(EMBED_MODEL, device="cpu")


class Searcher:
    """Turns the PDF into vectors once, then compares each question with them."""

    def __init__(self, settings: Settings, embedder=None):
        self.min_score = settings.min_score
        self.embedder = embedder if embedder is not None else load_embedder(settings.threads)
        pages, self.blank_pages = read_pages(settings.pdf_path)
        self.chunks = build_chunks(pages, self.embedder.tokenizer)
        # One row per chunk. This array is the whole "vector database".
        self.vectors = self.embedder.encode(
            [chunk["text"] for chunk in self.chunks],
            normalize_embeddings=True, show_progress_bar=False,
        )

    def _embed_question(self, question: str) -> np.ndarray:
        return self.embedder.encode(question, normalize_embeddings=True, show_progress_bar=False)

    def scores(self, question: str) -> np.ndarray:
        """Similarity of the question to every chunk, in chunk order."""
        return self.vectors @ self._embed_question(question)

    def retrieve(self, question: str) -> list[dict]:
        """The best chunks that reach the threshold, best first."""
        indexes = select_matches(self.vectors, self._embed_question(question), self.min_score)
        return [self.chunks[i] for i in indexes]
