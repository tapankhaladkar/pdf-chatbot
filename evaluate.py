"""Score the chatbot's search against questions with known answers."""
import json
import os
import re
import sys
from pathlib import Path

from policy import (POLICY_PDF, PROJECT, Clause, make_chunks, parse_clauses,
                    read_policy, split_text)
from rag import (CHAT_MODEL, EXPLAIN_FAILED, Answerer, ExplanationError, explain, read_settings,
                 search_policy)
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


# --- The explanations ----------------------------------------------------------

def _cell(text: str) -> str:
    return " ".join(text.split()).replace("|", "\\|")


def explanation_report(entries: list[dict], search, generate, clauses: list[Clause],
                       model_name: str = CHAT_MODEL, held_out: bool = False) -> str:
    """Each question with what was shown and said, and a column to mark by hand."""
    rows, shown = [], []
    for number, entry in enumerate(entries, start=1):
        found = search(entry["question"])
        try:
            answer = explain(entry["question"], lambda _: found, generate)["answer"]
        except ExplanationError:
            answer = f"{EXPLAIN_FAILED} (suppressed as broken text)"
        needed = ("not covered" if not entry["settled"]
                  else "yes" if needed_found(entry, found, clauses) else "no")
        ids = ", ".join(chunk["id"] for chunk in found) or "none"
        rows.append(f"| {number} | {_cell(entry['question'])} | {needed} | {ids} | "
                    f"{_cell(answer)} |  |")
        shown += ["", f"## {number}. {entry['question']}"]
        for chunk in search_policy(entry["question"], lambda _: found)["clauses"]:
            shown += ["", f"**{chunk['id']}** · {chunk['section']} · page {chunk['page']}", ""]
            if chunk["lead_in"]:
                shown += [f"> *{chunk['lead_in']}*", ">"]
            shown.append(f"> {chunk['text']}")
    return "\n".join([
        f"# Explanations of the {'held-out' if held_out else 'development'} questions", "",
        f"Answer model: {model_name}. Search: one chunk per clause, nothing below {MIN_SCORE}.", "",
        "| # | Question | Needed clause shown | Clauses shown | Explanation | Mark |",
        "|---|---|---|---|---|---|", *rows, "", "# What was shown", *shown, ""])


def report_path(model_name: str, held_out: bool = False) -> Path:
    """The chosen model's report, or one named after the model being tried."""
    suffix = "" if model_name == CHAT_MODEL else "-" + model_name.split("/")[-1]
    kind = "-heldout" if held_out else ""
    return PROJECT / "docs" / "results" / f"explanations{kind}{suffix}.md"


def write_explanations(entries: list[dict], search, clauses: list[Clause],
                       model_name: str, held_out: bool = False) -> Path:
    answerer = Answerer(read_settings(os.environ), model_name)
    path = report_path(model_name, held_out)
    path.parent.mkdir(parents=True, exist_ok=True)
    report = explanation_report(entries, search, answerer.generate, clauses, model_name,
                                held_out)
    path.write_text(report, encoding="utf-8")
    return path


def main() -> None:
    from sentence_transformers import SentenceTransformer

    from rag import load_embedder

    current = load_embedder(threads=4)
    clauses = parse_clauses(read_policy(POLICY_PDF))
    entries = json.loads((PROJECT / "data" / "test_questions.json").read_text(encoding="utf-8"))
    by_clause = make_chunks(clauses, current.tokenizer)
    if "--held-out" in sys.argv[1:]:
        # Run once, with the final settings. Nothing is tuned after this.
        held_out = json.loads((PROJECT / "data" / "test_questions_heldout.json")
                              .read_text(encoding="utf-8"))
        searcher = Searcher(by_clause, current, MIN_SCORE)
        result = tally(held_out, searcher.search, clauses)
        print(f"Held-out search: {result['found']} of {result['settled']} found")
        for question in result["missed"]:
            print(f"     missed: {question}")
        print(f"Held-out refused by search alone: {result['refused']} of {result['uncovered']}")
        print(f"Wrote {write_explanations(held_out, searcher.search, clauses, CHAT_MODEL, True)}")
        return
    if "--explain" in sys.argv[1:]:
        # "--explain NAME" tries another answer model.
        model_name = (sys.argv[1:] + [CHAT_MODEL])[sys.argv[1:].index("--explain") + 1]
        searcher = Searcher(by_clause, current, MIN_SCORE)
        print(f"Wrote {write_explanations(entries, searcher.search, clauses, model_name)}")
        return
    newer = SentenceTransformer("BAAI/bge-small-en-v1.5", device="cpu")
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
