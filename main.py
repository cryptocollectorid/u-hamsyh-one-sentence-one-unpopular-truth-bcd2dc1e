#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about everyday life and
the internet to /output/entry.txt (or $OUTPUT_DIR/entry.txt when
set, for local runs).
"""

import os
import sys

ENTRY = (
    "Most people aren't too busy to reply, they're just deciding "
    "whether you're worth the effort."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
