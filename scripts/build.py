#!/usr/bin/env python3
"""Regenerates the HTML in public/ from src/ and public/assets/data/.

Optional authoring tool: the committed public/ folder is already complete and deployable.
Run `python3 scripts/build.py` (Python 3.9+, no packages) after editing page sources,
the shared header/footer below, or any JSON data file.
"""
import datetime, html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, PUB = ROOT / "src", ROOT / "public"
e = html.escape


def load(name):
    return json.loads((PUB / "assets/data" / f"{name}.json").read_text(encoding="utf-8"))


SITE = json.loads((SRC / "site.json").read_text(encoding="utf-8"))
TOOLS, ARTICLES, CATS = load("tools"), load("articles"), load("categories")
PROJECTS, VENTURES, PROFILE, RESOURCES = load("projects"), load("ventures"), load("profile"), load("resources")
ARTICLES.sort(key=lambda a: a["date"], reverse=True)
CAT = {c["slug"]: c for c in CATS}

NAV = [("Home", "/"), ("About", "/about/"), ("Tools", "/tools/"), ("Blog", "/blog/"),
       ("Projects", "/projects/"), ("Ventures", "/ventures/"), ("Contact", "/contact/")]
SOCIAL = [("linkedin", "LinkedIn"), ("facebook", "Facebook"), ("github", "GitHub"), ("x", "X"), ("youtube", "YouTube"), ("instagram", "Instagram")]

CONFIG = (PUB / "assets/js/config.js").read_text(encoding="utf-8")
LINKS = {k: u for k, _ in SOCIAL for u in re.findall(rf'\b{k}: "(https://[^"]+)"', CONFIG)}

ICONS = {
    "emi": "M3 7h18v10H3zM12 9.5a2.5 2.5 0 100 5 2.5 2.5 0 000-5zM6 12h.01M18 12h.01",
    "age": "M5 21v-8h14v8zM3 21h18M5 16c2 2 5-2 7 0s5-2 7 0M12 13V8M12 3l1.5 2.5a1.7 1.7 0 11-3 0z",
    "percent": "M19 5L5 19M7.5 5a2.5 2.5 0 100 5 2.5 2.5 0 000-5zM16.5 14a2.5 2.5 0 100 5 2.5 2.5 0 000-5z",
    "date": "M4 5h16v16H4zM4 10h16M8 3v4M16 3v4M8 15h8M13 12.5l3 2.5-3 2.5",
    "text": "M4 6h16M4 10h16M4 14h11M4 18h7",
    "qr": "M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 18h2v2h-2zM18 14h2M14 19v1",
    "soon": "M12 3a9 9 0 100 18 9 9 0 000-18zM12 7v5l3 2",
    "insight": "M9 18h6M10 21h4M12 3a6 6 0 00-3.5 10.9V16h7v-2.1A6 6 0 0012 3z",
    "hack": "M13 2L4 14h6l-1 8 9-12h-6z",
    "project": "M9 3h6M10 3v6l-5 9a2 2 0 002 3h10a2 2 0 002-3l-5-9V3M7.5 15h9",
    "venture": "M4 20L20 4M20 4h-7M20 4v7M4 8v12h12",
}


def icon(name):
    return (f'<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICONS[name]}"/></svg>')


LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="6" fill="#0f1a2e"/>'
        '<path d="M7 23V10l9 9 9-9v13" fill="none" stroke="#22d3ee" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg>')


def brand():
    return f'<a class="brand" href="/">{LOGO}<b>midhun<span>.tech</span></b></a>'


def nav_list(url):
    items = []
    for label, href in NAV:
        cur = ""
        if url == href:
            cur = ' aria-current="page"'
        elif href != "/" and url.startswith(href):
            cur = ' aria-current="true"'
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f'<ul class="nav-list">{"".join(items)}</ul>'


def header(url):
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-row">
    {brand()}
    <nav class="header-nav" aria-label="Main">{nav_list(url)}</nav>
    <button type="button" class="icon-btn theme-toggle" aria-label="Switch colour theme"><svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 019.5 4 8.5 8.5 0 1020 14.5z"/></svg><svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M19 5l-2 2M7 17l-2 2"/></svg></button>
    <a class="btn btn--primary" href="/tools/">Explore Tools</a>
    <button type="button" class="icon-btn menu-btn" aria-label="Open menu" aria-haspopup="dialog" aria-expanded="false" aria-controls="drawer"><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
  </div>
</header>
<dialog class="drawer" id="drawer" aria-label="Menu">
  <div class="drawer-head"><strong>Menu</strong><button type="button" class="icon-btn drawer-close" aria-label="Close menu"><svg viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></div>
  <nav aria-label="Mobile">{nav_list(url)}</nav>
  <a class="btn btn--primary" href="/tools/">Explore Tools</a>
</dialog>'''


def social_items():
    return "".join(f'<li><a href="{e(LINKS[k])}" rel="me noopener">{v}</a></li>' for k, v in SOCIAL if k in LINKS)


def ad(name):
    return f'<div class="ad-slot" data-ad-slot="{name}" hidden></div>'


def footer():
    def col(title, links):
        lis = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in links)
        return f'<div><h2>{title}</h2><ul>{lis}</ul></div>'
    live = [(t["name"], t["url"]) for t in TOOLS if t["status"] == "available"]
    year = datetime.date.today().year
    return f'''{ad("footer")}
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">{brand()}<p>{e(SITE["tagline"])}<br>A technology and innovation platform founded by {e(SITE["founder"])}.</p></div>
      {col("Explore", NAV + [("Resources", "/resources/")])}
      {col("Tools", live)}
      {col("Blog categories", [(c["name"], f'/blog/categories/#{c["slug"]}') for c in CATS])}
      {col("Work with us", [("All projects", "/projects/"), ("Business enquiries", "/contact/?type=business"), ("Advertise & Collaborate", "/advertise/")])}
      <div><h2>Social</h2><ul>{social_items()}</ul></div>
    </div>
    <div class="footer-base">
      <span>© <span data-year>{year}</span> midhun.tech</span>
      <span><a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms/">Terms and Conditions</a> · <button type="button" class="link-button" data-privacy-choices>Privacy choices</button></span>
    </div>
  </div>
</footer>'''


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c") + "</script>"


def crumbs_for(meta):
    if not meta.get("crumb"):
        return []
    trail = [("Home", "/")]
    if meta.get("parent"):
        trail.append(tuple(meta["parent"]))
    trail.append((meta["crumb"], meta["url"]))
    return trail


def structured_data(meta):
    base, url = SITE["url"], SITE["url"] + meta["url"]
    person = {"@type": "Person", "@id": base + "/#person", "name": PROFILE["name"],
              "jobTitle": PROFILE["designation"], "url": base + "/about/",
              "image": base + "/assets/images/midhun-about.jpg", "sameAs": list(LINKS.values())}
    out = []
    kind = meta.get("type")
    if kind == "home":
        out.append({"@context": "https://schema.org", "@graph": [
            person, {"@type": "WebSite", "@id": base + "/#website", "url": base + "/", "name": SITE["name"], "alternateName": "midhun.tech",
                     "description": meta["description"], "publisher": {"@id": base + "/#person"}}]})
    if kind == "profile":
        out.append({"@context": "https://schema.org", "@type": "ProfilePage", "url": url,
                    "mainEntity": {**person, "knowsAbout": [i for g in PROFILE["expertise"] for i in g["items"]]}})
    if kind == "tool":
        out.append({"@context": "https://schema.org", "@type": "WebApplication", "name": meta["h1"], "url": url,
                    "description": meta["description"], "applicationCategory": "UtilitiesApplication",
                    "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
                    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}})
    if meta.get("article"):
        a = meta["article"]
        out.append({"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"],
                    "datePublished": a["date"], "description": a["summary"], "mainEntityOfPage": url,
                    "author": {"@type": "Person", "name": a["author"]}})
    trail = crumbs_for(meta)
    if trail:
        out.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": base + h} for i, (n, h) in enumerate(trail)]})
    return "\n".join(jsonld(o) for o in out)


def breadcrumbs(meta):
    trail = crumbs_for(meta)
    if not trail:
        return ""
    items = "".join(f'<li aria-current="page">{e(n)}</li>' if i == len(trail) - 1 else f'<li><a href="{h}">{e(n)}</a></li>'
                    for i, (n, h) in enumerate(trail))
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{items}</ol></nav>'


def document(meta, body):
    url = SITE["url"] + meta["url"]
    title, desc = e(meta["title"]), e(meta["description"])
    image = SITE["url"] + "/assets/images/og-default.png"
    head = [f'<meta name="robots" content="noindex, follow">'] if meta.get("noindex") else []
    if meta["url"] != "/404.html":
        head.append(f'<link rel="canonical" href="{url}">')
    if meta["url"] == "/" and SITE.get("googleSiteVerification"):
        head.append(f'<meta name="google-site-verification" content="{e(SITE["googleSiteVerification"])}">')
    if meta.get("article"):
        head.append(f'<meta property="article:published_time" content="{meta["article"]["date"]}">')
        head.append(f'<meta property="article:section" content="{e(CAT[meta["article"]["category"]]["name"])}">')
    page_head = ""
    if meta.get("h1") and not meta.get("article"):
        page_head = f'<div class="page-head"><div class="wrap">{breadcrumbs(meta)}<h1>{e(meta["h1"])}</h1><p>{e(meta["lead"])}</p></div></div>'
    css = "".join(f'<link rel="stylesheet" href="/assets/css/{n}.css">\n' for n in
                  ("variables", "base", "layout", "components", "pages", "responsive"))
    og_type = "article" if meta.get("article") else "website"
    return f'''<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{chr(10).join(head)}
<meta name="theme-color" content="#080d19">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE["name"]}">
<meta property="og:locale" content="{SITE["locale"]}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="midhun.tech: Ideas. Technology. Possibilities.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/inter-400.woff" as="font" type="font/woff" crossorigin>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&amp;display=swap">
{css}<script src="/assets/js/theme-init.js"></script>
<script type="module" src="/assets/js/main.js"></script>
{structured_data(meta)}
</head>
<body>
{header(meta["url"])}
<main id="main" tabindex="-1">
{page_head}
{body}
</main>
{footer()}
</body>
</html>
'''


# ---------- components ----------
def tool_card(t, level=3, filterable=False):
    data = f' data-item data-category="{e(t["category"])}"' if filterable else ""
    if t["status"] != "available":
        return (f'<article class="card card--soon"{data}>{icon("soon")}<h{level}>{e(t["name"])}</h{level}>'
                f'<p>{e(t["category"])}</p><p class="card-foot"><span class="tag">Coming Soon</span></p></article>')
    return (f'<article class="card card--link"{data}>{icon(t["icon"])}<h{level}><a href="{t["url"]}">{e(t["name"])}</a></h{level}>'
            f'<p>{e(t["description"])}</p><span class="card-foot more" aria-hidden="true">Open tool →</span></article>')


def reading_time(slug):
    text = re.sub(r"<[^>]+>", " ", (SRC / "articles" / f"{slug}.html").read_text(encoding="utf-8"))
    return max(1, round(len(text.split()) / 200))


def nice_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d:%B %Y}"


def article_meta(a):
    return f'<p class="meta"><time datetime="{a["date"]}">{nice_date(a["date"])}</time> · {reading_time(a["slug"])} min read</p>'


def article_card(a, level=3, topic=False, filterable=False):
    data = f' data-item data-category="{a["category"]}"' if filterable else ""
    label = a["topic"] if topic else CAT[a["category"]]["name"]
    demo = '<li><span class="tag tag--demo">Demo content</span></li>' if a["demo"] else ""
    return (f'<article class="card card--link"{data}><div class="media"><img src="{a["image"]}" alt="" width="640" height="360" loading="lazy"></div>'
            f'<ul class="tags"><li><span class="tag tag--accent">{e(label)}</span></li>{demo}</ul>'
            f'<h{level}><a href="/blog/{a["slug"]}/">{e(a["title"])}</a></h{level}><p>{e(a["summary"])}</p>'
            f'<div class="card-foot">{article_meta(a)}</div></article>')


def link_button(label, url):
    if url:
        return f'<a class="btn" href="{e(url)}" rel="noopener">{label}</a>'
    return f'<span class="btn" aria-disabled="true">{label}: not available</span>'


def project_card(p, level=3, filterable=False):
    data = f' data-item data-category="{e(p["category"])}" data-stack="{e("|".join(p["stack"]))}"' if filterable else ""
    stack = "".join(f'<li><span class="tag">{e(s)}</span></li>' for s in p["stack"])
    cls = "tag--demo" if p["status"] == "Sample" else "tag--accent"
    return (f'<article class="card"{data}><div class="media"><img src="{p["image"]}" alt="Abstract illustration for {e(p["title"])}" width="640" height="360" loading="lazy"></div>'
            f'<p><span class="tag {cls}">{e(p["status"])}</span></p><h{level}>{e(p["title"])}</h{level}><p>{e(p["description"])}</p>'
            f'<ul class="tags" aria-label="Technology stack">{stack}</ul>'
            f'<div class="card-foot actions">{link_button("Live demo", p["liveUrl"])}{link_button("GitHub", p["githubUrl"])}</div></article>')


def venture_card(v, level=3):
    return (f'<article class="card"><p><span class="tag tag--accent">{e(v["status"])}</span></p>'
            f'<h{level}>{e(v["name"])}</h{level}><p>{e(v["description"])}</p></article>')


def affiliate_card(item, example=False):
    link = ('<span class="btn" aria-disabled="true">No link</span>' if example else
            f'<a class="btn" href="{e(item["url"])}" rel="sponsored nofollow noopener" target="_blank">View product</a>')
    return (f'<article class="card affiliate"><div class="media"><img src="{e(item["image"])}" alt="{e(item["name"])}" width="640" height="360" loading="lazy"></div>'
            f'<p><span class="tag">{e(item["label"])}</span></p><h3>{e(item["name"])}</h3><p>{e(item["description"])}</p>{link}'
            f'<p class="disclosure">Affiliate disclosure: a purchase through this link may earn midhun.tech a commission at no extra cost to you.</p></article>')


def options(values):
    return "".join(f'<option value="{e(v)}">{e(v)}</option>' for v in values)


def tags(values):
    return '<ul class="tags">' + "".join(f'<li><span class="tag">{e(v)}</span></li>' for v in values) + "</ul>"


def network():
    nodes = [(60, 110), (170, 40), (330, 60), (420, 170), (390, 330), (250, 400), (90, 340), (40, 230)]
    centre = (235, 220)
    ring = " ".join(("M" if i == 0 else "L") + f"{x} {y}" for i, (x, y) in enumerate(nodes)) + "Z"
    spokes = "".join(f"M{centre[0]} {centre[1]}L{x} {y}" for x, y in nodes)
    dots = "".join(f'<circle class="node" cx="{x}" cy="{y}" r="8"/><circle class="pulse" cx="{x}" cy="{y}" r="3"/>' for x, y in nodes)
    return f'''<svg class="network" viewBox="0 0 470 440" aria-hidden="true">
<path class="edge" d="{ring}{spokes}"/><path class="flow" d="{ring}"/><path class="flow b" d="M60 110L235 220L390 330M330 60L235 220L90 340"/>
<g class="float"><path class="face top" d="M235 140l70 40-70 40-70-40z"/><path class="face" d="M165 180l70 40v80l-70-40z"/><path class="face" d="M305 180l-70 40v80l70-40z"/><path class="edge" d="M200 160l70 40v80M270 160l-70 40v80"/></g>
{dots}</svg>'''


def newsletter():
    return ('<form data-newsletter novalidate><div class="field"><label for="nl-email">Email address</label>'
            '<input id="nl-email" type="email" autocomplete="email" placeholder="name@example.com" aria-describedby="nl-note"></div>'
            '<button class="btn btn--primary">Subscribe</button></form><p class="form-status" role="alert"></p>'
            '<p class="hint" id="nl-note">Not yet connected: subscriptions open once an email service is set up.</p>')


def tokens(meta):
    live = [t for t in TOOLS if t["status"] == "available"]
    soon = [t for t in TOOLS if t["status"] != "available"]
    home_cats = [("Smart Tools", "Useful online utilities and calculators.", "/tools/", "percent"),
                 ("Technology Insights", "Software engineering, AI, cloud and emerging technologies.", "/blog/", "insight"),
                 ("Life Hacks", "Practical everyday tips and productivity discoveries.", "/blog/categories/#life-hacks", "hack"),
                 ("Projects & Experiments", "Personal projects, applications and technical experiments.", "/projects/", "project"),
                 ("Digital Ventures", "Business ideas, products and entrepreneurial initiatives.", "/ventures/", "venture")]
    feat = next((a for a in ARTICLES if a.get("featured")), ARTICLES[0])
    demo_tag = '<span class="tag tag--demo">Demo content</span>' if feat["demo"] else ""
    sections = []
    for c in CATS:
        cards = "".join(article_card(a) for a in ARTICLES if a["category"] == c["slug"]) or '<p class="meta">No articles yet.</p>'
        sections.append(f'<section id="{c["slug"]}" class="section"><h2>{e(c["name"])}</h2><p>{e(c["description"])}</p><div class="grid">{cards}</div></section>')
    if RESOURCES["affiliates"]:
        aff = f'<div class="grid">{"".join(affiliate_card(a) for a in RESOURCES["affiliates"])}</div>'
    else:
        example = {"image": "/assets/images/cover-productivity.svg", "label": "Example layout", "name": "Product name",
                   "description": "A short, honest reason for recommending it. This is not a real product."}
        aff = f'<p>No products are recommended yet. The card below shows the layout future recommendations will use.</p><div class="grid">{affiliate_card(example, True)}</div>'
    own = meta.get("url")
    return {
        "network": network(),
        "home_categories": "".join(f'<article class="card card--link">{icon(i)}<h3><a href="{h}">{e(n)}</a></h3><p>{d}</p></article>' for n, d, h, i in home_cats),
        "featured_tools": "".join(tool_card(t) for t in live if t["featured"]),
        "soon_preview": "".join(tool_card(t) for t in soon[:2]),
        "all_tools": "".join(tool_card(t, 2, True) for t in TOOLS),
        "related_tools": "".join(tool_card(t) for t in [x for x in live if x["url"] != own][:3]),
        "tool_category_options": options(dict.fromkeys(t["category"] for t in TOOLS)),
        "profile_intro": e(PROFILE["intro"]),
        "skill_tags": tags([i for g in PROFILE["expertise"] for i in g["items"]]),
        "timeline": '<ol class="timeline">' + "".join(f'<li><span class="when">{e(t["when"])}</span><h3>{e(t["title"])}</h3><p>{e(t["text"])}</p></li>' for t in PROFILE["timeline"]) + "</ol>",
        "expertise": "".join(f'<article class="card"><h3>{e(g["group"])}</h3>{tags(g["items"])}</article>' for g in PROFILE["expertise"]),
        "interests": tags(PROFILE["interests"]),
        "philosophy": "".join(f'<article class="card"><h3>{e(p["title"])}</h3><p>{e(p["text"])}</p></article>' for p in PROFILE["philosophy"]),
        "home_articles": "".join(article_card(a, topic=True) for a in ARTICLES),
        "all_articles": "".join(article_card(a, filterable=True) for a in ARTICLES),
        "featured_article": (f'<article class="featured"><img src="{feat["image"]}" alt="" width="640" height="360"><div>'
                             f'<p><span class="tag tag--accent">{e(CAT[feat["category"]]["name"])}</span> {demo_tag}</p>'
                             f'<h3><a href="/blog/{feat["slug"]}/">{e(feat["title"])}</a></h3><p>{e(feat["summary"])}</p>{article_meta(feat)}</div></article>'),
        "blog_category_options": "".join(f'<option value="{c["slug"]}">{e(c["name"])}</option>' for c in CATS),
        "category_sections": "".join(sections),
        "home_projects": "".join(project_card(p) for p in PROJECTS if p["featured"]),
        "all_projects": "".join(project_card(p, 2, True) for p in PROJECTS),
        "project_category_options": options(dict.fromkeys(p["category"] for p in PROJECTS)),
        "project_stack_options": options(sorted({s for p in PROJECTS for s in p["stack"]})),
        "home_ventures": "".join(venture_card(v) for v in VENTURES[:4]),
        "all_ventures": "".join(venture_card(v, 2) for v in VENTURES),
        "resource_links": "".join(f'<article class="card card--link"><h3><a href="{e(r["url"])}" rel="noopener">{e(r["name"])}</a></h3><p>{e(r["description"])}</p></article>' for r in RESOURCES["links"]),
        "affiliates": aff,
        "newsletter": newsletter(),
        "social_items": social_items(),
    }


def render(body, meta):
    values = tokens(meta)

    def sub(m):
        key = m.group(1)
        return ad(key[3:]) if key.startswith("ad:") else values[key]
    return re.sub(r"\{\{([\w:-]+)\}\}", sub, body)


def article_page(a):
    body = (SRC / "articles" / f'{a["slug"]}.html').read_text(encoding="utf-8")
    toc = []

    def anchor(m):
        ident = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", m.group(1)).lower()).strip("-")
        toc.append(f'<li><a href="#{ident}">{m.group(1)}</a></li>')
        return f'<h2 id="{ident}">{m.group(1)}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", anchor, body)
    meta = {"url": f'/blog/{a["slug"]}/', "title": f'{a["title"]} | midhun.tech', "description": a["summary"],
            "crumb": a["title"], "parent": ["Blog", "/blog/"], "noindex": a["demo"]}
    if not a["demo"]:
        meta["article"] = a
    cat = CAT[a["category"]]
    related = sorted((x for x in ARTICLES if x["slug"] != a["slug"]), key=lambda x: x["category"] != a["category"])[:3]
    notes = ""
    if a["demo"]:
        notes += '<p class="notice"><strong>Demonstration content.</strong> This sample article shows the layout and is not a published post.</p>'
    if a.get("affiliate"):
        notes += '<p class="notice">Affiliate disclosure: some links here may earn midhun.tech a commission at no extra cost to you.</p>'
    content = f'''<article class="section"><div class="wrap">
{breadcrumbs(meta)}
<p><a class="tag tag--accent" href="/blog/categories/#{cat["slug"]}">{e(cat["name"])}</a></p>
<h1>{e(a["title"])}</h1>
<p class="meta">By {e(a["author"])} · <time datetime="{a["date"]}">{nice_date(a["date"])}</time> · {reading_time(a["slug"])} min read</p>
{ad("article-banner")}
<div class="article-layout">
<div class="prose">
<img class="article-cover" src="{a["image"]}" alt="Abstract network illustration" width="640" height="360">
{notes}
{body}
<h2>Share this article</h2><div class="actions" data-share></div>
</div>
<aside class="sidebar" aria-label="Article sidebar"><nav class="panel toc" aria-label="Table of contents"><h2>On this page</h2><ol>{"".join(toc)}</ol></nav>{ad("article-sidebar")}</aside>
</div></div></article>
{ad("between-articles")}
<section class="section section--alt"><div class="wrap"><h2>Related articles</h2><div class="grid">{"".join(article_card(x) for x in related)}</div></div></section>'''
    return meta, content


def write(url, text):
    path = PUB / url.lstrip("/")
    if url.endswith("/"):
        path /= "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main():
    indexed = []
    for source in sorted((SRC / "pages").rglob("*.html")):
        raw = source.read_text(encoding="utf-8")
        first, body = raw.split("\n", 1)
        meta = json.loads(first[len("<!--meta "):-len(" -->")])
        write(meta["url"], document(meta, render(body, meta)))
        if not meta.get("noindex"):
            indexed.append((meta["url"], None))
    for a in ARTICLES:
        meta, content = article_page(a)
        write(meta["url"], document(meta, content))
        if not a["demo"]:
            indexed.append((meta["url"], a["date"]))
    urls = "".join(f'  <url><loc>{SITE["url"]}{u}</loc>{f"<lastmod>{d}</lastmod>" if d else ""}</url>\n' for u, d in sorted(indexed, key=lambda x: x[0]))
    (PUB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n", encoding="utf-8")
    (PUB / "robots.txt").write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE["url"]}/sitemap.xml\n', encoding="utf-8")
    print(f"Built {len(list(PUB.rglob('*.html')))} HTML pages, {len(indexed)} in sitemap.")


if __name__ == "__main__":
    main()
