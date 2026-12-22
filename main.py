#!/usr/bin/env python3
"""Write one funny excuse for wearing pajamas all day."""

from pathlib import Path


def build_line() -> str:
    beats = [
        "I only got up for coffee,",
        "but these pajamas have pockets, zero judgment, and passed probation,",
        "so my jeans are officially unemployed today.",
    ]
    return " ".join(beats)


def main() -> None:
    line = build_line()
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
