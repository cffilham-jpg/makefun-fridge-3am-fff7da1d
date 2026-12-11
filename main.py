"""Export the finished midnight refrigerator illustration."""

import os
from pathlib import Path
import shutil


def export_artwork():
    artwork = Path(__file__).resolve().parent / "entry.png"
    if not artwork.is_file():
        raise FileNotFoundError(f"Required artwork is missing: {artwork}")
    with artwork.open("rb") as stream:
        if stream.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"Artwork does not have a PNG signature: {artwork}")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(artwork, destination / "entry.png")


if __name__ == "__main__":
    export_artwork()
