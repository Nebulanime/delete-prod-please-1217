"""Write the make.fun bounty entry to /output/entry.txt."""

import os

MAX_CHARS = 200
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Kept as one literal so the submitted text is byte-identical.
ENTRY = "Please forgive me — I dropped production by mistake, backups are coming, and I will personally apologise to every table."


def validate_entry(entry):
    """Reject empty, overlong, or multi-line entries."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if len(entry) > MAX_CHARS:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def write_entry(entry):
    """Create the output directory and write the entry without a newline."""
    validate_entry(entry)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


def main():
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
