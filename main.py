#!/usr/bin/env python3
"""Office Joke Open entry.

Writes a single-line office joke (at most 200 characters) to
/output/entry.txt, where /output is MAKEFUN_OUTPUT_DIR when set.
"""

import os

ENTRY = "The office plant has survived four rounds of layoffs and two CEOs, so HR gave it a performance review."


def main():
    os.umask(0o022)
    # Gate: one line, 1-200 characters, per the bounty rules.
    lines = ENTRY.split("\n")
    if len(lines) != 1:
        raise SystemExit("entry must be exactly one line")
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit("entry must be 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
