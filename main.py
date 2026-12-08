"""One-line CAPTCHA joke: writes the entry to /output/entry.txt."""

import os
import sys

LINE = (
    "Select all squares with traffic lights. "
    "No rush — I decided you were a robot three clicks ago."
)


def check(line):
    """Gate: one line, 1-200 chars, real text, no newlines."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) > 200:
        raise ValueError("entry over 200 characters")
    if "\n" in line:
        raise ValueError("entry must stay one line")
    return line


def run():
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(check(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
