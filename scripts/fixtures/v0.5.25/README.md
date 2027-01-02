# Historical signed-download test fixture

The immutable source is [SpaceCorps/play commit 8e9e56caa092998d5fc69bb014e3b07bc10cdf88](https://github.com/SpaceCorps/play/tree/8e9e56caa092998d5fc69bb014e3b07bc10cdf88), the 0.5.25 signed website catalog. `release.json` is copied byte-for-byte; the other five files retain only literal, unchanged lines relevant to the URL rewrite. `index.md` preserves the entire release front and downloads blocks. The other four retain lines containing `signed-windows-`, `SHA256SUMS-website`, or `/latest/download/`; `llms-full.txt` also retains `Size:` and `SHA-256:` lines. These are test excerpts, not publishable pages. The site builder removes `scripts/` from its output.

Original whole-file SHA-256 values:

| File | SHA-256 |
| --- | --- |
| app.js | f42ce3ff5de3ed43b20a5de140de3484ede4d9523ca87b3a407edabcf68531f0 |
| index.html | 76abc059134b2904476c706a8b823c35544e6f78b2a4a2fd921c9231a8ebe5f1 |
| index.md | abd274f4d74bf5a275d96e3b15363942a9f344b897a85599f56e54b006d65bcd |
| llms.txt | 2648adab4179922f624a1c6fe279ed5ba465c968016bbef09a595669f7930392 |
| llms-full.txt | 0500303715e3d2a913d103d499b801bd07eba8568a124ba8232296c75948c555 |
| release.json | e5c70ed2eb5620766c4f6680cb191f9bee0f2963956da109ecef6e6d764294b7 |

The published v0.5.25 release's signed Windows ZIPs have the exact name, size and digest in this manifest. The test runs offline: it does not fetch or verify binary signatures, and cannot publish or change assets.
