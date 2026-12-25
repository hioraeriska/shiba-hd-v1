"""Shiba Barista Latte Art Sprint entry.

Writes the bundled original picture (entry.jpg, a 1024x1024 JPEG of a
focused Shiba Inu barista in a teal cap and apron pouring a rosetta into
a red ceramic cup, tongue out in concentration) to the output directory
as entry.png, which is where the competition gate looks for it. The gate
accepts a whole PNG or JPEG of at most 1 MiB at exactly 1024x1024.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    asset = here / "entry.jpg"
    size = asset.stat().st_size
    if not 0 < size <= 1_048_576:
        raise SystemExit(f"entry.jpg is {size} bytes, outside the 1 MiB gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(asset, out_dir / "entry.png")


if __name__ == "__main__":
    main()
