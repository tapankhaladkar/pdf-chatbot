"""Find the policy clauses that best match a question."""
import numpy as np

from policy import search_text

LIMIT = 5


class Searcher:
    """Turns every chunk into a vector once, then compares each question with them."""

    def __init__(self, chunks: list[dict], embedder, min_score: float):
        self.chunks, self.embedder, self.min_score = chunks, embedder, min_score
        # Equal-sized chunks, used as the baseline, have no section to add.
        self.vectors = self._embed(
            [search_text(c) if "id" in c else c["text"] for c in chunks])

    def _embed(self, texts):
        # Vectors of length 1, so that a dot product is the cosine similarity.
        return self.embedder.encode(texts, normalize_embeddings=True, show_progress_bar=False)

    def search(self, question: str) -> list[dict]:
        """Up to five chunks, best first, one per clause. Empty if none is close enough."""
        scores = self.vectors @ self._embed(question)
        order = [int(i) for i in np.argsort(-scores, kind="stable")]
        if not order or scores[order[0]] < self.min_score:
            return []
        best: dict = {}
        for index in order:
            # The first chunk of a clause to appear is its best one.
            best.setdefault(self.chunks[index].get("id", index), self.chunks[index])
        return list(best.values())[:LIMIT]
