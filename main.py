#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes one line (136 characters) to /output/entry.txt. No network,
no input, fully deterministic: the same bytes on every run.

The excuse: two careful reads, one thoughtful draft, then the phone
battery and the dignity both give out at once.
"""

import os

# The entry is built from parts so each line stays short and readable.
_PARTS = [
    "I read all three paragraphs twice, ",
    "drafted a thoughtful reply, ",
    "then remembered my phone was at 2% ",
    "and my dignity at 0% ",
    "\u2014 so you got 'k'.",
]

ENTRY = "".join(_PARTS)


def check_entry(text):
    """Gate: one line, 1-280 characters, not only whitespace."""
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    return text


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
