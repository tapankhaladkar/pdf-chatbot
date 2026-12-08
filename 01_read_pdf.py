"""Stage 1: show the text the program actually gets from the PDF."""
import os
import sys
import textwrap

from rag import read_pages, read_settings


def main() -> None:
    try:
        settings = read_settings(os.environ)
        pages, blank = read_pages(settings.pdf_path)
    except ValueError as error:
        sys.exit(f"Error: {error}")

    print(f"Reading {settings.pdf_path}\n")
    for number, text in pages:
        print(f"=== Page {number}: {len(text)} characters ===")
        # Wrapping is only for the screen; the program holds one long line per page.
        print(textwrap.fill(text, width=88), end="\n\n")
    print(f"Pages with text: {len(pages)}. Blank pages: {blank or 'none'}.")


if __name__ == "__main__":
    main()
