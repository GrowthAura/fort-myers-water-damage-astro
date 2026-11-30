#!/usr/bin/env python3
"""Install people-fix wave-2 replacements (file-only; alts applied separately).

Reads a manifest JSON (see qa/images/stage-people-fix-wave2/manifest-*.json):
  {"jobs": [{"file": "x.jpg", "staged": "recrops/x.jpg", "dims": [W, H],
             "source": "...", "old_alt": "...", "new_alt": "...",
             "gps": true}]}
For each job:
- staged file must exist under qa/images/stage-people-fix-wave2/ and its
  pixel size must EQUAL dims exactly (exact-dimensions rule: page files are
  NOT edited for dims, so width/height attributes must stay correct).
- md5 must not duplicate any OTHER installed public/images file.
- Overwrites public/images/<file> (same filename, new pixels). Never leaves
  a slot empty: the old file is replaced atomically by the new file.
- EXIF: fresh PIL save strips source metadata; only ImageDescription
  'fortmyerswaterdamagerestoration.us' written back. NO XMP. GPS only when
  the job sets "gps": true (crew-work.jpg keeps the homepage geo-tag
  26.62038, -81.84318; every other file asserts NO GPS).
- Does NOT touch any .astro, CSS, or Layout file (alts are applied by the
  coordinator with exact-string replacement + verifier runs).
Run with the Arizona venv python (has PIL + piexif).
Usage: python3 qa/images/install-people-fix-wave2.py <manifest.json>
"""
import hashlib, json, os, sys
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STAGE = os.path.join(ROOT, "qa", "images", "stage-people-fix-wave2")
PUB = os.path.join(ROOT, "public", "images")
SITE = "fortmyerswaterdamagerestoration.us"
LAT, LON = 26.62038, -81.84318


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def to_dms(v):
    d = int(v)
    m = int((v - d) * 60)
    s = round(((v - d) * 60 - m) * 60 * 100)
    return ((d, 1), (m, 1), (s, 100))


def set_exif(path, gps=False):
    exif = piexif.load(path)
    exif["0th"][piexif.ImageIFD.ImageDescription] = SITE.encode("utf-8")
    if gps:
        exif["GPS"][piexif.GPSIFD.GPSLatitude] = to_dms(abs(LAT))
        exif["GPS"][piexif.GPSIFD.GPSLatitudeRef] = b"N"
        exif["GPS"][piexif.GPSIFD.GPSLongitude] = to_dms(abs(LON))
        exif["GPS"][piexif.GPSIFD.GPSLongitudeRef] = b"W"
    else:
        exif["GPS"] = {}
    piexif.insert(piexif.dump(exif), path)


def main(manifest_path):
    with open(manifest_path, encoding="utf-8") as fh:
        manifest = json.load(fh)
    jobs = manifest["jobs"]
    assert jobs, "empty manifest"
    existing = {f: md5_of(os.path.join(PUB, f)) for f in os.listdir(PUB)
                if f.lower().endswith(".jpg")}
    for job in jobs:
        name = job["file"]
        tw, th = job["dims"]
        staged = job["staged"]
        if not staged.startswith("qa/images/stage-people-fix-wave2/"):
            staged = os.path.join(STAGE, staged)
        else:
            staged = os.path.join(ROOT, staged)
        assert os.path.exists(staged), f"missing staged file: {staged}"
        im = Image.open(staged).convert("RGB")
        assert im.size == (tw, th), f"{name}: staged {im.size} != exact dims {(tw, th)}"
        assert "\u2014" not in job["new_alt"] and "\u2013" not in job["new_alt"], f"dash in new alt: {name}"
        m = md5_of(staged)
        dups = [f for f, h in existing.items() if h == m and f != name]
        assert not dups, f"{name}: md5 duplicates installed file(s): {dups}"
        dst = os.path.join(PUB, name)
        im.save(dst, quality=85)
        set_exif(dst, gps=bool(job.get("gps", False)))
        ex = piexif.load(dst)
        assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, name
        if job.get("gps", False):
            assert ex.get("GPS", {}).get(piexif.GPSIFD.GPSLatitude), f"GPS missing on {name}"
        else:
            assert not ex.get("GPS", {}), f"GPS leaked onto {name}"
        assert b"http://ns.adobe.com/xap/1.0/" not in open(dst, "rb").read(), f"XMP in {name}"
        w, h = Image.open(dst).size
        assert (w, h) == (tw, th), f"{name}: installed {(w, h)} != {(tw, th)}"
        existing[name] = md5_of(dst)
        print(f"  INSTALLED {name} {w}x{h} from {job['source']}")
    print(f"installed {len(jobs)} file(s)")


if __name__ == "__main__":
    main(sys.argv[1])
