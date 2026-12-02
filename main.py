#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes one line (136 chars) to /output/entry.txt. No network, no input,
fully deterministic: the same bytes every run.
"""
import os

ENTRY = (
    "I read all three paragraphs twice, drafted a thoughtful reply, "
    "then remembered my phone was at 2% and my dignity at 0% "
    "\u2014 so you got 'k'."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
