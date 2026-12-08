"""Stage 2: split pages into chunks, and compare two ways of doing it."""
import os
import sys
import textwrap

from transformers import AutoTokenizer

from rag import CHUNK_TOKENS, EMBED_MODEL, build_chunks, read_pages, read_settings


def article_first_chunk(text, tokenizer) -> str:
    """The article's method: turn text into token ids, then turn the ids back into text."""
    ids = tokenizer.encode(text, add_special_tokens=False, verbose=False)
    return tokenizer.decode(ids[:CHUNK_TOKENS], skip_special_tokens=True)


def show(label: str, text: str) -> None:
    print(f"--- {label} ---")
    print(textwrap.fill(text, width=88), end="\n\n")


def main() -> None:
    try:
        pages, _ = read_pages(read_settings(os.environ).pdf_path)
    except ValueError as error:
        sys.exit(f"Error: {error}")
    # Only the tokenizer is needed here, not the whole embedding model.
    tokenizer = AutoTokenizer.from_pretrained(EMBED_MODEL)

    print("How one sentence becomes tokens:")
    print(tokenizer.tokenize("Email hello@harbourlane.example, GBP 12."), end="\n\n")

    chunks = build_chunks(pages, tokenizer)
    for number, text in pages:
        ours = [chunk["text"] for chunk in chunks if chunk["page"] == number]
        print(f"=============== Page {number}: {len(ours)} chunks ===============\n")
        show("Article's method, first chunk", article_first_chunk(text, tokenizer))
        show("Our method, first chunk", ours[0])
        if len(ours) > 1:
            show("Our second chunk (its start repeats the end of the first)", ours[1])

    page_text = dict(pages)
    exact = all(chunk["text"] in page_text[chunk["page"]] for chunk in chunks)
    print(f"Total chunks: {len(chunks)}. All are exact slices of their page: {exact}")


if __name__ == "__main__":
    main()
