#!/usr/bin/env python3
"""Write the one-line entry for the cat-name competition."""

import os
from pathlib import Path

LINE = (
    "Captain Noodle, because he sleeps draped over the laundry basket "
    "with all four legs dangling like wet spaghetti."
)


def main() -> None:
    # The gate accepts one UTF-8 line of 1-280 characters; fail loudly
    # here rather than ship an entry the scorer would reject.
    assert "\n" not in LINE and 1 <= len(LINE) <= 280
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
