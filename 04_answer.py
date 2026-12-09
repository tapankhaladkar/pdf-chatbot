"""Stage 4: see the prompt the model reads and the answer it writes.

    python 04_answer.py "How much is a puncture repair?"   passages, prompt and answer
    python 04_answer.py                                    all of data/questions.json

Those questions are about the sample bicycle shop PDF, so run them with
PDF_PATH=data/sample.pdf MIN_SCORE=0.10 (see README.md).
"""
import json
import os
import sys
import textwrap
import time

from rag import PROJECT, Answerer, Searcher, answer_question, read_settings

QUESTIONS = PROJECT / "data" / "questions.json"


def ask(question: str, searcher: Searcher, answerer: Answerer, show_prompt: bool) -> None:
    started = time.perf_counter()
    result = answer_question(question, searcher.retrieve, answerer.generate)
    seconds = time.perf_counter() - started

    if show_prompt:
        if result["sources"]:
            print("\n=============== Prompt sent to the model ===============")
            print(answerer.prompt(question.strip(), result["sources"]))
            print("=============== End of prompt ===============")
        else:
            print("\nNo chunk reached the threshold, so the model was not called.")
    pages = ", ".join(str(source["page"]) for source in result["sources"]) or "none"
    print(f"\nQ: {question}")
    print(textwrap.fill(f"A: {result['answer']}", width=88, subsequent_indent="   "))
    print(f"   (pages sent: {pages}; {seconds:.1f} seconds)")


def main() -> None:
    try:
        settings = read_settings(os.environ)
        searcher = Searcher(settings)
        answerer = Answerer(settings)
        if len(sys.argv) > 1:
            ask(" ".join(sys.argv[1:]), searcher, answerer, show_prompt=True)
            return
        for entry in json.loads(QUESTIONS.read_text(encoding="utf-8")):
            ask(entry["question"], searcher, answerer, show_prompt=False)
            print(f"   (answer is in the PDF: {'yes' if entry['answerable'] else 'no'})")
    except ValueError as error:
        sys.exit(f"Error: {error}")


if __name__ == "__main__":
    main()
