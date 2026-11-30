#!/usr/bin/env python3
"""Contact-hero fix (2026-11-30): replace the dissolve-ghosted 480x360 frame
with the phone-free tight crop of the clean 28s frame from the same video.
- Source: 022807 player frame (1348x705) from the batch-3 browser snapshots
  (browser-task:93c5c759-c399-5245-bb00-dad45db1d244), ANsiGdDGyT8 @ 28s, 1080p.
  The intended scene (tech + tablet + Sunbelt truck + SERVPRO truck) has NO
  clean frame in the video (30s loads black; ~32s is the ghosted dissolve).
- Crop (0,0,850,638): truck front + technician walking. Third-party phone
  "480-503-2090" at x~880 excluded by measured rows (30px margin); bottom
  cut at y=638 excludes the progress bar + "Pause K" tooltip.
- Alt corrected from the pixels: "A SERVPRO wrapped truck with a technician
  walking beside it" (no tablet, no Sunbelt truck, no Fort Myers home claim).
- NO upscaling: installed at the crop's native pixel size; JPG q85.
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us';
  NO GPS; NO XMP (asserted). Reuse net (reuse_check.py + Astro-corpus
  check): 0 exact md5 vs 99 PHP images (nearest aHash 20) and vs 106
  installed Astro images (nearest 15).
Run with the Arizona venv python (has PIL + piexif). Idempotent.
"""
import os, re, shutil, subprocess
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = "fortmyerswaterdamagerestoration.us"
ALT = "A SERVPRO wrapped truck with a technician walking beside it"
STAGE = os.path.join(ROOT, "qa", "images", "stage-batch3", "contact-hero-fix-stage.jpg")
DST = os.path.join(ROOT, "public", "images", "contact-hero.jpg")
PAGE = os.path.join(ROOT, "src", "pages", "contact.astro")

def set_exif(path):
    exif = piexif.load(path)
    exif["0th"][piexif.ImageIFD.ImageDescription] = SITE.encode("utf-8")
    exif["GPS"] = {}
    piexif.insert(piexif.dump(exif), path)

def main():
    assert "\u2014" not in ALT and "\u2013" not in ALT, "dash in alt"
    dirty = subprocess.run(["git", "status", "--porcelain", "src/pages/contact.astro"],
                           cwd=ROOT, capture_output=True, text=True).stdout
    assert not dirty.strip(), f"contact.astro dirty, refusing: {dirty}"
    assert os.path.exists(STAGE), f"missing staged crop: {STAGE}"
    im = Image.open(STAGE)
    assert im.size == (850, 638), f"unexpected stage size: {im.size}"
    shutil.copyfile(STAGE, DST)
    set_exif(DST)
    ex = piexif.load(DST)
    assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE
    assert not ex.get("GPS", {}), "GPS leaked"
    assert b"http://ns.adobe.com/xap/1.0/" not in open(DST, "rb").read(), "XMP present"
    w, h = Image.open(DST).size
    text = open(PAGE).read()
    pat = re.compile(r'(<img src="/images/contact-hero\.jpg" alt=")[^"]*(" width=")\d+(" height=")\d+')
    new, n = pat.subn(lambda m: m.group(1) + ALT + m.group(2) + str(w) + m.group(3) + str(h), text)
    assert n == 1, f"img tag not found exactly once in contact.astro: {n}"
    open(PAGE, "w").write(new)
    print(f"contact-hero.jpg: {w}x{h} from ANsiGdDGyT8 @ 28s tight crop -> contact.astro")

if __name__ == "__main__":
    main()
