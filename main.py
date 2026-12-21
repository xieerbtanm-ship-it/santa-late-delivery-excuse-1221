#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — make.fun entry.

Writes the excuse line to entry.txt in the output directory.
The output directory defaults to /output and can be overridden for
local testing with the MAKEFUN_OUTPUT_DIR environment variable.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: the reindeer unionized, the sleigh needed a software "
    "update, and your chimney now wants two-factor authentication."
)
EXPECTED_LENGTH = 130


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it is not fit to submit."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry must be {EXPECTED_LENGTH} characters, got {len(line)}"
        )
    return line


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    line = validate(LINE)
    output_path().write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
