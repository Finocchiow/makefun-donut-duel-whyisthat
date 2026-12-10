"""Donut Duel: Recipes Go Head to Head.

Pandan, coconut milk and gula melaka instead of the vanilla and
chocolate everyone else will bring. Peer review set the salt at a
full 2 percent of the flour and thinned the glaze so it sets as a
shell on warm donuts instead of soaking in and vanishing.
"""

import os

RECIPE = """Pandan Coconut Donuts, Salted Gula Melaka Glaze (10)
Dough: 300g bread flour, 40g sugar, 5g instant yeast, 6g salt, 1 egg (50g), 140ml warm coconut milk (40C), 1 tsp pandan extract, 40g soft butter.
1. Whisk flour, sugar, yeast, salt. Add egg, coconut milk, pandan; mix to a shaggy dough, rest 10 min.
2. Knead in butter gradually, then 8-10 min more, until smooth, elastic, stretching thin without tearing.
3. Cover; proof warm 60-75 min, until doubled.
4. Roll to 12mm on a floured bench. Cut ten 8cm rounds (reroll scraps once), poke 2.5cm holes. On floured parchment, cover, proof 25-30 min, until puffy and a fingertip dent springs back slowly.
5. Heat 1L neutral oil to 175C/350F. Fry 3 at a time, 60-90 seconds per side, deep golden. Drain on a rack 5 min.
Glaze: whisk 120g icing sugar, 1 tbsp coconut milk, 1 tbsp melted gula melaka (or dark brown sugar), 1/4 tsp salt, until it ribbons. Dip warm-not-hot donuts; shower with 30g toasted desiccated coconut. Eat within 2 hours."""


def check(text):
    assert 1 <= len(text) <= 1000
    assert len(text) == 985
    assert "6g salt" in text
    assert "1 tbsp coconut milk, 1 tbsp melted gula melaka" in text
    assert "1/4 tsp salt" in text
    assert "warm-not-hot" in text
    assert "175C/350F" in text
    return text


def main():
    recipe = check(RECIPE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe)


if __name__ == "__main__":
    main()
