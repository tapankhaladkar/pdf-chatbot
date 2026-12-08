"""Mark one chatbot result against what a test question expects."""
from rag import UNKNOWN


def score(entry: dict, result: dict) -> dict:
    """`found`: a passage holds an expected string. `right`: the answer does.

    For a question the guide does not answer, the only right reply is UNKNOWN.
    This is a keyword check, so it can be fooled: read the answers too.
    """
    expected = [text.lower() for text in entry["expect"]]

    def mentions(text: str) -> bool:
        return any(item in text.lower() for item in expected)

    return {
        "found": any(mentions(source["text"]) for source in result["sources"]),
        "right": mentions(result["answer"]) if entry["answerable"] else result["answer"] == UNKNOWN,
    }
