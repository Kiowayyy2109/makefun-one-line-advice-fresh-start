#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt, the artifact the make.fun judge reads.

The line was chosen from six candidates against the judge's brief, in
the brief's own order:

  1. On-subject and actionable today: it names a concrete act ("choosing
     one small thing differently today"), not a slogan.
  2. Warmth: it reassures instead of lecturing -- you do not have to
     become someone else to begin again.
  3. Insight: the specific, true point is continuity of self -- a fresh
     start is not a new person, it is the same person acting differently
     in one small place.
  4. Freshness: no journeys, chapters, silver linings, or "new you"
     reinvention talk -- the line turns that trope on its head.
  5. Craft: one sentence, plain words, rhythmic enough to remember.

Candidates considered and set aside (kept in CANDIDATES.md):
  - "Start with the smallest thing you can finish today, and let
    finishing it prove you can begin again." (strong, but too close to
    an already-entered line about the smallest finishable thing)
  - "You don't need a new life today, just one honest hour spent on
    the thing you keep putting off." (runner-up: concrete, warm)
  - "Begin with what your hands can do today, not with the person you
    wish you already were."
  - "Pick the tiniest step you can do before bedtime, then do it --
    that's how starting over starts."
  - "Don't rebuild your whole life this week -- just fix the next
    hour, and let the hours add up."

Gate: the text must be UTF-8, 1-120 characters, not only whitespace.
This line is 94 characters, one sentence, no trailing newline in the
file beyond what the writer adds (the gate counts characters, so the
file holds exactly the line plus a single newline). main() re-reads
the file after writing and re-checks the gate, so a bad edit fails
loudly here instead of silently at grading time.
"""

import os

ADVICE = "A fresh start isn't a new you \u2014 it's the same you, choosing one small thing differently today."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ADVICE.strip()
    if not (1 <= len(text) <= 120):
        raise SystemExit(f"advice line is {len(text)} chars, must be 1-120")
    path = OUTPUT_PATH
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        path = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    # Post-write gate check: re-read what we wrote and verify it is
    # exactly the line the judge will see, inside the 1-120 char gate.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != text + "\n" or not text.strip():
        raise SystemExit(f"gate check failed for {path}: {written!r}")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
