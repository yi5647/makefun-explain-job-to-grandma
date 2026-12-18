"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes the one-line explanation to /output/entry.txt.
"""
import os

LINE = (
    "Grandma, I'm a data analyst: I read the shop's receipts all day and "
    "tell the boss which biscuits people secretly love most."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError("entry must be 1-180 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
