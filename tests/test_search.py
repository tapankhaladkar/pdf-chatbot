import numpy as np

from rag import Searcher, read_settings, select_matches


def test_orders_and_cuts():
    vectors = np.array([[1.0, 0.0], [0.0, 1.0], [0.6, 0.8]])
    assert select_matches(vectors, np.array([1.0, 0.0]), cutoff=0.5) == [0, 2]


def test_limit():
    vectors = np.array([[1.0, 0.0]] * 4)
    assert len(select_matches(vectors, np.array([1.0, 0.0]), cutoff=0.5)) == 3


def test_no_match():
    vectors = np.array([[0.6, 0.8]])
    assert select_matches(vectors, np.array([1.0, 0.0]), cutoff=0.9) == []


class KeywordEmbedder:
    """Stand-in for the embedding model: one direction per topic word."""

    def tokenizer(self, text, **kwargs):
        import re
        return {"offset_mapping": [(m.start(), m.end()) for m in re.finditer(r"\S+", text)]}

    def encode(self, texts, **kwargs):
        def vector(text):
            return [float("hours" in text.lower()), float("price" in text.lower()), 0.0]
        return np.array(vector(texts) if isinstance(texts, str) else [vector(t) for t in texts])


def test_searcher_returns_best_chunk_with_its_page(tmp_path):
    from test_read import make_pdf

    path = make_pdf(tmp_path / "shop.pdf", ["Opening hours are nine to five.", "Price list."])
    searcher = Searcher(read_settings({"PDF_PATH": str(path)}), embedder=KeywordEmbedder())

    assert searcher.retrieve("What is the price?") == [{"page": 2, "text": "Price list."}]
    assert searcher.scores("What is the price?").tolist() == [0.0, 1.0]
    assert searcher.retrieve("Tell me a joke") == []
