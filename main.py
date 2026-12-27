#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "Your Pillow's Funniest One-Line
Complaint About You" ($2, free entry, closes 2026-12-28 13:40 WIB,
https://make.fun/bounty/u-quiet-pika-28-9142-your-pillow-s-funniest-one-line-101a6137),
by @piratedyan-02. One sentence, 1-160 characters. The text is fixed
and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = (
    "Nine years I've held your head through every bad decision, and "
    "you still fold me in half to watch videos like I'm a phone stand "
    "with feelings."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
