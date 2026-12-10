"""06 · Family Weekend — playful and rounded: sticker shapes, a who's-coming stay picker, chat-style FAQ."""
from .common import (STAYS, FAQ, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, AMENITY_LIST, GALLERY, PHOTO_COUNT,
                     WHATSAPP, icon, img, photo_link, src, vmark, tabs, menu, contact_list, map_embed,
                     enquiry_form, mobile_bar, nav_toggle, nav_links)

FONTS = "family=Baloo+2:wght@500;600;700;800&family=Nunito:wght@400;600;700;800"
WHO = {"aarambh": ("users", "Big family or group"), "aatithya": ("house", "One family"), "deluxe": ("bed-double", "Couples &amp; small families")}


def header():
    return f"""<header class="hdr"><div class="pill">
<a class="brand" href="#main"><span class="sun" aria-hidden="true">{icon("sun", 22)}</span>Village 9 <small>Alibag</small></a>
<nav id="site-nav" class="nav" aria-label="Main">{nav_links()}<a class="nav-cta" href="#enquire">Family enquiry</a></nav>
{nav_toggle()}
</div></header>"""


def hero():
    return f"""<section class="hero" aria-labelledby="hero-title">
<div class="hero-copy">
<p class="hello">{icon("sparkles", 18)} Family weekends in Alibag</p>
<h1 id="hero-title">Room for <span>everyone.</span></h1>
<p>Bungalows, cottage rooms, a cricket ground and home-cooked meals for the whole family, all in one green farm in Satirje.</p>
<div class="actions"><a class="btn" href="#who">Find our stay</a><a class="btn btn-white" href="#experiences">Things to do</a></div>
</div>
<div class="hero-art">
<div class="blob b1">{img("f3", "The swimming tank beside the cottages", "(max-width: 760px) 80vw, 36vw", eager=True)}</div>
<div class="blob b2">{img("f1", "Aarambh Bungalow", "(max-width: 760px) 40vw, 16vw")}</div>
<div class="blob b3">{img("f5", "Barbecue in the garden", "(max-width: 760px) 36vw, 13vw")}</div>
<span class="sticker s1">{icon("waves", 18)} Pools</span>
<span class="sticker s2">{icon("trophy", 18)} Cricket ground</span>
<span class="sticker s3">{icon("flame", 18)} Barbecue</span>
</div>
</section>"""


def picker():
    panels = []
    for s in STAYS:
        thumbs = "".join(photo_link(k, f'{s["name"]} · photo', s["id"], "(max-width: 760px) 30vw, 12vw") for k in s["photos"][:3])
        feats = "".join(f"<li>{icon('check', 18)}{f}</li>" for f in s["features"])
        ic, label = WHO[s["id"]]
        panel = f"""<div class="pick">
<div class="pick-photos">{photo_link(s["photo"], s["name"], s["id"], "(max-width: 760px) 92vw, 44vw", "pick-main")}<div class="pick-thumbs">{thumbs}</div></div>
<div class="pick-body"><p class="for">Perfect for: {s["best"].lower()}</p><h3>{s["name"]}</h3><p>{s["text"]}</p><ul>{feats}</ul>
<div class="actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Book {s["short"]}</a><button class="btn btn-white" type="button" data-open-set="{s['id']}">{icon("images", 18)} All photos</button></div></div>
</div>"""
        panels.append((s["id"], f'<span class="who-i">{icon(ic, 26)}</span><span>{label}</span>', panel))
    return f"""<section id="who" class="sec who" aria-labelledby="who-title">
<header class="sec-head"><p class="hello">{icon("users", 18)} Step 1</p><h2 id="who-title">Who’s coming?</h2><p>Pick your group and we’ll show you the stay that fits.</p></header>
{tabs("who", panels, "who-tabs", "who-list", "Group type")}
</section>"""


def compare():
    rows = [("Rooms", [s["rooms"] for s in STAYS]), ("Swimming", [s["water"] for s in STAYS]),
            ("Outdoor seating", ["Private garden and poolside", "Open-air seating", "In the coconut garden"]),
            ("Air-conditioned", ["Yes", "Yes", "Yes"]), ("Best for", [s["best"] for s in STAYS])]
    head = "".join(f"<th scope='col'>{s['name']}</th>" for s in STAYS)
    body = "".join(f"<tr><th scope='row'>{label}</th>{''.join(f'<td>{v}</td>' for v in vals)}</tr>" for label, vals in rows)
    return f"""<section id="stays" class="sec compare" aria-labelledby="cmp-title">
<header class="sec-head"><p class="hello">{icon("check", 18)} Side by side</p><h2 id="cmp-title">Compare the stays</h2></header>
<div class="table-wrap" tabindex="0" role="region" aria-label="Stay comparison table"><table><thead><tr><td></td>{head}</tr></thead><tbody>{body}</tbody></table></div>
</section>"""


def activities():
    tiles = "".join(f'<li class="t{n % 4}">{icon(ic, 34)}<strong>{name}</strong>{f"<small>{note}</small>" if note else ""}</li>' for n, (ic, name, note) in enumerate(AMENITY_LIST))
    return f"""<section id="experiences" class="sec acts" aria-labelledby="acts-title">
<header class="sec-head"><p class="hello">{icon("trophy", 18)} Play all day</p><h2 id="acts-title">Things to do <span>(and nothing at all)</span></h2></header>
<ul class="tiles">{tiles}</ul>
</section>"""


def food():
    panels = []
    for kind, label, cats in menu():
        cards = "".join(
            f'<article class="dish-card"><h3>{icon(ic, 24)} {cat}</h3><ul>{"".join(f"<li>{vmark(kind)}{d}</li>" for d in dishes)}</ul></article>'
            for cat, ic, dishes in cats)
        panels.append((kind, f'<span class="knob" aria-hidden="true"></span>{vmark(kind)}<span>{"Veg" if kind == "veg" else "Non-veg"}</span>', f'<div class="dish-grid">{cards}</div>'))
    return f"""<section id="food" class="sec food" aria-labelledby="food-title">
<div class="food-top">
<div><p class="hello">{icon("cooking-pot", 18)} Home-cooked</p><h2 id="food-title">What’s cooking?</h2><p>{FOOD_TEXT}</p></div>
<div class="food-pics">{photo_link("f4", "Misal pav from the Village 9 kitchen", "food", "(max-width: 760px) 45vw, 18vw")}{photo_link("f5", "Chicken on the barbecue", "food", "(max-width: 760px) 45vw, 18vw")}</div>
</div>
{tabs("food", panels, "food-tabs", "switch", "Vegetarian or non-vegetarian")}
<p class="food-note">{icon("info", 20)} {FOOD_NOTE} Barbecue on request. <a href="#enquire">Tell us what you’d like</a></p>
</section>"""


def albums():
    cards = []
    for gid, label, keys in GALLERY:
        hidden = "".join(f'<a href="{src(k)}" data-photo data-set="{gid}" data-caption="{label} · photo {i}" tabindex="-1">{label} photo {i}</a>' for i, k in enumerate(keys, 1))
        cover = img(keys[0], f"{label} cover photo", "(max-width: 760px) 45vw, 22vw")
        cards.append(f"""<li class="album"><button type="button" data-open-set="{gid}" aria-label="Open {label} album, {len(keys)} photos">
<span class="stack">{cover}</span><span class="al-name">{label}</span><span class="al-count">{icon("images", 16)} {len(keys)} photos</span></button>
<div hidden>{hidden}</div></li>""")
    return f"""<section id="gallery" class="sec albums" aria-labelledby="albums-title">
<header class="sec-head"><p class="hello">{icon("images", 18)} {PHOTO_COUNT} photos</p><h2 id="albums-title">Flip through the albums</h2><p>Tap an album to open it. Swipe or use the arrows to see every photo.</p></header>
<ul class="album-grid">{"".join(cards)}</ul>
</section>"""


def farm_groups():
    produce = [("g097", "Mangoes"), ("g088", "Bananas"), ("g091", "Cabbage"), ("g103", "Cauliflower")]
    tiles = "".join(f'<li>{photo_link(k, f"{name} on the farm", "nature", "(max-width: 760px) 22vw, 9vw")}<span>{name}</span></li>' for k, name in produce)
    return f"""<section id="farm" class="sec farm" aria-labelledby="farm-title">
<div class="farm-card"><p class="hello">{icon("sprout", 18)} On the farm</p><h2 id="farm-title">Show the kids where food grows</h2><p>{FARM_TEXT}</p><ul class="produce">{tiles}</ul></div>
<div class="group-card" id="groups">{icon("users", 40)}<h2>Family functions</h2><p>{GROUP_TEXT}</p><a class="btn btn-white" href="#enquire">Plan a gathering</a></div>
</section>"""


def chat_faq():
    bubbles = "".join(f'<li class="q"><p>{q}</p></li><li class="a"><span class="av" aria-hidden="true">V9</span><p>{a}</p></li>' for q, a in FAQ)
    return f"""<section id="faq" class="sec faq" aria-labelledby="faq-title">
<header class="sec-head"><p class="hello">{icon("message-circle", 18)} You asked</p><h2 id="faq-title">Parents’ questions</h2></header>
<ol class="chat">{bubbles}</ol>
</section>"""


def visit():
    steps = "".join(f'<li><span class="n">{n}</span>{icon(ic, 30)}<h3>{t}</h3><p>{d}</p></li>' for n, (ic, t, d) in enumerate(JOURNEY, 1))
    return f"""<section id="visit" class="sec visit" aria-labelledby="visit-title">
<header class="sec-head"><p class="hello">{icon("navigation", 18)} Getting here</p><h2 id="visit-title">Three easy steps</h2></header>
<ol class="steps">{steps}</ol>
<div class="visit-row">{map_embed()}{contact_list()}</div>
</section>"""


def enquire():
    return f"""<section id="enquire" class="sec enquire" aria-labelledby="enq-title">
<div class="enq-copy"><span class="big-sun" aria-hidden="true">{icon("sun", 64)}</span><h2 id="enq-title">Let’s plan your family weekend</h2><p>Tell us your dates and how many of you are coming. The hosts reply on WhatsApp between 10 am and 10 pm.</p></div>
{enquiry_form(title="Family enquiry", intro="Takes less than a minute.", button="Send to the hosts")}
</section>"""


def footer():
    return f'<footer class="ftr"><p class="brand"><span class="sun" aria-hidden="true">{icon("sun", 22)}</span>Village 9 <small>Alibag</small></p><nav aria-label="Footer">{nav_links()}</nav><p>Satirje, Alibag · <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp us</a></p></footer>'


def render():
    return f"{header()}<main id='main'>{hero()}{picker()}{compare()}{activities()}{food()}{albums()}{farm_groups()}{chat_faq()}{visit()}{enquire()}</main>{footer()}{mobile_bar()}"
