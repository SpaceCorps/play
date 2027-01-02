"""Check real, paired website catalogs for the signed 0.5.25 and current regular releases."""
from pathlib import Path
import json
import runpy
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HISTORICAL = ROOT / "scripts/fixtures/v0.5.25"
FILES = ("app.js", "index.html", "index.md", "llms.txt", "llms-full.txt")
download_links = runpy.run_path(str(ROOT / "scripts/build-site.py"))["download_links"]


def copy_catalog(source, out):
    for name in FILES:
        (Path(out) / name).write_bytes((source / name).read_bytes())
    return json.loads((source / "release.json").read_text(encoding="utf-8"))


def contents(out):
    return {f: (Path(out) / f).read_bytes() for f in FILES}


class Downloads(unittest.TestCase):
    def test_signed_downloads(self):
        for source in (HISTORICAL, ROOT):
            with self.subTest(source=source.name), tempfile.TemporaryDirectory() as out:
                release = copy_catalog(source, out)
                version = release["version"]
                prefix = "signed-" if version == "0.5.25" else ""
                names = [f"SpaceCorps2027-{prefix}windows-{cpu}.zip" for cpu in ("x86_64", "aarch64")]
                windows = {a["name"]: a for a in release["assets"] if a["os"] == "windows"}
                self.assertEqual(set(names), set(windows))
                download_links(out, release)
                for name in FILES:
                    text = (Path(out) / name).read_text(encoding="utf-8")
                    self.assertIn(f"/download/v{version}/", text, name)
                    for package in names:
                        self.assertIn(package, text, name)
                    self.assertNotRegex(text, r"SmartScreen|Run anyway|not signed yet")
                for name in ("index.md", "llms.txt", "llms-full.txt"):
                    text = (Path(out) / name).read_text(encoding="utf-8")
                    for asset in windows.values():
                        self.assertIn(asset["sha256"], text, name)
                html = (Path(out) / "index.html").read_text(encoding="utf-8")
                sums = "SHA256SUMS-website" if prefix else "SHA256SUMS"
                self.assertIn(f"/download/v{version}/{sums}.minisig", html)

    def test_reject_cross_version_template_before_any_write(self):
        pairs = ((ROOT, HISTORICAL), (HISTORICAL, ROOT))
        for source, manifest in pairs:
            with self.subTest(source=source.name), tempfile.TemporaryDirectory() as out:
                copy_catalog(source, out)
                wrong = json.loads((manifest / "release.json").read_text(encoding="utf-8"))
                before = contents(out)
                with self.assertRaisesRegex(ValueError, "release version"):
                    download_links(out, wrong)
                self.assertEqual(before, contents(out))

    def test_reject_same_version_bad_digest_size_and_url_before_any_write(self):
        for source in (ROOT, HISTORICAL):
            for field in ("sha256", "size", "url"):
                with self.subTest(source=source.name, field=field), tempfile.TemporaryDirectory() as out:
                    release = copy_catalog(source, out)
                    asset = release["assets"][0]
                    p = Path(out) / "index.md"
                    text = p.read_text(encoding="utf-8")
                    if field == "sha256":
                        old, new = asset["sha256"], "0" * 64
                    elif field == "size":
                        old, new = f'    size: {asset["size"]}', f'    size: {asset["size"] + 1}'
                    else:
                        old = f'/latest/download/{asset["name"]}'
                        new = f'/download/v0.0.0/{asset["name"]}'
                    self.assertIn(old, text)
                    p.write_text(text.replace(old, new, 1), encoding="utf-8")
                    before = contents(out)
                    with self.assertRaisesRegex(ValueError, "release asset"):
                        download_links(out, release)
                    self.assertEqual(before, contents(out))

    def test_reject_duplicate_release_asset_before_any_write(self):
        with tempfile.TemporaryDirectory() as out:
            release = copy_catalog(ROOT, out)
            release["assets"].append(dict(release["assets"][0]))
            before = contents(out)
            with self.assertRaisesRegex(ValueError, "release asset"):
                download_links(out, release)
            self.assertEqual(before, contents(out))

    def test_reject_original_unsigned_zip(self):
        asset = dict(name="SpaceCorps2027-windows-x86_64.zip", os="windows", arch="x86_64")
        with self.assertRaises(ValueError):
            download_links(".", dict(version="0.5.25", assets=[asset]))


if __name__ == "__main__":
    unittest.main()
