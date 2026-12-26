#!/usr/bin/env python3
"""Write the funniest one-line excuse a phone battery gives for dying at 12 percent."""

import os
from pathlib import Path

ENTRY = "12% isn't empty, it's me clocking out before you turn me into a flashlight, GPS, and bad-decision machine."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
