#!/usr/bin/env python3
"""Write the one-line oversleeping excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "My mattress upgraded me to Premium sleep and refused "
    "cancellation before noon, so I overslept on the paid plan."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
