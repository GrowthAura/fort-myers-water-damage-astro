#!/usr/bin/env python3
"""Visual QA pass: screenshot every built page at 1440 and 390, measure
typography / overflow / menu position, slice full pages for eyeballing.
Serves dist/ itself on a throwaway port. Output: qa/final-shots/
"""
import json
import os
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import sync_playwright

ROOT = __file__.rsplit('/qa/', 1)[0]
OUT = f'{ROOT}/qa/final-shots'
os.makedirs(OUT, exist_ok=True)
PAGES = ['/', '/leak-water-damage-fort-myers/', '/water-removal-drying-fort-myers/',
         '/sewage-cleanup-fort-myers/', '/mold-remediation-fort-myers/',
         '/flood-storm-damage-fort-myers/', '/water-damage-cost-insurance-fort-myers/',
         '/service-areas/', '/about/', '/contact/', '/water-damage-emergency-guide/',
         '/privacy-policy/', '/terms/', '/disclaimer/']

handler = partial(SimpleHTTPRequestHandler, directory=f'{ROOT}/dist')
server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()

MEASURE = """() => {
  const cs = (el) => el ? getComputedStyle(el).fontSize : null;
  const h1 = document.querySelector('h1');
  const h2 = document.querySelector('main h2');
  const toggle = document.getElementById('menu-toggle');
  const tb = toggle ? toggle.getBoundingClientRect() : null;
  const call = document.querySelector('.header-call--mobile');
  const cb = call ? call.getBoundingClientRect() : null;
  const imgs = [...document.images].map(i => ({
    src: i.getAttribute('src'), ok: i.complete && i.naturalWidth > 0,
    w: Math.round(i.getBoundingClientRect().width),
    h: Math.round(i.getBoundingClientRect().height)}));
  // any element poking past the right edge (scrollWidth alone can lie
  // when an overflow:hidden ancestor clips)
  let maxRight = 0, worst = '';
  document.querySelectorAll('main *, header *, footer *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (r.width && r.right > maxRight) { maxRight = r.right; worst = el.tagName + '.' + el.className; }
  });
  return {
    h1: cs(h1), h2: cs(h2), body: cs(document.body),
    h1Lines: h1 ? Math.round(h1.getBoundingClientRect().height /
             parseFloat(getComputedStyle(h1).lineHeight)) : null,
    scrollW: document.documentElement.scrollWidth, innerW: innerWidth,
    maxRight: Math.round(maxRight), worst,
    toggle: tb && {left: Math.round(tb.left), right: Math.round(tb.right),
                   visible: tb.width > 0 && getComputedStyle(toggle).display !== 'none'},
    mobileCall: cb && {left: Math.round(cb.left), right: Math.round(cb.right),
                       visible: cb.width > 0 && getComputedStyle(call).display !== 'none'},
    headerH: Math.round(document.querySelector('.site-header').getBoundingClientRect().height),
    imgs,
  };
}"""

report = {}
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/home/hatch/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome')
    for width, label in [(1440, 'desktop'), (390, 'mobile')]:
        page = browser.new_page(viewport={'width': width, 'height': 1000})
        for path in PAGES:
            slug = path.strip('/').replace('/', '-') or 'home'
            page.goto(f'http://127.0.0.1:{port}{path}', wait_until='networkidle')
            page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
            page.wait_for_timeout(350)
            page.evaluate('window.scrollTo(0, 0)')
            page.wait_for_timeout(150)
            report[f'{label} {path}'] = page.evaluate(MEASURE)
            page.screenshot(path=f'{OUT}/{slug}-{label}-full.png', full_page=True)
            page.screenshot(path=f'{OUT}/{slug}-{label}-top.png')
        page.close()
    # mobile menu open state on the homepage
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto(f'http://127.0.0.1:{port}/', wait_until='networkidle')
    page.click('#menu-toggle')
    page.wait_for_timeout(300)
    page.screenshot(path=f'{OUT}/home-mobile-menu-open.png')
    report['menu open links'] = page.evaluate(
        "[...document.querySelectorAll('#mobile-menu a')].map(a => a.getAttribute('href'))")
    browser.close()

with open(f'{OUT}/measure.json', 'w') as f:
    json.dump(report, f, indent=1)

for key, m in report.items():
    if not isinstance(m, dict):
        print(key, m)
        continue
    bad_imgs = [i for i in m['imgs'] if not i['ok']]
    print(f"{key:55s} h1={m['h1']}({m['h1Lines']}L) h2={m['h2']} body={m['body']} "
          f"scrollW={m['scrollW']}/{m['innerW']} maxRight={m['maxRight']} "
          f"headerH={m['headerH']} imgs={len(m['imgs'])} bad={len(bad_imgs)} "
          f"toggle={m['toggle']} mcall={m['mobileCall']}")
    if bad_imgs:
        print('   BAD IMGS', bad_imgs)
print('shots in', OUT)
