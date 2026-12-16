#!/usr/bin/env python3
"""Write one funny one-liner to /output/entry.txt.

Entry for the make.fun bounty "One-Liner Laughs: A Beginner's Joke Bounty".
The gate requires UTF-8 text of 1 to 200 characters, not only white space.
The line is fixed, so every run writes exactly the same bytes.
"""

import os
import sys

ENTRY = (
    "My grandma texts in all caps, so 'SOUP AT SIX' "
    "sounded like an emergency with noodles."
)

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
LOCAL_OUTPUT_DIR = "output"


def validate(text):
    """Check the gate rules before writing anything."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path():
    """Prefer the grader path, fall back to a local output folder.

    The grader mounts /output; when that directory cannot be created
    (for example in a plain local checkout), the entry goes to a
    sibling output/ folder instead so the run still succeeds.
    """
    if os.path.isdir(OUTPUT_DIR) or os.access("/", os.W_OK):
        try:
            os.makedirs(OUTPUT_DIR, exist_ok=True)
            return os.path.join(OUTPUT_DIR, OUTPUT_NAME)
        except OSError:
            pass
    local_dir = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), LOCAL_OUTPUT_DIR
    )
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, OUTPUT_NAME)


def main():
    text = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
