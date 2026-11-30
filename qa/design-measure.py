#!/usr/bin/env python3
"""Measure footer columns + body figures at 1919/1440/390/320.

Usage: python3 qa/design-measure.py <outdir> <tag>
Serves from the :8901 preview (dist/ as built)."""
import json, sys, os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8901"
PAGES = [("/", "home"), ("/water-removal/", "water-removal"), ("/bonita-springs/", "bonita-springs")]
VIEWPORTS = [(1919, 1080), (1440, 900), (768, 1024), (390, 844), (320, 568)]

FOOTER_JS = """() => {
  const box = el => { if (!el) return null; const r = el.getBoundingClientRect();
    return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; };
  const q = s => document.querySelector(s);
  const cols = [...document.querySelectorAll('.footer-inner > div')].map((c, i) => ({
    i, cls: c.className || '', box: box(c),
    h3s: [...c.querySelectorAll('h3')].map(h => ({text: h.textContent.trim().slice(0,30), box: box(h)})),
    links: c.querySelectorAll('a').length,
  }));
  const svc = document.querySelector('.footer-inner > div:nth-child(2) ul');
  let svcCols = null;
  if (svc) {
    const lis = [...svc.querySelectorAll('li')].map(li => { const r = li.getBoundingClientRect(); return {x: Math.round(r.x), y: Math.round(r.y)}; });
    const xs = [...new Set(lis.map(l => l.x))].sort((a,b)=>a-b);
    svcCols = {ulBox: box(svc), distinctX: xs, perCol: xs.map(x => lis.filter(l => l.x === x).length),
               colCount: getComputedStyle(svc).columnCount};
  }
  return {
    footer: box(q('.site-footer')), inner: box(q('.footer-inner')),
    bottom: box(q('.footer-bottom')), cols, svcCols,
    scrollH: document.documentElement.scrollHeight,
  };
}"""

FIGURES_JS = """() => {
  const box = el => { const r = el.getBoundingClientRect();
    return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; };
  return [...document.querySelectorAll('main .figure')].map(f => {
    const img = f.querySelector('img');
    return {cls: f.className, box: box(f), imgBox: img ? box(img) : null,
            imgSrc: img ? img.getAttribute('src').split('/').pop() : null,
            natural: img ? {w: img.naturalWidth, h: img.naturalHeight} : null,
            inSide: !!f.closest('.figure--side')};
  });
}"""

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
                foot = page.evaluate(FOOTER_JS)
                figs = page.evaluate(FIGURES_JS)
                key = f"{slug}@{w}"
                results[key] = {"footer": foot, "figures": figs}
                # footer viewport shot
                page.evaluate("document.querySelector('.site-footer').scrollIntoView()")
                page.wait_for_timeout(300)
                page.screenshot(path=os.path.join(outdir, f"{tag}-footer-{slug}-{w}.png"))
                page.close()
        # full-page 1440 shots for body-figure context (home + water-removal)
        for path, slug in [("/", "home"), ("/water-removal/", "water-removal")]:
            page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
            page.goto(BASE + path, wait_until="networkidle")
            page.wait_for_timeout(400)
            page.screenshot(path=os.path.join(outdir, f"{tag}-full-{slug}-1440.png"), full_page=True)
            page.close()
        browser.close()
    with open(os.path.join(outdir, f"{tag}-measurements.json"), "w") as f:
        json.dump(results, f, indent=2)
    for k, v in results.items():
        ftr = v["footer"]
        print(f"{k}: footerH={ftr['footer']['h']} innerH={ftr['inner']['h']} svcCols={ftr['svcCols']}")
        for c in ftr["cols"]:
            print(f"   col{c['i']} ({c['cls'] or 'plain'}): {c['box']} links={c['links']} h3s={[(h['text'], h['box']['y']) for h in c['h3s']]}")
        for fig in v["figures"]:
            print(f"   fig {fig['cls']} src={fig['imgSrc']} box={fig['box']} img={fig['imgBox']} natural={fig['natural']} inSide={fig['inSide']}")

if __name__ == "__main__":
    main()
