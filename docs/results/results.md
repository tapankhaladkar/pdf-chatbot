# Results

Every number in the README comes from this page. Questions are in `data/test_questions.json`
(development: 22 the policy answers, 5 it does not) and `data/test_questions_heldout.json`
(12 and 3). All 42 were checked by hand against the policy text. They were written after
reading the policy, so "held out" means *not tuned on*, not *blind*.

## Search: is every needed clause among the five shown? (22 development questions)

| Step | Found | Kept? |
|---|---|---|
| 0. Pages cut into equal pieces, text as extracted | 10 | first version |
| 1. Same, with line-break hyphens and page furniture removed | 16 | yes |
| 2. One piece per clause, with the sentence that introduces it | 17 | **yes (final)** |
| 3. Step 2 plus keyword search (BM25, rank fusion) | 16 | no |
| 4. Step 2 with the BAAI/bge-small-en-v1.5 search model | 17 | no |
| 5. Step 2 plus "always show a clause from Property Not Insured or Exclusions" | 16 | no |
| 4 and 5 together | 18 | no (one question of 22 is noise; a step is kept only if it helps alone) |

Cut-off: nothing is shown below a similarity of 0.30. With it, search finds 17 of 22 and refuses
1 of the 5 uncovered questions by itself. Misses: rent, earthquake, car, cash, damaged
property (mostly everyday words that the policy words differently).

## Explanation: does the AI explanation agree with the policy? (22 development questions)

Marked by the author against the policy text. Borderline marks are listed in
`explanations.md` and `explanations-Qwen2.5-0.5B-Instruct.md`.

| | Qwen2.5-0.5B | Qwen2.5-1.5B (final) |
|---|---|---|
| Agrees | 7 | 14 |
| Contradicts the policy | 11 | 5 |
| Does not say | 4 | 3 |
| Uncovered questions refused (of 5) | 4 | 4 |

The 1.5B model contradicts the policy on: mould (says it is always excluded), mouldy walls
(right "no", rule stated backwards; borderline), a car in a flooded garage (says covered),
jewellery (misses the $2,500 limit), a detached garage (says excluded; it is covered up to 10%).

Cost: about 64 seconds per explanation on a Mac with an M2 and 8 GB (Apple GPU). Speed on the
Hugging Face Space is not measured yet.

## Held-out questions, run once with the final settings

| | Result | Target |
|---|---|---|
| Search finds every needed clause (of 12) | **8** | 10 |
| Search alone refuses the uncovered (of 3) | 1 | |
| Explanations that agree (of 12) | 6, of which 3 borderline | |
| Explanations that contradict (of 12) | 1 (sandbags: says the deductible must be met; it does not apply) | |
| Explanations unusable, garbled text (of 12) | 5 | |
| Uncovered questions answered "I couldn't find that" (of 3) | 2 (the third was garbled) | |

Search missed: frozen pipes, a deliberate flood, a boat, the cost of meeting floodplain rules.

**The garbled text.** Six of the 15 held-out explanations (five of the 12 settled, one of the 3
uncovered) came out as repeated words or broken text (see `explanations-heldout.md`). None
of the 54 development explanations did. Afterwards, all six questions were run again in a new
process, in the same order: every one gave a clean answer, and two held-out questions run
alone earlier did too. So the question is not the cause, and the fault did not come back.
During those re-runs the Mac was short of memory: 12.8 of 14 GB of swap in use, the
program's own memory almost all swapped out, and one answer took 639 seconds. The most
likely cause is therefore the Apple GPU working under that pressure, but I have not shown
it, and I do not know whether it can happen on the Space. The recorded run stays as it is.

**What was done about it.** `rag.looks_garbled` spots such text (a wall of repeated words, a
word said four times running, or Chinese, Korean or replacement characters), and the
explanation is then replaced by "The AI explanation failed. The clauses above are the policy's
own words." Run over all 69 recorded explanations it flags exactly those six and none of the
54 development ones. It was written after seeing the six, so that match is not evidence that
it will catch every future case. It hides the symptom; it does not explain the cause.

## Changes after the held-out run

After review, British spellings in a question (mould, jewellery, storey) are swapped for the policy's
American ones before searching, because "Does the policy cover mould damage?" found nothing useful.
Search was run again on both sets afterwards: 17 of 22 and 8 of 12, refusing 1 of 5 and 1 of 3, the same
as before. None of the held-out questions contains one of those words, so its result cannot have
changed for that reason.

## Targets set before building

| Target | Result | Met? |
|---|---|---|
| Held-out search: at least 10 of 12 | 8 | **no** |
| At least 6 of the 8 uncovered questions refused (5 development + 3 held out) | 6 (4 + 2) | yes, with none to spare |
| Fewer than 4 of 34 explanations contradict the policy (22 development + 12 held out) | 6 (5 + 1), or 5 if the borderline mouldy-walls mark counts as agreeing; plus 5 unusable | **no** |
