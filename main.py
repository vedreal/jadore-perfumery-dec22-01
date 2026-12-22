"""Kitchen Perfumery: an original J'adore-inspired DIY perfume recipe.

Writes the recipe text to /output/entry.txt (gate: 1-900 UTF-8 chars).
Standard library only.

Blend architecture (54 drops in 27 ml carrier, ~9% dilution): top 18 drops
for the bright citrus-fruit opening, heart 26 for the luminous white-floral
core, base 10 for the soft musky-vanilla dry-down. All 18 public notes sit
in their named layers; proportions are original, not the proprietary formula.
"""

import os

RECIPE = """Golden Hour, an original J'adore-inspired kitchen perfume (30 ml)
Carrier: 27 ml perfumer's alcohol.
Top: bergamot 5 drops, mandarin 4, pear 3, melon 2, peach 2, magnolia 2.
Heart: jasmine 6, lily-of-the-valley 5, tuberose 4, freesia 3, rose 3, orchid 2, plum 2, violet 1.
Base: musk 4, vanilla 3, cedar 2, blackberry 1.
Use fragrance oils labelled skin-safe at this dilution. In a clean glass bottle, add the base oils to the alcohol and swirl, then stir in the heart oils. Add the top oils last, cap, and shake gently for 10 seconds.
Rest 14 days in a cool dark cupboard, shaking briefly every 2 days; it opens bright and fruity, blooms into a luminous white-floral heart, then settles to soft musky vanilla woods.
Patch-test one drop inside your elbow and wait 24 hours; do not use if it itches or reddens, and keep away from eyes, broken skin, children and flames.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 900, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
