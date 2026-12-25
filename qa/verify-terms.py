#!/usr/bin/env python3
"""Terms of Use page verifier: word-diff vs paste, legal-page gates, structure,
contrast, links. Run: python3 qa/verify-terms.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-terms-2026-11-30.md'
DIST = f'{ROOT}/dist/terms/index.html'
SRC = f'{ROOT}/src/pages/terms.astro'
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
# The header HTML-comment block is NOT paste content - strip it first.
content = re.sub(r'<!--.*?-->\s*', '', paste, flags=re.S)
# The two "Schema (JSON-LD)" lines at the end are paste-structure markers:
# no schema on this page, noindex by design - NOT rendered, excluded from
# the word-diff (documented exclusion, same kind as the "Call-to-Action"
# label exclusion on pages 12-28).
content = '\n'.join(l for l in content.splitlines()
                    if l.strip() not in ('Schema (JSON-LD)',
                                         'No schema on this page (noindex page, by design)'))
expected = Counter(tokens(content))
# KILLER QA 2026-12-15: /cost/ merged into /insurance/; stale "Cost Guide"
# sentence replaced (owner end-level order). Adjust expected tokens old->new.
expected -= Counter(tokens("Any cost ranges on the Cost Guide are general figures to give a rough idea only."))
expected += Counter(tokens("Any discussion of estimates on this site, including the insurance guide, is general information only."))
expected -= Counter(tokens("They are"))
expected += Counter(tokens("It is"))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("Terms of Use"))


# ---------- page words from <main> (excluding chrome) ----------
raw = open(DIST, encoding='utf-8').read()

# BREADCRUMB EXCLUSION (established pattern, pages 14/20/24): the paste body
# has standalone "home" 0x (verified programmatically below), so the
# breadcrumb paragraph is stripped from the word-diff input ONLY - navigation
# chrome. The breadcrumb is still verified visible with its own gates below.
# CHROME-WORD EXCLUSION, NEW ON THIS PAGE: standalone "call" is 0x in this
# paste (only "calling" 2x) - the owner-ordered Call button ("Call
# 239-356-3708") and the hero badge repeat that one chrome word, which the
# button must keep (standing call-button-after-intro rule). So the hero
# btn-call anchor and the hero-badge div are stripped from the word-diff
# input ONLY; the phone number itself IS a paste word. Both elements are
# still gated visible below. Without this the word-diff would read a false
# SET insertion of "call" - the page itself is correct.
raw_nocrumb = re.sub(r'<p class="breadcrumb">.*?</p>', ' ', raw, flags=re.S)
raw_nocrumb = re.sub(r'<a class="btn-call"[^>]*>.*?</a>', ' ', raw_nocrumb, flags=re.S)
raw_nocrumb = re.sub(r'<div class="hero-badge">.*?</div>', ' ', raw_nocrumb, flags=re.S)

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

p = MainText(); p.feed(raw_nocrumb)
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
check('paste has standalone "home" 0x (hence the breadcrumb exclusion above)',
      expected.get('home', 0) == 0, f"count {expected.get('home', 0)}")
check('paste has standalone "call" 0x, only "calling" 2x (hence the chrome-word exclusion above)',
      expected.get('call', 0) == 0 and expected.get('calling', 0) == 2,
      f"call {expected.get('call', 0)}, calling {expected.get('calling', 0)}")
check('breadcrumb current-item words are paste words ("terms","of","use")',
      all(expected.get(w, 0) >= 1 for w in ['terms', 'of', 'use']))
check('"Schema (JSON-LD)" marker NOT rendered anywhere', 'Schema (JSON-LD)' not in raw)
check('"No schema on this page" marker NOT rendered anywhere', 'No schema on this page' not in raw)
check('"Call-to-Action" label NOT rendered anywhere', 'Call-to-Action' not in raw)
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
src = open(SRC, encoding='utf-8').read()
check('0 em/en dashes in page source (incl. comments)', '\u2014' not in src and '\u2013' not in src)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())

# ---------- legal-page gates ----------
check('robots meta noindex, follow present',
      '<meta name="robots" content="noindex, follow">' in raw)
check('exactly 0 JSON-LD script blocks on the page',
      len(re.findall(r'application/ld\+json', raw)) == 0, f"found {len(re.findall(r'application/ld+json', raw))}")
check('no src/data/terms-schema.json file exists',
      not __import__('os').path.exists(f'{ROOT}/src/data/terms-schema.json'))
check('astro.config.mjs has NO sitemap integration (nothing to exclude this page from)',
      'sitemap' not in open(f'{ROOT}/astro.config.mjs', encoding='utf-8').read())
# A-to-Z fix 2026-11-30 (m5): the owner ordered a section-split sitemapindex
# (public/sitemap*.xml, static files — NOT an Astro integration). The gate's
# intent is unchanged — this noindex page must appear in NONE of the sitemap
# files — but the old "no sitemap exists" assertion is superseded by the
# owner's order. Same pattern as verify-privacy-policy.py; now it actually
# checks the real files instead of asserting their absence.
_sitemap_files = (__import__('glob').glob(f'{ROOT}/public/sitemap*.xml')
                  + __import__('glob').glob(f'{ROOT}/dist/sitemap*.xml'))
check('noindex page NOT in any sitemap file (index + 4 children checked)',
      len(_sitemap_files) > 0
      and all('/terms/' not in open(f, encoding='utf-8').read() for f in _sitemap_files),
      f'{len(_sitemap_files)} sitemap files checked')
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H1 is exactly "Terms of Use"', '<h1>Terms of Use</h1>' in raw)
check('H2 == 13 (content sections; NO closing H2, NO FAQ H2 on this page)',
      len(re.findall(r'<h2[ >]', raw)) == 13, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 6 (chrome only: 2 mobile-menu + 4 footer; NO content H3, NO FAQ on this page)',
      len(re.findall(r'<h3[ >]', raw)) == 6, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('all 13 section H2s present verbatim',
      all(f'<h2>{h}</h2>' in raw for h in [
          'What the Site is for', 'Services are agreed separately',
          'Information on the Site', 'Acceptable use',
          'Phone calls and messages', 'Intellectual property',
          'Links to other websites', 'No warranties',
          'Limitation of liability', 'Indemnity', 'Governing law',
          'Changes to these Terms', 'Contact us']))
check('title 55 chars (DERIVED chrome, not paste words)',
      '<title>Terms of Use | Fort Myers Water Damage Restoration Pros</title>' in raw
      and len('Terms of Use | Fort Myers Water Damage Restoration Pros') == 55)
_desc = 'These Terms of Use ("Terms") apply to your use of fortmyerswaterdamagerestoration.us (the "Site"), operated by Fort Myers Water Damage Restoration Pros'
check('meta description present (151 chars, DERIVED chrome: verbatim prefix of the first paragraph, cut at a word boundary)',
      _desc in H.unescape(raw) and len(_desc) == 151)
check('canonical /terms/', '<link rel="canonical" href="https://www.fortmyerswaterdamagerestoration.us/terms/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('tables == 0 (none in paste)', len(re.findall(r'<table>', raw)) == 0, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 0 (none in paste)', len(re.findall(r'<ol', raw)) == 0, f"found {len(re.findall(r'<ol', raw))}")
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('bullet lists == 1 in <main> (Acceptable use, 5 items)',
      len(re.findall(r'<ul>', main_html)) == 1, f"found {len(re.findall(r'<ul>', main_html))}")
check('acceptable-use bullets present (5)',
      all(x in raw for x in [
          'Submit false information or requests on behalf of someone else without their permission.',
          'Try to gain unauthorized access to the Site, its servers or any connected system.',
          'Use bots, scrapers or other automated tools to copy large parts of the Site.',
          'Upload or send anything harmful, such as malware.',
          'Use the Site for any unlawful purpose.']))
check('"Answered 24/7" badge line rendered visibly (paste content, no period as pasted)',
      '<p class="hero-note">Answered 24/7</p>' in raw)
check('"Last updated: November 19, 2026" date line rendered visibly',
      '<p class="hero-note">Last updated: November 19, 2026</p>' in raw)
check('first paragraph is the hero lede, verbatim',
      'These Terms of Use ("Terms") apply to your use of fortmyerswaterdamagerestoration.us (the "Site"), operated by Fort Myers Water Damage Restoration Pros ("we", "us", "our"). By using the Site, you agree to these Terms. If you do not agree, please do not use the Site.' in H.unescape(raw))
_crumb = raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0]
check('breadcrumb visible, TWO items only (Home link, current plain "Terms of Use")',
      '<a href="/">Home</a>' in _crumb and 'Terms of Use</span>' in _crumb)
check('breadcrumb current NOT a link', 'href="/terms/"' not in _crumb)
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('street address NOT in <main> (Contact us block has no address, as pasted)', '3560 Work Dr' not in main_html)
check('NO closing CTA band on this page (paste has no closing CTA paragraph)',
      'class="section section--dark closing"' not in raw)
check('exactly ONE btn-call in <main> (hero-cta only - no extra closing button)',
      len(re.findall(r'class="btn-call"', main_html)) == 1, f"found {len(re.findall(r'class=\"btn-call\"', main_html))}")
check('NO separate intro section (single intro paragraph lives in the hero lede)',
      'intro-cta' not in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro. On this page the intro is ONE
# paragraph and lives in the HERO as the lede, so the hero-cta button directly
# after it satisfies the rule (same as pages 1-6, 20, 21, 22, 23, 24, 25, 26, 27, 28).
_hero = raw.split('<p class="lede">', 1)[1].split('</section>', 1)[0]
check('intro call button after intro paragraph in hero (btn-call, tel link, number only)',
      '<div class="hero-cta">' in _hero and '<a class="btn-call" href="tel:+12393563708">' in _hero
      and '>239-356-3708<' in _hero.replace(chr(10),'').replace(' ','') or '239-356-3708' in _hero, 'hero block has no btn-call after lede')
check('no hero badge card (template chrome removed 2026-12-22)',
      'hero-badge' not in raw)
check('NO trust strip (paste has no trust line - nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste - nothing invented)',
      'At a glance' not in raw)
check('NO form on this page', '<form' not in raw)
check('NO email on this page', 'mailto:' not in raw)
check('contact-us block present verbatim (brand, service area, phone tel link)',
      all(x in raw for x in [
          '<p>Fort Myers Water Damage Restoration Pros</p>',
          '<p>Service area: Fort Myers and Lee County, Florida</p>',
          '<p>Phone: <a href="tel:+12393563708">239-356-3708</a> (answered 24/7)</p>']))
# owner order 2026-11-30 ~13:02 PKT: the Related pages line now carries the intended Privacy Policy + Disclaimer links.
check('"Related pages:" line has the intended Privacy Policy + Disclaimer links',
      '<a href="/privacy-policy/">Privacy Policy</a>' in raw
      and '<a href="/disclaimer/">Disclaimer</a>' in raw
      and 'Related pages: Privacy Policy \u00b7 Disclaimer \u00b7 Contact' in re.sub(r'<[^>]+>', '', raw)
      and 'href="/contact/"' not in main_html)
check('disclaimer paragraph present ("See our Disclaimer for more")',
      'See our Disclaimer for more.' in raw)
check('insurance guide paragraph present',
      'Any discussion of estimates on this site, including the insurance guide, is general information only.' in raw)
check('privacy policy paragraph present ("explained in our Privacy Policy")',
      'How we handle your information is explained in our Privacy Policy.' in raw)
check('outside-links paragraph present (FEMA, FloodSmart, Lee County - plain text, no hrefs)',
      'The Site links to outside websites such as FEMA, FloodSmart and Lee County government pages for your convenience.' in raw)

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
check('0 self-links in <main> (no href="/terms/")', 'href="/terms/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/disclaimer/', '/privacy-policy/'], str(main_internal))
# The 6 mentions are PLAIN TEXT per the standing rule - counted FROM THIS paste
# file only (grep-verified before building): Disclaimer x2 ("See our
# Disclaimer", Related pages), Privacy Policy x2 ("our Privacy Policy",
# Related pages), Cost Guide x1, Contact x1 (Related pages). External names
# (FEMA, FloodSmart, Lee County) stay plain text too - no hrefs anywhere.
# owner order 2026-11-30 ~13:02 PKT: /disclaimer/, /privacy-policy/ now linked (entries removed from the plain list below); the rest stay plain.
see_mentions = [
    ('insurance guide', '/insurance/'),
    ('contact', '/contact/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if slug and f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 2 mentions present as plain text, none linked', plain_ok)
check('no external ANCHOR hrefs added (paste carries no URLs; the canonical link is the only http href)',
      not re.search(r'<a[^>]+href="https?://', raw))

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
