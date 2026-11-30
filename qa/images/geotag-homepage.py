#!/usr/bin/env python3
"""Geo-tag EXACTLY the 4 installed homepage 1x files (Fort Myers Astro rebuild).

Coordinates are the real geocode of 3560 Work Dr, Fort Myers, FL 33916, USA
(map.geocode, FULL_ADDRESS match, relevance 100; reverse-geocode round-trip
confirmed the same address): lat 26.62038, lon -81.84318. NEVER invented.

Budget: EXACTLY 5 geo-tagged images sitewide. This tags 4 (hero, crew-work,
leak-damage, flood-storm — the 1x files only). The 2x variants get the website
name only, NO GPS. The 5th slot stays RESERVED for a genuine drying frame.
ZERO geo-tags anywhere else.

Metadata rule: file metadata carries the website name only + GPS on those 4.
EXIF is stripped to just: 0th ImageDescription = "fortmyerswaterdamagerestoration.us"
and the GPS IFD. No XMP, no AI markers, no camera tags.
Run with the venv python that has piexif:
  ~/workspace/arizona-slab-leak-cleanup/qa/batch5/venv/bin/python qa/images/geotag-homepage.py
"""
import os
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG = os.path.join(ROOT, "public", "images")
SITE = "fortmyerswaterdamagerestoration.us"
LAT, LON = 26.62038, -81.84318


def dms_rational(value):
    value = abs(value)
    deg = int(value)
    minutes = int((value - deg) * 60)
    seconds = (value - deg - minutes / 60) * 3600
    return ((deg, 1), (minutes, 1), (int(round(seconds * 100)), 100))


def gps_ifd():
    return {
        piexif.GPSIFD.GPSLatitudeRef: "N" if LAT >= 0 else "S",
        piexif.GPSIFD.GPSLatitude: dms_rational(LAT),
        piexif.GPSIFD.GPSLongitudeRef: "E" if LON >= 0 else "W",
        piexif.GPSIFD.GPSLongitude: dms_rational(LON),
    }


# GPS on EXACTLY these 4 (the 1x files). 2x variants: name only, no GPS.
GEOTAG = ["hero.jpg", "crew-work.jpg", "leak-damage.jpg", "flood-storm.jpg"]
NAME_ONLY = ["hero@2x.jpg", "crew-work@2x.jpg", "leak-damage@2x.jpg"]

for name in GEOTAG + NAME_ONLY:
    path = os.path.join(IMG, name)
    exif = {"0th": {piexif.ImageIFD.ImageDescription: SITE}, "GPS": {}}
    if name in GEOTAG:
        exif["GPS"] = gps_ifd()
    piexif.insert(piexif.dump(exif), path)
    loaded = piexif.load(path)
    print(name, "-> GPS" if name in GEOTAG else "-> name-only",
          "| 0th:", list(loaded["0th"].keys()), "| GPS:", list(loaded["GPS"].keys()))
print("geo-tagged files: 4/5 sitewide budget (5th reserved for drying frame)")
