#!/usr/bin/env python3
"""Aica AI vs Bitcoin - one-line make.fun entry."""
import os
from pathlib import Path

LINE = "AI stocks, because Bitcoin needs believers to moon, but AI just needs every company on Earth too scared of being left behind to stop buying."


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line must be 1..180 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
