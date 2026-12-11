"""Turn the flood policy PDF into text that can be searched.

The file is the 2024 print of 44 CFR Part 61, Appendix A(1), from govinfo.gov. Its first
page begins with the end of another regulation and its last page runs on into a different
policy, so both are cut off here.
"""
import re
from dataclasses import dataclass
from pathlib import Path

from pypdf import PdfReader

PROJECT = Path(__file__).resolve().parent
POLICY_PDF = PROJECT / "data" / "policy.pdf"
CHUNK_TOKENS = 180
OVERLAP_TOKENS = 30
# The search model reads 256 tokens, two of them its own markers; stay a little under.
SEARCH_TOKENS = 250
# A list's introduction longer than this says something itself, so it is also a clause.
LEAD_IN_WORDS = 60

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


# --- Clauses ---------------------------------------------------------------

ROMANS = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
SECTION_LINE = re.compile(r"([IVX]+)\.\s+([A-Z][A-Z ,\-]+)")
LETTER_LINE = re.compile(r"([A-Z])\.(?:\s+(.*))?")
NUMBER_LINE = re.compile(r"(\d{1,2})\.(?:\s+(.*))?")


@dataclass(frozen=True)
class Clause:
    """One numbered piece of the policy: "V.D.4" is section V, part D, item 4."""

    id: str
    section: str
    lead_in: str  # what the list it sits in says, e.g. "We do not insure ... the following:"
    text: str
    page: int


def _headings(pages: list[tuple[int, str]]) -> list[dict]:
    """Every heading with the lines under it.

    A heading counts only if it is the next one expected (section IV after III, part B
    after A, item 5 after 4), so that "see II.C.6" in a sentence is not mistaken for one.
    """
    nodes: list[dict] = []
    section = 0
    letter, number = None, 0
    for page, text in pages:
        for line in (line.strip() for line in text.split("\n")):
            if not line:
                continue
            title = SECTION_LINE.fullmatch(line)
            if title and section < len(ROMANS) and title[1] == ROMANS[section]:
                section += 1
                letter, number = None, 0
                nodes.append({"parts": (title[1],), "page": page, "title": title[2], "lines": []})
                continue
            if not nodes:
                continue
            roman = ROMANS[section - 1]
            # A long section title carries on in capitals on the next line.
            if len(nodes[-1]["parts"]) == 1 and not nodes[-1]["lines"] and line.isupper():
                nodes[-1]["title"] += " " + line
                continue
            lettered = LETTER_LINE.fullmatch(line)
            numbered = NUMBER_LINE.fullmatch(line)
            if lettered and lettered[1] == (chr(ord(letter) + 1) if letter else "A"):
                letter, number = lettered[1], 0
                nodes.append({"parts": (roman, letter), "page": page, "lines": [lettered[2] or ""]})
            elif numbered and int(numbered[1]) == number + 1:
                number += 1
                parts = (roman, letter, str(number)) if letter else (roman, str(number))
                nodes.append({"parts": parts, "page": page, "lines": [numbered[2] or ""]})
            else:
                nodes[-1]["lines"].append(line)
    return nodes


def parse_clauses(pages: list[tuple[int, str]]) -> list[Clause]:
    """One clause per lowest numbered level, each carrying the sentences that lead into it."""
    nodes = _headings(pages)
    text_of = {node["parts"]: " ".join(" ".join(node["lines"]).split()) for node in nodes}
    parents = {node["parts"][:depth] for node in nodes for depth in range(1, len(node["parts"]))}
    titles = {node["parts"][0]: node["title"].title().replace(" And ", " and ")
              for node in nodes if len(node["parts"]) == 1}
    long = {parts for parts in parents if len(text_of[parts].split()) > LEAD_IN_WORDS}
    # What a list's items repeat: all of a short introduction, the last sentence of a long one.
    leads = {parts: re.split(r"(?<=\.)\s+", text_of[parts])[-1] if parts in long else text_of[parts]
             for parts in parents}
    clauses = []
    for node in nodes:
        parts = node["parts"]
        if parts in parents and parts not in long:
            continue
        above = [leads.get(parts[:depth], "") for depth in range(1, len(parts))]
        clauses.append(Clause(".".join(parts), titles[parts[0]],
                              " ".join(filter(None, above)), text_of[parts], node["page"]))
    return clauses


# --- Chunks for searching ----------------------------------------------------

def search_text(chunk: dict) -> str:
    """What the search sees: the clause with its section and lead-in."""
    return " ".join(filter(None, [f"{chunk['section']}.", chunk["lead_in"], chunk["text"]]))


def _count(tokenizer, text: str) -> int:
    return len(tokenizer(text, add_special_tokens=False, verbose=False)["input_ids"])


def _pieces(clause_id: str, section: str, lead_in: str, text: str, page: int,
            tokenizer) -> list[dict]:
    """The clause as one chunk, or several if the search model could not read it all."""
    room = min(CHUNK_TOKENS, SEARCH_TOKENS - _count(tokenizer, f"{section}. {lead_in}"))
    parts = [text] if _count(tokenizer, text) <= room else split_text(
        text, tokenizer, size=room, overlap=min(OVERLAP_TOKENS, room // 4))
    # A part is only for searching: what is shown and explained is the whole clause.
    whole = {"whole": text} if len(parts) > 1 else {}
    return [{"id": clause_id, "section": section, "lead_in": lead_in, "text": part, "page": page,
             **whole} for part in parts]


def make_chunks(clauses: list[Clause], tokenizer) -> list[dict]:
    """A short lettered part stays whole; otherwise each of its items stands alone."""
    groups: dict[str, list[Clause]] = {}
    for clause in clauses:
        parts = clause.id.split(".")
        # Items of a lettered part (V.C.1) group under it (V.C); others stand alone.
        groups.setdefault(".".join(parts[:2]) if len(parts) == 3 else clause.id, []).append(clause)

    chunks = []
    for group_id, members in groups.items():
        first = members[0]
        if first.id != group_id:
            whole = " ".join(filter(None, [first.lead_in, *(member.text for member in members)]))
            if _count(tokenizer, whole) <= CHUNK_TOKENS:
                chunks += _pieces(group_id, first.section, "", whole, first.page, tokenizer)
                continue
        for member in members:
            chunks += _pieces(member.id, member.section, member.lead_in, member.text,
                              member.page, tokenizer)
    return chunks


# --- Splitting long text -----------------------------------------------------

def split_text(text: str, tokenizer, size: int = CHUNK_TOKENS,
               overlap: int = OVERLAP_TOKENS) -> list[str]:
    """Cut text into pieces of up to `size` tokens, repeating up to `overlap` of them.

    The tokenizer is only used to find where tokens start and end. The pieces are
    cut from the original text, so capitals and punctuation are unchanged, and cuts
    fall between words (unless a single word is longer than a whole piece).
    """
    if not 0 <= overlap < size:
        raise ValueError("Overlap must be at least 0 and smaller than the chunk size.")
    offsets = tokenizer(
        text, add_special_tokens=False, return_offsets_mapping=True, verbose=False,
    )["offset_mapping"]

    def starts_word(index: int) -> bool:
        position = offsets[index][0]
        return position == 0 or text[position - 1].isspace()

    chunks = []
    start = 0
    while start < len(offsets):
        end = min(start + size, len(offsets))
        if end < len(offsets):
            # Move the cut back to the start of the word it would split.
            cut = end
            while cut > start and not starts_word(cut):
                cut -= 1
            if cut > start:
                end = cut
        # From the first character of the first token to the end of the last one.
        chunks.append(text[offsets[start][0]:offsets[end - 1][1]])
        if end == len(offsets):
            break
        # Step back for the overlap, then forward to the next word start.
        following = max(end - overlap, start + 1)
        while following < end and not starts_word(following):
            following += 1
        start = following
    return chunks
