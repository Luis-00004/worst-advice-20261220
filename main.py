#!/usr/bin/env python3
"""Worst Advice one-liner entry.

Writes a single UTF-8 line (1-140 chars) to /output/entry.txt.
Optional argv[1] overrides the output path (for local testing).
"""
import os
import sys

LINE = "Use one password everywhere, they said; now a pizza coupon breach lets strangers read my diary, bank, and breakup drafts."


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
