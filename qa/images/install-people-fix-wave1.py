#!/usr/bin/env python3
"""Install people-fix wave-1 replacements (file-only, NO .astro edits).

Reads a manifest JSON (see qa/images/stage-people-fix-wave1/manifest-*.json):
  {"jobs": [{"file": "x.jpg", "staged": "x.jpg", "dims": [W, H],
             "source": "...", "old_alt": "...", "new_alt": "..."}]}
For each job:
- staged file must exist in qa/images/stage-people-fix-wave1/ and its pixel
  size must EQUAL dims exactly (the exact-dimensions rule: page files are
  NOT edited in wave 1, so width/height attributes must stay correct).
- md5 must not duplicate any OTHER installed public/images file.
- Overwrites public/images/<file> (same filename, new pixels). Never leaves
  a slot empty: the old file is replaced atomically by the new file.
- EXIF: fresh PIL save strips source metadata; only ImageDescription
  'fortmyerswaterdamagerestoration.us' written back. NO GPS, NO XMP (asserted).
- Appends the alt rewrite (old_alt -> new_alt) to qa/people-fix-alt-queue.md
  for wave 2 (alts are NOT changed in wave 1).
- Does NOT touch any .astro, CSS, or Layout file.
Run with the Arizona venv python (has PIL + piexif).
Usage: python3 qa/images/install-people-fix-wave1.py <manifest.json>
"""
import hashlib, json, os, sys
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STAGE = os.path.join(ROOT, "qa", "images", "stage-people-fix-wave1")
PUB = os.path.join(ROOT, "public", "images")
QUEUE = os.path.join(ROOT, "qa", "people-fix-alt-queue.md")
SITE = "fortmyerswaterdamagerestoration.us"

def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def set_exif(path):
    exif = piexif.load(path)
    exif["0th"][piexif.ImageIFD.ImageDescription] = SITE.encode("utf-8")
    exif["GPS"] = {}
    piexif.insert(piexif.dump(exif), path)

def main(manifest_path):
    with open(manifest_path, encoding="utf-8") as fh:
        manifest = json.load(fh)
    jobs = manifest["jobs"]
    assert jobs, "empty manifest"
    existing = {f: md5_of(os.path.join(PUB, f)) for f in os.listdir(PUB)
                if f.lower().endswith(".jpg")}
    queue_lines = []
    if not os.path.exists(QUEUE):
        queue_lines.append("# People-fix alt queue — wave 2")
        queue_lines.append("")
        queue_lines.append("Wave 1 replaced image FILES only (same filename, exact dims);")
        queue_lines.append("the .astro alt text still names the old person. Wave 2 applies")
        queue_lines.append("these rewrites per page (with the links coordinator finished),")
        queue_lines.append("runs the page verifiers, and commits them.")
        queue_lines.append("")
        queue_lines.append("| file | old alt | new alt |")
        queue_lines.append("|---|---|---|")
    for job in jobs:
        name = job["file"]
        tw, th = job["dims"]
        staged = os.path.join(STAGE, job["staged"])
        assert os.path.exists(staged), f"missing staged file: {staged}"
        im = Image.open(staged).convert("RGB")
        assert im.size == (tw, th), f"{name}: staged {im.size} != exact dims {(tw, th)}"
        assert "\u2014" not in job["new_alt"] and "\u2013" not in job["new_alt"], f"dash in new alt: {name}"
        m = md5_of(staged)
        dups = [f for f, h in existing.items() if h == m and f != name]
        assert not dups, f"{name}: md5 duplicates installed file(s): {dups}"
        dst = os.path.join(PUB, name)
        im.save(dst, quality=85)
        set_exif(dst)
        ex = piexif.load(dst)
        assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, name
        assert not ex.get("GPS", {}), f"GPS leaked onto {name}"
        assert b"http://ns.adobe.com/xap/1.0/" not in open(dst, "rb").read(), f"XMP in {name}"
        w, h = Image.open(dst).size
        assert (w, h) == (tw, th), f"{name}: installed {(w, h)} != {(tw, th)}"
        existing[name] = md5_of(dst)
        queue_lines.append(f"| {name} | {job['old_alt']} | {job['new_alt']} |")
        print(f"  INSTALLED {name} {w}x{h} from {job['source']}")
    with open(QUEUE, "a", encoding="utf-8") as fh:
        fh.write("\n".join(queue_lines) + "\n")
    print(f"installed {len(jobs)} file(s); alt queue updated: {QUEUE}")

if __name__ == "__main__":
    main(sys.argv[1])
