"""11 · Mango & Turquoise — farm fresh and bright: expanding stay panels, colourful menu cards, a carousel."""
from .common import (STAYS, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, AMENITY_LIST, GALLERY, PHOTO_COUNT,
                     WHATSAPP, icon, img, photo_link, vmark, tabs, menu, faq_items, contact_list, map_embed,
                     enquiry_form, mobile_bar, nav_toggle, nav_links)

FONTS = "family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800"


def header():
    return f"""<header class="hdr">
<a class="brand" href="#main"><span class="mango" aria-hidden="true"></span>Village 9 <small>Alibag</small></a>
<nav id="site-nav" class="nav" aria-label="Main"><div class="nav-pill">{nav_links()}</div><a class="nav-cta" href="#enquire">Check availability</a></nav>
{nav_toggle()}
</header>"""


def hero():
    band = "".join(f"<span>{icon(ic, 20)} {name}</span>" for ic, name, _ in AMENITY_LIST)
    return f"""<section class="hero" aria-labelledby="hero-title">
<div class="hero-copy">
<p class="tag">{icon("sun", 18)} Sunny weekends in Satirje</p>
<h1 id="hero-title">A brighter kind of <span>getaway.</span></h1>
<p>Pool days, farm-fresh home cooking and room for the whole group, at a farm homestay 15–20 minutes from Mandwa Jetty.</p>
<div class="actions"><a class="btn" href="#stays">Explore stays {icon("arrow-right", 18)}</a><a class="btn btn-out" href="#food">See the menu</a></div>
</div>
<div class="hero-art">
<div class="frame">{img("f1", "Aarambh Bungalow at Village 9", "(max-width: 760px) 90vw, 44vw", eager=True)}</div>
<p class="fresh"><strong>Fresh</strong> from the farm</p>
<div class="mini">{img("g097", "Raw mangoes from the farm", "(max-width: 760px) 30vw, 12vw")}</div>
</div>
</section>
<div class="band" aria-hidden="true"><div class="band-in">{band}{band}</div></div>"""


def farm():
    produce = [("g097", "Mangoes"), ("g088", "Bananas"), ("g091", "Cabbage"), ("g087", "Chillies"), ("g103", "Cauliflower"), ("g090", "Pomegranate")]
    tiles = "".join(f'<li class="p{n % 3}">{photo_link(k, f"{name} on the farm", "nature", "(max-width: 760px) 45vw, 15vw")}<span>{name}</span></li>' for n, (k, name) in enumerate(produce))
    return f"""<section id="farm" class="sec farm" aria-labelledby="farm-title">
<div class="farm-copy"><p class="tag">{icon("sprout", 18)} Grown at Village 9</p><h2 id="farm-title">A working farm, right outside your door</h2><p>{FARM_TEXT}</p>
<a class="btn btn-out" href="#gallery">See the farm photos</a></div>
<ul class="produce">{tiles}</ul>
</section>"""


def stays():
    panels = "".join(f"""<article class="panel" tabindex="0" aria-labelledby="st-{s['id']}">
{img(s["photo"], s["name"], "(max-width: 760px) 100vw, 60vw", cls="panel-bg")}
<div class="panel-in"><p class="chip">{s["rooms"]}</p><h3 id="st-{s['id']}">{s["name"]}</h3>
<div class="panel-more"><p>{s["text"]}</p><ul class="stats"><li><b>{s["rooms"].split()[0]}</b>{" ".join(s["rooms"].split()[1:])}</li><li><b>{icon("waves", 20)}</b>{s["water"]}</li><li><b>{icon("users", 20)}</b>{s["best"]}</li></ul>
<div class="actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Check dates</a><button class="btn btn-glass" type="button" data-open-set="{s['id']}">{icon("images", 18)} Photos</button></div></div></div>
</article>""" for s in STAYS)
    return f"""<section id="stays" class="sec stays" aria-labelledby="stays-title">
<header class="sec-head"><p class="tag">{icon("house", 18)} Three stays</p><h2 id="stays-title">Pick your patch of sunshine</h2><p>Hover or tap a stay to see what’s inside.</p></header>
<div class="panels">{panels}</div>
</section>"""


def food():
    cards = []
    for kind, label, cats in menu():
        for cat, ic, dishes in cats:
            items = "".join(f"<li>{icon('check', 16)}{d}</li>" for d in dishes)
            cards.append(f'<article class="mcard" data-kind="{kind}"><p class="mk">{vmark(kind)} {label}</p><h3>{icon(ic, 24)} {cat}</h3><ul>{items}</ul></article>')
    return f"""<section id="food" class="sec food" aria-labelledby="food-title" data-filter-scope>
<header class="food-head"><div><p class="tag">{icon("cooking-pot", 18)} Home cooking</p><h2 id="food-title">Fresh, home-cooked and full of colour</h2><p>{FOOD_TEXT}</p></div>
<div class="filters" role="group" aria-label="Filter the menu"><button type="button" data-filter="all" aria-pressed="true">All</button><button type="button" data-filter="veg" aria-pressed="false">{vmark("veg")} Veg</button><button type="button" data-filter="nonveg" aria-pressed="false">{vmark("nonveg")} Non-veg</button></div></header>
<div class="mgrid">{"".join(cards)}
<article class="mcard photo-card">{photo_link("f4", "Misal pav from the Village 9 kitchen", "food", "(max-width: 760px) 100vw, 30vw")}</article>
<article class="mcard bbq-card">{icon("flame", 30)}<h3>Barbecue on request</h3><p>{FOOD_NOTE} Mention a barbecue in your enquiry.</p><a class="btn" href="#enquire">Ask about meals</a></article>
</div>
</section>"""


def amenities():
    items = "".join(f'<li><span>{icon(ic, 26)}</span><div><strong>{name}</strong>{f"<small>{note}</small>" if note else ""}</div></li>' for ic, name, note in AMENITY_LIST)
    return f"""<section id="experiences" class="sec amen" aria-labelledby="amen-title">
<header class="sec-head"><p class="tag">{icon("trophy", 18)} At the farm</p><h2 id="amen-title">All the good stuff, included</h2></header>
<ul class="amen-grid">{items}</ul>
<div class="groups" id="groups"><div>{icon("users", 34)}<h3>Coming as a big group?</h3><p>{GROUP_TEXT}</p></div><a class="btn" href="#enquire">Plan a group stay</a></div>
</section>"""


def gallery():
    items = []
    for gid, label, keys in GALLERY:
        slides = "".join(photo_link(k, f"{label} · photo {i}", gid, "(max-width: 760px) 85vw, 40vw", inner=f'<span class="count">{i}/{len(keys)}</span>') for i, k in enumerate(keys, 1))
        arrows = f'<div class="arrows"><button type="button" data-scroll-target="car-{gid}" data-dir="-1" aria-label="Previous photos">{icon("chevron-left")}</button><button type="button" data-scroll-target="car-{gid}" data-dir="1" aria-label="Next photos">{icon("chevron-right")}</button></div>'
        items.append((gid, f"{label} <small>{len(keys)}</small>", f'<div class="car-wrap"><div class="track car" id="car-{gid}">{slides}</div>{arrows}</div>'))
    return f"""<section id="gallery" class="sec gallery" aria-labelledby="gallery-title">
<header class="sec-head"><p class="tag">{icon("images", 18)} {PHOTO_COUNT} photos</p><h2 id="gallery-title">Take a look around</h2></header>
{tabs("car", items, "car-tabs", "car-switch", "Photo albums")}
</section>"""


def faq_visit():
    steps = "".join(f'<li><span>{icon(ic, 24)}</span><div><strong>{t}</strong><p>{d}</p></div></li>' for ic, t, d in JOURNEY)
    return f"""<section id="faq" class="sec faq" aria-labelledby="faq-title">
<header class="sec-head"><p class="tag">{icon("info", 18)} FAQ</p><h2 id="faq-title">Good to know</h2></header>
<div class="faq-grid">{faq_items(icon_name="chevron-down")}</div>
</section>
<section id="visit" class="sec visit" aria-labelledby="visit-title">
<div class="visit-copy"><p class="tag">{icon("navigation", 18)} Getting here</p><h2 id="visit-title">Ferry, then a short ride</h2><ol class="route">{steps}</ol></div>
{map_embed()}
<div class="visit-contact">{contact_list()}</div>
</section>"""


def enquire():
    return f"""<section id="enquire" class="sec enquire" aria-labelledby="enq-title">
<div class="enq-copy"><p class="tag">{icon("calendar-check", 18)} Availability</p><h2 id="enq-title">Let’s get your sunny weekend booked</h2><p>Send your dates and group size. The hosts reply on WhatsApp between 10 am and 10 pm.</p></div>
{enquiry_form(title="Check availability", intro="We’ll open WhatsApp with your details filled in.")}
</section>"""


def footer():
    return f'<footer class="ftr"><p class="brand"><span class="mango" aria-hidden="true"></span>Village 9 <small>Alibag</small></p><nav aria-label="Footer">{nav_links()}</nav><p>Satirje, Alibag · <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></p></footer>'


def render():
    return f"{header()}<main id='main'>{hero()}{farm()}{stays()}{food()}{amenities()}{gallery()}{faq_visit()}{enquire()}</main>{footer()}{mobile_bar(enquire_label='Dates')}"
