#!/usr/bin/env python3
"""Measure hero rendered sizes + screenshot heroes at 1919/1440/390/320.

Usage: python3 qa/hero-measure.py <outdir> <tag>
Serves from the :8901 preview (dist/ as built)."""
import json, sys, os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8901"
PAGES = [("/", "home"), ("/water-removal/", "water-removal"), ("/bonita-springs/", "bonita-springs")]
VIEWPORTS = [(1919, 1080), (1440, 900), (768, 1024), (390, 844), (320, 568)]

def measure(page):
    return page.evaluate("""() => {
      const q = s => document.querySelector(s);
      const box = el => { if (!el) return null; const r = el.getBoundingClientRect();
        return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; };
      const hero = q('.hero'), inner = q('.hero-inner'), photo = q('.hero-photo'),
            img = q('.hero-photo img'), h1 = q('.hero h1'), cta = q('.hero-cta'),
            btn = q('.hero .btn-call'), badge = q('.hero-badge');
      const cs = getComputedStyle(inner);
      return {
        hero: box(hero), inner: box(inner), photo: box(photo), img: box(img),
        h1: box(h1), cta: box(cta), btn: box(btn), badge: box(badge),
        gridCols: cs.gridTemplateColumns, gap: cs.columnGap,
        imgNatural: img ? {w: img.naturalWidth, h: img.naturalHeight} : null,
        viewportH: window.innerHeight,
        heroShare: img && hero ? +(img.getBoundingClientRect().width / hero.getBoundingClientRect().width).toFixed(3) : null,
        btnBelowFold: btn ? btn.getBoundingClientRect().bottom > window.innerHeight : null,
        imgBelowFold: img ? img.getBoundingClientRect().bottom > window.innerHeight : null,
      };
    }""")

def main():
    outdir, tag = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for path, slug in PAGES:
            for w, h in VIEWPORTS:
                page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                page.goto(BASE + path, wait_until="networkidle")
                page.wait_for_timeout(400)
                m = measure(page)
                key = f"{slug}@{w}"
                results[key] = m
                page.screenshot(path=os.path.join(outdir, f"{tag}-{slug}-{w}.png"))
                page.close()
        browser.close()
    with open(os.path.join(outdir, f"{tag}-measurements.json"), "w") as f:
        json.dump(results, f, indent=2)
    for k, v in results.items():
        print(f"{k}: hero={v['hero']} img={v['img']} photo={v['photo']} h1={v['h1']} btn={v['btn']} "
              f"cols='{v['gridCols']}' share={v['heroShare']} btnBelowFold={v['btnBelowFold']} imgBelowFold={v['imgBelowFold']}")

if __name__ == "__main__":
    main()
