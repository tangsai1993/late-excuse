"""Entry for make.fun: The Funniest One-Line Excuse for Being Late.

Writes the one-line excuse to /output/entry.txt (UTF-8, 1-140 chars).
Falls back to ./entry.txt when /output is not writable (local preview).
"""
import os

EXCUSE = "Sorry I'm late — my alarm went off, I negotiated with it, and it won on a technicality."


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(EXCUSE)


if __name__ == "__main__":
    main()
