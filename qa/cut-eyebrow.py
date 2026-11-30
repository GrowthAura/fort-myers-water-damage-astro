#!/usr/bin/env python3
"""G: cut the eyebrow <p class="eyebrow"> line sitewide (owner order 2026-11-30
~12:57 PKT: "Breadcrumbs kye nechye ur h1 kye uppper wali line all over site
cut krdo"). The mint bar (.eyebrow::before) was ALREADY removed in 73291ac;
the line he still sees is the eyebrow TEXT line itself, which sits between the
breadcrumb <p> and the <h1> in every hero (verified by DOM order + screenshots:
breadcrumb | eyebrow | H1 | lede | hero-cta). Cut on all 34 pages INCLUDING the
homepage eyebrow ("Fort Myers, FL · Lee County") — same line, same order.
Removes exactly one <p class="eyebrow">...</p> line per src/pages/*.astro file.
Also writes qa/eyebrow-map.json (slug -> eyebrow text) for the verifier update.
Usage: python3 qa/cut-eyebrow.py"""
import json, os, re, sys

ROOT = os.path.expanduser("~/workspace/fort-myers-astro")
PAGES = os.path.join(ROOT, "src/pages")
PAT = re.compile(r'^[ \t]*<p class="eyebrow">.*?</p>[ \t]*\n', re.M)
mapping = {}
for fn in sorted(os.listdir(PAGES)):
    if not fn.endswith(".astro"):
        continue
    path = os.path.join(PAGES, fn)
    src = open(path, encoding="utf-8").read()
    m = PAT.findall(src)
    assert len(m) == 1, f"{fn}: found {len(m)} eyebrow lines (want 1)"
    text = re.search(r'<p class="eyebrow">(.*?)</p>', m[0]).group(1)
    slug = "homepage" if fn == "index.astro" else fn[:-6]
    mapping[slug] = text
    src2 = PAT.sub("", src, count=1)
    assert '<p class="eyebrow">' not in src2, f"{fn}: eyebrow still present"
    open(path, "w", encoding="utf-8").write(src2)
    print(f"CUT {slug}: {text}")
json.dump(mapping, open(os.path.join(ROOT, "qa/eyebrow-map.json"), "w"), indent=1)
print(f"cut {len(mapping)} eyebrows; map written to qa/eyebrow-map.json")
