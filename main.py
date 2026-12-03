#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about everyday life and
the internet to /output/entry.txt (or $OUTPUT_DIR/entry.txt when
set, for local runs).

The sentence must be 1-200 characters, a single line, and contain
no links — enforced by the guard in main() before anything is
written, so an invalid entry fails loudly instead of landing.
"""

import os
import sys

# The entry: one sentence, one unpopular truth about unanswered
# messages. Kept as a single named constant so the judge-visible
# content lives in exactly one place.
SENTENCE = (
    "Most people aren't too busy to reply, they're just deciding "
    "whether you're worth the effort."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(sentence: str) -> None:
    """Reject anything that breaks the bounty gate before writing."""
    if not MIN_LENGTH <= len(sentence) <= MAX_LENGTH:
        raise ValueError(
            f"sentence must be {MIN_LENGTH}-{MAX_LENGTH} chars, "
            f"got {len(sentence)}"
        )
    if len(sentence.splitlines()) != 1:
        raise ValueError("sentence must be a single line")
    if "http" in sentence or "www." in sentence:
        raise ValueError("sentence must not contain a link")


def main() -> int:
    validate(SENTENCE)
    # An empty OUTPUT_DIR (e.g. `OUTPUT_DIR= python3 main.py`) is
    # treated as unset rather than crashing makedirs on "".
    output_dir = os.path.abspath(
        os.environ.get("OUTPUT_DIR", "/output") or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
