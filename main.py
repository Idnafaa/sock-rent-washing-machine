#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Sock Rent — the washing machine finally explains itself.

One line only, in the machine's own voice: it kept a single black
sock, and it calls that rent. Running this program writes that
confession to entry.txt in the harness output folder.
"""

import os
import sys

# The grievance, in two beats: the taking, then the refusal.
TAKING = "I took one black sock as rent for three years of wet towels"
SETTING = "abandoned in me overnight"
REFUSAL = "I don't do overtime for free"


def confession():
    """Join the beats into the single judged line."""
    return f"{TAKING} {SETTING}; {REFUSAL}."


def output_folder():
    """Where the harness expects entry.txt, with a local fallback."""
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
    return folder


def main():
    line = confession()
    # Gate guard: one line, at most 160 characters, never blank.
    assert "\n" not in line
    assert 1 <= len(line) <= 160, len(line)
    target = os.path.join(output_folder(), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
