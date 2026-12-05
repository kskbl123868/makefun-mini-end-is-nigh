#!/usr/bin/env python3
"""Write the doomsday prediction to /output/entry.txt.

The entry text lives in entry.txt next to this script; this program
reproduces it exactly so the graded artifact matches the submitted one.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = "February 29, 2028: the world ends on a leap day, because the calendar finally ran out of spare days."


def main() -> None:
    # Enforce the bounty gate locally: 1-200 UTF-8 characters, not blank.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-200 non-blank characters, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
