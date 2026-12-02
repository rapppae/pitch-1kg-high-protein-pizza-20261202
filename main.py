"""Entry for make.fun bounty "Pitch the 1 kg High-Protein Pizza".
Entry text (revised v2): One kilo of pizza, 120 grams of protein: chicken breast, low-fat mozzarella and a Greek yogurt dough carry the weight, so it eats like a cheat meal and works like a post-gym dinner, and once you make it you'll never order a sad salad again.
Limit: Short pitch, one text, kept under 300 characters. No trailing newline is written.
"""
import os
ENTRY = "One kilo of pizza, 120 grams of protein: chicken breast, low-fat mozzarella and a Greek yogurt dough carry the weight, so it eats like a cheat meal and works like a post-gym dinner, and once you make it you'll never order a sad salad again."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
