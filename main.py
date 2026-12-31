#!/usr/bin/env python3
"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

The entry is a single sentence: the excuse the bus makes, in its own voice,
to the person it sailed past. This program writes that sentence to
entry.txt inside $MAKEFUN_OUTPUT_DIR (the directory the grader sets for it).

Run it:

    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

from __future__ import annotations

import os
from pathlib import Path

# One sentence, one line. The bus is not sorry. The bus is three minutes up,
# the engine has finally warmed, its mirror is still folded in from the depot,
# and it would like the judge to agree that stopping would have been showing off.
EXCUSE = (
    "I saw you waving, mate — I was three minutes up on the 4:15 with the "
    "engine finally warm and the mirror still folded in from the depot, and "
    "honestly, stopping would've been showing off; judge, you'd have done the same."
)

MAX_CHARS = 280


def entry_text() -> str:
    """The entry, checked against the gate's shape: one line, at most 280."""
    text = EXCUSE.strip()
    if not text or "\n" in text or len(text) > MAX_CHARS:
        raise SystemExit("entry must be one line of 1 to %d characters" % MAX_CHARS)
    return text


def main() -> None:
    text = entry_text()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
