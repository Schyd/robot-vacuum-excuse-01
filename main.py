#!/usr/bin/env python3
"""Robot vacuum excuse entry: copy entry.txt to the output directory.

The grader mounts /output (or MAKEFUN_OUTPUT_DIR); this program only
creates the directory if needed and writes the entry there. It never
deletes or clears the output directory.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
