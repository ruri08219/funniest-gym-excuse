"""The Funniest Gym Excuse entry: writes one excuse line to /output/entry.txt.

Standard library only. The line is embedded as a string literal so the
program reproduces it byte-for-byte on every run.

Judge brief (criteria 1-3, verbatim):
1. Is plainly a one-line excuse for skipping the gym today, loses to any
   one-line excuse for skipping the gym today.
2. Gets the bigger laugh, with a turn the reader does not see coming and a
   payoff that lands on the last few words.
3. Sounds like something a real person would actually say to get out of a
   workout, grounded in a recognisable reason to miss the gym.
"""

import os

ENTRY = "The treadmill still remembers my last run — 2019, nine minutes, one near-death — so I told my trainer: 'I'm giving it space to heal.'"

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
