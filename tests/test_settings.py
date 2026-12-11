import pytest

from rag import CHAT_MODEL, PROJECT, read_settings
from search import MIN_SCORE


def test_default_policy_is_the_committed_file():
    assert read_settings({}).pdf_path == PROJECT / "data" / "policy.pdf"
    assert read_settings({}).pdf_path.is_file()


def test_settings_defaults():
    settings = read_settings({})
    assert settings.min_score == MIN_SCORE
    assert settings.device == "cpu"
    assert settings.threads == 4


def test_the_explanation_model_is_the_larger_one():
    assert CHAT_MODEL == "Qwen/Qwen2.5-1.5B-Instruct"


def test_relative_pdf_path_resolves_from_project():
    settings = read_settings({"PDF_PATH": "data/private/mine.pdf"})
    assert settings.pdf_path == PROJECT / "data" / "private" / "mine.pdf"


@pytest.mark.parametrize("value", ["2", "abc", "nan"])
def test_bad_min_score(value):
    with pytest.raises(ValueError, match="MIN_SCORE"):
        read_settings({"MIN_SCORE": value})
