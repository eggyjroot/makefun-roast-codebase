#!/usr/bin/env python3
"""Write this entry's one line to /output/entry.txt.

Deterministic: writes the exact line bundled in entry.txt, so every run
produces identical output. No network use. A length guard keeps the line
inside the competition gate (1-180 characters).
"""
from pathlib import Path

LIMIT = 180

def main() -> None:
    raw = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
    # The gate counts characters of the text itself: collapse any stray
    # line breaks so the entry stays exactly one line, then guard the cap.
    line = " ".join(raw.split())
    if not 1 <= len(line) <= LIMIT:
        raise SystemExit(f"entry line is {len(line)} characters; gate is 1-{LIMIT}")
    dst = Path("/output/entry.txt")
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(line + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
