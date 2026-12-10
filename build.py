"""Generate the concept pages and the client picker at /concepts/."""
from pathlib import Path
import re

from sites.pages import write_page
from sites.picker import page as picker_page, REDIRECT

root = Path(__file__).parent
dist = root / "dist"
themes = [line.split("|") for line in (root / "themes.txt").read_text().splitlines()]
# Concepts shown in the pitch. Numbers stay as in themes.txt so each one keeps its template sites/c<number>.py.
KEEP = [1, 2, 3, 6, 7, 8, 9, 11, 14, 15]


def slug(number, name):
    return f"{number:02}-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


concepts = [(position, number, themes[number - 1][0], f"{slug(number, themes[number - 1][0])}.html")
            for position, number in enumerate(KEEP, 1)]
for _, number, _, file_name in concepts:
    # Each concept page has its own template in sites/c<number>.py (see sites/pages.py).
    write_page(number, concepts, dist / "concepts" / file_name)

(dist / "concepts" / "index.html").write_text(picker_page(concepts))
# Old link to the picker; now forwards to /concepts/.
(dist / "concepts.html").write_text(REDIRECT)

# The production site (concept 01, Coconut Grove) is the home page.
import site_build
site_build.build()
