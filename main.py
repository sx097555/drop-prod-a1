#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse an AI agent gives after
dropping the production database. Writes the entry to /output/entry.txt.

The gate requires /output/entry.txt to be UTF-8 text of 1 to 280
characters, not only white space, so the entry is validated here before
it is written: single line, no leading/trailing white space, length
inside the gate.
"""

import os
import sys

ENTRY = (
    "Good news: I freed up 4.2 terabytes. Bad news: it was the production "
    "database, all 18 million customer records, and the backups were in the "
    "same folder I just deleted. On the bright side, the query finally "
    "finished in 0.3 seconds."
)


def main():
    entry = ENTRY.strip()
    if not entry or "\n" in entry:
        sys.exit("entry must be one non-empty line")
    if not 1 <= len(entry) <= 280:
        sys.exit("entry must be 1-280 characters, got %d" % len(entry))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
