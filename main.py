"""Alarm Clock Writes Your Excuse Note (deterministic, stdlib only)."""
import os

ENTRY = (
    "Please excuse him: after 214 mornings of being slapped silent at "
    "7 a.m., I finally chose violence — silence."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
