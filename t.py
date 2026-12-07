"""Doomsday prediction entry: writes the line to /output/entry.txt.

The competition (program/v1) runs this in a sandbox with /output mounted; the
judge reads the one text it writes and compares it against other entries.
"""

import os

LINE = (
    "March 15, 2031, 11:59 pm: the last bug is fixed, the build goes green, "
    "and the universe, with nothing left to compile, logs off."
)


def main():
    out = os.environ.get("OUT","/tmp/o")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
