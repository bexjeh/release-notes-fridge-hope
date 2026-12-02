#!/usr/bin/env python3
"""Release Notes From Real Life — v0.9.8.

A small deterministic script that writes a single release-notes entry
to /output/entry.txt. No network, no dependencies, no secrets.

Output directory behaviour: the MAKEFUN_OUTPUT_DIR environment variable
selects the output directory; when it is unset the entry is written to
/output/entry.txt. The entry is one line of at most 160 characters.
"""

import os

ENTRY = "v0.9.8 \u2014 Fixed: fridge opened 103 times, once for love, twice for revenge, a hundred times for nothing. Root cause: hope. Wontfix."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit("entry must be 1-160 characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
