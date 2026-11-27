"""One Word for the Boss: gotaminute.

Writes exactly one word to /output/entry.txt. The word is the boss's
ambush opener, the line every boss says before piling on work.
Deterministic, stdlib only, no randomness, no clock.
"""

import os

WORD = "gotaminute"

# The tie-break counts the entry's bytes, so the file holds exactly the
# word and nothing else: no trailing newline, no extra whitespace.
assert WORD.isalpha() and 1 <= len(WORD) <= 30, "entry must be one word, 1-30 chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
