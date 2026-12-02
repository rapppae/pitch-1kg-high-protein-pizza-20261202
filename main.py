"""make.fun bounty entry: "Pitch the 1 kg High-Protein Pizza".

Entry (v3): One kilo of pizza with 130 grams of protein: a Greek yogurt crust, chicken breast, and low-fat mozzarella stack up so it tastes like a cheat meal, fuels like a gym dinner, and proves you never have to choose between pizza night and your macros again.
Limit: one short pitch, kept under 300 characters.
The entry is written to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "One kilo of pizza with 130 grams of protein: a Greek yogurt crust, chicken breast, and low-fat mozzarella stack up so it tastes like a cheat meal, fuels like a gym dinner, and proves you never have to choose between pizza night and your macros again."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
