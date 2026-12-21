#!/usr/bin/env python3
"""SpaceCorps Mods command line. Requires Python 3.9 or later."""
import argparse
import base64
import getpass
import json
import re
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

API = "https://spacecorps-game.sliplane.app/api/"
CATEGORIES = ("Interface", "Audio", "Graphics", "Accessibility", "Gameplay", "Tools", "Other")
FORMATS = {".json": ("preset", 65536), ".zip": ("zip", 8388608), ".scmod": ("source", 4194304)}


def read(path, limit):
    with path.open("rb") as source:
        data = source.read(limit + 1)
    if not 0 < len(data) <= limit:
        raise ValueError(f"{path} must contain 1 to {limit:,} bytes")
    return data


def b64(data):
    return base64.b64encode(data).decode("ascii")


def image(path):
    data = read(path, 262144)
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError(f"{path} must be a JPEG up to 960 × 540 and 256 KiB")
    return b64(data)


def preset(data):
    obj = json.loads(data)
    if not isinstance(obj, dict) or type(obj.get("format")) is not int or obj["format"] not in (1, 2, 3):
        raise ValueError("Expected format 1, 2 or 3")
    fields = {"audio", "hud", "format"}
    definitions = obj.get("components", {})
    if obj["format"] == 3:
        fields.update(("components", "palette"))
        if "palette" in obj and (obj["palette"] not in ("pink", "grayscale") or not obj.get("screens")):
            raise ValueError("Use pink or grayscale with a format 3 screen")
        if not isinstance(definitions, dict) or not all(isinstance(s, str) for s in definitions.values()):
            raise ValueError("Use component names mapped to source strings")
    if obj["format"] >= 2:
        fields.update(("incompatible", "screens"))
    elif len(data) > 8192:
        raise ValueError("Format 1 packages must fit in 8 KiB")
    if set(obj) - fields or not ({"audio", "hud"} & obj.keys() or obj.get("screens")):
        raise ValueError("Include hud, audio or screens and check field names")
    ids = obj.get("incompatible", [])
    if (not isinstance(ids, list) or len(ids) > 32 or
            any(type(i) is not int or not 0 < abs(i) < 2**53 for i in ids) or len(set(ids)) != len(ids)):
        raise ValueError("Use up to 32 distinct incompatible listing numbers")
    screens = obj.get("screens", {})
    if not isinstance(screens, dict) or ("hud" in screens and "hud" in obj):
        raise ValueError("Use an object of screens with at most one HUD")
    total = expanded = 0
    for slot, nodes in screens.items():
        if not isinstance(nodes, list) or not 1 <= len(nodes) <= 64:
            raise ValueError(f"{slot} needs 1 to 64 elements")
        total += len(nodes)
        for node in nodes:
            if not isinstance(node, dict) or not isinstance(node.get("kind"), str):
                raise ValueError(f"Missing element kind on {slot}")
            if node["kind"] == "canvas":
                if obj["format"] != 3 or ("code" in node) == ("component" in node):
                    raise ValueError("Canvas needs format 3 and either code or a component name")
                key = node.get("component", "")
                if not isinstance(key, str):
                    raise ValueError("Expected a component name")
                source = node.get("code", definitions.get(key))
                if not isinstance(source, str) or not 1 <= len(source.encode()) <= 16384:
                    raise ValueError(f"{slot} needs 1 to 16384 bytes of code for {key or 'inline canvas'}")
                expanded += len(source.encode())
                if expanded > 65536:
                    raise ValueError("Use at most 64 KiB of expanded component code")
            if "columns" in node and (node["kind"] != "grid" or type(node["columns"]) is not int or not 2 <= node["columns"] <= 10):
                raise ValueError("Use 2 to 10 columns on an inventory grid")
            rect = node.get("rect")
            if (not isinstance(rect, list) or len(rect) != 4 or
                    any(type(v) is not int or v < 0 for v in rect) or min(rect[2:]) == 0 or
                    rect[0]+rect[2] > 1000 or rect[1]+rect[3] > 1000):
                raise ValueError(f"Invalid rect on {slot}")
    if total > 256:
        raise ValueError("Use up to 256 elements per package")
    if "audio" in obj:
        audio = obj["audio"]
        if not isinstance(audio, dict) or set(audio) != {"music", "sfx", "ui", "ambient"} or not all(type(v) is int and 0 <= v <= 100 for v in audio.values()):
            raise ValueError("Include music, sfx, ui and ambient as percentages from 0 to 100")
    if "hud" in obj:
        hud = obj["hud"]
        if not isinstance(hud, dict) or set(hud) - {"hull", "shield", "accent", "corners", "script"}:
            raise ValueError("Unrecognized HUD fields")
        if type(hud.get("corners")) is not int or not 0 <= hud["corners"] <= 12:
            raise ValueError("Use corners from 0 to 12")
        for field in ("hull", "shield", "accent"):
            color = hud.get(field)
            if not isinstance(color, str) or not re.fullmatch("#[0-9a-fA-F]{6}", color):
                raise ValueError(f"Use #RRGGBB for {field}")
            r, g, b = bytes.fromhex(color[1:])
            if 299*r + 587*g + 114*b < 125000:
                raise ValueError(f"Choose a brighter {field} color")
        script = hud.get("script", "")
        if not isinstance(script, str) or not script.isascii() or len(script) > 2048:
            raise ValueError("Use at most 2048 ASCII bytes for the HUD program")


def package(path):
    if path.suffix.lower() not in FORMATS:
        raise ValueError("Use .json, .zip or .scmod")
    kind, limit = FORMATS[path.suffix.lower()]
    data = read(path, limit)
    if kind == "preset":
        preset(data)
    elif kind == "zip":
        with zipfile.ZipFile(path) as archive:
            if not archive.namelist():
                raise ValueError("The ZIP is empty")
    else:
        text = data.decode("utf8")
        files = [line for line in text.splitlines() if line.startswith("diff --git ")]
        if not text.startswith("SpaceCorps-source-v1 ") or not files or any(
            not re.fullmatch(r"diff --git a/((?:client|assets|web|mobile)/.+) b/\1", line)
            or ".." in line for line in files
        ):
            raise ValueError("Use a client-only SpaceCorps source patch")
    return kind, b64(data)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def request(path, method, data=None, token=None):
    headers = {"Accept": "application/json, text/plain"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if data is not None:
        headers["Content-Type"] = "application/json"
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(API + path, data=body, headers=headers, method=method)
    try:
        with urllib.request.build_opener(NoRedirect).open(req, timeout=120) as res:
            raw = res.read().decode()
            return raw.strip().strip('"') if path == "auth/login" else json.loads(raw)
    except urllib.error.HTTPError as err:
        message = "Check your pilot name and password." if path == "auth/login" else err.read(300).decode(errors="replace")
        raise ValueError(f"HTTP {err.code} {message!r}") from None


def pack(layout, files, destination):
    """Only read explicitly named files. Component names in JSON never resolve to paths."""
    if not files or not destination or destination.suffix.lower() != ".json":
        raise ValueError("pack needs --component Name=file.scui and --out output.json")
    data = json.loads(read(layout, 65536))
    if not isinstance(data, dict) or data.get("format") != 3:
        raise ValueError("Use a format 3 layout file")
    components = data.setdefault("components", {})
    if not isinstance(components, dict):
        raise ValueError("Use an object of components")
    seen = set()
    for spec in files:
        name, sep, path = spec.partition("=")
        if not sep or not name or name in seen:
            raise ValueError("Specify each --component Name=file.scui once")
        seen.add(name)
        components[name] = read(Path(path), 16384).decode("utf8").replace("\r\n", "\n").rstrip("\r\n")
    result = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()
    if len(result) > 65536:
        raise ValueError("The packed JSON must fit in 64 KiB")
    preset(result)
    with destination.open("xb") as output:
        output.write(result)
    print(f"Packed {destination} ({len(result)} bytes). Upload this JSON as Interface.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "upload", "update", "pack"])
    parser.add_argument("file", type=Path)
    parser.add_argument("--pilot", help="Game account name. Password is prompted privately.")
    parser.add_argument("--name", help="Public listing title")
    parser.add_argument("--description", help="Include version, dependencies and installation notes")
    parser.add_argument("--category", choices=CATEGORIES)
    parser.add_argument("--cover", type=Path, help="JPEG cover")
    parser.add_argument("--image", type=Path, action="append", help="Repeat up to four times to set the gallery")
    parser.add_argument("--id", type=int, help="Listing ID for update")
    parser.add_argument("--revision", type=int, help="Current revision shown on listing, for update")
    parser.add_argument("--publish", action="store_true", help="I have permission to publish the files under my pilot name")
    parser.add_argument("--component", action="append", help="pack only, repeat Name=file.scui")
    parser.add_argument("--out", type=Path, help="pack only, a new JSON file")
    args = parser.parse_args()
    if args.command == "pack":
        return pack(args.file, args.component, args.out)
    if args.component or args.out:
        parser.error("Use --component and --out with pack")
    kind, payload = package(args.file)
    fields = dict(kind="mod", format=kind, file=payload)
    if args.cover:
        fields["cover"] = image(args.cover)
    if args.image:
        if len(args.image) > 4:
            parser.error("Choose at most four gallery images")
        fields["screenshots"] = [image(p) for p in args.image]
    if args.command == "check":
        print(f"Local package checks passed ({kind}). The server verifies UI components, scripts and image dimensions on upload.")
        return
    if not args.pilot or not args.publish:
        parser.error("Supply --pilot NAME and --publish to publish under that pilot name")
    update = args.command == "update"
    if update and (not args.id or args.id < 1 or not args.revision or args.revision < 1):
        parser.error("Updates require --id and --revision")
    if not update and (args.id is not None or args.revision is not None or not args.name or not args.category):
        parser.error("Use --name and --category for a new upload. Use update for an existing listing.")
    route = "mods"
    if update:
        route += "/" + str(args.id)
        item = request(route, "GET")["item"]
        if item["revision"] != args.revision or item["format"] != kind:
            parser.error("Check the current revision and package format on the website")
        fields.update({key: item[key] for key in ["name", "category", "description", "revision"]})
    for key in ["name", "description", "category"]:
        if getattr(args, key) is not None:
            fields[key] = getattr(args, key)
    fields.setdefault("description", "")
    if not sys.stdin.isatty():
        parser.error("Run publishing commands in an interactive terminal")
    password = getpass.getpass("SpaceCorps password: ")
    token = request("auth/login", "POST", {"username": args.pilot, "password": password})
    result = request(route, "PUT" if update else "POST", fields, token)
    print(f"Published revision {result['revision']} at https://play.spacecorps.tech/mods/?item={result['id']}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
