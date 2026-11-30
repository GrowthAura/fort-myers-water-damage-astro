#!/usr/bin/env python3
"""Extract exact-timestamp frames for the Fort Myers Astro round-2 picks.
Reads mp4s from qa/images/dl2/, writes full frames to qa/images/dl2/picks/.
All sources are 360p triage downloads (android client) — frames are FALLBACK
quality only (640px wide vs >=1132 figure / >=1600 hero spec). The report
must mark every delivered file FALLBACK with its video+timestamp for a
full-res re-download when the web/SABR block lifts.
Usage: python3 extract.py
"""
import subprocess, os, sys

DL2 = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(DL2, "picks")
os.makedirs(OUT, exist_ok=True)

# slot -> (video_id, timestamp_seconds, notes)
PICKS = {
    "drying": ("8R7hLGBumgU", 20, "blue air movers + dehumidifier + mats, wood floor"),
    "water-removal-hero": ("Ti0BuZ354is", 20, "techs extracting standing water; 4:3 crop cuts bottom-right SERVPRO bug"),
    "water-removal-equipment": ("iWztjbkdONs", 10, "extraction tool on wet carpet; bottom crop for PROTEC watermark"),
    "water-removal-surge": ("jr-2j699XF8", 65, "people wading in brown floodwater in front of homes, Ian FL"),
    "drying-hero": ("8R7hLGBumgU", 35, "SAME VIDEO as slot 1, different shot, disclosed last resort"),
    "drying-equipment": ("9kcCq0y3evw", 20, "green LGR dehumidifier + yellow hoses on tile/subfloor"),
    "drying-moisture": ("6LHEO6giT2A", 10, "moisture-meter probe at baseboard; bottom-right watermark crop"),
    "sewage-cleanup-hero": ("BA4J1O0wsA8", 35, "two techs in white suits + respirators in flooded basement"),
    "sewage-cleanup-safety": ("MgHNyl5Emjo", 55, "AI-SUSPECT: adjudicate full-size; fallback BA4J1O0wsA8 t=30"),
    "sewage-cleanup-containment": ("BA4J1O0wsA8", 28, "tech taping clear plastic sheeting over doorway"),
    "ac-leak-hero": ("ow2D2LBTXWg", 120, "FALLBACK-GRADE: red bucket catching attic AC drain drips, not through ceiling"),
    "ac-leak-mapping": ("rVaQ0ny5W3Y", 38, "tech holding thermal camera against wall"),
    "ac-leak-ceiling": ("qAxJb0J1HH0", 5, "water-stained ceiling, long brown streak"),
    "ceiling-leak-hero": ("kMcbTJaVPuU", 230, "FALLBACK-GRADE: ceiling hole + brown stains, repair in progress"),
    "ceiling-leak-sagging": ("UerSWuet54Y", 570, "sagging stained ceiling panel; crop to panel, presenter at edge"),
    "ceiling-leak-sagging-alt": ("UerSWuet54Y", 535, "alternate sagging panel frame"),
    "condo-leak-hero": ("A5ADFInxg4s", 12, "water droplet forming on wet ceiling bulge, upstairs bathroom leak"),
    "condo-leak-units": ("kMcbTJaVPuU", 210, "opened wall cavity, black cast-iron pipe + wet studs"),
    "cast-iron-pipe-hero": ("9x3THMb7bfI", 60, "broken cast iron pipe in excavated trench beside brick house"),
    "cast-iron-pipe-camera": ("LFIcRlAOFw0", 15, "sewer-camera pipe interior; bottom crop for depth readout"),
    "cast-iron-pipe-cleanup": ("5Vl67YD38fQ", 60, "flood-cut drywall removal + green dehumidifier drying"),
    "burst-pipe-hero": ("OP30okjpCko", 180, "water spraying from under bathroom sink cabinet"),
    "burst-pipe-pipes": ("A5ADFInxg4s", 120, "red PEX + white PVC in opened ceiling; SAME VIDEO as slot 17, disclosed"),
    "mobile-home-hero": ("67ANuMRcjJo", 12, "rotten water-stained mobile-home floor with holes, joists visible"),
    "mobile-home-layers": ("GfT_viEHN7M", 115, "joists + pink insulation + blocking, mobile-home floor POV"),
    "slab-leak-signs": ("6r1Rs6TcLAQ", 5, "IR thermometer on tile floor at baseboard; bottom+right crops"),
    "slab-leak-drying": ("6r1Rs6TcLAQ", 20, "2 blue air movers + dehumidifier on tile; SAME VIDEO as slot 33, disclosed"),
    "flood-cleanup-hero": ("DZI6TnF-fK4", 150, "mud-flooded house interior, flood-cut walls"),
    "flood-cleanup-reentry": ("U6lEVpn-SzQ", 60, "FALLBACK-GRADE: man in Tyvek + full-face respirator entering dark empty room, vertical"),
    "water-heater-leak-hero": ("7-cCcYviJqQ", 12, "grey water heater + rusty water puddle around base, utility room"),
    "water-heater-leak-locations": ("wxrlIFlKaIk", 18, "water heater in drain pan, utility room with laundry sink"),
    "appliance-leak-hero": ("hAdoGHGpYjY", 8, "white washer + green tub + wet basement floor; bottom crop for timestamp"),
    "appliance-leak-shutoff": ("B1qNLj2Ovbk", 25, "hand turning washer supply valve in wall box"),
    "floors-hero": ("lX8-FL29btU", 35, "lifted vinyl planks + water beads on black underlayment"),
    "floors-types": ("zpZH6OFPBFA", 110, "water pooling at vinyl plank seams"),
    "floors-drying": ("HE9aVU_9D-A", 100, "yellow air mover + blue dehumidifier on hardwood floor"),
    "cabinets-hero": ("3GpzCWyD4Yw", 10, "swollen bottom edge of white kitchen cabinet door, MDF exposed"),
    "cabinets-box": ("-epwO5ZawjM", 8, "rotted pressed board under bathroom vanity countertop"),
    "cabinets-drying": ("vZlz3D_gt3Y", 25, "bathroom vanity cabinet drying in place with air mover"),
    "commercial-hero": ("CtNsrCV_R3k", 10, "empty office + plastic containment; bottom crop for caption bar"),
    "commercial-buildings": ("CtNsrCV_R3k", 15, "office suite interior; SAME VIDEO as slots 50/52, disclosed"),
    "commercial-arrival": ("CtNsrCV_R3k", 28, "crew cutting drywall in office hallway; SAME VIDEO, disclosed"),
}

missing = []
for slot, (vid, ts, notes) in PICKS.items():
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
        sz = os.path.getsize(dst)
        print(f"OK {slot}: {vid} t={ts} ({sz} bytes) — {notes}")

print("\nMissing/failed:", missing if missing else "none")
