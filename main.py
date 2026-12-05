#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Output contract: exactly one line, UTF-8, 1-140 characters, not only
whitespace. The line is the rice cooker's own voice after nine years on
the counter: "Nine years, one button" is the machine's whole life; the
lid lifted early every night is the one small detail it would have
noticed night after night; the turn lands in the last few words, a
dead-straight confession that the one time it burned the rice, it meant it.
"""

import os
import sys

# The line: machine voice ("Nine years, one button"), one nightly detail
# (the lid lifted early to check on it), twist saved for the end
# ("and I meant it"). ASCII only, so characters == bytes.
ENTRY = (
    "Nine years, one button, and you still lift my lid early to check "
    "on me: I have only burned your rice once, and I meant it."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate (RULES: /output/entry.txt must be UTF-8 text of 1-140 chars,
    # not only whitespace, a single line).
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Print exactly the entry text to stdout, byte-identical to the file:
    # no trailing newline, no size line, nothing else.
    sys.stdout.write(text)
    sys.stdout.flush()


if __name__ == "__main__":
    main()
