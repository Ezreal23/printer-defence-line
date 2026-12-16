#!/usr/bin/env python3
"""The Printer's Defence: one first-person excuse, one line."""
import os
from pathlib import Path

LINE = (
    "In my defence, Tray 2 was empty, my toner was dust, and twelve of you "
    "hit Print at once five minutes before the deadline \u2014 I didn't jam, "
    "I fainted."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
