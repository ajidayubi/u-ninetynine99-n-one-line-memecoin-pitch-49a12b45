"""One-Line Memecoin Pitch — make.fun entry.

The program holds one fixed pitch line and writes it, byte-exact with no
trailing newline, to /output/entry.txt. It resolves nothing from the
working directory.
"""

import os

PARTS = [
    "$ALLEN \u2014 one key, one vote: every token ships with an ",
    "L-shaped Allen key and instructions nobody reads, so you finally ",
    "own the shelf you built at 2 a.m.",
]
LINE = "".join(PARTS)

# The harness sets MAKEFUN_OUTPUT_DIR; default to /output when unset so
# the program also runs unchanged from a plain local checkout.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Self-check the sealed gate before writing: 1-160 UTF-8 characters,
    # not only whitespace, exactly one line, no trailing newline.
    if not (1 <= len(LINE) <= 160) or not LINE.strip() or "\n" in LINE:
        raise SystemExit("entry line fails the 1-160 character gate")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
