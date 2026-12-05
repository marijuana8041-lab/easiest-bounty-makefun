#!/usr/bin/env python3
"""The Easiest Bounty in the World.

Writes exactly one word to /output/entry.txt.

The word is "Petrichor": the smell of rain on dry earth. One word,
and it carries a whole weather system in it -- the scent after a
storm, the relief of rain arriving, a sound and a smell at once.
It is beautiful to say, strange enough to remember, and true of
something everyone has felt. That is the whole bounty.
"""

import os

WORD = "Petrichor"


def main():
    # Gate: /output/entry.txt must be 1-280 chars of UTF-8 text,
    # and this bounty is exactly one word.
    assert 1 <= len(WORD) <= 280, f"word is {len(WORD)} chars, must be 1-280"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    assert WORD.isalpha(), "entry must be a single word with no punctuation"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(WORD)
    print(f"Wrote one word to {out_path}: {WORD}")


if __name__ == "__main__":
    main()
