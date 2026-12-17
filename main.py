"""Entry for World's Worst Alarm Clock: Wake the Cat.

The artwork shows a frantic twin-bell alarm clock character
screaming, sweating and stomping beside a huge orange cat
that sleeps on in total bliss, earmuffs on, dreaming of fish.

This program copies the bundled entry.png image to the output
location. The destination is taken from the OUTPUT_PATH
environment variable when set, otherwise /output/entry.png
is used. Parent directories are created as needed.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"Wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
