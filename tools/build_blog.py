#!/usr/bin/env python3
"""Builds the Pixorik blog ("The Owner's Playbook"), sitemap.xml and robots.txt.

Articles live in tools/blog_posts.py. Add or edit one there, then run:
    python3 tools/build_blog.py

It writes:
  blog/index.html              the article list
  blog/<slug>/index.html       one page per article
  blog/feed.xml                RSS feed
  sitemap.xml, robots.txt      for Google
  the "Owner's Playbook" footer column on the home page (between the BLOG markers)
Run tools/build_campaigns.py too if you changed the footer there.
"""
import json
import re
import sys
from datetime import date
from html import escape
from urllib.parse import quote
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blog_posts import POSTS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://pixorik.com"
BLOG_NAME = "The Owner's Playbook"
BLOG_TAGLINE = "Plain-English guides to getting more bookings for salons, clinics and local businesses."

CAMPAIGNS = {
    "salon-booking-website": ("salon", "See a live salon booking site"),
    "hair-salon-deposit-booking": ("salon", "See deposit booking in action"),
    "dental-clinic-website": ("clinic", "See a clinic booking site"),
    "skin-clinic-website": ("clinic", "See a clinic booking site"),
    "restaurant-website": ("restaurant", "See a restaurant site"),
    "turf-booking-website": ("venue", "See a turf booking site"),
}
STATIC_PAGES = ["", "privacy/", "privacy-shorts-autoscroll/"] + [f"{s}/" for s in CAMPAIGNS]


PORTAL_SIZE = {"tch.webp": (822, 513), "assets/blog/pixorik-pagespeed.webp": (1600, 900)}  # every other portal screenshot is 960x600
IMG_ALT = {
    "bloom.webp": "Bloom Makeovers salon booking website built by Pixorik",
    "coal.webp": "Coal and Curls hair salon website with deposit booking",
    "molara.webp": "Molara Dental Care clinic website with online booking",
    "dermelle.webp": "Dermelle Skin Clinic website with treatment booking",
    "tch.webp": "The Concept Headquarters restaurant website with table reservations",
    "dsh.webp": "Dynamic Sports Hub turf slot booking website",
    "assets/blog/pixorik-pagespeed.webp": "Google PageSpeed Insights scores for pixorik.com: mobile 99 performance, 100 accessibility, 100 best practices, 100 SEO",
}


def e(s):
    return escape(s, quote=True)


def inline(s):
    s = e(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)

    def link(m):
        text, url = m.group(1), m.group(2)
        ext = url.startswith("http") and "pixorik.com" not in url
        attrs = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a href="{url}"{attrs}>{text}</a>'
    return re.sub(r"\[(.+?)\]\((.+?)\)", link, s)


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def render_body(md):
    """Tiny markdown subset -> (html, [(id, heading)])."""
    out, toc, para, lst, lst_tag = [], [], [], [], None

    def flush():
        nonlocal para, lst, lst_tag
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para = []
        if lst:
            out.append(f"<{lst_tag}>" + "".join(f"<li>{inline(x)}</li>" for x in lst) + f"</{lst_tag}>")
            lst, lst_tag = [], None

    for raw in md.strip().splitlines():
        line = raw.strip()
        if not line:
            flush()
        elif line.startswith("### "):
            flush()
            out.append(f"<h3>{inline(line[4:])}</h3>")
        elif line.startswith("## "):
            flush()
            hid = slugify(line[3:])
            toc.append((hid, line[3:]))
            out.append(f'<h2 id="{hid}">{inline(line[3:])}</h2>')
        elif line.startswith("> "):
            flush()
            out.append(f'<blockquote>{inline(line[2:])}</blockquote>')
        elif line.startswith("- "):
            if para or lst_tag == "ol":
                flush()
            lst_tag = "ul"
            lst.append(line[2:])
        elif re.match(r"\d+\. ", line):
            if para or lst_tag == "ul":
                flush()
            lst_tag = "ol"
            lst.append(line.split(". ", 1)[1])
        else:
            if lst:
                flush()
            para.append(line)
    flush()
    return "\n".join(out), toc


def img_path(img):
    """'bloom.webp' means assets/portals/bloom.webp; a path with a slash is from the site root."""
    return img if "/" in img else f"assets/portals/{img}"


def nice_date(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


SOCIAL = ('<div class="social"><a href="https://www.linkedin.com/company/pixorik/" target="_blank" rel="noopener" aria-label="Pixorik on LinkedIn">'
          '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05C20.6 8.65 21 11.3 21 14.7V21h-4v-5.6c0-1.34-.03-3.06-1.86-3.06-1.87 0-2.15 1.46-2.15 2.96V21H9z"/></svg><span>LinkedIn</span></a>'
          '<a href="https://www.instagram.com/pixorik.studio/" target="_blank" rel="noopener" aria-label="Pixorik on Instagram">'
          '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg><span>Instagram</span></a></div>')


def head(title, desc, url, img, up, og_type="website", extra="", og="assets/og/blog.jpg"):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0A0F2F">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/rss+xml" title="{e(BLOG_NAME)} by Pixorik" href="{SITE}/blog/feed.xml">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Pixorik">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/{og}">
{extra}<link rel="icon" href="{up}assets/brand/pixorik-logo.svg" type="image/svg+xml">
<link rel="icon" href="{up}assets/brand/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{up}assets/brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/campaign.css">
<link rel="stylesheet" href="{up}assets/blog.css">
</head>
<body>
<!-- Generated by tools/build_blog.py. Edit tools/blog_posts.py, then run it again. -->
"""


def nav(up):
    return f"""
<nav class="nav">
  <div class="wrap nav-in">
    <a href="{up}" class="brand"><img src="{up}assets/brand/pixorik-logo.svg" alt="Pixorik logo" width="34" height="30">Pixorik</a>
    <div class="nav-links"><a href="{up}blog/">Playbook</a><a href="{up}salon-booking-website/">Booking websites</a><a href="{up}salon-booking-website/#pricing">Pricing</a><a href="{up}#work">Apps</a></div>
    <div class="nav-right">
      <a class="btn btn-wa btn-sm" data-wa data-wa-text="Hi Pixorik, I read your blog and want to know more about a booking website." hidden>WhatsApp</a>
      <a href="{up}#contact" class="btn btn-ink btn-sm">Get a free demo</a>
    </div>
  </div>
</nav>
"""


def footer(up):
    posts = "".join(f'<a href="{up}blog/{p["slug"]}/">{e(p["link"])}</a>' for p in POSTS[:3])
    camp = "".join(f'<a href="{up}{s}/">{e(n)}</a>' for s, n in [
        ("salon-booking-website", "Salons"), ("hair-salon-deposit-booking", "Hair salons with deposits"),
        ("dental-clinic-website", "Dental clinics"), ("skin-clinic-website", "Skin clinics"),
        ("restaurant-website", "Restaurants and lounges"), ("turf-booking-website", "Turfs and sports venues")])
    return f"""
<footer>
  <div class="wrap foot">
    <div><a href="{up}" class="brand" style="font-size:19px"><img src="{up}assets/brand/pixorik-logo.svg" alt="Pixorik logo" width="27" height="24" style="height:24px">Pixorik</a><p style="margin-top:10px">© 2026 Pixorik. Apps and booking websites.</p></div>
    <div class="foot-cols">
      <div><b>Booking websites</b>{camp}</div>
      <div><b>{e(BLOG_NAME)}</b>{posts}<a href="{up}blog/">All articles →</a></div>
      <div><b>Pixorik</b><a href="{up}">Home</a><a href="{up}#work">Apps we've built</a><a href="{up}privacy/">Privacy</a><a href="mailto:contact@pixorik.com">contact@pixorik.com</a></div>
      <div><b>Follow Pixorik</b><a href="https://www.linkedin.com/company/pixorik/" target="_blank" rel="noopener">LinkedIn ↗</a><a href="https://www.instagram.com/pixorik.studio/" target="_blank" rel="noopener">Instagram ↗</a></div>
    </div>
  </div>
</footer>
<script src="{up}assets/site-config.js"></script>
<script src="{up}assets/campaign.js"></script>
</body>
</html>
"""


def card(p, up):
    return f"""<a class="post-card" href="{up}blog/{p["slug"]}/">
        <div class="pc-img"><img src="{up}{img_path(p["img"])}" alt="{e(IMG_ALT[p["img"]])}" loading="lazy" width="{PORTAL_SIZE.get(p["img"], (960, 600))[0]}" height="{PORTAL_SIZE.get(p["img"], (960, 600))[1]}"></div>
        <div class="pc-body"><span class="pc-kicker">{e(p["kicker"])} · {p["read"]} min read</span><h3>{e(p["link"])}</h3><p>{e(p["desc"])}</p><span class="pc-more">Read the guide →</span></div>
      </a>"""


def index_page():
    up = "../"
    url = f"{SITE}/blog/"
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": f"{BLOG_NAME} by Pixorik", "url": url,
          "description": BLOG_TAGLINE, "publisher": {"@type": "Organization", "name": "Pixorik", "url": SITE + "/"},
          "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{url}{p['slug']}/", "datePublished": p["date"]} for p in POSTS]}
    cards = "".join(card(p, up) for p in POSTS)
    return head(f"{BLOG_NAME}: salon and clinic booking guides | Pixorik", BLOG_TAGLINE, url, POSTS[0]["img"], up,
                extra=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n') + nav(up) + f"""
<main id="main">
<header class="blog-hero">
  <div class="wrap">
    <div class="eyebrow"><i></i>The Pixorik blog</div>
    <h1>{e(BLOG_NAME)}</h1>
    <p class="lead">{e(BLOG_TAGLINE)} Short reads, real numbers, no jargon.</p>
  </div>
</header>

<section style="padding-top:0">
  <div class="wrap"><div class="post-grid">{cards}</div></div>
</section>
""" + cta_box(up, "salon-booking-website") + "</main>\n" + footer(up)


def cta_box(up, cta, narrow=False):
    noun, label = CAMPAIGNS[cta]
    wa = f"Hi Pixorik, I read your blog and want a booking website for my {noun}."
    return f"""
<section class="cta-sec">
  <div class="wrap{' narrow' if narrow else ''}">
    <div class="blog-cta">
      <div><h2>Want this working for your {e(noun)}?</h2><p>We build booking websites in your brand, with fixed prices and no commission on bookings. Free 15-minute call, no obligation.</p></div>
      <div class="bc-btns"><a class="btn btn-wa" data-wa data-wa-text="{e(wa)}" hidden>Chat on WhatsApp</a><a class="btn btn-ink" href="{up}{cta}/">{e(label)} →</a><a class="btn btn-line" href="{up}{cta}/#pricing">See prices</a></div>
    </div>
  </div>
</section>
"""


def post_page(p):
    up = "../../"
    url = f"{SITE}/blog/{p['slug']}/"
    body, toc = render_body(p["body"])
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["desc"],
          "datePublished": p["date"], "dateModified": p.get("updated", p["date"]), "mainEntityOfPage": url,
          "image": f"{SITE}/{p.get('og', 'assets/og/blog.jpg')}",
          "author": {"@type": "Organization", "name": "Pixorik", "url": SITE + "/"},
          "publisher": {"@type": "Organization", "name": "Pixorik", "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/brand/apple-touch-icon.png"}}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Pixorik", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": BLOG_NAME, "item": f"{SITE}/blog/"},
        {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]}
    extra = (f'<meta property="article:published_time" content="{p["date"]}">\n'
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(crumbs, ensure_ascii=False)}</script>\n')
    toc_html = "".join(f'<li><a href="#{i}">{e(t)}</a></li>' for i, t in toc)
    others = [q for q in POSTS if q["slug"] != p["slug"]][:3]
    more = "".join(card(q, up) for q in others)
    share_url = url
    share = (f'<div class="share"><span>Share:</span>'
             f'<a href="https://www.linkedin.com/sharing/share-offsite/?url={share_url}" target="_blank" rel="noopener">LinkedIn</a>'
             f'<a href="https://wa.me/?text={quote(p["title"] + " " + share_url)}" target="_blank" rel="noopener">WhatsApp</a>'
             f'<a href="https://twitter.com/intent/tweet?url={share_url}" target="_blank" rel="noopener">X</a></div>')
    return head(p["seo_title"], p.get("meta", p["desc"]), url, p["img"], up, og_type="article", extra=extra, og=p.get("og", "assets/og/blog.jpg")) + nav(up) + f"""
<main id="main">
<article class="post">
  <header class="post-head">
    <div class="wrap narrow">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="{up}">Pixorik</a> / <a href="{up}blog/">{e(BLOG_NAME)}</a></nav>
      <span class="pc-kicker">{e(p["kicker"])} · {p["read"]} min read</span>
      <h1>{e(p["title"])}</h1>
      <p class="lead">{e(p["desc"])}</p>
      <div class="byline">By the Pixorik team · <time datetime="{p["date"]}">{nice_date(p["date"])}</time></div>
    </div>
  </header>
  <div class="wrap narrow">
    <figure class="post-img"><img src="{up}{img_path(p["img"])}" alt="{e(IMG_ALT[p["img"]])}" width="{PORTAL_SIZE.get(p["img"], (960, 600))[0]}" height="{PORTAL_SIZE.get(p["img"], (960, 600))[1]}" fetchpriority="high"></figure>
    <details class="toc" open><summary>In this guide</summary><ol>{toc_html}</ol></details>
    <div class="prose">
{body}
    </div>
    {share}
  </div>
</article>
""" + cta_box(up, p["cta"], narrow=True) + f"""
<section style="padding-top:0">
  <div class="wrap">
    <div class="head"><span class="kicker">Keep reading</span><h2>More from {e(BLOG_NAME)}</h2></div>
    <div class="post-grid">{more}</div>
  </div>
</section>
</main>
""" + footer(up)


def feed():
    items = "".join(f"""
  <item><title>{e(p["title"])}</title><link>{SITE}/blog/{p["slug"]}/</link><guid>{SITE}/blog/{p["slug"]}/</guid>
    <pubDate>{date.fromisoformat(p["date"]).strftime("%a, %d %b %Y")} 06:00:00 +0000</pubDate><description>{e(p["desc"])}</description></item>"""
                    for p in POSTS)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>{e(BLOG_NAME)} by Pixorik</title><link>{SITE}/blog/</link><description>{e(BLOG_TAGLINE)}</description><language>en</language>{items}
</channel></rss>
"""


def sitemap():
    today = date.today().isoformat()
    urls = [(f"{SITE}/{s}", today) for s in STATIC_PAGES]
    urls.append((f"{SITE}/blog/", max(p.get("updated", p["date"]) for p in POSTS)))
    urls += [(f"{SITE}/blog/{p['slug']}/", p.get("updated", p["date"])) for p in POSTS]
    body = "".join(f"\n  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}\n</urlset>\n'


def main():
    slugs = [p["slug"] for p in POSTS]
    assert len(slugs) == len(set(slugs)), "duplicate slug"
    (ROOT / "blog").mkdir(exist_ok=True)
    (ROOT / "blog" / "index.html").write_text(index_page(), encoding="utf-8")
    for p in POSTS:
        out = ROOT / "blog" / p["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(post_page(p), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))
    (ROOT / "blog" / "feed.xml").write_text(feed(), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    # the Playbook footer column on the home page
    home = ROOT / "index.html"
    html = home.read_text(encoding="utf-8")
    a, b = "<!-- BLOG:START (generated by tools/build_blog.py) -->", "<!-- BLOG:END -->"
    if a in html:
        i, j = html.index(a) + len(a), html.index(b)
        col = (f'<div><b>{e(BLOG_NAME)}</b>'
               + "".join(f'<a href="blog/{p["slug"]}/">{e(p["link"])}</a>' for p in POSTS[:3])
               + '<a href="blog/">All articles →</a></div>')
        home.write_text(html[:i] + col + html[j:], encoding="utf-8")
        print("updated blog links in index.html footer")
    print("wrote blog/index.html, blog/feed.xml, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
