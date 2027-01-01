"""Check the signed website downloads and the switch back to regular release filenames."""
from pathlib import Path
import runpy
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
download_links = runpy.run_path(str(ROOT / "scripts/build-site.py"))["download_links"]


class Downloads(unittest.TestCase):
    def test_signed_downloads(self):
        for version in ("0.5.25", "0.5.26"):
            with self.subTest(version=version), tempfile.TemporaryDirectory() as out:
                files = ("app.js", "index.html", "index.md", "llms.txt", "llms-full.txt")
                for name in files:
                    (Path(out) / name).write_bytes((ROOT / name).read_bytes())
                prefix = "signed-" if version == "0.5.25" else ""
                names = [f"SpaceCorps2027-{prefix}windows-{cpu}.zip" for cpu in ("x86_64", "aarch64")]
                assets = [dict(name=name, os="windows", arch=cpu) for name, cpu in zip(names, ("x86_64", "aarch64"))]
                download_links(out, dict(version=version, assets=assets))
                for name in files:
                    text = (Path(out) / name).read_text(encoding="utf-8")
                    self.assertIn(f"/download/v{version}/", text, name)
                    for package in names:
                        self.assertIn(package, text, name)
                    self.assertNotRegex(text, r"SmartScreen|Run anyway|not signed yet")
                html = (Path(out) / "index.html").read_text(encoding="utf-8")
                sums = "SHA256SUMS-website" if prefix else "SHA256SUMS"
                self.assertIn(f"/download/v{version}/{sums}.minisig", html)

    def test_reject_original_unsigned_zip(self):
        asset = dict(name="SpaceCorps2027-windows-x86_64.zip", os="windows", arch="x86_64")
        with self.assertRaises(ValueError):
            download_links(".", dict(version="0.5.25", assets=[asset]))


if __name__ == "__main__":
    unittest.main()
