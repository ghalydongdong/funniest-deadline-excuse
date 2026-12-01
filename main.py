#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Deadline Excuse".

Writes the one-line excuse to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 110 characters, inside the
brief's 120 character limit.
"""

import os

ENTRY = (
    "The deadline and I had a misunderstanding: it thought it was a "
    "deadline, I thought it was a polite suggestion."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
