"""Funniest "I'm Not a Robot" Proof: write it to /output/entry.txt.

The proof (Gemini round 2), in 21 words: no bot would spend four
hours dreading a two-minute email and still send it with a typo
in the person's name. Anxiety plus carelessness is the signature.
"""

import os

# Round 2: dread plus a typo — the two human tells in one sentence.
ENTRY = (
    "No bot would spend four hours dreading a two-minute email and still hit send with a typo in the person's name."
)


def validate(text):
    """The gate: one sentence of at most 250 characters and 25 words."""
    assert 1 <= len(text) <= 250, f"entry is {len(text)} characters"
    words = len(text.split())
    assert words <= 25, f"entry is {words} words"
    assert text.endswith(".") and text.count(".") == 1, "must be one sentence"
    assert "typo" in text, "the typo is the human tell"


# The proof is the whole file; nothing else is written.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
