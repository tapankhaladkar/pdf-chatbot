import re

import gradio as gr
import pytest

from app import build_demo, safe_call
from rag import EXPLAIN_FAILED, PROJECT, QUOTA_NOTE, ExplanationError, QuestionError

PAGE = " ".join((PROJECT / "static" / "index.html").read_text(encoding="utf-8").split())


def demo():
    return build_demo(lambda question: {}, lambda question: {}, "<p></p>")


def test_search_and_explain_are_separate_endpoints():
    names = [dependency["api_name"] for dependency in demo().config["dependencies"]]
    assert "search" in names and "explain" in names


def test_searches_do_not_wait_behind_explanations():
    by_name = {fn.api_name: fn for fn in demo().fns.values()}
    assert by_name["search"].concurrency_limit == 4
    assert by_name["explain"].concurrency_limit == 1
    assert by_name["search"].concurrency_id != by_name["explain"].concurrency_id


def test_website_is_escaped_into_the_frame():
    shown = build_demo(lambda q: {}, lambda q: {}, '<p title="x">Shop</p>')
    frames = [c["props"]["value"] for c in shown.config["components"] if c["type"] == "html"]
    assert 'srcdoc="&lt;p title=&quot;x&quot;&gt;Shop&lt;/p&gt;"' in frames[0]


def test_page_title():
    assert demo().config["title"] == "Flood Policy Finder (unofficial demo)"


def test_bad_question_becomes_a_visible_error():
    def respond(question):
        raise QuestionError("Please enter a question.")

    with pytest.raises(gr.Error, match="Please enter a question."):
        safe_call(respond, "")


def test_a_broken_explanation_becomes_a_visible_note():
    def explain(question):
        raise ExplanationError(EXPLAIN_FAILED)

    with pytest.raises(gr.Error) as caught:
        safe_call(explain, "Is mould covered?")
    assert caught.value.message == EXPLAIN_FAILED


def test_other_value_errors_are_not_shown_to_visitors():
    def respond(question):
        raise ValueError("internal path /home/user/x")

    with pytest.raises(ValueError, match="internal path") as caught:
        safe_call(respond, "Is mould covered?")
    # gr.Error is itself a ValueError, so check the visitor-facing kind was not used.
    assert not isinstance(caught.value, gr.Error)


def spaces_error(text):
    class SpacesError(Exception):
        pass

    SpacesError.__module__ = "spaces.zero.client"

    def respond(question):
        raise SpacesError(text)

    return respond


@pytest.mark.parametrize("text", ["You have exceeded your GPU quota.",
                                  "You have exceeded your ZeroGPU runs limit."])
def test_a_used_up_allowance_becomes_the_quota_note(text):
    with pytest.raises(gr.Error) as caught:
        safe_call(spaces_error(text), "Is mould covered?")
    assert caught.value.message == QUOTA_NOTE


def test_a_used_up_allowance_reported_as_a_plain_gradio_error_gets_the_note_too():
    def respond(question):
        raise gr.Error("You have exceeded your ZeroGPU runs limit. <a href='x'>Sign in</a>")

    with pytest.raises(gr.Error) as caught:
        safe_call(respond, "Is mould covered?")
    assert caught.value.message == QUOTA_NOTE


def test_a_gpu_time_limit_is_not_called_a_used_up_allowance():
    with pytest.raises(gr.Error) as caught:
        safe_call(spaces_error("The task ran past its duration limit."), "Is mould covered?")
    assert caught.value.message != QUOTA_NOTE


def test_any_other_gpu_failure_says_the_explanation_failed():
    with pytest.raises(gr.Error) as caught:
        safe_call(spaces_error("worker died"), "Is mould covered?")
    assert caught.value.message == ("The AI explanation failed. "
                                    "The clauses above are the policy's own words.")


def test_page_carries_the_disclaimers():
    for required in ["not affiliated with FEMA", "Not advice", "2024 edition", "not your policy",
                     "cdn.jsdelivr.net", "can be wrong"]:
        assert required in PAGE
    for old in ["Writer", "LibreOffice"]:
        assert old not in PAGE


def test_the_explanation_waits_for_the_button():
    assert "Explain in plain words (AI, may be wrong)" in PAGE
    # The only call to the explain endpoint is inside the button's click handler.
    assert PAGE.count("/explain") == 1
    assert PAGE.index("explainButton.addEventListener('click'") < PAGE.index("/explain")


def test_limiting_clauses_carry_a_warning_mark():
    assert "⚠ limits cover" in PAGE


def test_links_open_outside_the_frame():
    links = re.findall(r"<a [^>]*>", PAGE)
    assert links
    assert all('target="_blank"' in link and 'rel="noopener"' in link for link in links)


def test_an_old_explanation_never_lands_under_new_clauses():
    # A reply that arrives after a newer search has drawn its clauses is dropped.
    assert "let searchNumber = 0;" in PAGE
    assert "const forSearch = searchNumber;" in PAGE
    assert "forSearch !== searchNumber" in PAGE  # after the reply
    assert PAGE.count("forSearch === searchNumber") >= 2  # the failure note and the status line
