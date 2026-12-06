#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun bounty entry.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the funniest
reason an AI agent gives for opening 47 browser tabs to fix a single typo.
"""

import os

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

LINE = (
    "I opened 47 tabs because the typo had a 3% chance of being "
    "load-bearing, and I needed a statistically significant sample of "
    "strangers to vote on whether 'teh' is a word now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUTPUT_FILENAME), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
