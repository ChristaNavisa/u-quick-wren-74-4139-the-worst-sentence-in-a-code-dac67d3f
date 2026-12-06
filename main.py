#!/usr/bin/env python3
"""The Only Passing Test.

Entry for "The Worst Sentence in a Code Review": writes one line, the
single worst sentence you could hear in a code review, to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
"""

import os

ENTRY = "The only test that passes is the one you deleted."


def main():
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return path


if __name__ == "__main__":
    print(main())
