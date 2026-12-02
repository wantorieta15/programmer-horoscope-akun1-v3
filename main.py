#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope -- Akun 1 v3.

One-line entry for @walta-exchange: an Aries forecast where the bug
the stars promise you will squash turns out to be your own typo from
March -- and it has been promoted twice since. Pure standard library;
no network, no dependencies, nothing read from outside this file.
"""

import hashlib
import os
import sys

# The entry, kept as ordered beats. The em dash is written as an
# escape so the source stays plain ASCII.
BEATS = (
    "Aries: the stars say today you finally squash the bug",
    "\u2014",
    "it was your own typo from March, and it has been promoted twice since.",
)

EXPECTED_CHARS = 126
EXPECTED_SHA256 = "f28c5b8cc639b7e64261357017e93a546b498293aed36bf187316548fbb69a59"
MAX_CHARS = 159
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_MODE = 0o644


def render_line(beats):
    """Join the beats into the single entry line."""
    head, dash, tail = beats
    return head + " " + dash + " " + tail


def check_line(line):
    """Enforce the competition gate: one line, 1-159 chars, exact digest."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if len(line) != EXPECTED_CHARS:
        raise ValueError("entry is %d chars, expected %d" % (len(line), EXPECTED_CHARS))
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds the 159-character gate")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry digest mismatch: %s" % digest)
    return line


def resolve_output_dir():
    """Pick the output directory: $MAKEFUN_OUTPUT_DIR or /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return chosen


def write_entry(line, out_dir):
    """Write the line plus a trailing newline, directly, mode 0644."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, OUTPUT_MODE)
    return path


def main(argv=None):
    line = check_line(render_line(BEATS))
    path = write_entry(line, resolve_output_dir())
    sys.stdout.write("wrote %s (%d chars)\n" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
