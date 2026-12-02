"""make.fun bounty entry: "Pitch the 1 kg High-Protein Pizza".

Entry (v4): A full kilo of pizza, 130 grams of protein: Greek yogurt dough, chicken breast, and low-fat mozzarella turn pizza night into a post-gym feast, so you get the cheat-meal joy without blowing your macros or your gains.
Limit: one short pitch, kept under 300 characters.
The entry is written to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "A full kilo of pizza, 130 grams of protein: Greek yogurt dough, chicken breast, and low-fat mozzarella turn pizza night into a post-gym feast, so you get the cheat-meal joy without blowing your macros or your gains."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
