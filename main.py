"""Midnight Toast — a one-slice, four-ingredient recipe writer.

Writes the competition entry to /output/entry.txt. Deterministic: the
recipe is built from a fixed list of lines, so every run produces
byte-identical output. The program refuses to write an entry outside the
competition's 1-600 character gate.
"""

import os

# One slice of bread + four ordinary pantry ingredients:
# butter, honey, flaky sea salt, black pepper.
LINES = [
    "Midnight Brown-Butter Honey Toast",
    "",
    "Toast 1 thick slice of white bread until golden. "
    "Melt 1 tablespoon of butter in a small pan over medium heat and swirl "
    "it for 60 seconds, until it smells nutty and turns amber — that is "
    "your brown butter. "
    "Pour it over the hot toast, then spoon 1 tablespoon of honey on top "
    "and watch it pull into a slow golden thread. "
    "Finish with a pinch of flaky sea salt and a crack of black pepper. "
    "You bite through crackle, then butter, then a salty-sweet finish that "
    "tastes like 2 a.m. feels.",
]

RECIPE = "\n".join(LINES)


def main() -> None:
    if not 1 <= len(RECIPE) <= 600:
        raise ValueError(f"recipe is {len(RECIPE)} chars, outside 1-600")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
