"""One-line recipe for the perfect grilled cheese sandwich."""

import os

LINE = (
    "Butter the bread, trap two cheeses inside, press low and slow "
    "until it stretches like it owes you money."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # two cheeses, one delicious hostage situation


if __name__ == "__main__":
    main()
