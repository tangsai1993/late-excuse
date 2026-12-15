"""Deliver the one-line excuse for the make.fun late-excuse bounty.

The grader reads the entry from the output directory, so this writes
entry.txt there (MAKEFUN_OUTPUT_DIR when set, else /output), and also
prints the line so a human running it sees the joke without opening
the file. The alarm, for the record, remains undefeated.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my alarm went off, I negotiated with it, "
    "and it won on a technicality."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError("excuse must fit on one line of at most 140 chars")
    target_dir = output_dir()
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        (target_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
