"""Entry for make.fun bounty: The Funniest Thing Your Phone Would Say.

Writes one funny line, in the phone's own voice, to /output/entry.txt.
Deterministic: the same line is written on every run.
"""

import os

ENTRY = "I die at 2% every night, get revived every morning, and you still call ME dramatic."


def validate(entry: str) -> None:
    """Enforce the competition gate: UTF-8 text, 1-200 chars, not only whitespace."""
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(entry))
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
