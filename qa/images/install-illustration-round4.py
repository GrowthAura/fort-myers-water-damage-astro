#!/usr/bin/env python3
"""Install owner-ordered 3D-style ILLUSTRATIONS, round 4 (3 slots, no good real frame).

Owner order 2026-11-30 ~05:37 PKT: for slots with NO good real frame, CREATE a
good 3D-style illustrated image ("pyaari si") and install it. Hunt round 3's
browser capture (browser-task:647999b5, 2026-11-30 11:13-11:31 PKT) found NO good
real frame for any of these three:
- burst-pipe-hero: primary Z-CtSZL88j0 (4K, all talking-head), alternate
  2OhPo_5AEhs (wall-pipe repair, THIPRO.COM watermark), backup Short oy9pFpoo0Mk
  (vertical, burned-in text, no spraying person). Third hunt round with no
  scene-exact landscape video.
- privacy-policy-choices: primary R7WqzOkbHB0 (boats/interviews/aerials, WP
  watermark, no couple in waders), alternate VcsWETLR4ag (vlogger selfie/bike/
  boat/debris, no couple surveying a home).
- water-removal-surge: primary VcsWETLR4ag (vertical, boat/debris, no two people
  wading), alternate tJe1XL9aWdA (press conference/aerials, single wader only,
  burned yellow banners, Guardian watermark).
These are ILLUSTRATIONS, not photos - labelled honestly as such in the ledger
and FINDINGS; the alt text describes the depicted scene.
- Sizing: each 1920x1280 generation centre-cropped to its slot's exact ratio
  and LANCZOS resized (burst-pipe-hero 4:3 -> 960x720; privacy-policy-choices
  499/360 -> 1200x866; water-removal-surge 16:9 -> 1280x720).
- Metadata: PIL fresh save strips ALL source metadata (incl. any AI metadata);
  only ImageDescription 'fortmyerswaterdamagerestoration.us' is written back.
  NO GPS (inner pages); NO XMP (asserted).
- Alt corrections (explicit, areas-permits precedent): an illustration cannot
  show a specific place, so the place clauses are dropped from the two alts
  that carried them - privacy-policy-choices loses "in Bonita Springs",
  water-removal-surge loses "in Lee County, Florida, after Hurricane Ian".
  burst-pipe-hero's alt carries no place/brand claim and is UNCHANGED.
- Refuses to edit a page file if it is dirty in git.
- STAGE_ONLY=1: write the centre-cropped + resized files to
  qa/images/stage-illustration-round4/ only (view before installing).
Run with the Arizona venv python (has PIL + piexif).
"""
import hashlib
import os, re, subprocess, sys
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ILLUS = os.path.join(ROOT, "qa", "images", "illustrations")
STAGE = os.path.join(ROOT, "qa", "images", "stage-illustration-round4")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"
STAGE_ONLY = os.environ.get("STAGE_ONLY") == "1"

SLOTS = [
    {
        "gen": "media-generation-burst-pipe-hero-illustration-0-4b0e0658-f455-466e-a39d-7c0dbc74ade6.webp",
        "name": "burst-pipe-hero.jpg",
        "target": (960, 720),  # exact 4:3
        "ratio": 480 / 360,
        "alt": "A person bent over under a bathroom sink cabinet with water spraying out",
        "page": "burst-pipe.astro",
    },
    {
        "gen": "media-generation-privacy-policy-choices-illustr-0-b22e1285-55ba-4f06-a637-5db4c6478ac3.webp",
        "name": "privacy-policy-choices.jpg",
        "target": (1200, 866),  # exact 499/360
        "ratio": 499 / 360,
        "alt": "A couple in waders standing in floodwater surveying their flooded home",
        "page": "privacy-policy.astro",
    },
    {
        "gen": "media-generation-water-removal-surge-illustrati-0-5391c78c-1f8a-47be-8cb8-14febc6141b5.webp",  # v2: knee-deep retry (v1 water only shin-deep)
        "name": "water-removal-surge.jpg",
        "target": (1280, 720),  # exact 16:9
        "ratio": 640 / 360,
        "alt": "Two people wading knee deep in brown floodwater on a flooded street",
        "page": "water-removal.astro",
    },
]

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
    for s in SLOTS:
        assert "\u2014" not in s["alt"] and "\u2013" not in s["alt"], "dash in alt"
    if not STAGE_ONLY:
        dirty = subprocess.run(["git", "status", "--porcelain", "src/pages/"], cwd=ROOT,
                               capture_output=True, text=True).stdout
        dirty_pages = [l[3:] for l in dirty.splitlines() if l.strip()]
        assert not dirty_pages, f"dirty page files, refusing: {dirty_pages}"
    os.makedirs(STAGE, exist_ok=True)
    existing_md5 = {md5_of(os.path.join(PUB, f)) for f in os.listdir(PUB)
                    if f.lower().endswith(".jpg")}
    for s in SLOTS:
        src = os.path.join(ILLUS, s["gen"])
        assert os.path.exists(src), f"missing generation: {src}"
        src_exif = piexif.load(src)
        src_keys = {k: list(v.keys()) for k, v in src_exif.items() if v}
        print(f"  source {s['name']}: {Image.open(src).size}, exif groups: {src_keys or 'none'}")
        im = Image.open(src).convert("RGB")
        w, h = im.size
        tw, th = s["target"]
        assert abs(tw / th - s["ratio"]) < 0.001, f"target ratio != slot ratio for {s['name']}"
        if abs(w / h - s["ratio"]) < 0.005:
            crop = im
        elif w / h > s["ratio"]:  # too wide: centre-crop width
            cw = int(h * s["ratio"])
            x0 = (w - cw) // 2
            crop = im.crop((x0, 0, x0 + cw, h))
        else:  # too tall: centre-crop height
            ch = int(w / s["ratio"])
            y0 = (h - ch) // 2
            crop = im.crop((0, y0, w, y0 + ch))
        out = crop.resize((tw, th), Image.LANCZOS)
        if STAGE_ONLY:
            dst = os.path.join(STAGE, s["name"])
            out.save(dst, quality=85)
            print(f"  STAGED {dst} {tw}x{th}")
            continue
        dst = os.path.join(PUB, s["name"])
        out.save(dst, quality=85)
        set_exif(dst)
        ex = piexif.load(dst)
        assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, s["name"]
        assert not ex.get("GPS", {}), f"GPS leaked onto {s['name']}"
        raw = open(dst, "rb").read()
        assert b"http://ns.adobe.com/xap/1.0/" not in raw, f"XMP in {s['name']}"
        assert md5_of(dst) not in existing_md5, f"md5 duplicate of an existing file: {s['name']}"
        print(f"  INSTALLED {dst} {Image.open(dst).size[0]}x{Image.open(dst).size[1]}")
        # update .astro img tag (alt may be corrected, size from real px)
        img_re = re.compile(r'<img\s+src="/images/([^"]+)"([^>]*?)\s*/?>')
        path = os.path.join(PAGES, s["page"])
        text = open(path, encoding="utf-8").read()
        flag = [False]
        def repl2(mo):
            fn, rest = mo.group(1), mo.group(2)
            if fn != s["name"]:
                return mo.group(0)
            flag[0] = True
            rest2 = re.sub(r'\s+alt="[^"]*"', "", rest)
            rest2 = re.sub(r'\s+width="\d+"', "", rest2)
            rest2 = re.sub(r'\s+height="\d+"', "", rest2)
            return (f'<img src="/images/{s["name"]}" alt="{s["alt"]}" '
                    f'width="{tw}" height="{th}"{rest2} />')
        text = img_re.sub(repl2, text, count=0)
        assert flag[0], f"img tag not matched for {s['name']} in {s['page']}"
        open(path, "w", encoding="utf-8").write(text)
        print(f"  {s['page']}: img tag updated to {tw}x{th} (alt: {s['alt'][:60]}...)")
    print("staged only - view crops, then re-run without STAGE_ONLY to install"
          if STAGE_ONLY else "illustration round 4 done: 3 installed; EXIF verified")

if __name__ == "__main__":
    main()
