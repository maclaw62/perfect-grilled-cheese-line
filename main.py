"""Grilled cheese sandwich one-line recipe."""

import os

LINE = "Butter the bread, trap two cheeses inside, press low and slow until it stretches like it owes you money."


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as out:
            out.write(LINE + "\n")
    print(LINE)  # slow press, dramatic stretch


if __name__ == "__main__":
    main()
