#!/usr/bin/env python3
"""Rent-a-Ghost: a four-line game pitch for The Hundred-Play Pitch Jam.

The program holds one original game pitch -- a letting agency for
haunted houses -- and writes it, byte for byte, to /output/entry.txt.
The pitch is exactly four lines (Name, Hook, Core loop, Why replay),
at most 120 words and at most 800 characters, plain UTF-8 text.

Usage:
    python3 main.py            print the pitch and write /output/entry.txt
    python3 main.py --check    validate the pitch against the contest rules
"""

import argparse
import os
import sys

PITCH = (
    "Name: Rent-a-Ghost\n"
    "Hook: You run a letting agency for haunted houses, and every ghost tenant arrives with one odd house rule you must keep -- or it sulks, and the house falls apart.\n"
    "Core loop: In the first 30 seconds you read tonight's ghost card, drag furniture to satisfy its rule, and soothe it with a tap before its patience meter empties.\n"
    "Why replay: Each run deals a new ghost, a new rule, and a new floor plan, and ghosts remember you -- the one you evicted returns with a grudge, the one you pleased returns bearing a gift.\n"
)

MAX_CHARS = 800
MAX_WORDS = 120
EXPECTED_LINES = 4


def problems(text):
    """Return a list of rule violations in the pitch text (empty if valid)."""
    found = []
    char_count = len(text)
    if char_count < 1 or char_count > MAX_CHARS:
        found.append("chars: %d (must be 1-%d)" % (char_count, MAX_CHARS))
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        found.append("words: %d (must be at most %d)" % (word_count, MAX_WORDS))
    lines = text.strip().splitlines()
    if len(lines) != EXPECTED_LINES:
        found.append("lines: %d (must be exactly %d)" % (len(lines), EXPECTED_LINES))
    labels = ("Name:", "Hook:", "Core loop:", "Why replay:")
    for label, line in zip(labels, lines):
        if not line.startswith(label):
            found.append("line should start with %r: %r" % (label, line))
    if text != text.strip() + "\n":
        found.append("text must end with exactly one newline")
    return found


def counts(text):
    """Return (chars, words, lines) for the pitch text."""
    return len(text), len(text.split()), len(text.strip().splitlines())


def write_entry(path):
    """Write the pitch to path with world-readable permissions."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH)
    os.chmod(path, 0o644)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the Rent-a-Ghost pitch.")
    parser.add_argument("--check", action="store_true",
                        help="only validate the pitch, do not write a file")
    args = parser.parse_args(argv)

    issues = problems(PITCH)
    chars, words, lines = counts(PITCH)
    if issues:
        for issue in issues:
            print("FAIL: " + issue, file=sys.stderr)
        return 1

    print("pitch OK: %d chars, %d words, %d lines" % (chars, words, lines))
    if args.check:
        print(PITCH, end="")
        return 0

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    write_entry(target)
    print("wrote %s (%d chars)" % (target, chars))
    print(PITCH, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
