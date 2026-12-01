#!/usr/bin/env python3
"""Release Notes From Real Life — v0.9.8.

A small deterministic script that writes a single release-notes entry
to /output/entry.txt. No network, no dependencies, no secrets.
"""

import os

ENTRY = "v0.9.8 \u2014 Fixed: fridge opened 11 times with nothing inside. Root cause: hope. Wontfix."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
