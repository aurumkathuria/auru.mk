"""Turn links.json into real redirect pages: auru.mk/<name> -> <name>/index.html.

Run after editing links.json:  python3 build_links.py
(Even without running it, new links still work through 404.html, which reads links.json live.
Built pages are better for link previews in iMessage, LinkedIn, etc.)
"""
import html
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).parent
links = json.loads((ROOT / "links.json").read_text())

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Aurum Kathuria</title>
<meta http-equiv="refresh" content="0; url={u}">
<link rel="canonical" href="{u}">
<script>location.replace({j});</script>
</head><body style="background:#0e0b0b;color:#eee7dc;font-family:monospace;padding:24px">
Redirecting to <a style="color:#e07a45" href="{u}">{u}</a>
</body></html>
"""

for name, url in links.items():
    d = ROOT / name
    if not url:  # empty = not set yet; remove any old page so 404.html handles it
        if d.is_dir() and (d / "index.html").exists() and len(list(d.iterdir())) == 1:
            shutil.rmtree(d)
        continue
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(PAGE.format(u=html.escape(url, quote=True), j=json.dumps(url)))
    print(f"auru.mk/{name} -> {url}")
