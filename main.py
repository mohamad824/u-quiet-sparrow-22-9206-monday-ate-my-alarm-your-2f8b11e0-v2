#!/usr/bin/env python3
"""Write the Monday Ate My Alarm excuse entry to /output/entry.txt."""

import os

ENTRY_TEXT = (
    "Monday ate my alarm, my keys hid in yesterday's jeans, "
    "and my coffee stayed home judging me - I am on my way, "
    "powered entirely by spite."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise ValueError(f"entry text exceeds {MAX_CHARS} characters: {len(ENTRY_TEXT)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != ENTRY_TEXT.encode("utf-8"):
        raise RuntimeError("written entry does not match expected text")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
