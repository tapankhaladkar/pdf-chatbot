"""Stage C: ask every guide question and count how often search and answer succeed.

    python 05_scorecard.py

"best" is the closest chunk's similarity score. "found" means a passage sent to the
model holds an expected string; "right" means the answer does (or, for a question the
guide does not cover, that the chatbot said it couldn't find it). Keyword checks can be
fooled, so read each answer.
"""
import json
import os
import sys
import textwrap

from rag import PROJECT, Answerer, Searcher, answer_question, read_settings
from scorecard import score

QUESTIONS = PROJECT / "data" / "guide_questions.json"


def main() -> None:
    try:
        settings = read_settings(os.environ)
        searcher = Searcher(settings)
    except ValueError as error:
        sys.exit(f"Error: {error}")
    answerer = Answerer(settings)
    entries = json.loads(QUESTIONS.read_text(encoding="utf-8"))

    rows = []
    for number, entry in enumerate(entries, start=1):
        result = answer_question(entry["question"], searcher.retrieve, answerer.generate)
        best = float(searcher.scores(entry["question"]).max())
        rows.append({**entry, **score(entry, result), "best": best, "called": bool(result["sources"])})

        found = ("yes" if rows[-1]["found"] else "NO") if entry["answerable"] else "-"
        pages = ", ".join(str(source["page"]) for source in result["sources"]) or "none"
        print(f"\n{number:2}. {entry['question']}")
        print(f"    best {best:.3f} | pages {pages} | found {found} | "
              f"right {'yes' if rows[-1]['right'] else 'NO'}")
        print(textwrap.fill(result["answer"], width=88,
                            initial_indent="    ", subsequent_indent="    "))

    answerable = [row for row in rows if row["answerable"]]
    others = [row for row in rows if not row["answerable"]]
    print(f"\nThreshold {settings.min_score:.2f}")
    print(f"Answerable: right passage found {sum(r['found'] for r in answerable)}/{len(answerable)}, "
          f"answer right {sum(r['right'] for r in answerable)}/{len(answerable)}")
    print(f"Not in the guide: refused {sum(r['right'] for r in others)}/{len(others)} "
          f"({sum(not r['called'] for r in others)} by search, without calling the model)")
    print(f"Lowest best score, answerable:      {min(r['best'] for r in answerable):.3f}")
    print(f"Highest best score, not in guide:   {max(r['best'] for r in others):.3f}")


if __name__ == "__main__":
    main()
