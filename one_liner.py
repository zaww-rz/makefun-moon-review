"""One-line entry for the make.fun bounty "One Line: The Moon's Review of Earth".

Writes the Moon's one-line review of Earth (112 characters) to
/output/entry.txt and prints it to stdout. Standard library only.
"""

import os

LINE = "Five stars for the view, one star for the tenants — they keep pointing telescopes at me and calling it science."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
