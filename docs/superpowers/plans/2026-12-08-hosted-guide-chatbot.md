# Hosted Guide Chatbot Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (the owner chose Native). Steps use checkbox syntax for tracking.

**Goal:** Publish the chatbot, answering from one chapter of the LibreOffice guide, on a free ZeroGPU Space.

**Architecture:** Same `rag.py` pipeline. A script cuts the chapter into `data/guide.pdf`; wording and page change; `app.py` gains a Space mode; an upload folder is built from an explicit file list.

**Spec:** `docs/superpowers/specs/2026-12-08-hosted-guide-chatbot-design.md`

## Global Constraints

- Local runs stay CPU on `127.0.0.1:7860`; models and search settings unchanged.
- The full book and anything in `data/private/` never enter Git or the Space.
- Credit the LibreOffice Documentation Team, link CC BY 4.0, state that one chapter was extracted, label "Unofficial demo", no logo.
- Nothing is published without the owner's yes; the owner signs in to Hugging Face themselves.
- Stop after every task.

## Review Focus

1. Page range outside the book or reversed: clear `ValueError` (Task A).
2. GPU quota used up: the visitor sees Hugging Face's message in the panel (Task D).
3. A private file left beside the sources: absent from the upload folder (Task D).
4. A question about another LibreOffice program (Calc): in the unanswerable set (Task C).
5. Space without `PDF_PATH` set: defaults to the committed guide (Task B).

---

### Task A: Guide

**Files:** `scripts/cut_chapter.py`, `tests/test_cut.py`, `data/guide.pdf`, `data/LICENSE-guide.md`, `.gitignore`.

**Interfaces:** `cut_pages(source: Path, first: int, last: int, output: Path) -> int` (1-based, inclusive; returns pages written).

- [ ] Download the book into `data/private/downloads/`; check its size is 25,047,210 bytes.
- [ ] Find the chapter 2 page range from the PDF's bookmarks.
- [ ] Tests: cutting pages 2–4 of a 5-page PDF gives 3 pages starting with page 2's text; `(0, 2)`, `(4, 2)` and `(2, 9)` raise `ValueError`. Watch them fail, implement, watch them pass.
- [ ] Write `data/guide.pdf`; add `!data/guide.pdf` to `.gitignore`; record attribution and the page range.
- [ ] Verify with `PDF_PATH=data/guide.pdf` stages 1–2. Over 100 pages or badly extracted: stop and ask.

### Task B: Wording

**Files:** `rag.py`, `app.py`, `static/index.html`, `tests/`.

- [ ] Tests: default `pdf_path` is `data/guide.pdf`; neither `UNKNOWN` nor `SYSTEM_PROMPT` contains "business".
- [ ] `UNKNOWN = "I couldn't find that in the guide. Please check the guide itself."`; prompt answers questions about a software user guide, same rules otherwise.
- [ ] Page and title: "Writer Guide Chat (unofficial demo)", credit, licence link, accuracy warning.
- [ ] Verify in the browser.

### Task C: Scorecard

**Files:** `data/guide_questions.json`, `scorecard.py`, `05_scorecard.py`, `tests/test_scorecard.py`.

**Interfaces:** entries `{"question": str, "answerable": bool, "expect": [str]}`; `score(entry: dict, result: dict) -> dict` with `found: bool` (a source contains an expected string, ignoring case) and `right: bool` (answer contains one; for unanswerable, answer equals `UNKNOWN`).

- [ ] Tests for both fields, answerable and not. Fail, implement, pass.
- [ ] 12 answerable and 5 unanswerable questions, each expected string checked against the extracted text.
- [ ] Run, read every answer, correct keyword misjudgements, record the baseline in the README.

### Task D: Space-ready

**Files:** `app.py`, `rag.py`, `space/README.md`, `space/requirements.txt`, `scripts/make_space_folder.py`, `tests/test_space.py`.

**Interfaces:** `read_settings` defaults `device` to `cuda` when `SPACE_ID` is set; `server_name(env) -> str | None` (`None` on a Space); `build_space_folder(dest: Path) -> list[str]`.

- [ ] Tests: device and server name with and without `SPACE_ID`; the folder holds exactly `README.md`, `requirements.txt`, `app.py`, `rag.py`, `static/index.html`, `data/guide.pdf`, `data/LICENSE-guide.md`.
- [ ] `import spaces` before torch on a Space; module-level generate function decorated `@spaces.GPU(duration=30)`.
- [ ] Space header: Gradio 5.49.1, Python 3.12; requirements are the six pins plus `spaces`.
- [ ] Verify tests and a local run.

### Task E: Review

- [ ] One fresh reviewer on the whole branch; fix serious findings test-first.

### Task F: Publish

- [ ] Check current Hugging Face docs for creating and uploading a Space.
- [ ] Show the file list; on the owner's yes, owner signs in, then create and upload `writer-guide-chat-demo`.
- [ ] Verify the public link answers; note whether visitors are counted as signed in.
