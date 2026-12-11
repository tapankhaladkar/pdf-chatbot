import sys
import types

import pytest
import yaml

import rag
from app import server_name
from rag import PROJECT, gpu_task, read_settings
from scripts.make_space_folder import FILES, build_space_folder

SPACE = {"SPACE_ID": "someone/writer-guide-chat-demo"}


# --- Settings on a Space and on this Mac -----------------------------------

def test_device_is_cpu_here_and_cuda_on_a_space():
    assert read_settings({}).device == "cpu"
    assert read_settings(SPACE).device == "cuda"


def test_device_can_still_be_chosen():
    assert read_settings({**SPACE, "MODEL_DEVICE": "cpu"}).device == "cpu"


def test_a_space_uses_the_committed_policy_unless_told_otherwise():
    assert read_settings(SPACE).pdf_path == PROJECT / "data" / "policy.pdf"


def test_server_name_is_left_to_hugging_face_on_a_space():
    assert server_name({}) == "127.0.0.1"
    assert server_name(SPACE) is None


# --- Asking for a GPU ------------------------------------------------------

def plain_function():
    return "answer"


def test_no_gpu_request_outside_a_space():
    assert gpu_task({})(plain_function) is plain_function


def test_gpu_requested_for_15_seconds_on_a_space(monkeypatch):
    requested = []
    fake_spaces = types.ModuleType("spaces")

    def GPU(duration):
        requested.append(duration)
        return lambda function: ("wrapped", function)

    fake_spaces.GPU = GPU
    monkeypatch.setitem(sys.modules, "spaces", fake_spaces)

    assert gpu_task(SPACE)(plain_function) == ("wrapped", plain_function)
    assert requested == [15]


def test_run_model_says_so_when_no_model_is_loaded(monkeypatch):
    monkeypatch.setattr(rag, "_loaded", {})
    with pytest.raises(RuntimeError, match="not loaded"):
        rag.run_model("a prompt")


def test_run_model_uses_the_loaded_model(monkeypatch):
    import torch

    class Encoded(dict):
        def to(self, device):
            self.device = device
            return self

    class Tokenizer:
        eos_token_id = 0

        def __call__(self, prompt, **options):
            assert prompt == "the prompt"
            assert options["add_special_tokens"] is False
            return Encoded(input_ids=torch.tensor([[1, 2, 3]]))

        def decode(self, tokens, skip_special_tokens):
            assert skip_special_tokens
            return "  " + " ".join(str(int(token)) for token in tokens) + "  "

    class Model:
        device = "cpu"

        def generate(self, **options):
            self.options = options
            return torch.tensor([[1, 2, 3, 7, 8]])

    model = Model()
    monkeypatch.setitem(rag._loaded, "model", model)
    monkeypatch.setitem(rag._loaded, "tokenizer", Tokenizer())

    assert rag.run_model("the prompt") == "7 8"
    assert model.options["max_new_tokens"] == rag.MAX_NEW_TOKENS
    assert model.options["do_sample"] is False


# --- The folder that is uploaded -------------------------------------------

EXPECTED = [
    "README.md", "app.py", "data/NOTICE-policy.md", "data/policy.pdf", "policy.py",
    "rag.py", "requirements.txt", "search.py", "static/index.html",
]


def listing(folder):
    return sorted(str(path.relative_to(folder)) for path in folder.rglob("*") if path.is_file())


def fake_project(root):
    """A project holding every source, plus files that must never be uploaded."""
    for source in FILES.values():
        path = root / source
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"contents of {source}")
    for private in ["data/private/secret.pdf", ".env", ".venv/bin/python", "notes.md",
                    "data/sample.pdf", ".git/config", ".superpowers/backup/old.bundle"]:
        path = root / private
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("never upload me")
    return root


def test_folder_holds_exactly_the_listed_files(tmp_path):
    project = fake_project(tmp_path / "project")
    written = build_space_folder(tmp_path / "upload", project=project)
    assert written == EXPECTED
    assert listing(tmp_path / "upload") == EXPECTED


def test_private_files_beside_the_sources_are_left_out(tmp_path):
    project = fake_project(tmp_path / "project")
    build_space_folder(tmp_path / "upload", project=project)
    contents = " ".join(path.read_text() for path in (tmp_path / "upload").rglob("*") if path.is_file())
    assert "never upload me" not in contents


def test_missing_source_stops_before_anything_is_written(tmp_path):
    project = fake_project(tmp_path / "project")
    (project / "rag.py").unlink()
    with pytest.raises(ValueError, match="rag.py"):
        build_space_folder(tmp_path / "upload", project=project)
    assert not (tmp_path / "upload").exists()


def test_folder_must_start_empty(tmp_path):
    project = fake_project(tmp_path / "project")
    (tmp_path / "upload").mkdir()
    (tmp_path / "upload" / "old.txt").write_text("left over")
    with pytest.raises(ValueError, match="empty"):
        build_space_folder(tmp_path / "upload", project=project)


def test_real_project_folder(tmp_path):
    assert build_space_folder(tmp_path / "upload") == EXPECTED
    assert (tmp_path / "upload" / "data" / "policy.pdf").read_bytes() == (PROJECT / "data" / "policy.pdf").read_bytes()
    for path in (tmp_path / "upload").rglob("*"):
        if path.is_file() and path.suffix != ".pdf":
            text = path.read_text(encoding="utf-8")
            assert "/Users/" not in text and "gmail" not in text.lower(), path


# --- The Space's own files -------------------------------------------------

def space_readme():
    text = (PROJECT / "space" / "README.md").read_text(encoding="utf-8")
    _, header, body = text.split("---", 2)
    return yaml.safe_load(header), " ".join(body.split())


def test_space_header():
    header, _ = space_readme()
    assert header["sdk"] == "gradio"
    assert header["sdk_version"] == "5.49.1"
    assert str(header["python_version"]).startswith("3.12")
    assert header["app_file"] == "app.py"
    assert header["title"] == "Flood Policy Finder (unofficial demo)"
    assert len(header["short_description"]) <= 60


def test_space_page_carries_the_disclaimers():
    _, body = space_readme()
    for required in [
        "Unofficial demo",
        "not affiliated with FEMA",
        "Not advice",
        "2024 edition",
        "not your policy",
        "can be wrong",
    ]:
        assert required in body
    for old in ["Writer", "LibreOffice"]:
        assert old not in body


def test_nothing_of_the_old_guide_is_left():
    for old in ["data/guide.pdf", "data/LICENSE-guide.md"]:
        assert not (PROJECT / old).exists()
    assert not list((PROJECT / "docs" / "superpowers").glob("*/2026-12-08-*"))


def test_space_requirements_are_the_project_pins_plus_spaces():
    ours = (PROJECT / "requirements.txt").read_text().split()
    theirs = (PROJECT / "space" / "requirements.txt").read_text().split()
    assert theirs == ours + ["spaces"]
    assert f"gradio=={space_readme()[0]['sdk_version']}" in theirs
