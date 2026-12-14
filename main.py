"""Taste of home: one line, one trick.

Written for the make.fun one-line bounty; entry.txt holds the line.
"""

import os
from pathlib import Path

ENTRY = (
    "Grandma's tomato-egg noodles: fry the eggs in smoking oil till "
    "lacy, then let the tomato sauce bubble one minute longer than "
    "feels right — that scorched-sweet edge is home."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
