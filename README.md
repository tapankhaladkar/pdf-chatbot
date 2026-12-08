# PDF chatbot

A small learning project: a local website whose chat button answers questions from a PDF
(retrieval-augmented generation). It is built in stages, each of which you can run.

Based on the design in Thomas Reid's article
[Build a PDF Chatbot for Your Website with Gradio and Hugging Face ZeroGPU](https://towardsdatascience.com/build-a-pdf-chatbot-for-your-website-with-gradio-and-hugging-face-zerogpu/).
The code, page and sample content here are written separately.

The sample business, Harbour Lane Bicycle Repairs, is invented.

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
