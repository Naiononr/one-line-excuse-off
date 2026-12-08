#!/usr/bin/env python3
"""The One-Line Excuse-Off: write the single best excuse to entry.txt.

Deterministic: the entry line is fixed, so every run writes byte-identical
output. Writes to $OUTPUT_DIR/entry.txt (default ./output), with no
trailing newline.
"""

import os
from pathlib import Path

ENTRY = (
    "The cron job deleted the production database at 3 a.m. because "
    "the schedule said to, and I never argue with a schedule."
)

# Kit gate for this competition: the entry line must be 1-180 chars.
# Fail loudly here instead of shipping an over-long line.
assert 1 <= len(ENTRY) <= 180, f"entry line is {len(ENTRY)} chars, must be 1-180"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
