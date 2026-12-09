"""Stage 3: see how the search scores each chunk against a question.

    python 03_search.py "How much is a puncture repair?"   one question, every chunk
    python 03_search.py                                    all of data/questions.json

Those questions are about the sample bicycle shop PDF, so run them with
PDF_PATH=data/sample.pdf MIN_SCORE=0.10 (see README.md).
"""
import json
import os
import sys

from rag import PROJECT, Searcher, read_settings

QUESTIONS = PROJECT / "data" / "questions.json"


def one_question(searcher: Searcher, question: str) -> None:
    scores = searcher.scores(question)
    chosen = [id(chunk) for chunk in searcher.retrieve(question)]
    print(f"\nQuestion: {question}\nThreshold: {searcher.min_score:.2f}   * = sent to the model\n")
    for index in sorted(range(len(scores)), key=lambda i: -scores[i]):
        chunk = searcher.chunks[index]
        mark = "*" if id(chunk) in chosen else " "
        print(f"{mark} {scores[index]:6.3f}  page {chunk['page']}  {chunk['text'][:70]}...")


def all_questions(searcher: Searcher) -> None:
    entries = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    top = {True: [], False: []}
    print(f"\n{'best':>6}  {'page':>4}  {'in PDF?':<7}  question")
    for entry in entries:
        scores = searcher.scores(entry["question"])
        best = int(scores.argmax())
        top[entry["answerable"]].append(float(scores[best]))
        answerable = "yes" if entry["answerable"] else "no"
        print(f"{scores[best]:6.3f}  {searcher.chunks[best]['page']:>4}  {answerable:<7}  {entry['question']}")
    print(f"\nLowest best score for a question the PDF answers:   {min(top[True]):.3f}")
    print(f"Highest best score for a question it doesn't:       {max(top[False]):.3f}")


def main() -> None:
    try:
        searcher = Searcher(read_settings(os.environ))
    except ValueError as error:
        sys.exit(f"Error: {error}")
    if len(sys.argv) > 1:
        one_question(searcher, " ".join(sys.argv[1:]))
    else:
        all_questions(searcher)


if __name__ == "__main__":
    main()
