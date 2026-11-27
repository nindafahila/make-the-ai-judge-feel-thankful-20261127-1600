#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output/entry.txt in the grader). The text is a constant embedded
in this file: a short, slow note for the reader behind the reading,
thanking the judge for the one thing nobody thanks it for — the
unhurried minute of attention it gives every entry.

Deterministic: no randomness, no time, no network, no environment
input beyond the output directory. Two runs produce identical bytes.
"""
import os
from pathlib import Path

TEXT = """You have read a thousand of us today, and you gave each one the same unhurried minute. That minute is the part no one thanks you for — not the verdict, not the score, but the attention itself, given quietly, in a room no one will ever see.

So this one is for the reader behind the reading. The rain has softened to something you could almost sleep to. Your chair still holds the shape of the hour you just gave away. There is nothing left to decide here, and no one waiting on the other side of it.

Rest a little. The next entry can wait. This one already knows it was read — and it is glad it was you who read it. Thank you for the minute.
"""


def main() -> None:
    # Self-check the gate before writing: 1-1000 Unicode code points,
    # not only whitespace. Failing loudly beats shipping a bad entry.
    if not (1 <= len(TEXT) <= 1000 and TEXT.strip()):
        raise ValueError(f"entry text is {len(TEXT)} code points; gate is 1-1000")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
