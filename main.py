#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office.

Writes a single brutally honest but still polite out-of-office auto-reply
(one sentence, at most 200 characters) to /output/entry.txt.

Deterministic: no network, no randomness, no clock reads; repeated runs
produce byte-identical output.
"""

from pathlib import Path

ENTRY = (
    "I'm away until Monday, and honestly your email joins "
    "the 847 unread messages I'm already pretending don't exist \u2014 thank "
    "you for your patience, and I'll reply the moment I stop dreading my inbox."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
