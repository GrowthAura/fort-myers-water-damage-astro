#!/usr/bin/env python3
"""Extract the wave-1 worklist from qa/images/ledger-round2.md.

Wave 1 = audit categories (a) + (b), minus about-work (DEFERRED to the design
round's end). Prints: file | installed px | type | video ID + timestamp | alt.
Also writes the same table to qa/people-fix-wave1-worklist.md.
Run with any python3 (stdlib only).
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "qa", "images", "ledger-round2.md")

WAVE1_A = [
    "areas-areas.jpg", "burst-pipe-drying.jpg", "contact-hero.jpg",
    "contact-ready.jpg", "disclaimer-questions.jpg", "disclaimer-safety.jpg",
    "estero-pays.jpg", "estero-season.jpg", "flood-cleanup-reentry.jpg",
    "floors-drying.jpg", "fort-myers-beach-reentry.jpg", "how-it-works-hero.jpg",
    "north-fort-myers-hero.jpg", "terms-use.jpg", "vacant-home-hero.jpg",
    "ceiling-leak-sagging.jpg", "lehigh-acres-hero.jpg", "vacant-home-rooms.jpg",
]
WAVE1_B = [
    "bonita-springs-river.jpg", "bonita-springs-services.jpg", "burst-pipe-hero.jpg",
    "cast-iron-pipe-cleanup.jpg", "commercial-arrival.jpg", "cost-questions.jpg",
    "fort-myers-beach-enclosures.jpg", "fort-myers-beach-hero.jpg",
    "north-fort-myers-river.jpg", "privacy-policy-choices.jpg",
    "privacy-policy-hero.jpg", "sewage-cleanup-containment.jpg",
    "sewage-cleanup-safety.jpg", "sewage-cleanup-hero.jpg",
    "vacant-home-drying.jpg", "water-removal-surge.jpg",
    "flood-cleanup-drying.jpg", "privacy-policy-sharing.jpg",
    "water-removal-equipment.jpg", "disclaimer-hero.jpg", "water-removal-hero.jpg",
]
# about-work.jpg (b) is DEFERRED - not in either list.
WAVE1 = [("a", f) for f in WAVE1_A] + [("b", f) for f in WAVE1_B]

HEROES = {
    "contact-hero.jpg", "how-it-works-hero.jpg", "lehigh-acres-hero.jpg",
    "north-fort-myers-hero.jpg", "vacant-home-hero.jpg", "burst-pipe-hero.jpg",
    "disclaimer-hero.jpg", "fort-myers-beach-hero.jpg", "privacy-policy-hero.jpg",
    "sewage-cleanup-hero.jpg", "water-removal-hero.jpg",
}

def parse_ledger(path):
    rows = {}
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line.startswith("|") or line.startswith("| ---") or line.startswith("| slot"):
            continue
        cells = [c.strip() for c in line.split("|")[1:-1]]
        if len(cells) < 5:
            continue
        rows[cells[0]] = {"px": cells[1], "source": cells[2], "alt": cells[3],
                          "verdict": cells[4]}
    return rows

def main():
    rows = parse_ledger(LEDGER)
    out = ["# Wave 1 worklist — people-photos fix (audit (a)+(b), minus about-work DEFERRED)",
           "",
           "Order: heroes first, then (a) non-heroes, then (b) non-heroes.",
           "Exact-dimensions rule: every replacement must match the installed px exactly.",
           "",
           "| # | cat | hero | file | installed px | type | video ID + ts | alt (installed) |",
           "|---|---|---|---|---|---|---|---|"]
    missing = []
    n = 0
    ordered = sorted(WAVE1, key=lambda t: (0 if t[1] in HEROES else 1, t[0], t[1]))
    for cat, f in ordered:
        n += 1
        r = rows.get(f)
        if r is None:
            missing.append(f)
            out.append(f"| {n} | {cat} | {'YES' if f in HEROES else ''} | {f} | ?? | ?? | ?? | ?? |")
            continue
        typ = "ILLUS" if r["source"].startswith("ILLUSTRATION") else "photo"
        src = r["source"]
        m = re.search(r"([A-Za-z0-9_-]{11})\s*@\s*([0-9:]+)s?", src)
        vid = f"{m.group(1)} @ {m.group(2)}s" if m else src[:60]
        out.append(f"| {n} | {cat} | {'YES' if f in HEROES else ''} | {f} | {r['px']} | {typ} | {vid} | {r['alt']} |")
    out.append("")
    out.append(f"Total wave-1 slots: {n} (heroes: {len(HEROES & {f for _, f in WAVE1})})")
    if missing:
        out.append(f"MISSING from ledger: {', '.join(missing)}")
    text = "\n".join(out) + "\n"
    print(text)
    with open(os.path.join(ROOT, "qa", "people-fix-wave1-worklist.md"), "w", encoding="utf-8") as fh:
        fh.write(text)

if __name__ == "__main__":
    main()
