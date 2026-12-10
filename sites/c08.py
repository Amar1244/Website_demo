"""08 · Village 9 Afterglow — night luxury: midnight blues, ember and gold, an evening timeline."""
from .common import (STAYS, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, AMENITY_LIST, GALLERY, PHOTO_COUNT,
                     WHATSAPP, icon, img, photo_link, vmark, menu, faq_items, contact_list, map_embed,
                     enquiry_form, mobile_bar, nav_toggle, nav_links)

FONTS = "family=Instrument+Serif:ital@0;1&family=DM+Sans:wght@400;500;600;700"


def header():
    return f"""<header class="hdr">
<nav id="site-nav" class="nav" aria-label="Main">{nav_links()}<a class="nav-cta" href="#enquire">Plan an evening</a></nav>
<a class="brand" href="#main">Village 9<small>Alibag</small></a>
{nav_toggle()}
</header>"""


def hero():
    wins = [("g021", "Aarambh Bungalow lit up in the evening"), ("g059", "The pool under the coconut palms at night"), ("g058", "Lit paths through the grounds at night")]
    frames = "".join(f'<figure class="win w{i}">{photo_link(k, alt, "grounds" if i else "aarambh", "(max-width: 760px) 60vw, 26vw")}</figure>' for i, (k, alt) in enumerate(wins))
    return f"""<section class="hero" aria-labelledby="hero-title">
<p class="eyebrow">Village 9 · Satirje, Alibag</p>
<h1 id="hero-title">Stay for the <em>slower</em> evenings.</h1>
<p class="lead">Swim as the light fades, gather for a home-cooked dinner, and ask about a barbecue under the coconut palms.</p>
<div class="actions"><a class="btn" href="#evening">See an evening here</a><a class="ghost" href="{WHATSAPP}" target="_blank" rel="noopener">{icon("message-circle", 18)} WhatsApp the hosts</a></div>
<div class="windows">{frames}</div>
</section>"""


def evening():
    moments = [
        ("sun", "Golden hour", "By the pool", "Aarambh has its own pool, and Aatithya and the Deluxe Rooms share a swimming tank. Take a last swim as the sky turns orange.", "g014", "Aarambh's pool at dusk with the hills behind", "aarambh"),
        ("utensils", "Dinner", "From the Village 9 kitchen", "Home-cooked vegetarian and non-vegetarian dinners, including coastal seafood. The hosts confirm the menu for your dates.", "f4", "Food from the Village 9 kitchen", "food"),
        ("flame", "After dinner", "Barbecue on request", "Ask the hosts to set up a barbecue in the garden for your group.", "f5", "Chicken barbecue on the grill", "food"),
        ("tent-tree", "Late evening", "Campfire, in season", "Campfires are seasonal. Bring the card games and the party speaker is there if you want music.", "g080", "Firewood stacked at Village 9", "views"),
        ("snowflake", "Lights out", "Cool, quiet rooms", "All bedrooms are air-conditioned. Hot water is available on request.", "g009", "A bedroom at Aarambh Bungalow", "aarambh"),
    ]
    items = "".join(f"""<li class="moment">
<div class="m-photo">{photo_link(k, alt, s, "(max-width: 760px) 90vw, 30vw")}</div>
<span class="glow" aria-hidden="true">{icon(ic, 22)}</span>
<div class="m-copy"><p class="time">{t}</p><h3>{h}</h3><p>{d}</p></div>
</li>""" for ic, t, h, d, k, alt, s in moments)
    return f"""<section id="evening" class="sec evening" aria-labelledby="eve-title">
<header class="sec-head"><p class="eyebrow">An evening at Village 9</p><h2 id="eve-title">From sunset to <em>lights out</em></h2></header>
<ol class="timeline">{items}</ol>
</section>"""


def stays():
    cards = "".join(f"""<article class="poster">
{img(s["photo"], s["name"], "(max-width: 760px) 100vw, 33vw", cls="poster-bg")}
<div class="glass"><p class="num">0{n} / 03</p><h3>{s["name"]}</h3><p class="facts">{s["rooms"]} · {s["water"]}</p><p>{s["text"]}</p>
<div class="poster-actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Enquire</a><button class="ghost" type="button" data-open-set="{s['id']}">{icon("images", 18)} Photos</button></div></div>
</article>""" for n, s in enumerate(STAYS, 1))
    return f"""<section id="stays" class="sec stays" aria-labelledby="stays-title">
<header class="sec-head"><p class="eyebrow">The stays</p><h2 id="stays-title">Three places to <em>unwind</em></h2></header>
<div class="posters">{cards}</div>
</section>"""


def food():
    cols = []
    for kind, label, cats in menu():
        blocks = "".join(f"""<details class="course"{" open" if i == 0 else ""}><summary>{icon(ic, 20)}<span>{cat}</span><small>{len(dishes)}</small>{icon("chevron-down", 18, "i chev")}</summary>
<ul>{"".join(f'<li><span>{d}</span><i aria-hidden="true"></i>{vmark(kind)}</li>' for d in dishes)}</ul></details>""" for i, (cat, ic, dishes) in enumerate(cats))
        cols.append(f'<div class="menu-col"><h3>{vmark(kind)} {label}</h3>{blocks}</div>')
    return f"""<section id="food" class="sec food" aria-labelledby="food-title">
<div class="food-intro"><p class="eyebrow">Dinner is served</p><h2 id="food-title">The evening <em>menu</em></h2><p>{FOOD_TEXT}</p><p class="note">{icon("info", 18)} {FOOD_NOTE}</p>
<div class="food-pics">{photo_link("f4", "Misal pav from the Village 9 kitchen", "food", "(max-width: 760px) 45vw, 15vw")}{photo_link("f5", "Barbecue in the garden", "food", "(max-width: 760px) 45vw, 15vw")}</div></div>
<div class="menu-cols">{"".join(cols)}</div>
</section>"""


def amenities():
    items = "".join(f'<li>{icon(ic, 30)}<strong>{name}</strong>{f"<small>{note}</small>" if note else ""}</li>' for ic, name, note in AMENITY_LIST)
    return f"""<section id="experiences" class="sec amen" aria-labelledby="amen-title">
<header class="sec-head center"><p class="eyebrow">At the farm</p><h2 id="amen-title">Everything you need, <em>nothing you don’t</em></h2></header>
<ul class="amen-grid">{items}</ul>
</section>"""


def farm_groups():
    return f"""<section id="farm" class="sec farm" aria-labelledby="farm-title">
<div class="farm-photo">{photo_link("g070", "Village 9 seen across the fields", "grounds", "(max-width: 760px) 100vw, 45vw")}</div>
<blockquote><p class="eyebrow">{icon("mountain", 18)} The farm</p><h2 id="farm-title"><em>“</em>Green in the monsoon, gold in summer.<em>”</em></h2><p>{FARM_TEXT}</p></blockquote>
</section>
<section id="groups" class="groups" aria-labelledby="groups-title">
<div><p class="eyebrow">{icon("users", 18)} Gatherings</p><h2 id="groups-title">An evening for <em>everyone</em></h2><p>{GROUP_TEXT}</p></div>
<a class="btn" href="#enquire">Plan a group evening</a>
</section>"""


def gallery():
    options = "".join(f'<option value="{gid}">{label} ({len(keys)})</option>' for gid, label, keys in GALLERY)
    panels = "".join(
        f'<div class="grid" data-switch-panel="album:{gid}"{"" if n == 0 else " hidden"}>{"".join(photo_link(k, f"{label} · photo {i}", gid, "(max-width: 760px) 50vw, 25vw") for i, k in enumerate(keys, 1))}</div>'
        for n, (gid, label, keys) in enumerate(GALLERY))
    return f"""<section id="gallery" class="sec gallery" aria-labelledby="gallery-title">
<header class="gal-head"><div><p class="eyebrow">Gallery · {PHOTO_COUNT} photos</p><h2 id="gallery-title">Look <em>around</em></h2></div>
<label class="album-pick"><span>Album</span><select data-switch="album">{options}</select>{icon("chevron-down", 18, "i sel-i")}</label></header>
{panels}
</section>"""


def faq_visit():
    steps = "".join(f'<li>{icon(ic, 22)}<div><strong>{t}</strong><p>{d}</p></div></li>' for ic, t, d in JOURNEY)
    return f"""<section id="faq" class="sec faq" aria-labelledby="faq-title">
<header class="sec-head"><p class="eyebrow">Before you arrive</p><h2 id="faq-title">Questions, <em>answered</em></h2></header>
<div class="faq-list">{faq_items(icon_name="arrow-right")}</div>
</section>
<section id="visit" class="sec visit" aria-labelledby="visit-title">
<div><p class="eyebrow">Getting here</p><h2 id="visit-title">Across the <em>harbour</em></h2><ol class="route">{steps}</ol>{contact_list()}</div>
{map_embed()}
</section>"""


def enquire():
    return f"""<section id="enquire" class="sec enquire" aria-labelledby="enq-title">
<div class="enq-card">
<div class="enq-copy"><p class="eyebrow">Reservations</p><h2 id="enq-title">Save us an <em>evening</em></h2><p>Send your dates, headcount and meal preferences, and mention a barbecue if you’d like one. The hosts reply on WhatsApp between 10 am and 10 pm.</p></div>
{enquiry_form(title="Your evening", intro="We’ll prepare a WhatsApp message for you.")}
</div>
</section>"""


def footer():
    return f'<footer class="ftr"><p class="brand">Village 9<small>Alibag</small></p><nav aria-label="Footer">{nav_links()}</nav><p>Farm homestay · Satirje, Alibag</p></footer>'


def render():
    return f"{header()}<main id='main'>{hero()}{evening()}{stays()}{food()}{amenities()}{farm_groups()}{gallery()}{faq_visit()}{enquire()}</main>{footer()}{mobile_bar()}"
