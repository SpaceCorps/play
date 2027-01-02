#!/usr/bin/env python3
"""Build the site that is served, from the files of this repository:

    python3 scripts/build-site.py <out-dir>

The Docker image runs it (Dockerfile). The repository stays what its writers make it (the daily blog job,
the game's release job, people); everything here is derived from that at build time, so no writer has to
know about it and none can undo it:

  - the hand-written posts of posts/ go into blog/ (scripts/build-blog-compare.py);
  - older posts get links to the video guides, every post a link to spacecorps.tech and Space3d, and their
    links to the wiki's Markdown files point at the wiki's pages;
  - the home page lists the newest posts in plain HTML;
  - the blog's list is cut into pages: /blog/, /blog/page/2/, ...;
  - every wiki article gets a page of its own (/wiki/<article>/, /wiki/<language>/<article>/), with
    hreflang, listed in sitemap-wiki.xml;
  - sitemap.xml loses the addresses that have no page and the ones that are not pages (Markdown, JSON,
    text) and gains the blog's list pages.

Stdlib only. The out directory is deleted first.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://play.spacecorps.tech"
PAGE_SIZE = 12
# Not part of the site.
PRIVATE = (".git", ".github", ".claude", ".pytest_cache", "__pycache__", ".dockerignore", ".gitignore")
PRIVATE_AFTER = ("scripts", "posts", "deploy", "Dockerfile", "README.md", "AGENTS.md", "CLAUDE.md", "CNAME")

GUIDES = {
    "how": ("2026-12-14-how-to-play", "How to play SpaceCorps 2027: the beginner tutorial (with video)"),
    "dungeons": ("2026-12-14-clan-dungeons", "Clan dungeons: maze, loot zones, Warlord (with video)"),
}
# Older posts that lead naturally to a guide, by the end of their folder's name.
BACKLINKS = {
    "protos": ["how"], "skylab": ["how"], "research-centre": ["how"], "respawn": ["how"], "rockets": ["how"],
    "daily-rewards": ["how"], "invite-friends": ["how"], "drones": ["how"], "statistics": ["how"],
    "wipe-timeline": ["how"], "combat": ["how", "dungeons"], "groups": ["dungeons"], "goombah": ["dungeons"],
    "swarms": ["dungeons"], "nuke": ["dungeons"],
}
FAMILY = ('<p class="family">More from SpaceCorps: <a href="https://spacecorps.tech/">spacecorps.tech</a> · '
          'built on <a href="https://space3d.dev/">Space3d</a></p>')


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def validate_release_front(out, release):
    """The generated Markdown catalog must belong to this exact release before pinning any URL."""
    version = release["version"]
    text = read(os.path.join(out, "index.md"))
    blocks = re.findall(r"^# release:front\n(.*?)^# /release:front$", text, re.M | re.S)
    if (text.count("# release:front\n") != 1 or text.count("# /release:front\n") != 1 or
            len(blocks) != 1 or re.findall(r'^version: "([^"\n]+)"$', blocks[0], re.M) != [version]):
        raise ValueError("index.md release version does not match release.json")
    front = blocks[0]
    rows = re.findall(r'^    filename: "([^"\n]+)"\n    size: ([0-9]+)\n'
                      r'    sha256: "([0-9a-f]{64})"\n    url: "([^"\n]+)"$', front, re.M)
    assets = release["assets"]
    expected = {a["name"]: (a["size"], a["sha256"]) for a in assets}
    actual = {name: (int(size), digest) for name, size, digest, _ in rows}
    if (len(rows) != len(re.findall(r"^    filename:", front, re.M)) or
            len(rows) != len(actual) or len(assets) != len(expected) or actual != expected):
        raise ValueError("index.md release asset sizes or hashes do not match release.json")
    releases = "https://github.com/SpaceCorps/play/releases"
    for name, _, _, url in rows:
        if url not in (f"{releases}/latest/download/{name}", f"{releases}/download/v{version}/{name}"):
            raise ValueError("index.md release asset URL does not match release.json")


def download_links(out, release):
    """Pin links to the same release as the displayed hashes, including the signed ZIPs added to 0.5.25."""
    version = release["version"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Invalid release version")
    releases = "https://github.com/SpaceCorps/play/releases"
    replacements = {f"{releases}/latest/download/": f"{releases}/download/v{version}/",
                    "RELEASES + '/latest/download/'": f"RELEASES + '/download/v{version}/'"}
    for asset in release["assets"]:
        if asset["os"] != "windows":
            continue
        name = f"SpaceCorps2027-windows-{asset['arch']}.zip"
        signed = name.replace("-windows-", "-signed-windows-")
        expected = signed if version == "0.5.25" else name
        if asset["name"] != expected:
            raise ValueError(f"Expected {expected} in release.json")
        replacements[signed] = expected
    # From the next release the normal ZIPs and the updater's checksum list cover the signed game.
    if version != "0.5.25":
        replacements["SHA256SUMS-website"] = "SHA256SUMS"
    validate_release_front(out, release)
    for filename in ("app.js", "index.html", "index.md", "llms.txt", "llms-full.txt"):
        path = os.path.join(out, filename)
        text = read(path)
        for old, new in replacements.items():
            text = text.replace(old, new)
        write(path, text)


def game_release(out):
    """Small feed for spacecorps.tech, rebuilt whenever the game ships."""
    release = json.loads(read(os.path.join(out, "release.json")))
    download_links(out, release)
    history = json.loads(read(os.path.join(out, "patchnotes.json")))["releases"]
    dates = {item["version"]: item["date"] for item in history}
    dates[release["version"]] = release["date"]
    summary = {
        "releases": len(dates),
        "latest": "v" + release["version"],
        "latestDate": release["date"],
        "first": min(dates.values()),
    }
    write(os.path.join(out, "game-release.json"), json.dumps(summary) + "\n")


def must(pattern, repl, text, what, count=1):
    new, n = re.subn(pattern, repl, text, count=count, flags=re.S)
    if not n:
        sys.exit(f"build-site: {what} not found")
    return new


def esc(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- blog posts

def wiki_md_links(text, by_path):
    """Links to the wiki's Markdown files become links to the wiki's pages."""
    def page(m):
        slug = by_path.get(urllib.parse.unquote(m.group(1)) + ".md")
        return f'href="{SITE}/wiki/{slug}/{m.group(2) or ""}"' if slug else m.group(0)
    return re.sub(r'href="' + re.escape(SITE) + r'/wiki/(\d\d-[^"#]+?)\.md(#[^"]*)?"', page, text)


def posts_pass(out, by_path):
    blog = os.path.join(out, "blog")
    for name in sorted(os.listdir(blog)):
        path = os.path.join(blog, name, "index.html")
        if not os.path.isfile(path):
            continue
        text = read(path)
        wanted = BACKLINKS.get(re.sub(r"^\d{4}-\d\d-\d\d-", "", name), [])
        hand_written = os.path.isdir(os.path.join(ROOT, "posts", name))
        if wanted and not hand_written:
            links = "".join(f'<li><a href="{SITE}/blog/{GUIDES[g][0]}/">{esc(GUIDES[g][1])}</a></li>' for g in wanted)
            aside = f'<aside class="related"><h2>Video guides</h2><ul>{links}</ul></aside>'
            at = text.find('<div class="cta">')
            if at < 0:
                at = text.find("</article>")
            text = text[:at] + aside + text[at:]
        if 'class="family"' not in text and "</footer>" in text:
            text = text.replace("</footer>", FAMILY + "</footer>", 1)
        write(path, wiki_md_links(text, by_path))


# ---------------------------------------------------------------- blog list: home page and pages

CARD = r'<a class="card" href="[^"]+">.*?</a>'


def blog_cards(index):
    cards = re.findall(CARD, index, re.S)
    if not cards:
        sys.exit("build-site: no cards in blog/index.html")
    return cards


def home_pass(out, cards):
    path = os.path.join(out, "index.html")
    items = []
    for card in cards[:6]:
        href = re.search(r'href="([^"]+)"', card).group(1)
        title = re.search(r"<strong>(.*?)</strong>", card, re.S).group(1)
        date = re.search(r"<small>(\d{4}-\d\d-\d\d)", card).group(1)
        items.append(f'<li><a href="{href}">{title}</a> <small><time datetime="{date}">{date}</time></small></li>')
    section = ('<section lang="en" aria-labelledby="from-the-blog" style="max-width:var(--page);margin:40px auto 56px;'
               'padding:0 var(--gutter)"><h2 id="from-the-blog">From the blog</h2><ul style="line-height:2">'
               + "".join(items) + '</ul><p><a href="blog/">All posts</a></p></section>\n')
    text = must(r"</main>", section + "</main>", read(path), "</main> of index.html")
    write(path, text)


def pager(n, total):
    def url(i):
        return f"{SITE}/blog/" if i == 1 else f"{SITE}/blog/page/{i}/"

    parts = []
    if n > 1:
        parts.append(f'<a href="{url(n - 1)}" rel="prev">&larr; Newer</a>')
    parts += [f'<span aria-current="page">{i}</span>' if i == n else f'<a href="{url(i)}">{i}</a>'
              for i in range(1, total + 1)]
    if n < total:
        parts.append(f'<a href="{url(n + 1)}" rel="next">Older &rarr;</a>')
    return ('<nav class="pager" aria-label="Blog pages" style="display:flex;flex-wrap:wrap;gap:18px;'
            'justify-content:center;margin-top:28px">' + "".join(parts) + "</nav>")


def paginate(out):
    """blog/index.html, the whole list, becomes pages of PAGE_SIZE. Returns the number of pages."""
    path = os.path.join(out, "blog", "index.html")
    index = read(path)
    cards = blog_cards(index)
    start = index.index(cards[0])
    end = index.rindex(cards[-1]) + len(cards[-1])
    head, tail = index[:start], index[end:]
    total = (len(cards) + PAGE_SIZE - 1) // PAGE_SIZE
    for n in range(1, total + 1):
        chunk = cards[(n - 1) * PAGE_SIZE:n * PAGE_SIZE]
        top = head
        if n > 1:
            url = f"{SITE}/blog/page/{n}/"
            title = f"SpaceCorps 2027 · Blog, page {n} of {total}"
            top = must(r"<title>.*?</title>", f"<title>{title}</title>", top, "<title>")
            top = must(r'(<meta name="description" content="[^"]*)"', rf'\1 Page {n} of {total}."', top, "description")
            top = must(r'(<link rel="canonical" href=")[^"]*', rf"\g<1>{url}", top, "canonical")
            top = must(r'(<meta property="og:url" content=")[^"]*', rf"\g<1>{url}", top, "og:url")
            top = must(r'(<meta property="og:title" content=")[^"]*', rf"\g<1>{title}", top, "og:title")
            # The Markdown twin and the CollectionPage data describe the whole list, at /blog/.
            top = re.sub(r'<link rel="alternate" type="text/markdown"[^>]*>\n?', "", top)
            top = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": '
                         r'"CollectionPage".*?</script>', "", top, flags=re.S)
            # Relative addresses were written for /blog/.
            top = top.replace('href="../', 'href="/')
            top = top.replace("<h1>SpaceCorps 2027 blog</h1>", f"<h1>SpaceCorps 2027 blog, page {n}</h1>")
        bottom = tail.replace("</div>", "</div>" + pager(n, total), 1)
        if 'class="family"' not in bottom:
            bottom = bottom.replace("</footer>", FAMILY + "</footer>", 1)
        dest = path if n == 1 else os.path.join(out, "blog", "page", str(n), "index.html")
        write(dest, top + "".join(chunk) + bottom)
    return total


# ---------------------------------------------------------------- wiki

def plain(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def description(article):
    for para in re.findall(r"<p[ >].*?</p>", article["html"], re.S):
        text = re.sub(r"\s+([,.;:!?)])", r"\1", plain(para))
        if len(text) >= 60:
            if len(text) <= 160:
                return text
            return text[:157].rsplit(" ", 1)[0] + "..."
    return f"{article['title']}: from the SpaceCorps 2027 game wiki."


def wiki_url(lang, slug):
    return f"{SITE}/wiki/{slug}/" if lang == "en" else f"{SITE}/wiki/{lang}/{slug}/"


def article_body(body, lang, have):
    def link(m):
        slug, anchor = m.group(1), m.group(2) or ""
        return f'href="{wiki_url(lang if slug in have else "en", slug)[len(SITE):]}{anchor}"'
    body = re.sub(r'href="\?article=([a-z0-9-]+)(#[^"]*)?"', link, body)
    return re.sub(r'(src|href)="wiki/img/', r'\1="/wiki/img/', body)


def guide_link(lang, slug):
    """Keep guide links outside the catalog that ships with the game."""
    if lang != "en":
        return ""
    if slug in ("seasons-and-rewards", "wipe-timeline"):
        return (f'<p><a href="/blog/{GUIDES["how"][0]}/#what-happens-at-the-end-of-a-30-day-season">'
                'Check your first season payout and what survives a wipe</a></p>')
    if slug in ("forge", "recipe-book"):
        return (f'<p><a href="/blog/{GUIDES["how"][0]}/#where-did-equipment-fusion-go">'
                'Where did equipment fusion go?</a></p>')
    if slug in ("black-hole", "dark-matter"):
        return (f'<p><a href="/blog/{GUIDES["how"][0]}/#what-happens-if-you-fire-a-rocket-into-a-black-hole">'
                'Which black hole gives Dark Matter for rockets?</a></p>')
    if slug == "getting-started":
        return (f'<p><a href="/blog/{GUIDES["how"][0]}/#where-can-beginners-avoid-pvp">'
                'Where can beginners avoid PvP?</a></p>')
    if slug == "formations":
        return (f'<p><a href="/blog/{GUIDES["how"][0]}/#which-drone-formation-should-i-use-against-aliens">'
                'Try a Culler loadout against aliens</a></p>')
    if slug == "skylab":
        return (f'<p><a href="/blog/{GUIDES["how"][0]}/#does-my-orbital-base-produce-resources-while-i-am-offline">'
                'How much can my Skylab collect while I am offline?</a></p>')
    if slug in ("solo-gates", "dungeons"):
        return (f'<p><a href="/blog/{GUIDES["dungeons"][0]}/#can-i-play-solo-or-do-i-need-a-clan">'
                'Compare solo gates and clan dungeons</a></p>')
    return ""


def wiki_pass(out):
    """A page for every article in every language. Returns the addresses, for the sitemap."""
    data = json.loads(read(os.path.join(out, "wiki.json")))
    english = data["articles"]
    packs = {"en": {"articles": english, "categories": {}}}
    for lang in data["languages"]:
        packs[lang["code"]] = json.loads(read(os.path.join(out, lang["catalog"])))
    names = {lang["code"]: lang["name"] for lang in data["languages"]}
    names["en"] = "English"
    names.update({k: "Türkçe" for k, v in names.items() if k == "tr" and v == "tr"})
    shell = read(os.path.join(out, "wiki.html"))
    style = "".join(re.findall(r"<style>(.*?)</style>", shell, re.S))
    # An article page has no top bar and no script: the list does not stick, and on a narrow screen
    # it follows the article.
    style += (".wiki-sidebar { position: static; max-height: none; }\n.wiki-top { margin-bottom: 20px; }\n"
              "@media (max-width: 900px) { .wiki-layout .wiki-sidebar { order: 2; } }\n")
    write(os.path.join(out, "wiki", "article.css"), style)
    order = [s for c in data["categories"] for s in c["article_slugs"] if s in english]
    urls = []
    for lang, pack in packs.items():
        have = {s for s in order if s in pack["articles"]}
        title_of = {s: (pack["articles"][s] if s in have else english[s]) for s in order}
        nav = []
        for cat in data["categories"]:
            items = "".join(
                f'<li class="wiki-nav-item"><a href="{wiki_url(lang if s in have else "en", s)[len(SITE):]}">'
                f'{esc(title_of[s].get("listTitle") or title_of[s]["title"])}</a></li>'
                for s in cat["article_slugs"] if s in english)
            label = (pack.get("categories") or {}).get(cat["id"]) or cat["name"]
            nav.append(f'<div class="wiki-cat-group"><div class="wiki-cat-title">{esc(label)}</div>'
                       f'<ul class="wiki-nav-list">{items}</ul></div>')
        nav = "".join(nav)
        for slug in order:
            if slug not in have:
                continue
            a = pack["articles"][slug]
            url = wiki_url(lang, slug)
            versions = [c for c in packs if slug in packs[c]["articles"]]
            alternates = "".join(f'<link rel="alternate" hreflang="{c}" href="{wiki_url(c, slug)}">\n' for c in versions)
            alternates += f'<link rel="alternate" hreflang="x-default" href="{wiki_url("en", slug)}">\n'
            title = f"{a['title']} · SpaceCorps 2027 Wiki"
            desc = description(a)
            img = re.search(r'<img [^>]*src="(wiki/img/[^"]+)"', a["html"])
            image = f"{SITE}/{img.group(1)}" if img else f"{SITE}/img/og.jpg"
            ld = [
                {"@context": "https://schema.org", "@type": "TechArticle", "headline": a["title"], "description": desc,
                 "url": url, "inLanguage": lang, "image": image, "dateModified": data["date"],
                 "author": {"@type": "Organization", "name": "SpaceCorps", "url": "https://spacecorps.tech"},
                 "isPartOf": {"@type": "WebSite", "name": "SpaceCorps 2027", "url": SITE + "/"}},
                {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(
                        [("SpaceCorps 2027", SITE + "/"), ("Wiki", SITE + "/wiki.html"), (a["title"], url)])]},
            ]
            scripts = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
            languages = " · ".join(f'<a href="{wiki_url(c, slug)[len(SITE):]}" hreflang="{c}" lang="{c}">{esc(names[c])}</a>'
                                   for c in versions if c != lang)
            md = SITE + "/wiki/" + ("" if lang == "en" else lang + "/") + urllib.parse.quote(a["path"])
            page = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#141312">
<link rel="canonical" href="{url}">
{alternates}<link rel="alternate" type="text/markdown" href="{md}">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<meta property="og:type" content="article"><meta property="og:site_name" content="SpaceCorps 2027"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/wiki/article.css">
{scripts}
</head>
<body>
<main class="wiki-container">
<p class="wiki-top"><a href="/">SpaceCorps 2027</a> · <a href="/wiki.html#{slug}">Wiki with search</a> · <a href="/blog/">Blog</a></p>
<div class="wiki-layout">
<aside class="wiki-sidebar" aria-label="Wiki articles">{nav}</aside>
<article class="wiki-article-card">
<h1 class="wiki-article-title" id="{esc(a.get('anchor') or slug)}">{esc(a['title'])}</h1>
<div class="wiki-content">
{guide_link(lang, slug)}
{article_body(a['html'], lang, have)}
</div>
<p>{languages}</p>
<p class="family">More from SpaceCorps: <a href="/blog/{GUIDES['how'][0]}/">How to play</a> · <a href="https://spacecorps.tech/">spacecorps.tech</a> · built on <a href="https://space3d.dev/">Space3d</a></p>
</article>
</div>
</main>
</body>
</html>
"""
            write(os.path.join(out, url[len(SITE) + 1:].strip("/"), "index.html"), page)
            urls.append(url)

    # The one-page wiki: its links lead to the articles' pages, and it names no canonical address itself,
    # because the server does that for each ?article= (deploy/Caddyfile).
    def static_link(m):
        return f'href="wiki/{m.group(1)}/{m.group(2) or ""}"'

    cut = shell.index('<script type="application/json" id="wiki-data">')
    top = re.sub(r'href="\?article=([a-z0-9-]+)(#[^"]*)?"', static_link, shell[:cut])
    top = must(r'<link rel="canonical"[^>]*>\n?', "", top, "canonical of wiki.html")
    top = must(r"</footer>", '<p class="footer-note">More from SpaceCorps: <a href="https://spacecorps.tech/">spacecorps.tech</a> · '
               'built on <a href="https://space3d.dev/">Space3d</a></p></footer>', top, "footer of wiki.html")
    write(os.path.join(out, "wiki.html"), top + shell[cut:])

    entries = "".join(f"  <url><loc>{u}</loc><lastmod>{data['date']}</lastmod></url>\n" for u in urls)
    write(os.path.join(out, "sitemap-wiki.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + entries + "</urlset>\n")
    robots = read(os.path.join(out, "robots.txt")).rstrip("\n")
    write(os.path.join(out, "robots.txt"), robots + f"\nSitemap: {SITE}/sitemap-wiki.xml\n")
    return urls


# ---------------------------------------------------------------- sitemap

def exists(out, url):
    path = urllib.parse.unquote(urllib.parse.urlsplit(url).path).lstrip("/")
    if not path or path.endswith("/"):
        path += "index.html"
    return os.path.isfile(os.path.join(out, path))


def sitemap_pass(out, pages):
    path = os.path.join(out, "sitemap.xml")
    text = read(path)
    newest = max(re.findall(r"<small>(\d{4}-\d\d-\d\d)", read(os.path.join(out, "blog", "index.html"))))

    def keep(m):
        loc = re.search(r"<loc>(.*?)</loc>", m.group(0)).group(1)
        drop = not exists(out, loc) or loc.endswith((".md", ".txt", ".json"))
        return "" if drop else m.group(0)

    text = re.sub(r"[ \t]*<url>.*?</url>\n?", keep, text, flags=re.S)
    extra = "".join(f"  <url><loc>{SITE}/blog/page/{n}/</loc><lastmod>{newest}</lastmod></url>\n"
                    for n in range(2, pages + 1))
    text = must(r"</urlset>", extra + "</urlset>", text, "</urlset>")
    write(path, text)


# ---------------------------------------------------------------- main

def main():
    if len(sys.argv) != 2:
        sys.exit("usage: build-site.py <out-dir>")
    out = os.path.abspath(sys.argv[1])
    if (os.path.normcase(ROOT) + os.sep).startswith(os.path.normcase(out) + os.sep):
        sys.exit("build-site: the out directory must not be the repository or above it")
    shutil.rmtree(out, ignore_errors=True)
    skip = shutil.ignore_patterns(*PRIVATE)

    def ignore(folder, names):
        skipped = set(skip(folder, names))
        skipped.update(n for n in names if os.path.abspath(os.path.join(folder, n)) == out)
        return skipped

    shutil.copytree(ROOT, out, ignore=ignore)
    game_release(out)
    subprocess.run([sys.executable, os.path.join(out, "scripts", "build-blog-compare.py")], check=True)

    data = json.loads(read(os.path.join(out, "wiki.json")))
    by_path = {a["path"]: slug for slug, a in data["articles"].items()}
    posts_pass(out, by_path)
    cards = blog_cards(read(os.path.join(out, "blog", "index.html")))
    home_pass(out, cards)
    pages = paginate(out)
    urls = wiki_pass(out)
    sitemap_pass(out, pages)

    for name in PRIVATE_AFTER:
        path = os.path.join(out, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        elif os.path.exists(path):
            os.remove(path)
    print(f"built the site in {out}: {len(cards)} posts on {pages} blog pages, {len(urls)} wiki article pages")


if __name__ == "__main__":
    main()
