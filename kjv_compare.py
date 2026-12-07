import difflib
from kjv_baseline import KJV_BASELINE

KJV_CANDIDATE = {
    "Genesis 1:1": "In the beginning God created the heaven and the earth.",
    "John 1:1": "In the beginning was the Word, and the Word was with God, and the Word was God.",
    "Psalm 23:1": "The LORD is my shepherd; I shall not want.",
}


def compare_verses(reference: str, candidate_text: str) -> dict:
    baseline_text = KJV_BASELINE.get(reference, "")
    matches = baseline_text == candidate_text
    diff = list(
        difflib.unified_diff(
            baseline_text.splitlines(),
            candidate_text.splitlines(),
            fromfile="baseline",
            tofile="candidate",
            lineterm="",
        )
    )
    return {
        "reference": reference,
        "exact_match": matches,
        "diff": diff,
    }


if __name__ == "__main__":
    for ref, text in KJV_CANDIDATE.items():
        result = compare_verses(ref, text)
        print(ref, "-> exact_match:", result["exact_match"])
