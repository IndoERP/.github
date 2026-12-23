"""Encode lightweight previews. Original screenshots remain the full-size downloads."""
from pathlib import Path
from subprocess import run

ASSETS = Path(__file__).resolve().parents[1] / "website" / "assets"


if __name__ == "__main__":
    originals = sorted((ASSETS / "tour").glob("*.png"))
    originals.extend([ASSETS / "guided-setup.png", ASSETS / "customer-portal.jpg"])
    for image in originals:
        run(["cwebp", "-quiet", "-q", "90", "-m", "5", "-sharp_yuv", str(image),
             "-o", str(image.with_suffix(".webp"))], check=True)
    print(f"Encoded {len(originals)} WebP previews.")
