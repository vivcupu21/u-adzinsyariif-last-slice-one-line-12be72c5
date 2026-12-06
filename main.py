"""Last Slice, One Line - make.fun entry.

Writes a single one-liner, spoken by the last slice of pizza left in
the box that nobody took, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line: four people, one box, nobody brave enough to take the last
slice, so the slice spends the night as a monument to good manners.
Setup and punch in one breath, concrete detail (the box, the night,
the people who closed the lid), first-person slice voice, and a fresh
angle - the politeness standoff - instead of the obvious cold-pizza
or nobody-loves-me complaint.

Deterministic: the text is a fixed constant, no randomness, no clock,
no network, no input. Two runs write byte-identical files.
"""

import os

LINE = "Four people, one box, zero volunteers: I have spent the whole night as a monument to good manners."


def main() -> None:
    text = LINE.strip()
    # The house gate: entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Refuse to write a bad line.
    if not 1 <= len(text) <= 140 or not text:
        raise SystemExit("entry line must be 1-140 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
