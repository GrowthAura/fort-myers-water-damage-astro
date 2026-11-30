#!/usr/bin/env python3
"""Install owner-ordered 3D-style ILLUSTRATIONS for slots with no good real frame.
Owner order 2026-11-30 ~05:37 PKT: "jo nahi mili waha koi esi bana kr laga do
like 3d type koi axhi shi" - pretty flat-3D / colouring-book style graphics.
These are ILLUSTRATIONS, not photos - labelled honestly as such in the ledger
and FINDINGS; the alt text still describes the depicted scene.
- appliance-leak-hero: laundry room, white washer, green tub of murky water,
  black hose, puddles. Installs over the poor 480p fallback (432x324).
- bonita-springs-hero: Florida home, boarded windows, floodwater at the walls.
  Installs over the poor 360p AP-watermarked fallback (480x360).
- vacant-home-rooms (slot 24, was EMPTY): isometric cutaway, inspector with
  flashlight, empty living room + kitchen + bathroom doorways. 1120x640, the
  .astro tag already carries those dimensions, so no page edit is needed and
  the existsSync-gated figure simply appears.
- areas-hero: illustration GENERATED as a standby ONLY - the slot already holds
  a genuine real photo of exactly that scene (gutted room + bathtub, verified
  by viewed pixels), so the illustration does NOT replace it. Standby file:
  qa/images/illustrations/areas-hero-illustration-960x720.jpg
- Sizing: 4:3 heroes centre-cropped from the 1920x1280 generations, LANCZOS
  resized to 960x720 (above the ~495x371 display slot); rooms cropped to the
  1120x640 slot ratio and resized to exactly 1120x640.
- Metadata: PIL fresh save strips ALL source metadata (incl. any AI metadata);
  only ImageDescription 'fortmyerswaterdamagerestoration.us' is written back.
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text UNCHANGED (it describes the depicted scene); width/height set from
  the installed file's real pixel size.
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import hashlib
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ILLUS = os.path.join(ROOT, "qa", "images", "illustrations")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

GEN = {
 "appliance-leak-hero": "media-generation-appliance-leak-hero-illustrati-0-47832575-49ce-48ed-9b20-5f1a43075366.jpg",
 "bonita-springs-hero": "media-generation-bonita-springs-hero-illustrati-0-b1da9926-15bc-4518-98ea-5dc7450f4dd2.jpg",
 "areas-hero": "media-generation-areas-hero-illustration-0-b64cc1c6-c0a4-4f9c-a071-92f0fea80092.jpg",
 "vacant-home-rooms": "media-generation-vacant-home-rooms-illustration-0-b0dab750-7bc4-43dd-b0c6-6b2ad340f059.jpg",
}
# filename -> (target px, install? True = public/images, False = standby in ILLUS)
TARGETS = {
 "appliance-leak-hero.jpg": ((960, 720), True),
 "bonita-springs-hero.jpg": ((960, 720), True),
 "areas-hero.jpg": ((960, 720), False),
 "vacant-home-rooms.jpg": ((1120, 640), True),
}
ALT = {
 "appliance-leak-hero.jpg": "A green tub full of murky water on a wet concrete floor with a black hose and a white washer at the edge",
 "bonita-springs-hero.jpg": "A Bonita Springs home surrounded by floodwater with water reaching the walls and boarded windows",
 "vacant-home-rooms.jpg": "Room-by-room return check of a vacant Fort Myers home after time away",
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
    dirty = subprocess.run(["git", "status", "--porcelain", "src/pages/"], cwd=ROOT,
                           capture_output=True, text=True).stdout
    dirty_pages = [l[3:] for l in dirty.splitlines() if l.strip()]
    # own photo-install pages from this same run are expected dirty (uncommitted)
    own = {"src/pages/about.astro", "src/pages/ac-leak.astro",
           "src/pages/cabinets.astro", "src/pages/cast-iron-pipe.astro",
           "src/pages/flood-cleanup.astro"}
    bad = [p for p in dirty_pages if p not in own]
    assert not bad, f"dirty page files from another coordinator, refusing: {bad}"
    existing_md5 = {md5_of(os.path.join(PUB, f)) for f in os.listdir(PUB)
                    if f.lower().endswith(".jpg")}
    sizes = {}
    for name, ((tw, th), install) in sorted(TARGETS.items()):
        stem = name[:-4]
        src = os.path.join(ILLUS, GEN[stem])
        assert os.path.exists(src), f"missing generation: {src}"
        # report source metadata (for the record: what the generator embedded)
        src_exif = piexif.load(src)
        src_keys = {k: list(v.keys()) for k, v in src_exif.items() if v}
        print(f"  source {stem}: {Image.open(src).size}, exif groups: {src_keys or 'none'}")
        im = Image.open(src).convert("RGB")
        w, h = im.size
        tw_ratio = tw / th
        if abs(w / h - tw_ratio) < 0.005:
            crop = im
        elif w / h > tw_ratio:  # too wide: centre-crop width
            cw = int(h * tw_ratio)
            x0 = (w - cw) // 2
            crop = im.crop((x0, 0, x0 + cw, h))
        else:  # too tall: centre-crop height (rooms: keep roof, trim floor bottom)
            ch = int(w / tw_ratio)
            y0 = 82 if stem == "vacant-home-rooms" else (h - ch) // 2
            crop = im.crop((0, y0, w, y0 + ch))
        out = crop.resize((tw, th), Image.LANCZOS)
        dst = os.path.join(PUB, name) if install else os.path.join(
            ILLUS, f"{stem}-illustration-{tw}x{th}.jpg")
        out.save(dst, quality=85)
        set_exif(dst)
        ex = piexif.load(dst)
        assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, name
        assert not ex.get("GPS", {}), f"GPS leaked onto {name}"
        raw = open(dst, "rb").read()
        assert b"http://ns.adobe.com/xap/1.0/" not in raw, f"XMP in {name}"
        assert md5_of(dst) not in existing_md5, f"md5 duplicate of an existing file: {name}"
        sizes[name] = Image.open(dst).size
        print(f"  {'INSTALLED' if install else 'STANDBY  '} {dst} {sizes[name][0]}x{sizes[name][1]}")
    # update .astro img tags for installed heroes (alt unchanged, size from real px)
    img_re = re.compile(r'<img\s+src="/images/([^"]+)"([^>]*?)\s*/?>')
    for name in ("appliance-leak-hero.jpg", "bonita-springs-hero.jpg"):
        page = None
        for f in os.listdir(PAGES):
            if f.endswith(".astro") and f'"/images/{name}"' in open(os.path.join(PAGES, f), encoding="utf-8").read():
                page = f
                break
        assert page, f"no page references /images/{name}"
        path = os.path.join(PAGES, page)
        text = open(path, encoding="utf-8").read()
        flag = [False]
        def repl2(mo):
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
    print("illustrations done: 3 installed, 1 standby (areas-hero); EXIF verified")

if __name__ == "__main__":
    main()
