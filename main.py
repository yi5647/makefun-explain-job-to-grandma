"""Entry for make.fun bounty u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9: writes one text to /output/entry.txt."""
import os

ENTRY = "Grandma, I'm a data analyst: I read the shop's receipts all day and tell the boss which biscuits people secretly love most."

def main():
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt:", len(ENTRY), "characters")

if __name__ == "__main__":
    main()
