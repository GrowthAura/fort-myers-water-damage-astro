#!/usr/bin/env python3
"""First-hour Playwright probe: overflow, tap targets, mobile menu, screenshots.
Serves dist/ on :8923 (own server, killed after). Run from ~/workspace/fort-myers-astro.
"""
import json, sys
from playwright.sync_api import sync_playwright

BASE = 'http://127.0.0.1:8923/first-hour-checklist/'
OUT = 'qa/first-hour-checklist-shots'
results = {}

with sync_playwright() as pw:
    b = pw.chromium.launch()
    # --- desktop 1440 ---
    pg = b.new_page(viewport={'width': 1440, 'height': 900})
    pg.goto(BASE, wait_until='networkidle')
    pg.wait_for_timeout(800)
    m = pg.evaluate("""() => {
      const wide = [];
      document.querySelectorAll('*').forEach(el => {
        const r = el.getBoundingClientRect();
        if (r.width > 1440.5) wide.push(el.tagName + '.' + (el.className.baseVal !== undefined ? '' : String(el.className).split(' ')[0]) + ' w=' + Math.round(r.width));
      });
      const h1 = document.querySelector('h1').getBoundingClientRect();
      return {scrollW: document.documentElement.scrollWidth, vw: window.innerWidth,
              wide: wide.slice(0, 10), h1: [Math.round(h1.width), Math.round(h1.height)],
              title: document.title};
    }""")
    results['1440'] = m
    print('1440:', m)
    pg.screenshot(path=f'{OUT}/wr-1440-full.png', full_page=True)
    pg.screenshot(path=f'{OUT}/wr-1440-top.png')
    # tap targets
    t = pg.evaluate("""() => {
      const out = {};
      for (const [name, sel] of [['headerCall', '.header-call'], ['heroCall', '.hero .btn-call'], ['closingCall', '.closing .btn-call'], ['floatCall', '.float-call']]) {
        const el = document.querySelector(sel);
        if (!el) { out[name] = null; continue; }
        const r = el.getBoundingClientRect();
        out[name] = [Math.round(r.width), Math.round(r.height)];
      }
      return out;
    }""")
    results['tap_targets'] = t
    print('tap targets:', t)
    pg.close()
    # --- mobile 390 ---
    pg = b.new_page(viewport={'width': 390, 'height': 844})
    pg.goto(BASE, wait_until='networkidle')
    pg.wait_for_timeout(800)
    m = pg.evaluate("""() => {
      const wide = [];
      document.querySelectorAll('main *').forEach(el => {
        const r = el.getBoundingClientRect();
        if (r.width > 390.5) wide.push(el.tagName + ' w=' + Math.round(r.width));
      });
      return {scrollW: document.documentElement.scrollWidth, vw: window.innerWidth, wide: wide.slice(0, 10)};
    }""")
    results['390'] = m
    print('390:', m)
    pg.screenshot(path=f'{OUT}/wr-390-top.png')
    # mobile menu opens?
    pg.click('#menu-toggle')
    pg.wait_for_timeout(600)
    menu_open = pg.evaluate("() => document.getElementById('mobile-menu').classList.contains('open')")
    results['menu_opens_390'] = menu_open
    print('menu opens:', menu_open)
    pg.screenshot(path=f'{OUT}/wr-390-menu.png')
    pg.close()
    # --- mobile 320 ---
    pg = b.new_page(viewport={'width': 320, 'height': 700})
    pg.goto(BASE, wait_until='networkidle')
    pg.wait_for_timeout(800)
    m = pg.evaluate("""() => {
      const tables = [...document.querySelectorAll('.table-wrap table')].map(t => Math.round(t.getBoundingClientRect().width));
      return {scrollW: document.documentElement.scrollWidth, vw: window.innerWidth, tableWidths: tables};
    }""")
    results['320'] = m
    print('320:', m)
    pg.screenshot(path=f'{OUT}/wr-320-top.png')
    pg.close()
    b.close()

json.dump(results, open(f'{OUT}/probe.json', 'w'), indent=2)
print('probe.json written')
