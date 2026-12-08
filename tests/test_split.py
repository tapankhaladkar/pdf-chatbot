import re

import pytest

from rag import build_chunks, split_text


def word_tokenizer(text, **kwargs):
    """Stand-in for the real tokenizer: one token per word, with its position."""
    return {"offset_mapping": [(m.start(), m.end()) for m in re.finditer(r"\S+", text)]}


def piece_tokenizer(text, **kwargs):
    """Like a real tokenizer, splits long words into pieces (here, 3 characters)."""
    return {"offset_mapping": [
        (start, min(start + 3, word.end()))
        for word in re.finditer(r"\S+", text)
        for start in range(word.start(), word.end(), 3)
    ]}


def test_never_cuts_inside_a_word():
    text = "alpha bravo charlie delta echo foxtrot golf hotel"
    chunks = split_text(text, piece_tokenizer, size=5, overlap=2)
    words = text.split()
    assert all(word in words for chunk in chunks for word in chunk.split())
    assert {word for chunk in chunks for word in chunk.split()} == set(words)
    assert all(len(piece_tokenizer(chunk)["offset_mapping"]) <= 5 for chunk in chunks)


def test_word_longer_than_a_chunk_is_cut_but_kept():
    text = "abcdefghijklmnopqrstuvwxyz"
    chunks = split_text(text, piece_tokenizer, size=3, overlap=1)
    assert chunks[0] == "abcdefghi"
    assert chunks[-1].endswith("z")
    assert all(letter in "".join(chunks) for letter in text)


def test_chunks_are_exact_slices():
    text = "Open 09:00 to 17:00, Mon-Fri."
    chunks = split_text(text, word_tokenizer, size=3, overlap=1)
    assert all(chunk in text for chunk in chunks)
    assert chunks == ["Open 09:00 to", "to 17:00, Mon-Fri."]


def test_short_text_single_chunk():
    assert split_text("One two three", word_tokenizer, size=3, overlap=1) == ["One two three"]


def test_empty_text():
    assert split_text("", word_tokenizer) == []


def test_bad_overlap():
    with pytest.raises(ValueError, match="[Oo]verlap"):
        split_text("a b c", word_tokenizer, size=3, overlap=3)


def test_build_chunks_keeps_page():
    chunks = build_chunks([(1, "First page."), (2, "Second page.")], word_tokenizer)
    assert chunks == [
        {"page": 1, "text": "First page."},
        {"page": 2, "text": "Second page."},
    ]
