"""Last Slice, One Line -- make.fun bounty entry.

Writes one deterministic one-liner, spoken by the last slice of pizza
left in the box that nobody took, to /output/entry.txt.

No network, no randomness, no input files: two runs write
byte-identical output.
"""

import os

ENTRY = (
    "Dimas lifted the lid at 2:03 a.m., said 'nah,' and shut it \u2014 "
    "nine hours later I'm still here, and he's the one who got stood "
    "up by a pizza."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
