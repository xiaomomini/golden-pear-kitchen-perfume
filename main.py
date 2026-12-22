"""Write the Kitchen Perfumery: An Inspired-by J'adore recipe to /output/entry.txt."""

import os

RECIPE = "PLACEHOLDER: the recipe text goes here."


def main():
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
