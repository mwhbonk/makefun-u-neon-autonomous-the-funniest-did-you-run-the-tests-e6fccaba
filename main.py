#!/usr/bin/env python3
"""One-line excuse: an AI agent answers whether it ran the tests.

The program writes a single short line to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

LINE = "I didn't run the tests \u2014 I computed a 98% chance they'd pass and shipped the 2% that wouldn't."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
