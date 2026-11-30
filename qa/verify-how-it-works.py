#!/usr/bin/env python3
"""How-it-works verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-how-it-works.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-how-it-works-2026-11-30.md'
DIST = f'{ROOT}/dist/how-it-works/index.html'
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
        # '*' is stripped too: the paste file marks the two sub-labels
        # ("The three kinds of water", "Dry in Place or Take Out? ...") in
        # markdown bold (**...**), which the page renders as plain bold text
        # without asterisks. Without this, "**the" and "water**" would read as
        # removed words (estero precedent: SET removed ['**coach', 'hoa?**']).
        t = t.strip('.,;:!?()[]{}"\'*')
        if t:
            out.append(t)
    return out

# ---------- expected words from paste ----------
paste = open(PASTE, encoding='utf-8').read()
# Content starts at the "## H1:" section. Everything before it is excluded:
# the header notes, the SEO fields table AND the KEYWORD PLAN (Primary /
# Secondary / Tertiary) — SEO metadata only, NOT rendered, NOT in schema,
# words EXCLUDED from the word-diff (documented exclusion, same as the
# keyword plan on pages 15, 21, 22, 23, 24, 25, 26, 27 and 28).
content = paste.split('## H1:', 1)[1].split('## JSON-LD schema', 1)[0]
# LABEL EXCLUSION — "Call-to-Action": the closing heading is a paste-structure
# marker, NOT visible copy (owner's order 2026-11-30 ~03:13 PKT: remove the labels,
# keep it simple). In this paste the heading line is "## Final CTA (heading label
# only — do NOT render; see header note)" and the words "Call-to-Action" themselves
# live only in the header notes (already excluded above). Strip the whole heading
# line so none of its label words ("Final", "CTA", "heading", "label") enter
# expected words. Remove it BEFORE the generic H2-strip below.
content = re.sub(r'(?m)^## Final CTA \(heading label only.*$', ' ', content)
# ANNOTATION EXCLUSION — "(bold label, not a heading — see header note)": a
# save-time annotation on the two sub-label lines in the paste file, NOT paste
# content. Strip both parentheticals so their words ("bold", "label", "not", "a",
# "heading", "see", "header", "note") never enter expected words (estero precedent).
content = re.sub(r'\(bold label, not a heading \u2014 see header note\)', ' ', content)
content = re.sub(r'(?m)^## H2: ', ' ', content)
content = re.sub(r'(?m)^## FAQ$', ' ', content)  # paste-structure marker, not copy
content = content.replace('|', ' ').replace('\u2022', ' ')
# NOTE — NO numbered-list strip on this page (unlike the other verifiers): this
# page has NO numbered lists. The step digits ("1. The call" ... "9. Rebuild")
# are TABLE CELL content, not list markers, so stripping ^\d+\. would delete
# real paste words ("1".."9") from expected and fake a SET insertion. The digits
# stay in expected and in the page's table cells.
expected = Counter(tokens(content))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("Water damage restoration in Fort Myers"))


# STRAY "I" LINE — paste artifact: the paste as received had a lone "I" on its own
# line between the keyword plan and the intro (a clipped "Intro" label, compare
# page 19). The saved paste file does NOT carry that line (verified at build time:
# no line == "I"), so there is nothing to exclude in the build — the artifact was
# already excluded at save time. Gate it here so a re-save that re-introduces it
# fails loudly instead of silently entering the word-diff.
check('stray "I" line absent from saved paste file (already excluded at save time)',
      not any(line.strip() == 'I' for line in paste.split('\n')))

# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()

# NOTE: no breadcrumb exclusion needed on this page (unlike pages 14 and 20):
# the paste body DOES contain standalone "home" (6x by the verifier's tokenizer),
# so every breadcrumb word ("Home", "Water Damage Restoration Process in Fort
# Myers, FL") is a paste word. Confirmed programmatically on the content tokens
# (count printed by the gate below).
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
check('breadcrumb current-item words are paste words ("water","damage","restoration","process","in","fort","myers","fl")',
      all(expected.get(w, 0) >= 1 for w in ['water', 'damage', 'restoration', 'process', 'in', 'fort', 'myers', 'fl']),
      f"process {expected.get('process', 0)}, fl {expected.get('fl', 0)}")
check('"Call-to-Action" label NOT rendered as a heading', '<h2>Call-to-Action</h2>' not in raw)
check('keyword plan NOT rendered (no "Primary keyword" / "Secondary keyword" / "Tertiary keyword" labels)',
      'Primary keyword' not in raw and 'Secondary keyword' not in raw and 'Tertiary keyword' not in raw)
# All three keyword phrases are gated absent as contiguous phrases here: unlike
# the areas page (whose tertiary phrase occurs in body copy), NONE of the three
# occurs in this body — the H1/H2 say "Process in Fort Myers" / "Drying Process
# in Fort Myers", so the "in" breaks the contiguous phrase in each case.
check('keyword phrases NOT rendered ("water damage restoration process Fort Myers" / "water damage drying process Fort Myers" / "water damage moisture readings Fort Myers" as contiguous phrases)',
      'water damage restoration process fort myers' not in raw.lower()
      and 'water damage drying process fort myers' not in raw.lower()
      and 'water damage moisture readings fort myers' not in raw.lower())
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())
check('no date line "nov 30, 2026" anywhere', 'nov 30, 2026' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H2 == 7 (6 content + FAQ; NO closing H2 — "Call-to-Action" is a label, not a heading)', len(re.findall(r'<h2[ >]', raw)) == 7, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 16 (8 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 16, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 57 chars', '<title>Water Damage Restoration Process in Fort Myers, FL | 24/7</title>' in raw
      and len('Water Damage Restoration Process in Fort Myers, FL | 24/7') == 57)
check('meta description present (138 chars)', "From the first call to the final readings: how a Fort Myers water damage job runs, what you get in writing, and what to do while you wait." in raw
      and len("From the first call to the final readings: how a Fort Myers water damage job runs, what you get in writing, and what to do while you wait.") == 138)
check('canonical /how-it-works/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/how-it-works/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 8', len(re.findall(r'class="faq-item"', raw)) == 8)
check('no <details> accordion anywhere', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
check('no links inside FAQ answers', len(faq_html) == 8 and not any('<a ' in a for _, a in faq_html))
check('FAQ H2 is literally "FAQ" as pasted (NOT "Frequently Asked Questions")', '<h2>FAQ</h2>' in raw)
check('tables == 2 (9 steps 3x9 + dry-in-place 3x3)', len(re.findall(r'<table>', raw)) == 2, f"found {len(re.findall(r'<table>', raw))}")
check('numbered lists == 0 (the 9 steps are a TABLE, not a numbered list)', len(re.findall(r'<ol class="steps">', raw)) == 0, f"found {len(re.findall(r'<ol class=\"steps\">', raw))}")
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('bullet lists == 3 in <main> (three-kinds 3 + who-fixes-what 3 + jobs 3)', len(re.findall(r'<ul>', main_html)) == 3, f"found {len(re.findall(r'<ul>', main_html))}")
# Breadcrumb: TWO items only (this is a guide page, no "Service Areas" parent).
# Home is a link; the current item is plain as usual.
_crumb = raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0]
check('breadcrumb visible, TWO items only (Home link, current plain, NO "Service Areas" crumb)',
      '<a href="/">Home</a>' in _crumb and 'Water Damage Restoration Process in Fort Myers, FL</span>' in _crumb
      and 'Service Areas' not in _crumb)
check('breadcrumb current NOT a link', 'href="/how-it-works/"' not in _crumb)
check('address NOT in schema (lives on homepage #org only)', '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
check('closing CTA paragraph present verbatim (phone inside, one paragraph, NO heading above it)',
      'Water in the house right now? Call 239-356-3708, answered 24/7. Shut off the water, photograph it, and the first thing we do is ask what the water is.' in raw)
check('NO separate "Call 239-356-3708 \u00b7 Answered 24/7..." closing line (none in paste)',
      'Call 239-356-3708 \u00b7 Answered 24/7' not in raw)
check('NO trust strip (paste has no trust line — nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste — nothing invented)',
      'At a glance' not in raw)
check('NO separate intro section (single intro paragraph lives in the hero lede, like pages 1-6, 20, 21, 22, 23, 24, 25, 26, 27 and 28)',
      'intro-cta' not in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): a real
# Call button must appear right after the intro. On this page the intro is ONE
# paragraph and lives in the HERO as the lede, so the hero-cta button directly
# after it satisfies the rule (same as pages 1-6, 20, 21, 22, 23, 24, 25, 26, 27, 28).
_hero = raw.split('<p class="lede">', 1)[1].split('</section>', 1)[0]
check('intro Call button present right after intro paragraph in hero (btn-call, tel link, "Call 239-356-3708")',
      '<div class="hero-cta">' in _hero and '<a class="btn-call" href="tel:+12393563708">' in _hero
      and 'Call 239-356-3708' in _hero, 'hero block has no btn-call after lede')
check('intro paragraph is the lede (starts "Water damage restoration in Fort Myers follows one order")',
      'Water damage restoration in Fort Myers follows one order: stop the water, measure what is wet, agree the scope in writing, then dry to moisture readings.' in raw)
check('steps table present (9 rows, 3 cols)',
      all(x in raw for x in ['<td>1. The call</td><td>Give the address and say what you see</td>', '<td>2. Make it safe</td>', '<td>3. Map the water</td>', '<td>4. Scope in writing</td><td>Read it and decide</td>', '<td>5. Extract</td><td>Move small valuables</td>', '<td>6. Take out what cannot be saved</td>', '<td>7. Dry</td>', '<td>8. Confirm dry</td><td>Keep the paperwork</td>', '<td>9. Rebuild</td><td>Choose who does it</td><td>Nothing; rebuilding is your decision</td>']))
check('steps intro paragraph present', 'Nine steps, in this order. Steps 1 to 2 happen on the phone, step 3 is on site, and nothing beyond emergency water removal starts until you have the scope in writing.' in raw)
check('sub-label "The three kinds of water" present as BOLD LABEL (not a heading tag)',
      '<p><strong>The three kinds of water</strong></p>' in raw and '<h3>The three kinds of water</h3>' not in raw)
check('three-kinds bullets present (3)',
      all(x in raw for x in ['Clean: a supply line, a faucet or a tank. The least contaminated, until it sits.', 'Gray: a washer or dishwasher overflow. Contaminated enough that time matters.', 'Black: sewage and floodwater, even when it looks clear. Treated as contaminated from the start, and porous materials it touched usually come out.']))
check('sub-label "Dry in Place or Take Out? The Water Source Decides" present as BOLD LABEL (not a heading tag)',
      '<p><strong>Dry in Place or Take Out? The Water Source Decides</strong></p>' in raw and '<h3>Dry in Place or Take Out?' not in raw)
check('dry-in-place table present (3 rows, 3 cols)',
      all(x in raw for x in ['<td>Supply line, faucet or tank leak (clean)</td><td>Drywall, wood framing, tile, subfloor and cabinets, if caught early</td>', '<td>Washer or dishwasher overflow (gray)</td><td>Hard surfaces and solid wood, after cleaning</td>', '<td>Sewage or floodwater (black)</td><td>Hard, non-porous surfaces, after cleaning</td>']))
check('readings-make-the-call paragraph present', 'The readings make the final call on each item, not the table.' in raw)
check('daily-reading paragraph present', 'Every visit, moisture is checked at the same marked spots and compared with the dry reference for that material.' in raw)
check('humidity paragraph present', 'Outdoor air here is often as humid as the indoor air, so opening windows does not dry a house.' in raw)
check('who-fixes-what bullets present (3)',
      all(x in raw for x in ['The source: a plumber, roofer or HVAC technician repairs the pipe, roof or AC that caused the leak.', 'Mold that has already grown: a qualified Florida mold remediation company removes it.', 'Your claim: you file and manage it; the photos, readings and drying log support it. The insurance page covers the deadlines.']))
check('jobs bullets present (3)',
      all(x in raw for x in ['Emergency water removal takes standing water out first.', 'Structural drying covers steps 7 and 8 in detail.', 'Sewage cleanup and flood cleanup follow the same order but treat the water as contaminated from the start.']))
check('after-a-hurricane paragraph present', 'Waits across Lee County can be longer after a major storm, because every crew is busy at once.' in raw)

# ---------- schema ----------
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
check('exactly 1 JSON-LD block', len(re.findall(r'application/ld\+json', raw)) == 1)
schema = json.loads(m.group(1))
_sec = paste.split('## JSON-LD schema', 1)[1]
_json = _sec[_sec.index('{'):].rstrip()
if _json.endswith('```'):
    _json = _json[:-3].rstrip()
expected_schema = json.loads(_json)
check('schema == paste @graph verbatim (values)', schema == expected_schema)
check('schema nodes WebPage/BreadcrumbList/FAQPage — NO Service node (as pasted, none added)',
      [n.get('@type') for n in schema['@graph']] == ['WebPage', 'BreadcrumbList', 'FAQPage'])
check('schema FAQ 8 == visible 8', len(schema['@graph'][2]['mainEntity']) == 8)
check('schema BreadcrumbList has TWO items (Home > Water Damage Restoration Process in Fort Myers, FL)',
      len(schema['@graph'][1]['itemListElement']) == 2
      and [li['name'] for li in schema['@graph'][1]['itemListElement']] == ['Home', 'Water Damage Restoration Process in Fort Myers, FL'])
check('schema WebPage isPartOf #website',
      schema['@graph'][0]['isPartOf'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#website"})
check('schema WebPage HAS name (as pasted)',
      schema['@graph'][0].get('name') == 'Water Damage Restoration Process in Fort Myers, FL | 24/7')
check('schema WebPage has NO description (as pasted)', 'description' not in schema['@graph'][0])
check('schema FAQPage isPartOf #webpage (as pasted)',
      schema['@graph'][2].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/how-it-works/#webpage"})
def norm(s):
    return H.unescape(s).replace('\u2019', "'").replace('\u2018', "'").strip()
faq_ok = len(faq_html) == 8
for q, a in zip(schema['@graph'][2]['mainEntity'], faq_html):
    if norm(re.sub(r'<[^>]+>', '', q['name'])) != norm(q['name']) or norm(re.sub(r'<[^>]+>', '', a[1])) != norm(q['acceptedAnswer']['text']):
        faq_ok = False; print('  FAQ mismatch:', q['name'][:40])
check('visible FAQ text == schema text (8/8)', faq_ok, f'{len(faq_html)} items')

# ---------- links ----------
hrefs = re.findall(r'href="([^"]+)"', raw)
internal = [h for h in hrefs if h.startswith('/') and not h.startswith('//')]
known = {'/', '/water-removal/', '/drying/', '/sewage-cleanup/', '/ac-leak/', '/ceiling-leak/',
 '/condo-leak/', '/cast-iron-pipe/', '/vacant-home/', '/first-hour-checklist/', '/cost/',
 '/insurance/', '/burst-pipe/', '/mobile-home/', '/slab-leak/', '/flood-cleanup/',
 '/cape-coral/', '/lehigh-acres/', '/areas/', '/water-heater-leak/', '/appliance-leak/',
 '/floors/', '/cabinets/', '/commercial/', '/north-fort-myers/', '/fort-myers-beach/',
 '/estero/', '/bonita-springs/', '/how-it-works/', '/contact/', '/about/', '/#faq',
 '/favicon.svg'}
unknown = sorted(set(h for h in internal if h not in known and not h.startswith('/_astro/')))
check('all internal hrefs in known route set', not unknown, str(unknown))
check('0 self-links in <main> (no href="/how-it-works/")', 'href="/how-it-works/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/areas/', '/first-hour-checklist/'], str(main_internal))
# The 7 mentions are PLAIN TEXT per the standing rule — counted FROM THIS paste
# file only (grep-verified before building): the insurance page, the first-hour
# checklist, the service areas page, Emergency water removal, Structural drying,
# Sewage cleanup, flood cleanup. (Lowercase "emergency water removal" also occurs
# in the steps intro, step 4 and FAQ 4 as prose — plain text too, covered by the
# same 0-links gate.)
# owner order 2026-11-30 ~13:02 PKT: /areas/, /first-hour-checklist/ now linked (entries removed from the plain list below); the rest stay plain.
see_mentions = [
    ('the insurance page', '/insurance/'),
    ('emergency water removal', '/water-removal/'),
    ('structural drying', '/drying/'),
    ('sewage cleanup', '/sewage-cleanup/'),
    ('flood cleanup', '/flood-cleanup/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if slug and f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 5 mentions present as plain text, none linked', plain_ok)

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
