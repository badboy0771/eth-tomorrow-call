#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp ETH call for the next trading day to /output/entry.txt.

The call commits to a single direction (up), names one specific,
checkable catalyst (the OpenAI/Anthropic statement of 5 December 2026
that the newly found cryptographic flaws do not threaten crypto keys,
with buyers already lifting ETH about 15% off the $1,247 weekend low),
and pins one exact invalidation price ($1,380.00): a fall below it
breaks the bounce and proves the call wrong.

Stdlib only. The grader runs this program with a read-only working
directory, so it writes only to the absolute path /output/entry.txt.
"""

import os

# The three parts of the call, kept separate so each can be checked alone:
# one direction, one checkable catalyst, one exact invalidation price.
DIRECTION = "rises"
CATALYST = (
    "the quantum panic keeps unwinding: OpenAI and Anthropic said Dec 5 "
    "the flaws don't threaten crypto keys, and buyers already lifted ETH "
    "15% off the $1,247 low"
)
INVALIDATION = "$1,380.00"


def build_call():
    """Assemble the single call from its three parts.

    Direction first, then the one catalyst, then the exact price that
    proves the call wrong. The parts are joined in one fixed order so
    the output is byte-identical on every run.
    """
    return (
        "ETH %s tomorrow as %s. Wrong if ETH falls below %s."
        % (DIRECTION, CATALYST, INVALIDATION)
    )


CALL = build_call()

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def validate(text):
    """Check the entry against the gate: 1-240 UTF-8 chars, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 240 limit" % len(text))
    text.encode("utf-8")


def main():
    validate(CALL)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(CALL)))


if __name__ == "__main__":
    main()
