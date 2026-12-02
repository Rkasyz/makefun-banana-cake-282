"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the complete recipe to /output/entry.txt.
Python 3.13, standard library only, no network, deterministic.
"""

from pathlib import Path

RECIPE = """ONE POUND BANANA CAKE — golden, buttery, caramelised banana.

Ingredients: flour 1 lb (454 g); butter 1 lb (454 g); sugar 1 lb (454 g); eggs 1 lb (454 g, about 9 large); very ripe bananas 1 lb (454 g peeled, about 4). Plus 1 tsp baking powder, 1/2 tsp salt, 2 tsp vanilla.

Method: Heat oven to 175 C (350 F); line a 23 cm loaf tin. Beat butter and sugar 4 min until pale. Add eggs one at a time, then vanilla. Mash bananas and fold in. Sift in flour, baking powder, salt; fold just until no dry flour shows. Bake 60-70 min until deep gold; a skewer comes out clean. Cool 10 min in tin, then on a rack.

Variations: (1) Chocolate marble — swap 3 tbsp flour for cocoa, swirl through. (2) Spiced walnut — add 1 tsp cinnamon and 100 g chopped walnuts.

Tips: (1) Moist crumb — stop folding once the flour disappears; overmixing toughens it. (2) Even rise — middle shelf; do not open the door before 45 min. (3) Banana flavour — use black-speckled, soft bananas; under-ripe fruit tastes of nothing."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
