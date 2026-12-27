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


def validate_entry(text: str) -> str:
    """Return the entry line if it passes every gate, else raise ValueError.

    Gates: not whitespace-only, 1-200 characters, single line (no CR/LF),
    and encodable as UTF-8 with a non-empty byte representation.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace-only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry length {len(line)} outside 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    encoded = line.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8-safe
    if len(encoded) < 1:
        raise ValueError("entry encodes to zero UTF-8 bytes")
    return line


def main() -> None:
    line = validate_entry(ENTRY)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
