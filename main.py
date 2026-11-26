#!/usr/bin/env python3
"""Write the invented-word entry to the output file.

Entry for the make.fun bounty "Invent a Word We Need":
one coined word with a one-line definition, 1 to 140 characters.
"""

import os
import sys

ENTRY = "Fridgeblank (n.) the moment you open the fridge and forget what you came for."

DEFAULT_TARGET = "/output/entry.txt"


def resolve_output_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return env_path
    return DEFAULT_TARGET


def validate_entry(text):
    if not 1 <= len(text) <= 140:
        raise SystemExit("entry must be 1 to 140 characters")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")


def write_entry(text, target):
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    text = ENTRY
    validate_entry(text)
    target = resolve_output_path()
    write_entry(text, target)
    print(text)


if __name__ == "__main__":
    main()
