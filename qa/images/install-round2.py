#!/usr/bin/env python3
"""Install round-2 YouTube-frame fallbacks into public/images/ + update .astro img tags.
- 99 files from qa/images/candidates2/ (slots 1-100 minus slot 24 EMPTY).
- NO upscaling: files installed at native resolution (crops only where listed).
- File metadata: ImageDescription 'fortmyerswaterdamagerestoration.us' on all;
  GPS (26.62038, -81.84318) ONLY on homepage drying.jpg (the 5th geo-tag).
- Alt text: coordinator-verified drafts (see qa/images/INSTALL-VERDICTS.md);
  width/height attrs set from each installed file's REAL pixel size.
- Refuses to edit a page file that is dirty in git (except index.astro, owned by this task).
Run with the Arizona venv python (has PIL + piexif): see below.
"""
import os, re, shutil, subprocess, sys
from PIL import Image
import piexif

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAND = os.path.join(ROOT, "qa", "images", "candidates2")
PUB = os.path.join(ROOT, "public", "images")
PAGES = os.path.join(ROOT, "src", "pages")
SITE = "fortmyerswaterdamagerestoration.us"
LAT, LON = 26.62038, -81.84318

# filename -> final alt (dash-free; 5 corrected by the coordinator, see INSTALL-VERDICTS.md)
ALT = {
 "drying.jpg": "Two blue air movers and a dehumidifier running in a room with flood cut walls and floor drying mats",
 "water-removal-hero.jpg": "A flooded commercial space with a red wall, debris and standing water",
 "water-removal-equipment.jpg": "A portable carpet extractor working on a flooded red carpet in a hallway",
 "water-removal-surge.jpg": "Two people wading knee deep in brown floodwater on a flooded street in Lee County, Florida, after Hurricane Ian",
 "drying-hero.jpg": "A blue air mover and a blue dehumidifier drying a room with flood cut walls",
 "drying-equipment.jpg": "A dehumidifier and a yellow hose beside a flood cut wall in a room being dried",
 "drying-moisture.jpg": "A hand holding a moisture meter against a wall at the baseboard",
 "sewage-cleanup-hero.jpg": "Two technicians in white protective suits and respirators removing sewage water from a flooded basement",
 "sewage-cleanup-safety.jpg": "A technician in a white protective suit and respirator behind yellow caution tape in a room with mold stained walls",
 "sewage-cleanup-containment.jpg": "A technician in a protective suit taping clear plastic sheeting over a doorway",
 "ac-leak-hero.jpg": "A hand touching a rust stained condensate drain pan under a ceiling air handler",
 "ac-leak-mapping.jpg": "A hand holding a thermal camera showing a thermal image of a wall",
 "ac-leak-ceiling.jpg": "A long water stain streak on a white ceiling",
 "ceiling-leak-hero.jpg": "A white ceiling with a dark square hole and brown water stains around it",
 "ceiling-leak-sagging.jpg": "A ceiling panel sagging down with a large brown water stain",
 "ceiling-leak-drying.jpg": "A blue air mover on a tile floor against a wall with a black floor drying mat",
 "condo-leak-hero.jpg": "A wet ceiling bulge with a water droplet forming and running down",
 "condo-leak-units.jpg": "An opened wall cavity with a black cast iron drain pipe and wet stained studs",
 "condo-leak-drying.jpg": "A blue dehumidifier in a bathroom with a toilet and bathtub behind it",
 "cast-iron-pipe-hero.jpg": "A trench with a new white PVC elbow and an old dark cast iron pipe stub",
 "cast-iron-pipe-camera.jpg": "A sewer camera view looking down a dark scaled and corroded cast iron drain pipe",
 "cast-iron-pipe-cleanup.jpg": "A technician carrying flood cut drywall past exposed studs with a dehumidifier and a wet vacuum",
 "vacant-home-hero.jpg": "A man standing in a muddy living room with a futon, a dresser and debris on the floor after a flood",
 "vacant-home-drying.jpg": "A flood cut room with exposed studs, a worker crouching and a wet vacuum and dehumidifier",
 "burst-pipe-hero.jpg": "A person bent over under a bathroom sink cabinet with water spraying out",
 "burst-pipe-pipes.jpg": "White PVC drain pipes with red PEX pipe behind them in an opened ceiling",
 "burst-pipe-drying.jpg": "A man laying out black floor drying mats with a yellow hose in a kitchen",
 "mobile-home-hero.jpg": "A water stained rotten mobile home floor with a hole and pink insulation, seen through a doorway",
 "mobile-home-layers.jpg": "Floor joists and pink insulation with decking removed under a manufactured home floor",
 "mobile-home-drying.jpg": "The underbelly of a manufactured home with black vapor barrier, a white drain pipe and a concrete pier block",
 "slab-leak-hero.jpg": "A hole cut in a concrete slab with muddy water at the bottom and a pipe fitting visible",
 "slab-leak-signs.jpg": "A gloved hand holding an infrared thermometer against a tile floor at the baseboard",
 "slab-leak-drying.jpg": "A flood cut wall with exposed studs and insulation and a blue dehumidifier drying a tile floor",
 "flood-cleanup-hero.jpg": "A blue submersible pump being lowered into a hole in a wood floor",
 "flood-cleanup-reentry.jpg": "A man in a blue protective suit and a full face respirator entering a home",
 "flood-cleanup-drying.jpg": "Two workers in a flood cut room with a hose, a wet vacuum and a dehumidifier",
 "water-heater-leak-hero.jpg": "A grey water heater with a rusty brown puddle spreading across a concrete floor around the tank base in a utility room",
 "water-heater-leak-locations.jpg": "A water heater in a utility room with a laundry sink beside it and a furnace on the right",
 "water-heater-leak-drying.jpg": "A white home dehumidifier on a carpeted bedroom floor plugged into the wall",
 "appliance-leak-hero.jpg": "A green tub full of murky water on a wet concrete floor with a black hose and a white washer at the edge",
 "appliance-leak-shutoff.jpg": "A washer supply valve box with red and blue valves, black hoses and a white drain pan below",
 "appliance-leak-drying.jpg": "A hand carrying a white box fan onto a carpeted floor next to a wood vinyl plank floor",
 "floors-hero.jpg": "Vinyl planks with a section removed, black underlayment exposed with water beading on it and a lifted plank",
 "floors-types.jpg": "Water pooling at vinyl plank seams on a floor",
 "floors-drying.jpg": "A man kneeling beside a yellow air mover on a hardwood floor with a blue dehumidifier behind him",
 "cabinets-hero.jpg": "A white kitchen cabinet with a swollen brown MDF core exposed at the bottom edge of a door",
 "cabinets-box.jpg": "A swollen brown particleboard edge under a vanity countertop with water droplets on the cabinet door below",
 "cabinets-drying.jpg": "A bathroom vanity with cabinet doors open and a black air mover on the floor in front",
 "commercial-hero.jpg": "An office with plastic containment taped over a doorway and a person at the right",
 "commercial-buildings.jpg": "An office room with a plastic containment barrier taped over a doorway, a dark wet floor and debris at the left",
 "commercial-arrival.jpg": "A crew member cutting drywall in an office hallway with plastic containment and a grey air mover in the foreground",
 "first-hour-checklist-hero.jpg": "A hand turning a blue washer supply valve on a green wall with a second blue valve beside it",
 "first-hour-checklist-shutoff.jpg": "Two hands working on the brass drain valve at the bottom of a water heater tank with blue PEX pipe beside it",
 "first-hour-checklist-checklist.jpg": "A blue dehumidifier on a tile office floor with a desk chair beside it",
 "insurance-hero.jpg": "A hand holding a black analog moisture meter against a wall with a needle gauge visible",
 "insurance-coverage.jpg": "The inside of an opened ceiling with a black pipe, white PVC pipe and standing brown water below",
 "insurance-adjuster.jpg": "A hand holding an analog moisture meter against a wall, the meter held horizontal",
 "cost-hero.jpg": "Three blue air movers and a blue dehumidifier on a tile floor in an office with black floor drying mats",
 "cost-sizes.jpg": "Two blue air movers and a blue dehumidifier on a tile floor with plastic sheeting on furniture",
 "cost-questions.jpg": "A man adjusting a yellow air mover on a hardwood floor with a blue dehumidifier behind him",
 "cape-coral-hero.jpg": "A square hole cut through tile flooring into a concrete slab with muddy water at the bottom",
 "cape-coral-water.jpg": "A flooded drinking water meter box in grass with brown water and the meter visible",
 "cape-coral-zip.jpg": "A Cape Coral canal with slab homes, screened lanais, docks and boat lifts",
 "north-fort-myers-hero.jpg": "A man kneeling beside an opened rotten floor section in a manufactured home",
 "north-fort-myers-floor.jpg": "An opened manufactured home floor with soaked yellow insulation, rotten decking and a new joist being fitted",
 "north-fort-myers-river.jpg": "A man wading knee deep in floodwater on a street between mobile homes in North Fort Myers",
 "lehigh-acres-hero.jpg": "A blue well pressure tank and a water heater against a block wall with a presenter gesturing",
 "lehigh-acres-well.jpg": "A pressure gauge, brass valves and blue PEX pipe with a hand turning a valve",
 "lehigh-acres-services.jpg": "Two orange air movers and a blue dehumidifier on a concrete slab floor with flood cut baseboards",
 "areas-hero.jpg": "A gutted room with flood cut walls and a bathtub in Fort Myers",
 "areas-permits.jpg": "A SERVPRO truck on a flooded residential street in Fort Myers",
 "areas-areas.jpg": "A woman standing on a flooded porch with floodwater and damaged palms behind her in Lee County, Florida",
 "estero-hero.jpg": "A damaged apartment ceiling with a hole, water stains, peeling paint and a bucket hanging to catch drips",
 "estero-pays.jpg": "An opened wall with a blue riser pipe and a technician pointing at it",
 "estero-season.jpg": "A man pointing at a stained ceiling in a home",
 "bonita-springs-hero.jpg": "A Bonita Springs home surrounded by floodwater with water reaching the walls and boarded windows",
 "bonita-springs-river.jpg": "A woman in waders photographing a flooded street with blue dumpsters floating",
 "bonita-springs-services.jpg": "A living room being dried with furniture in plastic sheeting, a worker with a blue air mover and a stained ceiling above",
 "fort-myers-beach-hero.jpg": "An elevated home on white stilts with a white exterior staircase, a worker on the stairs and a ground level enclosure below",
 "fort-myers-beach-reentry.jpg": "A man in a white shirt, a respirator and red ear protection with storm debris and a damaged home behind him",
 "fort-myers-beach-enclosures.jpg": "A man sweeping the concrete slab floor of the ground level enclosure under an elevated home with stilt columns",
 "contact-hero.jpg": "A SERVPRO technician holding a tablet beside a Sunbelt Rentals truck and a SERVPRO wrapped truck at a Fort Myers home",
 "contact-ready.jpg": "An empty apartment being dried with a technician, dehumidifiers and air movers",
 "contact-areas.jpg": "A flooded deck and lounge chair at a home in North Fort Myers",
 "how-it-works-hero.jpg": "A technician crouching at a hallway wall taking a moisture reading with a dehumidifier at the right",
 "how-it-works-steps.jpg": "A teal injection drying machine with yellow hoses connected to floor drying mats on a wet floor",
 "how-it-works-readings.jpg": "A hand holding a yellow and black pin moisture meter against a wall at the baseboard, the screen reading 8.0",
 "about-hero.jpg": "An orange air mover on a concrete slab floor",
 "about-work.jpg": "Two workers in a basement room with an orange wet vacuum and a green dehumidifier and flood cut baseboards",
 "about-guides.jpg": "A technician holding a phone showing a photo of a moisture meter reading",
 "privacy-policy-hero.jpg": "A worker in a white protective suit tearing out a bathroom wall in a flooded home",
 "privacy-policy-sharing.jpg": "Two technicians working together at an electrical panel in an apartment building",
 "privacy-policy-choices.jpg": "A couple in waders standing in floodwater surveying their flooded home in Bonita Springs",
 "terms-hero.jpg": "A red building standing in floodwater in Fort Myers",
 "terms-use.jpg": "A man standing in a doorway holding a tool with a blue pump at his feet and water on the floor",
 "terms-contact.jpg": "Wet wood floors with black underlayment exposed and a section of planks removed",
 "disclaimer-hero.jpg": "A gutted room with exposed studs and piles of insulation after a flood",
 "disclaimer-safety.jpg": "A technician in a white protective suit, a respirator and yellow gloves working on a wall in a basement",
 "disclaimer-questions.jpg": "A man on the phone at a desk and a woman on the phone with a tablet",
}

# filename -> crop: ('bottom_pct', N) trims N% off the bottom; ('box', (l,u,r,b)) absolute crop.
CROPS = {
 "vacant-home-hero.jpg": ("bottom_pct", 5),
 "slab-leak-signs.jpg": ("bottom_pct", 4),
 "bonita-springs-services.jpg": ("bottom_pct", 2),
 "flood-cleanup-reentry.jpg": ("box", (0, 140, 360, 342)),
}

def to_dms(value):
    d = int(abs(value)); m_float = (abs(value) - d) * 60
    m = int(m_float); s = round((m_float - m) * 60 * 100)
    return ((d, 1), (m, 1), (s, 100))

def set_exif(path, gps=False):
    exif = piexif.load(path)
    exif["0th"][piexif.ImageIFD.ImageDescription] = SITE.encode("utf-8")
    if gps:
        exif["GPS"][piexif.GPSIFD.GPSLatitude] = to_dms(LAT)
        exif["GPS"][piexif.GPSIFD.GPSLatitudeRef] = b"N"
        exif["GPS"][piexif.GPSIFD.GPSLongitude] = to_dms(LON)
        exif["GPS"][piexif.GPSIFD.GPSLongitudeRef] = b"W"
    else:
        exif["GPS"] = {}
    piexif.insert(piexif.dump(exif), path)

def main():
    assert len(ALT) == 99, f"ALT table has {len(ALT)} entries, expected 99"
    for alt in ALT.values():
        assert "\u2014" not in alt and "\u2013" not in alt, f"dash in alt: {alt}"
    # dirty-page guard (index.astro is ours)
    dirty = subprocess.run(["git", "status", "--porcelain", "src/pages/"], cwd=ROOT,
                           capture_output=True, text=True).stdout
    dirty_pages = [l[3:] for l in dirty.splitlines() if l.strip()]
    bad = [p for p in dirty_pages if not p.endswith("src/pages/index.astro")]
    assert not bad, f"dirty page files from another coordinator, refusing: {bad}"
    # 1. install files
    sizes = {}
    for name in sorted(ALT):
        src = os.path.join(CAND, name)
        assert os.path.exists(src), f"missing candidate: {name}"
        dst = os.path.join(PUB, name)
        if name in CROPS:
            kind, spec = CROPS[name]
            im = Image.open(src)
            w, h = im.size
            if kind == "bottom_pct":
                im = im.crop((0, 0, w, int(h * (100 - spec) / 100)))
            else:
                im = im.crop(spec)
            im.save(dst, quality=85)
        else:
            shutil.copyfile(src, dst)
        set_exif(dst, gps=(name == "drying.jpg"))
        sizes[name] = Image.open(dst).size
    # 2. verify EXIF (re-read)
    for name in sorted(ALT):
        ex = piexif.load(os.path.join(PUB, name))
        assert ex["0th"].get(piexif.ImageIFD.ImageDescription, b"").decode() == SITE, name
        gps = ex.get("GPS", {})
        if name == "drying.jpg":
            assert piexif.GPSIFD.GPSLatitude in gps, "drying.jpg missing GPS"
            def dec(dms, ref):
                v = sum(float(n) / float(d) / (60 ** i) for i, (n, d) in enumerate(dms))
                return -v if ref in (b"S", b"W") else v
            la = dec(gps[piexif.GPSIFD.GPSLatitude], gps[piexif.GPSIFD.GPSLatitudeRef])
            lo = dec(gps[piexif.GPSIFD.GPSLongitude], gps[piexif.GPSIFD.GPSLongitudeRef])
            assert abs(la - LAT) < 1e-4 and abs(lo - LON) < 1e-4, f"GPS mismatch {la},{lo}"
            assert b"http://ns.adobe.com/xap/1.0/" not in open(os.path.join(PUB, name), "rb").read(), "XMP?"
        else:
            assert not gps, f"GPS leaked onto {name}"
    # 3. update .astro img tags (alt + width/height from REAL installed size)
    img_re = re.compile(r'<img\s+src="/images/([^"]+)"([^>]*?)\s*/?>')
    edited = {}
    for name in sorted(ALT):
        page = None
        for f in os.listdir(PAGES):
            if f.endswith(".astro") and f'"/images/{name}"' in open(os.path.join(PAGES, f), encoding="utf-8").read():
                page = f
                break
        assert page, f"no page references /images/{name}"
        path = os.path.join(PAGES, page)
        text = open(path, encoding="utf-8").read()
        m = img_re.search(text)
        found = False
        def repl(mo):
            nonlocal found
            fn, rest = mo.group(1), mo.group(2)
            if fn != name:
                return mo.group(0)
            found = True
            assert "srcset" not in rest, f"unexpected srcset on {name}"
            w, h = sizes[name]
            rest2 = re.sub(r'\s+alt="[^"]*"', "", rest)
            rest2 = re.sub(r'\s+width="\d+"', "", rest2)
            rest2 = re.sub(r'\s+height="\d+"', "", rest2)
            return (f'<img src="/images/{name}" alt="{ALT[name]}" '
                    f'width="{w}" height="{h}"{rest2} />')
        text = img_re.sub(repl, text, count=0)
        assert found, f"img tag not matched for {name} in {page}"
        open(path, "w", encoding="utf-8").write(text)
        edited.setdefault(page, []).append(name)
    # 4. report
    print(f"installed {len(sizes)} files; edited {len(edited)} pages")
    for page in sorted(edited):
        for name in edited[page]:
            print(f"  {page}: {name} {sizes[name][0]}x{sizes[name][1]}")
    print("EXIF verified: ImageDescription on all 99; GPS only on drying.jpg "
          f"({LAT}, {LON})")

if __name__ == "__main__":
    main()
