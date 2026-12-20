"""Write Mom's first-ever text to /output/entry.txt."""

import os

LINE = (
    'HOW DO I UNSEND "YOUR FATHER SNORES LIKE A BROKEN LAWNMOWER" '
    "FROM THE CHURCH GROUP? QUICK, PASTOR IS TYPING. LOVE, MOM"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
