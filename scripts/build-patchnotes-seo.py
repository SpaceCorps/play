#!/usr/bin/env python3
"""Keep search engines and feed readers in step with the patch notes.

Reads patchnotes.json and writes:
  - the <!-- patchnotes:begin --> ... <!-- patchnotes:end --> block of sitemap.xml:
    one <url> per patchnotes-vX.Y.Z.html page that exists, with the release date as lastmod;
  - patchnotes/feed.xml: an RSS 2.0 feed of every release, newest first.

Run it after adding a release (it is idempotent):  python3 scripts/build-patchnotes-seo.py
"""
import email.utils
import html
import json
import os
import re
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://play.spacecorps.tech"


def strip_md(text: str) -> str:
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.replace("`", "")


def rfc822(day: str) -> str:
    d = datetime.strptime(day, "%Y-%m-%d").replace(hour=12, tzinfo=timezone.utc)
    return email.utils.format_datetime(d)


def main() -> int:
    with open(os.path.join(ROOT, "patchnotes.json"), encoding="utf-8") as f:
        releases = json.load(f)["releases"]
    releases = sorted(releases, key=lambda r: [int(x) for x in r["version"].split(".")], reverse=True)

    urls, items = [], []
    for r in releases:
        v, day = r["version"], r["date"]
        page = f"patchnotes-v{v}.html"
        if not os.path.exists(os.path.join(ROOT, page)):
            continue
        link = f"{SITE}/{page}"
        urls.append(f"  <url><loc>{link}</loc><lastmod>{day}</lastmod><priority>0.6</priority></url>")
        lead = html.escape(strip_md(r.get("lead", "")))
        items.append(
            f"<item><title>SpaceCorps 2027 {html.escape(v)}</title><link>{link}</link>"
            f"<guid>{link}</guid><pubDate>{rfc822(day)}</pubDate><description>{lead}</description></item>"
        )

    sitemap_path = os.path.join(ROOT, "sitemap.xml")
    with open(sitemap_path, encoding="utf-8") as f:
        sitemap = f.read()
    block = "<!-- patchnotes:begin -->\n" + "\n".join(urls) + "\n<!-- patchnotes:end -->\n"
    if "<!-- patchnotes:begin -->" in sitemap:
        sitemap = re.sub(r"<!-- patchnotes:begin -->.*?<!-- patchnotes:end -->\n", lambda _: block, sitemap, flags=re.S)
    else:
        sitemap = sitemap.replace("</urlset>", block + "</urlset>")
    with open(sitemap_path, "w", encoding="utf-8") as f:
        f.write(sitemap)

    latest = releases[0]["date"] if releases else "2026-01-01"
    feed = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        "<title>SpaceCorps 2027 · Patch notes</title>"
        f"<link>{SITE}/patchnotes.html</link>"
        f'<atom:link href="{SITE}/patchnotes/feed.xml" rel="self" type="application/rss+xml"/>'
        "<description>What changed in each release of SpaceCorps 2027.</description>"
        f"<language>en</language><lastBuildDate>{rfc822(latest)}</lastBuildDate>"
        + "".join(items)
        + "</channel></rss>\n"
    )
    with open(os.path.join(ROOT, "patchnotes", "feed.xml"), "w", encoding="utf-8") as f:
        f.write(feed)
    print(f"{len(urls)} patch-notes pages in sitemap.xml and patchnotes/feed.xml")
    return 0


if __name__ == "__main__":
    sys.exit(main())
