#!/usr/bin/env python3
"""Parse owner pastes from chat tool-output files, save verbatim, generate astro pages v4."""
import re, json, html, pathlib, glob

ROOT = pathlib.Path.home() / 'workspace/fort-myers-astro'
OUTS = sorted(glob.glob(str(pathlib.Path.home() / 'workspace/agents/83f13ee8-abd0-4195-bcc0-225e2251a340/tool-output/chat.read_messages*.txt')))

# extract user paste blocks: lines starting '> ' grouped, keep blocks starting URL:
pastes = {}
for f in OUTS:
    lines = pathlib.Path(f).read_text(errors='ignore').splitlines()
    block = []
    def flush(block):
        if block and block[0].startswith('URL: https://fortmyers'):
            url = block[0].split('URL: ')[1].strip()
            pastes[url] = block  # later files = newer reads, same content
    for ln in lines:
        if ln.startswith('> '):
            block.append(ln[2:])
        elif ln == '>':
            block.append('')
        else:
            flush(block); block = []
    flush(block)
print('pastes found:', sorted(pastes.keys()))

PAGES = {
 # url path: (astro file, paste file, schema file, breadcrumb, subsections)
 '/vacant-home-water-damage-fort-myers/': ('vacant-home-water-damage-fort-myers.astro','paste-vacant-home-v2-2026-12-26.md','vacant-home-fm-schema.json','Vacant & Seasonal Homes',set()),
 '/condo-water-damage-fort-myers/': ('condo-water-damage-fort-myers.astro','paste-condo-v2-2026-12-26.md','condo-fm-schema.json','Condo Water Damage',{'Ceiling Water Damage','Shared Walls','Floors, Cabinets and Closets'}),
 '/slab-leak-water-damage-fort-myers/': ('slab-leak-water-damage-fort-myers.astro','paste-slab-leak-v2-2026-12-26.md','slab-leak-fm-schema.json','Slab Leak Water Damage',set()),
 '/leak-water-damage-fort-myers/': ('leak-water-damage-fort-myers.astro','paste-leak-v3-2026-12-26.md','leak-water-damage-schema.json','Burst Pipe & Leak Cleanup',{'Dishwasher Leak Under the Cabinets','Refrigerator and Ice Maker Line Leak','Sink, Vanity and Toilet Supply Line Leaks','Shower and Tub Leaks Behind the Wall'}),
 '/water-removal-drying-fort-myers/': ('water-removal-drying-fort-myers.astro','paste-water-removal-drying-v3-2026-12-26.md','water-removal-drying-schema.json','Water Removal & Drying',{'Carpet and Pad','Tile and Grout','Wood Floors in Older Homes','Garages and Lanais','Shops, Offices and Restaurants','Mobile and Manufactured Homes'}),
 '/sewage-cleanup-fort-myers/': ('sewage-cleanup-fort-myers.astro','paste-sewage-v3-2026-12-26.md','sewage-cleanup-fm-schema.json','Sewage Cleanup',set()),
 '/mold-remediation-fort-myers/': ('mold-remediation-fort-myers.astro','paste-mold-v3-2026-12-26.md','mold-remediation-fm-schema.json','Mold Remediation',{'Mold on Drywall and Behind Baseboards','Mold in Closets and Bedrooms','Bathroom and Shower Mold','Mold Behind Kitchen Cabinets','Mold Around the AC Closet and Vents','Attic and Ceiling Mold'}),
 '/flood-storm-damage-fort-myers/': ('flood-storm-damage-fort-myers.astro','paste-flood-v3-2026-12-26.md','flood-storm-fm-schema.json','Flood & Storm Cleanup',{'Street, Canal and Surge Water','Rain Around Windows and Sliding Doors','Rain Blown in Under the Roof Edge','Flooded Garages'}),
 '/ceiling-water-damage-fort-myers/': ('ceiling-water-damage-fort-myers.astro','paste-ceiling-2026-12-26.md','ceiling-fm-schema.json','Ceiling Water Damage',{'Only When It Rains','All the Time, Rain or Shine','After Someone Showers or Flushes','On and Off, With No Pattern'}),
 '/service-areas/': ('service-areas.astro','paste-service-areas-v2-2026-12-26.md','service-areas-fm-schema.json','Service Areas',set()),
 '/contact/': ('contact.astro','paste-contact-v2-2026-12-26.md','contact-fm-schema.json','Contact',set()),
 '/privacy-policy/': ('privacy-policy.astro','paste-privacy-v2-2026-12-26.md',None,'Privacy Policy',set()),
}
# home paste saved only (diff applied separately)
HOME_URL = 'https://fortmyerswaterdamagerestoration.us/'

def esc(s): return html.escape(s, quote=False)
def linkify(s):
    s = esc(s)
    def sub(m):
        before, url = m.group(1), m.group(2)
        seg = re.split(r'(?<=[.!?]) |, ', before)[-1]
        words = seg.split()
        anchor = ' '.join(words[-5:]) if len(words) > 5 else seg
        prefix = before[:len(before)-len(anchor)]
        if url.startswith('https://fortmyerswaterdamagerestoration.us'):
            href = url.replace('https://fortmyerswaterdamagerestoration.us','') or '/'
            return f'{prefix}<a href="{href}">{anchor}</a>'
        return f'{prefix}<a href="{url}" target="_blank" rel="noopener">{anchor}</a>'
    return re.sub(r'([^\[\]]*?) \[(https?://[^\]]+)\]', sub, s)

def is_heading(line, nxt):
    if len(line) > 95 or line.endswith(('.', ',', ';', ':')): return False
    if line.startswith(('•','1.','2.','3.','4.','5.','6.','7.','Call 239','Phone:','Hours:','Address:','Last updated')): return False
    words = line.split()
    if len(words) < 2: return False
    caps = sum(1 for w in words if w[0].isupper() or w[0].isdigit())
    return caps / len(words) >= 0.55

for path, (astro, pastefile, schemafile, crumb, subs) in PAGES.items():
    url = 'https://fortmyerswaterdamagerestoration.us' + path
    block = pastes.get(url)
    if not block:
        print('MISSING PASTE', url); continue
    (ROOT / pastefile).write_text('\n'.join(block) + '\n')
    title = block[1].replace('Title: ',''); meta = block[2].replace('Meta: ','')
    i = 3
    if block[i].startswith('Note:'): i += 1
    h1 = block[i]; i += 1
    intro = block[i]; i += 1
    call_line = None
    if block[i].startswith('Call 239'):
        call_line = block[i]; i += 1
    trust = []
    while i < len(block) and block[i].startswith('• '):
        trust.append(block[i][2:]); i += 1
    body = [l for l in block[i:] if l.strip()]
    # existing images
    old = ''
    oldp = ROOT / 'src/pages' / astro
    if oldp.exists(): old = oldp.read_text()
    imgs = re.findall(r'<img[^>]+>', old)
    hero_img = imgs[0] if imgs else ''
    body_img = imgs[1] if len(imgs) > 1 else ''
    if path == '/ceiling-water-damage-fort-myers/':
        hero_img = '<img src="/images/ceiling-fm-hero.jpg" alt="Living room with collapsed ceiling and insulation brought down by water damage" width="960" height="720" fetchpriority="high" />'
        body_img = ''
    if path == '/privacy-policy/':
        hero_img = imgs[0] if imgs else ''; body_img = ''
    # split H1 accent: last 'in Fort Myers...' part
    m = re.match(r'^(.*?) (in Fort Myers.*|Around Fort Myers.*)$', h1)
    h1_html = f'{esc(m.group(1))} <span class="accent">{esc(m.group(2))}</span>' if m else esc(h1)
    # walk body
    sections = []  # list of html chunks grouped by H2
    cur = []
    faq_mode = False; faqs = []; faq_intro = None; closing = None
    j = 0
    def flush_cur():
        if cur: sections.append(list(cur)); cur.clear()
    while j < len(body):
        line = body[j]
        nxt = body[j+1] if j+1 < len(body) else ''
        if line.startswith('Call 239-356-3708') and j >= len(body) - 3:
            closing = (line, body[j+1] if j+1 < len(body) else ''); break
        if 'Questions' in line and is_heading(line, nxt) or line in ('Before You Call',):
            flush_cur(); faq_mode = True
            cur.clear(); cur.append(f'<div class="section-head"><h2>{esc(line)}</h2></div>')
            j += 1
            if j < len(body) and not body[j].endswith('?'):
                cur.append(f'<p>{linkify(body[j])}</p>'); j += 1
            cur.append('<div class="faq-list">')
            while j < len(body) and not (body[j].startswith('Call 239-356-3708') and j >= len(body)-3):
                q = body[j]; a = body[j+1] if j+1 < len(body) else ''
                faqs.append((q, re.sub(r' \[[^\]]+\]','',a)))
                cur.append(f'<div class="faq-item"><h3>{esc(q)}</h3><p>{linkify(a)}</p></div>')
                j += 2
            cur.append('</div>')
            flush_cur(); continue
        if line in subs:
            cur.append(f'<h3>{esc(line)}</h3>'); j += 1; continue
        if is_heading(line, nxt):
            flush_cur()
            cur.clear(); cur.append(f'<div class="section-head"><h2>{esc(line)}</h2></div>')
            j += 1; continue
        if line.startswith('• '):
            items = []
            while j < len(body) and body[j].startswith('• '):
                items.append(body[j][2:]); j += 1
            cur.append('<ul class="check-list">' + ''.join(f'<li>{linkify(x)}</li>' for x in items) + '</ul>')
            continue
        if re.match(r'^\d+\.\s', line):
            items = []
            while j < len(body) and re.match(r'^\d+\.\s', body[j]):
                items.append(re.sub(r'^\d+\.\s+','',body[j])); j += 1
            cur.append('<ol class="steps">' + ''.join(f'<li>{linkify(x)}</li>' for x in items) + '</ol>')
            continue
        cur.append(f'<p>{linkify(line)}</p>'); j += 1
    flush_cur()
    # assemble sections alternating paper/white, body image in 2nd section split
    sec_html = []
    for idx, chunk in enumerate(sections):
        cls = 'section--paper' if idx % 2 == 0 else 'section--white'
        inner = '\n      '.join(chunk)
        if idx == 1 and body_img:
            sec_html.append(f'  <section class="section {cls}"><div class="container split"><div>\n      {inner}\n    </div><figure class="figure">{body_img}</figure></div></section>')
        else:
            sec_html.append(f'  <section class="section {cls}"><div class="container">\n      {inner}\n    </div></section>')
    trust_html = ''
    if trust:
        trust_html = '\n  <section class="trust-strip" aria-label="What you get"><div class="container">' + ''.join(
            f'<div class="trust-item"><strong>{esc(t)}</strong></div>' for t in trust) + '</div></section>\n'
    closing_html = ''
    if closing:
        closing_html = f'''
  <section class="section section--dark closing"><div class="container">
    <div class="section-head section-head--center"><h2>{esc(closing[0])}</h2></div>
    <p>{linkify(closing[1])}</p>
    <a class="btn-call" href="tel:+12393563708">239-356-3708</a>
  </div></section>'''
    call_html = f'<p class="hero-call-line">{esc(call_line)}</p>' if call_line else ''
    robots = "\nconst robots = 'noindex';" if path == '/privacy-policy/' else ''
    robots_prop = ' robots={robots}' if path == '/privacy-policy/' else ''
    schema_import = f"import schemaRaw from '../data/{schemafile}?raw';" if schemafile else ''
    schema_slot = '  <Fragment slot="head"><script type="application/ld+json" set:html={schemaRaw}></script></Fragment>\n' if schemafile else ''
    extra = ''
    if path == '/contact/':
        extra = '''
  <section class="section section--white"><div class="container">
    <div class="map-wrap" data-chrome="true">
      <iframe title="Map: 3560 Work Dr, Fort Myers, FL 33916" src="https://www.google.com/maps?q=3560+Work+Dr,+Fort+Myers,+FL+33916&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
      <a class="map-link" href="https://www.google.com/maps?q=3560+Work+Dr,+Fort+Myers,+FL+33916" target="_blank" rel="noopener">Open in Google Maps</a>
    </div>
  </div></section>'''
    page = f"""---
import Layout from '../layouts/Layout.astro';
{schema_import}
// v4 owner paste {pastefile} verbatim (2026-12-26).
const title = {json.dumps(title)};
const description = {json.dumps(meta)};
const canonical = 'https://www.fortmyerswaterdamagerestoration.us{path}';{robots}
---
<Layout title={{title}} description={{description}} canonical={{canonical}}{robots_prop}>
{schema_slot}
  <section class="hero hero--inner-page">
    <div class="container hero-inner">
      <div>
        <p class="breadcrumb"><a href="/">Home</a><span class="crumb-sep" aria-hidden="true">›</span><span class="crumb-current">{esc(crumb)}</span></p>
        <h1>{h1_html}</h1>
        <p class="lede">{linkify(intro)}</p>
        {call_html}
        <div class="hero-cta"><a class="btn-call" href="tel:+12393563708">239-356-3708</a></div>
      </div>
      <figure class="hero-photo">{hero_img}</figure>
    </div>
  </section>
{trust_html}
{chr(10).join(sec_html)}{extra}{closing_html}
</Layout>
"""
    oldp.write_text(page)
    # schema FAQ regen
    if schemafile:
        sp = ROOT / 'src/data' / schemafile
        if sp.exists():
            data = json.loads(sp.read_text())
        else:
            data = json.loads((ROOT / 'src/data/slab-leak-fm-schema.json').read_text())
            s = json.dumps(data).replace('slab-leak-water-damage-fort-myers','ceiling-water-damage-fort-myers').replace('Slab Leak Water Damage','Ceiling Water Damage')
            data = json.loads(s)
        def walk(o):
            if isinstance(o, dict):
                if o.get('@type') == 'FAQPage':
                    o['mainEntity'] = [{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faqs]
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        if faqs: walk(data)
        sp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    print(path, 'faqs', len(faqs), 'sections', len(sections), 'trust', len(trust))

# home paste save
if HOME_URL in pastes:
    (ROOT / 'paste-home-v4-2026-12-26.md').write_text('\n'.join(pastes[HOME_URL]) + '\n')
    print('home paste saved')
