#!/usr/bin/env python3
"""Install accepted real photos (all-real round 2026-12-15). Exact dims, EXIF desc, no GPS/XMP."""
import re, glob
from pathlib import Path
from PIL import Image
import piexif
ROOT=Path(__file__).resolve().parent.parent.parent
B='qa/images/all-real-2026-12-15'
# slot: (staged, cropbox or None=center-aspect, target, alt)
E={
'estero-season':(f'{B}/group1/estero-season/wikimedia-Ceiling_water_damage-Atomicdragon136.jpg',(0,0,1920,1080),(1351,760),'A large brown water stain spread across a white acoustic ceiling tile'),
'areas-areas':(f'{B}/group3/areas-areas/FEMA_-_37590_-_Community_Flooding_in_Florida.jpg',(0,150,3000,1838),(1470,827),'Floodwater covering a residential street in front of a single-story Florida home with palm trees'),
'bonita-springs-hero':(f'{B}/group3/bonita-springs-hero/FEMA_-_37613_-_Neighborhoodl_flooded_in_Central_Florida.jpg',(184,0,3032,2136),(960,720),'A single-story Florida home surrounded by floodwater with a white car in the flooded driveway'),
'bonita-springs-river':(f'{B}/group3/bonita-springs-river/FEMA_-_37615_-_Community_flooded_by_Tropical_Storm_Fay_in_Florida.jpg',(128,0,3088,2136),(1200,866),'A flooded residential street with a 20 mile per hour sign standing in the floodwater in front of Florida homes'),
'north-fort-myers-river':(f'{B}/group3/north-fort-myers-river/Hurricane_Ian_Aftermath_in_North_Port,_Florida_10.jpg',(0,400,3400,2334),(1180,671),'A flooded residential street with a leaning stop sign in the floodwater after a hurricane in Florida'),
'privacy-policy-choices':(f'{B}/group3/privacy-policy-choices/FEMA_-_37558_-_Flooded_neighborhood_in_Central_Florida.jpg',(0,0,2617,1889),(1200,866),'A single-story Florida home cut off by floodwater with palm trees standing in the water'),
'water-removal-surge':(f'{B}/group3/water-removal-surge/Flood102405.JPG',(0,100,1600,1000),(1280,720),'Cars submerged in brown floodwater under palm trees on a flooded Florida street'),
'vacant-home-rooms':(f'{B}/group6/vacant-home-rooms/pexels-10827192.jpg',(0,134,4000,2419),(1120,640),'An empty open-plan living room and kitchen with dark wood floors in a vacant home'),
'about-guides':(f'{B}/pass2a/about-guides/mold-speckled-wall-fema-44501-olive-hill.jpg',None,(1458,820),'Mold speckling a wall beside a torn-open section with exposed studs'),
'drying-moisture':(f'{B}/pass2a/drying-moisture/cracked-water-damaged-drywall-florida-hotel-achim-hering.jpg',None,(640,360),'Cracked, water-damaged drywall with peeling paint'),
'insurance-adjuster':(f'{B}/pass2a/insurance-adjuster/mold-damaged-room-painters-street-karen-apricot.jpg',None,(1372,710),'A mold-damaged room with stained walls and ruined furniture and debris'),
'slab-leak-signs':(f'{B}/pass2a/slab-leak-signs/cracked-slate-tile-bathroom-floor-gerardolagunes.jpg',None,(1100,529),'Cracked slate tiles across a bathroom floor'),
'burst-pipe-hero':(f'{B}/pass2b/burst-pipe-hero/wikimedia-praskle-stoupacky-burst-riser-flooded-kitchen.jpg',(0,979,2448,2815),(960,720),'Standing water across a kitchen floor with a mop and bucket after a burst pipe'),
'ceiling-leak-sagging':(f'{B}/pass2b/ceiling-leak-sagging/wikimedia-water-damage-stained-textured-ceiling.jpg',(374,0,1920,1022),(1251,828),'A water-stained textured ceiling with peeling paint at the wall junction'),
'disclaimer-safety':(f'{B}/pass2b/disclaimer-safety/fema-44505-olive-hill-mold-wall.jpg',(0,700,1993,1821),(1351,760),'Mold colonies speckling a white wall in the corner of a room'),
'estero-pays':(f'{B}/pass2b/estero-pays/wikimedia-rohrbruch-opened-ceiling-mineral-wool.jpg',(0,374,3840,2534),(1351,760),'An opened ceiling cavity with wet framing, mineral wool insulation and a copper pipe after a pipe burst'),
'terms-use':(f'{B}/pass2b/terms-use/fema-39111-wet-floor-interior.jpg',(1350,700,3000,1628),(1476,830),'Chairs and stacked drawers standing on a wet floor inside a flooded home'),
'areas-permits':(f'{B}/pass2c/areas-permits/areas-permits.jpg',None,(1280,720),'Floodwater covering a residential street and driveway in front of a single-story Florida home with palm trees'),
'contact-hero':(f'{B}/pass2c/contact-hero/contact-hero.jpg',None,(850,638),'A single-story Florida home with a palm tree, front lawn and concrete driveway'),
'fort-myers-beach-enclosures':(f'{B}/pass2c/fort-myers-beach-enclosures/fort-myers-beach-enclosures.jpg',None,(950,534),'An elevated Florida beach house on tall pilings with open space underneath'),
'lehigh-acres-hero':(f'{B}/pass2c/lehigh-acres-hero/lehigh-acres-hero.jpg',None,(880,660),'A blue pressure tank with a pump and pressure switch against a brick wall'),
'lehigh-acres-well':(f'{B}/pass2c/lehigh-acres-well/lehigh-acres-well.jpg',None,(1474,663),'Outdoor well pump equipment with pipes, valves and hoses under a tarp shelter in a yard'),
'north-fort-myers-hero':(f'{B}/pass2c/north-fort-myers-hero/north-fort-myers-hero.jpg',None,(1035,776),'A storm-destroyed manufactured home collapsed and tilted among palm trees in Florida'),
'insurance-hero':(f'{B}/pass3/insurance-hero/wikimedia-navarre-flooded-room-mold-infrogmation.jpg',(0,0,2592,1944),(933,700),'Mold patches on the walls of a flood-damaged laundry room with a toppled appliance and hanging clothes'),
'flood-cleanup-hero':(f'{B}/pass3/flood-cleanup-hero/wikimedia-editor-b-downstairs-flooded-room-everson.jpg',(0,0,2048,1536),(909,682),'Overturned furniture and debris across the floor of a bright flood-damaged living room with orange walls'),
'sewage-cleanup-safety':(f'{B}/pass3/sewage-cleanup-safety/wikimedia-hollygrove-flooded-home-interior-apricot.jpg',(0,1500,2448,2491),(1200,486),'Debris and overturned chairs piled in a contaminated, flood-damaged room with peeling walls'),
'water-removal-equipment':(f'{B}/pass3/water-removal-equipment/wikimedia-extractor-nozzle-carpet-odicaf.jpg',(24,13,1304,733),(1280,720),'Close-up of an extraction nozzle resting on striped carpet'),
}
def center_crop(im,tw,th):
    w,h=im.size; ar=tw/th
    if w/h>ar:
        nw=int(h*ar); x=(w-nw)//2; return im.crop((x,0,x+nw,h))
    nh=int(w/ar); y=(h-nh)//2; return im.crop((0,y,w,y+nh))
for slot,(src,box,(tw,th),alt) in E.items():
    im=Image.open(ROOT/src).convert('RGB')
    im=im.crop(box) if box else center_crop(im,tw,th)
    assert im.size[0]>=tw and im.size[1]>=th,(slot,im.size)
    im=im.resize((tw,th),Image.LANCZOS)
    out=ROOT/'public/images'/f'{slot}.jpg'
    ex={'0th':{piexif.ImageIFD.ImageDescription:b'fortmyerswaterdamagerestoration.us'},'Exif':{},'GPS':{},'Interop':{},'1st':{},'thumbnail':None}
    im.save(out,'JPEG',quality=82,exif=piexif.dump(ex))
    # alt update
    n=0
    for f in glob.glob(str(ROOT/'src/**/*.astro'),recursive=True):
        t=Path(f).read_text()
        pat=re.compile(r'(<img src="/images/'+re.escape(slot)+r'\.jpg" alt=")[^"]*(")')
        t2,c=pat.subn(lambda m:m.group(1)+alt+m.group(2),t)
        if c: Path(f).write_text(t2); n+=c
    print(slot,im.size,'alt updates',n)
print('installed',len(E))
