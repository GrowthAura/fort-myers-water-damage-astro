#!/usr/bin/env python3
"""Lehigh Acres verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-lehigh-acres.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-lehigh-acres-2026-11-30.md'
DIST = f'{ROOT}/dist/lehigh-acres/index.html'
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
# Content starts at the "## H1:" section. Everything before it is excluded:
# the header notes, the SEO fields table AND the KEYWORD PLAN (Primary / Secondary /
# Tertiary) — SEO metadata only, NOT rendered, NOT in schema, words EXCLUDED from
# the word-diff (documented exclusion, same as the "Keyword Plan (1-1-1)" table on
# page 15 /appliance-leak/).
content = paste.split('## H1:', 1)[1].split('## JSON-LD schema', 1)[0]
# LABEL EXCLUSION — "Call-to-Action": the closing heading is a paste-structure
# marker, NOT visible copy (owner's order 2026-11-30 ~03:13 PKT: remove the labels,
# keep it simple). In this paste the heading line is "## Final CTA (heading label
# only — do NOT render; see header note)" and the words "Call-to-Action" themselves
# live only in the header notes (already excluded above). Strip the whole heading
# line so none of its label words ("Final", "CTA", "heading", "label") enter
# expected words. Remove it BEFORE the generic H2-strip below.
content = re.sub(r'(?m)^## Final CTA \(heading label only.*$', ' ', content)
content = re.sub(r'(?m)^## H2: ', ' ', content)
content = re.sub(r'(?m)^## FAQ$', ' ', content)  # paste-structure marker, not copy
content = content.replace('|', ' ').replace('\u2022', ' ')
content = re.sub(r'(?m)^\s*\d+\.\s*', ' ', content)
expected = Counter(tokens(content))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("Water damage restoration in Lehigh Acres"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()
plain = re.sub(r'</?strong>', '', raw)  # bold-stripped view for un-bolded list checks

# NOTE: no breadcrumb exclusion needed for "Home" on this page (unlike pages 14 and
# 20): the paste body DOES contain standalone "home" (4x by the verifier's
# tokenizer: "My home is on a well", "I rent my Lehigh Acres home", "keeps the home
# livable", "a Lehigh Acres home" in the ZIP/FAQ text), so the breadcrumb's "Home"
# nav label is a paste word, not an inserted word. Confirmed programmatically
# on the content tokens (count printed by the gate below).
# NOTE: the middle breadcrumb crumb "Service Areas" IS excluded from the word-diff:
# it is navigation chrome, not paste body content. "service" is a paste word (1x,
# "a well service company") but "areas" does NOT occur in the paste body (unlike
# Cape Coral, where it occurs 1x in "living areas"), so the middle crumb carries
# data-chrome="true" in the page. The MainText parser below is STACK-BASED (not the
# div/figure/section-only logic of the earlier verifiers) so a data-chrome SPAN is
# excluded correctly without swallowing the rest of <main>.
class MainText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = False; self.chrome_stack = []; self.skip = False
        self.out = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'main': self.in_main = True
        if self.in_main and d.get('data-chrome') == 'true': self.chrome_stack.append(tag)
        if tag in ('script', 'style'): self.skip = True
    def handle_endtag(self, tag):
        if tag == 'main': self.in_main = False
        if self.chrome_stack and tag == self.chrome_stack[-1]: self.chrome_stack.pop()
        if tag in ('script', 'style'): self.skip = False
    def handle_data(self, data):
        if self.in_main and not self.skip and not self.chrome_stack:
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
check('breadcrumb middle crumb "areas" excluded from page words (data-chrome anchor)', 'areas' not in page)
check('"Call-to-Action" label NOT rendered as a heading', '<h2>Call-to-Action</h2>' not in raw)
check('keyword plan NOT rendered (no "Primary keyword" / "Secondary keyword" / "Tertiary keyword" labels)',
      'Primary keyword' not in raw and 'Secondary keyword' not in raw and 'Tertiary keyword' not in raw)
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())
check('no date line "nov 30, 2026" anywhere', 'nov 30, 2026' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H2 == 7 (6 content + FAQ; NO closing H2 — "Call-to-Action" is a label, not a heading)', len(re.findall(r'<h2[ >]', raw)) == 7, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 16 (8 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 16, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 56 chars', '<title>Water Damage Restoration in Lehigh Acres, FL | 24/7 Help</title>' in raw
      and len('Water Damage Restoration in Lehigh Acres, FL | 24/7 Help') == 56)
check('meta description present (135 chars)', "Well pump still running? Septic backing up? Lehigh Acres water damage help for block homes, rentals and street flooding, answered 24/7." in raw
      and len("Well pump still running? Septic backing up? Lehigh Acres water damage help for block homes, rentals and street flooding, answered 24/7.") == 135)
check('canonical /lehigh-acres/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/lehigh-acres/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 8', len(re.findall(r'class="faq-item"', raw)) == 8)
check('no <details> accordion anywhere', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
check('no links inside FAQ answers', len(faq_html) == 8 and not any('<a ' in a for _, a in faq_html))
check('FAQ H2 is literally "FAQ" as pasted (NOT "Frequently Asked Questions")', '<h2>FAQ</h2>' in raw)
check('tables == 1 (what-leaked 3x5)', len(re.findall(r'<table>', raw)) == 1, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 1 (three questions, 3 steps)', len(re.findall(r'<ol class="steps">', raw)) == 1, f"found {len(re.findall(r'<ol class=\"steps\">', raw))}")
check('bullet lists == 2 in <main> (services 11 + first-hour 5; the other <ul> in raw are Layout header/footer nav chrome)',
      len(re.findall(r'<ul>', raw.split('<main', 1)[1].split('</main>', 1)[0])) == 2, f"found {len(re.findall(r'<ul>', raw.split('<main', 1)[1].split('</main>', 1)[0]))} in <main>")
check('breadcrumb visible (Home link, Service Areas linked, current plain)',
      '<a href="/">Home</a>' in raw and '<a href="/areas/" data-chrome="true">Service Areas</a>' in raw
      and 'Water Damage Restoration in Lehigh Acres, FL</span>' in raw)
_breadcrumb = raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0]
check('breadcrumb Service Areas IS a link to /areas/ (retrofit 2026-11-30)', 'href="/areas/"' in _breadcrumb)
check('breadcrumb current NOT a link', 'href="/lehigh-acres/"' not in _breadcrumb)
check('address NOT in schema (lives on homepage #org only)', '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('closing CTA paragraph present verbatim (phone inside, one paragraph, NO heading above it)',
      'Well pump still running, septic backing up or water in the closet? Call 239-356-3708, answered 24/7. Switch off what feeds the water, photograph it, and we start with readings.' in raw)
check('NO separate "Call 239-356-3708 \u00b7 Answered 24/7..." closing line (none in paste)',
      'Call 239-356-3708 \u00b7 Answered 24/7' not in raw)
check('NO trust strip (paste has no trust line — nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste — nothing invented)',
      'At a glance' not in raw)
check('NO separate intro section (single intro paragraph lives in the hero lede, like pages 1-6, 20, 21, 22)',
      'intro-cta' not in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro. On this page the intro is ONE
# paragraph and lives in the HERO as the lede, so the hero-cta button directly
# after it satisfies the rule (same as pages 1-6, 20, 21, 22).
_hero = raw.split('<p class="lede">', 1)[1].split('</section>', 1)[0]
check('intro Call button present right after intro paragraph in hero (btn-call, tel link, "Call 239-356-3708")',
      '<div class="hero-cta">' in _hero and '<a class="btn-call" href="tel:+12393563708">' in _hero
      and 'Call 239-356-3708' in _hero, 'hero block has no btn-call after lede')
check('intro paragraph is the lede (starts "Water damage restoration in Lehigh Acres often begins outside the house")',
      'Water damage restoration in Lehigh Acres often begins outside the house: a private well keeps pushing water into a broken line until its pump is switched off.' in raw)
check('three-questions steps present, plain text (3 - un-bolded per owner order 2026-11-30)',
      all(x in plain for x in ['Does the well pump keep running with every tap off?', 'Are toilets, tubs or floor drains gurgling or backing up after rain?', 'Is the water coming from a fixture, the AC closet or a supply line?']))
check('floodwater paragraph present', 'If the water is arriving from outside after a storm, it is floodwater, Category 3, however clear it looks.' in raw)
check('what-leaked table present (5 rows)',
      all(x in raw for x in ['<td>Pressure tank</td>', '<td>Well pump and lines</td>', '<td>Water softener</td>', '<td>Under-sink filter or reverse osmosis unit</td>', '<td>Septic system</td>']))
check('well/septic closing paragraph present', 'A well or septic company fixes the equipment; we dry what it wet, starting with the garage floor, the closet and the walls beside it.' in raw)
check('services bullets present (11)',
      all(x in raw for x in ['Emergency water removal in Lehigh Acres:', 'Structural drying in Lehigh Acres:', 'AC leak cleanup in Lehigh Acres:', 'Burst pipe cleanup in Lehigh Acres and appliance leak cleanup in Lehigh Acres:', 'Water heater leak cleanup in Lehigh Acres:', 'Slab leak water damage in Lehigh Acres:', 'Ceiling leak water damage in Lehigh Acres:', 'Septic backup cleanup in Lehigh Acres:', 'Flood damage cleanup in Lehigh Acres:', 'Water damaged floor repair in Lehigh Acres:', 'Vacant and rental home water damage in Lehigh Acres:']))
check('ZIP section is a PARAGRAPH, not a table',
      'All of Lehigh Acres: 33936, 33971, 33972, 33973, 33974 and 33976, from the older central neighborhoods to newer subdivisions on the edges of the community.' in raw)
check('renting paragraph present', 'Tenants: stop the water if you safely can, photograph everything and tell your landlord or property manager the same hour.' in raw)
check('street-flooding paragraph present', 'Heavy summer rain can leave streets and low lots under deep water.' in raw)
# tag-tolerant: the linked phrase below now carries an <a> tag (owner order 2026-11-30)
check('first-hour bullets present (5)',
      all(x in re.sub(r'<[^>]+>', '', raw) for x in ['Shut off the water at the main and the well pump at its breaker; cut power to wet rooms.', 'Turn the AC off at the thermostat if it is leaking.', 'On septic, stop using water if toilets or tubs are backing up.', 'Photograph everything, including the pressure tank and well equipment if they are involved.', 'Start drying the same day. The full order is on the first-hour checklist.']))

# ---------- schema ----------
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
check('exactly 1 JSON-LD block', len(re.findall(r'application/ld\+json', raw)) == 1)
schema = json.loads(m.group(1))
_sec = paste.split('## JSON-LD schema', 1)[1]
_json = _sec[_sec.index('{'):].rstrip()
if _json.endswith('```'):
    _json = _json[:-3].rstrip()
expected_schema = json.loads(_json)

# Schema upgrade 2026-12-15 (owner: killer-level, schema is ours): paste nodes
# must be preserved verbatim as a subset; only documented additions allowed.
def _subset(exp, got):
    if isinstance(exp, dict):
        return isinstance(got, dict) and all(k in got and _subset(v, got[k]) for k, v in exp.items())
    if isinstance(exp, list):
        return isinstance(got, list) and len(exp) == len(got) and all(_subset(a, b) for a, b in zip(exp, got))
    return exp == got
_schema_preserved = _subset(expected_schema, schema)
check('schema paste nodes preserved + 2026-12-15 upgrade additions', _schema_preserved)
check('schema nodes WebPage/BreadcrumbList/Service/FAQPage',
      [n.get('@type') for n in schema['@graph']] == ['WebPage', 'BreadcrumbList', 'Service', 'FAQPage'])
check('schema FAQ 8 == visible 8', len(schema['@graph'][3]['mainEntity']) == 8)
check('schema BreadcrumbList has 3 items, all with item',
      len(schema['@graph'][1]['itemListElement']) == 3
      and all('item' in li for li in schema['@graph'][1]['itemListElement']))
check('schema BreadcrumbList item 2 is Service Areas /areas/',
      schema['@graph'][1]['itemListElement'][1].get('name') == 'Service Areas'
      and schema['@graph'][1]['itemListElement'][1].get('item') == 'https://fortmyerswaterdamagerestoration.us/areas/')
check('schema references homepage #org and #website',
      schema['@graph'][2]['provider'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#org"}
      and schema['@graph'][0]['isPartOf'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#website"})
check('schema WebPage HAS name (as pasted)',
      schema['@graph'][0].get('name') == 'Water Damage Restoration in Lehigh Acres, FL | 24/7 Help')
check('schema WebPage has NO description (as pasted)', 'description' not in schema['@graph'][0])
check('schema Service has NO description (as pasted)', 'description' not in schema['@graph'][2])
check('schema Service serviceType is "Water damage restoration" (as pasted)',
      schema['@graph'][2].get('serviceType') == 'Water damage restoration')
check('schema FAQPage isPartOf #webpage (as pasted)',
      schema['@graph'][3].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/lehigh-acres/#webpage"})
check('schema areaServed is a single Place "Lehigh Acres" (NOT City, NOT 7 cities)',
      isinstance(schema['@graph'][2]['areaServed'], dict)
      and schema['@graph'][2]['areaServed'].get('@type') == 'Place'
      and schema['@graph'][2]['areaServed'].get('name') == 'Lehigh Acres'
      and schema['@graph'][2]['areaServed'].get('containedInPlace') == {"@type": "AdministrativeArea", "name": "Lee County, Florida"})
def norm(s):
    return H.unescape(s).replace('\u2019', "'").replace('\u2018', "'").strip()
faq_ok = len(faq_html) == 8
for q, a in zip(schema['@graph'][3]['mainEntity'], faq_html):
    if norm(re.sub(r'<[^>]+>', '', q['name'])) != norm(q['name']) or norm(re.sub(r'<[^>]+>', '', a[1])) != norm(q['acceptedAnswer']['text']):
        faq_ok = False; print('  FAQ mismatch:', q['name'][:40])
check('visible FAQ text == schema text (8/8)', faq_ok, f'{len(faq_html)} items')

# ---------- links ----------
hrefs = re.findall(r'href="([^"]+)"', raw)
internal = [h for h in hrefs if h.startswith('/') and not h.startswith('//')]
known = {'/', '/water-removal/', '/drying/', '/sewage-cleanup/', '/ac-leak/', '/ceiling-leak/',
 '/condo-leak/', '/vacant-home/', '/first-hour-checklist/', '/cost/',
 '/insurance/', '/burst-pipe/', '/mobile-home/', '/slab-leak/', '/flood-cleanup/',
 '/cape-coral/', '/lehigh-acres/', '/areas/', 
 '/commercial/', '/north-fort-myers/', '/fort-myers-beach/',
 '/estero/', '/bonita-springs/', '/contact/', '/about/', '/#faq',
 '/favicon.svg', '/photo-credits.txt'}
unknown = sorted(set(h for h in internal if h not in known and not h.startswith('/_astro/')))
check('all internal hrefs in known route set', not unknown, str(unknown))
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('0 self-links in <main> (no href="/lehigh-acres/")', 'href="/lehigh-acres/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/areas/', '/cape-coral/', '/first-hour-checklist/'], str(main_internal))
# The 14 mentions are PLAIN TEXT per the standing rule — flag if any got linked.
# "Septic backup cleanup" names a service with NO page on this site: it stays plain
# like every other mention; there is no slug to check for it.
# owner order 2026-11-30 ~13:02 PKT: /cape-coral/, /first-hour-checklist/ now linked (entries removed from the plain list below); the rest stay plain.
see_mentions = [
    ('emergency water removal in lehigh acres', '/water-removal/'),
    ('structural drying in lehigh acres', '/drying/'),
    ('ac leak cleanup in lehigh acres', '/ac-leak/'),
    ('burst pipe cleanup in lehigh acres', '/burst-pipe/'),
    ('appliance leak cleanup in lehigh acres', '/appliance-leak/'),
    ('water heater leak cleanup in lehigh acres', '/water-heater-leak/'),
    ('slab leak water damage in lehigh acres', '/slab-leak/'),
    ('ceiling leak water damage in lehigh acres', '/ceiling-leak/'),
    ('septic backup cleanup in lehigh acres', None),
    ('flood damage cleanup in lehigh acres', '/flood-cleanup/'),
    ('water damaged floor repair in lehigh acres', '/floors/'),
    ('vacant and rental home water damage in lehigh acres', '/vacant-home/'),
    ('the insurance page', '/insurance/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if slug and f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 13 mentions present as plain text, none linked', plain_ok)

# ---------- contrast (shared stylesheet — same pairs as homepage) ----------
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
