// Cloudflare Pages Function middleware.
//
// Two jobs, in this order:
// 1. Retired-page 301s. The site was rebuilt on 2026-12-22 as 10 owner
//    pages plus privacy/terms/disclaimer; every older URL below redirects
//    permanently to the closest surviving page. The path check runs FIRST
//    and points straight at the canonical apex, so a pages.dev or www hit
//    on an old URL is still a single hop. Slash and no-slash variants both
//    match (trailing slash stripped before lookup); the query string is
//    preserved.
// 2. One-source host rule: any host that is not the canonical apex
//    (pages.dev production/preview URLs, www if it ever resolves) 301s to
//    https://www.fortmyerswaterdamagerestoration.us/ with path + query kept.
//    The canonical apex passes through untouched to the static asset.
//
// Placement: this file lives in the main repo at functions/_middleware.js.
// The deploy branch is built from dist/, so the branch build MUST copy
// functions/ to the branch root (beside index.html), because
// `pages deploy .` runs from the branch root. A rebuild that forgets the
// copy silently drops every redirect. Verify after deploy that the
// deployment reports uses_functions true and that pages.dev 301s.

const RETIRED_PAGES = {
  // Leak family -> the leak page. Commercial and vacant-home go to the
  // homepage instead: neither is a leak problem, and the homepage is the
  // page that speaks to businesses and empty seasonal houses.
  '/burst-pipe': '/leak-water-damage-fort-myers/',
  '/ac-leak': '/leak-water-damage-fort-myers/',
  '/ceiling-leak': '/ceiling-water-damage-fort-myers/',
  '/slab-leak': '/slab-leak-water-damage-fort-myers/',
  '/condo-leak': '/condo-water-damage-fort-myers/',
  '/mobile-home': '/leak-water-damage-fort-myers/',
  '/appliance-leak': '/leak-water-damage-fort-myers/',
  '/water-heater-leak': '/leak-water-damage-fort-myers/',
  '/commercial': '/',
  '/vacant-home': '/vacant-home-water-damage-fort-myers/',
  // Removal and drying merged into one page; floors/cabinets were merged
  // into drying in the earlier consolidation, so they land there too.
  '/water-removal': '/water-removal-drying-fort-myers/',
  '/drying': '/water-removal-drying-fort-myers/',
  '/floors': '/water-removal-drying-fort-myers/',
  '/cabinets': '/water-removal-drying-fort-myers/',
  // Sewage, flood, cost/insurance, emergency guide.
  '/sewage-cleanup': '/sewage-cleanup-fort-myers/',
  '/cast-iron-pipe': '/sewage-cleanup-fort-myers/',
  '/flood-cleanup': '/flood-storm-damage-fort-myers/',
  '/insurance': '/',
  '/cost': '/',
  '/first-hour-checklist': '/',
  // Area pages folded into the single service-areas page.
  '/areas': '/service-areas/',
  '/cape-coral': '/service-areas/',
  '/lehigh-acres': '/service-areas/',
  '/north-fort-myers': '/service-areas/',
  '/fort-myers-beach': '/service-areas/',
  '/estero': '/service-areas/',
  '/bonita-springs': '/service-areas/',
  // About and contact split back into their own pages 2026-12-22; the
  // merged URL lands on contact, how-it-works on about.
  '/about-contact': '/contact/',
  // v4 2026-12-26: only owner-given pages exist. Removed pages 301 home/contact/privacy.
  '/about': '/contact/',
  '/water-damage-emergency-guide': '/',
  '/water-damage-cost-insurance-fort-myers': '/',
  '/terms': '/privacy-policy/',
  '/disclaimer': '/privacy-policy/',
  '/how-it-works': '/contact/',
};

export async function onRequest(context) {
  const url = new URL(context.request.url);
  const CANONICAL_HOST = 'www.fortmyerswaterdamagerestoration.us';
  const path = url.pathname.length > 1 ? url.pathname.replace(/\/+$/, '') : url.pathname;
  const target = RETIRED_PAGES[path];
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
