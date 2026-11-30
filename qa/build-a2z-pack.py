#!/usr/bin/env python3
"""Build the A-to-Z review pack PDF: every page's desktop full-page (1 PDF page
each) + mobile full-page (3 labelled vertical slices each). Labelled headings
(page name + viewport). Fresh renders from qa/a2z-shots/ only.
Output: ~/workspace/your_files/fort-myers-a-to-z-review-pack.pdf
"""
import os
from PIL import Image
from reportlab.lib.pagesizes import landscape  # noqa: F401 (kept for clarity)
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOTS = os.path.join(ROOT, "qa", "a2z-shots")
OUT = os.path.expanduser("~/workspace/your_files/fort-myers-a-to-z-review-pack.pdf")

ROUTES = ["home", "water-removal", "drying", "sewage-cleanup", "ac-leak", "ceiling-leak",
          "condo-leak", "cast-iron-pipe", "vacant-home", "burst-pipe", "mobile-home",
          "slab-leak", "flood-cleanup", "water-heater-leak", "appliance-leak", "floors",
          "cabinets", "commercial", "about", "contact", "areas", "cape-coral",
          "lehigh-acres", "north-fort-myers", "fort-myers-beach", "estero", "bonita-springs",
          "first-hour-checklist", "cost", "insurance", "how-it-works",
          "privacy-policy", "terms", "disclaimer"]

BAND = 36            # label band height (pt)
DESK_W = 800         # desktop page width (pt)
MOB_W = 500          # mobile slice page width (pt)
MOB_SLICES = 3
INK = (0.039, 0.114, 0.082)   # #0A1D15
JPEG_Q = 68

tmpdir = os.path.join(ROOT, "qa", "a2z-pack-tmp")
os.makedirs(tmpdir, exist_ok=True)


def prep(src, width_pt, name):
    """Downscale src to width_pt wide (1px = 1pt), save as JPEG, return (path, w, h)."""
    im = Image.open(src).convert("RGB")
    w, h = im.size
    nw = width_pt
    nh = round(h * width_pt / w)
    if (w, h) != (nw, nh):
        im = im.resize((nw, nh), Image.LANCZOS)
    dst = os.path.join(tmpdir, name + ".jpg")
    im.save(dst, quality=JPEG_Q)
    return dst, nw, nh


def label_page(c, label, img_path, iw, ih):
    """One PDF page: dark label band on top, image below (origin bottom-left)."""
    c.setPageSize((iw, BAND + ih))
    c.setFillColorRGB(*INK)
    c.rect(0, ih, iw, BAND, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(12, ih + 13, label)
    c.drawImage(ImageReader(img_path), 0, 0, width=iw, height=ih)
    c.showPage()


def main():
    c = canvas.Canvas(OUT)
    c.setTitle("Fort Myers Astro — A-to-Z review pack (local build 9780c0a)")
    pages = 0
    for slug in ROUTES:
        # desktop full-page
        src = os.path.join(SHOTS, f"{slug}-1440-full.png")
        assert os.path.exists(src), f"missing {src}"
        p, w, h = prep(src, DESK_W, f"{slug}-d")
        label_page(c, f"{slug} — desktop 1440 · full page", p, w, h)
        pages += 1
        # mobile full-page in 3 slices
        src = os.path.join(SHOTS, f"{slug}-390-full.png")
        assert os.path.exists(src), f"missing {src}"
        im = Image.open(src).convert("RGB")
        w0, h0 = im.size
        sh = h0 // MOB_SLICES
        for i in range(MOB_SLICES):
            top = i * sh
            bot = h0 if i == MOB_SLICES - 1 else (i + 1) * sh
            sl = im.crop((0, top, w0, bot))
            sp = os.path.join(tmpdir, f"{slug}-m{i}.jpg")
            sl = sl.resize((MOB_W, round((bot - top) * MOB_W / w0)), Image.LANCZOS)
            sl.save(sp, quality=JPEG_Q)
            label_page(c, f"{slug} — mobile 390 · full page (slice {i+1} of {MOB_SLICES})",
                       sp, MOB_W, round((bot - top) * MOB_W / w0))
            pages += 1
    c.save()
    print(f"pack written: {OUT} — {pages} pages, {os.path.getsize(OUT)/1e6:.1f} MB")


if __name__ == "__main__":
    main()
