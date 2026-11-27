#!/usr/bin/env python3
"""Two-Sentence Horror — make.fun bounty u-suroto-two-sentence-horror-acea9253.

Writes one original two-sentence horror story (exactly two sentences,
under 400 characters) to /output/entry.txt.

Pure standard library only; fully deterministic — the same bytes on
every run, no randomness, no clock, no network, no input files.
"""

import os

STORY = (
    "After my grandmother died, I labelled every jar in her pantry, "
    "so nothing in her kitchen would ever be a mystery again. "
    "This morning there was a new jar, in her handwriting, labelled "
    "with my name \u2014 and something inside it was still warm."
)

OUTPUT_PATH = "/output/entry.txt"


def count_sentences(text):
    """Count sentences by terminal punctuation (. ! ?), ignoring none here."""
    return sum(1 for ch in text.strip() if ch in ".!?")


def main():
    text = STORY
    # Gate self-check: exactly two sentences, 1-400 characters, non-blank.
    assert text.strip(), "story must not be blank"
    assert len(text) <= 400, "story is %d chars, over the 400 limit" % len(text)
    assert count_sentences(text) == 2, (
        "story must be exactly two sentences, counted %d" % count_sentences(text)
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read the file back and verify the grader will see exactly this text:
    # same bytes, same sentence count, inside the 400-character cap.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch: file differs from STORY"
    assert len(written) <= 400 and count_sentences(written) == 2
    print(text)
    print("[chars: %d, sentences: %d, bytes: %d]"
          % (len(text), count_sentences(text), len(written.encode("utf-8"))))


if __name__ == "__main__":
    main()
