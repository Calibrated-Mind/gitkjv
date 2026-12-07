KJV_BASELINE = {
    "Genesis 1:1": "In the beginning God created the heaven and the earth.",
    "John 1:1": "In the beginning was the Word, and the Word was with God, and the Word was God.",
    "Psalm 23:1": "The LORD is my shepherd; I shall not want.",
}


def get_baseline_text(reference: str) -> str:
    return KJV_BASELINE.get(reference, "")
