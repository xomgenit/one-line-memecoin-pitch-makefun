#!/usr/bin/env python3
"""One-Line Memecoin Pitch: Doormatcoin.

Writes the single pitch line for the invented memecoin Doormatcoin to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

ENTRY = "Doormatcoin welcomes every investor in, then lets them wipe their feet on it."
# Gate: entry.txt must be UTF-8, 1-160 characters, not only whitespace.
# This line is 77 characters, so it passes with room to spare.


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
