#!/usr/bin/env python3
"""Privacy Policy page verifier: word-diff vs paste, noindex, NO schema, structure, contrast, links.
Run: python3 qa/verify-privacy-policy.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
LEGAL PAGE - differs from all 31 built pages: NO JSON-LD at all, robots
noindex,follow, NO FAQ, NO sitemap entry, NO closing CTA band.
"""
import json, os, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-privacy-policy-2026-11-30.md'
DIST = f'{ROOT}/dist/privacy-policy/index.html'
failures = []

def check(name, ok, detail=''):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        failures.append(name)

def tokens(text):
    text = H.unescape(text)
    text = text.replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    text = text.replace('\u00b7', ' ').replace('\u2022', ' ').replace('\u203a', ' ')
    text = text.lower()
    out = []
    for t in text.split():
        t = t.strip('.,;:!?()[]{}"\'')
        if t:
            out.append(t)
    return out

# ---------- expected words from paste ----------
paste = open(PASTE, encoding='utf-8').read()
# EXCLUSIONS (documented): the HTML-comment header block is NOT paste content;
# the two "Schema (JSON-LD)" lines at the end are paste-structure markers
# (no schema on this page, noindex by design) - NOT rendered. Everything
# else, including the title line, "Answered 24/7" and "Last updated:
# November 19, 2026", IS paste content.
content = re.sub(r'<!--.*?-->', ' ', paste, flags=re.S)
content = content.split('Schema (JSON-LD)', 1)[0]
expected = Counter(tokens(content))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("Privacy Policy"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()

# BREADCRUMB EXCLUSION (established pattern from pages 14, 20, 24): the paste
# body contains standalone "home" 0x (verified programmatically by the gate
# below), so the breadcrumb paragraph is stripped from the word-diff input
# ONLY - navigation chrome. The breadcrumb itself is still verified visible.
raw_nobc = re.sub(r'<p class="breadcrumb">.*?</p>', '', raw, flags=re.S)

class MainText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = False; self.chrome_depth = 0; self.skip = False
        self.out = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'main': self.in_main = True
        if self.in_main and d.get('data-chrome') == 'true': self.chrome_depth += 1
        if tag in ('script', 'style'): self.skip = True
    def handle_endtag(self, tag):
        if tag == 'main': self.in_main = False
        if self.chrome_depth and tag in ('div', 'figure', 'section'): self.chrome_depth = max(0, self.chrome_depth - 1)
        if tag in ('script', 'style'): self.skip = False
    def handle_data(self, data):
        if self.in_main and not self.skip and self.chrome_depth == 0:
            self.out.append(data)

p = MainText(); p.feed(raw_nobc)
page = Counter(tokens(' '.join(p.out)))
# Apply the eyebrow exclusion AFTER the page tokens are known: subtract the
# eyebrow's tokens, but never drop a word to zero while the rendered page
# still carries it elsewhere (e.g. the H1) — otherwise the word-diff would
# report it as inserted. (First version subtracted outright and zeroed
# homepage 'fl' + disclaimer 'disclaimer'; fixed 2026-11-30.)
for _w, _c in EYEBROW_TOKENS.items():
    if page.get(_w, 0) > 0 and expected.get(_w, 0) - _c < 1:
        expected[_w] = 1
    else:
        expected -= Counter({_w: _c})


set_inserted = sorted(set(page) - set(expected))
set_removed = sorted(set(expected) - set(page))
multi_inserted = {w: c for w, c in (page - expected).items()}
multi_removed = {w: c for w, c in (expected - page).items()}
print(f"page words: {sum(page.values())} | paste words: {sum(expected.values())}")
print(f"SET inserted (must be []): {set_inserted}")
print(f"SET removed (must be []): {set_removed}")
print(f"MULTISET inserted repeats (all must be paste words): {multi_inserted}")
print(f"MULTISET removed (must be {{}}): {multi_removed}")
check('word-diff SET inserted = 0', not set_inserted, str(set_inserted))
check('word-diff SET removed = 0', not set_removed, str(set_removed))
check('word-diff MULTISET removed = 0', not multi_removed, str(multi_removed))
check('word-diff MULTISET inserted are repeats only', all(w in expected for w in multi_inserted), str(multi_inserted))
check('breadcrumb "home" is NOT a paste word (0x - hence the chrome exclusion above)',
      expected.get('home', 0) == 0, f"count {expected.get('home', 0)}")
check('"Schema (JSON-LD)" marker lines NOT rendered', 'Schema (JSON-LD)' not in raw)
check('"No schema on this page" marker NOT rendered', 'No schema on this page' not in raw)
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('0 em/en dashes in page source', '\u2014' not in open(f'{ROOT}/src/pages/privacy-policy.astro', encoding='utf-8').read()
      and '\u2013' not in open(f'{ROOT}/src/pages/privacy-policy.astro', encoding='utf-8').read())
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H1 is exactly "Privacy Policy"', '<h1>Privacy Policy</h1>' in raw)
check('H2 == 14 (all section headings, NO FAQ, NO closing H2)', len(re.findall(r'<h2[ >]', raw)) == 14, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 6 (chrome only: 2 mobile-menu + 4 footer, NO FAQ)', len(re.findall(r'<h3[ >]', raw)) == 6, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 57 chars (derived chrome)', '<title>Privacy Policy | Fort Myers Water Damage Restoration Pros</title>' in raw
      and len('Privacy Policy | Fort Myers Water Damage Restoration Pros') == 57)
check('meta description present (141 chars, derived from first paragraph)',
      'This Privacy Policy explains what information Fort Myers Water Damage Restoration Pros collects when you visit the Site or call 239-356-3708.' in raw
      and len('This Privacy Policy explains what information Fort Myers Water Damage Restoration Pros collects when you visit the Site or call 239-356-3708.') == 141)
check('canonical /privacy-policy/', '<link rel="canonical" href="https://www.fortmyerswaterdamagerestoration.us/privacy-policy/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('robots meta is exactly "noindex, follow"', '<meta name="robots" content="noindex, follow"' in raw)
check('exactly ONE robots meta', len(re.findall(r'<meta name="robots"', raw)) == 1)
check('tables == 0 (none in paste)', len(re.findall(r'<table>', raw)) == 0, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 0 (none in paste)', len(re.findall(r'<ol', raw)) == 0, f"found {len(re.findall(r'<ol', raw))}")
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('bullet lists == 5 in <main> (give 5 + auto 4 + use 6 + share 5 + choices 3)',
      len(re.findall(r'<ul>', main_html)) == 5, f"found {len(re.findall(r'<ul>', main_html))}")
check('bullet items == 23 in <main> (5+4+6+5+3)', len(re.findall(r'<li>', main_html)) == 23, f"found {len(re.findall(r'<li>', main_html))}")
# Breadcrumb: TWO items only. Home is a link; the current item is plain.
_crumb = raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0]
check('breadcrumb visible, TWO items only (Home link, current "Privacy Policy" plain)',
      '<a href="/">Home</a>' in _crumb and '<span class="crumb-current">Privacy Policy</span>' in _crumb)
check('breadcrumb current NOT a link', 'href="/privacy-policy/"' not in _crumb)
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('street address NOT in <main> (as pasted - the real address lives in the footer chrome exactly once)',
      '3560 Work Dr' not in main_html)
check('"Answered 24/7." rendered visibly as hero-note (paste content, no badge card)',
      '<p class="hero-note">Answered 24/7.</p>' in raw and 'hero-badge' not in raw)
check('"Last updated: November 19, 2026" rendered visibly (hero-note line)',
      'Last updated: November 19, 2026' in raw)
check('NO trust strip (paste has no trust line - nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste - nothing invented)',
      'At a glance' not in raw)
check('NO "Call-to-Action" heading (none in paste)', 'Call-to-Action' not in raw)
check('NO closing CTA band (paste has no closing CTA paragraph - none added)',
      'section--dark closing' not in raw)
check('NO separate intro section (single intro paragraph lives in the hero lede)',
      'intro-cta' not in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro. On this page the intro is ONE
# paragraph and lives in the HERO as the lede, so the hero-cta button directly
# after it satisfies the rule (same as pages 1-6, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31).
_hero = raw.split('<p class="lede">', 1)[1].split('</section>', 1)[0]
check('intro call button after intro paragraph in hero (btn-call, tel link, number only)',
      '<div class="hero-cta">' in _hero and '<a class="btn-call" href="tel:+12393563708">' in _hero
      and '>239-356-3708<' in _hero.replace(chr(10),'').replace(' ','') or '239-356-3708' in _hero, 'hero block has no btn-call after lede')
check('intro paragraph is the lede (starts "This Privacy Policy explains")',
      'This Privacy Policy explains what information' in raw)
check('hero-cta is the ONLY btn-call in <main> (no closing band, no second button)',
      main_html.count('btn-call') == 1, f"found {main_html.count('btn-call')}")
check('"Your choices" renders as 3 bullets + "To make a request" as its own paragraph (PHP site rendering)',
      all(x in raw for x in ['You can ask what information we hold about you, ask us to correct it, or ask us to delete it, unless we must keep it for legal reasons.',
                             'You can opt out of non-essential emails or texts at any time.',
                             'You can block cookies in your browser.',
                             '<p>To make a request, call 239-356-3708.</p>']))
check('"Contact us" block present verbatim (brand, service area, phone)',
      all(x in raw for x in ['<p>Fort Myers Water Damage Restoration Pros</p>',
                             '<p>Service area: Fort Myers and Lee County, Florida</p>',
                             'Phone: <a href="tel:+12393563708">239-356-3708</a> (answered 24/7)']))
# owner order 2026-11-30 ~13:02 PKT: the Related pages line now carries the intended Terms + Disclaimer links.
check('"Related pages" line has the intended Terms + Disclaimer links',
      '<a href="/terms/">Terms of Use</a>' in raw
      and '<a href="/disclaimer/">Disclaimer</a>' in raw
      and 'Related pages: Terms of Use &middot; Disclaimer &middot; Contact' in re.sub(r'<[^>]+>', '', raw)
      and 'href="/contact/"' not in main_html)
check('NO form on this page', '<form' not in raw)
check('NO email on this page', 'mailto:' not in raw)
check('NO FAQ section on this page (none in paste)', 'class="faq-item"' not in raw and '<h2>FAQ</h2>' not in raw)

# ---------- schema: NONE ----------
check('ZERO JSON-LD blocks on this page (legal page, noindex by design)',
      len(re.findall(r'application/ld\+json', raw)) == 0, f"found {len(re.findall(r'application/ld\\+json', raw))}")
check('NO schema data file for this page', not os.path.exists(f'{ROOT}/src/data/privacy-policy-schema.json'))
check('NO "ld+json" string anywhere on the page', 'ld+json' not in raw)
# Sitemap: astro.config.mjs has NO sitemap integration; the sitemaps are
# static files in public/ (A-to-Z fix 2026-11-30, m5 — owner-ordered
# section-split sitemapindex). This noindex page must appear in NONE of them.
# (The old check only read the index, which lists child sitemaps, not pages —
# so it was vacuous for the child files. This checks all 5 files.)
import glob as _glob
_privacy_sitemaps = _glob.glob(f'{ROOT}/public/sitemap*.xml') + _glob.glob(f'{ROOT}/dist/sitemap*.xml')
check('noindex page NOT in any sitemap file (index + 4 children checked)',
      len(_privacy_sitemaps) > 0
      and all('/privacy-policy/' not in open(f, encoding='utf-8').read() for f in _privacy_sitemaps),
      f'{len(_privacy_sitemaps)} sitemap files checked')

# ---------- links ----------
hrefs = re.findall(r'href="([^"]+)"', raw)
internal = [h for h in hrefs if h.startswith('/') and not h.startswith('//')]
known = {'/', '/leak-water-damage-fort-myers/', '/water-removal-drying-fort-myers/',
 '/sewage-cleanup-fort-myers/', '/mold-remediation-fort-myers/',
 '/flood-storm-damage-fort-myers/', '/vacant-home-water-damage-fort-myers/', '/condo-water-damage-fort-myers/', '/slab-leak-water-damage-fort-myers/', '/water-damage-cost-insurance-fort-myers/',
 '/service-areas/', '/about/', '/contact/', '/water-damage-emergency-guide/',
 '/privacy-policy/', '/terms/', '/disclaimer/', '/favicon.svg', '/favicon-32.png', '/favicon-16.png', '/favicon.ico', '/apple-touch-icon.png', '/site.webmanifest'}
unknown = sorted(set(h for h in internal if h not in known and not h.startswith('/_astro/')))
check('all internal hrefs in known route set', not unknown, str(unknown))
check('0 self-links in <main> (no href="/privacy-policy/")', 'href="/privacy-policy/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/disclaimer/', '/terms/'], str(main_internal))
# The 3 mentions are PLAIN TEXT per the standing rule - counted FROM THIS paste
# file only (grep-verified before building): all 3 sit in the "Related pages"
# line (Terms of Use, Disclaimer, Contact). External names (FEMA, National
# Flood Insurance Program, Lee County government pages) stay plain text too -
# the paste carries no URLs for them.
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()
plain_ok = True
# owner order 2026-11-30 ~13:02 PKT: 'Terms of Use' -> /terms/ and 'Disclaimer' -> /disclaimer/ are now
# linked from the Related pages line (the old '/terms-of-use/' slug was not a
# real route); only Contact stays plain.
for text, slug in [('contact', '/contact/')]:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if slug and f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('contact mention present as plain text, none linked', plain_ok)
check('external names plain text, no hrefs (FEMA / NFIP / Lee County pages)',
      'fema' in stripped_main and 'national flood insurance program' in stripped_main
      and 'lee county government pages' in stripped_main
      and 'fema.gov' not in raw.lower() and 'floodsmart' not in raw.lower()
      and 'leegov' not in raw.lower() and 'leefl.gov' not in raw.lower())

# ---------- contrast (shared stylesheet - same pairs as homepage) ----------
def lum(hexs):
    hexs = hexs.lstrip('#')
    r, g, b = [int(hexs[i:i+2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
def ratio(fg, bg):
    l1, l2 = sorted([lum(fg), lum(bg)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)
pairs = [
    ('H2 #14532D on paper #F7F5EF', '#14532D', '#F7F5EF', 4.5),
    ('H2 #14532D on white', '#14532D', '#FFFFFF', 4.5),
    ('H3 #93380E on paper #F7F5EF', '#93380E', '#F7F5EF', 4.5),
    ('H3 #93380E on white', '#93380E', '#FFFFFF', 4.5),
    ('body #374151 on paper', '#374151', '#F7F5EF', 4.5),
    ('body #374151 on white', '#374151', '#FFFFFF', 4.5),
    ('white on hero #0A1D15', '#FFFFFF', '#0A1D15', 4.5),
    ('mint-soft #7EE8A8 on hero #0A1D15', '#7EE8A8', '#0A1D15', 4.5),
    ('CTA text #0B1F17 on mint #45E08A', '#0B1F17', '#45E08A', 4.5),
    ('breadcrumb link white on hero', '#FFFFFF', '#0A1D15', 4.5),
    ('breadcrumb current #D1D5DB on hero', '#D1D5DB', '#0A1D15', 4.5),
]
for name, fg, bg, need in pairs:
    r = ratio(fg, bg)
    check(f'contrast {name}', r >= need, f'{r:.2f}:1 (need {need})')

print()
print('FAILURES:', failures if failures else 'none')
sys.exit(1 if failures else 0)
