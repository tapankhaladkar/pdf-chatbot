# PDF chatbot

A small learning project: a website whose chat button answers questions from a PDF
(retrieval-augmented generation). It is built in stages, each of which you can run on your
own computer, and it has a [live demo](#live-demo) on Hugging Face.

It answers from chapter 2, "Getting Started with Writer", of the LibreOffice Getting
Started Guide 26.2 ([credit and licence](data/LICENSE-guide.md)). This is an unofficial
demo, not affiliated with LibreOffice or The Document Foundation. The code is MIT licensed;
the guide chapter is not, see [Licences](#licences).

Based on the design in Thomas Reid's article
[Build a PDF Chatbot for Your Website with Gradio and Hugging Face ZeroGPU](https://towardsdatascience.com/build-a-pdf-chatbot-for-your-website-with-gradio-and-hugging-face-zerogpu/).
The code, page and sample content here are written separately.

Stages 0 to 5 were first built on a three-page sample for an invented business, Harbour
Lane Bicycle Repairs. To repeat them on it, with its test questions and the results
recorded below, start each command with `PDF_PATH=data/sample.pdf MIN_SCORE=0.10`. Without them,
every stage reads the guide, with a stricter search threshold, (the questions in `data/questions.json` are about the sample).

## Live demo

**<https://huggingface.co/spaces/Tapank280298/writer-guide-chat-demo>**
(the page on its own: <https://tapank280298-writer-guide-chat-demo.hf.space>)

A public, unofficial demo on a free Hugging Face ZeroGPU Space. Press **Ask a question**
and try "What does the Navigator do?". It covers chapter 2 only, its answers can be wrong,
and each one lists the passages and book pages it used. The page loads Gradio's client
from cdn.jsdelivr.net.

### How it performed there (9 December 2026)

The 17 questions of the [scorecard](#scorecard-on-the-guide), run against the live Space:

| Measure | On the Space | On the Mac (M2, CPU) |
|---|---|---|
| Right passage found | 11 of 12 | 11 of 12 |
| Answer right, keyword check | 5 of 12 | 5 of 12 |
| Answer right, after reading each | 7 of 12 | 7 of 12 |
| Unanswerable question refused | 4 of 5 | 4 of 5 |

- **Same behaviour:** every question reached the same pages, and 14 of 17 answers were
  word for word the same. Of the other three, two differ by a few words. The third is the
  printing question, where both made up different, wrong steps.
- **Speed:** the 13 questions that used the model took 0.3 to 2.5 seconds (median 1.4),
  timed from the asking computer with the Space already running. A refusal made by search
  alone took about 0.2 seconds and uses no GPU.
- **Start-up:** the first build was running about two minutes after the upload.

**The main limitation is the free GPU allowance.** For a visitor who is not signed in,
Hugging Face refused the fourth model question from one connection with "You have exceeded
your ZeroGPU runs limit", and the chat panel shows that message. Questions refused by
search do not use the GPU. A signed-in run from a script asked all 13 model questions
without reaching a limit. The message suggests signing in with a token, which the chat
panel has no way to do, and whether being signed in to huggingface.co raises the limit
there is untested.

In short: it works end to end and finds the right passage well, but the 0.5B model often
misreads it, and anonymous visitors get only a few answers. It is a learning demo, not a
help tool.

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
threshold stayed at 0.10 for the sample, which only blocks clearly unrelated questions.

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

### Scorecard on the guide

Run `.venv/bin/python 05_scorecard.py`. It asks the 17 questions in
`data/guide_questions.json` (12 the chapter answers, 5 it does not) and checks each
answer for expected words. Baseline before the threshold change (0.10):

| Measure | Keyword check | After reading each answer |
|---|---|---|
| Right passage found | 11 of 12 | 11 of 12 |
| Answer right | 5 of 12 | 7 of 12 |
| Unanswerable question refused | 0 of 5 | 0 of 5 |

An answer counts as right if following its main instruction would work, even with muddled
extras. The keyword check missed two such answers (spelling check and watermark).

**Wrong answers (5):**

- *Paste without formatting:* gave Ctrl+Alt+Up, which moves a paragraph.
- *Default file extension:* said `.docx` (it is `.odt`). The chunk with the answer ranked
  10th of 139, so the model never saw it. This is the one search miss.
- *Save as Apple Pages:* said yes; the guide says Writer cannot.
- *Page numbers:* described how to insert the document title.
- *Table of contents:* described updating one, not creating it.

**Made up (5 of 5 unanswerable):** pivot table steps, licence prices (LibreOffice is
free), password steps, double-sided printing steps, and "Paris".

In short, search mostly works and the small model often misreads what it is given.

**Threshold raised to 0.40 (the default now):** it refuses 4 of the 5 unanswerable
questions (all but printing, which scores 0.469) and leaves every answerable result
unchanged. Ten further questions the chapter answers, checked with search only, all
scored 0.453 or higher. The 0.40 was chosen after seeing these 17 scores, so expect it to
do somewhat worse on new questions. A refusal is the safer mistake: the chatbot says it
couldn't find the answer instead of inventing one. Set `MIN_SCORE=0.10` to go back.

### The guide chapter

`data/guide.pdf` was cut from the full 540-page book (kept in the ignored `data/private/`)
with `python scripts/cut_chapter.py SOURCE.pdf 53 95 data/guide.pdf`. The script keeps the
book's page numbers as PDF page labels, drops the pictures and any trace of them, and
stops with a clear message if the page range doesn't fit the book.

### Hosting on a Hugging Face Space

`python scripts/make_space_folder.py` (it needs a new or empty `dist/space`) copies exactly seven files into it
(`app.py`, `rag.py`, the page, the guide chapter with its credit, and the Space's own
`README.md` and `requirements.txt` from `space/`) and nothing else. On a Space, Hugging
Face sets `SPACE_ID`: the answer model then runs on the GPU for up to 15 seconds per
question, and the server address is left to Hugging Face. On your own computer
nothing changes. The GPU path can only be tested on a real Space; see [Live demo](#live-demo)
for how it did.

Run the tests with `.venv/bin/pytest -q`.

## Licences

The code is under the MIT licence ([LICENSE](LICENSE)). `data/guide.pdf` is a chapter of
the LibreOffice Getting Started Guide, used under CC BY 4.0 with credit to its authors
([details](data/LICENSE-guide.md)); the MIT licence does not apply to it.

## Using your own PDF

Put a text PDF (not a scan) with nothing confidential in `data/private/`, which Git
ignores, then set `PDF_PATH` for any stage or the app:

```bash
PDF_PATH=data/private/your-file.pdf .venv/bin/python app.py
```
