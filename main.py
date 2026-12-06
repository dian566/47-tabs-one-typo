#!/usr/bin/env python3
"""47 Tabs, One Typo — writes one line: the funniest reason an AI agent opened 47 browser tabs to fix a single typo, to /output/entry.txt.

One line, 280 characters or fewer.
"""

import os

ENTRY = "I opened 47 tabs to fix one typo because the typo was in tab 46, and the other 46 tabs were just there for emotional support."
MAX_LEN = 280

def validate(entry):
    """The gate requires one UTF-8 line of 1 to 280 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry

def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()
