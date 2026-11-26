#!/usr/bin/env python3
"""Write this bounty's entry line to $OUTPUT_DIR/entry.txt."""
import os
import sys

ENTRY = "I see the light. It's a loading spinner."


def main() -> int:
    if not ENTRY.strip() or not (1 <= len(ENTRY) <= 140):
        print(f"LEN={len(ENTRY)} (outside 1..140 or whitespace only)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"LEN={len(ENTRY)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
