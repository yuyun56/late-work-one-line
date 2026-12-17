#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single line to /output/entry.txt.
"""
import os

ENTRY = (
    "Sorry I'm late — I left early, which apparently inspired my bus, "
    "train, and elevator to take the morning off in solidarity."
)


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
