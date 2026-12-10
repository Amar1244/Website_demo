"""01 · Coconut Grove — botanical luxury: full-bleed photography, serif type, brass details."""
from .common import (STAYS, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, TO_DO, COMFORTS, GALLERY, PHOTO_COUNT,
                     WHATSAPP, icon, img, photo_link, vmark, tabs, menu, dish_count, faq_items, contact_list, map_embed,
                     enquiry_form, mobile_bar, nav_toggle, nav_links)

FONTS = "family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&family=Manrope:wght@400;500;600;700"
ROMAN = ["I", "II", "III"]


def header():
    return f"""<header class="hdr">
<a class="brand" href="#main">Village 9<small>Alibag</small></a>
<nav id="site-nav" class="nav" aria-label="Main">{nav_links()}<a class="nav-cta" href="#enquire">Reserve a stay</a></nav>
{nav_toggle()}
</header>"""


def hero():
    return f"""<section class="hero" aria-labelledby="hero-title">
{img("f1", "Aarambh Bungalow at Village 9", eager=True, cls="hero-bg")}
<div class="hero-copy">
<p class="eyebrow">Farm homestay · Satirje, Alibag</p>
<h1 id="hero-title">Make time for the <em>green.</em></h1>
<p>A quiet Alibag homestay with bungalows, cottage rooms and home-cooked meals, set among coconut gardens.</p>
<div class="actions"><a class="btn" href="#stays">Explore the stays</a><a class="btn btn-ghost" href="{WHATSAPP}" target="_blank" rel="noopener">{icon("message-circle")} WhatsApp the hosts</a></div>
</div>
</section>
<ul class="facts" aria-label="At a glance">
<li>{icon("house", 26)}<strong>3 stays</strong><span>Bungalows &amp; cottages</span></li>
<li>{icon("waves", 26)}<strong>Private pool</strong><span>At Aarambh</span></li>
<li>{icon("cooking-pot", 26)}<strong>Home cooking</strong><span>Veg &amp; non-veg</span></li>
<li>{icon("ship", 26)}<strong>15–20 min</strong><span>From Mandwa Jetty</span></li>
</ul>"""


def stays():
    rows = []
    for n, s in enumerate(STAYS):
        thumbs = "".join(photo_link(k, f'{s["name"]} · photo', s["id"], "(max-width: 760px) 45vw, 20vw") for k in s["photos"][:2])
        feats = "".join(f"<li>{icon('check', 18)}{f}</li>" for f in s["features"])
        count = len(next(keys for gid, _, keys in GALLERY if gid == s["id"]))
        rows.append(f"""<article class="stay" id="stay-{s['id']}">
<div class="stay-media">{photo_link(s["photo"], s["name"], s["id"], "(max-width: 760px) 100vw, 55vw", "stay-main")}<div class="stay-thumbs">{thumbs}</div></div>
<div class="stay-body">
<span class="num" aria-hidden="true">{ROMAN[n]}</span>
<h3>{s["name"]}</h3>
<p class="meta">{s["rooms"]} <span aria-hidden="true">·</span> {s["water"]}</p>
<p>{s["text"]}</p>
<ul class="feats">{feats}</ul>
<div class="actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Enquire for {s["short"]}</a><button class="link" type="button" data-open-set="{s['id']}">{icon("images", 18)} See all {count} photos</button></div>
</div>
</article>""")
    return f"""<section id="stays" class="sec stays" aria-labelledby="stays-title">
<header class="sec-head"><p class="eyebrow">The stays</p><h2 id="stays-title">Three ways to stay</h2><p>Book a whole bungalow for the family or a cottage room for two. Every stay comes with garden seating and a pool to swim in.</p></header>
{"".join(rows)}
</section>"""


def food():
    panels = []
    for kind, label, cats in menu():
        cols = "".join(
            f'<div class="course"><h4>{icon(ic, 20)}{cat}</h4><ul>{"".join(f"<li>{d}</li>" for d in dishes)}</ul></div>'
            for cat, ic, dishes in cats)
        panels.append((kind, f"{vmark(kind)}<span>{label}</span>", f'<div class="courses">{cols}</div>'))
    return f"""<section id="food" class="sec food" aria-labelledby="food-title">
<div class="food-intro">
<p class="eyebrow">From the kitchen</p>
<h2 id="food-title">The Village 9 table</h2>
<p>{FOOD_TEXT}</p>
<div class="food-photos">{photo_link("f4", "Misal pav with farsan and pav from the Village 9 kitchen", "food", "(max-width: 760px) 60vw, 22vw")}{photo_link("f5", "Chicken barbecue on the grill in the garden", "food", "(max-width: 760px) 40vw, 14vw")}</div>
</div>
<div class="menu-card">
<p class="menu-title"><span>Menu</span></p>
<p class="menu-sub">{dish_count()} home-cooked dishes</p>
{tabs("menu", panels, "menu-tabs", "menu-switch", "Menu type")}
<p class="menu-note">{icon("info", 18)} {FOOD_NOTE} Barbecue on request.</p>
<a class="btn" href="#enquire">Ask about meals</a>
</div>
</section>"""


def experiences():
    def lst(items):
        return "".join(f'<li>{icon(ic, 22)}<span><strong>{name}</strong>{f"<small>{note}</small>" if note else ""}</span></li>' for ic, name, note in items)
    return f"""<section id="experiences" class="sec exp" aria-labelledby="exp-title">
<div class="exp-photo">{photo_link("g018", "The pool at Aarambh with green hills behind", "views", "(max-width: 760px) 100vw, 40vw")}</div>
<div class="exp-body">
<p class="eyebrow">Days at the farm</p>
<h2 id="exp-title">Slow days, <em>well spent</em></h2>
<div class="exp-lists"><div><h3>Things to do</h3><ul>{lst(TO_DO)}</ul></div><div><h3>Comforts</h3><ul>{lst(COMFORTS)}</ul></div></div>
</div>
</section>"""


def farm():
    produce = [("g097", "Raw mangoes"), ("g091", "Cabbages growing on the farm"), ("g088", "Bananas on the tree"), ("g103", "Cauliflower on the farm")]
    thumbs = "".join(photo_link(k, alt, "nature", "(max-width: 760px) 22vw, 8vw") for k, alt in produce)
    return f"""<section id="farm" class="farm" aria-labelledby="farm-title">
<div class="farm-photo">{photo_link("g092", "Green fields beside Village 9", "nature", "(max-width: 760px) 100vw, 640px")}</div>
<div class="farm-card">
<p class="eyebrow">{icon("sprout", 18)} The farm</p>
<h2 id="farm-title">Fields, palms and Kanakeshwar</h2>
<p>{FARM_TEXT}</p>
<div class="produce">{thumbs}</div>
</div>
</section>"""


def gallery():
    items = []
    for gid, label, keys in GALLERY:
        grid = "".join(photo_link(k, f"{label} · photo {i}", gid, "(max-width: 760px) 50vw, 25vw") for i, k in enumerate(keys, 1))
        items.append((gid, f'{label} <small>{len(keys)}</small>', f'<div class="grid">{grid}</div>'))
    return f"""<section id="gallery" class="sec gallery" aria-labelledby="gallery-title">
<header class="sec-head"><p class="eyebrow">Gallery</p><h2 id="gallery-title">Around Village 9</h2><p>{PHOTO_COUNT} photos of the stays, grounds, farm and food. Tap any photo to view it full screen.</p></header>
{tabs("gal", items, "gal-tabs", "gal-switch", "Photo albums")}
</section>"""


def groups_faq():
    return f"""<section id="groups" class="sec groups" aria-labelledby="groups-title">
<div class="groups-media">{photo_link("g052", "The coconut garden courtyard", "grounds", "(max-width: 760px) 100vw, 45vw")}</div>
<div><p class="eyebrow">{icon("users", 18)} Groups &amp; gatherings</p><h2 id="groups-title">Room for the whole family</h2><p>{GROUP_TEXT}</p><a class="btn" href="#enquire">Plan a group stay</a></div>
</section>
<section id="faq" class="sec faq" aria-labelledby="faq-title">
<header class="sec-head"><p class="eyebrow">Good to know</p><h2 id="faq-title">Questions, answered</h2></header>
<div class="faq-list">{faq_items()}</div>
</section>"""


def visit():
    steps = "".join(f'<li><span class="step-i">{icon(ic, 22)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for ic, t, d in JOURNEY)
    return f"""<section id="visit" class="sec visit" aria-labelledby="visit-title">
<div class="visit-body">
<p class="eyebrow">Getting here</p><h2 id="visit-title">From Mumbai by sea</h2>
<ol class="journey">{steps}</ol>
{contact_list()}
</div>
{map_embed()}
</section>"""


def enquire():
    return f"""<section id="enquire" class="enquire" aria-labelledby="enq-title">
<div class="enq-copy"><p class="eyebrow">Reservations</p><h2 id="enq-title">Reserve your <em>weekend</em></h2><p>Tell us your dates, how many of you are coming and what you’d like to eat. The hosts reply on WhatsApp between 10 am and 10 pm.</p></div>
{enquiry_form()}
</section>"""


def footer():
    return f"""<footer class="ftr">
<p class="ftr-brand">Village 9<small>Alibag</small></p>
<nav aria-label="Footer">{nav_links()}</nav>
<p class="ftr-small">Farm homestay · Satirje, Alibag, Maharashtra</p>
</footer>"""


def render():
    return f"""{header()}<main id="main">{hero()}{stays()}{food()}{experiences()}{farm()}{gallery()}{groups_faq()}{visit()}{enquire()}</main>{footer()}{mobile_bar()}"""
