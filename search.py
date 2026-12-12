"""Find the policy clauses that best match a question."""
import math
import re
from collections import Counter

import numpy as np

from policy import search_text

LIMIT = 5
# Below this similarity nothing is shown. It is the highest value that still showed
# clauses for every development question the policy settles (the lowest was 0.302).
MIN_SCORE = 0.30
# "Property Not Insured" and "Exclusions": the sections that take cover away.
LIMITING = {"IV", "V"}
WORD = re.compile(r"[a-z0-9]+")


def _words(text: str) -> list[str]:
    return WORD.findall(text.lower())


class Keywords:
    """BM25: a text scores for each word of the question it holds, more for rare words."""

    def __init__(self, texts: list[str], k1: float = 1.5, b: float = 0.75):
        self.counts = [Counter(_words(text)) for text in texts]
        lengths = np.array([sum(count.values()) for count in self.counts], dtype=float)
        # Long texts hold more words by chance, so their matches count for less.
        self.damping = k1 * (1 - b + b * lengths / max(lengths.mean() if texts else 0, 1))
        self.k1 = k1
        in_texts = Counter(word for count in self.counts for word in count)
        self.rarity = {word: math.log(1 + (len(texts) - n + 0.5) / (n + 0.5))
                       for word, n in in_texts.items()}

    def scores(self, question: str) -> np.ndarray:
        scores = np.zeros(len(self.counts))
        for word in set(_words(question)):
            if word in self.rarity:
                times = np.array([count[word] for count in self.counts], dtype=float)
                scores += self.rarity[word] * times * (self.k1 + 1) / (times + self.damping)
        return scores


def fuse(rankings: list[list[int]], k: int = 60) -> list[int]:
    """Reciprocal rank fusion: each list gives an item 1 / (k + its place); add them up."""
    points: dict[int, float] = {}
    for ranking in rankings:
        for place, item in enumerate(ranking, start=1):
            points[item] = points.get(item, 0.0) + 1 / (k + place)
    return sorted(points, key=lambda item: -points[item])


def _limits(chunk: dict) -> bool:
    return chunk.get("id", "").split(".")[0] in LIMITING


def _best_first(scores: np.ndarray) -> list[int]:
    return [int(i) for i in np.argsort(-scores, kind="stable")]


# The policy is American. A visitor may write the British spelling, which means the same
# to a person and almost nothing to the search model.
_SPELLINGS = {"mould": "mold", "moulds": "molds", "mouldy": "moldy", "jewellery": "jewelry",
              "storey": "story", "storeys": "stories"}


def us_spelling(text: str) -> str:
    """The question with whole British words swapped for the policy's spelling."""
    def swap(match: re.Match) -> str:
        word = match.group()
        new = _SPELLINGS.get(word.lower(), word)
        if new == word:
            return word
        return new.upper() if word.isupper() else new.capitalize() if word[0].isupper() else new
    return re.sub(r"[A-Za-z]+", swap, text)


class Searcher:
    """Turns every chunk into a vector once, then compares each question with them."""

    def __init__(self, chunks: list[dict], embedder, min_score: float,
                 keywords: bool = False, limit_rule: bool = False):
        self.chunks, self.embedder, self.min_score = chunks, embedder, min_score
        self.limit_rule = limit_rule
        # Equal-sized chunks, used as the baseline, have no section to add.
        texts = [search_text(c) if "id" in c else c["text"] for c in chunks]
        self.vectors = self._embed(texts)
        self.keywords = Keywords(texts) if keywords else None

    def _embed(self, texts):
        # Vectors of length 1, so that a dot product is the cosine similarity.
        return self.embedder.encode(texts, normalize_embeddings=True, show_progress_bar=False)

    def search(self, question: str) -> list[dict]:
        """Up to five chunks, best first, one per clause. Empty if none is close enough.

        With `limit_rule`, one of them is always a clause that takes cover away.
        """
        scores = self.vectors @ self._embed(us_spelling(question))
        order = _best_first(scores)
        # Only the meaning score decides whether anything is close enough to show.
        if not order or scores[order[0]] < self.min_score:
            return []
        if self.keywords:
            words = self.keywords.scores(question)
            # Chunks that share no word with the question get no keyword place.
            order = fuse([order, [i for i in _best_first(words) if words[i] > 0]])
        best: dict = {}
        for index in order:
            # The first chunk of a clause to appear is its best one.
            best.setdefault(self.chunks[index].get("id", index), self.chunks[index])
        ranked = list(best.values())
        results = ranked[:LIMIT]
        if self.limit_rule and not any(map(_limits, results)):
            limiting = next(filter(_limits, ranked), None)
            if limiting:
                results = [*results[:LIMIT - 1], limiting]
        return results
