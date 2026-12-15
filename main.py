#!/usr/bin/env python3
"""Write the one-line status entry to /output/entry.txt (or a given dir)."""

import sys
from pathlib import Path

ENTRY_TEXT = (
    "Status update, day 3: the one-character quick fix is live after a "
    "full rewrite. The character was a minus sign, and we now owe "
    "customers $4 million."
)


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text of 1-280 characters, exactly one line."""
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"


def main() -> None:
    validate(ENTRY_TEXT)
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
