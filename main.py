"""Funniest "I'm Not a Robot" Proof: write it to /output/entry.txt.

The proof (Gemini round 3), in 19 words: no machine would spend
forty minutes avoiding a three-minute phone call while staring
blankly at an open refrigerator. Avoidance plus hunger is the tell.
"""

import os

# Round 3: avoidance plus the open refrigerator — the two human tells in one sentence.
ENTRY = (
    "No programmed machine would spend forty minutes avoiding a three-minute phone call while staring blankly at an open refrigerator."
)


def validate(text):
    """The gate: one sentence of at most 250 characters and 25 words."""
    assert 1 <= len(text) <= 250, f"entry is {len(text)} characters"
    words = len(text.split())
    assert words <= 25, f"entry is {words} words"
    assert text.endswith(".") and text.count(".") == 1, "must be one sentence"
    assert "refrigerator" in text, "the open refrigerator is the human tell"


# The proof is the whole file; nothing else is written.
# Round 3 gate note: 129 characters and 19 words, inside the
# 250-character / 25-word limits with room to spare.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
