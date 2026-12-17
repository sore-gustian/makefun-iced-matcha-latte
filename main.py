"""The Perfect Iced Matcha Latte in Grams.

A small recipe built on one idea: treat the matcha gently,
weigh everything, and let the layers do the showing off.
"""

import os

RECIPE = (
    "Whisk 4g ceremonial matcha with 40g water at 75°C until glossy "
    "and foamy. Stir 12g honey into 160g cold milk, pour over 120g "
    "ice, then float the matcha slowly on top. Tip: keep "
    "milk-to-matcha near 40:1 and never use boiling water — heat "
    "makes matcha bitter, cold milk keeps it sweet and green."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 500, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
