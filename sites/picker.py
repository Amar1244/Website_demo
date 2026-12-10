"""The client-facing viewer, served at /concepts/ (dist/concepts/index.html): a compact bar with
Previous / Next on top, and the chosen website itself shown below it in a frame."""
from html import escape

FONTS = "family=DM+Serif+Display&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600"

# Concept number -> (thumbnail photo for the design switcher, colour words, one-line idea).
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


def page(concepts):
    """concepts = [(position, number, name, file_name)] in display order."""
    total = len(concepts)
    _, first_number, first_name, first_file = concepts[0]
    _, first_colours, first_idea = CARDS[first_number]
    # Every design is described once, on its button in the "All designs" list; picker.js reads them from there.
    designs = "".join(
        f'<li><button type="button" data-design="{i}" data-file="{file}" data-name="{escape(name, quote=True)}" '
        f'data-colours="{escape(CARDS[number][1], quote=True)}" data-idea="{escape(CARDS[number][2], quote=True)}">'
        f'<span>{position:02}</span><strong>{escape(name)}</strong><small>{CARDS[number][1]}</small></button></li>'
        for i, (position, number, name, file) in enumerate(concepts))
    dots = "".join(f'<button type="button" data-go="{i}" aria-label="Show design {position}: {escape(name, quote=True)}"></button>'
                   for i, (position, _, name, _) in enumerate(concepts))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(first_name)} · Village 9 Alibag design concepts</title>
<meta name="description" content="Flip through {total} website design concepts for Village 9 Alibag.">
<meta name="theme-color" content="#16261d">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&display=swap">
<link rel="stylesheet" href="css/picker.css"><script src="js/picker.js" defer></script></head>
<body class="viewer" data-viewer>
<header class="bar">
<div class="row">
<p class="brand">Village 9<small>Alibag · {total} website design concepts</small></p>
<div class="tools">
<details class="all" data-all><summary>All designs</summary><ol class="all-list">{designs}</ol></details>
<a class="open" href="{first_file}" target="_blank" rel="noopener" aria-label="Open this design in a new tab" data-open><span>Open in new tab</span> <span aria-hidden="true">↗</span></a>
</div>
</div>
<div class="row">
<p class="now"><span class="num" data-num>01<small> / {total:02}</small></span><span class="what"><strong data-now-name>{escape(first_name)}</strong><small data-now-colours>{first_colours}</small></span></p>
<nav class="ctrl" aria-label="Choose a design">
<button class="btn" type="button" data-prev aria-label="Previous design"><span aria-hidden="true">←</span><span class="lbl">Previous</span></button>
<div class="dots">{dots}</div>
<button class="btn next" type="button" data-next aria-label="Next design"><span class="lbl">Next</span><span aria-hidden="true">→</span></button>
</nav>
</div>
</header>
<p class="hint"><span aria-hidden="true">↓</span> Your website is shown below. Scroll inside it to explore. <span class="idea" data-now-idea>{first_idea}</span></p>
<p class="status" aria-live="polite" data-status></p>
<iframe class="view" src="{first_file}" title="Website design: {escape(first_name, quote=True)}" data-view></iframe>
</body></html>"""


REDIRECT = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Village 9 Alibag | Website Concepts</title>
<meta http-equiv="refresh" content="0; url=concepts/"><link rel="canonical" href="concepts/"></head>
<body><p><a href="concepts/">Open the Village 9 website concepts</a></p></body></html>"""
