#!/usr/bin/env python3
"""One Line, One Laugh — writes a single funny line to the output file.

Python 3.13 stdlib only. Writes to MAKEFUN_OUTPUT_DIR when set,
otherwise to a local ./output directory. Always exits 0.
"""

import os
import sys

LINE = "I told my computer I needed space. Now it won't stop deleting my files out of spite."

# The bounty caps a line at 140 chars; keep a safety margin at 120.
MAX_CHARS = 120


def main() -> int:
    try:
        if len(LINE) > MAX_CHARS:
            print(f"error: line is {len(LINE)} chars, over the {MAX_CHARS}-char limit", file=sys.stderr)
            return 0
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "output.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        return 0
    except Exception as exc:  # noqa: BLE001 - must exit 0 even on failure
        print(f"error: {exc}", file=sys.stderr)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
