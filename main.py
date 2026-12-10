#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
four billion years, to /output/entry.txt. Standard library only, fully
deterministic: the same bytes on every run.
"""

import os

# The entry: 111 characters, one line, no trailing newline.
ENTRY = (
    "Four billion years and you have still never seen my other face, "
    "yet every love song claims to know me by heart."
)


def main():
    """Write ENTRY to /output/entry.txt as UTF-8, no trailing newline."""
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
