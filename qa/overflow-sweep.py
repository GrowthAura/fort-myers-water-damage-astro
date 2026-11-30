#!/usr/bin/env python3
"""Sitewide overflow sweep: every dist page at 1440/390/320 on the :8901 preview.
Reports any element wider than the viewport + scrollWidth != viewport.
Usage: python3 qa/overflow-sweep.py"""
import json
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8901"
PAGES = ["/", "/water-removal/", "/drying/", "/sewage-cleanup/", "/ac-leak/", "/ceiling-leak/",
         "/condo-leak/", "/cast-iron-pipe/", "/vacant-home/", "/burst-pipe/", "/mobile-home/",
         "/slab-leak/", "/flood-cleanup/", "/water-heater-leak/", "/appliance-leak/", "/floors/",
         "/cabinets/", "/commercial/", "/about/", "/contact/", "/areas/", "/cape-coral/",
         "/lehigh-acres/", "/north-fort-myers/", "/fort-myers-beach/", "/estero/", "/bonita-springs/",
         "/first-hour-checklist/", "/cost/", "/insurance/", "/how-it-works/",
         "/privacy-policy/", "/terms/", "/disclaimer/"]
VIEWPORTS = [1440, 390, 320]

JS = """(vw) => {
  const wide = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width > vw + 0.5) wide.push(el.tagName + '.' + String(el.className.baseVal !== undefined ? '' : el.className).split(' ')[0] + ' w=' + Math.round(r.width));
  });
  return {scrollW: document.documentElement.scrollWidth, vw: window.innerWidth, wide: wide.slice(0, 8)};
}"""

def main():
    failures = 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        for path in PAGES:
            for vw in VIEWPORTS:
                pg = b.new_page(viewport={"width": vw, "height": 900})
                pg.goto(BASE + path, wait_until="networkidle")
                pg.evaluate("() => document.fonts.ready")
                pg.wait_for_timeout(300)
                m = pg.evaluate(JS, vw)
                ok = m["scrollW"] == vw and not m["wide"]
                if not ok:
                    failures += 1
                    print(f"FAIL {path}@{vw}: {m}")
                pg.close()
        b.close()
    print(f"SWEEP: {len(PAGES) * len(VIEWPORTS)} checks, {failures} failures")

if __name__ == "__main__":
    main()
