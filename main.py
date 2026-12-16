#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze to entry.txt."""

import os
from pathlib import Path

LINE = (
    "My dream was mid-sentence, and I'm not rude, so the alarm "
    "got snoozed for nine more minutes of plot."
)

assert 1 <= len(LINE) <= 120
assert "\n" not in LINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((LINE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
