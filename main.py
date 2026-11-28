#!/usr/bin/env python3
"""Write the 27 November 2026 world-news front page (v2) to /output/entry.png.

Deterministic, no network, no arguments. The image is shipped in this
repository as entry.png; this program only copies it to the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output) and chmods
the copy 0644. It never changes the output directory itself: the grader
runs as uid 65534, and chmod on a directory it does not own fails.
v2.1: headline and mid-story illustrations enlarged, WHY lines removed.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def main() -> None:
    if not SOURCE.is_file() or SOURCE.stat().st_size == 0:
        raise SystemExit(f"missing or empty source image: {SOURCE}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    # mkdir only creates the directory; it never changes its mode.
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    if destination.stat().st_size != SOURCE.stat().st_size:
        raise SystemExit("copied image size mismatch")
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
