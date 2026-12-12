import numpy as np

from search import Keywords, Searcher, fuse


class ScoreEmbedder:
    """Stand-in for the search model: each text states how close it is to any question."""

    def encode(self, texts, **kwargs):
        def vector(text):
            found = [float(word) for word in text.split() if word.replace(".", "").isdigit()]
            return [found[-1] if found else 1.0, 0.0]
        return np.array(vector(texts) if isinstance(texts, str) else [vector(t) for t in texts])


def chunk(clause_id, score, section="Exclusions"):
    return {"id": clause_id, "section": section, "lead_in": "", "page": 163, "text": f"clause {score}"}


def ids(results):
    return [result["id"] for result in results]


def searcher(*chunks, min_score=0.0):
    return Searcher(list(chunks), ScoreEmbedder(), min_score)


def test_best_first_and_at_most_five():
    scores = [0.2, 0.9, 0.5, 0.7, 0.3, 0.8, 0.6]
    found = searcher(*[chunk(f"V.{n}", s) for n, s in enumerate(scores)]).search("question")
    assert ids(found) == ["V.1", "V.5", "V.3", "V.6", "V.2"]


def test_two_parts_of_one_clause_appear_once():
    found = searcher(chunk("V.1", 0.9), chunk("V.1", 0.8), chunk("V.2", 0.7)).search("question")
    assert ids(found) == ["V.1", "V.2"]
    assert found[0]["text"] == "clause 0.9"  # the part that matched best


def test_nothing_when_the_best_score_is_too_low():
    assert searcher(chunk("V.1", 0.3), min_score=0.4).search("question") == []
    # Once the best one passes, the others come with it.
    assert ids(searcher(chunk("V.1", 0.5), chunk("V.2", 0.1), min_score=0.4).search("q")) == [
        "V.1", "V.2"]


def test_equal_sized_chunks_have_no_id_and_are_all_kept():
    pieces = [{"page": 156, "text": "piece 0.9"}, {"page": 156, "text": "piece 0.8"}]
    assert searcher(*pieces).search("question") == pieces


def test_the_section_and_lead_in_are_searched_too():
    clause = {"id": "V.1", "section": "Exclusions", "lead_in": "only 0.7", "page": 163, "text": "x"}
    assert searcher(clause, min_score=0.6).search("question") == [clause]


# --- Keyword search ----------------------------------------------------------

def test_a_rare_word_outranks_common_ones():
    scores = Keywords(["we will pay for the loss", "we will pay for sandbags",
                       "we will pay for the damage"]).scores("Will we pay for sandbags?")
    assert int(np.argmax(scores)) == 1


def test_questions_without_words_score_nothing():
    keywords = Keywords(["flood damage", "mold damage"])
    for question in ["", "?!", "\U0001F30A"]:
        assert keywords.scores(question).tolist() == [0.0, 0.0]


def test_fusing_two_rankings():
    assert fuse([[0, 1, 2], [2, 0, 1]])[0] == 0
    assert sorted(fuse([[0, 1], [1, 2]])) == [0, 1, 2]


def test_keywords_bring_up_a_clause_that_meaning_ranked_low():
    meaning_only = [chunk(f"V.{n}", 0.9 - n / 10) for n in range(7)]
    meaning_only[6]["text"] = "earthquake 0.3"
    plain = Searcher(meaning_only, ScoreEmbedder(), 0.0)
    both = Searcher(meaning_only, ScoreEmbedder(), 0.0, keywords=True)
    assert "V.6" not in ids(plain.search("Is an earthquake covered?"))
    assert "V.6" in ids(both.search("Is an earthquake covered?"))


def test_keyword_search_still_refuses_on_a_low_meaning_score():
    both = Searcher([chunk("V.1", 0.3)], ScoreEmbedder(), 0.4, keywords=True)
    assert both.search("clause") == []
    assert Searcher([chunk("V.1", 0.9)], ScoreEmbedder(), 0.4, keywords=True).search("?!")


# --- The limiting clause ------------------------------------------------------

def limited(*pairs):
    return Searcher([chunk(i, s) for i, s in pairs], ScoreEmbedder(), 0.0, limit_rule=True)


def test_the_fifth_result_gives_way_to_a_limiting_clause():
    found = limited(("III.1", 0.9), ("III.2", 0.8), ("III.3", 0.7), ("III.4", 0.6),
                    ("III.5", 0.5), ("V.1", 0.2), ("IV.1", 0.4)).search("question")
    assert ids(found) == ["III.1", "III.2", "III.3", "III.4", "IV.1"]


def test_results_with_a_limiting_clause_are_unchanged():
    found = limited(("III.1", 0.9), ("V.1", 0.8), ("III.3", 0.7), ("III.4", 0.6),
                    ("III.5", 0.5), ("IV.1", 0.4)).search("question")
    assert ids(found) == ["III.1", "V.1", "III.3", "III.4", "III.5"]


def test_sections_six_to_eight_are_not_limiting():
    found = limited(("VI.A", 0.9), ("VII.A", 0.8), ("VIII.A", 0.7), ("V.1", 0.1)).search("q")
    assert ids(found) == ["VI.A", "VII.A", "VIII.A", "V.1"]  # fewer than five: added


class RecordingEmbedder(ScoreEmbedder):
    def __init__(self):
        self.asked = []

    def encode(self, texts, **kwargs):
        if isinstance(texts, str):
            self.asked.append(texts)
        return super().encode(texts, **kwargs)


def test_british_spellings_are_searched_as_the_policys_american_ones():
    embedder = RecordingEmbedder()
    Searcher([chunk("V.1", 0.9)], embedder, 0.0).search("Is MOULDY wall damage from a two-storey house, or my Jewellery, covered?")
    assert embedder.asked == ["Is MOLDY wall damage from a two-story house, or my Jewelry, covered?"]


def test_the_question_shown_to_the_visitor_is_not_rewritten():
    from search import us_spelling
    assert us_spelling("Mould, mould.") == "Mold, mold."
    assert us_spelling("Mouldings") == "Mouldings"  # whole words only


def test_the_specs_own_example_with_a_british_spelling_finds_the_mold_clause():
    # Uses the real search model and the real policy, so it also guards the whole search.
    from policy import POLICY_PDF, make_chunks, parse_clauses, read_policy
    from rag import load_embedder
    from search import MIN_SCORE

    embedder = load_embedder(threads=1)
    chunks = make_chunks(parse_clauses(read_policy(POLICY_PDF)), embedder.tokenizer)
    found = Searcher(chunks, embedder, MIN_SCORE).search("Does the policy cover mould damage?")
    assert "V.D.4" in ids(found)
