# auru.mk

Hub page + short links for auru.mk (GitHub Pages).

## Adding or changing a short link
1. Edit `links.json` — `"name": "https://destination"`. Leave a value as `""` to switch it off.
2. Optionally run `python3 build_links.py` to (re)build real redirect pages. Without it, new links still work through `404.html`.

Current links: /model, /resume, /cal, /ig, /in (also /linkedin).
