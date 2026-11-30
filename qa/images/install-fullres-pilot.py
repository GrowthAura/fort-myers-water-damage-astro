#!/usr/bin/env python3
"""Install YouTube full-res pilot frames (cloud browser, 2026-11-30) for 5 hero slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:34723b39-cd56-5ef4-9e11-dfa488adedc8/ (look.3.png full-browser shots).
  Each crop is the video PLAYER FRAME ONLY, cut to 4:3 (the hero slot aspect),
  with player chrome / progress bar / burned-in banners excluded by measured rows:
  * cabinets-hero: shot 003219.5 (0:06), vertical video x437-965; crop y300-696.
  * flood-cleanup-hero: shot 003123.7 (0:31), progress-bar top row y=759 -> crop ends y=750.
  * about-hero: shot 002526 (0:25, NOT 0:24 as the browser task claimed),
    phone number y95-150 + banner top y688 + logo x>1240 excluded:
    crop x335-1031, y160-682. Number/banner/logo verified absent in the crop at 100%.
  * cast-iron-pipe-hero: shot 002629.6 (0:35), vertical video x437-965; crop y380-776.
  * ac-leak-hero: shot 002849.6 (0:21), progress-bar top row y=758 -> crop ends y=750.
    Hand is fingertips-only at 0:21 (the 0:18 frame has the full hand but carries a
    buffering spinner; 0:20 frames are washed out) - disclosed in FINDINGS.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text UNCHANGED from the ledger (dash-free); width/height set from real size.
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots", "browser-task:34723b39-cd56-5ef4-9e11-dfa488adedc8")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (shot dir, crop box, alt, captured timestamp, video)
JOBS = {
 "cabinets-hero.jpg": ("20261130T003219.552713277Z", (437, 300, 965, 696),
   "A white kitchen cabinet with a swollen brown MDF core exposed at the bottom edge of a door",
   "3GpzCWyD4Yw @ 0:06, 1080p60"),
 "flood-cleanup-hero.jpg": ("20261130T003123.775440454Z", (229, 68, 1138, 750),
   "A blue submersible pump being lowered into a hole in a wood floor",
   "DZI6TnF-fK4 @ 0:31, 1080p"),
 "about-hero.jpg": ("20261130T002526.096284770Z", (335, 160, 1031, 682),
   "An orange air mover on a concrete slab floor",
   "0INQhLXmkCs @ 0:25, 1080p"),
 "cast-iron-pipe-hero.jpg": ("20261130T002629.687841810Z", (437, 380, 965, 776),
   "A trench with a new white PVC elbow and an old dark cast iron pipe stub",
   "9x3THMb7bfI @ 0:35, 1080p"),
 "ac-leak-hero.jpg": ("20261130T002849.646653870Z", (229, 68, 1138, 750),
   "A hand touching a rust stained condensate drain pan under a ceiling air handler",
   "UhdEyTKozII @ 0:21, 2160p 4K"),
}

def set_exif(path):
    exif = piexif.load(path)
    exif["0th"][piexif.ImageIFD.ImageDescription] = SITE.encode("utf-8")
    exif["GPS"] = {}
    piexif.insert(piexif.dump(exif), path)

def main():
    for name, (_, _, alt, _) in JOBS.items():
        assert "\u2014" not in alt and "\u2013" not in alt, f"dash in alt: {alt}"
    dirty = subprocess.run(["git", "status", "--porcelain", "src/pages/"], cwd=ROOT,
                           capture_output=True, text=True).stdout
    dirty_pages = [l[3:] for l in dirty.splitlines() if l.strip()]
    assert not dirty_pages, f"dirty page files, refusing: {dirty_pages}"
    sizes = {}
    for name, (shot, box, alt, src) in sorted(JOBS.items()):
        src_path = os.path.join(SNAP, shot, "look.3.png")
        assert os.path.exists(src_path), f"missing screenshot: {src_path}"
        im = Image.open(src_path).convert("RGB").crop(box)
        assert abs(im.size[0] / im.size[1] - 4 / 3) < 0.005, f"not 4:3: {name} {im.size}"
        dst = os.path.join(PUB, name)
        im.save(dst, quality=85)
        set_exif(dst)
        # verify: no GPS, no XMP, description present
        ex = piexif.load(dst)
        assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, name
        assert not ex.get("GPS", {}), f"GPS leaked onto {name}"
        assert b"http://ns.adobe.com/xap/1.0/" not in open(dst, "rb").read(), f"XMP in {name}"
        sizes[name] = Image.open(dst).size
        print(f"  {name}: {sizes[name][0]}x{sizes[name][1]} from {src}")
    # update .astro img tags (alt + width/height from REAL installed size)
    img_re = re.compile(r'<img\s+src="/images/([^"]+)"([^>]*?)\s*/?>')
    for name, (_, _, alt, _) in sorted(JOBS.items()):
        page = None
        for f in os.listdir(PAGES):
            if f.endswith(".astro") and f'"/images/{name}"' in open(os.path.join(PAGES, f), encoding="utf-8").read():
                page = f
                break
        assert page, f"no page references /images/{name}"
        path = os.path.join(PAGES, page)
        text = open(path, encoding="utf-8").read()
        # use a mutable flag via closure list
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
            return (f'<img src="/images/{name}" alt="{alt}" '
                    f'width="{w}" height="{h}"{rest2} />')
        text = img_re.sub(repl2, text, count=0)
        assert flag[0], f"img tag not matched for {name} in {page}"
        open(path, "w", encoding="utf-8").write(text)
        print(f"  {page}: img tag updated to {sizes[name][0]}x{sizes[name][1]}")
    print(f"installed {len(sizes)} full-res frames; EXIF verified (description only, no GPS, no XMP)")

if __name__ == "__main__":
    main()
