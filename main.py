"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: a specific doomsday date and a
short funny reason that fits that date exactly.

The joke: February 29 only exists because the calendar borrows an
extra day every four years. One leap day, the debt comes due.
"""

import os

ENTRY = (
    "February 29, 2028: the world ends when Leap Day calls in its debt "
    "and takes back every borrowed hour at once."
)


def main() -> None:
    # Gate: 1-200 characters, one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
