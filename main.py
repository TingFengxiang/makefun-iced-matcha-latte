"""Write the iced matcha latte recipe to /output/entry.txt for the judge."""
import os

ENTRY = """Perfect Iced Matcha Latte (350 g glass): 4 g ceremonial matcha, 60 g water at 75 C, 12 g honey, 180 g cold milk, 90 g ice.
1. Sift matcha into a bowl.
2. Add 75 C water; whisk fast in a W motion 20 seconds until glossy and foamy. Never boil: above 80 C matcha turns harsh.
3. Stir in honey until dissolved.
4. Fill glass with ice and milk, float matcha over a spoon for layers, stir once.
Ratio: 1 g matcha : 15 g water : 45 g milk."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
