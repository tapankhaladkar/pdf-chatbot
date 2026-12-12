"""Serve the Flood Policy Finder page and connect it to the search and the explanation.

Gradio does the web serving. The page in static/index.html is shown inside it and calls
the two endpoints defined here: "search" (no GPU) and "explain" (GPU).
"""
import html
import os
import sys

import gradio as gr

from policy import make_chunks, parse_clauses, read_policy
from rag import (EXPLAIN_FAILED, PROJECT, QUOTA_NOTE, Answerer, ExplanationError, QuestionError,
                 explain, load_embedder, read_settings, search_policy)
from search import Searcher

# Hides Gradio's own layout so that only the website shows.
CSS = """
.gradio-container {max-width: none !important; padding: 0 !important; margin: 0 !important;}
main.fillable, .html-container, .wrap, .block {padding: 0 !important; gap: 0 !important;}
footer {display: none !important;}
"""


def safe_call(function, question: str) -> dict:
    """Let a visitor read why a question failed, and nothing that might expose internals."""
    try:
        return function(question)
    except (QuestionError, ExplanationError) as error:
        raise gr.Error(str(error)) from error
    except Exception as error:
        # Hugging Face reports a refused or failed GPU run with its own exception type, or
        # with a plain Gradio error. A used-up allowance has a plain note; a failed run
        # (a timeout, say) a general one; anything else stays hidden.
        if type(error).__module__.split(".")[0] == "spaces":
            raise gr.Error(QUOTA_NOTE if _used_up(error) else EXPLAIN_FAILED) from error
        if isinstance(error, gr.Error) and _used_up(error):
            raise gr.Error(QUOTA_NOTE) from error
        raise


def _used_up(error: Exception) -> bool:
    text = str(error).lower()
    return "exceeded" in text and ("quota" in text or "limit" in text)


def build_demo(search, explain, website: str) -> gr.Blocks:
    """`search` and `explain` each take a question and return a dict for the page."""
    # fill_width removes Gradio's 1280-pixel limit on wide screens.
    with gr.Blocks(title="Flood Policy Finder (unofficial demo)", css=CSS, fill_width=True,
                   analytics_enabled=False) as demo:
        # A frame keeps the website's styles and scripts apart from Gradio's.
        gr.HTML('<iframe title="Flood Policy Finder website" '
                'style="width:100%;height:100vh;border:0;display:block" '
                f'srcdoc="{html.escape(website, quote=True)}"></iframe>')
        # Invisible controls: they exist only to define the endpoints the page calls.
        question = gr.Textbox(visible=False)
        found, explained = gr.JSON(visible=False), gr.JSON(visible=False)
        find_button, explain_button = gr.Button(visible=False), gr.Button(visible=False)
        # Searching uses no GPU, so up to four can run while one explanation does.
        find_button.click(lambda text: safe_call(search, text), inputs=question, outputs=found,
                          api_name="search", concurrency_id="search", concurrency_limit=4)
        explain_button.click(lambda text: safe_call(explain, text), inputs=question,
                             outputs=explained, api_name="explain", concurrency_id="explain",
                             concurrency_limit=1)
    demo.queue(max_size=16)
    return demo


def server_name(env) -> str | None:
    """127.0.0.1 means only this computer can connect. On a Space, Hugging Face chooses."""
    return None if env.get("SPACE_ID") else "127.0.0.1"


def main() -> None:
    try:
        settings = read_settings(os.environ)
        embedder = load_embedder(settings.threads)
        clauses = parse_clauses(read_policy(settings.pdf_path))
        searcher = Searcher(make_chunks(clauses, embedder.tokenizer), embedder,
                            settings.min_score)
    except ValueError as error:
        sys.exit(f"Error: {error}")
    print(f"Read {len(clauses)} clauses from {settings.pdf_path.name}.")
    answerer = Answerer(settings)

    website = (PROJECT / "static" / "index.html").read_text(encoding="utf-8")
    # No server-side rendering: the page is one frame, and it would only add a moving part.
    build_demo(
        lambda question: search_policy(question, searcher.search),
        lambda question: explain(question, searcher.search, answerer.generate),
        website,
    ).launch(server_name=server_name(os.environ), server_port=7860, show_error=False,
             ssr_mode=False)


if __name__ == "__main__":
    main()
