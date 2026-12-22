#!/usr/bin/env python3
"""AEO/GEO schema audit: parse every src/data/*-schema.json, report @types,
FAQPage coverage vs the visible page, BreadcrumbList, and the homepage
LocalBusiness fields. Reads dist HTML only (no rebuild, no server).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data"
DIST = ROOT / "dist"

# slug -> dist path (index.astro is home)
SLUG2DIST = {
    "home": "", "about": "about", "contact": "contact",
    "water-removal": "water-removal", "drying": "drying",
    "sewage-cleanup": "sewage-cleanup", "ac-leak": "ac-leak",
    "ceiling-leak": "ceiling-leak", "condo-leak": "condo-leak",
    "vacant-home": "vacant-home",
    "burst-pipe": "burst-pipe", "mobile-home": "mobile-home",
    "slab-leak": "slab-leak", "flood-cleanup": "flood-cleanup",
    "appliance-leak": "appliance-leak",
    "commercial": "commercial",
    "areas": "areas", "cape-coral": "cape-coral", "lehigh-acres": "lehigh-acres",
    "north-fort-myers": "north-fort-myers", "fort-myers-beach": "fort-myers-beach",
    "estero": "estero", "bonita-springs": "bonita-springs",
    "first-hour-checklist": "first-hour-checklist", "cost": "cost",
    "insurance": "insurance", "how-it-works": "how-it-works",
    "leak-water-damage": "leak-water-damage-fort-myers",
    "water-removal-drying": "water-removal-drying-fort-myers",
    "sewage-cleanup-fm": "sewage-cleanup-fort-myers",
    "cost-insurance-fm": "water-damage-cost-insurance-fort-myers",
    "mold-remediation-fm": "mold-remediation-fort-myers",
    "flood-storm-fm": "flood-storm-damage-fort-myers",
    "about-contact-fm": "about-contact",
    "service-areas-fm": "service-areas",
}


def types_of(doc):
    """Return the set of @type values at top level and inside @graph."""
    out = set()
    if isinstance(doc, dict):
        t = doc.get("@type")
        if isinstance(t, str):
            out.add(t)
        elif isinstance(t, list):
            out.update(t)
        for item in doc.get("@graph", []) or []:
            if isinstance(item, dict):
                it = item.get("@type")
                if isinstance(it, str):
                    out.add(it)
                elif isinstance(it, list):
                    out.update(it)
    return out


def main():
    files = sorted(DATA.glob("*-schema.json"))
    print(f"schema files: {len(files)}")
    parse_errors = 0
    faq_pages = 0
    breadcrumb_pages = 0
    localbusiness_pages = 0
    gaps = []
    for f in files:
        slug = f.name.replace("-schema.json", "")
        try:
            doc = json.loads(f.read_text())
        except Exception as e:
            parse_errors += 1
            print(f"  PARSE ERROR {slug}: {e}")
            continue
        types = types_of(doc)
        has_faq = "FAQPage" in types
        has_crumb = "BreadcrumbList" in types
        has_lb = bool({"LocalBusiness", "Organization", "HomeAndConstructionBusiness",
                       "GeneralContractor"} & types)
        if has_faq:
            faq_pages += 1
        if has_crumb:
            breadcrumb_pages += 1
        if has_lb:
            localbusiness_pages += 1
        # FAQ entity count + visible-text match
        faq_n = 0
        faq_missing_visible = 0
        if has_faq:
            faq = doc if doc.get("@type") == "FAQPage" else next(
                (g for g in doc.get("@graph", []) if g.get("@type") == "FAQPage"), {})
            ents = faq.get("mainEntity", []) or []
            faq_n = len(ents)
            dist_path = DIST / (SLUG2DIST[slug] + "/index.html" if SLUG2DIST[slug] else "index.html")
            html = dist_path.read_text(errors="ignore") if dist_path.exists() else ""
            for ent in ents:
                q = (ent.get("name") or "").strip()
                if q and q not in html:
                    faq_missing_visible += 1
        if not has_faq:
            gaps.append(f"{slug}: no FAQPage")
        if not has_crumb:
            gaps.append(f"{slug}: no BreadcrumbList")
        print(f"  {slug}: types={sorted(types)} faq={faq_n} "
              f"faq_not_visible={faq_missing_visible}")
    print(f"\nparse errors: {parse_errors}")
    print(f"FAQPage present: {faq_pages}/{len(files)}")
    print(f"BreadcrumbList present: {breadcrumb_pages}/{len(files)}")
    print(f"LocalBusiness/Org present: {localbusiness_pages}/{len(files)}")
    print("gaps:")
    for g in gaps:
        print(f"  - {g}")
    # homepage LocalBusiness detail
    home = json.loads((DATA / "home-schema.json").read_text())
    print("\nhome-schema.json top-level keys:", sorted(home.keys()))
    print(json.dumps(home, indent=2)[:3000])


if __name__ == "__main__":
    main()
