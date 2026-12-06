"""End Is Nigh entry: copy the doomsday prediction in entry.txt to /output/entry.txt.

The prediction itself lives in entry.txt beside this program; this program
only copies it to the output path the harness scores, unchanged, one line.
"""

import os
import sys


def read_entry() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def main() -> int:
    text = read_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
