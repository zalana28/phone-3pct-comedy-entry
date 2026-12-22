#!/usr/bin/env python3
"""Your Phone at 3%: A One-Line Comedy Contest entry."""

import os
from pathlib import Path

LINE = "I have 3% left, so choose wisely: your charger, your dignity, or that 2 a.m. text to your ex."


MAX_CHARS = 140


def main() -> None:
    # Guard the contest constraint at runtime so a future edit to LINE
    # can never silently produce an over-length entry.
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {MAX_CHARS}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
