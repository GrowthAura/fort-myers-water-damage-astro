#!/usr/bin/env python3
"""Assemble final candidates2/ from verified picks/ frames.
Applies the disclosed crops (caption/watermark/letterbox removal), then a
4:3 center crop for hero slots. Saves JPG quality 85.
Every output is FALLBACK (640px native vs >=1132 figure / >=1600 hero spec).
Run: python3 assemble.py
"""
import os
from PIL import Image

DL2 = os.path.dirname(os.path.abspath(__file__))
PICKS = os.path.join(DL2, "picks")
OUT = os.path.join(DL2, "..", "candidates2")
os.makedirs(OUT, exist_ok=True)

# slot -> (pick_file, hero_bool, crops)
# crops: list of ("bottom", frac) / ("right", frac) / ("left", frac) /
#        ("top", frac) / ("box", (x0,y0,x1,y1) fractions)
SPECS = {
    "drying.jpg": ("drying.jpg", False, []),
    "water-removal-hero.jpg": ("water-removal-hero.jpg", True, [("bottom", 0.18)]),
    "water-removal-equipment.jpg": ("water-removal-equipment.jpg", False, []),
    "water-removal-surge.jpg": ("water-removal-surge.jpg", False, []),
    "drying-hero.jpg": ("drying-hero.jpg", True, []),
    "drying-equipment.jpg": ("drying-equipment.jpg", False, []),
    "drying-moisture.jpg": ("drying-moisture.jpg", False, []),
    "sewage-cleanup-hero.jpg": ("sewage-cleanup-hero.jpg", True, []),
    "sewage-cleanup-safety.jpg": ("sewage-cleanup-safety.jpg", False, [("bottom", 0.28)]),
    "sewage-cleanup-containment.jpg": ("sewage-cleanup-containment.jpg", False, []),
    "ac-leak-hero.jpg": ("ac-leak-hero.jpg", True, []),
    "ac-leak-mapping.jpg": ("ac-leak-mapping.jpg", False, [("bottom", 0.21)]),
    "ac-leak-ceiling.jpg": ("ac-leak-ceiling.jpg", False, []),
    "ceiling-leak-hero.jpg": ("ceiling-leak-hero.jpg", True, []),
    "ceiling-leak-sagging.jpg": ("ceiling-leak-sagging.jpg", False, [("left", 0.15)]),
    "ceiling-leak-drying.jpg": ("ceiling-leak-drying.jpg", False, []),
    "condo-leak-hero.jpg": ("condo-leak-hero.jpg", True, []),
    "condo-leak-units.jpg": ("condo-leak-units.jpg", False, []),
    "condo-leak-drying.jpg": ("condo-leak-drying.jpg", False, [("bottom", 0.08)]),
    "cast-iron-pipe-hero.jpg": ("cast-iron-pipe-hero.jpg", True, []),
    "cast-iron-pipe-camera.jpg": ("cast-iron-pipe-camera.jpg", False, [("bottom", 0.18)]),
    "cast-iron-pipe-cleanup.jpg": ("cast-iron-pipe-cleanup.jpg", False, [("top", 0.15), ("bottom", 0.15)]),
    "vacant-home-hero.jpg": ("vacant-home-hero.jpg", True, [("bottom", 0.12)]),
    # vacant-home-rooms.jpg: EMPTY, no file
    "vacant-home-drying.jpg": ("vacant-home-drying.jpg", False, [("top", 0.15), ("bottom", 0.15)]),
    "burst-pipe-hero.jpg": ("burst-pipe-hero.jpg", True, []),
    "burst-pipe-pipes.jpg": ("burst-pipe-pipes.jpg", False, []),
    "burst-pipe-drying.jpg": ("burst-pipe-drying.jpg", False, []),
    "mobile-home-hero.jpg": ("mobile-home-hero.jpg", True, []),
    "mobile-home-layers.jpg": ("mobile-home-layers.jpg", False, []),
    "mobile-home-drying.jpg": ("mobile-home-drying.jpg", False, []),
    "slab-leak-hero.jpg": ("slab-leak-hero.jpg", True, []),
    "slab-leak-signs.jpg": ("slab-leak-signs.jpg", False, [("bottom", 0.18), ("right", 0.08)]),
    "slab-leak-drying.jpg": ("slab-leak-drying.jpg", False, [("bottom", 0.22), ("right", 0.09)]),
    "flood-cleanup-hero.jpg": ("flood-cleanup-hero.jpg", True, [("bottom", 0.28)]),
    "flood-cleanup-reentry.jpg": ("flood-cleanup-reentry.jpg", False, []),
    "flood-cleanup-drying.jpg": ("flood-cleanup-drying.jpg", False, [("top", 0.15), ("bottom", 0.15)]),
    "water-heater-leak-hero.jpg": ("water-heater-leak-hero.jpg", True, []),
    "water-heater-leak-locations.jpg": ("water-heater-leak-locations.jpg", False, []),
    "water-heater-leak-drying.jpg": ("water-heater-leak-drying.jpg", False, [("bottom", 0.08)]),
    "appliance-leak-hero.jpg": ("appliance-leak-hero.jpg", True, [("bottom", 0.10)]),
    "appliance-leak-shutoff.jpg": ("appliance-leak-shutoff.jpg", False, []),
    "appliance-leak-drying.jpg": ("appliance-leak-drying.jpg", False, []),
    "floors-hero.jpg": ("floors-hero.jpg", True, []),
    "floors-types.jpg": ("floors-types.jpg", False, []),
    "floors-drying.jpg": ("floors-drying.jpg", False, []),
    "cabinets-hero.jpg": ("cabinets-hero.jpg", "bottom43", []),
    "cabinets-box.jpg": ("cabinets-box.jpg", False, []),
    "cabinets-drying.jpg": ("cabinets-drying.jpg", False, []),
    "commercial-hero.jpg": ("commercial-hero.jpg", True, [("bottom", 0.26)]),
    "commercial-buildings.jpg": ("commercial-buildings.jpg", False, []),
    "commercial-arrival.jpg": ("commercial-arrival.jpg", False, []),
    "first-hour-checklist-hero.jpg": ("first-hour-checklist-hero.jpg", True, []),
    "first-hour-checklist-shutoff.jpg": ("first-hour-checklist-shutoff.jpg", False, []),
    "first-hour-checklist-checklist.jpg": ("first-hour-checklist-checklist.jpg", False, []),
    "insurance-hero.jpg": ("insurance-hero.jpg", True, [("bottom", 0.08)]),
    "insurance-coverage.jpg": ("insurance-coverage.jpg", False, []),
    "insurance-adjuster.jpg": ("insurance-adjuster.jpg", False, [("bottom", 0.08)]),
    "cost-hero.jpg": ("cost-hero.jpg", True, []),
    "cost-sizes.jpg": ("cost-sizes.jpg", False, [("bottom", 0.22), ("right", 0.10)]),
    "cost-questions.jpg": ("cost-questions.jpg", False, []),
    # --- round 2: slots 62-100 (2026-11-30) ---
    "cape-coral-hero.jpg": ("cape-coral-hero.jpg", True, []),
    "cape-coral-water.jpg": ("cape-coral-water.jpg", False, []),
    "cape-coral-zip.jpg": ("cape-coral-zip.jpg", False, []),
    "north-fort-myers-hero.jpg": ("north-fort-myers-hero.jpg", True, []),
    "north-fort-myers-floor.jpg": ("north-fort-myers-floor.jpg", False, []),
    "north-fort-myers-river.jpg": ("north-fort-myers-river.jpg", False, [("bottom", 0.20)]),
    "lehigh-acres-hero.jpg": ("lehigh-acres-hero.jpg", True, [("bottom", 0.10)]),
    "lehigh-acres-well.jpg": ("lehigh-acres-well.jpg", False, [("bottom", 0.10)]),
    "lehigh-acres-services.jpg": ("lehigh-acres-services.jpg", False, [("top", 0.15)]),
    "areas-hero.jpg": ("areas-hero.jpg", True, []),
    "areas-permits.jpg": ("areas-permits.jpg", False, []),
    "areas-areas.jpg": ("areas-areas.jpg", False, []),
    "estero-hero.jpg": ("estero-hero.jpg", True, [("bottom", 0.25), ("right", 0.08)]),
    "estero-pays.jpg": ("estero-pays.jpg", False, []),
    "estero-season.jpg": ("estero-season.jpg", False, []),
    "bonita-springs-hero.jpg": ("bonita-springs-hero.jpg", True, [("right", 0.10)]),
    "bonita-springs-river.jpg": ("bonita-springs-river.jpg", False, [("right", 0.10)]),
    "bonita-springs-services.jpg": ("bonita-springs-services.jpg", False, [("bottom", 0.14), ("right", 0.08)]),
    "fort-myers-beach-hero.jpg": ("fort-myers-beach-hero.jpg", True, []),
    "fort-myers-beach-reentry.jpg": ("fort-myers-beach-reentry.jpg", False, []),
    "fort-myers-beach-enclosures.jpg": ("fort-myers-beach-enclosures.jpg", False, []),
    "contact-hero.jpg": ("contact-hero.jpg", True, []),
    "contact-ready.jpg": ("contact-ready.jpg", False, []),
    "contact-areas.jpg": ("contact-areas.jpg", False, [("bottom", 0.20)]),
    "how-it-works-hero.jpg": ("how-it-works-hero.jpg", True, []),
    "how-it-works-steps.jpg": ("how-it-works-steps.jpg", False, []),
    "how-it-works-readings.jpg": ("how-it-works-readings.jpg", False, []),
    "about-hero.jpg": ("about-hero.jpg", True, [("top", 0.12), ("bottom", 0.08)]),
    "about-work.jpg": ("about-work.jpg", False, [("top", 0.15), ("bottom", 0.15)]),
    "about-guides.jpg": ("about-guides.jpg", False, []),
    "privacy-policy-hero.jpg": ("privacy-policy-hero.jpg", True, []),
    "privacy-policy-sharing.jpg": ("privacy-policy-sharing.jpg", False, []),
    "privacy-policy-choices.jpg": ("privacy-policy-choices.jpg", False, [("right", 0.10)]),
    "terms-hero.jpg": ("terms-hero.jpg", True, []),
    "terms-use.jpg": ("terms-use.jpg", False, []),
    "terms-contact.jpg": ("terms-contact.jpg", False, [("top", 0.12), ("bottom", 0.08)]),
    "disclaimer-hero.jpg": ("disclaimer-hero.jpg", True, []),
    "disclaimer-safety.jpg": ("disclaimer-safety.jpg", False, []),
    "disclaimer-questions.jpg": ("disclaimer-questions.jpg", False, []),
}

def apply_crops(im, crops):
    w, h = im.size
    x0, y0, x1, y1 = 0, 0, w, h
    for kind, frac in crops:
        if kind == "bottom":
            y1 = int(y1 - (y1 - y0) * frac) if False else int(h * (1 - frac))
            # recompute against current box
            y1 = y0 + int((y1 - y0) * (1 - frac)) if False else y1
        elif kind == "top":
            y0 = int(y0 + (y1 - y0) * frac)
        elif kind == "left":
            x0 = int(x0 + (x1 - x0) * frac)
        elif kind == "right":
            x1 = int(x0 + (x1 - x0) * (1 - frac))
    # redo cleanly: apply in order on the running box
    x0, y0, x1, y1 = 0, 0, w, h
    for kind, frac in crops:
        if kind == "bottom":
            y1 = y0 + int((y1 - y0) * (1 - frac))
        elif kind == "top":
            y0 = y0 + int((y1 - y0) * frac)
        elif kind == "left":
            x0 = x0 + int((x1 - x0) * frac)
        elif kind == "right":
            x1 = x0 + int((x1 - x0) * (1 - frac))
    return im.crop((x0, y0, x1, y1))

def crop_43(im):
    w, h = im.size
    # 4:3 center crop: keep height, cut width (landscape) or keep width, cut height (portrait)
    if w / h >= 4 / 3:
        nw = int(h * 4 / 3)
        x0 = (w - nw) // 2
        return im.crop((x0, 0, x0 + nw, h))
    else:
        nh = int(w * 3 / 4)
        y0 = (h - nh) // 2
        return im.crop((0, y0, w, y0 + nh))

for out_name, (pick, hero, crops) in sorted(SPECS.items()):
    src = os.path.join(PICKS, pick)
    im = Image.open(src).convert("RGB")
    orig = im.size
    im = apply_crops(im, crops)
    if hero == True:
        im = crop_43(im)
    elif hero == "bottom43":
        # 4:3 crop anchored at the BOTTOM (subject sits at the bottom of a vertical frame)
        w, h = im.size
        nh = int(w * 3 / 4)
        im = im.crop((0, h - nh, w, h))
    dst = os.path.join(OUT, out_name)
    im.save(dst, quality=85)
    print(f"{out_name}: {orig} -> {im.size} hero={hero} crops={crops} ({os.path.getsize(dst)} bytes)")

print("\nTotal:", len(SPECS), "files in", OUT)
