"""15 · Kokum & Mint — a bento layout: every section is a grid of rounded tiles."""
from .common import (STAYS, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, AMENITY_LIST, GALLERY, PHOTO_COUNT,
                     WHATSAPP, icon, img, src, photo_link, vmark, tabs, menu, dish_count, faq_items, contact_list,
                     map_embed, enquiry_form, mobile_bar, nav_toggle, nav_links)

FONTS = "family=Unbounded:wght@500;700;800&family=Instrument+Sans:wght@400;500;600;700"


def header():
    return f"""<header class="hdr"><div class="hdr-in">
<a class="brand" href="#main"><span class="dot" aria-hidden="true"></span>Village 9</a>
<nav id="site-nav" class="nav" aria-label="Main">{nav_links()}<a class="nav-cta" href="#enquire">Book a stay</a></nav>
{nav_toggle()}
</div></header>"""


def hero():
    return f"""<section class="hero bento" aria-labelledby="hero-title">
<div class="t t-a"><p class="pill">{icon("map-pin", 16)} Satirje, Alibag</p><h1 id="hero-title">Pools, plates &amp; plenty of space.</h1>
<p>A farm homestay with three stays, home cooking and a big green ground, 15–20 minutes from Mandwa Jetty.</p>
<div class="actions"><a class="btn" href="#stays">Find your stay</a><a class="btn btn-ghost" href="#food">See the menu</a></div></div>
<div class="t t-b">{photo_link("f1", "Aarambh Bungalow and its private pool", "aarambh", "(max-width: 760px) 100vw, 48vw")}<p class="tile-tag">Aarambh · private pool</p></div>
<a class="t t-c stat" href="#stays"><strong>3</strong><span>stays, from 4 rooms to a 5-bedroom bungalow</span></a>
<a class="t t-d stat" href="#food"><strong>{dish_count()}</strong><span>home-cooked dishes, veg and non-veg</span></a>
<a class="t t-e stat" href="#gallery"><strong>{PHOTO_COUNT}</strong><span>photos to look through</span></a>
<div class="t t-f">{photo_link("f4", "Misal pav from the Village 9 kitchen", "food", "(max-width: 760px) 50vw, 24vw")}</div>
</section>"""


def stays():
    groups = []
    for n, s in enumerate(STAYS):
        thumbs = "".join(f'<div class="t t-thumb">{photo_link(k, f"{s["name"]} · photo {i}", s["id"], "(max-width: 760px) 45vw, 16vw")}</div>' for i, k in enumerate(s["photos"][:2], 1))
        feats = "".join(f"<li>{icon('check', 16)}{f}</li>" for f in s["features"])
        groups.append(f"""<article class="stay bento s{n}" aria-labelledby="st-{s['id']}">
<div class="t t-photo">{photo_link(s["photo"], s["name"], s["id"], "(max-width: 760px) 100vw, 50vw")}</div>
<div class="t t-info"><p class="pill">{s["rooms"]}</p><h3 id="st-{s['id']}">{s["name"]}</h3><p>{s["text"]}</p>
<div class="actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Check dates</a><button class="btn btn-ghost" type="button" data-open-set="{s['id']}">{icon("images", 18)} All photos</button></div></div>
{thumbs}
<div class="t t-feat"><ul>{feats}</ul></div>
<div class="t t-best"><span>{icon("users", 22)}</span><p><small>Best for</small>{s["best"]}</p></div>
</article>""")
    return f"""<section id="stays" class="sec" aria-labelledby="stays-title">
<header class="sec-head"><h2 id="stays-title">Three ways to stay</h2><p>Book one for your family, or combine them for a bigger group.</p></header>
{"".join(groups)}
</section>"""


def food():
    photos = {"veg": ("f4", "Misal pav for breakfast"), "nonveg": ("f5", "Barbecue at Village 9")}
    panels = []
    for kind, label, cats in menu():
        tiles = "".join(f'<div class="t mtile m{i}"><h3><span>{icon(ic, 22)}</span>{cat}</h3><ul class="tags">{"".join(f"<li>{d}</li>" for d in dishes)}</ul></div>' for i, (cat, ic, dishes) in enumerate(cats))
        key, cap = photos[kind]
        count = sum(len(d) for _, _, d in cats)
        panels.append((kind, f'{vmark(kind)}<span>{"Veg" if kind == "veg" else "Non-veg"}</span>',
                       f'<div class="mbento">{tiles}<div class="t mphoto">{photo_link(key, cap, "food", "(max-width: 760px) 100vw, 30vw")}<p class="tile-tag">{cap}</p></div>'
                       f'<div class="t mcount"><strong>{count}</strong><span>{label.lower()} dishes</span></div></div>'))
    return f"""<section id="food" class="sec food" aria-labelledby="food-title">
<header class="sec-head"><h2 id="food-title">What’s cooking</h2><p>{FOOD_TEXT}</p></header>
{tabs("menu", panels, "seg-tabs", "seg", "Vegetarian or non-vegetarian menu")}
<p class="food-note">{icon("flame", 18)} {FOOD_NOTE} Barbecue is available on request.</p>
</section>"""


def amenities():
    chips = "".join(f'<li class="c{n % 4}">{icon(ic, 22)}<span>{name}{f" <small>· {note}</small>" if note else ""}</span></li>' for n, (ic, name, note) in enumerate(AMENITY_LIST))
    return f"""<section id="experiences" class="sec amen" aria-labelledby="amen-title">
<div class="amen-in"><header class="sec-head"><h2 id="amen-title">Everything at the farm</h2><p>Pools, games, campfires and the little comforts that make a weekend easy.</p></header>
<ul class="cloud">{chips}</ul></div>
</section>"""


def farm_groups():
    produce = [("g097", "Mangoes"), ("g088", "Bananas"), ("g103", "Cauliflower")]
    mini = "".join(f'<li>{photo_link(k, f"{name} on the farm", "nature", "(max-width: 760px) 30vw, 10vw")}<span>{name}</span></li>' for k, name in produce)
    return f"""<section id="farm" class="sec bento fg" aria-labelledby="farm-title">
<div class="t t-farm">{img("g092", "Green fields at Village 9", "(max-width: 760px) 100vw, 60vw", cls="bg")}<div class="farm-copy"><p class="pill">{icon("sprout", 16)} A working farm</p><h2 id="farm-title">Grown right here</h2><p>{FARM_TEXT}</p></div></div>
<div class="t t-produce"><h3>From the garden</h3><ul>{mini}</ul></div>
<div class="t t-groups" id="groups">{icon("users", 30)}<h3>Bringing everyone?</h3><p>{GROUP_TEXT}</p><a class="btn btn-light" href="#enquire">Plan a group stay</a></div>
</section>"""


def gallery():
    items = []
    for gid, label, keys in GALLERY:
        shown = "".join(f'<div class="t gt">{photo_link(k, f"{label} · photo {i}", gid, "(max-width: 760px) 50vw, 25vw")}</div>' for i, k in enumerate(keys[:7], 1))
        rest = "".join(f'<a href="{src(k)}" data-photo data-set="{gid}" data-caption="{label} · photo {i}" tabindex="-1">{label} photo {i}</a>' for i, k in enumerate(keys[7:], 8))
        more = (f'<button class="t gmore" type="button" data-open-set="{gid}"><strong>+{len(keys) - 7}</strong><span>See all {len(keys)}</span></button>'
                if len(keys) > 7 else "")
        items.append((gid, f"{label} <small>{len(keys)}</small>", f'<div class="mosaic">{shown}{more}</div><div hidden>{rest}</div>'))
    return f"""<section id="gallery" class="sec gallery" aria-labelledby="gallery-title">
<header class="sec-head"><h2 id="gallery-title">The photo wall</h2><p>{PHOTO_COUNT} photos in {len(GALLERY)} albums. Tap any photo to open it full size.</p></header>
{tabs("gal", items, "gal-tabs", "chips", "Photo albums")}
</section>"""


def faq():
    return f"""<section id="faq" class="sec faq" aria-labelledby="faq-title">
<header class="sec-head"><h2 id="faq-title">Questions, answered</h2></header>
<div class="faq-grid">{faq_items("qa", "chevron-down", open_first=True)}</div>
</section>"""


def visit():
    steps = "".join(f'<div class="t t-step"><span>{icon(ic, 24)}</span><p class="n">0{i}</p><h3>{t}</h3><p>{d}</p></div>' for i, (ic, t, d) in enumerate(JOURNEY, 1))
    return f"""<section id="visit" class="sec" aria-labelledby="visit-title">
<header class="sec-head"><h2 id="visit-title">Getting here</h2></header>
<div class="bento vb">{steps}<div class="t t-map">{map_embed()}</div><div class="t t-contact"><h3>Talk to the hosts</h3>{contact_list()}</div></div>
</section>"""


def enquire():
    return f"""<section id="enquire" class="sec" aria-labelledby="enq-title">
<div class="enq bento">
<div class="t enq-copy"><h2 id="enq-title">Pick your dates</h2><p>Tell us when you’re coming and how many of you there are. The hosts reply on WhatsApp between 10 am and 10 pm.</p>
<ul><li>{icon("check", 18)} No payment to send an enquiry</li><li>{icon("check", 18)} Ask about meals and barbecue</li><li>{icon("check", 18)} Combine stays for big groups</li></ul></div>
<div class="t enq-form">{enquiry_form(title="Your stay", intro="We’ll open WhatsApp with your details filled in.")}</div>
</div>
</section>"""


def footer():
    return f'<footer class="ftr"><p class="brand"><span class="dot" aria-hidden="true"></span>Village 9</p><nav aria-label="Footer">{nav_links()}</nav><p>Satirje, Alibag · <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></p></footer>'


def render():
    return (f"{header()}<main id='main'>{hero()}{stays()}{food()}{amenities()}{farm_groups()}{gallery()}{faq()}{visit()}{enquire()}</main>"
            f"{footer()}{mobile_bar(enquire_label='Book')}")
