"""03 · Konkan Courtyard — terracotta heritage: limewash, laterite, border motifs, a thali menu."""
from .common import (STAYS, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, AMENITY_LIST, GALLERY, PHOTO_COUNT,
                     PHONES, HOURS, WHATSAPP, icon, img, photo_link, vmark, tabs, menu, faq_items, contact_list, map_embed,
                     enquiry_form, mobile_bar, nav_toggle, nav_links)

FONTS = "family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,700;1,9..144,500&family=Karla:wght@400;500;600;700"


def border():
    return '<div class="motif" aria-hidden="true"></div>'


def header():
    return f"""<div class="strip"><span>{icon("clock", 16)} Calls &amp; WhatsApp {HOURS}</span><a href="tel:{PHONES[0][0]}">{icon("phone", 16)} {PHONES[0][1]}</a></div>
<header class="hdr">
<a class="brand" href="#main"><span class="brand-mark" aria-hidden="true">9</span><span>Village 9<small>Alibag · Konkan homestay</small></span></a>
{nav_toggle()}
<nav id="site-nav" class="nav" aria-label="Main">{nav_links()}<a class="nav-cta" href="#enquire">Ask the hosts</a></nav>
</header>"""


def hero():
    return f"""<section class="hero" aria-labelledby="hero-title">
<div class="hero-copy">
<p class="eyebrow">Satirje · Alibag</p>
<h1 id="hero-title">A little closer <em>to home.</em></h1>
<p>Unhurried afternoons in a coconut garden courtyard, open-air seating and home-cooked Konkan meals.</p>
<div class="actions"><a class="btn" href="#food">See the thali {icon("arrow-right", 18)}</a><a class="txt" href="#stays">View the stays</a></div>
</div>
<div class="collage">
<figure class="c-main">{img("f2", "Aatithya Bungalow among the trees", "(max-width: 760px) 80vw, 34vw", eager=True)}</figure>
<figure class="c-food">{img("f4", "Misal pav from the Village 9 kitchen", "(max-width: 760px) 40vw, 16vw")}</figure>
<figure class="c-yard">{img("g052", "The coconut garden courtyard", "(max-width: 760px) 45vw, 18vw")}</figure>
<p class="stamp" aria-hidden="true">Ghar<br>jaisa</p>
</div>
</section>
{border()}"""


def courtyard():
    shots = [("g051", "Coconut palms in the courtyard"), ("g053", "Painted paths through the garden"), ("g056", "Evening in the courtyard")]
    pics = "".join(photo_link(k, alt, "grounds", "(max-width: 760px) 33vw, 22vw") for k, alt in shots)
    return f"""<section class="sec yard" aria-labelledby="yard-title">
<div class="yard-copy"><p class="eyebrow">The aangan</p><h2 id="yard-title">Life happens in the courtyard</h2><p>Coconut palms, painted paths and space to sit outdoors with the family. Village 9 sits among coconut gardens and farm fields, with Kanakeshwar Mountain on the horizon.</p></div>
<div class="yard-pics">{pics}</div>
</section>"""


def stays():
    cards = []
    for i, s in enumerate(STAYS, 1):
        cards.append(f"""<article class="stay">
<div class="stay-frame">{photo_link(s["photo"], s["name"], s["id"], "(max-width: 760px) 92vw, 30vw")}<span class="stay-no" aria-hidden="true">0{i}</span></div>
<h3>{s["name"]}</h3>
<p>{s["text"]}</p>
<dl><div><dt>{icon("bed-double", 18)} Rooms</dt><dd>{s["rooms"]}</dd></div><div><dt>{icon("waves", 18)} Swimming</dt><dd>{s["water"]}</dd></div><div><dt>{icon("users", 18)} Best for</dt><dd>{s["best"]}</dd></div></dl>
<div class="stay-actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Enquire</a><button class="txt" type="button" data-open-set="{s['id']}">{icon("images", 18)} Photos</button></div>
</article>""")
    return f"""<section id="stays" class="sec stays" aria-labelledby="stays-title">
<header class="sec-head"><p class="eyebrow">Rooms &amp; bungalows</p><h2 id="stays-title">Choose your corner of Village 9</h2></header>
<div class="stay-grid">{"".join(cards)}</div>
</section>"""


def food():
    plates = {"veg": ("f4", "A vegetarian plate from the Village 9 kitchen"), "nonveg": ("f5", "Chicken on the barbecue grill")}
    panels = []
    for kind, label, cats in menu():
        cards = "".join(
            f'<article class="katori k{n}"><h3>{icon(ic, 22)} {cat}</h3><ul>{"".join(f"<li>{d}</li>" for d in dishes)}</ul></article>'
            for n, (cat, ic, dishes) in enumerate(cats, 1))
        note = {"veg": ("sprout", "Grown on the farm", "Village 9 grows vegetables beside the cottages."),
                "nonveg": ("flame", "Barbecue on request", "Chicken on the grill in the garden. Mention it in your enquiry.")}[kind]
        cards += f'<article class="katori k4 note-card">{icon(note[0], 22)}<h3>{note[1]}</h3><p>{note[2]}</p></article>'
        key, alt = plates[kind]
        plate = f'<figure class="plate">{img(key, alt, "(max-width: 760px) 70vw, 28vw")}<figcaption>{vmark(kind)} {label}</figcaption></figure>'
        panels.append((kind, f"{vmark(kind)} {label}", f'<div class="thali">{plate}{cards}</div>'))
    return f"""{border()}
<section id="food" class="sec food" aria-labelledby="food-title">
<header class="sec-head center"><p class="eyebrow">The Village 9 thali</p><h2 id="food-title">Served the Konkan way</h2><p>{FOOD_TEXT}</p></header>
{tabs("thali", panels, "thali-tabs", "thali-switch", "Choose vegetarian or non-vegetarian")}
<p class="food-note">{icon("info", 20)} {FOOD_NOTE} <a href="#enquire">Ask about meals</a></p>
</section>
{border()}"""


def amenities():
    items = "".join(f'<li><span class="win">{icon(ic, 28)}</span><strong>{name}</strong>{f"<small>{note}</small>" if note else ""}</li>' for ic, name, note in AMENITY_LIST)
    return f"""<section id="experiences" class="sec amen" aria-labelledby="amen-title">
<header class="sec-head center"><p class="eyebrow">At the farm</p><h2 id="amen-title">Games, pools and slow evenings</h2></header>
<ul class="amen-grid">{items}</ul>
</section>"""


def farm():
    produce = [("g097", "Raw mangoes"), ("g088", "Bananas"), ("g091", "Cabbage"), ("g087", "Green chillies"), ("g103", "Cauliflower"), ("g090", "Pomegranate")]
    tiles = "".join(f'<li>{photo_link(k, f"{name} at Village 9", "nature", "(max-width: 760px) 45vw, 15vw")}<span>{name}</span></li>' for k, name in produce)
    return f"""<section id="farm" class="sec farm" aria-labelledby="farm-title">
<div class="farm-copy"><p class="eyebrow">{icon("sprout", 18)} Grown here</p><h2 id="farm-title">A working farm under Kanakeshwar</h2><p>{FARM_TEXT}</p></div>
<ul class="produce">{tiles}</ul>
</section>
<section id="groups" class="groups" aria-labelledby="groups-title">
<div><p class="eyebrow">{icon("users", 18)} Family functions &amp; groups</p><h2 id="groups-title">Gather everyone under one roof</h2><p>{GROUP_TEXT}</p></div>
<a class="btn btn-light" href="#enquire">Plan a group stay</a>
</section>"""


def gallery():
    first = GALLERY[0][0]
    buttons = "".join(f'<button type="button" data-filter="{gid}" aria-pressed="{str(gid == first).lower()}">{label} <span>{len(keys)}</span></button>' for gid, label, keys in GALLERY)
    tiles = "".join(
        f'<figure data-kind="{gid}"{"" if gid == first else " hidden"}>{photo_link(k, f"{label} · photo {i}", gid, "(max-width: 760px) 50vw, 25vw")}</figure>'
        for gid, label, keys in GALLERY for i, k in enumerate(keys, 1))
    return f"""<section id="gallery" class="sec gallery" aria-labelledby="gallery-title" data-filter-scope>
<header class="sec-head center"><p class="eyebrow">Photo album</p><h2 id="gallery-title">Look around</h2><p>{PHOTO_COUNT} photos. Choose an album, then tap a photo to see it large.</p></header>
<div class="filters" role="group" aria-label="Photo albums">{buttons}</div>
<div class="masonry">{tiles}</div>
</section>"""


def faq_visit():
    steps = "".join(f'<li>{icon(ic, 22)}<div><strong>{t}</strong><p>{d}</p></div></li>' for ic, t, d in JOURNEY)
    return f"""<section id="faq" class="sec faq" aria-labelledby="faq-title">
<header class="sec-head"><p class="eyebrow">Good to know</p><h2 id="faq-title">Your questions</h2></header>
<div class="faq-list">{faq_items(icon_name="sparkles", open_first=True)}</div>
</section>
<section id="visit" class="sec visit" aria-labelledby="visit-title">
<div class="visit-copy"><p class="eyebrow">Directions</p><h2 id="visit-title">Finding Village 9</h2><ol class="route">{steps}</ol>{contact_list()}</div>
{map_embed()}
</section>"""


def enquire():
    return f"""{border()}
<section id="enquire" class="sec enquire" aria-labelledby="enq-title">
<div class="enq-card">
<div class="enq-copy"><p class="eyebrow">Ask the hosts</p><h2 id="enq-title">Come, stay a while</h2><p>Share your dates, headcount and meal preferences. The hosts will confirm the stay and the menu on WhatsApp.</p></div>
{enquiry_form(title="Your visit", intro="All fields go into one WhatsApp message.")}
</div>
</section>"""


def footer():
    return f"""<footer class="ftr">{border()}<div class="ftr-in"><p class="brand"><span class="brand-mark" aria-hidden="true">9</span><span>Village 9<small>Alibag · Konkan homestay</small></span></p><nav aria-label="Footer">{nav_links()}</nav><p class="ftr-note">Satirje, Alibag, Maharashtra · <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></p></div></footer>"""


def render():
    return f"{header()}<main id='main'>{hero()}{courtyard()}{stays()}{food()}{amenities()}{farm()}{gallery()}{faq_visit()}{enquire()}</main>{footer()}{mobile_bar(enquire_label='Ask')}"
