#!/usr/bin/env python3
"""Standup Alibi Sprint -- writes one funny excuse for missing the
morning standup to /output/entry.txt (pure stdlib)."""

import os
import sys


ENTRY = (
    "Sorry I missed standup -- my dog chewed through my laptop charger "
    "at 8:59, and by the time I found a spare cable, the team had "
    "already held a minute's silence for me."
)


def output_dir():
    """Honour the output dir the harness passes, defaulting to /output."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("OUTPUT_DIR", "/output")


def main():
    # Gate: UTF-8 text, 1-180 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 180) or not ENTRY.strip():
        raise SystemExit(
            "entry invalid: %d chars" % len(ENTRY)
        )
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
