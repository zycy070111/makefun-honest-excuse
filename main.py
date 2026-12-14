#!/usr/bin/env python3
"""The Honest Excuse: one line, slightly too honest to be safe."""

import os
from pathlib import Path

LINE = (
    "I missed it because I spent the week polishing this excuse instead "
    "of doing the work, so please appreciate that this is the final draft."
)


def validate(line: str) -> None:
    """Check the entry is exactly one short sentence on one line."""
    if not line:
        raise ValueError("line must not be empty")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "  " in line or "\t" in line:
        raise ValueError("line must use single spaces only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 140:
        raise ValueError(f"line is {len(line)} chars, over the 140-char limit")
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("line must end with a single full stop")
    if any(mark in line[:-1] for mark in ".!?;"):
        raise ValueError("line must be one sentence")
    if len(line.split()) < 5:
        raise ValueError("line is too short to be an excuse")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
