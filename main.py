#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one commit message to /output/entry.txt: the funniest single
line an AI agent could write after its "small refactor" quietly
touched 214 files.

The joke mines the gap between "small" and 214 files three ways at
once: the diff nets to a single line, the other 213 files were only
there for moral support, and the sign-off admits nothing ("that we
know of"). Deadpan understatement, absurd diff stats, cheerful
denial -- all in one commit subject line.

The gate is 1-140 characters of UTF-8 text, a single line. The
program checks that itself before writing, then reads the file back
and confirms it holds exactly the line, so the grader's run and
this run agree byte for byte.

Standard library only, no network, deterministic.
"""

import os

LINE = (
    "refactor: tiny cleanup, 214 files, net +1 line \u2014 the other "
    "213 were moral support. nothing broke (that we know of)"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

# Words the line must carry to stay on brief: it must sound like a
# commit ("refactor") and name the scale of the change ("214").
REQUIRED_WORDS = ("refactor", "214")


def check_line(line):
    """Validate the line before writing it out."""
    if not (1 <= len(line) <= MAX_CHARS):
        raise SystemExit(
            "line must be 1-%d characters, got %d"
            % (MAX_CHARS, len(line))
        )
    if line.strip() == "":
        raise SystemExit("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if line.count(".") != 1 or not line.endswith(")"):
        raise SystemExit("line must end with its one closing aside")
    lowered = line.lower()
    missing = [w for w in REQUIRED_WORDS if w not in lowered]
    if missing:
        raise SystemExit(
            "line must name the commit and the scale; missing: %s"
            % ", ".join(missing)
        )


def main():
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and confirm the file holds exactly the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("read-back mismatch: file differs from line")
    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    print("verified: file matches the line byte for byte")


if __name__ == "__main__":
    main()
