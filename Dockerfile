# play.spacecorps.tech: the static site in this repository, served by Caddy (deploy/Caddyfile).
#   docker build -t spacecorps-play .
#   docker run --rm -p 8080:80 spacecorps-play     # http://localhost:8080, health at /healthz
# The site is built from the repository's files (scripts/build-site.py: hand-written posts, blog pages,
# wiki article pages, sitemap), so nothing the daily blog job or a release writes can undo it.
FROM python:3-alpine AS site
COPY . /src
RUN python3 /src/scripts/build-site.py /site

FROM caddy:2-alpine
COPY deploy/Caddyfile /etc/caddy/Caddyfile
COPY --from=site /site /srv
EXPOSE 80
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://127.0.0.1/healthz >/dev/null || exit 1
