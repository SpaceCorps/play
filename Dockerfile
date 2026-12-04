# play.spacecorps.tech: the static site in this repository, served by Caddy (deploy/Caddyfile).
#   docker build -t spacecorps-play .
#   docker run --rm -p 8080:80 spacecorps-play     # http://localhost:8080, health at /healthz
FROM caddy:2-alpine
COPY deploy/Caddyfile /etc/caddy/Caddyfile
COPY . /srv
EXPOSE 80
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://127.0.0.1/healthz >/dev/null || exit 1
