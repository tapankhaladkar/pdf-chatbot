import gradio as gr
import pytest

from app import build_demo, safe_respond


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
