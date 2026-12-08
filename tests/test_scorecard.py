import json

from rag import PROJECT, UNKNOWN, read_pages, read_settings
from scorecard import score

ASKED = {"question": "Spell check key?", "answerable": True, "expect": ["F7", "Tools > Spelling"]}
NOT_IN_GUIDE = {"question": "Pivot table?", "answerable": False, "expect": []}


def result(answer, *passages):
    return {"answer": answer, "sources": [{"page": 1, "text": text} for text in passages]}


def test_found_and_right_ignore_case():
    outcome = score(ASKED, result("Press f7.", "Nothing here.", "choose tools > spelling"))
    assert outcome == {"found": True, "right": True}


def test_right_passage_but_wrong_answer():
    outcome = score(ASKED, result("Press F1.", "Press F7 on the keyboard."))
    assert outcome == {"found": True, "right": False}


def test_wrong_passages_but_right_answer():
    outcome = score(ASKED, result("Press F7.", "Something else."))
    assert outcome == {"found": False, "right": True}


def test_refusing_an_answerable_question_is_wrong():
    assert score(ASKED, result(UNKNOWN)) == {"found": False, "right": False}


def test_unanswerable_is_right_only_when_refused():
    assert score(NOT_IN_GUIDE, result(UNKNOWN, "Anything.")) == {"found": False, "right": True}
    assert score(NOT_IN_GUIDE, result("Choose Data > Pivot Table.")) == {"found": False, "right": False}


def test_question_set_matches_the_guide():
    entries = json.loads((PROJECT / "data" / "guide_questions.json").read_text(encoding="utf-8"))
    pages, _ = read_pages(read_settings({}).pdf_path)
    guide = " ".join(text for _, text in pages).lower()

    answerable = [entry for entry in entries if entry["answerable"]]
    others = [entry for entry in entries if not entry["answerable"]]
    assert (len(answerable), len(others)) == (12, 5)
    for entry in answerable:
        assert entry["expect"], entry["question"]
        for expected in entry["expect"]:
            assert expected.lower() in guide, (entry["question"], expected)
    assert all(entry["expect"] == [] for entry in others)
    assert any("Calc" in entry["question"] for entry in others)
