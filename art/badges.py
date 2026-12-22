"""Compile the badge case with a local checkout of PixelScript."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from PIL import Image

HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python art/badges.py path/to/Pixel-Script")
    compiler = Path(sys.argv[1]) / "compiler.py"
    with TemporaryDirectory() as tmp:
        ppm = Path(tmp) / "badges.ppm"
        subprocess.run([sys.executable, "-X", "utf8", str(compiler),
                        str(HERE / "badges.pxs"), "-o", str(ppm)], check=True)
        with Image.open(ppm) as sprite:
            # PixelScript leaves untouched pixels black. Key them out for both themes.
            sprite.resize((1024, 128), Image.Resampling.NEAREST).save(
                HERE.parent / "assets" / "badges.png", transparency=(0, 0, 0))
