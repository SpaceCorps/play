# Agents working in this repository

## The blog

`blog/` holds two kinds of posts:

- **Daily posts**, written by the daily blog job, which also rewrites `blog/index.html`, `blog/index.md`, `blog/feed.xml` and the `daily:begin`/`daily:end` block of `sitemap.xml`.
- **Comparison posts** (`blog/*-spacecorps-vs-*/`, `blog/*-space-mmo-comparison/`), written by hand. Their front matter says `series: "compare"`. Never delete or regenerate them from the daily job.

**After any change to the blog index or feed, the daily job included, run `python3 scripts/build-blog-compare.py`** and commit what it changes. It puts the comparison posts back into the blog index and feed by date (it is idempotent) and keeps their sitemap block. Without it, a daily run drops them from the blog's list and RSS feed (the pages themselves stay online).
