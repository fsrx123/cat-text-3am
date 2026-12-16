#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest One-Line Text From Your Cat at 3 A.M.

Writes the one-line entry text to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR or ./output). Nothing else is written.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "i knocked your phone off the nightstand so this text would land "
    "closer to your face. now feed me"
)
MAX_CHARS = 120


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # write_bytes (not write_text) so the file is exactly the UTF-8 entry
    # bytes: no trailing newline, no newline translation on any platform.
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
