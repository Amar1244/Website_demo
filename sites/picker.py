"""The client-facing concept picker, served at /concepts/ (dist/concepts/index.html):
a slider with a live preview of each design on top, and the whole collection below."""
from html import escape

from .common import img

FONTS = "family=DM+Serif+Display:ital@0;1&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600"

# Concept number -> (card photo, colour words, one-line idea). Large tiles (1st, 5th, 9th) use the 1200px photos.
CARDS = {
    1: ("f3", "Forest green · cream · brass", "Calm botanical luxury: a full-screen hero, zig-zag stays and a printed menu card."),
    2: ("g014", "Teal · sand · coral", "Breezy and coastal: swipeable stay cards and a menu you browse by category."),
    3: ("g023", "Terracotta · turmeric · cream", "Warm Konkan heritage: arches, a thali-style menu and a masonry photo wall."),
    6: ("g060", "Cobalt · sunshine · coral", "Playful and bright: a “who’s coming?” stay picker and a comparison table."),
    7: ("f4", "Charcoal · turmeric · chilli", "Food first, like a magazine: a dark menu board and a running dish ticker."),
    8: ("g021", "Midnight · ember · gold", "An evening mood: a timeline from sunset to campfire and glowing stay posters."),
    9: ("g092", "Newsprint · ink · red", "A newspaper front page: listings, kitchen notes and a reservation slip."),
    11: ("g097", "Mango · turquoise · deep teal", "Sunny and farm-fresh: stay panels that open up and colourful menu cards."),
    14: ("f2", "Navy · airmail red · sky blue", "Vintage travel: postcard stays, stamp amenities and an order-slip menu."),
    15: ("f5", "Plum · kokum · mint", "Modern bento tiles for the stays, the menu and a mosaic photo wall."),
}

INCLUDED = ["Three stays with photos", "Full veg and non-veg menu", "107-photo gallery", "Amenities and farm",
            "Group stays and FAQ", "Map and directions", "WhatsApp enquiry form", "Built for phones"]


def slide(position, number, name, file, total):
    _, colours, idea = CARDS[number]
    shot = f"shots/{file[:2]}"
    loading = 'fetchpriority="high"' if position == 1 else 'loading="lazy"'
    return f"""<li class="slide" role="group" aria-roledescription="slide" aria-label="{position} of {total}: {escape(name)}">
<div class="s-text"><p class="s-num">{position:02}<span> / {total:02}</span></p><h2>{escape(name)}</h2><p class="s-col">{colours}</p><p class="s-idea">{idea}</p>
<a class="s-open" href="{file}">Open this website <span aria-hidden="true">↗</span></a></div>
<a class="s-devices" href="{file}" tabindex="-1" aria-hidden="true">
<span class="browser"><span class="bar"><i></i><i></i><i></i><span>village9 · {escape(name)}</span></span><img src="{shot}-desktop.jpg" width="1440" height="900" alt="" {loading} decoding="async"></span>
<span class="phone"><img src="{shot}-phone.jpg" width="390" height="844" alt="" {loading} decoding="async"></span></a>
</li>"""


def page(concepts):
    """concepts = [(position, number, name, file_name)] in display order."""
    total = len(concepts)
    slides = "".join(slide(position, number, name, file, total) for position, number, name, file in concepts)
    dots = "".join(f'<button type="button" data-go="{i}" aria-label="Show design {position}: {escape(name)}"></button>'
                   for i, (position, _, name, _) in enumerate(concepts))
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
<link rel="stylesheet" href="css/picker.css"><script src="js/picker.js" defer></script></head>
<body class="picker">
<a class="skip" href="#concepts">Skip to all design concepts</a>
<header class="top"><p class="brand">Village 9<small>Alibag · Design directions</small></p><p class="count">{total} independent directions / 01–{total:02}</p></header>
<main>
<section class="show" aria-labelledby="show-title">
<div class="show-head"><div><p class="eyebrow">Client preview · {total} website design concepts</p><h1 id="show-title">Ten ways to slow down.</h1></div>
<p class="lede">Press <strong>Next</strong> to flip through every design, open any one to try it, or scroll down to see them all side by side.</p></div>
<div class="slider" aria-roledescription="carousel" aria-label="Website designs" data-slider>
<div class="viewport"><ol class="slides">{slides}</ol></div>
<div class="s-nav"><button class="s-btn" type="button" data-prev aria-label="Previous design"><span aria-hidden="true">←</span><span class="s-lbl">Previous</span></button>
<div class="dots">{dots}</div>
<button class="s-btn s-next" type="button" data-next aria-label="Next design"><span class="s-lbl">Next</span><span aria-hidden="true">→</span></button></div>
<p class="s-status" aria-live="polite"></p>
</div>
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
