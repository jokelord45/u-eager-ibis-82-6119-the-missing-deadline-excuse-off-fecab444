#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — one sentence, at most 30 words.

Writes the entry sentence to /output/entry.txt (OUTPUT_PATH overrides
it for local test runs).
"""

import argparse
import os
import sys
from pathlib import Path

LINE = "I missed the deadline because I hallucinated the file, committed it confidently, then spent the sprint apologizing to a function that never existed."


def verdicts(line: str) -> list[str]:
    """Return a list of violated constraints (empty if the entry is valid)."""
    problems: list[str] = []
    if line.count(".") != 1:
        problems.append(f"must be exactly one sentence, found {line.count('.')} periods")
    words = len(line.split())
    if words > 30:
        problems.append(f"must be at most 30 words, found {words}")
    if not 1 <= len(line) <= 200:
        problems.append(f"must be 1-200 characters, found {len(line)}")
    return problems


def main() -> None:
    parser = argparse.ArgumentParser(description="Write or validate the entry sentence.")
    parser.add_argument("--validate", action="store_true",
                        help="print the sentence with its word count and constraint verdicts instead of writing it")
    args = parser.parse_args()

    line = LINE.strip()
    problems = verdicts(line)
    if args.validate:
        print(line)
        print(f"words: {len(line.split())} / 30")
        print(f"characters: {len(line)} / 200")
        print(f"sentences: {line.count('.')} / 1")
        if problems:
            for problem in problems:
                print(f"FAIL: {problem}")
            sys.exit(1)
        print("PASS: all constraints satisfied")
        return

    assert not problems, "; ".join(problems)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")  # trailing newline: matches committed entry.txt byte-for-byte
    print(f"Wrote {len(line.split())} words / {len(line)} characters to {out}")


if __name__ == "__main__":
    main()
