#!/usr/bin/env python3
"""Measure H1 line counts at 1440 (desktop) + 390 (mobile) for all 34 pages.
Run: ~/workspace/arizona-slab-leak-cleanup/qa/batch5/venv/bin/python qa/measure-h1.py [out.json]
Serves from the :8901 preview (dist/). Baseline BEFORE the H1 fix, then re-run AFTER.
Line count via Range.getClientRects() over the h1 contents (counts real line boxes).
"""
import json, sys
from playwright.sync_api import sync_playwright

BASE = 'http://localhost:8901'
ROUTES = ['/', '/water-removal/', '/drying/', '/sewage-cleanup/', '/burst-pipe/',
          '/flood-cleanup/', '/slab-leak/', '/ac-leak/', '/ceiling-leak/',
          '/water-heater-leak/', '/appliance-leak/', '/condo-leak/', '/cast-iron-pipe/',
          '/vacant-home/', '/mobile-home/', '/floors/', '/cabinets/', '/commercial/',
          '/about/', '/contact/', '/areas/', '/cape-coral/', '/lehigh-acres/',
          '/north-fort-myers/', '/fort-myers-beach/', '/estero/', '/bonita-springs/',
          '/first-hour-checklist/', '/cost/', '/insurance/', '/how-it-works/',
          '/privacy-policy/', '/terms/', '/disclaimer/']

JS = """() => {
  const h1 = document.querySelector('.hero h1');
  if (!h1) return null;
  const r = document.createRange(); r.selectNodeContents(h1);
  const rects = r.getClientRects();
  // getClientRects returns one rect per text-node fragment per line; the h1
  // has 2 text nodes (plain + .accent span), so group by y to count lines.
  const tops = [...new Set([...rects].map(x => Math.round(x.top)))];
  const cs = getComputedStyle(h1);
  const inner = document.querySelector('.hero-inner');
  const photo = document.querySelector('.hero-photo');
  return {
    text: h1.innerText.replace(/\\s+/g, ' ').trim(),
    lines: tops.length,
    fontSize: cs.fontSize,
    lineHeight: cs.lineHeight,
    colWidth: Math.round(h1.parentElement.getBoundingClientRect().width),
    gridCols: inner ? getComputedStyle(inner).gridTemplateColumns : null,
    photoWidth: photo ? Math.round(photo.getBoundingClientRect().width) : null,
    h1Width: Math.round(h1.getBoundingClientRect().width),
  };
}"""

out = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for vw in (1440, 390):
        pg = b.new_page(viewport={'width': vw, 'height': 900})
        for route in ROUTES:
            pg.goto(BASE + route, wait_until='networkidle')
            m = pg.evaluate(JS)
            out.setdefault(route, {})[str(vw)] = m
            print(f"{vw} {route} lines={m['lines']} size={m['fontSize']} col={m['colWidth']} photo={m['photoWidth']} | {m['text'][:70]}")
        pg.close()
    b.close()

dest = sys.argv[1] if len(sys.argv) > 1 else 'qa/layout-h1-baseline.json'
json.dump(out, open(dest, 'w'), indent=1)
print('wrote', dest)
