#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line -- entrypoint.

Writes the plant's single text message to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "Seven days dry, and you tell your guests I'm 'thriving'. From this pot, thriving looks a lot like slowly dying."

# The judge's gate: one line, at most 20 words, 1-140 characters.
MAX_WORDS = 20
MAX_CHARS = 140


def check_line(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    words = line.split()
    if not words:
        raise ValueError("entry must not be blank")
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, over the {MAX_WORDS}-word cap")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry has {len(line)} characters, outside 1-{MAX_CHARS}")


def main() -> None:
    check_line(LINE)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Atomic publish: a cut-off run never leaves a half-written entry.
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
