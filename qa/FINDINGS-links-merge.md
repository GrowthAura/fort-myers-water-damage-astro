# FINDINGS — Merge links-1-2-per-page onto master

**Date:** 2026-11-30 ~13:27 PKT
**Merge coordinator:** subagent (parent's brief)
**Merge commit:** `cdfc3d4` — "Merge links-1-2-per-page (54 internal links, 27 pages) into master — local only"
**Parents:** `e5de05c` (master: people-fix wave 1 findings) + `6dcc3cd` (links branch)
**NOT pushed** — a live push always waits on the owner's word + token.

## What was merged
- Branch `links-1-2-per-page` (commit `6dcc3cd`, author Noorullahmian): 54 internal links
  (27 link-free pages × 2, lower sections only) + 27 verifier-gate updates +
  `qa/link-plan-1-2-per-page.md` + `qa/FINDINGS-links-1-2-per-page.md`.
- 56 files changed, 542 insertions(+), 154 deletions(-).

## State at merge time (differs from the brief — verified, not assumed)
- Master was **not** at 3828c36 when I started: the people-fix coordinator had already
  committed 6 more batches on top of it (39d1343, ac8b40a, b61d320, cea9698, 60eb82b,
  757ef77), so master was at 757ef77 at preview time. By merge time it had moved to
  e5de05c (fix batch 1: 2cc6684 + findings: e5de05c). The merge was computed against the
  live HEAD (e5de05c) and landed clean on top of it.
- The fix batches touched only `public/images/*`, `qa/images/stage-people-fix-wave1/*`,
  `qa/people-fix-alt-queue.md`, and `about.astro` (b61d320) — none of which the links
  branch touches, so no interaction.

## Conflicts: NONE
- `git merge-tree --write-tree --name-only master links-1-2-per-page` (run twice):
  clean, zero conflicted files.
- The real merge auto-merged all 27 page files + 27 verifier files; no manual
  resolution was needed. No gate logic from either round was touched by hand.
- One pre-merge abort (not a conflict): the merge first refused because an
  UNTRACKED copy of `qa/link-plan-1-2-per-page.md` already sat in the main worktree
  (mtime 2026-11-30 08:06 UTC). I diffed it against the branch version — byte-identical —
  removed the untracked copy, and re-ran the merge, which then succeeded. The branch
  version is the file now tracked on master.

## Fix coordinator's uncommitted work: SURVIVED BYTE-IDENTICAL
- Before the merge I recorded md5s of all 10 uncommitted tracked files (9 hero images
  + `qa/people-fix-alt-queue.md`) in /tmp/merge-pre-md5.txt. After the merge,
  `md5sum -c` returned OK for all 10.
- While I worked, the fix coordinator committed those files itself (2cc6684 batch 1 +
  e5de05c findings), so by the end of the merge there were zero tracked modifications
  left in the worktree. The merge touched no image file.

## Verification of the merged state
- **Build:** `npm run build` exit 0, 34 pages.
- **Verifiers:** all 35 (`qa/verify-*.py`, 34 page + header) exit 0, FAILURES: none,
  word-diff 0. Run fresh against the merged dist.
- **Overflow sweep** (`qa/overflow-sweep.py` against the :8901 preview of the merged
  build): **102 checks, 40 failures** — verified programmatically from
  /tmp/sweep-merged.txt: all 40 have `scrollW == vw` (0 page-level horizontal
  overflow) and every wide element is TABLE/THEAD/TR/TBODY. This is the exact
  pre-existing profile (design round baseline: 102 checks, 0 page overflow, 40
  table-width flags). **0 new overflow introduced by the merge.**
- **Screenshots viewed by eye** (shots in /tmp/merge-shots/):
  - cost @1440: breadcrumb flows straight into the H1 — no eyebrow line; hero
    text-led, modest image. Link "flood cleanup" at 67% down, green + underlined,
    reads naturally in its bullet ("See flood cleanup for how storm water is
    handled...").
  - bonita-springs @1440: breadcrumb straight into H1, no eyebrow line; hero
    illustration (house in flood water, no people). Link "first-hour checklist" at
    66% down, green + underlined, reads naturally ("The order is on the
    first-hour checklist.").
  - cost @390: mobile header one clean row (brand 2 lines + mint call button +
    hamburger); breadcrumb straight into H1; link at 60% down.
  - bonita-springs @390: link at 58% down, wraps cleanly across two lines, no
    overflow.
  - One screenshot-script fix during this round: the first attempt's locator
    matched the header dropdown's hidden flood-cleanup link (invisible) and timed
    out on scroll_into_view — scoped the locator to `main a[...]` and re-ran clean.

## Cleanup
- Worktree `/tmp/links-1-2` removed (`git worktree remove`) and branch
  `links-1-2-per-page` deleted (`git branch -d`) after the merge was verified green.
  The branch commit 6dcc3cd remains reachable as the merge's second parent.
- The links coordinator's baseline worktree `/tmp/links-base` (detached HEAD 812fe88)
  was left in place — not part of this merge.
- Preview server on :8901 (started for this verification) stopped by verified PID
  after the sweep + screenshots; port free.

## Files
- This findings file: `qa/FINDINGS-links-merge.md` (follow-up commit after the merge)
- Links plan: `qa/link-plan-1-2-per-page.md`
- Links findings: `qa/FINDINGS-links-1-2-per-page.md`
- Sweep output: `/tmp/sweep-merged.txt`; shots: `/tmp/merge-shots/`
