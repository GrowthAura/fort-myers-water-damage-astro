#!/usr/bin/env python3
"""Install YouTube full-res batch-9 frames (cloud browser, 2026-11-30) for 6 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:eba9ab99-a21b-56ea-872d-3c8385f23f7a/ (look.1.png player crops,
  1475x760, one 950x760 right-portion crop). Each crop is the video PLAYER
  FRAME ONLY, cut to the slot ratio, with watermarks / banners / player
  chrome excluded by MEASURED rows (see qa/FINDINGS-fullres-batch9.md for
  the per-slot proof; every staged crop was viewed at 100% before install,
  and the 6 close calls were proven by display-size side-by-sides in
  qa/images/stage-batch9/):
  * floors-drying: shot 045458 (HE9aVU_9D-A @ 84s, 1080p). Man kneeling
    beside a yellow air mover on a hardwood floor, blue dehumidifier
    behind him; sharp, well-lit. Same moment as the installed file,
    visibly crisper (air-mover grille, man's face). "Timberland" on his
    sleeve is in-scene clothing branding.
  * floors-types: shot 045529 (zpZH6OFPBFA @ 95s, 1080p). Water pooling
    at vinyl-plank seams, shoe right; sharp. The ~1:31 frame's burned-in
    'Free guide + project resources at DIYBandit.com' banner and HOME
    EMERGENCY card were avoided by using 1:35. The DIY Bandit watermark
    bottom-right in the full frame is NOT in the crop (bottom-right
    corner viewed at 100%, 0 near-white pixels in the BR 200x120).
  * fort-myers-beach-enclosures: shot 045652 (COvfTSpnWrU @ 254s, 1080p).
    Man sweeping the concrete slab of the ground-level enclosure under an
    elevated home, broom and black bag beside him, stilt post left, white
    chairs behind. The delivered screenshot is the RIGHT PORTION of the
    player frame (950x760), excluding the YouTube end-screen overlays on
    the left (DIY facecam circle + 'Installing a Subpanel' card) - the
    install crop (0,100,950,634) contains NO overlay, verified by viewing
    the staged crop at 100%. Trade-off: the 16:9 band cuts the chairs'
    tops; the man + bag + stilt post are fully in.
  * how-it-works-readings: shot 045749 (XEG6wl3htec @ 65s, 720p max).
    Hand holding a yellow/black General pin moisture meter against a wall
    at the baseboard, screen reading 8.0% (at exact 1:00 it read 33.0%);
    man's head blurred in the right background. Same moment as the
    installed file, crisper. The HouseCalls watermark bottom-right in the
    full frame is NOT in the crop (corner viewed at 100%). "GENERAL" on
    the meter is in-scene equipment branding.
  * how-it-works-steps: shot 045829 (ANsiGdDGyT8 @ 47s, 1080p). Teal
    injection-drying machine bottom-centre, yellow hoses to three clear
    floor-drying mats, wet grey floor, man's legs left; sharp, well-lit.
    The installed file is hazy/washed-out by comparison; the side-by-side
    proves the new frame reads clearly better.
  * mobile-home-drying: shot 050012 (lu1JR4I_9xg @ 121s, 1080p).
    Underbelly of a manufactured home: black/silver vapor barrier on the
    ground, white drain pipe with elbow middle-right, concrete pier block
    left, insulation above; flashlight glare centre, dark edges, but
    sharp and recognisable. The rusty steel beam across the top is real
    underbelly structure, not a defect. The Drew's Roofing watermark
    bottom-right in the full frame is NOT in the crop (corner viewed at
    100%).
- HELD (not installed, see FINDINGS-fullres-batch9.md):
  * first-hour-checklist-checklist (jg45cIRuBHM @ 30s, 1080p): the new
    frame is visibly MOTION-BLURRED - the blue dehumidifier (the subject)
    is smeared diagonally and the whole frame is soft (shaky
    walkthrough). The INSTALLED 640x360 file is a different, static
    moment of the same dehumidifier in the same office - sharp, the
    Dri-Eaz label legible. Display-size side-by-side
    (qa/images/stage-batch9/first-hour-checklist-checklist-side-by-side.jpg)
    proves the installed file is better. The browser's "slight motion
    blur" understates it. Installed file stays; no re-capture needed
    (the installed photo is the good sharp view).
  * first-hour-checklist-shutoff (7-cCcYviJqQ @ 70s, 1080p): the new
    frame's two hands COVER the brass drain-valve cap - the valve itself
    is not visible, only the gas control unit. The INSTALLED 640x360 file
    shows TWO hands working on the brass valve AND the brass valve
    clearly visible (gold, centre) with the blue PEX pipe right - the
    better photo for the alt. Display-size side-by-side proves it.
    Installed file stays; no re-capture needed.
  * insurance-coverage (A5ADFInxg4s @ 121s, 2160p 4K): the new frame is a
    sharp white-PVC joint close-up, but it does NOT show the alt's other
    two claims - the black pipe is not identifiable (bottom is a dark
    void) and the standing water reads as darkness, not brown water. The
    INSTALLED 640x360 file shows the black pipe (top-left, with coupling)
    AND the standing brown water (large reflective brown surface) clearly.
    Display-size side-by-side proves the installed file matches the alt
    better. Sharper but worse-matching is not genuinely better. Installed
    file stays; no re-capture needed.
- Alt corrections: 0 - every alt matches its new frame.
- Reuse net (qa/images/reuse_check.py, fresh disk reads vs the 99 PHP
  images): run on the staged crops before install; 0 exact md5 on all 6,
  nearest aHash dist 14-24 (no close flags at all). Re-run on installed
  files after; see FINDINGS-fullres-batch9.md for the result.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:eba9ab99-a21b-56ea-872d-3c8385f23f7a")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "floors-drying.jpg": ("floors.astro", "20261130T045458.529103447Z",
   (62, 0, 1413, 760), 640 / 360,
   "A man kneeling beside a yellow air mover on a hardwood floor with a blue dehumidifier behind him",
   "HE9aVU_9D-A @ 84s, 1080p"),
 "floors-types.jpg": ("floors.astro", "20261130T045529.387107043Z",
   (62, 0, 1413, 760), 640 / 360,
   "Water pooling at vinyl plank seams on a floor",
   "zpZH6OFPBFA @ 95s, 1080p"),
 "fort-myers-beach-enclosures.jpg": ("fort-myers-beach.astro", "20261130T045652.874221710Z",
   (0, 100, 950, 634), 640 / 360,
   "A man sweeping the concrete slab floor of the ground level enclosure under an elevated home with stilt columns",
   "COvfTSpnWrU @ 254s, 1080p (right-portion crop)"),
 "how-it-works-readings.jpg": ("how-it-works.astro", "20261130T045749.624153408Z",
   (62, 0, 1413, 760), 640 / 360,
   "A hand holding a yellow and black pin moisture meter against a wall at the baseboard, the screen reading 8.0",
   "XEG6wl3htec @ 65s, 720p max"),
 "how-it-works-steps.jpg": ("how-it-works.astro", "20261130T045829.319734092Z",
   (62, 0, 1413, 760), 640 / 360,
   "A teal injection drying machine with yellow hoses connected to floor drying mats on a wet floor",
   "ANsiGdDGyT8 @ 47s, 1080p"),
 "mobile-home-drying.jpg": ("mobile-home.astro", "20261130T050012.888577289Z",
   (62, 0, 1413, 760), 640 / 360,
   "The underbelly of a manufactured home with black vapor barrier, a white drain pipe and a concrete pier block",
   "lu1JR4I_9xg @ 121s, 1080p"),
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
