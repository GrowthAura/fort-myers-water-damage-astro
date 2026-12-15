#!/usr/bin/env python3
"""Cost verifier: word-diff vs paste, schema, structure, contrast, links.
Run: python3 qa/verify-cost.py  (from ~/workspace/fort-myers-astro)
Exit 0 = all gates pass, 1 = defect found. No network needed.
"""
import json, re, sys, html as H
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
PASTE = f'{ROOT}/paste-cost-2026-11-30.md'
DIST = f'{ROOT}/dist/cost/index.html'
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
content = paste.split('## H1:', 1)[1].split('## JSON-LD schema', 1)[0]
content = content.replace('## H1:', '')
content = re.sub(r'(?m)^## H2: ', ' ', content)
content = re.sub(r'(?m)^## FAQ$', ' ', content)  # paste-structure marker, not copy
# The "## Final CTA (heading label only - do NOT render; see header note)" line is
# a paste-structure marker, not copy: strip the whole line (it contains "cta",
# "heading", "label", "render", "note" - none of them paste words).
content = re.sub(r'(?m)^## Final CTA.*$', ' ', content)
content = content.replace('|', ' ').replace('\u2022', ' ')
content = re.sub(r'(?m)^\s*\d+\.\s*', ' ', content)
expected = Counter(tokens(content))
# EYEBROW CUT (owner order 2026-11-30 ~12:57 PKT: cut the line below the
# breadcrumbs and above the H1, all over the site): the <p class="eyebrow">
# line was removed from every hero. Its words are paste words, so subtract
# the eyebrow's tokens from expected once — the rendered page no longer
# carries them, and word-diff must stay 0 (chrome exclusion, same pattern
# as the breadcrumb exclusions).
EYEBROW_TOKENS = Counter(tokens("Water damage restoration estimate in Fort Myers"))


# ---------- page words from <main> (excluding [data-chrome]) ----------
raw = open(DIST, encoding='utf-8').read()
plain = re.sub(r'</?strong>', '', raw)  # bold-stripped view for un-bolded list checks

# BREADCRUMB CHROME EXCLUSION (documented, not a paste change): the paste body
# contains NO standalone word "home" (only "house", "homeowners") - verified
# programmatically on the content tokens (count 0, gate below) - so the
# breadcrumb's "Home" nav label is site chrome, the same kind of navigation
# chrome as the header brand and footer, which sit outside <main> and are
# excluded by design. The breadcrumb paragraph is stripped from the word-diff
# input ONLY; the breadcrumb itself is still verified visible (gates below) and
# its current-item text is paste words (it duplicates the H1 words). Same
# documented exclusion as page 14 /water-heater-leak/.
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
check('breadcrumb "Home" is NOT a paste word (count 0 - exclusion applies, like page 14)', expected.get('home', 0) == 0, f"count {expected.get('home', 0)}")
check('0 em/en dashes in dist page', '\u2014' not in raw and '\u2013' not in raw)
check('no byline words: no "sheza" anywhere', 'sheza' not in raw.lower())
check('no "page tags" anywhere', 'page tags' not in raw.lower())
check('no date line "nov 30, 2026" anywhere', 'nov 30, 2026' not in raw.lower())

# ---------- structure ----------
check('H1 == 1', len(re.findall(r'<h1[ >]', raw)) == 1, f"found {len(re.findall(r'<h1[ >]', raw))}")
check('H2 == 8 (7 content + FAQ; NO closing H2 - "Call-to-Action" label never rendered)', len(re.findall(r'<h2[ >]', raw)) == 8, f"found {len(re.findall(r'<h2[ >]', raw))}")
check('H3 == 18 (10 FAQ + 8 chrome)', len(re.findall(r'<h3[ >]', raw)) == 18, f"found {len(re.findall(r'<h3[ >]', raw))}")
check('title 58 chars', '<title>Water Damage Restoration Estimate in Fort Myers, FL | 24/7</title>' in raw
      and len('Water Damage Restoration Estimate in Fort Myers, FL | 24/7') == 58)
check('meta description present (151 chars)', "Water damage restoration estimate in Fort Myers: what goes into it, what to ask a restoration company, and how insurance fits. Call 239-356-3708, 24/7." in raw
      and len("Water damage restoration estimate in Fort Myers: what goes into it, what to ask a restoration company, and how insurance fits. Call 239-356-3708, 24/7.") == 151)
check('canonical /cost/', '<link rel="canonical" href="https://fortmyerswaterdamagerestoration.us/cost/"' in raw)
check('lang en-US', '<html lang="en-US">' in raw)
check('FAQ items visible == 10', len(re.findall(r'class="faq-item"', raw)) == 10)
check('no <details> accordion anywhere', '<details' not in raw)
faq_html = re.findall(r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>', raw, re.S)
check('no links inside FAQ answers', len(faq_html) == 10 and not any('<a ' in a for _, a in faq_html))
check('FAQ H2 is literally "Frequently Asked Questions" as pasted', '<h2>Frequently Asked Questions</h2>' in raw)
check('tables == 2 (three-sizes 3x3 + same-leak 3x3)', len(re.findall(r'<table>', raw)) == 2, f"found {len(re.findall(r'<table>', raw))}")
check('same-leak table has EMPTY first header cell (as pasted, no label invented)', '<th scope="col"></th>' in raw)
check('numbered lists == 1 (questions-to-ask 8 steps)', len(re.findall(r'<ol class="steps">', raw)) == 1, f"found {len(re.findall(r'<ol class=\"steps\">', raw))}")
main_html = raw.split('<main', 1)[1].split('</main>', 1)[0]
check('bullet lists in <main> == 3 (what-goes-into 4 + line-items 7 + what-that-means 5)', len(re.findall(r'<ul>', main_html)) == 3, f"found {len(re.findall(r'<ul>', main_html))}")
check('breadcrumb visible (Home link, current plain)', '<a href="/">Home</a>' in raw and 'Water Damage Restoration Estimate in Fort Myers, FL</span>' in raw)
check('breadcrumb current NOT a link', 'href="/cost/"' not in raw.split('<p class="breadcrumb">', 1)[1].split('</p>', 1)[0])
check('address NOT in schema (lives on homepage #org only)', '"address"' not in raw.split('application/ld+json')[1].split('</script>')[0])
check('footer address still exactly once', raw.count('3560 Work Dr, Fort Myers, FL 33916, USA') == 1)
# "Call-to-Action" heading is a paste-structure label, NEVER rendered (owner's
# standing rule 2026-11-30 ~03:13 PKT). The closing CTA is just the paragraph +
# Call button in the closing band.
check('NO "Call-to-Action" heading rendered anywhere (structure label, never visible)',
      '<h2>Call-to-Action</h2>' not in raw and 'Call-to-Action' not in raw)
check('closing CTA paragraph present verbatim (phone inside, one paragraph)',
      'Want the scope for your building, not an average? Call 239-356-3708, answered 24/7. We&rsquo;ll read the building, tell you which size of job it is, and put the reasons next to every line.' in raw)
check('NO separate "Call 239-356-3708 \u00b7 Answered 24/7..." closing line (none in paste)',
      'Call 239-356-3708 \u00b7 Answered 24/7' not in raw)
check('NO trust strip (paste has no trust line - nothing invented)',
      'trust-strip' not in raw and 'class="trust-item"' not in raw)
check('NO "At a glance" table (none in paste - nothing invented)',
      'At a glance' not in raw)
check('NO separate intro section (ONE intro paragraph lives in the hero as the lede)',
      'intro-cta' not in raw)
check('intro paragraph present once, in the hero lede',
      raw.count('Every water damage job is estimated from your building, not from a menu.') == 1
      and '<p class="lede">Every water damage job is estimated from your building, not from a menu.' in raw)
# CALL-BUTTON-AFTER-INTRO RULE (owner's standing order 2026-11-30 ~02:54 PKT): on
# this page the single intro paragraph IS the hero lede, so the hero-cta Call
# button directly after it satisfies the rule - gated here, no second button.
_hero = raw.split('<section class="hero', 1)[1].split('</section>', 1)[0]
check('intro Call button directly follows the intro paragraph in the hero (btn-call, tel link)',
      '<p class="lede">Every water damage job' in _hero
      and _hero.index('<a class="btn-call" href="tel:+12393563708">') > _hero.index('Every water damage job is estimated')
      and 'Call 239-356-3708' in _hero)
check('what-goes-into bullets present (4: type of water / how far it spread / equipment and time / rebuild)',
      all(x in raw for x in ['<strong>Type of water.</strong>', '<strong>How far it spread.</strong>', '<strong>Equipment and time.</strong>', '<strong>Rebuild.</strong>']))
check('slab-humid paragraph present', 'Locally, slab floors and humid air push the second and third items up. Water settles under cabinets and baseboards and has nowhere to drain, and wet materials do not dry on their own in damp air.' in raw)
check('three-sizes table present (3 rows: contained / spread / major)',
      all(x in raw for x in ['<td>Contained</td>', '<td>Spread</td>', '<td>Major</td>']))
check('exact-amount paragraph present', 'The exact amount depends on the readings in your building, which is why a phone number cannot give you a reliable figure and a visit can. Call and we will tell you which row you are in.' in raw)
check('same-leak intro present', 'Take a dishwasher line that lets go in a kitchen. The estimate depends almost entirely on when anyone found it. See <a href="/burst-pipe/">appliance leaks</a> for how these start.' in raw)
check('same-leak rows present (what got wet / what happens / what the estimate lists)',
      all(x in raw for x in ['<td>What got wet</td>', '<td>What happens</td>', '<td>What the estimate lists</td>']))
check('rate paragraph present', 'Nothing about the rate changed between the two columns. The amount of wet building did.' in raw)
check('line-items bullets present (7: response / moisture / drying equipment / removal / containment / cleaning / rebuild)',
      all(x in raw for x in ['<strong>Emergency response and extraction.</strong>', '<strong>Moisture inspection and mapping.</strong>', '<strong>Drying equipment.</strong>', '<strong>Removal of materials.</strong>', '<strong>Containment.</strong>', '<strong>Cleaning and antimicrobial treatment.</strong>', '<strong>Rebuild.</strong>']))
check('insurers paragraph present', 'Insurers tend to question lines they cannot verify, which is why readings, photos and a drying log belong with every estimate.' in raw)
check('questions steps present, plain text (8 - un-bolded per owner order 2026-11-30)',
      all(x in plain for x in ['What is the drying goal, and how will you prove it was reached?',
      'Will you take readings every day and share them with me?',
      'Why is each material coming out, and what do the readings say about it?',
      'How much equipment are you setting, and why that amount?',
      'Are the emergency work and the rebuild estimated separately?',
      'What am I signing, and does it do anything beyond authorizing the work?',
      'Who will speak to my insurance company? (It should be you, first.)',
      'How will you tell me if the scope changes, and will it be in writing before extra work starts?']))
check('watch-for-pressure paragraph present', 'Watch for pressure to sign on the spot, a document that signs over your insurance benefits, no moisture readings, or a vague &ldquo;we&rsquo;ll see when we get in there.&rdquo;' in raw)
check('estimate-can-change paragraph present', 'Water is rarely only where it shows. Once walls are metered and flooring is lifted, the readings sometimes find wet insulation, a wet wall base or water under a floor that looked fine.' in raw)
check('florida-insurance paragraph present', 'For property policies issued or renewed on or after January 1, 2023, Florida bars policyholders from assigning post-loss benefits to a contractor.' in raw)
check('"What that means in practice:" lead-in present', '<strong>What that means in practice:</strong>' in raw)
# tag-tolerant: the linked phrase below now carries an <a> tag (owner order 2026-11-30)
check('what-that-means bullets present (5: you contract / first call / photos and readings / deductible / flood water)',
      all(x in re.sub(r'<[^>]+>', '', raw) for x in ['You are the one who contracts for the work, so read what you sign.',
      'Florida&rsquo;s Chief Financial Officer advises against letting a contractor do it for you.',
      'Photos, daily readings and a written timeline are what carry the claim',
      'Check your policy for its deductible, and for any separate deductible that applies to storm losses.',
      'Standard homeowners policies generally do not cover flood water. See flood cleanup for how storm water is handled, and insurance and water damage claims for the rest of the claim process.']))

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
check('schema FAQ 10 == visible 10', len(schema['@graph'][3]['mainEntity']) == 10)
check('schema BreadcrumbList has item on both ListItems',
      all('item' in li for li in schema['@graph'][1]['itemListElement']))
check('schema references homepage #org and #website',
      schema['@graph'][2]['provider'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#org"}
      and schema['@graph'][0]['isPartOf'] == {"@id": "https://fortmyerswaterdamagerestoration.us/#website"})
check('schema WebPage HAS name (as pasted)',
      schema['@graph'][0].get('name') == 'Water Damage Restoration Estimate in Fort Myers, FL | 24/7')
check('schema WebPage has NO description (as pasted)', 'description' not in schema['@graph'][0])
check('schema Service has NO description (as pasted)', 'description' not in schema['@graph'][2])
check('schema Service has NO mainEntityOfPage (as pasted)', 'mainEntityOfPage' not in schema['@graph'][2])
check('schema Service serviceType is "Water damage restoration estimate and scope" (as pasted)',
      schema['@graph'][2].get('serviceType') == 'Water damage restoration estimate and scope')
check('schema Service keeps url (as pasted)',
      schema['@graph'][2].get('url') == 'https://fortmyerswaterdamagerestoration.us/cost/')
check('schema FAQPage isPartOf #webpage (as pasted)',
      schema['@graph'][3].get('isPartOf') == {"@id": "https://fortmyerswaterdamagerestoration.us/cost/#webpage"})
cities = [c['name'] for c in schema['@graph'][2]['areaServed']]
check('schema areaServed has all 7 cities incl. Fort Myers Beach',
      len(cities) == 7 and 'Fort Myers Beach' in cities, str(cities))
def norm(s):
    return H.unescape(s).replace('\u2019', "'").replace('\u2018', "'").strip()
faq_ok = len(faq_html) == 10
for q, a in zip(schema['@graph'][3]['mainEntity'], faq_html):
    if norm(re.sub(r'<[^>]+>', '', q['name'])) != norm(q['name']) or norm(re.sub(r'<[^>]+>', '', a[1])) != norm(q['acceptedAnswer']['text']):
        faq_ok = False; print('  FAQ mismatch:', q['name'][:40])
check('visible FAQ text == schema text (10/10)', faq_ok, f'{len(faq_html)} items')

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
check('0 self-links in <main> (no href="/cost/")', 'href="/cost/"' not in main_html)
main_internal = sorted(set(h for h in re.findall(r'href="([^"]+)"', main_html) if h.startswith('/') and not h.startswith('//')))
# owner order 2026-11-30 ~13:02 PKT: body links are the breadcrumb + the 2 intended links below.
check('body links in <main> are exactly the intended 2 + breadcrumb (owner order 2026-11-30 ~13:02 PKT)', main_internal == ['/', '/burst-pipe/', '/flood-cleanup/'], str(main_internal))  # appliance-leak merged into burst-pipe 2026-12-15
# The 5 "See X" / "see ..." mentions are PLAIN TEXT per the standing rule - flag if any got linked.
# owner order 2026-11-30 ~13:02 PKT: /, /flood-cleanup/ now linked (entries removed from the plain list below); the rest stay plain.
see_mentions = [
    ('as described in water removal', '/water-removal/'),
    ('the method behind structural drying', '/drying/'),
    ('insurance and water damage claims', '/insurance/'),
]
plain_ok = True
stripped_main = re.sub(r'<[^>]+>', '', main_html).lower()  # lowercased: "See ..." starts sentences
for text, slug in see_mentions:
    if text not in stripped_main:
        plain_ok = False; print('  mention missing as plain text:', text)
    if f'href="{slug}"' in main_html:
        plain_ok = False; print('  mention LINKED (must stay plain):', text, slug)
check('all 3 "See X" mentions present as plain text, none linked', plain_ok)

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
