"""Entry program: writes the judged matcha recipe to /output/entry.txt."""
from pathlib import Path

ENTRY = """Perfect Iced Matcha Latte (350 g glass): 4 g ceremonial matcha, 60 g water at 75 C, 12 g honey, 180 g cold milk, 90 g ice.
1. Sift matcha into a bowl.
2. Add 75 C water; whisk fast in a W motion 20 seconds until glossy and foamy. Never boil: above 80 C matcha turns harsh.
3. Stir in honey until dissolved.
4. Fill glass with ice and milk, float matcha over a spoon for layers, stir once.
Ratio: 1 g matcha : 15 g water : 45 g milk."""


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
