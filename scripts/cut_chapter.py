"""Copy a range of pages from one PDF into a new one, without its images.

    python scripts/cut_chapter.py SOURCE FIRST LAST OUTPUT
"""
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def _drop_dangling_draws(page) -> None:
    """Remove commands that draw an object the page no longer has."""
    content = page.get_contents()
    if content is None:
        return
    names = page["/Resources"].get("/XObject") or {}
    content.operations = [
        (operands, operator)
        for operands, operator in content.operations
        if operator != b"Do" or operands[0] in names
    ]
    page.replace_contents(content)


def cut_pages(source: Path, first: int, last: int, output: Path) -> int:
    """Write pages `first` to `last` (counting from 1, both included) to `output`."""
    reader = PdfReader(source)
    total = len(reader.pages)
    if not 1 <= first <= last <= total:
        raise ValueError(f"Cannot take pages {first} to {last}: {source} has {total} pages.")
    # The number printed on the first page, if the book labels its pages with digits.
    label = reader.page_labels[first - 1]
    writer = PdfWriter()
    for index in range(first - 1, last):
        writer.add_page(reader.pages[index])
    writer.set_page_label(
        0, last - first, style="/D", start=int(label) if label.isdecimal() else first,
    )
    # Search only reads text. Leaving images out also avoids copying every picture in a
    # book whose pages share one image list.
    writer.remove_images()
    # With a shared list, pypdf misses the draw commands on later pages.
    for page in writer.pages:
        _drop_dangling_draws(page)
    # Removing a picture leaves its transparency mask in the file, unreachable but
    # still stored. Dropping unreferenced objects removes that last trace of pictures.
    writer.compress_identical_objects(remove_identicals=False, remove_orphans=True)
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("wb") as handle:
        writer.write(handle)
    return last - first + 1


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    source, first, last, output = sys.argv[1:]
    try:
        count = cut_pages(Path(source), int(first), int(last), Path(output))
    except (ValueError, OSError) as error:
        sys.exit(f"Error: {error}")
    print(f"Wrote {count} pages to {output}")
