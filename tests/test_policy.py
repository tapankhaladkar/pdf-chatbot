import pytest

from policy import (POLICY_PDF, Clause, make_chunks, parse_clauses, read_policy,
                    search_text)


@pytest.fixture(scope="module")
def pages():
    return read_policy(POLICY_PDF)


def joined(pages):
    return "\n".join(text for _, text in pages)


def test_pages_are_this_policy_only(pages):
    assert [number for number, _ in pages] == list(range(156, 172))
    text = joined(pages)
    assert text.lstrip().startswith("I. AGREEMENT")
    for absent in ["APPENDIX A(2)", "General Property Form", "GFIP certificate holders",
                   "In Witness Whereof", "Pt. 61, App."]:
        assert absent not in text


def test_split_words_are_rejoined(pages):
    flat = " ".join(joined(pages).split())
    assert "mold damage" in flat
    assert " -\n" not in joined(pages)
    for broken in ["adminis-tration", "prop-erty", "build-ing", "Insur -ance"]:
        assert broken not in flat


def test_real_hyphens_survive_a_line_break(pages):
    # "agreed-upon" only occurs split across two lines.
    assert "agreed-upon" in " ".join(joined(pages).split())


def test_uncleaned_text_keeps_the_split_words():
    raw = joined(read_policy(POLICY_PDF, clean=False))
    assert "mold dam -" in raw
    assert "Pt. 61, App." not in raw and "General Property Form" not in raw


def test_another_document_is_refused(tmp_path):
    from test_read import make_pdf

    with pytest.raises(ValueError, match="flood policy"):
        read_policy(make_pdf(tmp_path / "other.pdf", ["Something else."]))


# --- Clauses ---------------------------------------------------------------

@pytest.fixture(scope="module")
def clauses(pages):
    return {clause.id: clause for clause in parse_clauses(pages)}


@pytest.fixture(scope="module")
def tokenizer():
    from transformers import AutoTokenizer

    return AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")


def tokens(tokenizer, text):
    return len(tokenizer(text, add_special_tokens=False, verbose=False)["input_ids"])


def test_known_clauses(clauses):
    assert clauses["V.D.4"].page == 163 and "mold" in clauses["V.D.4"].text
    assert clauses["V.D.4"].section == "Exclusions"
    assert clauses["IV.5"].text.startswith("Self-propelled vehicles")
    assert "We do not insure any of the following" in clauses["IV.5"].lead_in
    assert clauses["IV.5"].section == "Property Not Insured"
    assert "$2,500" in clauses["III.B.8"].text
    assert "60 days after the loss" in clauses["VII.G.4"].text
    assert "earth movement" in clauses["V.C.1"].lead_in


def test_no_heading_is_skipped(pages):
    ids = [clause.id for clause in parse_clauses(pages)]
    assert len(ids) == len(set(ids))
    for expected in ([f"IV.{n}" for n in range(1, 17)] + [f"V.A.{n}" for n in range(1, 8)]
                     + [f"V.D.{n}" for n in range(1, 11)] + [f"III.B.{n}" for n in range(1, 10)]
                     + ["I.A.1", "II.B.1", "II.C.30", "V.B", "VI.A", "VII.I", "VII.R.5",
                        "VIII.E.3", "IX", "X"]):
        assert expected in ids, expected
    top = {i.split(".")[0] for i in ids}
    assert top == {"I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"}


def test_chunks_fit_the_search_model(pages, tokenizer):
    chunks = make_chunks(parse_clauses(pages), tokenizer)
    assert max(tokens(tokenizer, search_text(chunk)) for chunk in chunks) <= 254
    assert all(chunk["text"] and chunk["id"] and chunk["section"] for chunk in chunks)


def test_short_lettered_clause_stays_whole(tokenizer):
    clauses = [Clause(f"V.C.{n}", "Exclusions", "We do not insure:", word, 163)
               for n, word in enumerate(["Earthquake;", "Landslide;"], start=1)]
    assert make_chunks(clauses, tokenizer) == [{
        "id": "V.C", "section": "Exclusions", "lead_in": "",
        "text": "We do not insure: Earthquake; Landslide;", "page": 163,
    }]


def test_long_clause_parts_keep_id_and_lead_in(tokenizer):
    long = Clause("IV.5", "Property Not Insured", "We do not insure:", "vehicle " * 500, 162)
    chunks = make_chunks([long], tokenizer)
    assert len(chunks) > 2
    assert {chunk["id"] for chunk in chunks} == {"IV.5"}
    assert {chunk["lead_in"] for chunk in chunks} == {"We do not insure:"}
    assert {chunk["whole"] for chunk in chunks} == {long.text}  # shown and explained
    assert max(tokens(tokenizer, search_text(chunk)) for chunk in chunks) <= 254


def test_a_long_introduction_is_a_clause_of_its_own(clauses):
    # "M. Appraisal" is a long paragraph followed by two short items.
    appraisal = clauses["VII.M"]
    assert appraisal.text.startswith("Appraisal") and "appraiser" in appraisal.text
    item = clauses["VII.M.1"]
    assert 0 < len(item.lead_in.split()) <= 60
    assert item.lead_in in appraisal.text
