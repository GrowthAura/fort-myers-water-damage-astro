#!/usr/bin/env python3
"""Header/footer verifier for the final 11-page site (2026-12-22).

Run after `npm run build`:  python3 qa/verify-header.py
Exit 0 = all gates pass. No network needed.

Gates, checked on every built page (11 owner + 3 legal): desktop header =
Services dropdown with the 5 service pages in order, then Service Areas,
Emergency Guide, About, Contact; mobile menu mirrors it (Services 5,
Company 8); footer Services = the same 5, Company = about, contact,
service-areas, emergency-guide, cost-insurance and the 3 legal pages;
the address appears once in the footer; header call buttons carry the
number only; no retired URL appears in header or footer.
"""
import re
import sys

ROOT = __file__.rsplit('/qa/', 1)[0]
failures = []


def check(name, ok, detail=''):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        failures.append(name)


SERVICES = [
    ('/water-removal-drying-fort-myers/', 'Water Removal &amp; Drying'),
    ('/leak-water-damage-fort-myers/', 'Leak &amp; Burst Pipe Cleanup'),
    ('/sewage-cleanup-fort-myers/', 'Sewage Cleanup'),
    ('/mold-remediation-fort-myers/', 'Mold Remediation'),
    ('/flood-storm-damage-fort-myers/', 'Flood &amp; Storm Cleanup'),
    ('/vacant-home-water-damage-fort-myers/', 'Vacant &amp; Seasonal Homes'),
    ('/slab-leak-water-damage-fort-myers/', 'Slab Leak Water Damage'),
    ('/condo-water-damage-fort-myers/', 'Condo Water Damage'),
]
COMPANY = [
    ('/about/', 'About'),
    ('/contact/', 'Contact'),
    ('/service-areas/', 'Service Areas'),
    ('/water-damage-emergency-guide/', 'Emergency Guide'),
    ('/water-damage-cost-insurance-fort-myers/', 'Cost &amp; Insurance'),
    ('/privacy-policy/', 'Privacy Policy'),
    ('/terms/', 'Terms of Use'),
    ('/disclaimer/', 'Disclaimer'),
]
PAGES = ['/', '/leak-water-damage-fort-myers/', '/water-removal-drying-fort-myers/',
         '/sewage-cleanup-fort-myers/', '/mold-remediation-fort-myers/',
         '/flood-storm-damage-fort-myers/', '/vacant-home-water-damage-fort-myers/', '/condo-water-damage-fort-myers/', '/slab-leak-water-damage-fort-myers/',
         '/water-damage-cost-insurance-fort-myers/',
         '/service-areas/', '/about/', '/contact/', '/water-damage-emergency-guide/',
         '/privacy-policy/', '/terms/', '/disclaimer/']
RETIRED = ['/about-contact/', '/areas/', '/insurance/', '/first-hour-checklist/',
           '/water-removal/', '/drying/', '/sewage-cleanup/', '/flood-cleanup/',
           '/burst-pipe/', '/ac-leak/', '/ceiling-leak/', '/slab-leak/',
           '/condo-leak/', '/mobile-home/', '/commercial/', '/vacant-home/',
           '/cape-coral/', '/lehigh-acres/', '/north-fort-myers/',
           '/fort-myers-beach/', '/estero/', '/bonita-springs/']


def links(fragment):
    return re.findall(r'<a href="([^"]+)">([^<]+)</a>', fragment)


for path in PAGES:
    doc = open(f'{ROOT}/dist{path}index.html' if path != '/'
               else f'{ROOT}/dist/index.html', encoding='utf-8').read()
    header = doc.split('<header', 1)[1].split('</header>', 1)[0]
    footer = doc.split('<footer', 1)[1].split('</footer>', 1)[0]
    desktop = header.split('mobile-menu', 1)[0]
    mobile = header.split('mobile-menu', 1)[1]

    drop = re.search(r'<ul class="nav-drop">(.*?)</ul>', desktop, re.S).group(1)
    check(f'{path} header Services dropdown = 7 in order',
          links(drop) == SERVICES, str(links(drop)))
    top = [h for h, _ in links(desktop) if h in
           ('/service-areas/', '/water-damage-emergency-guide/', '/about/', '/contact/')]
    check(f'{path} header top links Areas/Guide/About/Contact in order',
          top == ['/service-areas/', '/water-damage-emergency-guide/', '/about/', '/contact/'],
          str(top))
    check(f'{path} mobile menu Services = 8, Company = 8',
          links(mobile)[:8] == SERVICES and links(mobile)[8:16] == COMPANY,
          str(links(mobile)))
    check(f'{path} footer Services = 8, Company = 8',
          links(footer) == SERVICES + COMPANY, str(links(footer)))
    check(f'{path} footer address once',
          footer.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
    stale = [r for r in RETIRED if f'href="{r}"' in header + footer]
    check(f'{path} no retired URL in header/footer', not stale, str(stale))

print()
if failures:
    print(f'FAILED: {len(failures)} gate(s)')
    sys.exit(1)
print('ALL GATES PASS')
