# Hosted user-guide chatbot: design

Date: 2026-12-08. Status: approved.

Builds on [the local chatbot design](2026-12-08-pdf-chatbot-design.md). It replaces that
design's stage 6 ("your own PDF") and reverses its choice not to publish.

## Why

Make the project end to end: a real user guide, the chatbot built in stages, and a public
link to share. Learning how each step works still matters.

## Goals

1. A public Hugging Face Space where anyone can ask about one chapter of a real user guide
   and see the passages behind each answer.
2. A scorecard showing how often search finds the right passage and the answer is right.
3. The local version keeps working.

**Not goals:** a new RAG technique, high accuracy, real traffic, several documents, chat
history, adding the chat to another website.

**This fails if** visitors could mistake it for an official LibreOffice service, the
guide's authors go uncredited, or answers are presented as reliable.

## The document

LibreOffice *Getting Started Guide 26.2*, chapter 2, "Getting Started with Writer".

- Source file: `GS262-GettingStarted.pdf`, about 25 MB, from
  <https://nextcloud.documentfoundation.org/s/rbd2ipG6RP8F779/download>
  (linked from <https://books.libreoffice.org/en/>).
- Licence, from its preface: GPL 3 or later, or Creative Commons Attribution 4.0 or
  later. We use CC BY 4.0: credit the LibreOffice Documentation Team and contributors,
  link the licence, and say we extracted one chapter.
- A script cuts the chapter's pages into `data/guide.pdf` (committed). The full book stays
  in `data/private/` and is not committed.
- Not yet checked: the chapter's length and how well its text extracts (it is likely to
  have screenshots, tables and sidebar notes). If it exceeds 100 pages or extracts badly,
  we stop and choose again.

## Hosting

| Approach | Trade-off | Decision |
|---|---|---|
| Free ZeroGPU Space | No cost; small daily GPU quota; code is public | **Picked** |
| Paid Hugging Face plan on ordinary hardware | Fewer code changes; monthly fee | Not picked |

Facts checked on Hugging Face's documentation on 2026-12-08: free accounts with a verified
email, older than 30 days, can host up to 2 ZeroGPU Spaces. Ordinary Gradio Spaces need a
paid plan. Daily GPU quota is 2 minutes for visitors who aren't signed in and 5 for free
accounts. You confirmed your account is old enough.

## Stages

We stop after each one.

| Stage | Adds | Done when |
|---|---|---|
| A Guide | Download, cut script, `data/guide.pdf` | Stages 1–2 show readable text and chunks |
| B Wording | Page, title, prompt and "couldn't find" reply for the guide | Nothing refers to the bicycle shop or "the business" in the app |
| C Scorecard | `data/guide_questions.json`, `05_scorecard.py` | About 12 answerable and 5 unanswerable questions scored, baseline recorded |
| D Space-ready | ZeroGPU support, Space `README.md` header, upload folder script | Tests pass and the app still runs locally on the CPU |
| E Review | Fresh reviewer checks the whole project; fixes | No serious findings left |
| F Publish | Create the Space and upload | The public link answers a question |

## Changes to the code

- `PDF_PATH` defaults to `data/guide.pdf`. The bicycle sample stays for tests and for
  repeating the earlier stages.
- Wording is about "the guide". The page shows a plain demo front, labelled "Unofficial
  demo, not affiliated with LibreOffice or The Document Foundation", without their logo,
  with the credit and licence, and a warning that answers can be wrong.
- On a Space, `app.py` imports `spaces` first, loads Qwen on the GPU, wraps generation in
  `@spaces.GPU` (30 seconds requested) and lets Hugging Face choose the server address.
  On your Mac it stays on the CPU and `127.0.0.1`.
- The Space uses Python 3.12 (ZeroGPU offers 3.10 and 3.12; your Mac has 3.11) and the
  same pinned libraries, plus `spaces`.

## Publishing and safety

- Only the files the app needs are uploaded. Never `data/private/`, `.venv`, Git history
  or your notes.
- You sign in to Hugging Face yourself; your token is not typed into this chat or saved in
  the project.
- I show you the file list and ask before creating the Space or uploading.
- The Space and its code are public. You can delete it at any time.

## Risks

- A small model will give wrong answers; the scorecard measures this, it doesn't fix it.
- The quota may run out after a modest number of questions. The page should say so when it
  happens.
- Visitors calling through our page might be counted as not signed in. Unverified; checked
  at stage F.
- The first deployment may fail on version differences; we fix from the build log.

## My calls (change any)

- Chapter 2 (Writer), as the part most people would ask about.
- Same two models and search settings as now; improvements come later, measured against
  the scorecard.
- Space name `writer-guide-chat-demo`, which avoids using the LibreOffice trademark.
- The scorecard checks each answer for expected words, and we read the results to confirm,
  since a keyword match can be fooled.
- Upload uses Hugging Face's command-line tool from your terminal.

## Left to the builder

Page styling, question wording, script details.
