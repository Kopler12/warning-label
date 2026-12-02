#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label -- a single line of plain text -- to
/output/entry.txt, creating /output if needed.

Deterministic: no network, no randomness, no reading anything outside
this repository. The label is a constant.
"""

import os

LABEL = (
    "WARNING: This human runs on caffeine, spite, and deadlines. "
    "Do not shake. Side effects include overthinking, unscheduled naps, and "
    "finishing everything at 2 a.m."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
