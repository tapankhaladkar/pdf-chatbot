"""Score the chatbot's search against questions with known answers."""
import json
import re

from policy import (POLICY_PDF, PROJECT, Clause, make_chunks, parse_clauses,
                    read_policy, split_text)
from search import MIN_SCORE, Searcher


def _normal(text: str) -> str:
    """Lower case, one space, and no hyphens, so that split words still match."""
    return re.sub(r"\s*-\s*", "", " ".join(text.split())).lower()


def _opening(needed: str, clauses: list[Clause]) -> str:
    """The first eight words of the needed clause, or of the list it names."""
    for clause in clauses:
        if clause.id == needed:
            words = clause.text
            break
    else:
        child = next(c for c in clauses if c.id.startswith(needed + "."))
        words = f"{child.lead_in} {child.text}"
    return _normal(" ".join(words.split()[:8]))


def needed_found(entry: dict, results: list[dict], clauses: list[Clause]) -> bool:
    """Is every clause the question needs among the results?

    A result with an id also counts for the items inside it, or for the list around it.
    One without (equal-sized chunks) counts if it holds the clause's opening words.
    """
    ids = {clause.id for clause in clauses}

    def shows(result: dict, needed: str) -> bool:
        if "id" not in result:
            return _opening(needed, clauses) in _normal(result["text"])
        got = result["id"]
        return (got == needed or got.startswith(needed + ".")
                # "V.C" shown whole holds V.C.1; a clause of its own does not hold its items.
                or (needed.startswith(got + ".") and got not in ids))

    return all(any(shows(result, needed) for result in results) for needed in entry["needed"])


def tally(entries: list[dict], search, clauses: list[Clause]) -> dict:
    """How many settled questions got every needed clause, and how many others got nothing."""
    settled = [entry for entry in entries if entry["settled"]]
    uncovered = [entry for entry in entries if not entry["settled"]]
    missed = [entry["question"] for entry in settled
              if not needed_found(entry, search(entry["question"]), clauses)]
    return {
        "found": len(settled) - len(missed),
        "settled": len(settled),
        "refused": sum(not search(entry["question"]) for entry in uncovered),
        "uncovered": len(uncovered),
        "missed": missed,
    }


# --- The steps ---------------------------------------------------------------

def equal_chunks(tokenizer, clean: bool) -> list[dict]:
    """The first version's way: each page cut into pieces of the same size."""
    return [{"page": page, "text": piece}
            for page, text in read_policy(POLICY_PDF, clean=clean)
            for piece in split_text(" ".join(text.split()), tokenizer)]


def main() -> None:
    from sentence_transformers import SentenceTransformer

    from rag import load_embedder

    current = load_embedder(threads=4)
    newer = SentenceTransformer("BAAI/bge-small-en-v1.5", device="cpu")
    clauses = parse_clauses(read_policy(POLICY_PDF))
    entries = json.loads((PROJECT / "data" / "test_questions.json").read_text(encoding="utf-8"))
    by_clause = make_chunks(clauses, current.tokenizer)
    raw = equal_chunks(current.tokenizer, False)
    cleaned = equal_chunks(current.tokenizer, True)
    limit = {"limit_rule": True}

    def run(name, chunks, model, min_score=0, **options):
        result = tally(entries, Searcher(chunks, model, min_score, **options).search, clauses)
        print(f"{name:46} {result['found']:2} of {result['settled']}")
        for question in result["missed"]:
            print(f"     missed: {question}")
        return result

    run("0  equal-sized chunks, text as extracted", raw, current)
    run("1  equal-sized chunks, cleaned text", cleaned, current)
    run("2  one chunk per clause, with its lead-in", by_clause, current)
    run("3  2 and keyword search", by_clause, current, keywords=True)
    run("4  2 with the bge-small-en-v1.5 model", by_clause, newer)
    run("5  2 and always a limiting clause", by_clause, current, **limit)
    run("4 and 5 together", by_clause, newer, **limit)
    chosen = run(f"Chosen: 2, nothing shown below {MIN_SCORE}", by_clause, current, MIN_SCORE)
    print(f"Questions the policy does not cover, refused by search alone: "
          f"{chosen['refused']} of {chosen['uncovered']}")


if __name__ == "__main__":
    main()
