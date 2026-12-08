import pytest

from rag import SYSTEM_PROMPT, UNKNOWN, answer_question, build_messages, clean_question

SOURCES = [{"page": 1, "text": "Open on Saturday."}, {"page": 2, "text": "Puncture GBP 12."}]


def test_rejects_blank_and_long():
    for bad in ["   ", "a" * 1001]:
        with pytest.raises(ValueError, match="1 to 1000"):
            clean_question(bad)
    assert clean_question("  " + "a" * 1000 + "  ") == "a" * 1000


def test_no_sources_skips_model():
    calls = []
    result = answer_question("Hello?", lambda q: [], lambda q, s: calls.append(q) or "text")
    assert result == {"answer": UNKNOWN, "sources": []}
    assert calls == []


def test_model_answer_is_returned_with_sources():
    result = answer_question("  Price? ", lambda q: SOURCES, lambda q, s: f" {q} GBP 12 ")
    assert result == {"answer": "Price? GBP 12", "sources": SOURCES}


def test_empty_output_becomes_unknown():
    result = answer_question("Price?", lambda q: SOURCES, lambda q, s: "  ")
    assert result == {"answer": UNKNOWN, "sources": SOURCES}


def test_messages_contain_sources():
    system, user = build_messages("How much?", SOURCES)
    assert (system["role"], user["role"]) == ("system", "user")
    assert UNKNOWN in system["content"]
    for expected in ["Open on Saturday.", "Puncture GBP 12.", "page 1", "page 2", "How much?"]:
        assert expected in user["content"]


def test_wording_is_about_the_guide():
    assert UNKNOWN == "I couldn't find that in the guide. Please check the guide itself."
    for text in (UNKNOWN, SYSTEM_PROMPT):
        assert "business" not in text.lower()
    assert "user guide" in SYSTEM_PROMPT
