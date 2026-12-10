import pytest

from policy import POLICY_PDF, read_policy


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
