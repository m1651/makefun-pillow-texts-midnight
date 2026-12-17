"""A pillow sends one midnight text."""

import os

LINE = (
    "Midnight check-in: you've flipped me to the cool side twice, "
    "so commitment issues clearly aren't just your dating problem."
)


def main() -> None:
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    print(LINE)


if __name__ == "__main__":
    main()
