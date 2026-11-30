"""Entry program for the make.fun bounty news-image-20261129.

The bounty asks for one image that sums up the world news of
Sunday 29 November 2026. The image itself lives in this repository
as entry.png (1024 by 1024 pixels). This program does exactly one
thing: it copies that bundled image to /output/entry.png.

There is no network access, no clock, no randomness and no input
other than the bundled file, so running it twice writes the same
bytes both times.
"""

import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DESTINATION = Path("/output/entry.png")


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing bundled image: {SOURCE}", file=sys.stderr)
        return 1
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    size = DESTINATION.stat().st_size
    print(f"wrote {DESTINATION} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
