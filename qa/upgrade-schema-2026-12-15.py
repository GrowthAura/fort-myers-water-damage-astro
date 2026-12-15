#!/usr/bin/env python3
"""Killer-level schema upgrade (owner order 2026-12-15). Schema is ours;
INVENT NOTHING: no ratings/reviews/prices/licenses/certs/sameAs beyond what
already existed. Adds only facts stated on the site: brand, phone, real
address, Lee County + 6 areas, 24/7 hours, the 12 kept services + URLs.
Homepage FAQ replaced with the new paste's 6 Q&A word-for-word.
Run: python3 qa/upgrade-schema-2026-12-15.py  (idempotent)"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data"
APEX = "https://fortmyerswaterdamagerestoration.us"
PHONE = "+1-239-356-3708"
HOURS = {"@type": "OpeningHoursSpecification",
         "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday",
                       "Friday", "Saturday", "Sunday"],
         "opens": "00:00", "closes": "23:59"}
AREAS = [{"@type": "AdministrativeArea", "name": "Lee County"}] + [
    {"@type": "City", "name": n} for n in
    ["Fort Myers", "Cape Coral", "Lehigh Acres", "North Fort Myers",
     "Fort Myers Beach", "Estero", "Bonita Springs"]]
SERVICES_12 = [
    ("Emergency Water Removal", "/water-removal/"),
    ("Water Mitigation and Structural Drying", "/drying/"),
    ("Sewage Backup Cleanup", "/sewage-cleanup/"),
    ("Flood and Storm Cleanup", "/flood-cleanup/"),
    ("AC Leak Water Damage", "/ac-leak/"),
    ("Ceiling Leak Water Damage", "/ceiling-leak/"),
    ("Burst Pipe, Supply Line, Washer Hose and Water Heater Cleanup", "/burst-pipe/"),
    ("Slab Leak Water Damage", "/slab-leak/"),
    ("Condo Water Damage", "/condo-leak/"),
    ("Mobile Home Water Damage", "/mobile-home/"),
    ("Commercial Water Damage", "/commercial/"),
    ("Vacant Home Water Damage", "/vacant-home/"),
]
HOME_FAQ = [
    ("Who do I call first when water is coming into the house?",
     "Close the valve first. Then call 239-356-3708 to get the water out and the structure dried, call a plumber, roofer or HVAC tech to fix the source, and call your insurer to report the loss. Drying can start before the plumber finishes, as long as the water is off."),
    ("Should I run the AC after a leak?",
     "Yes, if the water was clean and came from somewhere else, because cooling pulls moisture out of the air. No, if the AC itself is leaking, until the drain line is cleared. And no after sewage or floodwater, so contaminated air doesn't move through the ducts."),
    ("Can I stay home while the house dries?",
     "Usually, for a clean-water leak. The equipment is loud and runs warm day and night, so the AC will work harder. After sewage or floodwater, stay out of the affected rooms, and never stand under a sagging ceiling."),
    ("How do I know the walls are dry inside?",
     "Not by touch. Drywall dries on the surface first, while the bottom few inches and the framing behind it stay wet. The test is meter readings compared with dry walls in the same house, and they go into your drying log."),
    ("Do I have to use the restoration company my insurer recommends?",
     "Usually not, unless your policy includes a managed repair program you agreed to. Check before you sign anything."),
    ("Is there 24 hour water damage service in Fort Myers?",
     "Yes. 239-356-3708 is answered around the clock, nights, weekends and holidays included. Arrival depends on where you are and how many calls are coming in, which climbs after a big storm. You're told the timing before anyone heads out."),
]
CHANGED = {"home", "burst-pipe", "sewage-cleanup", "drying", "about"}

for path in sorted(DATA.glob("*-schema.json")):
    slug = path.name.replace("-schema.json", "")
    doc = json.loads(path.read_text())
    for node in doc.get("@graph", []):
        t = node.get("@type")
        if t in ("WebPage", "AboutPage", "ContactPage"):
            node.setdefault("inLanguage", "en-US")
            node.setdefault("isPartOf", {"@id": f"{APEX}/#website"})
            node.setdefault("about", {"@id": f"{APEX}/#org"})
            if slug in CHANGED:
                node["dateModified"] = "2026-12-15"
        if t == "Service":
            node.setdefault("provider", {"@id": f"{APEX}/#org"})
            node["hoursAvailable"] = HOURS
            node.setdefault("areaServed", AREAS)
            node.setdefault("availableChannel", {
                "@type": "ServiceChannel",
                "servicePhone": {"@type": "ContactPoint",
                                 "telephone": PHONE,
                                 "contactType": "customer service"}})
        if t == "FAQPage":
            node.setdefault("isPartOf", {"@id": node.get("@id", "").replace("#faq", "#webpage")})
    if slug == "home":
        for node in doc["@graph"]:
            t = node.get("@type")
            if t == "Organization":
                node["@type"] = ["Organization", "HomeAndConstructionBusiness"]
                node["logo"] = f"{APEX}/favicon.svg"
                node["image"] = f"{APEX}/images/hero.jpg"
                node["areaServed"] = AREAS
                node["openingHoursSpecification"] = HOURS
                node["contactPoint"] = {
                    "@type": "ContactPoint", "telephone": PHONE,
                    "contactType": "customer service",
                    "areaServed": "US", "availableLanguage": "en",
                    "hoursAvailable": HOURS}
                node["hasOfferCatalog"] = {
                    "@type": "OfferCatalog", "name": "Water Damage Services",
                    "itemListElement": [
                        {"@type": "Offer", "itemOffered": {
                            "@type": "Service", "name": name,
                            "url": APEX + url,
                            "provider": {"@id": f"{APEX}/#org"}}}
                        for name, url in SERVICES_12]}
            if t == "WebPage":
                node["description"] = ("Water in your Fort Myers home? Call "
                    "239-356-3708 any hour. Water removal, drying to measured "
                    "readings, sewage and flood cleanup across Lee County.")
                node["primaryImageOfPage"] = f"{APEX}/images/hero.jpg"
            if t == "Service":
                # keep existing areaServed (with sameAs), prepend Lee County
                existing = node.get("areaServed", [])
                if not any(a.get("name") == "Lee County" for a in existing):
                    node["areaServed"] = [AREAS[0]] + existing
                node["hasOfferCatalog"] = {
                    "@type": "OfferCatalog", "name": "Water Damage Services",
                    "itemListElement": [
                        {"@type": "Offer", "itemOffered": {
                            "@type": "Service", "name": name,
                            "url": APEX + url}}
                        for name, url in SERVICES_12]}
            if t == "FAQPage":
                node["mainEntity"] = [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in HOME_FAQ]
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
    print("upgraded", path.name)
