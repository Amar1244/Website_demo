"""02 · Alibag Coast — seaside modern: sea teal and coral, arches, waves, swipeable rows."""
from .common import (STAYS, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, AMENITY_LIST, GALLERY, PHOTO_COUNT,
                     WHATSAPP, icon, img, photo_link, vmark, tabs, menu, faq_items, contact_list, map_embed,
                     enquiry_form, mobile_bar, nav_toggle, nav_links)

FONTS = "family=Outfit:wght@400;500;600;700;800&family=Figtree:wght@400;500;600;700"


def wave(cls="wave", flip=False):
    path = "M0,48 C180,90 360,8 540,40 C720,72 900,96 1080,56 C1260,16 1350,24 1440,40 L1440,100 L0,100 Z"
    return f'<svg class="{cls}{" flip" if flip else ""}" viewBox="0 0 1440 100" preserveAspectRatio="none" aria-hidden="true"><path d="{path}"/></svg>'


def header():
    return f"""<header class="hdr">
<a class="brand" href="#main">{icon("waves", 24)}<span>Village 9 <small>Alibag</small></span></a>
<nav id="site-nav" class="nav" aria-label="Main"><p class="sheet-title">Explore Village 9</p>{nav_links()}<a class="nav-cta" href="#enquire">Check dates</a></nav>
{nav_toggle()}
</header>"""


def hero():
    return f"""<section class="hero" aria-labelledby="hero-title">
<div class="hero-copy">
<p class="chip">{icon("map-pin", 16)} Satirje · Alibag</p>
<h1 id="hero-title">Your Alibag weekend starts here.</h1>
<p>Find your bungalow, see the rooms and plan the ferry ride from Mumbai to a farm homestay among coconut palms.</p>
<div class="actions"><a class="btn" href="#stays">Find your stay {icon("arrow-right", 18)}</a><a class="btn btn-line" href="{WHATSAPP}" target="_blank" rel="noopener">{icon("message-circle", 18)} WhatsApp</a></div>
<ul class="quick"><li><strong>3</strong> stays</li><li><strong>1</strong> private pool</li><li><strong>15–20</strong> min from Mandwa</li></ul>
</div>
<div class="hero-art">
<div class="arch">{img("f2", "Aatithya Bungalow among the trees", "(max-width: 760px) 90vw, 40vw", eager=True)}</div>
<div class="pebble">{img("f3", "The swimming tank beside the cottages", "(max-width: 760px) 40vw, 16vw")}</div>
<svg class="badge" viewBox="0 0 200 200" role="img" aria-label="15 to 20 minutes from Mandwa Jetty">
<defs><path id="c02-ring" d="M100,100 m-72,0 a72,72 0 1,1 144,0 a72,72 0 1,1 -144,0"/></defs>
<circle cx="100" cy="100" r="98"/><text><textPath href="#c02-ring">15–20 MIN FROM MANDWA JETTY • BY FERRY •</textPath></text>
<use href="#i-ship" x="76" y="76" width="48" height="48"/></svg>
</div>
{wave("wave to-foam")}
</section>"""


def route():
    steps = "".join(f'<li><span class="dot">{icon(ic, 26)}</span><h3>{t}</h3><p>{d}</p></li>' for ic, t, d in JOURNEY)
    return f"""<section id="visit" class="sec route" aria-labelledby="route-title">
<header class="sec-head"><p class="kicker">The route</p><h2 id="route-title">Mumbai to Village 9, by sea and road</h2></header>
<ol class="steps">{steps}</ol>
<div class="route-grid">{map_embed()}<div class="route-card"><h3>Contact the hosts</h3>{contact_list()}</div></div>
</section>"""


def stays():
    cards = []
    for s in STAYS:
        private = s["water"] == "Private pool"
        feats = "".join(f"<li>{icon('check', 16)}{f}</li>" for f in s["features"])
        cards.append(f"""<article class="stay">
<div class="stay-photo">{photo_link(s["photo"], s["name"], s["id"], "(max-width: 760px) 85vw, 32vw")}<span class="tag{" tag-hot" if private else ""}">{icon("waves", 16)} {s["water"]}</span></div>
<div class="stay-body">
<h3>{s["name"]}</h3>
<p class="chips"><span>{icon("bed-double", 16)} {s["rooms"]}</span><span>{icon("users", 16)} {s["best"]}</span></p>
<p>{s["text"]}</p>
<ul class="feats">{feats}</ul>
<div class="stay-actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Check dates</a><button class="btn btn-soft" type="button" data-open-set="{s['id']}">{icon("images", 18)} Photos</button></div>
</div>
</article>""")
    return f"""<section id="stays" class="sec stays" aria-labelledby="stays-title">
<header class="sec-head row"><div><p class="kicker">Where you’ll stay</p><h2 id="stays-title">Pick your place by the palms</h2></div>
<div class="arrows"><button type="button" data-scroll-target="stay-track" data-dir="-1" aria-label="Previous stays">{icon("chevron-left")}</button><button type="button" data-scroll-target="stay-track" data-dir="1" aria-label="More stays">{icon("chevron-right")}</button></div></header>
<div class="track stay-track" id="stay-track">{"".join(cards)}</div>
</section>"""


def amenities():
    items = "".join(f'<li><span class="bubble">{icon(ic, 26)}</span><strong>{name}</strong>{f"<small>{note}</small>" if note else ""}</li>' for ic, name, note in AMENITY_LIST)
    return f"""<section id="experiences" class="amen" aria-labelledby="amen-title">
{wave("wave to-sea flip")}
<div class="amen-in"><header class="sec-head"><p class="kicker">Included at the farm</p><h2 id="amen-title">Everything for a lazy coastal weekend</h2></header>
<ul class="amen-grid">{items}</ul></div>
{wave("wave to-sand")}
</section>"""


def food():
    items = []
    for kind, label, cats in menu():
        for cat, ic, dishes in cats:
            pills = "".join(f"<li>{vmark(kind)}{d}</li>" for d in dishes)
            ident = cat.lower().replace(" and ", "-").replace(" ", "-")
            panel = f'<div class="dish-panel"><p class="dish-head">{icon(ic, 22)} <strong>{cat}</strong> <span>{label} · {len(dishes)} dishes</span></p><ul class="pills">{pills}</ul></div>'
            items.append((ident, f"{vmark(kind)}<span>{cat}</span>", panel))
    return f"""<section id="food" class="sec food" aria-labelledby="food-title">
<div class="food-side">
<p class="kicker">Home cooking</p>
<h2 id="food-title">Konkan flavours, cooked on the farm</h2>
<p>{FOOD_TEXT}</p>
<div class="food-pics">{photo_link("f4", "Misal pav with farsan and pav from the Village 9 kitchen", "food", "(max-width: 760px) 45vw, 18vw")}{photo_link("f5", "Chicken barbecue on the grill in the garden", "food", "(max-width: 760px) 45vw, 18vw")}</div>
</div>
<div class="food-main">
<p class="legend">{vmark("veg")} Vegetarian <span></span> {vmark("nonveg")} Non-vegetarian</p>
{tabs("dish", items, "dish-tabs", "dish-chips", "Menu categories")}
<div class="bbq">{icon("flame", 28)}<div><strong>Barbecue on request</strong><p>{FOOD_NOTE} Mention a barbecue in your enquiry.</p></div><a class="btn" href="#enquire">Ask about meals</a></div>
</div>
</section>"""


def gallery():
    rows = []
    for gid, label, keys in GALLERY:
        track = "".join(photo_link(k, f"{label} · photo {i}", gid, "(max-width: 760px) 70vw, 320px") for i, k in enumerate(keys, 1))
        rows.append(f"""<div class="album">
<div class="album-head"><h3>{label} <span>{len(keys)}</span></h3><div class="arrows"><button type="button" data-scroll-target="al-{gid}" data-dir="-1" aria-label="Scroll {label} back">{icon("chevron-left")}</button><button type="button" data-scroll-target="al-{gid}" data-dir="1" aria-label="Scroll {label} forward">{icon("chevron-right")}</button></div></div>
<div class="track album-track" id="al-{gid}">{track}</div></div>""")
    return f"""<section id="gallery" class="sec gallery" aria-labelledby="gallery-title">
<header class="sec-head"><p class="kicker">Gallery</p><h2 id="gallery-title">Swipe through Village 9</h2><p>{PHOTO_COUNT} photos in {len(GALLERY)} albums. Tap a photo to open it full screen.</p></header>
{"".join(rows)}
</section>"""


def farm_groups():
    return f"""<section id="farm" class="sec duo" aria-label="Farm and groups">
<article class="duo-card farm-card">{photo_link("g094", "Green fields at Village 9 with hills behind", "nature", "(max-width: 760px) 90vw, 45vw")}<div><p class="kicker">{icon("sprout", 16)} The farm</p><h2>Green fields, Kanakeshwar views</h2><p>{FARM_TEXT}</p></div></article>
<article class="duo-card group-card" id="groups">{photo_link("g053", "The coconut garden courtyard", "grounds", "(max-width: 760px) 90vw, 45vw")}<div><p class="kicker">{icon("users", 16)} Groups</p><h2>Bring the whole gang</h2><p>{GROUP_TEXT}</p><a class="btn" href="#enquire">Plan a group stay</a></div></article>
</section>"""


def faq():
    return f"""<section id="faq" class="sec faq" aria-labelledby="faq-title">
<header class="sec-head"><p class="kicker">FAQ</p><h2 id="faq-title">Before you pack</h2></header>
<div class="faq-grid">{faq_items(icon_name="sparkles")}</div>
</section>"""


def enquire():
    return f"""<section id="enquire" class="enquire" aria-labelledby="enq-title">
{wave("wave to-deep flip")}
<div class="enq-in">
<div class="enq-copy"><p class="kicker">Check dates</p><h2 id="enq-title">Ready for the ferry?</h2><p>Send your dates and group size. The hosts reply on WhatsApp between 10 am and 10 pm.</p>
<a class="call" href="tel:+919833005300">{icon("phone", 22)}<span><small>Prefer to call?</small>+91 98330 05300</span></a></div>
{enquiry_form(title="Your weekend", intro="We’ll turn this into a WhatsApp message.")}
</div>
</section>"""


def footer():
    return f"""<footer class="ftr"><a class="brand" href="#main">{icon("waves", 24)}<span>Village 9 <small>Alibag</small></span></a><nav aria-label="Footer">{nav_links()}</nav><p>Farm homestay · Satirje, Alibag</p></footer>"""


def render():
    return f"{header()}<main id='main'>{hero()}{route()}{stays()}{amenities()}{food()}{gallery()}{farm_groups()}{faq()}{enquire()}</main>{footer()}{mobile_bar(enquire_label='Dates')}"
