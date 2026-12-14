"""Entry for the make.fun bounty: What Your Phone Battery Really Thinks of You.

The program writes a single deadpan line, spoken by a phone battery at
three percent, to /output/entry.txt.
"""

import os

ENTRY = (
    "Three percent left. Six hours of morning-routine videos this week, "
    "and you still woke up at noon."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
