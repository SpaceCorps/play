# Agents working in this repository

## The blog

The served site is built from this repository at image build time (`scripts/build-site.py`, run by the
Dockerfile): blog pagination, wiki article pages, sitemap clean-up. Change those there, not in the
generated files.

`blog/` holds the daily posts; hand-written posts live in `posts/`, out of the daily job's reach:

- **Daily posts**, written by the daily blog job, which also rewrites `blog/index.html`, `blog/index.md`, `blog/feed.xml` and the `daily:begin`/`daily:end` block of `sitemap.xml`.
- **Hand-written posts** (`posts/<slug>/index.md`, pictures in `posts/img/`): the comparisons (`series: "compare"`) and the video guides (`series: "guide"`). `scripts/build-blog-compare.py` turns them into `blog/<slug>/`; the image build runs it, so never delete or edit their copies under `blog/`.

The image build puts the hand-written posts back into the blog index, the feed and the sitemap by date,
so the daily job has no extra step to run.
