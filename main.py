#!/usr/bin/env python3
"""The Router's Alibi — a make.fun program/v1 entry.

The program writes exactly one funny line to /output/entry.txt: the excuse
a WiFi router gives for dropping the connection at the worst possible
moment. Pure Python standard library only; no network, no randomness,
no input files. The grader runs it as `python3 -P -s main.py` and reads
the text it leaves behind.

Run locally:
    python3 main.py                 # writes entry.txt
    python3 main.py --check         # validates the line, writes nothing
    MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
"""

import os
import sys

# The line. One sentence, router's voice, names the worst moment and
# swerves where the sentence turns. 140 characters max, no links.
LINE = "Sorry, I cut out during your job interview \u2014 the printer told me you had it in the bag, so I took a break."

LIMIT = 140


def faults(text):
    """List every way `text` would fail the competition's gate."""
    bad = []
    if not isinstance(text, str):
        return ["not text"]
    if len(text) == 0:
        bad.append("empty")
    if len(text) > LIMIT:
        bad.append("too long: %d characters" % len(text))
    if text.strip() == "":
        bad.append("only whitespace")
    if text != text.strip():
        bad.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        bad.append("more than one line")
    if "http://" in text or "https://" in text or "www." in text:
        bad.append("contains a link")
    return bad


def entry_path():
    """Where the grader expects the text: $MAKEFUN_OUTPUT_DIR or /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def write_entry():
    """Write the line, then read it back and confirm it is unchanged."""
    target = entry_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(target, "r", encoding="utf-8") as handle:
        back = handle.read()
    if back != LINE + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    leftovers = faults(back.rstrip("\n"))
    if leftovers:
        print("gate failures: %s" % "; ".join(leftovers), file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (target, len(LINE)))
    return 0


def check_only():
    """Validate the line without writing anything (for local testing)."""
    leftovers = faults(LINE)
    if leftovers:
        print("CHECK FAIL: %s" % "; ".join(leftovers), file=sys.stderr)
        return 1
    print("CHECK OK: %d characters" % len(LINE))
    return 0


def main(argv):
    if "--check" in argv:
        return check_only()
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
