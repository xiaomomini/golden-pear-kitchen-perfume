"""Write the Kitchen Perfumery: An Inspired-by J'adore recipe to /output/entry.txt."""

import os

RECIPE = """A pear slice and bergamot zest brighten white petals over musk and vanilla. An original J'adore-inspired blend for one 10 g bottle.
Use ready-to-use, skin-safe fragrance oils or accords; weigh on a 0.01 g scale.
Base (g, total 0.45): musk 0.18, vanilla 0.14, cedar 0.08, blackberry 0.05.
Heart (g, total 0.93): jasmine 0.24, lily-of-the-valley 0.14, tuberose 0.12, freesia 0.10, rose 0.14, orchid 0.07, plum 0.06, violet 0.06.
Top (g, total 0.62): pear 0.15, melon 0.06, magnolia 0.10, peach 0.08, mandarin 0.12, bergamot 0.11.
2.00 g oils + 8.00 g perfumer's alcohol = 10.00 g total (20%).
Add the base to a clean bottle and swirl. Add the heart and swirl; add the top, then alcohol, cap, and roll gently.
Macerate sealed in a cool, dark cupboard for 21 days, swirling daily for a week; then rest 24 hours.
Patch-test a drop on clean skin at the inner elbow for 24 hours; stop if red or itchy."""


def main():
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
