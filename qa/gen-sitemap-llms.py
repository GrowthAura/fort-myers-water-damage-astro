#!/usr/bin/env python3
"""Generate the A-to-Z fix static files from the pages' OWN frontmatter
(title / description / canonical) — no hand-transcription, no invented text:
  public/sitemap.xml            (sitemapindex, 4 children)
  public/sitemap-pages.xml      (3 URLs)
  public/sitemap-services.xml   (12 URLs)
  public/sitemap-guides.xml     (3 URLs)
  public/sitemap-areas.xml      (7 URLs)
  public/robots.txt             (allow all + explicit AI-crawler Allows + Sitemap)
  public/llms.txt               (brand header + 25 indexed pages + Legal section)
Sitemap rule (owner standing): loc + lastmod ONLY — no priority, no changefreq,
no images. lastmod 2026-11-30, except pages whose content changed in the
2026-12-15 consolidation (burst-pipe, sewage-cleanup, drying, about). Legal pages (privacy-policy, terms, disclaimer)
are EXCLUDED from every sitemap file (noindex). URLs are the APEX canonicals
taken from each page's own frontmatter.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "src" / "pages"
PUBLIC = ROOT / "public"
APEX = "https://fortmyerswaterdamagerestoration.us"
LASTMOD = "2026-11-30"
CHANGED = {"home", "burst-pipe", "sewage-cleanup", "drying", "about"}  # 2026-12-15 consolidation
CHANGED_LASTMOD = "2026-12-15"
INDEX_LASTMOD = {"pages": CHANGED_LASTMOD, "services": CHANGED_LASTMOD,
                 "guides": CHANGED_LASTMOD, "areas": LASTMOD}

GROUPS = {
    "pages": ["home", "about", "contact"],
    "services": ["water-removal", "drying", "sewage-cleanup", "ac-leak",
                 "ceiling-leak", "condo-leak", "vacant-home",
                 "burst-pipe", "mobile-home", "slab-leak", "flood-cleanup",
                 "commercial"],
    "guides": ["first-hour-checklist", "cost", "insurance"],
    "areas": ["cape-coral", "lehigh-acres", "areas", "north-fort-myers",
              "fort-myers-beach", "estero", "bonita-springs"],
}
LEGAL = ["privacy-policy", "terms", "disclaimer"]
GROUP_TITLES = {"pages": "Pages", "services": "Services",
                "guides": "Guides", "areas": "Service Areas"}


def frontmatter(slug):
    """Return (title, description, canonical) from a page's frontmatter."""
    path = PAGES / ("index.astro" if slug == "home" else f"{slug}.astro")
    text = path.read_text()
    def grab(name):
        m = re.search(rf"const {name} = '((?:[^'\\]|\\.)*)';", text)
        assert m, f"{slug}: no {name} in frontmatter"
        return m.group(1).replace("\\'", "'")
    return grab("title"), grab("description"), grab("canonical")


def main():
    meta = {}
    for group, slugs in GROUPS.items():
        for slug in slugs:
            title, desc, canon = frontmatter(slug)
            assert canon.startswith(APEX), f"{slug}: canonical is not apex: {canon}"
            meta[slug] = (title, desc, canon)
    legal_meta = {s: frontmatter(s) for s in LEGAL}

    # --- sitemaps (loc + lastmod only) ---
    for group, slugs in GROUPS.items():
        lines = ['<?xml version="1.0" encoding="UTF-8"?>',
                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
        for slug in slugs:
            lines += ["  <url>",
                      f"    <loc>{meta[slug][2]}</loc>",
                      f"    <lastmod>{CHANGED_LASTMOD if slug in CHANGED else LASTMOD}</lastmod>",
                      "  </url>"]
        lines.append("</urlset>")
        (PUBLIC / f"sitemap-{group}.xml").write_text("\n".join(lines) + "\n")
        print(f"sitemap-{group}.xml: {len(slugs)} URLs")
    index = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for group in ("pages", "services", "guides", "areas"):
        index += ["  <sitemap>",
                  f"    <loc>{APEX}/sitemap-{group}.xml</loc>",
                  f"    <lastmod>{INDEX_LASTMOD[group]}</lastmod>",
                  "  </sitemap>"]
    index.append("</sitemapindex>")
    (PUBLIC / "sitemap.xml").write_text("\n".join(index) + "\n")
    print("sitemap.xml: 4 children")

    # --- robots.txt (allow all + explicit AI-crawler Allows + Sitemap) ---
    ai_bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot",
               "anthropic-ai", "Claude-Web", "PerplexityBot", "Google-Extended",
               "CCBot", "cohere-ai", "Meta-ExternalAgent", "Applebot-Extended",
               "DuckAssistBot"]
    robots = ["# Fort Myers Water Damage Restoration Pros",
              "# AI crawlers are explicitly welcome: the site's content is",
              "# written to be cited by answer engines and AI search.",
              ""]
    for bot in ai_bots:
        robots += [f"User-agent: {bot}", "Allow: /", ""]
    robots += ["User-agent: *", "Allow: /", "",
               f"Sitemap: {APEX}/sitemap.xml", ""]
    (PUBLIC / "robots.txt").write_text("\n".join(robots))
    print(f"robots.txt: {len(ai_bots)} AI-crawler Allows + Sitemap")

    # --- llms.txt (brand header from the homepage's own meta description;
    #     every entry is the page's own title + meta description, verbatim) ---
    home_title, home_desc, _ = meta["home"]
    llms = ["# Fort Myers Water Damage Restoration Pros", "",
            f"> {home_desc}", "",
            "Service area: Fort Myers, Cape Coral, Lehigh Acres, North Fort "
            "Myers, Fort Myers Beach, Estero and Bonita Springs, Lee County, "
            "Florida. Phone: 239-356-3708, answered 24/7.", ""]
    for group in ("pages", "services", "guides", "areas"):
        llms += [f"## {GROUP_TITLES[group]}", ""]
        for slug in GROUPS[group]:
            title, desc, canon = meta[slug]
            llms.append(f"- [{title}]({canon}): {desc}")
        llms.append("")
    llms += ["## Legal", ""]
    for slug in LEGAL:
        title, desc, canon = legal_meta[slug]
        llms.append(f"- [{title}]({canon}): {desc}")
    llms.append("")
    (PUBLIC / "llms.txt").write_text("\n".join(llms))
    total = sum(len(v) for v in GROUPS.values()) + len(LEGAL)
    print(f"llms.txt: {total} entries "
          f"({sum(len(v) for v in GROUPS.values())} indexed + {len(LEGAL)} legal)")


if __name__ == "__main__":
    main()
