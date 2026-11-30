#!/usr/bin/env python3
"""Install YouTube full-res batch-4 frames (cloud browser, 2026-11-30) for 7 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:1fd7a4a3-0f68-5dc1-8bb6-b4dff1aed8f7/ (look.1.png player crops,
  1478x770/776). Each crop is the video PLAYER FRAME ONLY, cut to the hero
  4:3 ratio, with cursors / watermarks / player chrome excluded by MEASURED
  rows (see qa/FINDINGS-fullres-batch4.md for the per-slot proof; every
  staged crop was viewed at 100% before install):
  * fort-myers-beach-hero: shot 025255 (COvfTSpnWrU @ 160s, 1080p). White
    elevated house, white exterior staircase, worker in the yard carrying
    a board, fenced ground-level area. LEDGER TIMESTAMP CORRECTED: the
    ledger's t~=80 is WRONG (at 1:20 the video shows the bathroom demo);
    the exterior shot is at ~2:40. Red progress-bar dot (x929-939, y766-769)
    excluded by shaving the bottom to y=750 (crop 250,0,1250,750). No
    channel watermark found in the bottom-right corner at 100% (the
    browser's watermark claim was not borne out by pixels). ALT CORRECTED:
    the worker is in the yard BESIDE the stairs, not on them, and the
    stilts are not clearly white ("worker on the stairs" / "white stilts"
    -> "worker in the yard beside the stairs" / "elevated white home").
  * how-it-works-hero: shot 024706 (GUecuymrTVM @ 184s, 2160p 4K). The
    170s frame shows only the dehumidifier/meter close-up without the
    technician; 184s is the same scene sequence WITH the technician.
    Technician crouching at a hallway wall, hand flat on it, blue
    dehumidifier at right, red air mover behind. RCR branding on the cap
    and the dehumidifier (equipment branding, disclosed, same class as
    TRAMEX/Dri-Eaz). ALT CORRECTED: no moisture meter is visible in this
    frame - the hand is flat on the wall ("taking a moisture reading" ->
    dropped). LEDGER timestamp corrected 170s -> 184s.
  * mobile-home-hero: shot 024748 (67ANuMRcjJo @ 24s, 1080p). Rotten
    water-stained floor with a hole and pink insulation through a doorway.
    No Drew's channel watermark found in the bottom-right corner at 100%
    (browser claim not borne out by pixels). Display-size side-by-side
    (495x371, qa/images/stage-batch4/mobile-home-hero-side-by-side.jpg)
    proves the new frame genuinely better than the installed 480x360.
    LEDGER timestamp corrected t~=20 -> 24s.
  * north-fort-myers-hero: shot 024821 (iCNdHRoCags @ 9s, 1080p). Man
    kneeling beside an opened rotten floor section in a manufactured home;
    window backlight at right. No Straight Arrow watermark found in the
    bottom-right corner at 100% (browser claim not borne out by pixels).
    LEDGER timestamp corrected t~=10 -> 9s.
  * privacy-policy-hero: shot 025312 (COvfTSpnWrU @ 20s, 1080p). Worker in
    a white protective suit (mask/cap, red gloves) carrying a bathroom
    vanity out of a gutted bathroom. LEDGER TIMESTAMP CORRECTED: the
    ledger's t~=10 is WRONG (0:10 is a black fade-in); the bathroom scene
    runs ~0:16-0:40, 20s is the cleanest frame. No channel watermark found
    in the bottom-right corner at 100%. ALT CORRECTED: he is REMOVING the
    vanity, not tearing out a wall ("tearing out a bathroom wall" ->
    "removing a bathroom vanity").
  * sewage-cleanup-hero: shot 024847 (BA4J1O0wsA8 @ 38s, 720p max). Two
    technicians in white protective suits and respirators; left tech with
    the vacuum hose, right tech holding a dark mat. Display-size
    side-by-side (qa/images/stage-batch4/sewage-cleanup-hero-side-by-side.jpg)
    proves the new frame genuinely better than the installed 480x360
    (sharper, both techs fully visible, no work-light glare). YouTube's
    'AI content' label is on the PAGE, not burned into the frame.
    LEDGER timestamp corrected t=35 -> 38s.
  * water-heater-leak-hero: shot 025108 (7-cCcYviJqQ @ 12s exact, 1080p).
    Grey water heater with a rusty brown puddle spreading across the
    concrete floor around the tank base in a utility room; exact match,
    sharp/well-lit, no caveat.
- HELD (not installed, see FINDINGS-fullres-batch4.md):
  * slab-leak-hero (NJWss4WGBHA @ 204s, 2160p 4K): the new frame is a
    muddy close-up (blue-gloved hand + trowel + mud clods) with NO visible
    concrete slab edge, NO clearly identifiable pipe fitting and NO muddy
    water - 0/3 of the installed alt's claims are visible in it. The
    INSTALLED 480x360 frame DOES show the hole + a pipe fitting + the
    white slab edge at left. Installing the new frame would gut the alt
    to "a gloved hand digging in mud", a worse hero for the page. The
    wider hole view at ~3:17 the browser mentioned does NOT exist in the
    snapshots (all NJWss4WGBHA dirs carry t=170s in their manifest), and
    the brief forbids re-opening the browser. Needs a different video or
    a 3:17 re-capture. Same bar as the batch-2 burst-pipe and batch-3
    condo-leak holds.
  * terms-hero (ANsiGdDGyT8 @ 0s, 1080p): the new frame is a DIFFERENT
    scene from the installed one - a red LOG CABIN in a mountain valley
    with pines and a flooded river, unambiguously NOT Fort Myers. The
    INSTALLED 480x360 frame (a maroon street building in floodwater) is
    at least plausibly a Florida street scene. Installing the mountain
    cabin would make the wrong-place problem WORSE, not better, and the
    alt's "in Fort Myers" would be false for it. Needs a different video
    for a genuinely Fort Myers flood shot. Place caveat recorded honestly.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text: corrected ONLY where the crop excludes an element the old alt
  named (fort-myers-beach worker/stilts, privacy-policy vanity) or the old
  alt claims something not visible in the photo (how-it-works meter);
  unchanged elsewhere. All alts dash-free. width/height set from real size.
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:1fd7a4a3-0f68-5dc1-8bb6-b4dff1aed8f7")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "fort-myers-beach-hero.jpg": ("fort-myers-beach.astro", "20261130T025255.199514649Z",
   (250, 0, 1250, 750), 4 / 3,
   "An elevated white home with a white exterior staircase, a worker in the yard beside the stairs and a ground level enclosure below",
   "COvfTSpnWrU @ 160s, 1080p"),
 "how-it-works-hero.jpg": ("how-it-works.astro", "20261130T024706.002363875Z",
   (443, 0, 1478, 776), 4 / 3,
   "A technician crouching at a hallway wall with a blue dehumidifier at the right",
   "GUecuymrTVM @ 184s, 2160p 4K"),
 "mobile-home-hero.jpg": ("mobile-home.astro", "20261130T024748.267708962Z",
   (225, 0, 1252, 770), 4 / 3,
   "A water stained rotten mobile home floor with a hole and pink insulation, seen through a doorway",
   "67ANuMRcjJo @ 24s, 1080p"),
 "north-fort-myers-hero.jpg": ("north-fort-myers.astro", "20261130T024821.110895679Z",
   (0, 0, 1035, 776), 4 / 3,
   "A man kneeling beside an opened rotten floor section in a manufactured home",
   "iCNdHRoCags @ 9s, 1080p"),
 "privacy-policy-hero.jpg": ("privacy-policy.astro", "20261130T025312.188046762Z",
   (225, 0, 1252, 770), 4 / 3,
   "A worker in a white protective suit removing a bathroom vanity in a flooded home",
   "COvfTSpnWrU @ 20s, 1080p"),
 "sewage-cleanup-hero.jpg": ("sewage-cleanup.astro", "20261130T024847.351836095Z",
   (200, 0, 1227, 770), 4 / 3,
   "Two technicians in white protective suits and respirators removing sewage water from a flooded basement",
   "BA4J1O0wsA8 @ 38s, 720p"),
 "water-heater-leak-hero.jpg": ("water-heater-leak.astro", "20261130T025108.801031972Z",
   (451, 0, 1478, 770), 4 / 3,
   "A grey water heater with a rusty brown puddle spreading across a concrete floor around the tank base in a utility room",
   "7-cCcYviJqQ @ 12s, 1080p"),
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
    assert not clash, f"my page files dirty, refusing: {clash}"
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
