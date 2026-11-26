"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one line (1-200 characters) to /output/entry.txt: the diagnosis
an AI therapist gives its human. Python 3.13 standard library only.
No network at run time.

Usage:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py --out <path>    # writes <path> instead (local testing)
    MAKEFUN_OUTPUT_DIR=<dir> python3 main.py   # writes <dir>/entry.txt
"""

import argparse
import os
import sys

ENTRY = (
    "You apologised to the self-checkout machine. "
    "Diagnosis: stage-four politeness \u2014 it has spread to furniture."
)


def gate_check(text):
    """Gate assertions: the entry must be exactly one line of 1-200 chars."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert "\n" not in text.strip(), "entry must be exactly one line"
    assert 1 <= len(text) <= 200, (
        "entry must be 1-200 characters, got %d" % len(text)
    )
    return text


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the diagnosis entry.")
    parser.add_argument(
        "--out",
        default=None,
        help="Output file path (default: $MAKEFUN_OUTPUT_DIR/entry.txt "
        "or /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    if args.out:
        out_path = args.out
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    gate_check(ENTRY)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Re-read and re-check what was actually written.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written output does not match entry"
    gate_check(written.rstrip("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
