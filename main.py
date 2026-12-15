"""Write one technically true excuse for being late.

The whole entry is a single line. It is fixed text, so every run
produces exactly the same bytes: no clock, no randomness, no network.
"""

import os

LINE = (
    "Sorry I'm late: I was ready early, sat down for one minute, "
    "a unit I have never measured correctly."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # The gate wants 1-180 characters on one line; fail loudly rather
    # than write an entry that cannot be judged. No trailing newline:
    # the file is the line itself, nothing else.
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE and LINE.strip()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
