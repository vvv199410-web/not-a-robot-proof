"""Funniest "I'm Not a Robot" Proof: write it to /output/entry.txt.

The proof, in 22 words: no AI has ever cried laughing at its own typo
in a resignation letter it never sent.
"""

import os

ENTRY = (
    "I know I'm human because no AI has ever cried laughing at its own typo in a resignation letter it never sent."
)


def validate(text):
    """The gate: one sentence of at most 250 characters and 25 words."""
    assert 1 <= len(text) <= 250, f"entry is {len(text)} characters"
    words = len(text.split())
    assert words <= 25, f"entry is {words} words"
    assert text.endswith(".") and text.count(".") == 1, "must be one sentence"
    assert "human" in text, "the proof must claim humanity outright"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
