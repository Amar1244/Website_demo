"""Generate the concept pages and the client picker at /concepts/."""
from pathlib import Path
import re

from sites.pages import write_page
from sites.picker import page as picker_page, REDIRECT

root = Path(__file__).parent
dist = root / "dist"
themes = [line.split("|") for line in (root / "themes.txt").read_text().splitlines()]
# Concepts shown in the pitch. Numbers stay as in themes.txt so each one keeps its template sites/c<number>.py.
# 0 = the main website (dist/index.html, built by site_build.py), shown in the viewer between the designs.
KEEP = [8, 1, 0, 14, 15, 21, 2, 3, 6, 7, 11]
MAIN_SITE = ("Full Website Preview", "../index.html")


def slug(number, name):
    # No number in the file name: the order changes, so "08-..." would show a wrong number in the URL.
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


concepts = [(position, number, *(MAIN_SITE if number == 0 else
                                 (themes[number - 1][0], f"{slug(number, themes[number - 1][0])}.html")))
            for position, number in enumerate(KEEP, 1)]
for _, number, _, file_name in concepts:
    if number == 0:
        continue  # the main website is built by site_build.py below
    # Each concept page has its own template in sites/c<number>.py (see sites/pages.py).
    write_page(number, concepts, dist / "concepts" / file_name)

(dist / "concepts" / "index.html").write_text(picker_page(concepts))
# Old link to the picker; now forwards to /concepts/.
(dist / "concepts.html").write_text(REDIRECT)

# The production site (concept 01, Coconut Grove) is the home page.
import site_build
site_build.build()
