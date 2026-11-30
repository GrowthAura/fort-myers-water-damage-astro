#!/usr/bin/env python3
"""Install the 4 decided homepage images (Fort Myers Astro rebuild).

Reads frames from qa/images/candidates/, writes resized files to public/images/.
- hero: 4:3 center-left crop (x 180-1620 of 1920x1080) to keep the wet-floor
  sheen bottom-left, then 495x371 (1x) + 990x742 (2x).
- crew-work: 1400x780 native -> 1132x631 (1x) + native 1400x780 as 2x (no upscale).
- leak-damage: 1920x1080 -> 1132x637 (1x) + native 1920x1080 as 2x (no upscale).
- flood-storm: 1280x610 -> 1132x540 (1x only; native is just 1.13x slot, no 2x).
- drying: NOT installed (honestly empty — see IMAGE-REPORT.md).
JPEG quality 85, no EXIF written here (geo-tag step is geotag-homepage.py).
Run: python3 qa/images/install-homepage-images.py  (from project root)
"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAND = os.path.join(ROOT, "qa", "images", "candidates")
OUT = os.path.join(ROOT, "public", "images")
os.makedirs(OUT, exist_ok=True)

JOBS = [
    # (source, dest, target size or None for native copy, crop box or None)
    ("hero.jpg", "hero.jpg", (495, 371), (180, 0, 1620, 1080)),
    ("hero.jpg", "hero@2x.jpg", (990, 742), (180, 0, 1620, 1080)),
    ("crew-work.jpg", "crew-work.jpg", (1132, 631), None),
    ("crew-work.jpg", "crew-work@2x.jpg", None, None),          # native 1400x780
    ("leak-damage.jpg", "leak-damage.jpg", (1132, 637), None),
    ("leak-damage.jpg", "leak-damage@2x.jpg", None, None),      # native 1920x1080
    ("flood-storm.jpg", "flood-storm.jpg", (1132, 540), None),
]

for src, dest, size, crop in JOBS:
    im = Image.open(os.path.join(CAND, src)).convert("RGB")
    if crop:
        im = im.crop(crop)
    if size:
        assert abs(im.width / im.height - size[0] / size[1]) < 0.01, \
            f"{src}: crop ratio {im.width/im.height:.3f} != target {size[0]/size[1]:.3f}"
        im = im.resize(size, Image.LANCZOS)
    out = os.path.join(OUT, dest)
    im.save(out, "JPEG", quality=85, optimize=True)
    print(f"{dest}: {im.size[0]}x{im.size[1]}  {os.path.getsize(out)} bytes")
print("done — drying.jpg NOT installed (slot honestly empty)")
