import re

import gradio as gr
import pytest

from app import build_demo, safe_respond
from rag import PROJECT


def test_answer_endpoint_registered():
    demo = build_demo(lambda question: {}, "<p></p>")
    names = [dependency["api_name"] for dependency in demo.config["dependencies"]]
    assert "answer" in names


def test_website_is_escaped_into_the_frame():
    demo = build_demo(lambda question: {}, '<p title="x">Shop</p>')
    frames = [c["props"]["value"] for c in demo.config["components"] if c["type"] == "html"]
    assert 'srcdoc="&lt;p title=&quot;x&quot;&gt;Shop&lt;/p&gt;"' in frames[0]


def test_bad_question_becomes_a_visible_error():
    def respond(question):
        raise ValueError("Please enter a question.")

    with pytest.raises(gr.Error, match="Please enter a question."):
        safe_respond(respond, "")


def test_page_title():
    demo = build_demo(lambda question: {}, "<p></p>")
    assert demo.config["title"] == "Writer Guide Chat (unofficial demo)"


def test_website_credits_the_guide_and_warns_visitors():
    page = " ".join((PROJECT / "static" / "index.html").read_text(encoding="utf-8").split())
    for required in [
        "Unofficial demo",
        "not affiliated with LibreOffice or The Document Foundation",
        "LibreOffice Documentation Team",
        "https://creativecommons.org/licenses/by/4.0/",
        "images removed",
        "can be wrong",
    ]:
        assert required in page
    for old in ["Harbour", "Bicycle", "business", "PDF page", "app.py"]:
        assert old not in page


def test_links_open_outside_the_frame():
    page = (PROJECT / "static" / "index.html").read_text(encoding="utf-8")
    links = re.findall(r"<a [^>]*>", page)
    assert links
    assert all('target="_blank"' in link and 'rel="noopener"' in link for link in links)


def test_gpu_quota_message_reaches_the_visitor_unchanged():
    def respond(question):
        raise gr.Error("You have exceeded your GPU quota. Try again later.")

    with pytest.raises(gr.Error, match="exceeded your GPU quota. Try again later."):
        safe_respond(respond, "How do I zoom in?")
