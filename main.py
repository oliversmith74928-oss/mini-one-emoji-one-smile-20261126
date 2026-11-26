"""One Emoji, One Smile — make.fun bounty entry.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only. Deterministic: the same bytes every run.

The chosen emoji is a sunflower (U+1F33B): warm, sunny, universal —
a stranger anywhere in the world reads it as a small gift of daylight,
with no irony, no in-joke and nothing that could land wrong.
"""

import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write("\U0001F33B")


if __name__ == "__main__":
    main()
