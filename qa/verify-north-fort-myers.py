#!/usr/bin/env python3
"""North Fort Myers verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-north-fort-myers.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-north-fort-myers-2026-11-30.md'
DIST = f'{ROOT}/dist/north-fort-myers/index.html'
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
# the header notes, the SEO fields table AND the KEYWORD PLAN (Primary /
# Secondary / Tertiary) — SEO metadata only, NOT rendered, NOT in schema,
# words EXCLUDED from the word-diff (documented exclusion, same as the
# keyword plan on pages 15, 21, 22 and 23).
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
EYEBROW_TOKENS = Counter(tokens("Water damage restoration in North Fort Myers"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()

# BREADCRUMB EXCLUSION (documented — this page, unlike Cape Coral): the paste
# body DOES contain standalone "home" (21x by the verifier's tokenizer), so no
# "Home" exclusion is needed (unlike pages 14 and 20). BUT the breadcrumb
# paragraph itself is excluded from the word-diff input ONLY: the word "Service"
# in "Service Areas" is NOT a paste word on this page (0x by the tokenizer —
# unlike Cape Coral, this paste has no "Every service has its own page" intro
# line), so the breadcrumb nav label would otherwise read as an inserted word.
# The breadcrumb is navigation chrome; it is still verified visible with its
# own gates below (Home link, Service Areas plain, current plain).
raw_nocrumb = re.sub(r'<p class="breadcrumb">.*?</p>', ' ', raw, flags=re.S)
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
check('breadcrumb "Home" is a paste word ("home" in expected tokens)', expected.get('home', 0) >= 1, f"count {expected.get('home', 0)}")
check('breadcrumb "Service" is NOT a paste word (0x — breadcrumb paragraph excluded from word-diff input, documented)',
      expected.get('service', 0) == 0, f"count {expected.get('service', 0)}")
check('"Call-to-Action" label NOT rendered as a heading', '<h2>Call-to-Action</h2>' not in raw)
check('keyword plan NOT rendered (no "Primary keyword" / "Secondary keyword" / "Tertiary keyword" labels)',
      'Primary keyword' not in raw and 'Secondary keyword' not in raw and 'Tertiary keyword' not in raw)
check('keyword phrases NOT rendered ("water damage restoration North Fort Myers" / "mobile home water damage North Fort Myers" / "water heater leak cleanup North Fort Myers" as contiguous phrases)',
      'water damage restoration North Fort Myers' not in raw and 'mobile home water damage North Fort Myers' not in raw and 'water heater leak cleanup North Fort Myers' not in raw)
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())
check('no date line "nov 30, 2026" anywhere', 'nov 30, 2026' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H2 == 9 (8 content + FAQ; NO closing H2 — "Call-to-Action" is a label, not a heading)', len(re.findall(r'<h2[ >]', raw)) == 9, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 16 (8 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 16, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 55 chars', '<title>Water Damage Restoration in North Fort Myers, FL | 24/7</title>' in raw
      and len('Water Damage Restoration in North Fort Myers, FL | 24/7') == 55)
check('meta description present (144 chars)', "Soft floors, belly wrap and river flooding: North Fort Myers water damage help for manufactured homes, 55+ parks and well-and-septic lots, 24/7." in raw
      and len("Soft floors, belly wrap and river flooding: North Fort Myers water damage help for manufactured homes, 55+ parks and well-and-septic lots, 24/7.") == 144)
check('canonical /north-fort-myers/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/north-fort-myers/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 8', len(re.findall(r'class="faq-item"', raw)) == 8)
check('no <details> accordion anywhere', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
faq_answer_links = sorted(set(h for _, a in faq_html for h in re.findall(r'href="([^"]+)"', a)))
check('FAQ answers contain only the intended links (owner order 2026-11-30 ~13:02 PKT)', len(faq_html) == 8 and faq_answer_links == ['/mobile-home/'], str(faq_answer_links))
check('FAQ H2 is literally "FAQ" as pasted (NOT "Frequently Asked Questions")', '<h2>FAQ</h2>' in raw)
check('tables == 1 (land-lease 3x3)', len(re.findall(r'<table>', raw)) == 1, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 1 (what gets wet, 4 steps)', len(re.findall(r'<ol class="steps">', raw)) == 1, f"found {len(re.findall(r'<ol class=\"steps\">', raw))}")
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('bullet lists == 2 in <main> (services 11 + first-hour 4)', len(re.findall(r'<ul>', main_html)) == 2, f"found {len(re.findall(r'<ul>', main_html))}")
# Breadcrumb: 3 levels, visible. Home is a link; "Service Areas" is a LINK to
# /areas/ (the /areas/ page is built - retrofit 2026-11-30, owner's order);
# the current item is plain as usual.
_crumb = raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0]
check('breadcrumb visible (Home link, Service Areas linked, current plain)',
      '<a href="/">Home</a>' in _crumb and '>Service Areas<' in _crumb and 'Water Damage Restoration in North Fort Myers, FL</span>' in _crumb)
check('breadcrumb "Service Areas" IS a link to /areas/ (retrofit 2026-11-30)',
      'href="/areas/"' in _crumb)
check('breadcrumb current NOT a link', 'href="/north-fort-myers/"' not in _crumb)
check('address NOT in schema (lives on homepage #org only)', '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('closing CTA paragraph present verbatim (phone inside, one paragraph, NO heading above it)',
      'Soft spot in the floor or water at the lot connection? Call 239-356-3708, answered 24/7. Stay off the soft area, photograph it, and we start with readings.' in raw)
check('NO separate "Call 239-356-3708 \u00b7 Answered 24/7..." closing line (none in paste)',
      'Call 239-356-3708 \u00b7 Answered 24/7' not in raw)
check('NO trust strip (paste has no trust line — nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste — nothing invented)',
      'At a glance' not in raw)
check('NO separate intro section (single intro paragraph lives in the hero lede, like pages 1-6, 20, 21, 22 and 23)',
      'intro-cta' not in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro. On this page the intro is ONE
# paragraph and lives in the HERO as the lede, so the hero-cta button directly
# after it satisfies the rule (same as pages 1-6, 20, 21, 22 and 23).
_hero = raw.split('<p class="lede">', 1)[1].split('</section>', 1)[0]
check('intro Call button present right after intro paragraph in hero (btn-call, tel link, "Call 239-356-3708")',
      '<div class="hero-cta">' in _hero and '<a class="btn-call" href="tel:+12393563708">' in _hero
      and 'Call 239-356-3708' in _hero, 'hero block has no btn-call after lede')
check('intro paragraph is the lede (starts "Water damage restoration in North Fort Myers usually means drying what sits under the floor")',
      'Water damage restoration in North Fort Myers usually means drying what sits under the floor, where manufactured homes hide soaked decking and insulation.' in raw)
check('floor steps present (4: covering/pad, decking, insulation, belly wrap)',
      all(x in raw for x in ['<strong>Floor covering and pad:</strong> the part you can see and lift.', '<strong>Decking:</strong> often particle board or similar sheet material, which swells and goes soft, usually first near the water heater, toilet, kitchen sink or washer.', '<strong>Floor insulation:</strong> holds water against the decking and framing instead of letting it drain.', '<strong>Belly wrap:</strong> the bottom board under the home, which can fill with water and sag.']))
check('drying paragraph present', 'Drying therefore usually means opening the belly, removing wet insulation and replacing damaged decking, not just running fans inside.' in raw)
check('land-lease table present (3 rows)',
      all(x in raw for x in ['<td>At the lot&rsquo;s water or sewer connection, on the park&rsquo;s side</td><td>The park owner, as your prospectus sets out</td>', '<td>Inside the home: supply lines, water heater, toilets, floor</td><td>The homeowner</td>', '<td>A home on its own land, as in larger-lot areas such as Suncoast Estates</td><td>The owner, for everything on the lot</td>']))
check('land-lease intro paragraph present', 'Florida&rsquo;s mobile home park law (Florida Statute 723.022) requires park owners to keep the utility connections and systems they are responsible for in proper operating condition.' in raw)
check('services bullets present (11)',
      all(x in raw for x in ['Mobile home water damage in North Fort Myers: soft floors, wet insulation and belly wrap in manufactured homes.', 'Water heater leak cleanup in North Fort Myers: tanks in small closets beside bathrooms and kitchens are a common source of soft floors.', 'Emergency water removal in North Fort Myers: standing water out before it reaches the decking.', 'Structural drying in North Fort Myers: floor system, walls and framing dried with daily readings.', 'Burst pipe cleanup in North Fort Myers: aging lines and fittings.', 'AC leak cleanup in North Fort Myers: air handlers that run most of the year.', 'Ceiling leak water damage in North Fort Myers: wind-driven rain and roof-over seams on manufactured homes.', 'Septic backup cleanup in North Fort Myers: saturated drain fields on well-and-septic lots.', 'Flood damage cleanup in North Fort Myers: river and creek water.', 'Cast iron drain water damage in North Fort Myers: older slab homes with original plumbing.', 'Seasonal home water damage in North Fort Myers: leaks that ran while owners were away for the summer.']))
check('ZIP paragraph present (NOT a table — 33903 and 33917 plus neighborhoods)',
      'ZIP codes 33903 and 33917, including Lochmoor Waterway Estates, Bayshore, Old Bridge Village, Pine Lakes, Lake Fairways, Herons Glen, Sabal Springs, Del Webb Oak Creek, Moody River Estates and Suncoast Estates, from riverfront streets to larger-lot neighborhoods farther from the water.' in raw)
check('river flooding paragraph present', 'North Fort Myers sits on the river&rsquo;s north bank. In hurricanes, surge and high water push up the river and into creeks such as Hancock Creek and Daughtrey&rsquo;s Creek and reach low-lying streets.' in raw)
check('county water paragraph present', 'Lee County Utilities serves many unincorporated neighborhoods, and FGUA runs the former North Fort Myers Utility system, which provides sewer and, in some areas, water.' in raw)
check('summer/permits paragraph present', 'North Fort Myers is unincorporated, so permits and the 50% rule for flood-zone homes go through Lee County&rsquo;s building department; keep photos and invoices for every repair.' in raw)
# tag-tolerant: the linked phrase below now carries an <a> tag (owner order 2026-11-30)
check('first-hour bullets present (4)',
      all(x in re.sub(r'<[^>]+>', '', raw) for x in ['Shut off the water at the fixture or the main; in a manufactured home, check under the home near where the supply line comes in, and on a well switch off the pump at its breaker.', 'Cut power at the breaker to wet rooms, and turn off a leaking water heater at its breaker or gas control.', 'Stay off soft spots and photograph everything, including under the home if it is safe.', 'In a land-lease community, tell the office if the leak is at the lot&rsquo;s connection. The full order is on the first-hour checklist.']))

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
check('schema BreadcrumbList has THREE items (Home > Service Areas > North Fort Myers)',
      len(schema['@graph'][1]['itemListElement']) == 3
      and [li['name'] for li in schema['@graph'][1]['itemListElement']] == ['Home', 'Service Areas', 'Water Damage Restoration in North Fort Myers, FL'])
check('schema references homepage #org and #website',
      schema['@graph'][2]['provider'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#org"}
      and schema['@graph'][0]['isPartOf'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#website"})
check('schema WebPage HAS name (as pasted)',
      schema['@graph'][0].get('name') == 'Water Damage Restoration in North Fort Myers, FL | 24/7')
check('schema WebPage has NO description (as pasted)', 'description' not in schema['@graph'][0])
check('schema Service has NO description (as pasted)', 'description' not in schema['@graph'][2])
check('schema Service serviceType is "Water damage restoration" (as pasted)',
      schema['@graph'][2].get('serviceType') == 'Water damage restoration')
check('schema FAQPage isPartOf #webpage (as pasted)',
      schema['@graph'][3].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/north-fort-myers/#webpage"})
# areaServed is a SINGLE OBJECT of type Place here (like Lehigh Acres), NOT an
# array of 7 cities (service pages) and NOT a City object (Cape Coral).
_as = schema['@graph'][2]['areaServed']
check('schema areaServed is a single Place object "North Fort Myers" (NOT a 7-city array, NOT City)',
      isinstance(_as, dict) and _as.get('@type') == 'Place' and _as.get('name') == 'North Fort Myers', str(_as))
check('schema areaServed containedInPlace is AdministrativeArea "Lee County, Florida"',
      _as.get('containedInPlace') == {"@type": "AdministrativeArea", "name": "Lee County, Florida"})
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
check('0 self-links in <main> (no href="/north-fort-myers/")', 'href="/north-fort-myers/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/areas/', '/first-hour-checklist/', '/mobile-home/'], str(main_internal))
# The 13 mentions are PLAIN TEXT per the standing rule — flag if any got linked.
# owner order 2026-11-30 ~13:02 PKT: /first-hour-checklist/, /mobile-home/ now linked (entries removed from the plain list below); the rest stay plain.
see_mentions = [
    ('water heater leak cleanup in north fort myers', '/water-heater-leak/'),
    ('emergency water removal in north fort myers', '/water-removal/'),
    ('structural drying in north fort myers', '/drying/'),
    ('burst pipe cleanup in north fort myers', '/burst-pipe/'),
    ('ac leak cleanup in north fort myers', '/ac-leak/'),
    ('ceiling leak water damage in north fort myers', '/ceiling-leak/'),
    ('septic backup cleanup in north fort myers', None),
    ('flood damage cleanup in north fort myers', '/flood-cleanup/'),
    ('cast iron drain water damage in north fort myers', '/cast-iron-pipe/'),
    ('seasonal home water damage in north fort myers', '/vacant-home/'),
    ('the insurance page', '/insurance/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if slug and f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 11 mentions present as plain text, none linked', plain_ok)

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
