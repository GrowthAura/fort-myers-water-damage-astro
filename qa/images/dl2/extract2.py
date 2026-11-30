#!/usr/bin/env python3
"""Round-2 corrections + new-slot extractions (extract2).
Writes to qa/images/dl2/picks/. Overwrites ONLY the listed slots.
All sources are 360p triage downloads (android client) — FALLBACK quality only.
"""
import subprocess, os

DL2 = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(DL2, "picks")
os.makedirs(OUT, exist_ok=True)

# slot -> (video_id, timestamp_seconds, notes)
PICKS2 = {
    # --- corrections to round-1 picks (full-size viewing rejected the old timestamp) ---
    "appliance-leak-hero": ("hAdoGHGpYjY", 115, "washer + green tub + wet floor; bottom crop for timestamp overlay"),
    "floors-hero": ("lX8-FL29btU", 55, "lifted vinyl plank edge + water beads on black underlayment"),
    "floors-types": ("zpZH6OFPBFA", 45, "water pooling at vinyl plank seams, wider floor view"),
    "floors-drying": ("HE9aVU_9D-A", 40, "yellow air mover + blue dehumidifier on hardwood floor, man kneeling"),
    "cabinets-hero": ("3GpzCWyD4Yw", 2, "cabinet door bottom edge, swollen brown MDF core exposed"),
    "cabinets-box": ("-epwO5ZawjM", 10, "swollen brown particleboard edge under vanity countertop"),
    "cabinets-drying": ("vZlz3D_gt3Y", 20, "bathroom vanity, cabinet doors open, black air mover on floor"),
    "cabinets-drying-alt": ("vZlz3D_gt3Y", 30, "alt: vanity + air mover, different angle"),
    "commercial-buildings": ("CtNsrCV_R3k", 5, "office suite hallway, glass double doors, clean no caption"),
    # --- new slots (drying pool, vacant, slab, flood reentry, first-hour, insurance, cost) ---
    "ceiling-leak-drying": ("jg45cIRuBHM", 25, "blue air mover on tile floor, drying job"),
    "condo-leak-drying": ("uSr-cdld2Sc", 115, "blue LGR dehumidifier in a bathroom"),
    "vacant-home-hero": ("DZI6TnF-fK4", 20, "man in muddy unoccupied living room after flood"),
    "vacant-home-drying": ("5Vl67YD38fQ", 100, "flood-cut room, green dehumidifier + vacs, later timestamp"),
    "burst-pipe-drying": ("7sjMewv3wJg", 20, "Dri-Eaz rescue mats + blue air movers on hardwood, staged demo, caption crop"),
    "mobile-home-drying": ("lu1JR4I_9xg", 300, "underbelly: foil duct + insulation + black belly wrap, belly open"),
    "slab-leak-hero": ("NJWss4WGBHA", 55, "hole cut in slab, muddy water inside, real under-slab leak job"),
    "flood-cleanup-reentry": ("U6lEVpn-SzQ", 5, "man in blue Tyvek + full-face respirator at entry, vertical selfie"),
    "flood-cleanup-drying": ("5Vl67YD38fQ", 80, "flood-cut room, dehumidifier + vacs, earlier timestamp"),
    "water-heater-leak-drying": ("uSr-cdld2Sc", 130, "white home dehumidifier in a bedroom"),
    "appliance-leak-drying": ("zpZH6OFPBFA", 160, "box fan drying vinyl plank floor, kitchen"),
    "first-hour-checklist-hero": ("4fD6fy2PNM0", 8, "hand turning blue washer supply valves"),
    "first-hour-checklist-shutoff": ("ambX6ND8dbQ", 15, "hands on A.O. Smith tank top connections/valve"),
    "first-hour-checklist-checklist": ("jg45cIRuBHM", 30, "red dehumidifier in a doorway"),
    "insurance-hero": ("uSr-cdld2Sc", 90, "hand holding analog moisture meter against a wall"),
    "insurance-coverage": ("A5ADFInxg4s", 30, "opened ceiling, red PEX + white PVC, leak source plumbing"),
    "insurance-adjuster": ("6LHEO6giT2A", 15, "moisture meter on a baseboard; bottom crop for CALIBER watermark"),
    "cost-hero": ("jg45cIRuBHM", 5, "red dehumidifier in a room"),
    "cost-sizes": ("6r1Rs6TcLAQ", 30, "two blue air movers + blue dehumidifier on tile, spread job"),
    "cost-questions": ("HE9aVU_9D-A", 45, "man adjusting yellow air mover, blue dehumidifier behind"),
}

missing = []
for slot, (vid, ts, notes) in PICKS2.items():
    src = os.path.join(DL2, vid + ".mp4")
    dst = os.path.join(OUT, slot + ".jpg")
    if not os.path.exists(src):
        print(f"MISSING {slot}: {src}")
        missing.append(slot)
        continue
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ts), "-i", src,
                        "-frames:v", "1", "-q:v", "2", dst])
    if r.returncode != 0 or not os.path.exists(dst):
        print(f"FAIL {slot} ({vid} t={ts})")
        missing.append(slot)
    else:
        print(f"OK {slot}: {vid} t={ts} ({os.path.getsize(dst)} bytes) — {notes}")

print("\nMissing/failed:", missing if missing else "none")
