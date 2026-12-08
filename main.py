#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt: one sentence, 1-120 characters, warm, specific,
and something the reader can actually do today.

The advice picks one small, concrete act -- clearing a single corner
of the room -- and lets that act carry the insight: making space is
something you can still do, tonight, even when everything else feels
out of reach. No worn phrases about journeys, chapters or silver
linings; just a gentle instruction and the reason it matters.

Standard library only.
"""

import os

LINE = (
    "Tonight, clear one small corner of your room \u2014 "
    "proof you can still make space for what's next."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
