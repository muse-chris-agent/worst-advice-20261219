#!/usr/bin/env python3
"""Entry for make.fun: "One Line: The Worst Advice You Ever Actually Followed".

Gate: write ONE line to /output/entry.txt, UTF-8, 1-140 characters,
not only whitespace. Brief: the worst advice you ever actually
followed, and what it cost you if it fits; funniest line wins.

Candidates considered (advice quoted + literal disastrous cost):
  A. "'Dress for the job you want,' they said, so I interviewed for
     lifeguard in a three-piece suit and spent my first shift
     swimming in it."  -- visual, but the cost is mild.
  B. "'Honesty is the best policy' -- I called my boss's haircut
     'brave'; my review now calls my communication style brave too."
     -- neat callback, but office-generic.
  C. "'Follow your gut': I ate gas-station sushi because my gut said
     yes; my gut then filed a formal retraction at 3 a.m."
     -- funny, but food-poisoning jokes are crowded.
  D. Dad / "never let them see you sweat" / turtleneck at a July
     wedding / fainting into the cake.  -- chosen: specific scene,
     literal obedience, slapstick cost, punchline lands last.

Draft 1 was valid but flat: no quotation marks around the advice,
and "fainted into the cake" undersold the visual.

Revision 1 (wording): quote the advice so it reads as received
wisdom, add "outdoor" to raise the heat stakes in one word, and
end on "face-first into the cake" so the cost is the last image.
Final line is 129 of 140 characters.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "'Never let them see you sweat,' Dad said, so I wore a turtleneck "
    "to my outdoor July wedding and fainted face-first into the cake."
)


def main() -> int:
    # Revision 2 (validation/print): also reject stray leading/trailing
    # whitespace so the character count the gate sees is exact, and
    # report the output path alongside the line and count.
    if not LINE.strip() or LINE != LINE.strip():
        print("error: line is blank or padded with whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 140:
        print(f"error: line is {len(LINE)} chars, need 1-140", file=sys.stderr)
        return 1
    LINE.encode("utf-8")  # raises if not encodable as UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != LINE:
        print("error: read-back does not match line", file=sys.stderr)
        return 1

    print(LINE)
    print(f"({len(LINE)} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
