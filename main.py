"""make.fun entry: One Line — The Moon's Review of Earth.

The Moon reviews Earth after four billion years: it gave tides,
seasons, and a night light, and got footprints, a flag, and a golf
ball in return. One line, written byte-exact to the sealed file,
with no trailing newline.
"""

import os

# 94 characters, inside the sealed 1-140 gate.
LINE = "I gave you tides, seasons, and a night light. You gave me footprints, a flag, and a golf ball."

ENTRY = "/output/entry.txt"


def main() -> None:
    line = LINE
    if not (1 <= len(line) <= 140 and line.strip()):
        raise SystemExit(f"sealed gate failed: {len(line)} chars")
    os.makedirs(os.path.dirname(ENTRY), exist_ok=True)
    with open(ENTRY, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
