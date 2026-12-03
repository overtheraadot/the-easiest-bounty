#!/usr/bin/env python3
"""The Easiest Bounty in the World — entry: one word.

This program writes exactly one word to entry.txt. The word is
"serendipity": the happy accident of finding something wonderful when
you were not looking for it. It lands in a single breath, it is
beautiful, strange and powerful all at once, and it needs no
explanation or context to hit.

Pure Python 3 standard library. No network, no reads outside this
repository, deterministic output.
"""

import os
import sys

# The one word this entry submits.
WORD = "serendipity"

# Output location: $MAKEFUN_OUTPUT_DIR if set, else /output if it
# exists, else ./out next to this script.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
    "/output" if os.path.isdir("/output") else "./out"
)


def resolve_output_dir() -> str:
    """Return the directory entry.txt should be written to."""
    return OUTPUT_DIR


def main() -> int:
    word = WORD

    # The gate: exactly one word, 1-280 characters, no whitespace.
    assert isinstance(word, str), "word must be a string"
    assert 1 <= len(word) <= 280, "word must be 1-280 characters"
    assert not any(ch.isspace() for ch in word), "word must contain no whitespace"
    assert word.split() == [word], "word must be a single token"

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(word)

    # Read back and verify: the file must contain exactly the one word.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == word, f"entry.txt mismatch: {written!r} != {word!r}"
    assert 1 <= len(written) <= 280, "entry.txt must be 1-280 characters"

    print(f"wrote {out_path}: {word!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
