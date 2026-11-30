#!/usr/bin/env python3
"""Install owner-ordered 3D-style ILLUSTRATION, round 5 (1 slot, no good real frame).

Owner order 2026-11-30 ~05:37 PKT: for slots with NO good real frame, CREATE a
good 3D-style illustrated image ("pyaari si") and install it. Hunt round 4's
browser capture (browser-task:fa93badb, 2026-11-30 11:39-11:43 PKT) found NO
usable real frame for water-removal-equipment:
- primary Dv4dXqIhqnI (0:30, 1080p) contains NO live footage of any extractor
  working on flooded carpet - only graphic slides + a burned-in third-party
  phone "Helpline: (651) 304-6190" at the end.
- alternate oPgED8gk2X4 DOES have sharp extractor footage (~1:55, close-up on
  carpet/pad) but EVERY frame carries a legible third-party phone "(425)
  279-7097" and a "HelpMeNow.com" banner, so no frame qualifies.
The installed round-2 file (OP30okjpCko @150) DOES show the scene exactly
(extractor on a flooded red carpet in a hallway) but is dark and somewhat soft
(old low-light phone video). Per the owner's standing order, a 3D illustration
was generated and installed instead.
This is an ILLUSTRATION, not a photo - labelled honestly as such in the ledger
and FINDINGS; the alt text still describes the depicted scene.
- Sizing: 1920x1280 generation centre-cropped to the slot's exact 16:9 ratio
  and LANCZOS resized to 1280x720 (above the ~1130px display slot).
- Metadata: PIL fresh save strips ALL source metadata (incl. any AI metadata);
  only ImageDescription 'fortmyerswaterdamagerestoration.us' is written back.
  NO GPS (inner page); NO XMP (asserted).
- Alt text UNCHANGED (the illustration shows exactly what its alt claims -
  verified by viewed pixels; see qa/FINDINGS-illustration-water-removal-equipment.md);
  width/height set from the installed file's real pixel size.
- Refuses to edit the page file if it is dirty in git.
- STAGE_ONLY=1: write the centre-cropped + resized file to
  qa/images/stage-illustration-round5/ only (view before installing).
Run with the Arizona venv python (has PIL + piexif).
"""
import hashlib
import os, re, subprocess, sys
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ILLUS = os.path.join(ROOT, "qa", "images", "illustrations")
STAGE = os.path.join(ROOT, "qa", "images", "stage-illustration-round5")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"
STAGE_ONLY = os.environ.get("STAGE_ONLY") == "1"

GEN = "media-generation-water-removal-equipment-illust-0-95229c88-27ac-4314-bfcf-5dacac019a4b.webp"
NAME = "water-removal-equipment.jpg"
TARGET = (1280, 720)  # exact 16:9
ALT = "A portable carpet extractor working on a flooded red carpet in a hallway"
PAGE = "water-removal.astro"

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

def main():
    assert "\u2014" not in ALT and "\u2013" not in ALT, "dash in alt"
    if not STAGE_ONLY:
        dirty = subprocess.run(["git", "status", "--porcelain", "src/pages/"], cwd=ROOT,
                               capture_output=True, text=True).stdout
        dirty_pages = [l[3:] for l in dirty.splitlines() if l.strip()]
        assert not dirty_pages, f"dirty page files, refusing: {dirty_pages}"
    os.makedirs(STAGE, exist_ok=True)
    existing_md5 = {md5_of(os.path.join(PUB, f)) for f in os.listdir(PUB)
                    if f.lower().endswith(".jpg")}
    src = os.path.join(ILLUS, GEN)
    assert os.path.exists(src), f"missing generation: {src}"
    src_exif = piexif.load(src)
    src_keys = {k: list(v.keys()) for k, v in src_exif.items() if v}
    print(f"  source: {Image.open(src).size}, exif groups: {src_keys or 'none'}")
    im = Image.open(src).convert("RGB")
    w, h = im.size
    tw, th = TARGET
    tw_ratio = tw / th
    assert abs(tw_ratio - 640 / 360) < 0.001, "target ratio != 16:9"
    if abs(w / h - tw_ratio) < 0.005:
        crop = im
    elif w / h > tw_ratio:  # too wide: centre-crop width
        cw = int(h * tw_ratio)
        x0 = (w - cw) // 2
        crop = im.crop((x0, 0, x0 + cw, h))
    else:  # too tall: centre-crop height
        ch = int(w / tw_ratio)
        y0 = (h - ch) // 2
        crop = im.crop((0, y0, w, y0 + ch))
    out = crop.resize((tw, th), Image.LANCZOS)
    if STAGE_ONLY:
        dst = os.path.join(STAGE, NAME)
        out.save(dst, quality=85)
        print(f"  STAGED {dst} {tw}x{th}")
        print("staged only - view crop, then re-run without STAGE_ONLY to install")
        return
    dst = os.path.join(PUB, NAME)
    out.save(dst, quality=85)
    set_exif(dst)
    ex = piexif.load(dst)
    assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, NAME
    assert not ex.get("GPS", {}), f"GPS leaked onto {NAME}"
    raw = open(dst, "rb").read()
    assert b"http://ns.adobe.com/xap/1.0/" not in raw, f"XMP in {NAME}"
    assert md5_of(dst) not in existing_md5, f"md5 duplicate of an existing file: {NAME}"
    print(f"  INSTALLED {dst} {Image.open(dst).size[0]}x{Image.open(dst).size[1]}")
    # update .astro img tag (alt unchanged, size from real px)
    img_re = re.compile(r'<img\s+src="/images/([^"]+)"([^>]*?)\s*/?>')
    path = os.path.join(PAGES, PAGE)
    text = open(path, encoding="utf-8").read()
    flag = [False]
    def repl2(mo):
        fn, rest = mo.group(1), mo.group(2)
        if fn != NAME:
            return mo.group(0)
        flag[0] = True
        rest2 = re.sub(r'\s+alt="[^"]*"', "", rest)
        rest2 = re.sub(r'\s+width="\d+"', "", rest2)
        rest2 = re.sub(r'\s+height="\d+"', "", rest2)
        return (f'<img src="/images/{NAME}" alt="{ALT}" '
                f'width="{tw}" height="{th}"{rest2} />')
    text = img_re.sub(repl2, text, count=0)
    assert flag[0], f"img tag not matched for {NAME} in {PAGE}"
    open(path, "w", encoding="utf-8").write(text)
    print(f"  {PAGE}: img tag updated to {tw}x{th} (alt unchanged)")
    print("illustration round 5 done: 1 installed; EXIF verified")

if __name__ == "__main__":
    main()
