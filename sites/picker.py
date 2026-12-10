"""The client-facing concept picker, served at /concepts/ (dist/concepts/index.html)."""
from html import escape

from .common import img, src

FONTS = "family=DM+Serif+Display:ital@0;1&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600"

# Concept number -> (card photo, colour words). Large tiles (1st, 5th, 9th) use the 1200px photos.
CARDS = {
    1: ("f3", "Forest green · cream · brass"),
    2: ("g014", "Teal · sand · coral"),
    3: ("g023", "Terracotta · turmeric · cream"),
    6: ("g060", "Cobalt · sunshine · coral"),
    7: ("f4", "Charcoal · turmeric · chilli"),
    8: ("g021", "Midnight · ember · gold"),
    9: ("g092", "Newsprint · ink · red"),
    11: ("g097", "Mango · turquoise · deep teal"),
    14: ("f2", "Navy · airmail red · sky blue"),
    15: ("f5", "Plum · kokum · mint"),
}

INCLUDED = ["Three stays with photos", "Full veg and non-veg menu", "107-photo gallery", "Amenities and farm",
            "Group stays and FAQ", "Map and directions", "WhatsApp enquiry form", "Built for phones"]


def page(concepts):
    """concepts = [(position, number, name, file_name)] in display order."""
    total = len(concepts)
    cards = "".join(
        f'<li class="card k{position}"><a href="{file}">{img(CARDS[number][0], "", "(max-width: 760px) 100vw, 66vw" if position in (1, 9) else "(max-width: 760px) 100vw, 33vw")}'
        f'<span class="num">{position:02}</span><span class="meta"><strong>{escape(name)}</strong><small>{CARDS[number][1]}</small></span>'
        f'<span class="go" aria-hidden="true">↗</span></a></li>'
        for position, number, name, file in concepts)
    included = "".join(f"<li>{item}</li>" for item in INCLUDED)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ten ways to slow down — Village 9 Alibag</title>
<meta name="description" content="Explore {total} website design concepts for Village 9 Alibag, each with its own look.">
<meta name="theme-color" content="#16261d">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&display=swap">
<link rel="stylesheet" href="css/picker.css"></head>
<body class="picker">
<a class="skip" href="#concepts">Skip to design concepts</a>
<header class="top"><p class="brand">Village 9<small>Alibag · Design directions</small></p><p class="count">{total} independent directions / 01–{total:02}</p></header>
<main>
<section class="hero" style="background-image:linear-gradient(90deg,#0d1a13d9 0%,#0d1a1399 45%,#0d1a1326 100%),url('{src("f1")}')">
<div class="hero-in">
<p class="eyebrow">Client preview · {total} website design concepts</p>
<h1>Ten ways<br>to slow down.</h1>
<p class="lede">Compare {total} website design directions for Village 9 Alibag. Open a concept from the collection below, then use the arrows at the top of any concept page to move between them. Choose the direction you would like to take forward.</p>
<a class="explore" href="#concepts">Explore the concepts <span aria-hidden="true">↓</span></a>
</div>
<p class="side" aria-hidden="true">Satirje · Alibag · Maharashtra</p>
</section>
<section class="collection" id="concepts" aria-labelledby="col-title">
<div class="col-head"><p class="eyebrow">The design collection</p><h2 id="col-title">One farm stay.<br>Ten different feelings.</h2></div>
<ol class="grid">{cards}</ol>
</section>
<section class="included" aria-labelledby="inc-title">
<div><p class="eyebrow">In every concept</p><h2 id="inc-title">Same content. Only the feeling changes.</h2>
<p>Every concept is a working website with the real Village 9 content, so you can compare them fairly.</p></div>
<ul>{included}</ul>
</section>
</main>
<footer class="foot"><p>Village 9 · Satirje, Alibag</p><p>Design concepts for review</p></footer>
</body></html>"""


REDIRECT = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Village 9 Alibag | Website Concepts</title>
<meta http-equiv="refresh" content="0; url=concepts/"><link rel="canonical" href="concepts/"></head>
<body><p><a href="concepts/">Open the Village 9 website concepts</a></p></body></html>"""
