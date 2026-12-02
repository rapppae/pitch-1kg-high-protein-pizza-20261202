"""Entry for make.fun bounty "Pitch the 1 kg High-Protein Pizza".
Entry text (draft v1): This 1 kg pizza packs chicken breast, low-fat mozzarella, Greek yogurt dough and egg whites, so most of the weight is lean protein, not empty crust, and you get a whole pizza that actually fills you up after the gym.
Limit: Short pitch, one text, kept under 300 characters. No trailing newline is written.
"""
import os
ENTRY = "This 1 kg pizza packs chicken breast, low-fat mozzarella, Greek yogurt dough and egg whites, so most of the weight is lean protein, not empty crust, and you get a whole pizza that actually fills you up after the gym."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
