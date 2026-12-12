# Flood Policy Finder

Insurance policies hide limits in their exclusions. Ask this chatbot a question about the
US Standard Flood Insurance Policy and it shows the clauses that bear on it, including the
ones that take cover away, then (on a button) explains them in plain words.

> **Unofficial demo.** Not affiliated with FEMA or the National Flood Insurance Program.
> Not advice, and this is not your policy. The AI explanation can be wrong.

*Screenshot: to be added.*

**Live demo:** coming (Hugging Face Space, not published yet).

It answers "What does the policy say about this?", never "Will my claim be paid?". The
clauses come from search alone, which uses no GPU. The plain-words explanation, from a
small AI model (Qwen2.5-1.5B-Instruct), runs only when the visitor presses a button, so a
visitor with a small free GPU allowance can search as much as they like.

## What I measured

Search and explanation were checked against 42 questions that I wrote after reading the
policy and checked by hand: 27 for development and 15 held back until the end. "Held back"
means not tuned on, not blind. Every figure below is in
[docs/results/results.md](docs/results/results.md), with the marks of each explanation.

**Search** (22 development questions: is every needed clause among the five shown?)

| Step | Found | Kept? |
|---|---|---|
| Pages cut into equal pieces, text as extracted | 10 | |
| Same, with hyphens and page furniture cleaned | 16 | yes |
| One piece per clause, with its introduction | 17 | **yes** |
| Plus keyword search (BM25) | 16 | no |
| With the bge-small-en-v1.5 search model | 17 | no |
| Plus "always show a limiting clause" | 16 | no |
| Both of those two together | 18 | no (one question of 22 is noise) |

**Explanation** (22 development questions, marked by me against the policy)

| | Qwen2.5-0.5B | Qwen2.5-1.5B (used) |
|---|---|---|
| Agrees with the policy | 7 | 14 |
| Contradicts it | 11 | 5 |
| Does not say | 4 | 3 |

**Held-out questions, run once at the end**

| Target set before building | Result | Met? |
|---|---|---|
| Search finds every needed clause: 10 of 12 | 8 | no |
| At least 6 of 8 uncovered questions refused | 6 | yes, just |
| Fewer than 4 of 34 explanations contradict the policy | 6 | no |

On the held-out questions 6 of 15 explanations also came out as garbled text. That never
happened on the 54 development explanations. Run again in a new process, the same six
questions gave clean answers, and the Mac was short of memory at the time, so I suspect its
GPU under pressure, but I have not shown that, and I do not know whether it can happen on
the Space. The page now replaces any explanation that looks broken with a short note and
keeps the clauses.

## What I learned

- **Cleaning the text mattered more than any search model.** Removing line-break hyphens
  and page headers took search from 10 to 16 of 22. Keyword search, a second search model
  and a "show the limiting clause" rule did not help once the text was clean, so they stay
  off (the code is kept so the numbers can be repeated).
- **Search misses are mostly vocabulary.** People write "rent", "car" or "cash"; the policy
  says other things.
- **A bigger model helps, and is not enough.** 0.5B contradicted the policy on 11 of 22;
  1.5B on 5. The mistakes that remain are the costly kind: a car said to be covered, a
  limit missed. That is why the explanation sits behind a button, labelled as possibly
  wrong, under the clauses it was written from.
- **My own targets were partly missed**, and the README says so rather than moving them.

## Limits

- It does not say whether a claim will be paid, and cannot. It finds and explains words.
- The explanation contradicted the policy on 6 of my 34 questions, and 5 more came out unusable
  in one run on a Mac. A filter now catches broken text, but its cause is not established.
- Everyday words the policy never uses ("rent", "car", "hotel") often find unrelated clauses:
  search only checks that the best match is close, so the other four can be anything. British
  spellings of "mould", "jewellery" and "storey" are mapped to the policy's, other differences
  are not.
- Questions the policy does not cover are refused mostly by the model, not by search: search
  alone refused only 2 of 8.
- Anonymous visitors on Hugging Face's free GPU get only a few explanations. When it runs
  out, the clauses stay and a note says so.
- One policy edition (2024, dwelling form). Other forms differ.
- My questions are 42, written by one person. Treat the numbers as a guide, not a benchmark.

## Run it

Python 3.11. The first run downloads the models (the 1.5B model is about 3 GB).

```bash
python3.11 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements-dev.txt
```

```bash
MODEL_DEVICE=mps .venv/bin/python app.py
```

Open <http://127.0.0.1:7860>. Only this computer can connect. `MODEL_DEVICE=mps` uses a
Mac's GPU; leave it out to use the CPU, which is slower. Other commands:

```bash
.venv/bin/pytest -q
```

```bash
.venv/bin/python evaluate.py
```

`evaluate.py` prints the search steps; `--explain [MODEL]` writes the explanation report for
the development questions, and `--held-out` runs the held-out ones (once, please).
`python scripts/make_space_folder.py` copies exactly the nine files a Hugging Face Space
needs into `dist/space`, which must be new or empty (delete an old one first).

## The first version

This repository began as a chatbot for one chapter of the LibreOffice Writer guide, after
Thomas Reid's article
[Build a PDF Chatbot for Your Website with Gradio and Hugging Face ZeroGPU](https://towardsdatascience.com/build-a-pdf-chatbot-for-your-website-with-gradio-and-hugging-face-zerogpu/).
That version is kept at the tag `v1-writer-guide`. The code, page and policy handling here
are written separately.

## Licences

The code is under the MIT licence ([LICENSE](LICENSE)). `data/policy.pdf` is the Standard
Flood Insurance Policy, Dwelling Form (44 CFR Part 61, Appendix A(1), 2024 print edition),
a work of the United States Government and not subject to copyright; see
[data/NOTICE-policy.md](data/NOTICE-policy.md). The Qwen2.5 models are Apache 2.0.
