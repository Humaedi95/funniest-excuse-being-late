#!/usr/bin/env python3
"""One line: the funniest excuse for being late.

Writes a single-line excuse to /output/entry.txt (falling back to
./entry.txt when /output is not writable, e.g. during local testing).

The line itself: specific, absurd, deadpan, and short enough to land
in two seconds.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my GPS rerouted me through a wedding, a parade, "
    "and a goose custody dispute, and the geese had a lawyer."
)


def validate(text: str) -> str:
    """One line, 1-200 characters, no surrounding whitespace."""
    text = text.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    return text


def main() -> None:
    text = validate(EXCUSE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
