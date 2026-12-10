"""Turn the flood policy PDF into text that can be searched.

The file is the 2024 print of 44 CFR Part 61, Appendix A(1), from govinfo.gov. Its first
page begins with the end of another regulation and its last page runs on into a different
policy, so both are cut off here.
"""
import re
from pathlib import Path

from pypdf import PdfReader

PROJECT = Path(__file__).resolve().parent
POLICY_PDF = PROJECT / "data" / "policy.pdf"

# "163 Fed. Emergency Mgmt. Agency, DHS Pt. 61, App. A(1)": the printed page number and
# the running title, which alternate between left and right pages.
HEADER = re.compile(
    r"\s*(\d{3})\s+(?:44 CFR Ch\. I \(10.1.24 Edition\)|Fed\. Emergency Mgmt\. Agency, DHS)"
    r"\s+Pt\. 61, App\. A\(\d\)\s*"
)
FIRST_LINE = re.compile(r"^\s*I\. AGREEMENT", re.MULTILINE)
SIGNATURE = "In Witness Whereof"
# A word broken over two lines, printed as "Insur -" or "adminis-" then the rest.
BROKEN = re.compile(r"([A-Za-z0-9]+)[ \t]?-[ \t]*\n[ \t]*([A-Za-z0-9]+)")
# Beginnings that keep their hyphen: "post-FIRM", "non-owned", "agreed-upon".
COMPOUND = {"agreed", "flood", "non", "post", "self", "single", "water"}


def _rejoin(match: re.Match) -> str:
    left, right = match.groups()
    return f"{left}-{right}" if left.lower() in COMPOUND else left + right


def read_policy(path: Path, clean: bool = True) -> list[tuple[int, str]]:
    """(printed page number, text) for this policy only, line breaks kept.

    `clean` also rejoins words split across lines.
    """
    pages = []
    for page in PdfReader(path).pages:
        text = page.extract_text() or ""
        header = HEADER.match(text)
        if not header:
            raise ValueError(f"{path} does not look like the flood policy print.")
        number, text = int(header.group(1)), text[header.end():]
        if not pages:
            start = FIRST_LINE.search(text)
            if not start:
                raise ValueError(f"{path} does not look like the flood policy print.")
            text = text[start.start():]
        finished = SIGNATURE in text
        if finished:
            text = text[:text.index(SIGNATURE)]
        pages.append((number, BROKEN.sub(_rejoin, text) if clean else text))
        if finished:
            break
    return pages
