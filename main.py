"""Entry untuk bounty: suara baterai HP di sisa tiga persen."""

import os

# Vonis baterai: satu baris final, ditulis apa adanya ke file output.
ENTRY_TEXT = (
    "Three percent left. Six hours of morning-routine videos "
    "this week, and you still woke up at noon."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    """Tulis baris entry ke /output/entry.txt dengan newline di akhir."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


def main():
    write_entry()


if __name__ == "__main__":
    main()
