#!/usr/bin/env python3
"""Install YouTube full-res batch-8 frames (cloud browser, 2026-11-30) for 7 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:928c5991-35ae-5cd8-ab83-33375e73c57c/ (look.1.png player crops,
  1475x760, one 1475x765). Each crop is the video PLAYER FRAME ONLY, cut to
  the slot ratio, with watermarks / banners / player chrome excluded by
  MEASURED rows (see qa/FINDINGS-fullres-batch8.md for the per-slot proof;
  every staged crop was viewed at 100% before install, and the 4 close
  calls were proven by display-size side-by-sides in
  qa/images/stage-batch8/):
  * contact-ready: shot 043115 (GUecuymrTVM @ 83s, 2160p 4K). Empty apartment
    being dried, technician in a yellow shirt, blue dehumidifier + air
    movers at right; sharp, well-lit. The 80s frame (shot 043111) carried
    the hover-state player chrome (progress bar y~745, "Day 6 - Drying"
    chapter pill, play button) - the 83s frame's crop (62,0,1413,760) ends
    above the bottom-edge progress bar (seek dot at y~762, verified by
    viewing the bottom 40 rows at 2x). RCR branding on the cap + shirt
    (same video as how-it-works-hero - already disclosed there);
    DRI-EAZ branding on the dehumidifier (in-scene equipment branding).
  * cost-questions: shot 043234 (HE9aVU_9D-A @ 94s, 1080p max). Man
    adjusting a yellow air mover on a hardwood floor, blue dehumidifier
    behind him; sharp, no banner/watermark. "ZEUS EXTREME" label on the
    air mover is in-scene equipment branding.
  * disclaimer-questions: shot 043259 (ANsiGdDGyT8 @ 63s, 1080p). Split
    screen: man on the phone at a desk (bottom-left) and a woman on the
    phone with a tablet (right), water overlay top/bottom; source is
    soft/old but the display-size side-by-side proves the new frame reads
    clearly better than the installed 640x360 (faces, tablet, keyboard
    all crisper; the installed upscaled version is mushy).
  * disclaimer-safety: shot 043327 (BA4J1O0wsA8 @ 31s, 720p max).
    Technician in a white protective suit, respirator and yellow gloves
    taping plastic sheeting to a wall in a basement; dark basement but
    the subject is well-lit and sharp.
  * drying: shot 043624 (8R7hLGBumgU @ 23s, 720p max). Two blue air movers
    and a black dehumidifier running in a room with flood cut walls and
    floor drying mats, yellow hose; sharp, well-lit. Same scene as the
    installed file, much sharper.
  * estero-pays: shot 043709 (GUecuymrTVM @ 27s, 2160p 4K). Opened wall
    with a blue riser pipe and a technician standing beside it - his hand
    is on his HIP, not pointing (the pointing gesture is at ~22-24s under
    the "5 floors affected" text overlay) - alt corrected. RCR branding
    on the cap + shirt (same video as how-it-works-hero - already
    disclosed there). No banner/watermark in the crop.
  * estero-season: shot 043809 (XEG6wl3htec @ 39s, 720p max). A man
    pressing a moisture meter to a stained ceiling in a home - the meter
    is clearly visible in his raised hand (the installed file's meter is
    out of frame entirely) - alt corrected from "pointing" to "pressing a
    moisture meter". Display-size side-by-side proves it. The channel
    watermark at bottom-right reported by the browser is NOT in the
    player crop (verified by viewing the bottom strip at 100%).
- HELD (not installed, see FINDINGS-fullres-batch8.md):
  * drying-equipment (9kcCq0y3evw @ 47s, 1080p): the new frame cuts the
    dehumidifier off at the bottom edge (only the top half + handle
    visible) and the grey machine dominates the right. The INSTALLED
    640x360 file shows the FULL dehumidifier on wheels, the whole white
    cabinet and the yellow hose - the better photo. Display-size
    side-by-side (qa/images/stage-batch8/drying-equipment-side-by-side.jpg)
    proves it. Sharper but worse-composed is not genuinely better.
    Installed file stays; no re-capture needed (the installed photo is
    the good full view).
  * drying-moisture (HE9aVU_9D-A @ 192s, 1080p): the new frame is a blurry
    close-up of a wall corner with the moisture meter mostly out of frame
    at bottom-right - you cannot tell it is a meter. The INSTALLED
    640x360 file shows the meter clearly with its "REL" display, the hand
    holding it against the wall at the baseboard, and the pipe + hole -
    far better. Display-size side-by-side
    (qa/images/stage-batch8/drying-moisture-side-by-side.jpg) proves it.
    The browser's "No caveat" was wrong. Installed file stays; no
    re-capture needed (the installed photo is the good meter shot).
- Reuse net (qa/images/reuse_check.py, fresh disk reads vs the 99 PHP
  images): run on the staged crops before install; 0 exact md5 on all 7,
  nearest aHash dist 15-22 (no close flags at all). Re-run on installed
  files after; see FINDINGS-fullres-batch8.md for the result.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text: corrected on 2 slots (estero-pays, estero-season) to match what
  the new frames actually show; unchanged on the other 5. All alts
  dash-free. width/height set from real size.
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:928c5991-35ae-5cd8-ab83-33375e73c57c")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "contact-ready.jpg": ("contact.astro", "20261130T043115.899802055Z",
   (62, 0, 1413, 760), 640 / 360,
   "An empty apartment being dried with a technician, dehumidifiers and air movers",
   "GUecuymrTVM @ 83s, 2160p 4K"),
 "cost-questions.jpg": ("cost.astro", "20261130T043234.044996424Z",
   (62, 0, 1413, 760), 640 / 360,
   "A man adjusting a yellow air mover on a hardwood floor with a blue dehumidifier behind him",
   "HE9aVU_9D-A @ 94s, 1080p max"),
 "disclaimer-questions.jpg": ("disclaimer.astro", "20261130T043259.821993359Z",
   (62, 0, 1413, 760), 640 / 360,
   "A man on the phone at a desk and a woman on the phone with a tablet",
   "ANsiGdDGyT8 @ 63s, 1080p"),
 "disclaimer-safety.jpg": ("disclaimer.astro", "20261130T043327.170094971Z",
   (62, 0, 1413, 760), 640 / 360,
   "A technician in a white protective suit, a respirator and yellow gloves working on a wall in a basement",
   "BA4J1O0wsA8 @ 31s, 720p max"),
 "drying.jpg": ("index.astro", "20261130T043624.651616328Z",
   (62, 0, 1413, 760), 640 / 360,
   "Two blue air movers and a dehumidifier running in a room with flood cut walls and floor drying mats",
   "8R7hLGBumgU @ 23s, 720p max"),
 "estero-pays.jpg": ("estero.astro", "20261130T043709.918742166Z",
   (62, 0, 1413, 760), 640 / 360,
   "An opened wall with a blue riser pipe and a technician standing beside it",
   "GUecuymrTVM @ 27s, 2160p 4K"),
 "estero-season.jpg": ("estero.astro", "20261130T043809.154914379Z",
   (62, 0, 1413, 760), 640 / 360,
   "A man pressing a moisture meter to a stained ceiling in a home",
   "XEG6wl3htec @ 39s, 720p max"),
}

def set_exif(path):
    exif = piexif.load(path)
    exif["0th"][piexif.ImageIFD.ImageDescription] = SITE.encode("utf-8")
    exif["GPS"] = {}
    piexif.insert(piexif.dump(exif), path)

def main():
    for name, (_, _, _, _, alt, _) in JOBS.items():
        assert "\u2014" not in alt and "\u2013" not in alt, f"dash in alt: {alt}"
    dirty = subprocess.run(["git", "status", "--porcelain", "src/pages/"], cwd=ROOT,
                           capture_output=True, text=True).stdout
    dirty_pages = [l[3:] for l in dirty.splitlines() if l.strip()]
    mine = {v[0] for v in JOBS.values()}
    clash = [p for p in dirty_pages if os.path.basename(p) in mine]
    # Re-run escape hatch: after a partial run (e.g. a ratio assert mid-way),
    # the page files are dirty with THIS script's own img-tag edits only.
    # Verify that with `git diff` first, then re-run with FULLRES_ALLOW_DIRTY=1.
    if os.environ.get("FULLRES_ALLOW_DIRTY") != "1":
        assert not clash, f"my page files dirty, refusing: {clash}"
    else:
        print(f"FULLRES_ALLOW_DIRTY=1: proceeding despite dirty own pages: {clash}")
    print(f"note: other dirty page files left alone: {[p for p in dirty_pages if os.path.basename(p) not in mine]}")
    for name, (page, shot, box, ratio, alt, src) in sorted(JOBS.items()):
        src_path = os.path.join(SNAP, shot, "look.1.png")
        assert os.path.exists(src_path), f"missing screenshot: {src_path}"
        im = Image.open(src_path).convert("RGB").crop(box)
        assert abs(im.size[0] / im.size[1] - ratio) < 0.005, f"not {ratio:.3f}: {name} {im.size}"
        dst = os.path.join(PUB, name)
        im.save(dst, quality=85)
        set_exif(dst)
        ex = piexif.load(dst)
        assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, name
        assert not ex.get("GPS", {}), f"GPS leaked onto {name}"
        assert b"http://ns.adobe.com/xap/1.0/" not in open(dst, "rb").read(), f"XMP in {name}"
        w, h = Image.open(dst).size
        # update the img tag in the page: alt + width + height, matched by src
        ppath = os.path.join(PAGES, page)
        text = open(ppath).read()
        pat = re.compile(r'(<img src="/images/' + re.escape(name) + r'" alt=")[^"]*(" width=")\d+(" height=")\d+')
        new, n = pat.subn(lambda m: m.group(1) + alt + m.group(2) + str(w) + m.group(3) + str(h), text)
        assert n == 1, f"img tag not found exactly once in {page}: {n}"
        open(ppath, "w").write(new)
        print(f"  {name}: {w}x{h} from {src} -> {page}")

if __name__ == "__main__":
    main()
