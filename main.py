"""Writes the candle recipe card to /output/entry.txt.

One 220 g jar candle, weighed on a kitchen scale, inspired by the public
notes of Mahogany Teakwood (rich mahogany, black teakwood, dark oak,
frosted lavender). Original home blend, not the brand's formula.
"""

import os

RECIPE = """Mahogany & Teakwood Kitchen Candle (inspired-by, one 220 g jar)

Weigh: 200 g soy-coconut wax flakes; fragrance oils 18 g (9% load) -
mahogany 7 g, black teakwood 6 g, dark oak 3 g, frosted lavender 2 g.
Wick: one CD 12 cotton wick on a stick-on tab, sized for a 75 mm jar.

1. Stick the wick dead-centre in a clean, dry jar; pin it upright with a
   clothespin across the rim.
2. Melt wax in a pouring jug standing in a saucepan of simmering water,
   stirring now and then, to 75 C - never over a direct flame.
3. Off the heat, cool to 65 C, add all 18 g fragrance, stir slowly for a
   full 2 minutes so the oils bind instead of pooling.
4. At 57 C pour in one slow stream. Tap the jar twice to free bubbles,
   then leave it draught-free overnight.
5. Trim wick to 6 mm. Cure 7-10 days: the woods deepen and the lavender
   turns frosty, not soapy.

Burn safe: never leave it lit unattended, 4 hours max per burn, and stop
with 10 mm of wax left so the jar can't overheat."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")

if __name__ == "__main__":
    main()
