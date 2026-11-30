#!/usr/bin/env python3
"""Wave 1 Set 1 staging: centre-crop 1920x1280 generations to each slot's
exact ratio, LANCZOS-resize to exact installed dims, save JPG q85 (fresh
PIL save strips source metadata)."""
import os
from PIL import Image

ROOT = "/home/hatch/workspace/fort-myers-astro"
ILL = os.path.join(ROOT, "qa", "images", "illustrations")
STAGE = os.path.join(ROOT, "qa", "images", "stage-people-fix-wave1")

JOBS = [
    ("media-generation-burst-pipe-hero-illustration-w-0-7a600bc1-d690-4b43-85fb-e960a96463c8.webp",
     "burst-pipe-hero.jpg", 960, 720),
    ("media-generation-vacant-home-rooms-illustration-0-ba3553c4-3a45-4de8-b214-2c7bf67f7042.webp",
     "vacant-home-rooms.jpg", 1120, 640),
    ("media-generation-areas-areas-illustration-wave1-0-b125cd16-82ce-4a54-adb0-d9c525bd6c00.webp",
     "areas-areas.jpg", 1470, 827),
    ("media-generation-burst-pipe-drying-illustration-0-aa5036db-878d-47cb-a836-2a1032fa9a96.webp",
     "burst-pipe-drying.jpg", 1156, 650),
    ("media-generation-ceiling-leak-sagging-illustrat-0-7295eb50-8711-42b2-91d1-58a19780fe2a.webp",
     "ceiling-leak-sagging.jpg", 1251, 828),
    ("media-generation-contact-ready-illustration-wav-0-f5545c67-1942-4d2a-8419-7b6bf64b8d03.webp",
     "contact-ready.jpg", 1351, 760),
    ("media-generation-disclaimer-questions-illustrat-0-f41b9b56-00c7-4bdd-b20c-2f23096b6b83.webp",
     "disclaimer-questions.jpg", 1351, 760),
    ("media-generation-disclaimer-safety-illustration-0-995a3751-cb70-4d7b-9b89-f2691ad5047a.webp",
     "disclaimer-safety.jpg", 1351, 760),
]

for src, dst, tw, th in JOBS:
    im = Image.open(os.path.join(ILL, src)).convert("RGB")
    assert im.size == (1920, 1280), (src, im.size)
    target_ratio = tw / th
    w, h = im.size
    if w / h > target_ratio:  # too wide: crop width
        nw = int(h * target_ratio)
        x0 = (w - nw) // 2
        im = im.crop((x0, 0, x0 + nw, h))
    else:  # too tall: crop height
        nh = int(w / target_ratio)
        y0 = (h - nh) // 2
        im = im.crop((0, y0, w, y0 + nh))
    im = im.resize((tw, th), Image.LANCZOS)
    out = os.path.join(STAGE, dst)
    im.save(out, quality=85)
    print(dst, "from", src, "->", Image.open(out).size)
print("ALL 8 STAGED")
