"""Score the chatbot's search against questions with known answers."""
import re

from policy import Clause


def _normal(text: str) -> str:
    """Lower case, one space, and no hyphens, so that split words still match."""
    return re.sub(r"\s*-\s*", "", " ".join(text.split())).lower()


def _opening(needed: str, clauses: list[Clause]) -> str:
    """The first eight words of the needed clause, or of the list it names."""
    for clause in clauses:
        if clause.id == needed:
            words = clause.text
            break
    else:
        child = next(c for c in clauses if c.id.startswith(needed + "."))
        words = f"{child.lead_in} {child.text}"
    return _normal(" ".join(words.split()[:8]))


def needed_found(entry: dict, results: list[dict], clauses: list[Clause]) -> bool:
    """Is every clause the question needs among the results?

    A result with an id also counts for the items inside it, or for the list around it.
    One without (equal-sized chunks) counts if it holds the clause's opening words.
    """
    ids = {clause.id for clause in clauses}

    def shows(result: dict, needed: str) -> bool:
        if "id" not in result:
            return _opening(needed, clauses) in _normal(result["text"])
        got = result["id"]
        return (got == needed or got.startswith(needed + ".")
                # "V.C" shown whole holds V.C.1; a clause of its own does not hold its items.
                or (needed.startswith(got + ".") and got not in ids))

    return all(any(shows(result, needed) for result in results) for needed in entry["needed"])
