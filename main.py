"""Moon's Review of Earth — make.fun entry.

One line in the voice of the Moon, reviewing Earth after four
billion years of watching it. The program writes that line to
/output/entry.txt (no trailing newline) and prints it.
"""

from pathlib import Path

LINE = "I gave you tides, seasons, and a night light. You gave me footprints, a flag, and a golf ball."

OUT_PATH = Path("/output") / "entry.txt"


def main() -> None:
    # The sealed gate only accepts 1-140 characters; refuse loudly
    # here instead of shipping an entry the scorer would reject.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, gate needs 1-140")
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
