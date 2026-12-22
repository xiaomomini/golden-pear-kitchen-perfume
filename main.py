"""Write the Kitchen Perfumery: An Inspired-by J'adore recipe to /output/entry.txt."""

import os

RECIPE = """Pear and bergamot lift a soft floral heart; musk, vanilla and cedar settle warmly. An original blend inspired by J'adore's public notes, not its formula; one 10 g batch for a 15 ml spray bottle.
Use skin-safe cosmetic fragrance oils/accords; weigh on a 0.01 g scale.
Base (g): musk 0.18, vanilla 0.11, cedar 0.08, blackberry 0.05.
Heart (g): jasmine 0.18, lily-of-the-valley 0.14, tuberose 0.13, freesia 0.10, rose 0.14, orchid 0.09, plum 0.09, violet 0.07.
Top (g): pear 0.14, melon 0.07, magnolia 0.10, peach 0.09, mandarin 0.12, bergamot 0.12.
Oil 2.00 g + perfumer's alcohol 8.00 g = 10.00 g total (20%).
In a clean bottle, add base and swirl, then stir in heart. Add top, pour in alcohol, cap and roll gently.
Macerate sealed in a dark cupboard for 14 days, then rest 24 hours. Patch-test a drop inside the elbow; wait 24 hours and skip if red or itchy."""


def main():
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
