#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — one sentence, at most 30 words.

Writes the entry sentence to /output/entry.txt (OUTPUT_PATH overrides
it for local test runs).
"""

import os
from pathlib import Path

LINE = "I missed the deadline because I hallucinated the file, committed it confidently, then spent the sprint apologizing to a function that never existed."


def main() -> None:
    line = LINE.strip()
    assert line.count(".") == 1, "entry must be exactly one sentence"
    assert len(line.split()) <= 30, f"entry is {len(line.split())} words, must be at most 30"
    assert 1 <= len(line) <= 200, f"line is {len(line)} characters, must be 1-200"
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(f"Wrote {len(line.split())} words / {len(line)} characters to {out}")


if __name__ == "__main__":
    main()
