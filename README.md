# PDF chatbot

A small learning project: a local website whose chat button answers questions from a PDF
(retrieval-augmented generation). It is built in stages, each of which you can run.

It answers from chapter 2, "Getting Started with Writer", of the LibreOffice Getting
Started Guide 26.2 ([credit and licence](data/LICENSE-guide.md)). This is an unofficial
demo, not affiliated with LibreOffice or The Document Foundation.

Based on the design in Thomas Reid's article
[Build a PDF Chatbot for Your Website with Gradio and Hugging Face ZeroGPU](https://towardsdatascience.com/build-a-pdf-chatbot-for-your-website-with-gradio-and-hugging-face-zerogpu/).
The code, page and sample content here are written separately.

Stages 0 to 5 were first built on a three-page sample for an invented business, Harbour
Lane Bicycle Repairs. To repeat them on it, with its test questions and the results
recorded below, start each command with `PDF_PATH=data/sample.pdf`. Without it, every
stage reads the guide (the questions in `data/questions.json` are about the sample).

## Setup (macOS, Python 3.11)

```bash
python3.11 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements-dev.txt
```

```bash
.venv/bin/python scripts/make_sample_pdf.py
```

```bash
open data/sample.pdf
```

## Documents

- [Design](docs/superpowers/specs/2026-12-08-pdf-chatbot-design.md)
- [Build plan](docs/superpowers/plans/2026-12-08-pdf-chatbot.md)
- [Hosting design](docs/superpowers/specs/2026-12-08-hosted-guide-chatbot-design.md)
- [Hosting plan](docs/superpowers/plans/2026-12-08-hosted-guide-chatbot.md)

## What each stage taught

### Stage 0: setup

A virtual environment keeps this project's libraries apart from everything else, and
pinned versions let a later install get the same ones. The sample PDF gives the chatbot
known facts, and known gaps, to be tested against.

### Stage 1: read the PDF

Run `.venv/bin/python 01_read_pdf.py`. A PDF stores positioned text, so headings and
paragraphs run together. This extracted text is all the chatbot can ever know; check it
first when an answer is wrong.

### Stage 2: split into chunks

Run `.venv/bin/python 02_chunk.py`. Models read tokens (pieces of words). Rebuilding
text from this search model's tokens lowercases it and adds odd spaces, so we only use
tokens to find where to cut, then copy the original text. Chunks hold up to 180 tokens,
share up to 30 with their neighbour, and are cut between words. A short last chunk can
be mostly repetition.

### Stage 3: search

Run `.venv/bin/python 03_search.py` (all test questions) or add one question in quotes.
Each chunk and question becomes an embedding; the closest chunks by similarity are
picked from one NumPy array, with no vector database. A score measures how close the
topic is, not whether the answer is there: "Do you repair electric scooters?" (not in
the PDF) scores 0.417, while "Do you take cards?" (in the PDF) scores 0.165. The
threshold stays at 0.10, which only blocks clearly unrelated questions.

### Stage 4: answer

Run `.venv/bin/python 04_answer.py` (all test questions) or add one question in quotes to
see the full prompt. Baseline for the ten questions, with Qwen2.5-0.5B-Instruct:

| Result | Count | Questions |
|---|---|---|
| Right | 4 | Saturday hours, puncture price, labour guarantee, cheques |
| Wrong | 1 | E-bike battery: said "Yes" although the passage said no |
| Made up | 2 | Electric scooters, student discount |
| Refused, model not called | 3 | France, bread, football |

Finding the right passage does not guarantee a right answer, and the instruction to admit
not knowing was never followed. Show visitors the passages, and do not trust the model
unattended.

### Stage 5: website

Run `.venv/bin/python app.py`, open <http://127.0.0.1:7860>, and press Ctrl+C to stop.
Gradio serves the page and queues requests one at a time; the page calls the `answer`
endpoint with Gradio's JavaScript client, loaded from a CDN (so it needs internet).
Only this computer can connect. Answers took about 2 seconds on an M2 with 8 GB. Model
and PDF text is inserted as plain text, never as HTML.

Run the tests with `.venv/bin/pytest -q`.

## Using your own PDF

Put a text PDF (not a scan) with nothing confidential in `data/private/`, which Git
ignores, then set `PDF_PATH` for any stage or the app:

```bash
PDF_PATH=data/private/your-file.pdf .venv/bin/python app.py
```
