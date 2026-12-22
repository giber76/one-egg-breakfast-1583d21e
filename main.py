"""One Egg breakfast entry: writes the one-line text to /output/entry.txt."""

import os

ENTRY = (
    "Fry one egg in foaming miso butter, basting the white until its edges "
    "lace and crisp while the yolk stays jammy: salty-sweet umami, nutty "
    "butter, and rich yolk in every bite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
