import os
import shutil
from pathlib import Path


_HERE = Path(__file__).resolve().parent
_SOURCE = _HERE / "entry.png"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(_SOURCE, output_dir / "entry.png")
