#!/usr/bin/env python3
"""Final 11-page site verifier (owner rebuild 2026-12-22, about/contact split).

Run after `npm run build`:  python3 qa/verify-final-10.py
Exit 0 = every gate passes. No network needed.

Gates: dist holds exactly the 11 owner pages + 3 legal; word-diff of each
owner page against its paste-*-2026-12-22.md (breadcrumb chrome excluded,
nothing else); title/meta/canonical match the paste; internal links all
resolve, no retired URL linked anywhere, no body self-links, no orphans;
JSON-LD parses, FAQ schema equals visible FAQ, homepage catalog = the 5
services, emergency guide carries Article; sitemap hierarchy = 11 locs
with lastmod 2026-12-22; llms.txt = 14 entries; robots allows all and
names the sitemap; middleware redirects unit-tested in Node (29 retired
URLs, slash + no-slash, query preserved, host rule, passthrough); one H1
per page; every image has alt text and the domain in EXIF; call buttons
carry the number only; legal pages noindex, owner pages indexable; no
free-estimate / credit / Sources / placeholder copy anywhere.
"""
import html as H
import json
import os
import re
import subprocess
import sys
from collections import Counter
from html.parser import HTMLParser

ROOT = __file__.rsplit('/qa/', 1)[0]
DIST = f'{ROOT}/dist'
DOMAIN = 'fortmyerswaterdamagerestoration.us'
PHONE = '239-356-3708'
failures = []


def check(name, ok, detail=''):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        failures.append(name)


PAGES = [  # (path, paste file or None for legal)
    ('/', 'paste-homepage-new-2026-12-22.md'),
    ('/leak-water-damage-fort-myers/', 'paste-leak-water-damage-2026-12-22.md'),
    ('/water-removal-drying-fort-myers/', 'paste-water-removal-drying-2026-12-22.md'),
    ('/sewage-cleanup-fort-myers/', 'paste-sewage-cleanup-2026-12-22.md'),
    ('/mold-remediation-fort-myers/', 'paste-mold-remediation-2026-12-22.md'),
    ('/flood-storm-damage-fort-myers/', 'paste-flood-storm-2026-12-22.md'),
    ('/water-damage-cost-insurance-fort-myers/', 'paste-cost-insurance-2026-12-22.md'),
    ('/service-areas/', 'paste-service-areas-2026-12-22.md'),
    ('/about/', 'SPLIT'),
    ('/contact/', 'SPLIT'),
    ('/water-damage-emergency-guide/', 'paste-emergency-guide-2026-12-22.md'),
    ('/privacy-policy/', None),
    ('/terms/', None),
    ('/disclaimer/', None),
]
RETIRED = ['burst-pipe', 'ac-leak', 'ceiling-leak', 'slab-leak', 'condo-leak',
           'mobile-home', 'appliance-leak', 'water-heater-leak', 'commercial',
           'vacant-home', 'water-removal', 'drying', 'floors', 'cabinets',
           'sewage-cleanup', 'cast-iron-pipe', 'flood-cleanup', 'insurance',
           'cost', 'first-hour-checklist', 'areas', 'cape-coral',
           'lehigh-acres', 'north-fort-myers', 'fort-myers-beach', 'estero',
           'bonita-springs', 'about-contact', 'how-it-works']


def dist_file(path):
    return f'{DIST}/index.html' if path == '/' else f'{DIST}{path}index.html'


# ---------- dist shape ----------
built = sorted('/' + os.path.relpath(os.path.join(dp, f), DIST).replace('index.html', '')
               for dp, _, fs in os.walk(DIST) for f in fs if f == 'index.html')
check('dist pages == 14 (11 owner + 3 legal)',
      built == sorted(p for p, _ in PAGES), f'built={len(built)}')

raw = {p: open(dist_file(p), encoding='utf-8').read() for p, _ in PAGES}


def tokens(text):
    text = H.unescape(text)
    for a, b in [('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'),
                 ('\u00b7', ' '), ('\u2022', ' '), ('\u2013', ' '), ('\u2014', ' ')]:
        text = text.replace(a, b)
    out = []
    for t in text.lower().split():
        t = t.strip('.,;:!?()[]{}"\'')
        if t:
            out.append(t)
    return out


class MainText(HTMLParser):
    """Visible text inside <main>, minus breadcrumb chrome and data-chrome."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = False
        self.stack = []          # (tag, skipped) for open elements in main
        self.out = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'main':
            self.in_main = True
            return
        if self.in_main and tag not in ('img', 'br', 'hr', 'input', 'meta', 'link'):
            skipped = (d.get('data-chrome') == 'true'
                       or 'breadcrumb' in d.get('class', '')
                       or tag in ('script', 'style')
                       or any(sk for _, sk in self.stack))
            self.stack.append((tag, skipped))

    def handle_endtag(self, tag):
        if tag == 'main':
            self.in_main = False
            self.stack = []
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.in_main and not any(sk for _, sk in self.stack):
            self.out.append(data)


# ---------- word-diff vs paste + title/meta/canonical ----------
for path, paste_name in PAGES:
    html_doc = raw[path]
    title = H.unescape(re.search(r'<title>(.*?)</title>', html_doc).group(1))
    desc = H.unescape(re.search(r'<meta name="description" content="(.*?)"', html_doc).group(1))
    canon = re.search(r'<link rel="canonical" href="(.*?)"', html_doc).group(1)
    check(f'{path} canonical', canon == f'https://{DOMAIN}{path}', canon)
    h1s = re.findall(r'<h1[ >]', html_doc)
    check(f'{path} exactly one H1', len(h1s) == 1, f'count={len(h1s)}')
    if paste_name is None:
        check(f'{path} legal noindex', 'content="noindex, follow"' in html_doc)
        continue
    check(f'{path} indexable (no robots meta)', 'name="robots"' not in html_doc)
    if paste_name == 'SPLIT':
        exp_title, exp_desc = {
            '/about/': ('About Fort Myers Water Damage Restoration Pros | Fort Myers, FL',
                        'We’re a local company in Fort Myers, and water damage is what we do. We dry homes, take out what’s ruined, clean up sewage and mold, and rebuild the rooms afterward.'),
            '/contact/': ('Contact a Fort Myers Water Damage Company | Open 24/7',
                          f'Call {PHONE} day or night for water damage in Fort Myers, FL. See how we work, what we’ll ask you and what happens after you call.'),
        }[path]
        check(f'{path} title (split)', title == exp_title, title)
        check(f'{path} meta (split)', desc == exp_desc)
        continue
    paste = open(f'{ROOT}/{paste_name}', encoding='utf-8').read()
    p_title = re.search(r'(?m)^Title tag\t(.*)$', paste).group(1).strip()
    p_desc = re.search(r'(?m)^Meta description\t(.*)$', paste).group(1).strip() \
        .replace('[PHONE]', PHONE)
    check(f'{path} title == paste', title == p_title, title)
    check(f'{path} meta == paste', desc == p_desc)
    body = paste.split('\n', 6)[6]           # drop name/Setting/URL/Title/Meta/H1 rows
    body = re.split(r'(?m)^\s*"?@context"?\s*:', body)[0].rstrip().rstrip('{')  # drop schema block
    body = body.replace('[PHONE]', PHONE)
    body = re.sub(r'\[Button: Call ' + PHONE + r'\]', PHONE, body)
    body = body.replace('[Button: Send Message]', 'Send Message')
    body = body.replace('[Form]', '')
    body = re.sub(r' \[LINK: [^\]]+\]', '', body)
    body = re.sub(r'(?m)^\d+\.\s+', '', body)   # ol markers are CSS counters
    expected = Counter(tokens(body))
    parser = MainText()
    parser.feed(html_doc)
    page = Counter(tokens(' '.join(parser.out)))
    inserted = page - expected
    removed = expected - page
    check(f'{path} word-diff vs paste (0 inserted / 0 removed)',
          not inserted and not removed,
          f'inserted={dict(list(inserted.items())[:8])} removed={dict(list(removed.items())[:8])}')

# combined about+contact word-diff vs the one owner paste: the only
# inserted words are the About H1, the About hero call button and the
# About closing call block (documented split deltas); nothing removed.
_paste = open(f'{ROOT}/paste-about-contact-2026-12-22.md', encoding='utf-8').read()
_body = _paste.split('\n', 6)[6]
_body = re.split(r'(?m)^\s*"?@context"?\s*:', _body)[0].rstrip().rstrip('{')
_body = _body.replace('[PHONE]', PHONE)
_body = re.sub(r'\[Button: Call ' + PHONE + r'\]', PHONE, _body)
_body = _body.replace('[Button: Send Message]', 'Send Message').replace('[Form]', '')
_body = re.sub(r' \[LINK: [^\]]+\]', '', _body)
_body = re.sub(r'(?m)^\d+\.\s+', '', _body)
_expected = Counter(tokens(_body))
_page = Counter()
for _p in ('/about/', '/contact/'):
    _parser = MainText(); _parser.feed(raw[_p])
    _page += Counter(tokens(' '.join(_parser.out)))
_inserted = _page - _expected
_removed = _expected - _page
_documented = Counter(tokens(
    'About Our Fort Myers Water Damage Company ' + PHONE +
    ' Call Us ' + PHONE + ' Phone: ' + PHONE +
    ' Hours: Open 24 hours, 7 days a week'
    ' Service area: Fort Myers, Florida and nearby communities'))
check('about+contact combined word-diff vs paste (only documented split deltas, 0 removed)',
      _inserted == _documented and not _removed,
      f'inserted={dict(_inserted)} removed={dict(list(_removed.items())[:8])}')

# ---------- links ----------
all_hrefs = {}
for path, _ in PAGES:
    all_hrefs[path] = re.findall(r'href="(/[^"]*)"', raw[path])
valid = {p for p, _ in PAGES}
broken = [(p, h) for p, hs in all_hrefs.items() for h in hs
          if h.split('#')[0] and h.split('#')[0] not in valid
          and not h.startswith(('/images/', '/_astro/'))
          and h not in ('/favicon.svg',)]
check('internal links resolve (0 broken)', not broken, str(broken[:6]))
retired_linked = [(p, h) for p, hs in all_hrefs.items() for h in hs
                  if h.strip('/') in RETIRED]
check('no retired URL linked anywhere', not retired_linked, str(retired_linked[:6]))

for path, _ in PAGES:
    main = raw[path].split('<main', 1)[1].split('</main>', 1)[0]
    main = re.sub(r'<p class="breadcrumb">.*?</p>', '', main, flags=re.S)
    self_links = [h for h in re.findall(r'href="(/[^"]*)"', main)
                  if h.split('#')[0] == path]
    check(f'{path} no body self-links', not self_links, str(self_links))

inbound = Counter()
for path, hs in all_hrefs.items():
    for h in set(x.split('#')[0] for x in hs):
        if h in valid and h != path:
            inbound[h] += 1
orphans = [p for p, _ in PAGES if inbound[p] == 0]
check('no orphan pages', not orphans, str(orphans))

# ---------- schema ----------
for path, _ in PAGES:
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>',
                        raw[path], re.S)
    if path in ('/privacy-policy/', '/terms/', '/disclaimer/'):
        check(f'{path} no JSON-LD (legal, by design)', not blocks)
        continue
    try:
        graphs = [json.loads(b) for b in blocks]
        ok = True
    except json.JSONDecodeError as e:
        graphs, ok = [], False
        print('   ', e)
    check(f'{path} JSON-LD parses', ok and bool(blocks), f'blocks={len(blocks)}')
    blob = json.dumps(graphs)
    stale = [r for r in RETIRED if f'{DOMAIN}/{r}/' in blob]
    check(f'{path} schema has no retired URLs', not stale, str(stale))
    # FAQ schema == visible FAQ
    faq_nodes = [n for g in graphs for n in g.get('@graph', [g])
                 if n.get('@type') == 'FAQPage']
    visible = [(H.unescape(re.sub(r'<[^>]+>', '', q)).strip(),
                H.unescape(re.sub(r'<[^>]+>', '', a)).strip())
               for q, a in re.findall(
                   r'<div class="faq-item">\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>\s*</div>',
                   raw[path], re.S)]
    if faq_nodes:
        schema_faq = [(e['name'], e['acceptedAnswer']['text'])
                      for e in faq_nodes[0]['mainEntity']]
        check(f'{path} FAQ schema == visible ({len(visible)} Q&A)',
              schema_faq == visible)
    elif visible:
        check(f'{path} visible FAQ has schema', False, f'{len(visible)} visible, no FAQPage')

home_schema = json.loads(re.search(
    r'<script type="application/ld\+json">(.*?)</script>', raw['/'], re.S).group(1))
catalogs = [n['hasOfferCatalog']['itemListElement']
            for n in home_schema['@graph'] if 'hasOfferCatalog' in n]
check('homepage schema catalog = 5 services (both nodes)',
      len(catalogs) == 2 and all(len(c) == 5 for c in catalogs),
      f'nodes={len(catalogs)} sizes={[len(c) for c in catalogs]}')
guide_schema = json.loads(re.search(
    r'<script type="application/ld\+json">(.*?)</script>',
    raw['/water-damage-emergency-guide/'], re.S).group(1))
types = [n.get('@type') for n in guide_schema['@graph']]
check('emergency guide schema Article + Breadcrumb + FAQ',
      types == ['Article', 'BreadcrumbList', 'FAQPage'], str(types))

# ---------- sitemap / llms / robots ----------
locs = []
for name in ('sitemap-pages.xml', 'sitemap-services.xml', 'sitemap-guides.xml'):
    xml = open(f'{DIST}/{name}', encoding='utf-8').read()
    locs += re.findall(r'<loc>(.*?)</loc>', xml)
    check(f'{name} lastmod all 2026-12-22',
          set(re.findall(r'<lastmod>(.*?)</lastmod>', xml)) == {'2026-12-22'})
check('sitemap hierarchy = 11 indexed locs',
      sorted(locs) == sorted(f'https://{DOMAIN}{p}' for p, _ in PAGES[:11]),
      f'locs={len(locs)}')
index_xml = open(f'{DIST}/sitemap.xml', encoding='utf-8').read()
check('sitemap index lists the 3 sub-sitemaps',
      index_xml.count('<sitemap>') == 3 and 'sitemap-areas' not in index_xml)
llms = open(f'{DIST}/llms.txt', encoding='utf-8').read()
check('llms.txt = 14 entries', llms.count('- [') == 14, f"count={llms.count('- [')}")
llms_urls = re.findall(r'\((https://[^)]+)\)', llms)
check('llms.txt URLs == 14 pages',
      sorted(llms_urls) == sorted(f'https://{DOMAIN}{p}' for p, _ in PAGES))
robots = open(f'{DIST}/robots.txt', encoding='utf-8').read()
check('robots allows all + sitemap line',
      'User-agent: *\nAllow: /' in robots
      and f'Sitemap: https://{DOMAIN}/sitemap.xml' in robots
      and 'Disallow' not in robots)

# ---------- redirects, unit-tested in Node ----------
node_test = r"""
import { onRequest } from './functions/_middleware.js';
const retired = JSON.parse(process.argv[2]);
let fails = 0;
async function hit(url) {
  let passed = false;
  const res = await onRequest({ request: new Request(url),
    next: () => { passed = true; return new Response('ok'); } });
  return { status: res.status, location: res.headers.get('location'), passed };
}
for (const [old, target] of Object.entries(retired)) {
  for (const variant of [old + '/', old, old + '/?utm=x']) {
    const r = await hit('https://fortmyerswaterdamagerestoration.us' + variant);
    const want = 'https://fortmyerswaterdamagerestoration.us' + target +
                 (variant.includes('?') ? '?utm=x' : '');
    if (r.status !== 301 || r.location !== want) {
      console.log('FAIL', variant, r.status, r.location, 'want', want); fails++;
    }
  }
  // non-canonical host on a retired URL: still one hop to the apex target
  const r = await hit('https://preview.pages.dev' + old + '/');
  if (r.location !== 'https://fortmyerswaterdamagerestoration.us' + target) {
    console.log('FAIL host+retired', old, r.location); fails++;
  }
}
const host = await hit('https://www.fortmyerswaterdamagerestoration.us/service-areas/?a=1');
if (host.location !== 'https://fortmyerswaterdamagerestoration.us/service-areas/?a=1') {
  console.log('FAIL host rule', host.location); fails++;
}
const live = await hit('https://fortmyerswaterdamagerestoration.us/service-areas/');
if (!live.passed) { console.log('FAIL passthrough'); fails++; }
console.log(fails === 0 ? 'REDIRECTS-OK' : 'REDIRECTS-FAILED ' + fails);
"""
mw = open(f'{ROOT}/functions/_middleware.js', encoding='utf-8').read()
retired_map = dict(re.findall(r"'(/[^']+)': '(/[^']*)'", mw))
check('middleware retired map = 29 entries', len(retired_map) == 29,
      f'count={len(retired_map)}')
check('middleware targets are all live pages',
      all(t in valid for t in retired_map.values()))
with open('/tmp/fm-redirect-test.mjs', 'w') as f:
    f.write(node_test.replace('./functions/_middleware.js',
                              f'{ROOT}/functions/_middleware.js'))
proc = subprocess.run(['node', '/tmp/fm-redirect-test.mjs', json.dumps(retired_map)],
                      capture_output=True, text=True)
check('redirects unit test (29 URLs x slash/no-slash/query + host + passthrough)',
      'REDIRECTS-OK' in proc.stdout, (proc.stdout + proc.stderr).strip()[:300])

# ---------- images, buttons, banned copy ----------
imgs = []
for path, _ in PAGES:
    imgs += [(path, m) for m in re.findall(r'<img [^>]+>', raw[path])]
no_alt = [(p, i[:80]) for p, i in imgs
          if not re.search(r'alt="[^"]+"', i)]
check(f'all {len(imgs)} images have alt text', not no_alt, str(no_alt[:3]))
from PIL import Image
bad_exif = []
for f in sorted(os.listdir(f'{DIST}/images')):
    desc = Image.open(f'{DIST}/images/{f}').getexif().get(270, '')
    if desc != DOMAIN:
        bad_exif.append((f, desc))
check('EXIF ImageDescription = domain on every shipped image',
      not bad_exif, str(bad_exif[:4]))
buttons = [H.unescape(re.sub(r'<[^>]+>', '', b)).strip()
           for p, _ in PAGES
           for b in re.findall(r'<a class="btn-call[^"]*"[^>]*>(.*?)</a>', raw[p], re.S)]
check(f'call buttons carry the number only ({len(buttons)} buttons)',
      all(b == PHONE for b in buttons), str([b for b in buttons if b != PHONE][:4]))
whole = '\n'.join(raw.values()).lower()
for phrase in ('free estimate', 'photo:', 'sources', 'placeholder', 'lorem',
               'being sourced', 'photo slot', 'hero-rings', 'class="wave',
               'hero-badge'):
    check(f'no "{phrase}" in built output', phrase not in whole)
prices = sorted(set(re.findall(r'\$[\d,]+\d', '\n'.join(raw.values()))))
# $10,000 is owner copy on the mold page (Florida DFS mold limit), verbatim
# from the paste; anything else would be an invented price.
check('no generator meta / framework comments in output',
      'name="generator"' not in whole and '<!--' not in whole)
check('no invented prices ($10,000 DFS limit is paste copy)',
      prices == ['$10,000'], str(prices))

# one photo, one page: no image file serves two pages (srcset/schema
# repeats on the same page do not count)
img_pages = {}
for path, _ in PAGES:
    for src in set(re.findall(r'/images/[A-Za-z0-9@._-]+\.jpg', raw[path])):
        img_pages.setdefault(src, []).append(path)
reused = {k: v for k, v in img_pages.items() if len(v) > 1}
check('no image reused across pages', not reused, str(reused))
check('no framework cid attributes in output', 'data-astro-cid' not in whole)

print()
if failures:
    print(f'FAILED: {len(failures)} gate(s): {failures}')
    sys.exit(1)
print('ALL GATES PASS')
