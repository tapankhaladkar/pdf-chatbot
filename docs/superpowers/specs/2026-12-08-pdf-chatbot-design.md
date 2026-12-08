# PDF chatbot: design

Date: 2026-12-08. Status: waiting for approval.

## Why

Learn how a "chat with a PDF" feature works (retrieval-augmented generation, or RAG),
and finish with a small working project to keep and show.

Based on Thomas Reid's article
[Build a PDF Chatbot for Your Website with Gradio and Hugging Face ZeroGPU](https://towardsdatascience.com/build-a-pdf-chatbot-for-your-website-with-gradio-and-hugging-face-zerogpu/).

## Goals

1. You can explain what each part does: reading, splitting, searching, answering, serving.
2. A demo website on your Mac with a chat button that answers from a PDF and shows the
   passages it used.
3. Each stage runs on its own and prints something you can inspect.

**Not goals:** publishing to Hugging Face, adding the chat to an existing website, chat
history, several PDFs, scanned PDFs (OCR), a vector database, production reliability.

**This fails if** it works but you can't follow it, or it presents made-up answers as
reliable.

## Constraints

- Apple M2, 8 GB memory, Python 3.11, models run on the CPU.
- The article's models: `sentence-transformers/all-MiniLM-L6-v2` (search) and
  `Qwen/Qwen2.5-0.5B-Instruct` (answers).
- The article's library versions: gradio 5.49.1, torch 2.8.0, transformers 4.57.1,
  sentence-transformers 5.1.2, pypdf 6.1.3, numpy 2.2.6.
- Downloads: the Python packages (my estimate: several hundred MB) into a `.venv` inside
  the project, and the Qwen model (about 1 GB) into your Hugging Face cache. MiniLM has a
  copy there already.
- Internet is needed for those downloads, and by the web page, which loads Gradio's
  JavaScript client from a CDN.
- We write our own code, page and sample PDF. The article's repository showed no licence.

## Approaches

| Approach | Trade-off | Decision |
|---|---|---|
| Build in stages | Slower to a working chatbot; you see every part | **Picked** |
| Run the author's code, then take it apart | Faster demo; learning by reading; reuse rights unclear | Not picked |
| Rebuild with Ollama or a vector database | Teaches a different system from the article's | Dropped |

## Stages

We stop after each one so you can run it and ask questions, then commit it.

| Stage | Adds | You see | You learn | Done when |
|---|---|---|---|---|
| 0 Setup | Git, `.venv`, `requirements.txt`, sample PDF | The PDF | Project setup | Libraries import |
| 1 Read | `01_read_pdf.py` | Text from each page | What the program actually gets from a PDF | All pages print; blank pages are reported |
| 2 Split | `02_chunk.py` | The article's chunks beside fixed ones | Tokens, chunk size, overlap | Fixed chunks are exact slices of the page text |
| 3 Search | `03_search.py` | Every chunk's score for your question | Embeddings, similarity, threshold | A set of on-topic and off-topic questions has been scored |
| 4 Answer | `04_answer.py` | The prompt, then Qwen's answer | Grounding, and where a small model fails | The same questions answered; mistakes noted |
| 5 Web | `app.py`, `static/index.html` | The website with chat | Gradio queue and API, browser calls | A question typed in the browser gets an answer with its passages |
| 6 Your PDF | Your document | Answers about your content | What changes with real documents | You've tried your own questions |

## How it fits together

- `rag.py` holds the shared logic and grows with the stages: read, split, search, answer.
  The numbered scripts and `app.py` call it.
- Flow: PDF → page text → chunks → embeddings in a NumPy array. A question is embedded,
  the three closest chunks above the threshold go to Qwen, and the page shows the answer
  with those chunks.
- If no chunk passes the threshold, a fixed "I couldn't find that" reply is returned and
  Qwen is not called.
- Errors: an unreadable PDF stops startup with a clear message; questions must be 1–1000
  characters; the page shows request failures in the chat panel.
- Tests (pytest) cover splitting, match selection and question checks without loading the
  large model. Stage 5 is also checked by hand in a browser.
- `README.md` records how to run it and a short note on what each stage taught.

## Changes from the article

- Chunks are cut from the original text, so capitals and punctuation survive.
- Cuts fall between words, so a chunk may hold slightly fewer than 180 tokens and share
  slightly fewer than 30 (agreed at stage 2).
- The server listens on `127.0.0.1` only.
- Runs on the CPU by default (`MODEL_DEVICE` can override).
- The threshold starts at 0.10; we choose the final value from stage 3's scores.

## My calls (change any)

- The sample business is invented, two or three pages, so search has several chunks to
  choose between.
- The `spaces` library and ZeroGPU decorator are left out, since this runs locally. They
  can be added if you publish later.
- Settings carried over from the article: 180-token chunks, 30 overlap, 3 matches,
  180 new tokens per answer, 100-page limit, one request at a time with 16 waiting.
- pytest and a PDF-writing library (for the sample) are the only extra packages.
- A `PDF_PATH` setting chooses the document, defaulting to the sample. Your own PDF in
  stage 6 is kept out of Git.
- Passages are shown with their page numbers.

## Left to the builder

File layout of tests, wording and styling of the page, sample content, and which
PDF-writing library to use.
