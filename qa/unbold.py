#!/usr/bin/env python3
"""Un-bold over-bolded lines (owner order 2026-11-30 ~06:15 PKT).

Rule (from the brief):
  UN-BOLD in <li>: (a) strong covering the WHOLE bullet line (nothing but
  punctuation/whitespace follows </strong> before </li>), any length;
  (b) lead-in strong longer than 45 chars (a whole sentence/clause bold).
  KEEP: short lead-ins (<=45 chars), <p> sub-label paragraphs
  ("At a glance", "What we do", ...), trust-strip / hero-badge labels
  ("Answered 24/7", ...), table headers, FAQ questions, step numbers.
Words are unchanged - only the <strong> wrapping comes off.

Classification is done on dist/ (rendered HTML, authoritative), then each
flagged instance is mapped back to its src/pages/*.astro file by exact
inner-text match and unwrapped there.
"""
import re, glob, html, os

ROOT = os.path.dirname(os.path.abspath(__file__)) + "/.."
os.chdir(ROOT)

def li_remainder(main, m):
    """Text (tags stripped) between </strong> and the matching </li>,
    at the same nesting depth. Returns None if no enclosing <li>."""
    before = main[:m.start()]
    opens = list(re.finditer(r'<li[ >]', before))
    if not opens:
        return None
    # depth-aware scan from the <li> start
    start = opens[-1].start()
    depth = 0
    pos = start
    end = None
    for t in re.finditer(r'</?li[ >]', main[start:]):
        if t.group(0).startswith('</'):
            depth -= 1
            if depth == 0:
                end = start + t.start()
                break
        else:
            depth += 1
    if end is None or end <= m.start():
        return None  # the nearest <li> already closed before this <strong>:
        # the strong sits in a <p>/label after the list, NOT inside an <li>
    seg = main[m.end():end]
    return re.sub(r'<[^>]+>', '', seg).strip()

flagged = []   # (slug, inner_html, inner_text, kind)
for f in sorted(glob.glob('dist/*/index.html') + ['dist/index.html']):
    slug = f.replace('dist/', '')
    slug = 'home' if slug == 'index.html' else slug.replace('/index.html', '')
    html_text = open(f).read()
    m = re.search(r'<main[^>]*>(.*)</main>', html_text, re.S)
    main = m.group(1) if m else html_text
    for mm in re.finditer(r'<(strong|b)>(.*?)</\1>', main, re.S):
        inner = mm.group(2)
        txt = re.sub(r'<[^>]+>', '', inner).strip()
        rem = li_remainder(main, mm)
        if rem is None:
            continue  # not in an <li>: label/badge -> keep
        if rem == '' or re.fullmatch(r'[.,;:!?)\]]*', rem):
            kind = 'whole-line'
        elif len(txt) > 45:
            kind = 'long-lead'
        else:
            continue  # short lead-in -> keep
        flagged.append((slug, inner, txt, kind))

print(f"flagged to un-bold: {len(flagged)}")
from collections import Counter
print(Counter(k for _, _, _, k in flagged))

SRC = {'home': 'src/pages/index.astro'}
changes = []   # (slug, src_line, kind, text)
unmatched = []
multi = []
for slug, inner, txt, kind in flagged:
    src = SRC.get(slug, f'src/pages/{slug}.astro')
    if not os.path.exists(src):
        unmatched.append((slug, 'no src file', txt))
        continue
    content = open(src).read()
    needle = f'<strong>{inner}</strong>'
    n = content.count(needle)
    if n == 0:
        # try entity-unescaped variant both ways
        inner2 = html.unescape(inner)
        needle2 = f'<strong>{inner2}</strong>'
        n2 = content.count(needle2)
        if n2 == 1:
            needle = needle2
            n = 1
        elif n2 > 1:
            multi.append((slug, txt, n2))
            continue
        else:
            unmatched.append((slug, src, txt))
            continue
    if n > 1:
        # disambiguate with following context from dist is complex; record and skip
        multi.append((slug, txt, n))
        continue
    line_no = content[:content.index(needle)].count('\n') + 1
    inner_plain = needle[len('<strong>'):-len('</strong>')]
    content = content.replace(needle, inner_plain, 1)
    open(src, 'w').write(content)
    changes.append((slug, line_no, kind, txt))

print(f"changed: {len(changes)}")
print(f"unmatched: {len(unmatched)}")
for u in unmatched[:20]:
    print("  UNMATCHED:", u)
print(f"ambiguous (multi-occurrence): {len(multi)}")
for u in multi[:20]:
    print("  MULTI:", u)

with open('qa/bold-changes.md', 'w') as fh:
    fh.write("# Bold fix — changed instances (owner order 2026-11-30 ~06:15 PKT)\n\n")
    fh.write("Rule: un-bold whole bullet lines + lead-ins over 45 chars. Words unchanged; only <strong> wrapping removed.\n\n")
    fh.write(f"Total un-bolded: {len(changes)}\n\n")
    for slug, line_no, kind, txt in changes:
        fh.write(f"- {slug}.astro:{line_no} [{kind}] {txt[:140]}\n")
    if unmatched:
        fh.write(f"\n## Unmatched ({len(unmatched)})\n")
        for u in unmatched:
            fh.write(f"- {u}\n")
    if multi:
        fh.write(f"\n## Ambiguous multi-occurrence, skipped ({len(multi)})\n")
        for u in multi:
            fh.write(f"- {u}\n")
print("wrote qa/bold-changes.md")
