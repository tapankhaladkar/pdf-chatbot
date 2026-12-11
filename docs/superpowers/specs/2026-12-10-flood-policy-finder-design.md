# Flood policy fine-print chatbot: design

Date: 10 December 2026. Status: **waiting for approval**. Nothing here is built yet.

## Why

This repository is public so that hiring managers and recruiters can see it. A chatbot that
answers from any PDF is a common portfolio project. This change turns it into one with a
clear problem and a measured result:

> Insurance policies hide limits in their exclusions. Ask this chatbot a question and it
> shows the clauses that bear on it, including the ones that take cover away, then explains
> them in plain words.

A visitor should understand it within seconds. An interviewer should find design choices
backed by numbers.

## What it answers

The question it addresses is **"What does the policy say about this?"**

| Kind of question | Example | Where the answer is |
|---|---|---|
| Is this kind of damage or property covered? | Does the policy cover mould damage? | Exclusions |
| What takes cover away? | When is a sewer backup not covered? | Exclusions |
| Are there limits? | What is the most it pays for artwork? ($2,500 for any one loss) | Property insured, special limits |
| What does a word mean? | What counts as a flood? | Definitions |
| What must I do, and by when? | How long do I have to send a proof of loss? (60 days after the loss) | General conditions |
| How is the payment worked out? | How does the deductible work? | Deductibles |

Where the text itself says yes or no, the reply may too: the policy does not pay additional
living expenses.

It does not answer **"Will my claim be paid?"** That depends on what happened, on the
holder's Declarations Page and endorsements, and on the insurer's assessment, none of which
the app has. Asked "My basement flooded, am I covered?", it shows what the policy covers
and limits in a basement, and gives no verdict.

## The document

The Standard Flood Insurance Policy, Dwelling Form: 44 CFR Part 61, Appendix A(1), 2024
print edition from govinfo.gov (214 KB, 16 pages, about 12,800 words after trimming). It is a US
government work and not under copyright (17 U.S.C. § 105). The file is committed as
`data/policy.pdf`.

What a first look showed (10 December 2026):

- The text extracts in the right order, but hundreds of words are split across lines and
  each page has a running header.
- The file starts with the end of another regulation and ends with the start of a
  different policy (Appendix A(2)). Both must be cut off.
- With today's chunking and search, the right clause was in the top three for 2 of 8
  questions on the raw text and 4 of 8 after trimming and cleaning. This was a rough
  check with a phrase match, not the test set below.

## What a visitor sees

The same floating chat window on a demo page. One question gives one reply:

```
                                  Is mould damage covered?

Here is what the policy says:
  ⚠ Exclusions · V.D.4 · page 163
    "We do not insure for direct physical loss caused ... by ...
     mold damage that results primarily from ..."
  (further clauses, each with section, number and page)

In plain words (AI, can be wrong):
  ...
```

1. The clauses appear first. They come from search alone and use no GPU.
2. The explanation appears only when the visitor presses a button, labelled "Explain in plain words (AI, may be wrong)".
3. If the explanation fails because the free daily allowance is used up, the clauses stay
   and a short note says so in plain words.
4. Clauses from "Property not insured" and "Exclusions" carry a warning mark.
5. If nothing matches well enough, the reply is "I couldn't find that in the policy.
   Please read the policy itself." and the model is not called.

The page states that this is an unofficial demo, not affiliated with FEMA or the National
Flood Insurance Program, not advice, based on the 2024 edition, and not the visitor's own
policy. No FEMA logo or seal is used.

Each question stands alone. There is no conversation memory.

## Approaches considered

| Approach | For | Against |
|---|---|---|
| **A. Clauses first, then a plain-words explanation (chosen)** | Rests on search, which can be improved and measured. Still works when the GPU allowance runs out | Reads less like free conversation |
| B. AI answers first, better search | Least work | The visitor limit stops it, and a confident wrong "you're covered" is the worst possible mistake |
| C. As B, with a larger model | Better wording | Same limit and risk, and more GPU per question |

The explanation is behind a button. This was first designed as automatic; it changed on
2026-12-11 after measuring (see "Targets"). A button also means searching never uses a GPU
run, so a visitor with a small free allowance can search as much as they like.

## How it works

**Reading the policy.** At start-up the app reads `data/policy.pdf`, keeps only Appendix
A(1), removes running headers, rejoins split words, and takes page numbers from the printed
headers (156 to 171).

**Clause-aware chunks.** Instead of equal-sized pieces, each chunk is one numbered clause:
an id such as `IV.5` or `V.D.4`, the section name, the lead-in sentence it belongs to
("We do not insure any of the following:"), its own text, and its page. A clause too long
for the search model is split, and each part keeps the same id and lead-in. Without the
lead-in, a list item does not say whether it is covered or excluded.

**Search.** Meaning search (as now) plus keyword search (BM25, written in the project),
combined by rank. Up to five clauses are shown. One experiment is to always add the best
clause from the two limiting sections when none made the list.

**Explanation.** Qwen2.5-1.5B-Instruct (changed from 0.5B after measuring; 0.5B contradicted
the policy on 11 of 22 settled questions, 1.5B on 5) is given the shown clauses with their
section names. It is told to say what the clauses say, not to promise cover, and to say
when they do not settle the question.

**Web app.** Two endpoints: `search` (no GPU) returns the clauses, then `explain` (GPU)
returns the explanation. `explain` takes only the question and finds the clauses again on
the server, so a visitor cannot feed the model their own text. Searches do not wait in the
queue behind explanations. The safety rules stay: page text is inserted as plain text,
chat markers are defused, and internal errors stay hidden.

## Measuring it

**Test set**, written before any tuning and checked by you against the policy:

| | For development | Held out until the end |
|---|---|---|
| Questions the policy settles, each with the clause ids needed | 22 | 12 |
| Questions the policy does not cover | 5 | 3 |

Many are traps where the answer sits in an exclusion. The eight questions from the first
look go in the development set.

**Search score:** a question counts only if every needed clause is among five results.
Every step is measured with five, so that showing more does not look like an improvement.
Steps 0 and 1 have no clause ids, so there a result counts if it contains the opening words
of the needed clause.

**Refused** means the reply says it could not find the answer, either because search found
nothing or because the explanation says the clauses do not settle it.

**Steps, each measured on the development questions:**

0. Baseline: today's chunking and meaning search on the trimmed, uncleaned text
1. Cleaned text
2. Clause-aware chunks with lead-ins
3. Add keyword search
4. A newer small search model, if its licence allows
5. Always include a limiting clause

A step stays only if it helps. Steps that did not help are reported too.

**Explanation check:** every explanation for the 34 settled questions is marked "agrees
with the clauses", "contradicts them" or "does not say". I mark them and you check my marks.

## Targets

Set now, reported whatever the result:

- Held-out search score of at least 10 of 12.
- At least 6 of the 8 uncovered questions refused. Held-out results are also shown alone.
- **If 4 or more of the 34 explanations contradict the policy (over 1 in 10), the
  automatic explanation changes to a button**, or a larger model is tried and measured.
  Result on the 22 development questions: 0.5B 11 contradict, 1.5B 5 contradict. Both a
  button and the larger model were adopted. The held-out figure is reported as it comes.

## What changes in the repository

**Before anything:** tag today's `main` as `v1-writer-guide`, so the first version stays
available. Work happens on a new branch, `build/flood-policy`. `main` changes only at the
end, so recruiters see a working project throughout.

**Kept and adapted:** `rag.py`, `app.py`, `static/index.html`, `scorecard.py`, the Space
folder script, the Space files, the tests, the MIT licence.

**Removed:** the Writer guide and its licence note and questions, the bicycle sample and
its script and questions, the chapter-cutting script, stage scripts 01 to 05, and the old
design and plan documents. All remain in the tagged version.

**New:** `data/policy.pdf`, a note on its public-domain status, the policy reader, keyword
search, the test set, and one command that prints the results table.

**README, written for a recruiter:** the problem in two lines, a screenshot or short
recording, the live link, the results table step by step, what was learned, the limits,
how to run it, and two lines on the first version.

## Publishing

At the end, and only with your approval at each point: a new Space named
`flood-policy-finder` (you create a new token, and I show the file list first), a live
check that searching still works once the GPU allowance is used up, then removal of the old
Space and the token. The GitHub repository keeps its name.

## Not doing

- Deciding whether a particular claim will be paid, or giving advice
- Other policies, uploading your own PDF, or scanned documents
- Conversation memory
- Paid hosting

## Risks

- **Splitting by clause may misread the numbering.** Tests check known clauses by id.
- **The small model may often be wrong.** The 1 in 10 rule covers this.
- **A small test set can flatter.** The held-out questions are run once, at the end.
- **The policy may be revised.** The page and README state the edition.
- **That searching uses no GPU allowance on the Space is expected, not yet checked.**
