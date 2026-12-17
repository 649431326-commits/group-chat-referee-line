#!/usr/bin/env python3
"""Write the one-line group-chat referee entry to entry.txt."""

import os
from pathlib import Path

LINE = "Official ruling: it's a draw. Tiebreaker: first to type 'actually' loses; silence starts now."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
