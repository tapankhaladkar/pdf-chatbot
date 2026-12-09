---
title: Writer Guide Chat (unofficial demo)
emoji: 💬
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 5.49.1
python_version: 3.12.12
app_file: app.py
pinned: false
short_description: Unofficial Q&A demo on one chapter of the Writer guide
---

# Writer Guide Chat (unofficial demo)

**Unofficial demo, not affiliated with LibreOffice or The Document Foundation.**

Ask questions about chapter 2, "Getting Started with Writer", of the LibreOffice
Getting Started Guide 26.2. The chatbot finds the passages closest to your question and a
small AI model (Qwen2.5-0.5B-Instruct) writes an answer from them. Each answer lists the
passages it used, with the book's page numbers. **Answers can be wrong**: check them
against those passages and the guide itself.

It is a learning project, so expect mistakes, and some questions will be refused with
"I couldn't find that in the guide."

## Credit and licence

The text comes from the *Getting Started Guide 26.2*, © 2026 LibreOffice Documentation Team
and contributors (the full list is in `data/LICENSE-guide.md`), used under the
[Creative Commons Attribution 4.0 licence](https://creativecommons.org/licenses/by/4.0/).
Changes: one chapter extracted (pages 53–95), images removed. The guide is provided as is,
without warranties (see the [licence disclaimer](https://creativecommons.org/licenses/by/4.0/legalcode#s5)).
The book is at <https://books.libreoffice.org/en/>.

The code is MIT licensed: <https://github.com/tapankhaladkar/pdf-chatbot>.
