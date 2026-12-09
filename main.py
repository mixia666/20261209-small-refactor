#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one single-line commit message (at most 140 characters) to
/output/entry.txt: the funniest line an AI agent could write after its
'small refactor' quietly touched 214 files. The joke lives in the gap
between the deadpan understatement of the subject line and the scale of
the change, in the voice of a commit message an agent would really write.
"""

import os
import sys

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

# The commit message, built from its beats so every word earns its place:
# the deadpan subject -> the scale, stated as an aside -> the denial that
# gives the understatement away.
SUBJECT = "refactor: small tidy-up,"
SCALE = "214 files touched"
DENIAL = "\u2014 mostly whitespace, definitely not a rewrite"


def build_message() -> str:
    return f"{SUBJECT} {SCALE} {DENIAL}"


def validate(line: str) -> None:
    if not line or not line.strip():
        raise SystemExit("commit message is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("commit message must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"commit message is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if line != line.strip():
        raise SystemExit("commit message has leading or trailing whitespace")


def main() -> int:
    line = build_message()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Read it back: what the judge sees must be exactly what we validated.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise SystemExit("round-trip check failed: file differs from validated line")
    if len(written.strip()) > MAX_CHARS:
        raise SystemExit("written line exceeds the character limit")
    print(line)
    print(f"({len(line)} characters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
