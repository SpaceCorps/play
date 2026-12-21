"""Exercise the downloadable authoring project with only Python 3."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

mods = Path(__file__).resolve().parents[1] / "mods"
with tempfile.TemporaryDirectory() as work:
    with zipfile.ZipFile(mods / "pulse-source.zip") as bundle:
        for name in ("scmods.py", "pulse-layout.json", "console.scui", "cargo.scui", "gauge.scui"):
            assert bundle.read(name) == (mods / name).read_bytes()
            Path(work, name).write_bytes(bundle.read(name))
    cmd = [sys.executable, "-B", "scmods.py", "pack", "pulse-layout.json",
           "--component", "Gauge=gauge.scui", "--component", "Console=console.scui",
           "--component", "Cargo=cargo.scui", "--out", "my-ui.json"]
    subprocess.run(cmd, cwd=work, check=True)
    packaged = Path(work, "my-ui.json")
    assert json.loads(packaged.read_bytes()) == json.loads((mods / "pulse.json").read_bytes())
    for bad in (cmd, cmd[:5] + ["Missing=console.scui", "--out", "bad.json"]):
        assert subprocess.run(bad, cwd=work, capture_output=True).returncode != 0
    assert not Path(work, "bad.json").exists()
    for path in (packaged, *(mods / (name + ".json") for name in ("example", "ice-vector", "mint-circuit", "solar-relay", "pink-kitty", "monochrome", "station"))):
        subprocess.run([sys.executable, "-B", "scmods.py", "check", path], cwd=work, check=True)
print("PASS source archive, component wiring, existing file protection, starter packages")

with tempfile.TemporaryDirectory() as work:
    expected = json.loads((mods / "relay.json").read_bytes())
    with zipfile.ZipFile(mods / "relay-source.zip") as bundle:
        assert bundle.read("scmods.py") == (mods / "scmods.py").read_bytes()
        for name in ("layout.json", "scmods.py", *(key + ".scui" for key in expected["components"])):
            Path(work, name).write_bytes(bundle.read(name))
    cmd = [sys.executable, "-B", "scmods.py", "pack", "layout.json"]
    for key in expected["components"]:
        cmd.extend(["--component", f"{key}={key}.scui"])
    subprocess.run([*cmd, "--out", "my-relay.json"], cwd=work, check=True)
    assert json.loads(Path(work, "my-relay.json").read_bytes()) == expected
print("PASS Relay archive and all station, chat and flight components")

with tempfile.TemporaryDirectory() as work:
    expected = json.loads((mods / "vector.json").read_bytes())
    with zipfile.ZipFile(mods / "vector-source.zip") as bundle:
        assert bundle.read("scmods.py") == (mods / "scmods.py").read_bytes()
        for name in ("layout.json", "scmods.py", *(key + ".scui" for key in expected["components"])):
            Path(work, name).write_bytes(bundle.read(name))
    cmd = [sys.executable, "-B", "scmods.py", "pack", "layout.json"]
    for key in expected["components"]:
        cmd.extend(["--component", f"{key}={key}.scui"])
    subprocess.run([*cmd, "--out", "my-vector.json"], cwd=work, check=True)
    assert json.loads(Path(work, "my-vector.json").read_bytes()) == expected
print("PASS Vector archive and all station, chat and flight components")
