---
title: Flood Policy Finder (unofficial demo)
emoji: 🌊
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 5.49.1
python_version: 3.12.12
app_file: app.py
pinned: false
short_description: Find clauses in the US flood insurance policy
---

# Flood Policy Finder (unofficial demo)

**Unofficial demo, not affiliated with FEMA or the National Flood Insurance Program.
Not advice, and this is not your policy.**

Ask what the Standard Flood Insurance Policy (2024 edition, dwelling form) says about a
loss or a word. The page shows the clauses that bear on your question, including the ones
in "Property Not Insured" and "Exclusions" that take cover away. Press the button for a
plain-words explanation from a small AI model (Qwen2.5-1.5B-Instruct). That explanation
**can be wrong**: check it against the clauses, and read the policy itself. It never says
whether a claim will be paid.

Searching the clauses is free for everyone. The explanation uses a small share of a free
daily GPU allowance; when it runs out, the clauses stay and a note says so.

## Source and licence

The text is the Standard Flood Insurance Policy, Dwelling Form, 44 CFR Part 61,
Appendix A(1), 2024 print edition, as published at
<https://www.govinfo.gov/content/pkg/CFR-2024-title44-vol1/pdf/CFR-2024-title44-vol1-part61-appA1.pdf>.
It is a work of the United States Government and is not subject to copyright
([17 U.S.C. § 105](https://uscode.house.gov/us/usc/t17/s105/)). The file is unchanged.

The code is MIT licensed: <https://github.com/tapankhaladkar/pdf-chatbot>.
