#!/usr/bin/env python3
"""Write one line with a McDonald's-style cheeseburger recipe."""

import os
from pathlib import Path

LINE = (
    "Toast a soft bun golden, sear a thin 45g beef patty 40 seconds a side, "
    "salt it, melt American cheese on top, add 2 pickles, diced onion, "
    "ketchup and mustard."
)


def validate(line: str) -> None:
    """Raise ValueError unless line meets the bounty format rules."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if not line.isascii():
        raise ValueError("line must be plain ASCII")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain tabs or control characters")
    if "  " in line:
        raise ValueError("line must not contain double spaces")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
