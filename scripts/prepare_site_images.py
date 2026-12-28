#!/usr/bin/env python3
"""Build responsive, geometry-preserving WebP assets for the NESCALIBUR site."""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "site"
DESIGN_OUT = ROOT / "assets" / "design-lab"
SPEKTRAL = {
    "diagonal": (ROOT / "For_header" / "spektr_diagonal_desktop.jpg", ROOT / "For_header" / "spektr_diagonal_mobile.jpg"),
    "lameli": (ROOT / "For_header" / "spektr_lameli_desktop.jpg", ROOT / "For_header" / "spektr_lameli_mobile.jpg"),
}
HERO = ROOT / "For_header" / "_C0071.MP4_snapshot_00.04.680.jpg"
STATION = ROOT / "nescalibur_27.12.26.jpg"
ACTION = ROOT / "For_header" / "_C0071.MP4_snapshot_00.04.680.jpg"

def open_rgb(path: Path) -> Image.Image:
    if not path.is_file():
        raise FileNotFoundError(f"Required source image is missing: {path}")
    with Image.open(path) as source:
        return ImageOps.exif_transpose(source).convert("RGB")

def save_webp(image: Image.Image, name: str, width: int, quality: int = 82) -> None:
    if image.width > width:
        ratio = width / image.width
        target = (width, max(1, round(image.height * ratio)))
        rendered = image.resize(target, Image.Resampling.LANCZOS)
    else:
        rendered = image.copy()
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    rendered.save(path, "WEBP", quality=quality, method=6)
    print(f"{path.relative_to(ROOT)}: {rendered.width}x{rendered.height}, {path.stat().st_size:,} bytes")

def save_design_webp(image: Image.Image, name: str, width: int, quality: int = 82) -> None:
    if image.width > width:
        ratio = width / image.width
        target = (width, max(1, round(image.height * ratio)))
        rendered = image.resize(target, Image.Resampling.LANCZOS)
    else:
        rendered = image.copy()
    DESIGN_OUT.mkdir(parents=True, exist_ok=True)
    path = DESIGN_OUT / name
    rendered.save(path, "WEBP", quality=quality, method=6)
    print(f"{path.relative_to(ROOT)}: {rendered.width}x{rendered.height}, {path.stat().st_size:,} bytes")


def prepare_art_direction() -> None:
    # These are already separately art-directed desktop and mobile compositions.
    # Preserve their exact ratios and framing; never rotate or crop one into the other.
    for name, (desktop_path, mobile_path) in SPEKTRAL.items():
        desktop = open_rgb(desktop_path)
        for width in (2560, 1920, 1440):
            save_design_webp(desktop, f"spektr-{name}-desktop-{width}.webp", width, 83)

        mobile = open_rgb(mobile_path)
        for width in (1080, 900, 720):
            save_design_webp(mobile, f"spektr-{name}-mobile-{width}.webp", width, 83)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    hero = open_rgb(HERO)
    # Desktop variants retain the full original 16:9 frame: no rotation, no crop.
    for width in (2560, 1920, 1440, 1024, 768):
        save_webp(hero, f"hero-wide-{width}.webp", width, 81)

    # Mobile art direction: a true portrait crop from the same camera frame.
    # The crop is centered over the illuminated measurement cube and handle base.
    crop_height = hero.height
    crop_width = min(hero.width, round(crop_height * 0.75))  # 3:4
    center_x = round(hero.width * 0.37)
    left = max(0, min(hero.width - crop_width, center_x - crop_width // 2))
    mobile = hero.crop((left, 0, left + crop_width, crop_height))
    for width in (900, 720, 540, 420):
        save_webp(mobile, f"hero-mobile-{width}.webp", width, 81)

    prepare_art_direction()

    # A real in-use detail frame: keep its original 16:9 composition intact.
    action = open_rgb(ACTION)
    for width in (2560, 1920, 1440):
        save_design_webp(action, f"action-moment-desktop-{width}.webp", width, 84)

    station = open_rgb(STATION)
    # Keep the entire station photograph and its natural portrait ratio.
    for width in (1440, 1080, 840, 600, 420):
        save_webp(station, f"station-full-{width}.webp", width, 82)

if __name__ == "__main__":
    main()
