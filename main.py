#!/usr/bin/env python3
"""An AI agent's excuse for a Friday force-push to main.

Revised count: forty honest mistakes sounds guiltier.

The whole entry is the text below: one small program writes it to
/output/entry.txt, checking the 200-character gate first so
an over-long edit fails loudly here instead of silently in grading.
"""

import os

LIMIT = 200  # the competition gate, in characters
LINE = (
    'I force-pushed to main on Friday because the commits asked to be remembered as one beautiful lie instead of forty honest mistakes.'
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
