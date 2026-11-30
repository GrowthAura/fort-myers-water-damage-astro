#!/usr/bin/env python3
"""Probe for the live-review fixes round: breadcrumb line, 500px pills overlap,
cabinets hero white strip, footer height. Serves dist/ on :8931, screenshots to
qa/shots/live-fixes/. Kill the server by PID afterwards (see /tmp/probe8931.pid)."""
import json, os, subprocess, sys, time, signal
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
SHOTS = os.path.join(ROOT, "qa", "shots", "live-fixes")
os.makedirs(SHOTS, exist_ok=True)
PORT = 8931

srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT)],
                       cwd=DIST, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
with open("/tmp/probe8931.pid", "w") as f:
    f.write(str(srv.pid))
time.sleep(1.5)
BASE = f"http://127.0.0.1:{PORT}"

def shoot(page, name):
    page.screenshot(path=os.path.join(SHOTS, name))

with sync_playwright() as p:
    b = p.chromium.launch()
    # --- cabinets hero @1440: breadcrumb area + hero photo box ---
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(BASE + "/cabinets/", wait_until="networkidle")
    pg.wait_for_timeout(600)
    shoot(pg, "cabinets-hero-1440.png")
    pg.screenshot(path=os.path.join(SHOTS, "cabinets-hero-top-1440.png"),
                  clip={"x": 0, "y": 0, "width": 1440, "height": 560})
    info = pg.evaluate("""() => {
      const img = document.querySelector('.hero-photo img');
      const fig = document.querySelector('.hero-photo');
      const r = el => { const b = el.getBoundingClientRect();
        return {x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height)}; };
      return {img: r(img), fig: r(fig), natural: [img.naturalWidth, img.naturalHeight],
              imgRight: Math.round(img.getBoundingClientRect().right),
              figRight: Math.round(fig.getBoundingClientRect().right)};
    }""")
    print("CABINETS-HERO:", json.dumps(info))
    # --- footer height @1440 on home ---
    pg.goto(BASE + "/", wait_until="networkidle")
    pg.wait_for_timeout(600)
    fh = pg.evaluate("""() => {
      const f = document.querySelector('.site-footer');
      const b = f.getBoundingClientRect();
      const svc = document.querySelector('.footer-inner > div:nth-child(2) ul');
      const sb = svc.getBoundingClientRect();
      return {footerH: Math.round(b.height), servicesColH: Math.round(sb.height),
              servicesLinks: svc.querySelectorAll('a').length};
    }""")
    print("FOOTER-1440:", json.dumps(fh))
    pg.screenshot(path=os.path.join(SHOTS, "home-footer-1440.png"),
                  clip={"x": 0, "y": 0, "width": 1440, "height": 900})
    # scroll to footer and shoot it
    pg.evaluate("document.querySelector('.site-footer').scrollIntoView()")
    pg.wait_for_timeout(400)
    shoot(pg, "home-footer-1440-bottom.png")
    pg.close()
    # --- 500px pills overlap: home, scroll 0 and scrolled ---
    pg = b.new_page(viewport={"width": 500, "height": 800})
    pg.goto(BASE + "/", wait_until="networkidle")
    pg.wait_for_timeout(600)
    def pills():
        return pg.evaluate("""() => {
          const out = {floatCount: document.querySelectorAll('.float-call').length, boxes: []};
          document.querySelectorAll('.float-call, .hero-cta .btn-call, .intro-cta .btn-call, .mobile-menu .btn-call, .header-call').forEach(el => {
            const r = el.getBoundingClientRect();
            if (r.width > 0) out.boxes.push({cls: el.className, x: Math.round(r.x), y: Math.round(r.y),
              w: Math.round(r.width), h: Math.round(r.height),
              fixed: getComputedStyle(el).position});
          });
          return out;
        }""")
    print("PILLS-500-top:", json.dumps(pills()))
    shoot(pg, "home-500-top.png")
    pg.evaluate("window.scrollTo(0, 500)")
    pg.wait_for_timeout(400)
    print("PILLS-500-scrolled500:", json.dumps(pills()))
    shoot(pg, "home-500-scrolled.png")
    pg.evaluate("window.scrollTo(0, 1100)")
    pg.wait_for_timeout(400)
    print("PILLS-500-scrolled1100:", json.dumps(pills()))
    shoot(pg, "home-500-scrolled1100.png")
    # cabinets @390 hero
    pg2 = b.new_page(viewport={"width": 390, "height": 844})
    pg2.goto(BASE + "/cabinets/", wait_until="networkidle")
    pg2.wait_for_timeout(600)
    pg2.screenshot(path=os.path.join(SHOTS, "cabinets-hero-top-390.png"),
                   clip={"x": 0, "y": 0, "width": 390, "height": 700})
    pg2.close()
    b.close()
print("SHOTS in", SHOTS)
