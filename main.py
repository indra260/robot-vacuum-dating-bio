#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes a single-line dating-app bio, as written by a robot vacuum
cleaner about itself, to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt). Deterministic, stdlib only, no network.
"""

import os
import sys

ENTRY = (
    "I eat crumbs, fear stairs, get tangled in cables \u2014 "
    "but I always come home to my dock. "
    "Except the sock. We don't talk about the sock."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry length {len(text)} outside gate "
            f"{MIN_CHARS}..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
