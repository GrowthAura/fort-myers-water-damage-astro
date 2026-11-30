#!/usr/bin/env python3
"""Install owner-ordered 3D-style ILLUSTRATIONS, round 2 (5 slots, no good real frame).

Owner order 2026-11-30 ~05:37 PKT: for slots with NO good real frame, CREATE a
good 3D-style illustrated image ("pyaari si") and install it. Two hunt rounds
(research + capture, 2026-11-30) found no good real frame for any of these 5:
- about-work: primary nRDLMvTDk7g is vertical with permanent burned-in text
  banners; alternate xwnLqVPS4Bk is a single-presenter demo.
- cast-iron-pipe-cleanup: primary HWmLP4KnaJo is a vertical Short; alternate
  TxMC4MkLPRw is a static studio shot with burned-in captions. Round-2 research
  already flagged this slot as an illustration candidate.
- flood-cleanup-drying: primary TNxT6CxEpfI carries a legible third-party phone
  "(425) 279-7097" + HelpMeNow.com banners in every frame (disqualifying);
  alternate f1M2QKvYh7Y has a clean flood-cut kitchen at 1:32 but EMPTY.
- vacant-home-drying: primary jTmQ3hdhGG0's closest frame (0:24-0:29) has
  exposed studs + dehumidifier + air movers but NO crouching worker and NO wet
  vacuum, plus burned-in "Step 2: Dry it out" text and an EnduraFlood logo.
- privacy-policy-sharing: weak primary owXuIuCCnaw shows 2-3 men STANDING /
  TALKING next to a closed SPAN panel in a single-family new-build garage -
  not working on it, not an apartment building. Round-2 research recommended
  illustration fallback for this slot.
These are ILLUSTRATIONS, not photos - labelled honestly as such in the ledger
and FINDINGS; the alt text still describes the depicted scene.
- Sizing: 480x260 slots centre-cropped from the 1920x1280 generations to the
  exact 480/260 ratio and LANCZOS resized to 1200x650 (above the ~1130px
  display slot); privacy-policy-sharing cropped to 16:9 and resized to
  1280x720 (same as areas-permits).
- Metadata: PIL fresh save strips ALL source metadata (incl. any AI metadata);
  only ImageDescription 'fortmyerswaterdamagerestoration.us' is written back.
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text UNCHANGED for all 5 (each illustration shows exactly what its alt
  claims - verified by viewed pixels; see qa/FINDINGS-illustration-round2.md);
  width/height set from the installed file's real pixel size.
- Refuses to edit a page file that is dirty in git.
- STAGE_ONLY=1: write centre-cropped + resized files to
  qa/images/stage-illustration-round2/ only (view before installing).
Run with the Arizona venv python (has PIL + piexif).
"""
import hashlib
import os, re, subprocess, sys
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ILLUS = os.path.join(ROOT, "qa", "images", "illustrations")
STAGE = os.path.join(ROOT, "qa", "images", "stage-illustration-round2")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"
STAGE_ONLY = os.environ.get("STAGE_ONLY") == "1"

GEN = {
 "about-work": "media-generation-about-work-illustration-0-b0650a69-657b-4f7f-b567-0790adaf8388.webp",
 "cast-iron-pipe-cleanup": "media-generation-cast-iron-pipe-cleanup-illustr-0-ac3cc04c-da47-4ccd-baa4-175bfee5d651.webp",
 "flood-cleanup-drying": "media-generation-flood-cleanup-drying-illustrat-0-e95ed08a-25c7-48b3-95b5-2203bf41e4c4.webp",
 "vacant-home-drying": "media-generation-vacant-home-drying-illustratio-0-6c90e9d1-ccb0-403a-832a-983c15169879.webp",
 "privacy-policy-sharing": "media-generation-privacy-policy-sharing-illustr-0-99730fed-cf54-4ff3-acf3-562a68ce30a8.webp",
}
# filename -> target px
TARGETS = {
 "about-work.jpg": (1200, 650),
 "cast-iron-pipe-cleanup.jpg": (1200, 650),
 "flood-cleanup-drying.jpg": (1200, 650),
 "vacant-home-drying.jpg": (1200, 650),
 "privacy-policy-sharing.jpg": (1280, 720),
}
ALT = {
 "about-work.jpg": "Two workers in a basement room with an orange wet vacuum and a green dehumidifier and flood cut baseboards",
 "cast-iron-pipe-cleanup.jpg": "A technician carrying flood cut drywall past exposed studs with a dehumidifier and a wet vacuum",
 "flood-cleanup-drying.jpg": "Two workers in a flood cut room with a hose, a wet vacuum and a dehumidifier",
 "vacant-home-drying.jpg": "A flood cut room with exposed studs, a worker crouching and a wet vacuum and a dehumidifier",
 "privacy-policy-sharing.jpg": "Two technicians working together at an electrical panel in an apartment building",
}
PAGE = {
 "about-work.jpg": "about.astro",
 "cast-iron-pipe-cleanup.jpg": "cast-iron-pipe.astro",
 "flood-cleanup-drying.jpg": "flood-cleanup.astro",
 "vacant-home-drying.jpg": "vacant-home.astro",
 "privacy-policy-sharing.jpg": "privacy-policy.astro",
}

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
    for alt in ALT.values():
        assert "\u2014" not in alt and "\u2013" not in alt, f"dash in alt: {alt}"
    if not STAGE_ONLY:
        dirty = subprocess.run(["git", "status", "--porcelain", "src/pages/"], cwd=ROOT,
                               capture_output=True, text=True).stdout
        dirty_pages = [l[3:] for l in dirty.splitlines() if l.strip()]
        assert not dirty_pages, f"dirty page files, refusing: {dirty_pages}"
    os.makedirs(STAGE, exist_ok=True)
    existing_md5 = {md5_of(os.path.join(PUB, f)) for f in os.listdir(PUB)
                    if f.lower().endswith(".jpg")}
    sizes = {}
    for name, (tw, th) in sorted(TARGETS.items()):
        stem = name[:-4]
        src = os.path.join(ILLUS, GEN[stem])
        assert os.path.exists(src), f"missing generation: {src}"
        src_exif = piexif.load(src)
        src_keys = {k: list(v.keys()) for k, v in src_exif.items() if v}
        print(f"  source {stem}: {Image.open(src).size}, exif groups: {src_keys or 'none'}")
        im = Image.open(src).convert("RGB")
        w, h = im.size
        tw_ratio = tw / th
        assert abs(tw / th - (480 / 260 if th == 650 else 16 / 9)) < 0.001, name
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
            dst = os.path.join(STAGE, name)
            out.save(dst, quality=85)
            print(f"  STAGED {dst} {tw}x{th}")
        else:
            dst = os.path.join(PUB, name)
            out.save(dst, quality=85)
            set_exif(dst)
            ex = piexif.load(dst)
            assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, name
            assert not ex.get("GPS", {}), f"GPS leaked onto {name}"
            raw = open(dst, "rb").read()
            assert b"http://ns.adobe.com/xap/1.0/" not in raw, f"XMP in {name}"
            assert md5_of(dst) not in existing_md5, f"md5 duplicate of an existing file: {name}"
            sizes[name] = Image.open(dst).size
            print(f"  INSTALLED {dst} {sizes[name][0]}x{sizes[name][1]}")
    if STAGE_ONLY:
        print("staged only - view crops, then re-run without STAGE_ONLY to install")
        return
    # update .astro img tags (alt unchanged, size from real px)
    img_re = re.compile(r'<img\s+src="/images/([^"]+)"([^>]*?)\s*/?>')
    for name in sorted(TARGETS):
        page = PAGE[name]
        path = os.path.join(PAGES, page)
        text = open(path, encoding="utf-8").read()
        flag = [False]
        def repl2(mo, name=name):
            fn, rest = mo.group(1), mo.group(2)
            if fn != name:
                return mo.group(0)
            flag[0] = True
            w, h = sizes[name]
            rest2 = re.sub(r'\s+alt="[^"]*"', "", rest)
            rest2 = re.sub(r'\s+width="\d+"', "", rest2)
            rest2 = re.sub(r'\s+height="\d+"', "", rest2)
            return (f'<img src="/images/{name}" alt="{ALT[name]}" '
                    f'width="{w}" height="{h}"{rest2} />')
        text = img_re.sub(repl2, text, count=0)
        assert flag[0], f"img tag not matched for {name} in {page}"
        open(path, "w", encoding="utf-8").write(text)
        print(f"  {page}: img tag updated to {sizes[name][0]}x{sizes[name][1]} (alt unchanged)")
    print("illustrations round 2 done: 5 installed; EXIF verified")

if __name__ == "__main__":
    main()
