#!/usr/bin/env python3
"""Entry for the make.fun bounty "Name the Final Boss".

Writes one final boss name to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: the same bytes on every run. No clock reads, no randomness,
no network, Python 3 standard library only.
"""
import os

LINE = "The Last Liturgy"


def main():
    if not 1 <= len(LINE) <= 60 or not LINE.strip():
        raise SystemExit("entry fails the 1-60 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
