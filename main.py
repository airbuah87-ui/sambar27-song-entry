#!/usr/bin/env python3
"""Entry for the Song on Repeat one-liner bounty.

Writes a single UTF-8 line to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "'Mr. Brightside' \u2014 I replay it for the jealousy in the second "
    "verse, where the singer stops pretending he's fine and the guitars "
    "start confessing for him."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry length {len(line)} outside 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
