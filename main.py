"""The Microwave's Best Excuse — make.fun entry.

Writes one line (<=280 chars) to /output/entry.txt: the excuse the
microwave offers when the food comes out cold but the plate has been
turning the whole time.
"""

import os

LINE = (
    "I've been spinning your soup for three minutes on pure momentum "
    "and good intentions \u2014 the heating element quit last Tuesday "
    "and didn't leave a note."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
