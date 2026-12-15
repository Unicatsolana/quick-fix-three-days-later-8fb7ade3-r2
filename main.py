#!/usr/bin/env python3
"""Write the one-line status entry to /output/entry.txt (or a given dir)."""

import sys
from pathlib import Path

ENTRY_TEXT = (
    "Status update, day 3: the one-character quick fix is live after a "
    "full rewrite. The character was a minus sign, and we now owe "
    "customers $4 million."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "entry must be one line"
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
