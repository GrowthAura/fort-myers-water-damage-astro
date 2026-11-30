#!/usr/bin/env python3
"""Install YouTube full-res batch-7 frames (cloud browser, 2026-11-30) for 8 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:343f2b1c-d93e-5b10-98b4-b6e9e236a148/ (look.1.png player crops,
  1470x828 / 1475x828, one 832x828 vertical). Each crop is the video PLAYER
  FRAME ONLY, cut to the slot ratio, with watermarks / banners / player
  chrome excluded by MEASURED rows (see qa/FINDINGS-fullres-batch7.md for
  the per-slot proof; every staged crop was viewed at 100% before install,
  and the 3 close calls were proven by display-size side-by-sides in
  qa/images/stage-batch7/):
  * areas-areas: shot 040838 (jr-2j699XF8 @ 53s, 1080p). Woman standing on
    a flooded porch, floodwater at right, damaged palms/house behind her
    in Lee County, Florida; excellent/sharp/well-lit. The small Reuters
    watermark is in the player black bar, outside the crop - verified by
    viewing the full frame at 100% (no watermark in the player frame).
    Same scene as the installed file, much sharper.
  * burst-pipe-drying: shot 041236 (7sjMewv3wJg @ 25s, 1080p). Man kneeling
    laying out clear/translucent floor drying mats in a kitchen, two blue
    air movers, DRI-EAZ bag behind him; sharp. The mats are CLEAR, not
    black - alt corrected. No yellow hose is visible in this frame (the
    installed file's yellow hose is a different moment) - alt corrected.
    The video carries a faint full-width ghost watermark across the
    bottom ("Pla..." / "...ema..." / "...dicul..." / "...ols", text top
    at y~655, located by viewing the y620-780 region at 100%): the first
    staged crop (0,0,1369,770) still showed it, the second (0,0,1182,665)
    still caught its tops - the final crop (0,0,1156,650) ends above it
    and is verified clean at 100%. Trade-off: the bottom mats' bottom
    edges are cut. DRI-EAZ branding on the bag is in-scene equipment
    branding (already disclosed in round 2).
  * burst-pipe-pipes: shot 041309 (A5ADFInxg4s @ 121s, 2160p 4K). White PVC
    drain pipes in an opened ceiling with red PEX pipe behind/below them;
    excellent, sharp, well-lit. The small DIY ELIE watermark is in the
    player black bar, outside the crop - verified by viewing the full
    frame at 100%. (Same video as the held condo-leak-hero, judged on
    this timestamp's own pixels.)
  * cabinets-box: shot 041356 (-epwO5ZawjM @ 18s, 1080p). Swollen brown
    particleboard edge clearly visible under a vanity countertop, white
    cabinet door below; sharp. Water droplets are NOT visible in this
    frame (the 10s close-up showed them; 8-13s is a ghosted transition)
    - alt corrected to drop the droplets clause. Display-size
    side-by-side proves the new frame reads clearly better than the
    installed close-up (sharper, wider context, the swollen edge crisp).
  * cabinets-drying: shot 041440 (vZlz3D_gt3Y @ 27s, 1080p). Bathroom
    vanity with open lower shelves, toilet, tub, and a black air mover
    on the floor in front at right. The source is a VERTICAL handheld
    video (832x828 frame); the 16:9 band (0,360,832,828) keeps the
    vanity + air mover and drops the mirror. Trade-off: the air mover is
    partially cut at the bottom edge (inherent to the source). The
    installed file carries black pillarbox bars (round-2 note) - the new
    crop removes them entirely and is 832px wide vs ~360px of scene in
    the installed file. Display-size side-by-side proves it.
  * cape-coral-zip: shot 041524 (MJW2b4WY6Bo @ 50s exact, 1440p). Cape
    Coral canal with slab homes, screened lanais at left, docks and a
    boat on a lift at right; excellent, sharp, well-lit. No banner or
    watermark in the crop.
  * ceiling-leak-drying: shot 041601 (jg45cIRuBHM @ 26s, 1080p). Blue air
    mover on a tile floor against a wall; the black floor drying mat is
    mostly obscured behind the air mover (only a dark edge at top) - alt
    corrected to drop the mat clause. Display-size side-by-side proves
    the new frame reads clearly better than the installed file (the
    mover's details legible, the installed file mushy). Source is
    soft/shaky handheld; the new frame is still much sharper.
  * condo-leak-units: shot 041714 (kMcbTJaVPuU @ 209s, 1080p). Opened wall
    cavity with a black cast-iron drain pipe and metal clamp, wet stained
    studs; excellent, sharp, well-lit. No banner or watermark.
- HELD (not installed, see FINDINGS-fullres-batch7.md):
  * areas-permits (ANsiGdDGyT8 @ 30s, 1080p): the new frame shows the
    SERVPRO truck on a DRY street (not flooded - the alt's "flooded"
    claim would be false for it) AND carries a legible third-party phone
    number "480-503-2090" (SERVPRO of Phoenix) on the truck door,
    proven by viewing the door region at 100% (zoom in
    qa/images/stage-batch7/areas-permits-phone-zoom.png). No 16:9 crop
    can exclude it - it sits mid-frame on the truck door. Installing it
    would put another company's phone number on the site (same class as
    the contact-hero fix, which excluded a third-party phone). The
    installed 640x360 file is the mid-dissolve ghosted frame (round-2's
    weakest), but the new frame is not genuinely better overall. This
    slot needs a different video.
- Reuse net (qa/images/reuse_check.py, fresh disk reads vs the 99 PHP
  images): run on the staged crops before install and on the installed
  files after; see FINDINGS-fullres-batch7.md for the result.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text: corrected on 3 slots (burst-pipe-drying, cabinets-box,
  ceiling-leak-drying) to match what the new frames actually show;
  unchanged on the other 5. All alts dash-free. width/height set from
  real size.
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:343f2b1c-d93e-5b10-98b4-b6e9e236a148")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "areas-areas.jpg": ("areas.astro", "20261130T040838.428721789Z",
   (0, 0, 1470, 827), 640 / 360,
   "A woman standing on a flooded porch with floodwater and damaged palms behind her in Lee County, Florida",
   "jr-2j699XF8 @ 53s, 1080p"),
 "burst-pipe-drying.jpg": ("burst-pipe.astro", "20261130T041236.471165198Z",
   (0, 0, 1156, 650), 640 / 360,
   "A man laying out clear floor drying mats in a kitchen with blue air movers",
   "7sjMewv3wJg @ 25s, 1080p"),
 "burst-pipe-pipes.jpg": ("burst-pipe.astro", "20261130T041309.161731405Z",
   (0, 0, 1470, 827), 640 / 360,
   "White PVC drain pipes with red PEX pipe behind them in an opened ceiling",
   "A5ADFInxg4s @ 121s, 2160p 4K"),
 "cabinets-box.jpg": ("cabinets.astro", "20261130T041356.010880492Z",
   (0, 0, 1475, 830), 640 / 360,
   "A swollen brown particleboard edge under a vanity countertop above a white cabinet door",
   "-epwO5ZawjM @ 18s, 1080p"),
 "cabinets-drying.jpg": ("cabinets.astro", "20261130T041440.977549351Z",
   (0, 360, 832, 828), 640 / 360,
   "A bathroom vanity with cabinet doors open and a black air mover on the floor in front",
   "vZlz3D_gt3Y @ 27s, 1080p"),
 "cape-coral-zip.jpg": ("cape-coral.astro", "20261130T041524.476654119Z",
   (0, 0, 1470, 827), 640 / 360,
   "A Cape Coral canal with slab homes, screened lanais, docks and boat lifts",
   "MJW2b4WY6Bo @ 50s exact, 1440p"),
 "ceiling-leak-drying.jpg": ("ceiling-leak.astro", "20261130T041601.038747807Z",
   (0, 0, 1475, 830), 640 / 360,
   "A blue air mover on a tile floor against a wall",
   "jg45cIRuBHM @ 26s, 1080p"),
 "condo-leak-units.jpg": ("condo-leak.astro", "20261130T041714.607822446Z",
   (0, 0, 1475, 830), 640 / 360,
   "An opened wall cavity with a black cast iron drain pipe and wet stained studs",
   "kMcbTJaVPuU @ 209s, 1080p"),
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
