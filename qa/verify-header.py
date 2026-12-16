#!/usr/bin/env python3
"""Header verifier: Services menu 10 + Resources menu 2 (consolidation + /cost/→/insurance/ merge 2026-12-15).
Owner-confirmed 2026-11-30 ~05:00 PKT (his tap "Haan, yehi 10 rakh lo").
Run: python3 qa/verify-header.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.

Gates: desktop header Services == 10 exact links in order; Resources == 2 exact
links in order; "Areas" is a PLAIN top-level link to /areas/ (owner order H,
2026-11-30 ~13:01 PKT — NO Areas dropdown, no area list inside the menu);
top-level order Services / Areas / About / Resources / Contact; mobile menu same
counts (Services 10, Resources 2, Company 3) with "Areas" as a single link inside
its h3, no area list; mobile header Call button beside the hamburger (owner
order F, 2026-11-30 ~12:56 PKT — small, number embedded); mobile Resources label
is a <p class="menu-label">, NOT an h3 (an extra h3 would change the chrome H3
count on every page); footer Services == 12, Areas == 7, Company == 5; footer
block byte-identical to the consolidation footer (sha256 below, captured
2026-12-15); the 2 services out of the header menu appear
NOWHERE in header/mobile nav but DO appear in the footer; H3 totals unchanged
(homepage 16, legal pages 8 chrome-only); header phone pill + brand unchanged.
"""
import hashlib, re, sys

ROOT = __file__.rsplit('/qa/', 1)[0]
failures = []

def check(name, ok, detail=''):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        failures.append(name)

# Expected lists (href, label) — labels verbatim from Layout.astro.
HEADER_SERVICES = [
    ('/water-removal/', 'Emergency water removal'),
    ('/drying/', 'Water mitigation &amp; structural drying'),
    ('/sewage-cleanup/', 'Sewage backup cleanup'),
    ('/burst-pipe/', 'Burst pipe &amp; water heater cleanup'),  # label updated 2026-12-15 with burst-pipe paste
    ('/flood-cleanup/', 'Flood and storm cleanup'),
    ('/slab-leak/', 'Slab leak water damage'),
    ('/ac-leak/', 'AC leak water damage'),
    ('/ceiling-leak/', 'Ceiling leak water damage'),
    ('/condo-leak/', 'Condo water damage'),
    ('/mobile-home/', 'Mobile home water damage'),
]
AREAS = [
    ('/cape-coral/', 'Cape Coral'),
    ('/lehigh-acres/', 'Lehigh Acres'),
    ('/north-fort-myers/', 'North Fort Myers'),
    ('/fort-myers-beach/', 'Fort Myers Beach'),
    ('/estero/', 'Estero'),
    ('/bonita-springs/', 'Bonita Springs'),
    ('/areas/', 'All Service Areas'),
]
RESOURCES = [
    ('/insurance/', 'Insurance Claims'),
    ('/first-hour-checklist/', 'First-Hour Checklist'),
]
MOBILE_COMPANY = [
    ('/about/', 'About'),
    ('/contact/', 'Contact'),
    ('/#faq', 'FAQ'),
]
# The 2 kept services out of the header menu only (footer keeps all 12).
# Consolidation 2026-12-15: condo-leak + mobile-home took the freed header
# slots; appliance/water-heater/cast-iron/floors/cabinets pages merged away.
DROPPED = [
    '/vacant-home/', '/commercial/',
]
# Footer block sha256 captured from dist/index.html AFTER the 2026-12-15
# consolidation Layout edit (owner order), then deliberately updated the
# same day for the burst-pipe paste label change ("Burst pipe & water
# heater leaks" -> "Burst pipe & water heater cleanup"; reverting only
# that label restores the consolidation hash ee322c80... exactly), and
# again the same day for the drying paste menu label ("Drying and
# dehumidification" -> "Water mitigation & structural drying"; reverting
# only that label restores the previous hash f9a0cbf1... exactly). The
# footer must be byte-identical — any future footer change must update
# this hash deliberately, with an owner order behind it.
FOOTER_SHA256 = '4178122f143ca471a0f9eaa6927a34f599613c59c0aaf4ec2bec3a909f7c87b8'  # Photo credits link CUT 2026-12-17 owner order, hash recaptured deliberately
# removed 2026-12-15 (/cost/ merged into /insurance/, owner order) — hash
# recaptured deliberately from the rebuilt footer.

def links_in(ul_html):
    return re.findall(r'<li><a href="([^"]+)">([^<]+)</a></li>', ul_html)

def section_links(block, marker, ul_index=0):
    """Links of the ul_index-th <ul> after marker inside block."""
    i = block.find(marker)
    if i < 0:
        return None
    rest = block[i:]
    uls = re.findall(r'<ul[^>]*>(.*?)</ul>', rest, re.S)
    if ul_index >= len(uls):
        return None
    return links_in(uls[ul_index])

PAGES = {
    'home': f'{ROOT}/dist/index.html',
    'cape-coral': f'{ROOT}/dist/cape-coral/index.html',
    'contact': f'{ROOT}/dist/contact/index.html',
    'privacy-policy': f'{ROOT}/dist/privacy-policy/index.html',
}
raws = {k: open(v, encoding='utf-8').read() for k, v in PAGES.items()}
raw = raws['home']

# ---------- desktop header ----------
nav = re.search(r'<nav class="main-nav"[^>]*>(.*?)</nav>', raw, re.S)
check('desktop main-nav present', nav is not None)
nav = nav.group(1) if nav else ''
drops = re.findall(r'<ul class="nav-drop">(.*?)</ul>', nav, re.S)
check('desktop has exactly 2 dropdowns (Services/Resources — Areas is a plain link now)', len(drops) == 2, f'found {len(drops)}')
if len(drops) == 2:
    check('desktop Services dropdown == 10 exact links in order', links_in(drops[0]) == HEADER_SERVICES, f'found {links_in(drops[0])}')
    check('desktop Resources dropdown == 2 exact links in order', links_in(drops[1]) == RESOURCES, f'found {links_in(drops[1])}')
buttons = re.findall(r'<button class="nav-top"[^>]*>([^<]+)', nav)
check('desktop dropdown buttons in order Services/Resources', [b.strip() for b in buttons] == ['Services', 'Resources'], f'found {buttons}')
check('desktop Areas is a plain link to /areas/ (NOT a dropdown, no area list)',
      '<li><a href="/areas/">Areas</a></li>' in nav and '>Areas <span' not in nav, 'Areas button/dropdown still present')
# Strip the dropdown <ul>s first: plain top-level <li>s are Areas + About + Contact.
nav_nodrop = re.sub(r'<ul class="nav-drop">.*?</ul>', '', nav, flags=re.S)
plain = re.findall(r'<li><a href="([^"]+)">([^<]+)</a></li>', nav_nodrop)
check('desktop plain top-level links == Areas/About/Contact in order', plain == [('/areas/', 'Areas'), ('/about/', 'About'), ('/contact/', 'Contact')], f'found {plain}')
# Top-level order: Services btn, Areas link, About link, Resources btn, Contact link.
order = re.findall(r'(?:<button class="nav-top"[^>]*>([^<]+)|<li><a href="/(areas|about|contact)/">)', nav)
order_names = [a.strip() or b for a, b in order]
check('desktop top-level order Services/Areas/About/Resources/Contact', order_names == ['Services', 'areas', 'about', 'Resources', 'contact'], f'found {order_names}')
check('desktop Cost/Insurance/How-It-Works are NOT plain top-level links',
      not re.search(r'<li><a href="/(cost|insurance|how-it-works)/">', nav_nodrop))
check('desktop header phone pill present', 'class="btn-call btn-call--sm header-call" href="tel:+12393563708"' in raw)
# Mobile header Call button (owner order F): small, beside the hamburger at
# <=1199px, number embedded, tel link. Distinct class from the desktop pill.
check('mobile header Call button present (small, number embedded, tel link)',
      'class="btn-call btn-call--sm header-call--mobile" href="tel:+12393563708">239-356-3708</a>' in raw)
check('desktop brand link present', '<a class="brand" href="/" aria-label="Fort Myers Water Damage Restoration Pros, home">' in raw)

# ---------- mobile menu ----------
mob = re.search(r'<nav class="mobile-menu"[^>]*>(.*?)</nav>', raw, re.S)
check('mobile menu present', mob is not None)
mob = mob.group(1) if mob else ''
check('mobile menu has exactly 3 h3 labels (Services/Areas/Company)', len(re.findall(r'<h3[ >]', mob)) == 3, f"found {len(re.findall(r'<h3[ >]', mob))}")
check('mobile menu has NO h3 Resources label', '<h3>Resources</h3>' not in mob)
check('mobile menu Resources label is <p class="menu-label">', mob.count('<p class="menu-label">Resources</p>') == 1, f"found {mob.count('<p class=\"menu-label\">Resources</p>')}")
m_services = section_links(mob, '<h3>Services</h3>')
m_resources = section_links(mob, '<p class="menu-label">Resources</p>')
m_company = section_links(mob, '<h3>Company</h3>')
check('mobile Services == 10 exact links in order', m_services == HEADER_SERVICES, f'found {m_services}')
# Mobile "Areas" (owner order H): the word itself is ONE link to /areas/ inside
# its h3 — NO list of areas under it (the areas are not written inside the menu).
check('mobile Areas is a single link to /areas/ inside its h3', '<h3><a href="/areas/">Areas</a></h3>' in mob)
_mobi = mob.find('<h3><a href="/areas/">Areas</a></h3>')
_mres = mob.find('<p class="menu-label">Resources</p>')
check('mobile Areas has NO <ul> list under it (areas not written inside the menu)',
      _mobi >= 0 and _mres > _mobi and '<ul' not in mob[_mobi:_mres])
check('mobile Resources == 2 exact links in order', m_resources == RESOURCES, f'found {m_resources}')
check('mobile Company == About/Contact/FAQ only (no Resources duplicates)', m_company == MOBILE_COMPANY, f'found {m_company}')

# ---------- dropped services: out of header/nav, in footer ----------
nav_all = nav + mob
for href in DROPPED:
    check(f'dropped {href} NOT in desktop/mobile nav', f'href="{href}"' not in nav_all)
# Header Areas menu (owner order H): the 6 area pages appear in the FOOTER only —
# no area link inside the desktop/mobile header menus except the single "Areas"
# link to /areas/ itself.
AREA_HREFS = ['/cape-coral/', '/lehigh-acres/', '/north-fort-myers/', '/fort-myers-beach/', '/estero/', '/bonita-springs/']
for href in AREA_HREFS:
    check(f'area {href} NOT in desktop/mobile nav (Areas is a single /areas/ link)', f'href="{href}"' not in nav_all)

# ---------- footer (unchanged) ----------
for name, r in raws.items():
    foot = re.search(r'<footer class="site-footer">.*?</footer>', r, re.S)
    check(f'footer present on {name}', foot is not None)
    if foot:
        f = foot.group(0)
        h = hashlib.sha256(f.encode()).hexdigest()
        check(f'footer byte-identical on {name} (consolidation sha256)', h == FOOTER_SHA256, f'found {h[:16]}...')
        f_services = section_links(f, '<h3>Services</h3>')
        f_company = section_links(f, '<h3>Company</h3>')
        f_areas = section_links(f, 'Areas We Serve</h3>')  # h3 carries style="margin-top:28px;"
        check(f'footer Services == 12 on {name}', f_services is not None and len(f_services) == 12, f'found {len(f_services) if f_services else 0}')
        check(f'footer Company == 5 on {name}', f_company is not None and len(f_company) == 5, f'found {len(f_company) if f_company else 0}')
        check(f'footer Areas == 7 on {name}', f_areas == AREAS, f'found {f_areas}')
        for href in DROPPED:
            check(f'dropped {href} still in footer on {name}', f'href="{href}"' in f)
    check(f'footer address exactly once on {name}', r.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1, f"found {r.count('3560 Work Dr, Fort Myers, FL 33916, USA')}")
    check(f'footer phone present on {name}', '239-356-3708' in r)

# ---------- heading counts unchanged (no new h3 anywhere) ----------
check('homepage H3 total == 16 (new homepage paste 2026-12-15)', len(re.findall(r'<h3[ >]', raws['home'])) == 16, f"found {len(re.findall(r'<h3[ >]', raws['home']))}")
for slug in ['privacy-policy']:
    check(f'{slug} H3 total == 8 chrome-only (unchanged)', len(re.findall(r'<h3[ >]', raws[slug])) == 8, f"found {len(re.findall(r'<h3[ >]', raws[slug]))}")

print()
print(f'FAILURES: {", ".join(failures) if failures else "none"}')
sys.exit(1 if failures else 0)
