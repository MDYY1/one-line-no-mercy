#!/usr/bin/env python3
"""One Line, No Mercy: writes the roast to /output/entry.txt."""
from pathlib import Path

ROAST = (
    "Our utils folder has a utils2 subfolder, production imports "
    "final_final_v3_REAL.js, and quick-tests has taken 47 minutes since 2021."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()