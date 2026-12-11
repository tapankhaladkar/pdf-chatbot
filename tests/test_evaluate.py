import json
from collections import Counter

import pytest

from evaluate import explanation_report, needed_found, report_path, tally
from policy import POLICY_PDF, PROJECT, Clause, parse_clauses, read_policy
from rag import CHAT_MODEL, EXPLAIN_FAILED, UNKNOWN

CLAUSES = [
    Clause("V.D.4", "Exclusions", "", "Water, moisture, mildew, or mold damage that results primarily", 163),
    Clause("V.C.1", "Exclusions", "We do not insure for loss caused directly by earth movement", "Earthquake;", 163),
    Clause("VII.M", "General Conditions", "", "Appraisal If you and we fail to agree on value", 167),
    Clause("VII.M.1", "General Conditions", "Each party will:", "Pay its own appraiser; and", 167),
]


def found(needed, *result_ids):
    return needed_found({"needed": needed}, [{"id": i} for i in result_ids], CLAUSES)


def test_same_child_or_parent_id_counts():
    assert found(["V.D.4"], "V.D.4")
    assert found(["V.C"], "V.C.1")
    assert found(["V.C.1"], "V.C")  # a short lettered part is shown whole


def test_a_similar_looking_id_does_not_count():
    assert not found(["V.D.4"], "V.D.40")


def test_a_long_introduction_does_not_stand_for_its_items():
    assert not found(["VII.M.1"], "VII.M")


def test_every_needed_clause_must_be_shown():
    assert not found(["V.D.4", "V.C"], "V.D.4")
    assert found(["V.D.4", "V.C"], "V.C", "V.D.4")


def test_a_result_without_an_id_counts_by_the_clause_opening_words():
    split = {"text": "... 4. Water, moisture, mil -dew, or mold damage that results primarily from"}
    assert needed_found({"needed": ["V.D.4"]}, [split], CLAUSES)
    assert needed_found({"needed": ["V.C"]},
                        [{"text": "C. We do not insure for loss caused directly by earth movement"}], CLAUSES)
    assert not needed_found({"needed": ["V.D.4"]}, [{"text": "mold damage is mentioned"}], CLAUSES)


# --- The question files -----------------------------------------------------

def load(name):
    return json.loads((PROJECT / "data" / name).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def ids():
    return [clause.id for clause in parse_clauses(read_policy(POLICY_PDF))]


def by_section(entries):
    sections = Counter(e["needed"][0].split(".")[0] for e in entries if e["settled"])
    sections["VII or VIII"] = sections.pop("VII", 0) + sections.pop("VIII", 0)
    return sections


@pytest.mark.parametrize("name", ["test_questions.json", "test_questions_heldout.json"])
def test_every_needed_clause_exists(name, ids):
    for entry in load(name):
        assert bool(entry["needed"]) == entry["settled"], entry
        for needed in entry["needed"]:
            assert any(i == needed or i.startswith(needed + ".") for i in ids), (needed, entry)


def test_development_set_covers_the_sections():
    entries = load("test_questions.json")
    sections = by_section(entries)
    assert sum(e["settled"] for e in entries) == 22
    assert sum(not e["settled"] for e in entries) == 5
    for section, least in [("V", 8), ("IV", 4), ("III", 4), ("II", 2), ("VI", 1), ("VII or VIII", 3)]:
        assert sections[section] >= least, section


def test_held_out_set_covers_the_sections():
    entries = load("test_questions_heldout.json")
    assert sum(not e["settled"] for e in entries) == 3
    assert by_section(entries) == {"V": 4, "IV": 2, "III": 2, "II": 1, "VI": 1, "VII or VIII": 2}


def test_no_question_is_in_both_sets():
    both = [e["question"].lower() for name in ("test_questions.json", "test_questions_heldout.json")
            for e in load(name)]
    assert len(both) == len(set(both))


def test_tally_counts_found_and_refused():
    entries = [
        {"question": "mold?", "needed": ["V.D.4"], "settled": True},
        {"question": "quake?", "needed": ["V.C"], "settled": True},
        {"question": "weather?", "needed": [], "settled": False},
        {"question": "gym?", "needed": [], "settled": False},
    ]
    results = {"mold?": [{"id": "V.D.4"}], "gym?": [{"id": "V.D.4"}]}
    assert tally(entries, lambda question: results.get(question, []), CLAUSES) == {
        "found": 1, "settled": 2, "refused": 1, "uncovered": 2, "missed": ["quake?"]}


def test_the_explanation_report_has_an_empty_mark_column():
    entries = [{"question": "Is mold | damp covered?", "needed": ["V.D.4"], "settled": True},
               {"question": "weather?", "needed": [], "settled": False}]
    shown = {"id": "V.D.4", "section": "Exclusions", "lead_in": "We do not insure for:",
             "text": "Mold damage.", "page": 163}
    found = {"Is mold | damp covered?": [shown], "weather?": []}
    text = explanation_report(entries, found.__getitem__, lambda q, chunks: "No,\nit is not.",
                              CLAUSES)
    assert "| 1 | Is mold \\| damp covered? | yes | V.D.4 | No, it is not. |  |" in text
    assert f"| 2 | weather? | not covered | none | {UNKNOWN} |  |" in text
    for expected in ["**V.D.4**", "page 163", "We do not insure for:", "Mold damage."]:
        assert expected in text


def test_another_model_gets_its_own_report():
    assert report_path(CHAT_MODEL).name == "explanations.md"
    other = "Qwen/Qwen2.5-0.5B-Instruct"
    assert report_path(other).name == "explanations-Qwen2.5-0.5B-Instruct.md"
    text = explanation_report([], lambda q: [], never, CLAUSES, other)
    assert f"Answer model: {other}." in text


def never(*args):
    raise AssertionError("should not have been called")


def test_the_held_out_report_is_kept_apart_from_the_development_one():
    assert report_path(CHAT_MODEL, held_out=True).name == "explanations-heldout.md"
    other = "Qwen/Qwen2.5-0.5B-Instruct"
    assert report_path(other, held_out=True).name == "explanations-heldout-Qwen2.5-0.5B-Instruct.md"
    text = explanation_report([], lambda q: [], never, CLAUSES, held_out=True)
    assert text.startswith("# Explanations of the held-out questions")
    assert explanation_report([], lambda q: [], never, CLAUSES).startswith(
        "# Explanations of the development questions")


def test_a_broken_explanation_is_recorded_not_hidden():
    entries = [{"question": "Is mould covered?", "needed": ["V.D.4"], "settled": True}]
    found = [{"id": "V.D.4", "section": "Exclusions", "lead_in": "", "text": "Mold.", "page": 163}]
    text = explanation_report(entries, lambda q: found, lambda q, c: "the amount " * 30, CLAUSES)
    assert f"{EXPLAIN_FAILED} (suppressed as broken text)" in text
