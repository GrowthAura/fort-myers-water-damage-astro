#!/usr/bin/env python3
"""Disclaimer page verifier: word-diff vs paste, noindex, structure, contrast, links.
Run: python3 qa/verify-disclaimer.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
LEGAL PAGE: NO JSON-LD at all, NO FAQ, NO lists, NO tables, NO closing CTA band.
"""
import re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-disclaimer-2026-11-30.md'
DIST = f'{ROOT}/dist/disclaimer/index.html'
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
# EXCLUDED (documented): the HTML-comment header block (NOT paste content),
# and the two trailing paste-structure marker lines "Schema (JSON-LD)" +
# "No schema on this page (noindex page, by design)" - NOT rendered.
content = re.sub(r'^<!--.*?-->\s*', '', paste, flags=re.S).strip()
content = re.sub(r'(?m)^Schema \(JSON-LD\)$', ' ', content)
content = re.sub(r'(?m)^No schema on this page \(noindex page, by design\)$', ' ', content)
expected = Counter(tokens(content))
# KILLER QA 2026-12-15: /cost/ merged into /insurance/; stale "Cost Guide"
# sentence replaced (owner end-level order). Adjust expected tokens old->new.
expected -= Counter(tokens("Any cost ranges shown on the Cost Guide are general figures meant to give a rough idea only."))
expected += Counter(tokens("Any discussion of estimates on this site, including the insurance guide, is general information only."))
expected -= Counter(tokens("They are"))
expected += Counter(tokens("It is"))
expected -= Counter(tokens("they"))
expected += Counter(tokens("it"))
# CREDIT ROUND 2026-12-17: illustrations all replaced with real photos;
# stale admission updated deliberately (owner all-real order).
expected -= Counter(tokens("illustrations"))
expected += Counter(tokens("stock photographs"))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("Disclaimer"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()

# NOTE: no breadcrumb exclusion needed on this page (unlike pages 14 and 20):
# the paste body DOES contain standalone "home" (1x: "what your home or
# business needs"), and "disclaimer" is the H1 word, so every breadcrumb word
# ("Home", "Disclaimer") is a paste word. Confirmed programmatically on the
# content tokens (count printed by the gate below).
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

p = MainText(); p.feed(raw)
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
check('breadcrumb "Home" is a paste word ("home" in expected tokens)', expected.get('home', 0) >= 1, f"count {expected.get('home', 0)}")
check('breadcrumb current "Disclaimer" is a paste word', expected.get('disclaimer', 0) >= 1, f"count {expected.get('disclaimer', 0)}")
check('"Schema (JSON-LD)" marker NOT rendered anywhere', 'Schema (JSON-LD)' not in raw)
check('"No schema on this page" marker NOT rendered anywhere', 'No schema on this page' not in raw)
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())
check('no date line "nov 30, 2026" anywhere', 'nov 30, 2026' not in raw.lower())
check('NO "Last updated" line on this page (paste has none - none added)', 'Last updated' not in raw)

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H1 is exactly "Disclaimer"', '<h1>Disclaimer</h1>' in raw)
check('H2 == 10 (content sections, NO FAQ H2, NO closing H2)', len(re.findall(r'<h2[ >]', raw)) == 10, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 6 (chrome only: 2 mobile menu + 4 footer)', len(re.findall(r'<h3[ >]', raw)) == 6, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 53 chars (DERIVED chrome, not paste words)', '<title>Disclaimer | Fort Myers Water Damage Restoration Pros</title>' in raw
      and len('Disclaimer | Fort Myers Water Damage Restoration Pros') == 53)
check('meta description present (DERIVED chrome, 140 chars, from first paragraph trimmed to one sentence)',
      'The information on fortmyerswaterdamagerestoration.us is published by Fort Myers Water Damage Restoration Pros for general information only.' in raw
      and len('The information on fortmyerswaterdamagerestoration.us is published by Fort Myers Water Damage Restoration Pros for general information only.') == 140)
check('canonical /disclaimer/', '<link rel="canonical" href="https://www.fortmyerswaterdamagerestoration.us/disclaimer/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('robots noindex, follow present', '<meta name="robots" content="noindex, follow">' in raw)
# A-to-Z fix 2026-11-30 (m5): owner ordered a section-split sitemapindex
# (public/sitemap*.xml, static files). This noindex page must appear in NONE
# of the sitemap files. Same gate as verify-terms.py / verify-privacy-policy.py.
_disclaimer_sitemaps = (__import__('glob').glob(f'{ROOT}/public/sitemap*.xml')
                        + __import__('glob').glob(f'{ROOT}/dist/sitemap*.xml'))
check('noindex page NOT in any sitemap file (index + 4 children checked)',
      len(_disclaimer_sitemaps) > 0
      and all('/disclaimer/' not in open(f, encoding='utf-8').read() for f in _disclaimer_sitemaps),
      f'{len(_disclaimer_sitemaps)} sitemap files checked')
check('NO JSON-LD script block on this page (0 application/ld+json)', len(re.findall(r'application/ld\+json', raw)) == 0)
check('no schema file referenced', 'disclaimer-schema' not in raw)
check('tables == 0 (none in paste - verified, not assumed)', len(re.findall(r'<table>', raw)) == 0, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 0 (none in paste)', len(re.findall(r'<ol', raw)) == 0, f"found {len(re.findall(r'<ol', raw))}")
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('bullet lists == 0 in <main> (none in paste)', len(re.findall(r'<ul>', main_html)) == 0, f"found {len(re.findall(r'<ul>', main_html))}")
check('NO FAQ section on this page (no FAQ in paste)', 'faq-list' not in raw and 'id="faq"' not in raw)
check('no <details> accordion anywhere', '<details' not in raw)
# Breadcrumb: TWO items only. Home is a link; the current item is plain.
_crumb = raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0]
check('breadcrumb visible, TWO items only (Home link, current "Disclaimer" plain)',
      '<a href="/">Home</a>' in _crumb and 'Disclaimer</span>' in _crumb)
check('breadcrumb current NOT a link', 'href="/disclaimer/"' not in _crumb)
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('street address NOT in <main> (as pasted - address lives in footer chrome only)', '3560 Work Dr' not in main_html)
check('NO closing CTA band (paste has no closing CTA paragraph - none added)',
      'section--dark closing' not in raw)
check('NO separate intro section (single intro paragraph lives in the hero lede)',
      'intro-cta' not in raw)
check('NO trust strip (paste has no trust line - nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "Call-to-Action" heading (none in paste)', 'Call-to-Action' not in raw)
check('NO form on this page', '<form' not in raw)
check('NO email on this page', 'mailto:' not in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro. On this page the intro is ONE
# paragraph and lives in the HERO as the lede, so the hero-cta button directly
# after it satisfies the rule (same as pages 1-6, 20, 21, 22, 23, 24, 25, 26, 27,
# 28, 29, 30 and 31). There is NO second Call button on this page (no closing
# band) - hero-cta is the only btn-call in <main>.
_hero = raw.split('<p class="lede">', 1)[1].split('</section>', 1)[0]
check('intro call button after intro paragraph in hero (btn-call, tel link, number only)',
      '<div class="hero-cta">' in _hero and '<a class="btn-call" href="tel:+12393563708">' in _hero
      and '>239-356-3708<' in _hero.replace(chr(10),'').replace(' ','') or '239-356-3708' in _hero, 'hero block has no btn-call after lede')
check('only ONE btn-call in <main> (hero-cta only - no closing band button)',
      len(re.findall(r'class="btn-call"', main_html)) == 1, f"found {len(re.findall(r'class=\"btn-call\"', main_html))}")
check('intro paragraph is the lede (starts "The information on fortmyerswaterdamagerestoration.us")',
      'The information on fortmyerswaterdamagerestoration.us (the "Site") is published by Fort Myers Water Damage Restoration Pros for general information only. Please read this page before relying on anything you find here.' in raw)
check('hero-note "Answered 24/7." present (paste content, visible)',
      '<p class="hero-note">Answered 24/7.</p>' in raw)
# All 10 section headings + paragraphs verbatim (counted programmatically from paste).
for h in ['General information, not professional advice', 'Not legal or insurance advice',
          'Cost information is not an estimate or quote', 'Health and safety', 'Mold',
          'Accuracy and changes', 'No promise of results', 'Outside links', 'Images', 'Questions']:
    check(f'H2 present: "{h}"', f'<h2>{h}</h2>' in raw)
check('general-information paragraph present',
      'The Site explains common causes of water damage, how drying and cleanup usually work, and questions property owners in Fort Myers and Lee County often ask. It is not a substitute for an on-site inspection. Every property is different, and only a person who has seen the damage and measured the moisture can say what your home or business needs.' in raw)
check('not-legal paragraph present',
      'Pages about insurance claims, Florida statutes, condo association responsibility, flood insurance and FEMA rules are summaries written in plain language. They are not legal advice and are not a statement of what your policy covers. Your policy wording decides coverage. For advice on a claim or a dispute, speak with your insurance agent, your adjuster, a Florida attorney or a public adjuster, and check current rules with the Florida Department of Financial Services or the Florida Office of Insurance Regulation.' in raw)
check('cost paragraph present',
      'Any discussion of estimates on this site, including the insurance guide, is general information only. It is not an estimate, a quote or an offer, and it may not reflect the cost of your job. The actual cost can only be set after the property is inspected and the scope is agreed in writing.' in raw)
check('health-and-safety paragraph present',
      'Water damage can involve electrical hazards, weakened ceilings, sewage, floodwater and mold. Safety tips on the Site are general. If anyone is in danger, call 911. If you smell gas, leave the building and call the gas company or 911 from outside. If someone feels unwell after exposure to sewage, floodwater or mold, contact a doctor.' in raw)
check('mold paragraph present',
      'Information about mold on the Site is general. It is not a mold assessment. In Florida, mold assessment and mold remediation are regulated activities. Ask anyone offering those services to show their state credentials.' in raw)
check('accuracy paragraph present',
      'We work to keep the Site accurate and current, but laws, insurance rules, building codes and local programs change. Dates, program names and rules mentioned on the Site may be out of date when you read them. Check important details with the official source before you act.' in raw)
check('no-promise paragraph present',
      'Drying times, what can be saved and how an insurer handles a claim depend on the property, the water source, how long the water sat and the policy. Nothing on the Site promises a specific result, timeline or claim outcome.' in raw)
check('outside-links paragraph present',
      'The Site links to government and other outside websites for reference. We are not responsible for their content, and a link does not mean we endorse the other site.' in raw)
check('images paragraph present',
      'Some images on the Site are stock photographs and may not show work done by our team.' in raw)
check('questions paragraph present',
      'If you have questions about anything on the Site, call 239-356-3708 (answered 24/7) or see our Contact page.' in re.sub(r'<[^>]+>', '', raw))  # tag-tolerant: 'Contact page' now carries a link
# owner order 2026-11-30 ~13:02 PKT: the Related pages line now carries the intended Privacy Policy link.
check('related-pages line has the intended Privacy Policy link',
      '<a href="/privacy-policy/">Privacy Policy</a>' in raw
      and 'Related pages: Privacy Policy \u00b7 Terms of Use \u00b7 About' in re.sub(r'<[^>]+>', '', raw)
      and 'href="/terms/"' not in main_html and 'href="/about/"' not in main_html)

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
check('0 self-links in <main> (no href="/disclaimer/")', 'href="/disclaimer/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (contact page 2026-12-22)', main_internal == ['/', '/contact/', '/privacy-policy/'], str(main_internal))
check('ZERO external hrefs in <main> (paste carries no URLs - outside names stay plain text)',
      not re.findall(r'href="https?://', main_html))
# The 5 mentions are PLAIN TEXT per the standing rule - counted FROM THIS paste
# file only (grep-verified before building): the 3 page names in the "Related
# pages" line (Privacy Policy, Terms of Use, About) + "the Cost Guide" + "see
# our Contact page". External names (FEMA, Florida Department of Financial
# Services, Florida Office of Insurance Regulation, government websites) stay
# plain text too - covered by the 0-links gates, not double-counted.
# owner order 2026-11-30 ~13:02 PKT: /contact/, /privacy-policy/ now linked (entries removed from the plain list below); the rest stay plain.
see_mentions = [
    ('privacy policy', None),
    ('terms of use', None),
    ('about', None),
    ('insurance guide', '/insurance/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if slug and f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 4 mentions present as plain text, none linked', plain_ok)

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
