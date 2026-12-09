"""Stage 5: serve the demo website and connect its chat panel to the chatbot.

Gradio does the web serving. The page in static/index.html is shown inside it, and
calls the "answer" endpoint defined here.
"""
import html
import os
import sys

import gradio as gr

from rag import PROJECT, Answerer, QuestionError, Searcher, answer_question, read_settings

# Hides Gradio's own layout so that only the website shows.
CSS = """
.gradio-container {max-width: none !important; padding: 0 !important; margin: 0 !important;}
main.fillable, .html-container, .wrap, .block {padding: 0 !important; gap: 0 !important;}
footer {display: none !important;}
"""


def safe_respond(respond, question: str) -> dict:
    """Let a visitor read why a question failed, and nothing that might expose internals."""
    try:
        return respond(question)
    except QuestionError as error:
        raise gr.Error(str(error)) from error
    except Exception as error:
        # Hugging Face's `spaces` library reports a used-up GPU allowance with its own
        # exception type, and visitors need to read that. Anything else stays hidden.
        if type(error).__module__.split(".")[0] == "spaces":
            raise gr.Error(str(error)) from error
        raise


def build_demo(respond, website: str) -> gr.Blocks:
    """`respond` takes a question and returns {"answer": ..., "sources": [...]}."""
    # fill_width removes Gradio's 1280-pixel limit on wide screens.
    with gr.Blocks(title="Writer Guide Chat (unofficial demo)", css=CSS, fill_width=True,
                   analytics_enabled=False) as demo:
        # A frame keeps the website's styles and scripts apart from Gradio's.
        gr.HTML('<iframe title="Writer Guide Chat website" '
                'style="width:100%;height:100vh;border:0;display:block" '
                f'srcdoc="{html.escape(website, quote=True)}"></iframe>')
        # Invisible controls: they exist only to define the endpoint the page calls.
        question = gr.Textbox(visible=False)
        result = gr.JSON(visible=False)
        submit = gr.Button(visible=False)
        submit.click(lambda text: safe_respond(respond, text), inputs=question,
                     outputs=result, api_name="answer", concurrency_limit=1)
    # One answer at a time; up to 16 people can wait.
    demo.queue(max_size=16)
    return demo


def server_name(env) -> str | None:
    """127.0.0.1 means only this computer can connect. On a Space, Hugging Face chooses."""
    return None if env.get("SPACE_ID") else "127.0.0.1"


def main() -> None:
    try:
        settings = read_settings(os.environ)
        searcher = Searcher(settings)
    except ValueError as error:
        sys.exit(f"Error: {error}")
    print(f"Loaded {len(searcher.chunks)} chunks from {settings.pdf_path.name}.")
    answerer = Answerer(settings)

    def respond(question: str) -> dict:
        return answer_question(question, searcher.retrieve, answerer.generate)

    website = (PROJECT / "static" / "index.html").read_text(encoding="utf-8")
    # No server-side rendering: the page is one frame, and it would only add a moving part.
    build_demo(respond, website).launch(
        server_name=server_name(os.environ), server_port=7860, show_error=False,
        ssr_mode=False,
    )


if __name__ == "__main__":
    main()
