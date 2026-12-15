// Cloudflare Pages Function middleware: ONE source only.
// Owner order 2026-11-30 ~06:05 PKT: the site must open from ONE source.
// Every request whose host is NOT the canonical apex is 301-redirected to
// https://fortmyerswaterdamagerestoration.us/ with path + query preserved.
// Covers: *.pages.dev (production + preview deployment URLs) and www if it
// ever resolves (www is NOT attached today, so it returns no route at all).
// The canonical apex passes through untouched to the static asset.
//
// Consolidation 301s (owner decision 2026-12-15): 7 merged pages redirect
// permanently to their merge target. The path check runs FIRST and redirects
// straight to the canonical apex target, so a pages.dev or www hit on an old
// URL is a single hop. Slash and no-slash variants both match (trailing slash
// stripped before lookup); query string is preserved.
//
// Placement: this file lives in the MAIN repo at functions/_middleware.js.
// The cloudflare-pages deploy branch is built from dist/, so the branch
// build MUST copy functions/ to the branch root (beside index.html),
// because `pages deploy .` runs from the branch root. A rebuild that
// forgets the copy silently drops the redirect. Verify after deploy that
// the deployment reports uses_functions true and that pages.dev 301s.

const MERGED_PAGES = {
  '/appliance-leak': '/burst-pipe/',
  '/water-heater-leak': '/burst-pipe/',
  '/cast-iron-pipe': '/sewage-cleanup/',
  '/floors': '/drying/',
  '/cabinets': '/drying/',
  '/how-it-works': '/about/',
  '/cost': '/insurance/',
};

export async function onRequest(context) {
  const url = new URL(context.request.url);
  const CANONICAL_HOST = 'fortmyerswaterdamagerestoration.us';
  const path = url.pathname.length > 1 ? url.pathname.replace(/\/+$/, '') : url.pathname;
  const target = MERGED_PAGES[path];
  if (target) {
    return Response.redirect(`https://${CANONICAL_HOST}${target}${url.search}`, 301);
  }
  if (url.hostname !== CANONICAL_HOST) {
    url.hostname = CANONICAL_HOST;
    url.protocol = 'https:';
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
