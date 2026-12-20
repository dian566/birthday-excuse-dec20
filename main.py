#!/usr/bin/env python3
"""Write the one-line birthday excuse for the make.fun bounty."""

import os

ENTRY = (
    "I muted the group chat planning your birthday surprise for one meeting, "
    "resurfaced 214 messages later, and became the surprise myself: absent."
)


MAX_CHARS = 200  # the brief caps the excuse at 200 characters
REQUIRED_ANCHORS = ("birthday", "group chat", "214 messages", "absent")


def validate(entry: str) -> str:
    """Fail loudly if the excuse breaks the brief, instead of submitting junk."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry wastes characters on double spaces")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")
    lowered = entry.lower()
    missing = [a for a in REQUIRED_ANCHORS if a.lower() not in lowered]
    if missing:
        raise ValueError(f"entry is missing required anchors: {missing}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
