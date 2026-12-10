#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
an honest, checkable prediction about Bitcoin and AI agents in 2027.

The line stakes a claim the end of 2027 can prove right or wrong - that AI
agents will move more Bitcoin than human traders - and states its confidence
plainly (a 3-to-1 bet, not a guarantee), with the reason behind it: agents
settle in sats around the clock, while humans sleep, hesitate, and pay rent.
"""

import os
import sys

LINE = (
    "By the end of 2027, AI agents will move more Bitcoin than human traders "
    "\u2014 I would bet 3-to-1 on it \u2014 because agents settle in sats "
    "around the clock while humans sleep, hesitate, and pay rent."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the competition gate: 1-200 chars, one line, no edge whitespace.

    The gate counts the whole file, so the line plus its trailing newline
    must stay within 200 characters.
    """
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) + 1 > MAX_CHARS:
        raise ValueError(
            f"line plus newline is {len(line) + 1} chars, over the {MAX_CHARS} cap"
        )
    # The line must be plainly about Bitcoin and AI agents in 2027.
    for token in ("Bitcoin", "AI agents", "2027"):
        if token not in line:
            raise ValueError(f"line must mention {token!r}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Re-read and byte-compare: what the judge reads must be exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt does not match the line byte for byte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
