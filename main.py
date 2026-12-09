"""Funniest "I'm Not a Robot" Proof: write it to /output/entry.txt.

The proof (Gemini revision), in 21 words: only a human can fail
the crosswalk captcha twice and take it as an indictment of their
soul. Bots fail cleanly; humans take it personally.
"""

import os

# Second pass: "indictment of their soul" is the overreaction that proves humanity.
ENTRY = (
    "Only a human can click every crosswalk square twice, fail anyway, and take it as a personal indictment of their soul."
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
