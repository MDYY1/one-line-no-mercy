#!/usr/bin/env python3
"""One Line, No Mercy: writes the roast to /output/entry.txt."""
from pathlib import Path

ROAST = (
    "Three folders named utils, one named utils2, a file called "
    "final_final_v3_REAL.js the homepage imports, and a CI job called "
    "quick-tests that takes 47 minutes."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()