#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to /output/entry.txt:
one pound each of flour, butter, sugar, eggs and very ripe bananas,
amounts in pounds and grams, mixing and baking steps with times and
temperatures, two variations and three fail-proof tips. The text is
capped at 1000 characters, so every line has to earn its place.
Deterministic: the same text on every run, no input, no network.
"""

import os
from pathlib import Path

RECIPE = """ONE-POUND BANANA CAKE
1 lb (454 g) each: plain flour, butter, caster sugar, eggs (about 9, weighed), very ripe bananas (about 4, black-spotted).
Heat oven to 170°C (325°F). Butter and line a 23 cm tin.
Cream butter and sugar 4 min until pale and fluffy. Beat in eggs one by one, then mash in bananas with 1 tsp vanilla.
Fold in the flour, 2 tsp baking powder and ½ tsp salt until no streaks remain.
Bake 55–60 min, until a skewer comes out with moist crumbs, not wet batter.
Cool 15 min in the tin, then turn out. The crumb is buttery and tender; the kitchen smells of caramelised banana.
VARIATIONS: Fold in 100 g dark chocolate chips + 1 tsp cinnamon; or swap 100 g flour for cocoa and drizzle salted caramel on top.
TIPS: 1) Weigh eggs and bananas — a pound is a pound, and that balance keeps the crumb moist. 2) Stop the moment the flour disappears; overmixed batter rises fast, then sinks. 3) Use bananas so ripe they're nearly black — only their sugars carry banana flavour through the bake."""

OUTPUT_PATH = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters, must be 1-1000"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters)")


if __name__ == "__main__":
    main()
