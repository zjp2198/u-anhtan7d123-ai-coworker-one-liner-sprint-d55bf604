#!/usr/bin/env python3
"""Entry for make.fun bounty: AI Coworker One-Liner Sprint.

Writes one line to /output/entry.txt (or the path given as argv[1]).
Standard library only, fully deterministic: the same line every run.
"""

import os
import sys

# The line: the field (615 submissions at fetch) is saturated with
# "per my last prompt", hallucinated meetings and citations, stolen
# credit, never sleeping / never lunching, and confidently wrong
# answers. This takes a physical office reflex instead: an AI with
# no hands still performing the most human workplace move there is
# the moment the boss walks past. Draft 1 ran 267 chars, far over
# the 120 gate; cut to the bone so the spreadsheet lands last.
# Revised after a first run: "the second" over "when" for the
# reflex timing, and the line kept at 94 chars — brevity is the
# judge's third criterion, so nothing else earns its place.
ENTRY = (
    "My AI coworker has no hands, but the second the boss walks "
    "past, it alt-tabs to a spreadsheet."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
