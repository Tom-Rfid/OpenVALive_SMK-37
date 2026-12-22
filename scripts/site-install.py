#!/usr/bin/env python3
"""The site's web installer, with a release's packages: web/install + firmware/ (every OpenVALive-SMK37-*.zip given:
its .fwsc and .build_id) + firmware.json. The packages of the release before are taken off.

    python3 scripts/site-install.py VERSION PAGES_DIR ZIP...     (PAGES_DIR: a checkout of gh-pages)
"""
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path


def main():
    version, pages, zips = sys.argv[1], Path(sys.argv[2]), [Path(z) for z in sys.argv[3:]]
    packages = []
    for z in zips:
        m = re.fullmatch(r"OpenVALive-SMK37-(Elite|Pro)(-Kids)?-" + re.escape(version) + r"\.zip", z.name)
        if not m:
            sys.exit(f"site-install: {z.name} is not a {version} package")
        packages.append((bool(m[2]), m[1], z))
    packages.sort(key=lambda p: p[:2])            # the normal edition first, Elite before Pro
    if [p[:2] for p in packages] != [(False, "Elite"), (False, "Pro"), (True, "Elite"), (True, "Pro")]:
        sys.exit("site-install: Elite, Pro and their Kids editions are all needed")
    out = pages / "install"
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(Path(__file__).resolve().parent.parent / "web/install", out, ignore=shutil.ignore_patterns("README.md"))
    (out / "firmware").mkdir()
    listed = []
    for kids, model, z in packages:
        entry = {"title": f"OpenVALive {'Kids ' if kids else ''}{version} ({model})"}
        with zipfile.ZipFile(z) as zf:
            for key in ("fwsc", "build_id"):
                name, = [n for n in zf.namelist() if n.endswith("." + key)]
                (out / "firmware" / name).write_bytes(zf.read(name))
                entry[key] = name
        listed.append(entry)
    (out / "firmware/firmware.json").write_text("[\n" + ",\n".join("  " + json.dumps(e) for e in listed) + "\n]\n")
    print("\n".join(e["title"] for e in listed))


main()
