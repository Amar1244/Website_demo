"""21 · Cinematic Luxury — a weekend told like a film: dark green and gold, scenes, still frames and end credits.
The look follows the client's "Cinematic Luxury" concept; every fact comes from common.py."""
from .common import (STAYS, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, AMENITY_LIST, GALLERY, PHOTO_COUNT,
                     icon, img, photo_link, vmark, menu, dish_count, faq_items, contact_list, map_embed,
                     enquiry_form, mobile_bar, nav_toggle, nav_links)

FONTS = "family=Bebas+Neue&family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@400;500;600;700"


def header():
    return f"""<header class="hdr">
<a class="brand" href="#main"><strong>V9 / Alibag</strong><small>A Village 9 picture</small></a>
<nav id="site-nav" class="nav" aria-label="Main">{nav_links()}<a class="nav-cta" href="#enquire">Reserve</a></nav>
{nav_toggle()}
</header>"""


def hero():
    return f"""<section class="hero" aria-labelledby="hero-title">
{img("g094", "Green fields at Village 9 with the hills behind", "100vw", eager=True, cls="hero-img")}
<div class="shade" aria-hidden="true"></div>
<p class="film-label">Village 9 pictures &nbsp;/&nbsp; Satirje, Alibag</p>
<p class="film-time">Ferry to Mandwa &nbsp;—&nbsp; 15 min to the farm</p>
<div class="film-title"><p class="kicker">A weekend in three acts</p><h1 id="hero-title">Beyond<br>the everyday.</h1>
<a class="cta" href="#enquire">Reserve your scene <span aria-hidden="true">↗</span></a></div>
<p class="film-frame">An Alibag story &nbsp;/&nbsp; 01</p>
</section>"""


def story():
    return f"""<section class="story" aria-labelledby="story-title">
<div class="story-meta"><span>The premise</span><span>01 — 03</span></div>
<p class="eyebrow">Take a different frame of mind</p>
<h2 id="story-title">Let the city<br>fall <em>out of frame.</em></h2>
<p>{FARM_TEXT}</p>
</section>
<section class="still" aria-label="Scene 01: the water">
{photo_link("g014", "Aarambh's private pool with the hills behind", "aarambh", "(max-width: 680px) 100vw, 90vw")}
<span>Scene 01 &nbsp;/&nbsp; The water</span><p>The afternoon, in no particular hurry.</p>
</section>"""


def experiences():
    scenes = [
        ("scene-large", "g059", "The pool under the coconut palms at night", "deluxe", "Scene 02 / After dark", "A pool under<br>the palms."),
        ("", "g009", "A bedroom at Aarambh Bungalow", "aarambh", "Scene 03 / The room", "Somewhere cool to sleep."),
        ("", "g052", "The coconut garden courtyard", "grounds", "Scene 04 / Outside", "Room for play."),
        ("scene-wide", "g070", "Village 9 seen across the fields", "grounds", "Scene 05 / The farm", "Green in the monsoon, gold in summer."),
    ]
    cards = "".join(f"""<article class="scene {cls}">{photo_link(k, alt, s, "(max-width: 680px) 100vw, 55vw")}
<div><span>{label}</span><h3>{title}</h3></div></article>""" for cls, k, alt, s, label, title in scenes)
    credits = "".join(f'<li>{icon(ic, 20)}<span><strong>{name}</strong>{f"<small>{note}</small>" if note else ""}</span></li>'
                      for ic, name, note in AMENITY_LIST)
    return f"""<section id="experiences" class="sec scenes" aria-labelledby="scenes-title">
<div class="sec-head"><p class="eyebrow">Act two / What the day holds</p><h2 id="scenes-title">Cut to a<br>better <em>setting.</em></h2></div>
<div class="scene-grid">{cards}</div>
<div class="call-sheet"><p class="eyebrow">On the call sheet</p><ul>{credits}</ul></div>
</section>"""


def stays():
    cards = "".join(f"""<article class="stay-card">
<div class="stay-photo">{photo_link(s["photo"], s["name"], s["id"], "(max-width: 680px) 100vw, 22vw")}</div>
<div class="stay-copy"><p class="meta">Lead role 0{n} &nbsp;/&nbsp; {s["rooms"]}</p><h3>{s["name"]}</h3>
<div class="opt"><span>Swimming</span><strong>{s["water"]}</strong></div>
<div class="opt"><span>Best for</span><strong>{s["best"]}</strong></div>
<p>{s["text"]}</p>
<div class="stay-actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Enquire <span aria-hidden="true">↗</span></a>
<button class="link" type="button" data-open-set="{s['id']}">{icon("images", 18)} All photos</button></div></div>
</article>""" for n, s in enumerate(STAYS, 1))
    return f"""<section id="stays" class="sec stays" aria-labelledby="stays-title">
<div class="sec-head"><p class="eyebrow">The cast</p><h2 id="stays-title">Three places<br><em>to stay.</em></h2>
<p>{GROUP_TEXT}</p></div>
<div class="stay-list">{cards}</div>
</section>"""


def food():
    cols = []
    for kind, label, cats in menu():
        blocks = "".join(f"""<div class="course"><h4>{icon(ic, 18)} {cat}</h4>
<ul>{"".join(f'<li>{vmark(kind)}<span>{d}</span></li>' for d in dishes)}</ul></div>""" for cat, ic, dishes in cats)
        cols.append(f'<div class="menu-col"><h3>{vmark(kind)} {label}</h3>{blocks}</div>')
    return f"""<section id="food" class="meals" aria-labelledby="food-title">
{img("f4", "Misal pav from the Village 9 kitchen", "100vw", cls="meals-bg")}
<div class="meals-copy"><p class="eyebrow">Act three / Around the table</p><h2 id="food-title">Home-cooked.<br>Every meal.</h2>
<p>{FOOD_TEXT}</p><a class="link" href="#menu">See all {dish_count()} dishes <span aria-hidden="true">↓</span></a></div>
</section>
<section id="menu" class="sec menu" aria-labelledby="menu-title">
<div class="sec-head"><p class="eyebrow">In order of appearance</p><h2 id="menu-title">The <em>menu.</em></h2>
<p class="note">{icon("info", 18)} {FOOD_NOTE}</p></div>
<div class="menu-cols">{"".join(cols)}</div>
</section>"""


def gallery():
    options = "".join(f'<option value="{gid}">{label} ({len(keys)})</option>' for gid, label, keys in GALLERY)
    panels = "".join(
        f'<div class="track" data-switch-panel="album:{gid}"{"" if n == 0 else " hidden"}>'
        + "".join(photo_link(k, f"{label} · photo {i}", gid, "(max-width: 680px) 75vw, 30vw", cls="frame",
                             inner=f'<span>Frame {i:02}</span>') for i, k in enumerate(keys, 1))
        + "</div>"
        for n, (gid, label, keys) in enumerate(GALLERY))
    return f"""<section id="gallery" class="sec gallery" aria-labelledby="gallery-title">
<div class="gal-head"><div><p class="eyebrow">The still frames · {PHOTO_COUNT} photos</p><h2 id="gallery-title">Actual places.<br>Actual moments.</h2></div>
<label class="album-pick"><span>Reel</span><select data-switch="album">{options}</select>{icon("chevron-down", 18, "i sel-i")}</label></div>
{panels}
</section>"""


def enquire():
    return f"""<section id="enquire" class="booking" aria-labelledby="enq-title">
<div class="booking-copy"><p class="eyebrow">Your scene is next</p><h2 id="enq-title">Send us your dates.</h2>
<p>Share your dates, headcount and meal preferences. The hosts confirm availability and reply on WhatsApp between 10 am and 10 pm.</p></div>
{enquiry_form(title="Your booking", intro="We’ll prepare a WhatsApp message for you.", button="Enquire on WhatsApp")}
</section>"""


def faq_visit():
    steps = "".join(f'<li>{icon(ic, 22)}<div><strong>{t}</strong><p>{d}</p></div></li>' for ic, t, d in JOURNEY)
    return f"""<section id="faq" class="sec faq" aria-labelledby="faq-title">
<div class="sec-head"><p class="eyebrow">End credits / Useful details</p><h2 id="faq-title">Before the <em>journey.</em></h2></div>
<div class="faq-list">{faq_items()}</div>
</section>
<section id="visit" class="sec visit" aria-labelledby="visit-title">
<div><p class="eyebrow">Location</p><h2 id="visit-title">Across the <em>harbour.</em></h2><ol class="route">{steps}</ol>{contact_list()}</div>
{map_embed()}
</section>"""


def footer():
    return (f'<footer class="ftr"><a class="brand" href="#main"><strong>V9 / Alibag</strong><small>Village 9 · Satirje, Maharashtra</small></a>'
            f'<nav aria-label="Footer">{nav_links()}</nav><p>Farm homestay · Satirje, Alibag</p></footer>')


def render():
    return (f"{header()}<main id='main'>{hero()}{story()}{experiences()}{stays()}{food()}{gallery()}{enquire()}{faq_visit()}</main>"
            f"{footer()}{mobile_bar(enquire_label='Reserve')}")
