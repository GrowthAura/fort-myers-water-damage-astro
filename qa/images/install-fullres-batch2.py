#!/usr/bin/env python3
"""Install YouTube full-res batch-2 frames (cloud browser, 2026-11-30) for 7 slots.
- Sources: cloud-browser screenshots under ~/.hatch-browser/snapshots/
  browser-task:1a1c3a19-693d-551a-8795-7e0fb82b8744/ (look.1.png player crops;
  batch 2 produced 10 look.1.png files for 9 videos - insurance got two
  near-identical shots, 020241 used). Each crop is the video PLAYER FRAME
  ONLY, cut to the slot aspect (heroes 4:3, figures at the installed file's
  ratio), with burned-in banners / logos / watermarks / subtitles / cursors
  excluded by MEASURED rows (see qa/FINDINGS-fullres-batch2.md for the
  per-slot proof):
  * insurance-hero: shot 020241 (uSr-cdld2Sc @ 90s), 1080p. Hand + Tramex
    analog meter, needle gauge visible; no watermark, no cursor, no banner.
    Crop (100,0,1033,700) 4:3; meter body x567-953, hand enters from the
    left; dark block x>1219 + cursor x1219-1226 excluded by the right edge.
    TRAMEX brand on the meter is a real equipment label (disclosed).
  * north-fort-myers-river: shot 020041 (x2cECG1pOBg @ 20s), 360p max. Man
    wading knee-deep between mobile homes - same scene as the installed
    frame. FOX 4 bug red rows y689-849; crop (0,0,1180,671) ends 18px above
    the bug top. Installed at 1180x671: the gain is display-size matching
    (figure slot is 1132px wide; the installed 480x273 upscales 2.36x),
    not true resolution - the source is 360p (disclosed).
  * terms-contact: shot 020353 (0INQhLXmkCs @ 5s), 1080p. Wet wood floors
    + black underlayment + planks removed. Phone "866-869-4167" glyphs end
    y~74, FLOOD DAMAGE PRO logo bottom y~101; crop (0,110,1170,520) starts
    below both. Cursor x~1230 excluded by the right edge (1170).
  * bonita-springs-services: shot 020502 (22nuvW5z1tQ @ 30s), 1080p. Blue
    banner top row measured y=597, BROOKLYN logo bottom y~114; crop B
    (288,120,1205,590) clears both (7px / 6px margins) and keeps the worker
    + air mover + window + bucket + sheeted furniture. The stained ceiling
    is above y=120, out of frame -> alt corrected (ceiling clause dropped).
    Cursor x1214-1221 excluded by the right edge (1205). Candidate A
    (left side, no worker) was viewed and rejected - B is the better
    composition, worker fully in frame.
  * cost-sizes: shot 020610 (6r1Rs6TcLAQ @ 30s), 1080p. Two blue air movers
    + blue dehumidifier on tile floor + plastic sheeting. Banner text top
    y~620, HOUSTON logo leftmost x=1244; crop (0,0,1100,535) clears both
    (85px / 144px margins). Cursor x~1210 excluded.
  * sewage-cleanup-safety: shot 020720 (MgHNyl5Emjo @ 55s), 1080p.
    Technician in white suit + respirator behind CAUTION tape, mold walls.
    Subtitle text top y~575; crop (0,0,1200,486) ends 89px above it.
    Cursor x~1225 excluded by the right edge (1200).
  * slab-leak-signs: shot 020801 (6r1Rs6TcLAQ @ 5s), 1080p. Gloved hand
    holding a DIGITAL moisture meter reading 006% against a tile floor at
    the baseboard - NOT an infrared thermometer (ledger alt was wrong);
    alt corrected. Banner text top y~620, HOUSTON logo leftmost x=1221;
    crop (0,0,1100,529) clears both. Cursor bottom-left excluded.
- HELD (not installed, see FINDINGS-fullres-batch2.md):
  * burst-pipe-hero (OP30okjpCko @ 85s, 1080p): new frame is NOT genuinely
    better than the installed 480x360 at display size (hero displays at
    495x371, installed is already ~native) - same dark/hazy/shaky scene,
    looser framing with the door frame intruding at the right; the installed
    frame is the tighter composition. A better hero needs a different video.
  * contact-areas (x2cECG1pOBg @ 25s, 360p max): the new frame is the WRONG
    scene - a flooded street between mobile homes, no deck and no lounge
    chair, so it cannot match the alt. The installed 480x273 IS the correct
    scene (flooded deck + lounge chair) and is already watermark-free.
    NO illustration installed: the slot already holds a correct real photo
    (the owner's illustration order covers slots with NO good real frame;
    pilot precedent - areas-hero standby not installed for the same reason).
    Flagged for the parent.
- NO upscaling: installed at the crop's native pixel size; saved JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  NO GPS on any (all inner pages); NO XMP (asserted).
- Alt text: corrected ONLY where the crop excludes an element the old alt
  named (bonita-springs-services) or the old alt misidentified the device
  (slab-leak-signs); unchanged elsewhere. All alts dash-free.
  width/height set from real size.
- Refuses to edit a page file that is dirty in git.
Run with the Arizona venv python (has PIL + piexif).
"""
import os, re, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SNAP = os.path.join(os.path.expanduser("~"), "workspace", ".hatch-browser", "snapshots",
                    "browser-task:1a1c3a19-693d-551a-8795-7e0fb82b8744")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"

# filename -> (page file, shot dir, crop box, expected ratio, alt, source note)
JOBS = {
 "insurance-hero.jpg": ("insurance.astro", "20261130T020241.817246858Z",
   (100, 0, 1033, 700), 4 / 3,
   "A hand holding a black analog moisture meter against a wall with a needle gauge visible",
   "uSr-cdld2Sc @ 90s, 1080p"),
 "north-fort-myers-river.jpg": ("north-fort-myers.astro", "20261130T020041.580543461Z",
   (0, 0, 1180, 671), 480 / 273,
   "A man wading knee deep in floodwater on a street between mobile homes in North Fort Myers",
   "x2cECG1pOBg @ 20s, 360p"),
 "terms-contact.jpg": ("terms.astro", "20261130T020353.723682369Z",
   (0, 110, 1170, 520), 640 / 224,
   "Wet wood floors with black underlayment exposed and a section of planks removed",
   "0INQhLXmkCs @ 5s, 1080p"),
 "bonita-springs-services.jpg": ("bonita-springs.astro", "20261130T020502.481731497Z",
   (288, 120, 1205, 590), 550 / 282,
   "A living room being dried with a worker and a blue air mover, furniture in plastic sheeting",
   "22nuvW5z1tQ @ 30s, 1080p"),
 "cost-sizes.jpg": ("cost.astro", "20261130T020610.760536360Z",
   (0, 0, 1100, 535), 576 / 280,
   "Two blue air movers and a blue dehumidifier on a tile floor with plastic sheeting on furniture",
   "6r1Rs6TcLAQ @ 30s, 1080p"),
 "sewage-cleanup-safety.jpg": ("sewage-cleanup.astro", "20261130T020720.967412741Z",
   (0, 0, 1200, 486), 640 / 259,
   "A technician in a white protective suit and respirator behind yellow caution tape in a room with mold stained walls",
   "MgHNyl5Emjo @ 55s, 1080p"),
 "slab-leak-signs.jpg": ("slab-leak.astro", "20261130T020801.587133535Z",
   (0, 0, 1100, 529), 588 / 283,
   "A gloved hand holding a digital moisture meter against a tile floor at the baseboard",
   "6r1Rs6TcLAQ @ 5s, 1080p"),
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
