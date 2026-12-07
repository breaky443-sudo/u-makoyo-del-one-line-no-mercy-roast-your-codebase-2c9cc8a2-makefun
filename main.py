#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase (make.fun).

The judge is a deadpan senior engineer comparing roasts pairwise. It
weighs, in order: a specific mess a developer would recognize, a joke
that lands on the first read, a real named flaw instead of a vague
insult, every word working in one line under 180 characters, and clean
phrasing.

Why this line works: final_v2_REAL.sh is a filename every developer
has met -- the versioned script nobody owns and nobody trusts. The
turn is not that the script is bad; it is that the last person who ran
it twice never came back, which makes the fear concrete instead of
abstract. One flaw, one file, one consequence.
"""

LINE = (
    "Our deploy script is a 400-line bash file named final_v2_REAL.sh, "
    "and the last person who ran it twice never came back."
)


def main():
    import os

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out = os.path.abspath(out)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not LINE.strip():
        raise SystemExit("refusing to write an empty entry line")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads the entry as a different user, so the output must
    # be world-readable; set 0644 explicitly so it holds under any umask.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
