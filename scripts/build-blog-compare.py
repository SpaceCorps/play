#!/usr/bin/env python3
"""Build the blog's hand-written posts: the comparisons (SpaceCorps 2027 against other space games)
and the video guides.

They are written by hand, unlike the daily posts. Their sources live in posts/, outside blog/, because
the daily blog job rewrites blog/ and has deleted posts it did not write: posts/<slug>/index.md with a small front matter that
says `series: "compare"` (the overall comparison also says `hub: "yes"`) or `series: "guide"` (a guide
with a YouTube video: `video`, `video_name`, `video_duration`, `video_uploaded`; its picture in
`image` is the video's thumbnail). Their own pictures are in posts/img/ and are copied to img/blog/.
This script
  - turns every one into the page blog/<slug>/index.html, with the source beside it as index.md;
  - makes its social card img/blog/<slug>-og.jpg (only when missing);
  - puts the posts into the blog's index (blog/index.html, blog/index.md) and RSS feed (blog/feed.xml),
    by date among the daily posts, removing its own earlier copies first;
  - writes the <!-- compare:begin --> ... <!-- compare:end --> block of sitemap.xml.

The site's image build runs it (scripts/build-site.py), so nothing it makes needs to be committed. It is
idempotent: python3 scripts/build-blog-compare.py

The sitemap's lastmod of a post is its front matter's `updated` date, written by hand when the text
changes, so a rebuild or a redeploy never moves it. Stdlib only, plus Pillow for the social cards.
"""
import html
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://play.spacecorps.tech"
SRC = os.path.join(ROOT, "blog")
POSTS = os.path.join(ROOT, "posts")


# ---------------------------------------------------------------- front matter and Markdown

def parse(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        sys.exit(f"{path}: no front matter")
    meta = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        k, _, v = line.partition(":")
        v = v.strip()
        if v.startswith('"') and v.endswith('"'):
            v = json.loads(v)
        meta[k.strip()] = v
    for key in ("title", "description", "date", "updated", "image", "image_alt"):
        if key not in meta:
            sys.exit(f"{path}: front matter lacks {key}")
    return meta, text[m.end():]


def slugify(text):
    text = re.sub(r"<[^>]+>", "", text).lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def inline(text):
    """Escape, then render links, bold, italics and code."""
    out, pos = [], 0
    for m in re.finditer(r"`([^`]+)`", text):
        out.append(inline_plain(text[pos:m.start()]))
        out.append("<code>" + html.escape(m.group(1)) + "</code>")
        pos = m.end()
    out.append(inline_plain(text[pos:]))
    return "".join(out)


def inline_plain(text):
    links = []

    def keep(m):
        links.append((m.group(1), m.group(2)))
        return f"\x00{len(links) - 1}\x00"

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", keep, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)

    def back(m):
        label, href = links[int(m.group(1))]
        ext = href.startswith("http") and not href.startswith(SITE) and "spacecorps.tech" not in href \
            and "space3d.dev" not in href
        rel = ' rel="noopener"' if ext else ""
        return f'<a href="{html.escape(href)}"{rel}>{inline_plain(label)}</a>'

    return re.sub(r"\x00(\d+)\x00", back, text)


def render(md):
    """A small Markdown subset: ## and ### headings, paragraphs, - and 1. lists, > quotes, | tables,
    and a picture alone on its line (![alt](src "caption")), which becomes a figure."""
    lines = md.strip("\n").split("\n")
    out, toc, i = [], [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("# "):
            i += 1  # the title comes from the front matter
            continue
        m = re.match(r"^(#{2,3}) (.+)$", line)
        if m:
            level, text = len(m.group(1)), m.group(2).strip()
            hid = slugify(text)
            if level == 2:
                toc.append((hid, text))
            out.append(f'<h{level} id="{hid}">{inline(text)}</h{level}>')
            i += 1
            continue
        m = re.match(r'^!\[([^\]]*)\]\((\S+?)(?: "([^"]*)")?\)$', line.strip())
        if m:
            alt, src, cap = m.group(1), m.group(2), m.group(3) or m.group(1)
            out.append(f'<figure class="inline"><img src="{html.escape(src)}" alt="{html.escape(alt)}" '
                       f'loading="lazy"><figcaption>{inline(cap)}</figcaption></figure>')
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not re.match(r"^:?-+:?$", r[0] or "-")]
            t = ['<div class="tbl"><table><thead><tr>']
            t += [f"<th>{inline(c)}</th>" for c in head]
            t.append("</tr></thead><tbody>")
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue
        if re.match(r"^(- |\d+\. )", line):
            tag = "ol" if line[0].isdigit() else "ul"
            items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                i += 1
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip()
                    i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(t)}</li>" for t in items) + f"</{tag}>")
            continue
        if line.startswith("> "):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i][1:].strip())
                i += 1
            out.append(f"<blockquote><p>{inline(' '.join(quote))}</p></blockquote>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||- |\d+\. |> |!\[)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out), toc


def words(md):
    return len(re.findall(r"[A-Za-z0-9][\w'’.-]*", re.sub(r"\]\([^)]*\)", "]", md)))


# ---------------------------------------------------------------- page

STYLE = """<style>
  :root { --bg:#141312; --fg:#e8e4de; --muted:#9c9689; --card:#1d1b19; --border:#332f2b; --accent:#e5a93c; --accent-hover:#f3be5d; }
  * { box-sizing:border-box; margin:0; padding:0; }
  body { background:var(--bg); color:var(--fg); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; padding:24px; line-height:1.7; }
  img { max-width:100%; height:auto; display:block; }
  .container { max-width:1000px; margin:0 auto; }
  article { max-width:760px; margin:0 auto; }
  .back { display:inline-block; margin-bottom:20px; font-size:.95rem; }
  h1 { font-size:2rem; line-height:1.25; font-weight:700; margin:20px 0 12px; }
  h2 { font-size:1.4rem; line-height:1.3; margin:40px 0 12px; color:var(--accent); }
  h3 { font-size:1.12rem; margin:28px 0 8px; }
  p, li, blockquote { color:#c9c4bb; margin-bottom:14px; }
  ul, ol { padding-left:24px; margin-bottom:14px; } strong { color:var(--fg); }
  blockquote { border-left:3px solid var(--accent); padding-left:14px; }
  code { background:var(--card); border:1px solid var(--border); border-radius:4px; padding:1px 5px; font-size:.92em; }
  a { color:var(--accent); text-decoration:none; } a:hover { color:var(--accent-hover); text-decoration:underline; }
  figure { margin:0 0 32px; }
  .hero { width:100%; border-radius:12px; border:1px solid var(--border); background:var(--card); }
  .meta { color:var(--muted); font-size:.9rem; margin-bottom:14px; }
  .toc { background:var(--card); border:1px solid var(--border); border-radius:10px; padding:16px 20px; margin:0 0 32px; }
  .toc strong { display:block; margin-bottom:6px; } .toc ol { margin:0; } .toc li { margin-bottom:4px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(220px,1fr)); gap:14px; margin:20px 0 28px; align-items:start; }
  .card { background:var(--card); border:1px solid var(--border); border-radius:12px; overflow:hidden; color:var(--fg); display:block; }
  .card:hover { border-color:var(--accent); text-decoration:none; } .card img { width:100%; aspect-ratio:16/9; object-fit:cover; }
  .card div { padding:10px 12px; } .card small { color:var(--muted); display:block; line-height:1.4; margin-top:4px; }
  .tags { display:flex; flex-wrap:wrap; gap:8px; margin-bottom:24px; }
  .tags span { background:var(--card); border:1px solid var(--border); border-radius:999px; padding:2px 10px; font-size:.8rem; color:var(--muted); }
  figure.inline { margin:0 0 32px; }
  figure.inline img, figure.inline video { display:block; max-width:100%; height:auto; border-radius:8px; }
  figcaption { color:#a8a29e; font-size:14px; margin-top:8px; }
  .tbl { overflow-x:auto; margin:0 0 24px; } table { border-collapse:collapse; width:100%; } th, td { text-align:left; padding:8px 10px; border-bottom:1px solid #2d2a26; font-size:15px; vertical-align:top; }
  th { color:var(--fg); }
  .related { margin:36px 0 0; padding-top:8px; border-top:1px solid #2d2a26; }
  .related ul { padding-left:20px; }
  .cta { display:flex; gap:10px; flex-wrap:wrap; margin:28px 0; }
  .btn { background:var(--accent); color:#1a1306; padding:9px 18px; border-radius:8px; font-weight:600; } .btn:hover { background:var(--accent-hover); text-decoration:none; color:#1a1306; }
  .btn.alt { background:transparent; color:var(--accent); border:1px solid var(--accent); }
  .note { background:var(--card); border:1px solid var(--border); border-radius:10px; padding:12px 16px; margin:0 0 28px; font-size:.92rem; color:var(--muted); }
  footer p { font-size:.85rem; margin-top:32px; color:var(--muted); }
  footer p.family { margin-top:8px; }
  figure.video iframe { display:block; width:100%; aspect-ratio:16/9; border:0; border-radius:12px; background:#000; }
</style>"""


def esc(s):
    return html.escape(s, quote=True)


def abs_url(src):
    return src if src.startswith("http") else SITE + "/" + src.lstrip("/")


def post_url(slug):
    return f"{SITE}/blog/{slug}/"


def video_frame(meta):
    """The video as a youtube-nocookie iframe whose srcdoc is only our own thumbnail and a play link, so
    nothing is asked of YouTube until the reader presses play."""
    url = f"https://www.youtube-nocookie.com/embed/{meta['video']}"
    name = esc(meta["video_name"])
    poster = esc(meta["image"])
    doc = ("<style>*{margin:0;padding:0}a{display:block;height:100vh;position:relative}img{width:100%;height:100%;object-fit:cover}"
           "span{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);background:#e5a93c;color:#1a1306;"
           "border-radius:12px;padding:12px 26px;font:600 16px sans-serif}</style>"
           f'<a href="{url}?autoplay=1"><img src="{poster}" alt=""><span>&#9654; Play video</span></a>')
    return (f'<figure class="video"><iframe src="{url}" srcdoc="{html.escape(doc, quote=True)}" title="{name}" '
            'loading="lazy" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen '
            'referrerpolicy="strict-origin-when-cross-origin"></iframe>'
            f'<figcaption>{name}. The video loads from YouTube when you press play. '
            f'<a href="https://youtu.be/{meta["video"]}" rel="noopener">Watch it on YouTube</a>.</figcaption></figure>')


FAMILY = ('<p class="family">More from SpaceCorps: <a href="https://spacecorps.tech/">spacecorps.tech</a> · '
          'built on <a href="https://space3d.dev/">Space3d</a></p>')

COMPARE_NOTE = ("Written by the SpaceCorps team, who make SpaceCorps 2027, so read it as a maker's view: we try to be fair, "
                "describe other games only from their makers' own pages and public facts, and link them so you can check. "
                "Spotted something wrong or out of date? Tell us on <a href=\"https://github.com/SpaceCorps/play/issues\">GitHub</a> "
                "or Discord. Every screenshot of SpaceCorps 2027 is a real frame from the game. Other games' names and trademarks "
                "belong to their owners; this page is not endorsed by them.")

GUIDE_NOTE = ("Written by the SpaceCorps team. SpaceCorps 2027 is in Early Access, so details can change; the "
              "<a href=\"https://play.spacecorps.tech/wiki.html\">wiki</a> is rebuilt from the game at every release. "
              "Spotted something wrong? Tell us on <a href=\"https://github.com/SpaceCorps/play/issues\">GitHub</a> or Discord.")


def page(slug, meta, md, articles, hub):
    url = post_url(slug)
    title = meta["title"]
    body, toc = render(md)
    n = words(md)
    image = abs_url(meta["image"])
    og = f"{SITE}/img/blog/{slug}-og.jpg"
    tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    rel = "../.."
    ld_article = {
        "@context": "https://schema.org", "@type": "BlogPosting" if meta["series"] == "guide" else "Article",
        "headline": title,
        "description": meta["description"], "image": [image],
        "datePublished": meta["date"], "dateModified": meta["updated"],
        "author": {"@type": "Organization", "name": "SpaceCorps", "url": "https://spacecorps.tech"},
        "publisher": {"@type": "Organization", "name": "SpaceCorps", "url": "https://spacecorps.tech",
                      "logo": {"@type": "ImageObject", "url": f"{SITE}/img/apple-touch-icon.png"}},
        "mainEntityOfPage": url, "wordCount": n, "inLanguage": "en",
        "keywords": meta.get("keywords", ""),
        "about": [{"@type": "VideoGame", "name": "SpaceCorps 2027", "url": SITE + "/"}],
    }
    if meta.get("rival"):
        rival = {"@type": "VideoGame", "name": meta["rival"]}
        if meta.get("rival_url"):
            rival["url"] = meta["rival_url"]
        ld_article["about"].append(rival)
    crumbs = [("SpaceCorps 2027", SITE + "/"), ("Blog", f"{SITE}/blog/"), (title, url)]
    ld_crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n_, "item": u} for i, (n_, u) in enumerate(crumbs)]}
    faq = re.findall(r"^### (.+\?)\n\n(.+?)(?=\n\n|\Z)", md.split("## Questions pilots ask")[-1], re.M | re.S) \
        if "## Questions pilots ask" in md else []
    lds = [ld_article, ld_crumbs]
    guide = meta["series"] == "guide"
    if guide:
        lds.append({"@context": "https://schema.org", "@type": "VideoObject", "name": meta["video_name"],
                    "description": meta["description"], "thumbnailUrl": [image], "uploadDate": meta["video_uploaded"],
                    "duration": meta["video_duration"], "embedUrl": f"https://www.youtube-nocookie.com/embed/{meta['video']}",
                    "url": f"https://www.youtube.com/watch?v={meta['video']}"})
    if faq:
        lds.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer",
             "text": re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", a).replace("**", "")}} for q, a in faq]})
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)

    is_hub = slug == hub
    if is_hub and "<!-- grid -->" in md:
        at = md.split("<!-- grid -->")[0].count("\n## ")
        toc.insert(at, ("every-comparison", "Every comparison"))
    toc_html = ""
    if len(toc) >= 4:
        toc_html = ('<nav class="toc" aria-label="Contents"><strong>In this article</strong><ol>'
                    + "".join(f'<li><a href="#{h}">{inline(t)}</a></li>' for h, t in toc) + "</ol></nav>")

    grid = ""
    if is_hub:
        cards = []
        for s, m in articles:
            if s == hub or m["series"] != "compare":
                continue
            cards.append(f'<a class="card" href="{post_url(s)}"><img src="{esc(abs_url(m.get("thumb", m["image"])))}" '
                         f'alt="" loading="lazy"><div><strong>SpaceCorps 2027 vs {esc(m["rival"])}</strong>'
                         f'<small>{esc(m.get("card", ""))}</small></div></a>')
        grid = '<h2 id="every-comparison">Every comparison</h2><div class="grid">' + "".join(cards) + "</div>"
        marker = "<p>&lt;!-- grid --&gt;</p>"
        body = body.replace(marker, grid) if marker in body else body + grid

    related = ""
    if not is_hub and not guide:
        others = [(s, m) for s, m in articles if m["series"] == "compare" and s != hub and s != slug]
        related = ('<section class="related"><h2 id="more-comparisons">More comparisons</h2><ul>'
                   f'<li><a href="{post_url(hub)}">SpaceCorps 2027 against every space MMO: the overall comparison</a></li>'
                   + "".join(f'<li><a href="{post_url(s)}">SpaceCorps 2027 vs {esc(m["rival"])}</a></li>' for s, m in others)
                   + "</ul></section>")

    mins = max(1, round(n / 220))
    lead = video_frame(meta) if guide else (f'<figure><img class="hero" src="{esc(image)}" alt="{esc(meta["image_alt"])}" '
                                            f'fetchpriority="high"><figcaption>{esc(meta["image_alt"])}</figcaption></figure>')
    note = GUIDE_NOTE if guide else COMPARE_NOTE
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | SpaceCorps 2027</title>
<meta name="description" content="{esc(meta['description'])}"><meta name="keywords" content="{esc(meta.get('keywords', ''))}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta name="author" content="SpaceCorps">
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/markdown" href="{url}index.md">
<link rel="alternate" type="application/rss+xml" title="SpaceCorps 2027 · Blog" href="{SITE}/blog/feed.xml">
<link rel="icon" href="{rel}/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" sizes="180x180" href="{rel}/img/apple-touch-icon.png">
<meta property="og:site_name" content="SpaceCorps 2027"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(meta['description'])}">
<meta property="og:type" content="article"><meta property="og:url" content="{url}"><meta property="og:locale" content="en_GB"><meta property="article:published_time" content="{meta['date']}"><meta property="article:modified_time" content="{meta['updated']}">
<meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(meta['image_alt'])}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#141312">
{ld}
{STYLE}
</head>
<body>
<main class="container">
  <a class="back" href="{SITE}/blog/">&larr; SpaceCorps 2027 blog</a>
<article><h1>{esc(title)}</h1><div class="meta">Published <time datetime="{meta['date']}">{meta['date']}</time> · updated <time datetime="{meta['updated']}">{meta['updated']}</time> · {mins} min read</div><div class="tags">{''.join(f'<span>{esc(t)}</span>' for t in tags)}</div>{lead}
{toc_html}
{body}
<div class="cta"><a class="btn" href="{SITE}/">Download SpaceCorps 2027</a><a class="btn alt" href="{SITE}/wiki.html">Read the wiki</a><a class="btn alt" href="https://discord.gg/VjW67tkrTb" rel="noopener">Join the Discord</a></div>
{related}
</article>
  <footer><p>{note}</p>{FAMILY}</footer>
</main>
</body>
</html>
"""


# ---------------------------------------------------------------- social card

def og_card(slug, meta):
    out = os.path.join(ROOT, "img", "blog", f"{slug}-og.jpg")
    if os.path.exists(out):
        return
    src = meta["image"]
    if src.startswith(SITE):
        src = src[len(SITE):]
    path = os.path.join(ROOT, src.split("?", 1)[0].lstrip("/"))
    try:
        from PIL import Image
    except ImportError:
        print(f"warning: Pillow missing, no social card for {slug or 'overview'}")
        return
    im = Image.open(path).convert("RGB")
    w, h = im.size
    target = 1200 / 630
    if w / h > target:
        nw = int(h * target)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / target)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.resize((1200, 630), Image.LANCZOS).save(out, "JPEG", quality=85, optimize=True)


# ---------------------------------------------------------------- blog index, feed, sitemap

def strip_ours(text, slugs, pattern):
    for s in slugs:
        text = re.sub(pattern.format(re.escape(post_url(s))), "", text, flags=re.S)
    return text


def insert_by_date(text, entries, item_re, date_of):
    """Put the entries, in their order, before the first existing item of the same or an earlier date,
    so on a day with daily posts the comparison posts come first."""
    for date, entry in sorted(list(reversed(entries)), key=lambda e: e[0]):
        pos = None
        for m in re.finditer(item_re, text, flags=re.S):
            if date_of(m.group(0)) <= date:
                pos = m.start()
                break
        if pos is None:
            ends = [m.end() for m in re.finditer(item_re, text, flags=re.S)]
            if not ends:
                raise SystemExit("no items found to anchor on")
            pos = ends[-1]
        text = text[:pos] + entry + text[pos:]
    return text


def merge_index(posts):
    slugs = [s for s, _ in posts]
    path = os.path.join(SRC, "index.html")
    text = open(path, encoding="utf-8").read()
    text = strip_ours(text, slugs, r'<a class="card" href="{}">.*?</a>')
    entries = []
    for s, m in posts:
        thumb = abs_url(m.get("thumb", m["image"]))
        entries.append((m["date"], f'<a class="card" href="{post_url(s)}"><img loading="lazy" width="640" height="360" src="{esc(thumb)}" '
                        f'alt="{esc(m["image_alt"])}"><div><strong>{esc(m["title"])}</strong><br><small>{m["date"]}</small></div></a>'))
    text = insert_by_date(text, entries, r'<a class="card" href="[^"]+">.*?</a>',
                          lambda h: re.search(r"<small>(\d{4}-\d\d-\d\d)", h).group(1))
    open(path, "w", encoding="utf-8").write(text)

    path = os.path.join(SRC, "index.md")
    text = open(path, encoding="utf-8").read()
    text = strip_ours(text, slugs, r"- \d{{4}}-\d\d-\d\d: \[[^\n]*\]\({}index\.md\)[^\n]*\n")
    entries = [(m["date"], f"- {m['date']}: [{m['title']}]({post_url(s)}index.md): {m['description']}\n") for s, m in posts]
    text = insert_by_date(text, entries, r"- \d{4}-\d\d-\d\d: [^\n]*\n", lambda l: l[2:12])
    open(path, "w", encoding="utf-8").write(text)


def merge_feed(posts, bodies):
    import email.utils
    from datetime import datetime, timezone
    slugs = [s for s, _ in posts]
    path = os.path.join(SRC, "feed.xml")
    text = open(path, encoding="utf-8").read()
    text = strip_ours(text, slugs, r"<item><title>[^<]*</title><link>{}</link>.*?</item>")
    entries = []
    for s, m in posts:
        day = datetime.strptime(m["date"], "%Y-%m-%d").replace(hour=12, tzinfo=timezone.utc)
        og = os.path.join(ROOT, "img", "blog", f"{s}-og.jpg")
        size = os.path.getsize(og) if os.path.exists(og) else 0
        content = bodies[s].replace("]]>", "]]]]><![CDATA[>")
        entries.append((m["date"], f"<item><title>{esc(m['title'])}</title><link>{post_url(s)}</link><guid>{post_url(s)}</guid>"
                        f"<pubDate>{email.utils.format_datetime(day)}</pubDate><description>{esc(m['description'])}</description>"
                        f"<content:encoded><![CDATA[{content}]]></content:encoded>"
                        f'<enclosure url="{SITE}/img/blog/{s}-og.jpg" type="image/jpeg" length="{size}"/></item>'))

    def feed_date(item):
        d = re.search(r"<pubDate>([^<]+)</pubDate>", item).group(1)
        return email.utils.parsedate_to_datetime(d).strftime("%Y-%m-%d")

    text = insert_by_date(text, entries, r"<item>.*?</item>", feed_date)
    open(path, "w", encoding="utf-8").write(text)


# ---------------------------------------------------------------- main

def main():
    posts = []
    pictures = os.path.join(POSTS, "img")
    os.makedirs(os.path.join(ROOT, "img", "blog"), exist_ok=True)
    for name in sorted(os.listdir(pictures)):
        shutil.copyfile(os.path.join(pictures, name), os.path.join(ROOT, "img", "blog", name))
    for name in sorted(os.listdir(POSTS)):
        p = os.path.join(POSTS, name, "index.md")
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            head = f.read(2000)
        if not re.search(r'^series: "(compare|guide)"$', head, re.M):
            continue
        meta, md = parse(p)
        posts.append((name, meta, md))
    hubs = [s for s, m, _ in posts if m.get("hub") == "yes"]
    if len(hubs) != 1:
        sys.exit(f"want exactly one comparison post with hub: \"yes\", found {len(hubs)}")
    hub = hubs[0]
    # Guides first (newest work), then the hub and the comparisons in their order.
    order = [(s, m) for s, m, _ in sorted(posts, key=lambda a: (a[1]["series"] != "guide",
             0 if a[0] == hub else int(a[1].get("order", 99)), a[0]))]

    bodies = {}
    for slug, meta, md in posts:
        os.makedirs(os.path.join(SRC, slug), exist_ok=True)
        shutil.copyfile(os.path.join(POSTS, slug, "index.md"), os.path.join(SRC, slug, "index.md"))
        with open(os.path.join(SRC, slug, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(page(slug, meta, md, order, hub))
        bodies[slug] = render(md)[0].replace("<p>&lt;!-- grid --&gt;</p>", "")
        og_card(slug, meta)

    merge_index(order)
    merge_feed(order, bodies)

    urls = []
    for slug, meta in order:
        urls.append(f"  <url><loc>{post_url(slug)}</loc><lastmod>{meta['updated']}</lastmod><priority>{'0.7' if slug == hub or meta['series'] == 'guide' else '0.6'}</priority>"
                    f"<image:image><image:loc>{esc(abs_url(meta['image']))}</image:loc>"
                    f"<image:caption>{esc(meta['image_alt'])}</image:caption></image:image></url>")
    block = "<!-- compare:begin -->\n" + "\n".join(urls) + "\n<!-- compare:end -->\n"
    sm = os.path.join(ROOT, "sitemap.xml")
    with open(sm, encoding="utf-8") as f:
        sitemap = f.read()
    if "<!-- compare:begin -->" in sitemap:
        sitemap = re.sub(r"<!-- compare:begin -->.*?<!-- compare:end -->\n", lambda _: block, sitemap, flags=re.S)
    elif "<!-- daily:begin -->" in sitemap:
        sitemap = sitemap.replace("<!-- daily:begin -->", block + "<!-- daily:begin -->", 1)
    else:
        sitemap = sitemap.replace("</urlset>", block + "</urlset>")
    with open(sm, "w", encoding="utf-8") as f:
        f.write(sitemap)
    print(f"built {len(posts)} hand-written posts into the blog, its index and feed; sitemap block of {len(urls)} urls")
    return 0


if __name__ == "__main__":
    sys.exit(main())
