# SpaceCorps 2027: free space MMO for Windows, macOS and Linux

[![A SpaceCorps 2027 ship in combat](img/og.jpg)](https://play.spacecorps.tech/)

[![Latest release](https://img.shields.io/github/v/release/SpaceCorps/play?label=version)](https://github.com/SpaceCorps/play/releases/latest)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2?logo=discord&logoColor=white)](https://discord.gg/VjW67tkrTb)
![Platforms: Windows, macOS, Linux, Android](https://img.shields.io/badge/platforms-Windows%20%7C%20macOS%20%7C%20Linux%20%7C%20Android-blue)

**SpaceCorps 2027 is a multiplayer space action game.** Choose a corporation, build and customize your ship,
fight with your clan, hunt aliens and climb the seasonal leaderboards. It is free to play and built on
SpaceCorps' own Rust engine, [Space3d](https://github.com/SpaceCorps/Space3d).

**[Download the game](https://play.spacecorps.tech/)** · [Play in the browser](https://web.spacecorps.xyz/) (early version) · [Patch notes](https://play.spacecorps.tech/patchnotes.html) · [Wiki](https://play.spacecorps.tech/wiki.html) · [Discord](https://discord.gg/VjW67tkrTb)

## Download

| System | Latest version |
|---|---|
| Windows | [x86_64](https://github.com/SpaceCorps/play/releases/latest/download/SpaceCorps2027-windows-x86_64.zip) · [ARM64](https://github.com/SpaceCorps/play/releases/latest/download/SpaceCorps2027-windows-aarch64.zip) |
| macOS (Apple silicon and Intel) | [Universal .dmg](https://github.com/SpaceCorps/play/releases/latest/download/SpaceCorps2027-macos-universal.dmg) |
| Linux x86_64 | [AppImage](https://github.com/SpaceCorps/play/releases/latest/download/SpaceCorps2027-linux-x86_64.AppImage) · [.tar.gz](https://github.com/SpaceCorps/play/releases/latest/download/SpaceCorps2027-linux-x86_64.tar.gz) |
| Linux ARM64 | [AppImage](https://github.com/SpaceCorps/play/releases/latest/download/SpaceCorps2027-linux-aarch64.AppImage) · [.tar.gz](https://github.com/SpaceCorps/play/releases/latest/download/SpaceCorps2027-linux-aarch64.tar.gz) |
| Android (early access) | [Google Play](https://play.google.com/store/apps/details?id=org.spacecorps.spacecorps2027), or an [APK installed by hand](https://github.com/SpaceCorps/play/releases/latest/download/SpaceCorps2027-android-aarch64.apk) |

Checksums for every package are in [release.json](release.json). There is no iOS version yet.

![A ship docked at a station in SpaceCorps 2027](img/station-1600.webp)

Found a problem with a download? [Open an issue](https://github.com/SpaceCorps/play/issues).

## About this repository

This repository holds only the static site (`main` branch; the only build step is in the
Docker image) and the release packages. The site is served by Caddy in a Docker image on Sliplane (`Dockerfile`,
`deploy/Caddyfile`), which adds what GitHub Pages cannot: Markdown for agents at every page with a
Markdown twin (`Accept: text/markdown`, `?mode=agent`, `page.html.md`), a Markdown 404 and `Link`
headers. `.github/workflows/site-image.yml` builds the image and checks those answers. The game itself is developed in a private repository; releases are built and
published from there with `scripts/release-local.sh` and `scripts/publish-release.sh`, which
also update `release.json` (version, sizes and SHA-256 of every package) that the page reads.
After a release adds a `patchnotes-vX.Y.Z.html` page and its entry in `patchnotes.json`, run
`python3 scripts/build-patchnotes-seo.py`: it lists every patch-notes page in `sitemap.xml` (between the
`patchnotes:begin` and `patchnotes:end` markers) and rewrites the RSS feed `patchnotes/feed.xml`.

| file | |
|---|---|
| `index.html`, `style.css`, `app.js` | the page: no frameworks, no trackers, no cookies |
| `i18n.js`, `i18n/<language>.json` | the game's ten languages: `?lang=de`, the menu, else the browser's; see [i18n/README.md](i18n/README.md), check with `python3 i18n/check.py` |
| `mods/` | The homepage and Mods marketplace use the game account and share Premium’s tab session. Serve on http://localhost:5175 with `python -m http.server 5175 --bind 127.0.0.1` for a separate local session with the test API on localhost:5287. Run the game repository’s QA script with `--serve` to seed a temporary database, then `node scripts/test-mods.mjs http://localhost:5175 <screenshot-directory>`. Deploy the Home marketplace routes before the site. [Creator guide](https://play.spacecorps.tech/mods/create/) and standalone Python CLI in `mods/scmods.py`. Check a package locally with `python mods/scmods.py check mods/ice-vector.json`. |
| `premium/index.html`, `premium.js`, `premium.css`, `terms/` | the Premium page (sign in with the game account, buy Premium through Stripe Checkout) and its terms of sale; no build step, no cookies. `scripts/mock-premium-api.py` is a local stand-in for the game server's payment routes to try it, and `scripts/serve-premium-page.py` serves the page for it (the page's Content-Security-Policy lets it talk to the real game server only; that script widens it to this machine's mock): their docstrings have the commands |
| `status/` | The Server status page: pilots online per server over time (Today, Week, Month, 3 months, Year, All time) and, once the game reports it (0.5.11), by platform (Steam, desktop, iOS, Android, web, unknown) for all servers or one: the "By platform" switch only appears when the API has platform history (`platform_since`). A plain-SVG chart in `status.js` with its helpers in `status-chart.js` (tests: `node --test scripts/`). The numbers come from the status service, `https://spacecorps.tech/api/status/series` (read-only, CORS `*`; the recorder is in the `spacecorps.github.io` repository, folder `status/`); Under it, **Pilots per day** (`daily.js`): how many different pilots played each UTC day, as a 7-day rolling average or day by day (a switch), Week to All time, from `https://spacecorps.tech/api/status/daily` (the same service, which reads the game's `/api/servers/daily`). The page's CSP allows only that address. No build step, no cookies. |
| `privacy/`, `terms/` | the Privacy Policy and the Terms of Use of the game: hand-written, English only, no build step. Other places link their addresses and the ids `deleting-your-account`, `chat-translation` and `pictures-and-icons` of the privacy page, so keep them. The Premium terms of sale are `premium/terms/` |
| `release.json` | the latest release's packages, written at release time |
| `web.json` | the web version's address (`url`), opened by the hero's *Play in browser* button; `app.js` falls back to `https://web.spacecorps.xyz/`. Set it by hand when the web game is hosted. Merge the browser button to `main` only after `https://web.spacecorps.xyz/health` answers, or every visitor gets a button that opens a DNS error |
| `patchnotes.html`, `patchnotes.md`, `patchnotes.json` | every release's patch notes, newest first; the latest one is also on the main page (`index.html`, `index.md`). Written at release time by the game repository's `scripts/release/patchnotes.py`, between `<!-- patchnotes:… -->` markers: edit the notes there (`docs/releases/v<version>.md`), not here |
| `posts/` | the hand-written blog posts (`posts/<slug>/index.md`, pictures in `posts/img/`): comparisons (`series: "compare"`) and video guides (`series: "guide"`). They live outside `blog/`, which the daily blog job rewrites. `python3 scripts/build-blog-compare.py` turns them into `blog/<slug>/`, adds them to the index, feed and sitemap (the image build runs it). A post's sitemap `lastmod` is its front matter's `updated`. Facts about other games must link a public source |
| `scripts/build-site.py` | builds the served site from these files (`python3 scripts/build-site.py <out-dir>`, run by the Dockerfile): hand-written posts, `/blog/page/N/`, links to the guides in older posts, the home page's "From the blog", a page for every wiki article and language (`/wiki/<article>/`, `/wiki/<lang>/<article>/`, `sitemap-wiki.xml`), sitemap clean-up |
| `img/` | screenshots taken headless from the game (WebP) and icons |
| `wiki.html`, `wiki.json`, `wiki/` | the game's own wiki: every article as HTML in the page and the catalog, as Markdown in `wiki/<NN-Category>/`, its pictures in `wiki/img/`, and the languages it is translated into (`wiki/i18n/<language>.json`, `wiki/<language>/`; an article a language lacks shows in English). Rebuilt at every release by `scripts/build-wiki.py` from the game's `assets/wiki` (the game repository's `scripts/marketing/sitedocs.py` runs it): edit the articles in the game, not here. `python3 scripts/test-build-wiki.py` tests the script |
| `llms.txt`, `llms-full.txt`, `index.md` | what agents and crawlers read: the blocks between `<!-- release:NAME -->` markers (`# release:front` in `index.md`'s front matter) are written at release time by `sitedocs.py` (packages, checksums, languages, the wiki's list); the text around them is hand-written |
