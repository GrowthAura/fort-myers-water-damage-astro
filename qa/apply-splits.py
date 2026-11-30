#!/usr/bin/env python3
"""Layout round: convert body .figure sections to side-by-side splits.
Usage: python3 qa/apply-splits.py [--apply]
Default (no flag) = DRY RUN: classify every figure section, print the plan,
write nothing. --apply writes the changes to src/pages/*.astro.

Rule per section (H2 stays full-width on top):
  - figure block = the {hasX && (<figure class="figure">...</figure>)} conditional.
  - prose blocks = top-level <p>, <ul>, <ol> blocks.
  - tables (.table-wrap) and .group-grid NEVER enter a split; they stay
    full-width in their original position.
  - Case F: prose blocks directly AFTER the figure -> split[figure, text(prose)].
  - Case B: no prose after (table/grid/end follows) but prose directly BEFORE
    the figure -> split[text(prose), figure].
  - Case F2: no prose adjacent, but the figure is followed by table(s)/grid
    and then a prose run reaching the section end (figure -> table ->
    trailing paragraph). The table stays full-width in place; the figure
    MOVES below it and pairs with the trailing paragraph in a split.
  - Case E: no prose anywhere in the section (figure + table only) -> leave
    the section UNCHANGED, record exception.
Words are never touched: only <div class="split"> / <div class="split-text">
wrappers are added and lines are re-indented. Tag counts per file are
asserted identical before/after.
"""
import glob, re, sys

APPLY = '--apply' in sys.argv

def split_blocks(lines):
    """Split container children (indent-6 lines) into (start, end, text) blocks.
    lines: the lines between <div class="container"> and its closing </div>.
    Returns list of blocks; each block is a list of lines."""
    blocks, i, n = [], 0, len(lines)
    while i < n:
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        indent = len(ln) - len(ln.lstrip(' '))
        if indent != 6:
            # continuation of previous block (should not happen at top level)
            if blocks:
                blocks[-1].append(ln)
            i += 1
            continue
        # block start
        m_cond = re.match(r'\s*\{(\w+) && \($', ln)
        m_open = re.match(r'\s*<(\w+)(\s[^>]*)?>$', ln)
        if m_cond:
            j = i
            while j < n and lines[j].strip() != ')}':
                j += 1
            blocks.append(lines[i:j + 1])
            i = j + 1
        elif m_open and not ln.rstrip().endswith('/>'):
            tag = m_open.group(1)
            j = i
            while j < n and lines[j].strip() != f'</{tag}>':
                j += 1
            blocks.append(lines[i:j + 1])
            i = j + 1
        else:
            blocks.append([ln])
            i += 1
    return blocks

def block_kind(block):
    txt = '\n'.join(block)
    if '<figure class="figure">' in txt:
        return 'figure'
    first = block[0].strip()
    if first.startswith('<p'):
        return 'prose'
    if first.startswith('<ul') or first.startswith('<ol'):
        return 'prose'
    if 'table-wrap' in txt:
        return 'table'
    if 'group-grid' in txt:
        return 'grid'
    if 'section-head' in txt:
        return 'head'
    return 'other'

def reindent(block, add):
    return [(' ' * add + ln) if ln.strip() else ln for ln in block]

def transform_section(body_lines):
    """body_lines: lines inside <div class="container">...</div> (excl. container tags).
    Returns (new_lines, info) where info describes the case."""
    blocks = split_blocks(body_lines)
    kinds = [block_kind(b) for b in blocks]
    try:
        f = kinds.index('figure')
    except ValueError:
        return body_lines, None
    # forward prose run
    fw = []
    j = f + 1
    while j < len(blocks) and kinds[j] == 'prose':
        fw.append(j)
        j += 1
    bw = []
    j = f - 1
    while j >= 0 and kinds[j] == 'prose':
        bw.append(j)
        j -= 1
    bw.reverse()
    if fw:
        case = 'F'
        split = (['      <div class="split">']
                 + reindent(blocks[f], 2)
                 + ['        <div class="split-text">']
                 + [ln for b in fw for ln in reindent(blocks[b], 4)]
                 + ['        </div>', '      </div>'])
        used = set([f] + fw)
    elif bw:
        case = 'B'
        split = (['      <div class="split">', '        <div class="split-text">']
                 + [ln for b in bw for ln in reindent(blocks[b], 4)]
                 + ['        </div>']
                 + reindent(blocks[f], 2)
                 + ['      </div>'])
        used = set(bw + [f])
    elif not fw and not bw:
        # Case F2: figure is followed by table(s)/grid, then a prose run that
        # reaches the section end (figure -> table -> trailing paragraph).
        # The table stays full-width in place; the figure MOVES below it and
        # pairs with the trailing paragraph in a split. Only applies when the
        # prose run reaches the section end (no blocks after it).
        k = f + 1
        while k < len(blocks) and kinds[k] in ('table', 'grid'):
            k += 1
        run = []
        while k < len(blocks) and kinds[k] == 'prose':
            run.append(k)
            k += 1
        if run and k == len(blocks):
            case = 'F2'
            split = (['      <div class="split">']
                     + reindent(blocks[f], 2)
                     + ['        <div class="split-text">']
                     + [ln for b in run for ln in reindent(blocks[b], 4)]
                     + ['        </div>', '      </div>'])
            used = set([f] + run)
            out = []
            for idx, b in enumerate(blocks):
                if idx in used:
                    if idx == run[0]:
                        out.extend(split)
                    continue
                out.extend(b)
            return out, {'case': case, 'fw': len(run), 'bw': 0}
        return body_lines, {'case': 'E', 'fw': 0, 'bw': 0}
    else:
        return body_lines, {'case': 'E', 'fw': 0, 'bw': 0}
    out = []
    for idx, b in enumerate(blocks):
        if idx in used:
            if idx == (f if fw else bw[0]):
                out.extend(split)
            continue
        out.extend(b)
    return out, {'case': case, 'fw': len(fw), 'bw': len(bw)}

def tag_counts(text):
    return {t: len(re.findall(rf'<{t}[\s>]', text)) for t in ('p', 'ul', 'ol', 'figure', 'table', 'h2', 'h3', 'img')}

plan = []
for path in sorted(glob.glob('src/pages/*.astro')):
    src = open(path).read()
    before_counts = tag_counts(src)
    new_src = src
    offset = 0
    for sm in re.finditer(r'(<section class="section[^"]*">\n    <div class="container">\n)(.*?)(\n    </div>\n  </section>)', src, re.S):
        body = sm.group(2)
        h2m = re.search(r'<h2>(.*?)</h2>', body, re.S)
        h2t = re.sub(r'<[^>]+>', '', h2m.group(1)).strip()[:48] if h2m else '?'
        new_body, info = transform_section(body.split('\n'))
        if info is None:
            continue
        plan.append((path.split('/')[-1], h2t, info['case'], info['fw'], info['bw']))
        if APPLY:
            new_src = (new_src[:sm.start(2) + offset] + '\n'.join(new_body)
                       + new_src[sm.end(2) + offset:])
            offset += len('\n'.join(new_body)) - len(body)
    if APPLY:
        after_counts = tag_counts(new_src)
        assert before_counts == after_counts, f'{path}: tag counts changed {before_counts} -> {after_counts}'
        open(path, 'w').write(new_src)

from collections import Counter
c = Counter(p[2] for p in plan)
print(f'sections with figures: {len(plan)}  cases: {dict(c)}')
for p in plan:
    print(f"{p[0]:28s} {p[2]} fw={p[3]} bw={p[4]}  {p[1]}")
if not APPLY:
    print('\nDRY RUN — nothing written. Re-run with --apply to write.')
else:
    print('\nAPPLIED.')
