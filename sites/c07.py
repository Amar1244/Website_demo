"""07 · The Konkan Table — food magazine: charcoal and turmeric, condensed type, food first."""
from .common import (STAYS, FAQ, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, TO_DO, COMFORTS, GALLERY, PHOTO_COUNT,
                     WHATSAPP, MENUS, icon, img, photo_link, vmark, tabs, menu, dish_count, contact_list, map_embed,
                     enquiry_form, mobile_bar, nav_toggle)

FONTS = "family=Anton&family=Work+Sans:wght@400;500;600;700"
NAV = [("food", "Menu"), ("stays", "Stays"), ("experiences", "Things to do"), ("gallery", "Photos"), ("visit", "Find us")]


def links():
    return "".join(f'<a href="#{i}">{t}</a>' for i, t in NAV)


def header():
    return f"""<header class="hdr">
<a class="brand" href="#main"><span class="logo" aria-hidden="true">V9</span><span>Village 9 <small>Alibag</small></span></a>
<nav id="site-nav" class="nav" aria-label="Main">{links()}<a class="nav-cta" href="#enquire">Ask about meals</a></nav>
{nav_toggle()}
</header>"""


def hero():
    ticker = " ".join(f"<span>{d}</span>" for groups in MENUS.values() for dishes in groups.values() for d in dishes[:3])
    return f"""<section class="hero" aria-labelledby="hero-title">
<div class="hero-copy">
<p class="kick">Home-cooked · Satirje, Alibag</p>
<h1 id="hero-title">Come hungry.<span>Stay awhile.</span></h1>
<p>Home-style vegetarian meals, chicken and coastal seafood, served at a farm homestay among coconut palms.</p>
<div class="actions"><a class="btn" href="#food">See the menu</a><a class="btn btn-dark" href="#stays">Find a room</a></div>
</div>
<figure class="hero-plate">{img("f4", "Misal pav with farsan and pav from the Village 9 kitchen", "(max-width: 760px) 100vw, 50vw", eager=True)}<figcaption>Misal pav, from the Village 9 kitchen</figcaption></figure>
</section>
<div class="ticker" aria-hidden="true"><div class="ticker-in">{ticker} {ticker}</div></div>"""


def food():
    panels = []
    for kind, label, cats in menu():
        cols = []
        for n, (cat, ic, dishes) in enumerate(cats, 1):
            rows = "".join(f'<li><span class="no">{i:02}</span><span class="dish">{d}</span><span class="dots" aria-hidden="true"></span>{vmark(kind)}</li>' for i, d in enumerate(dishes, 1))
            cols.append(f'<div class="board-col"><h3><span>0{n}</span>{cat}</h3><ul>{rows}</ul></div>')
        panels.append((kind, f"{vmark(kind)} {label}", f'<div class="board">{"".join(cols)}</div>'))
    return f"""<section id="food" class="sec food" aria-labelledby="food-title">
<header class="food-head"><div><p class="kick">The menu board</p><h2 id="food-title">{dish_count()} dishes. One long table.</h2></div><p>{FOOD_TEXT}</p></header>
{tabs("board", panels, "board-tabs", "board-switch", "Menu type")}
<p class="board-note">{icon("info", 18)} {FOOD_NOTE}</p>
</section>
<section class="grill" aria-labelledby="grill-title">
<div class="grill-photo">{photo_link("f5", "Chicken barbecue on the grill in the garden", "food", "(max-width: 760px) 100vw, 50vw")}</div>
<div class="grill-copy"><p class="kick">{icon("flame", 18)} On request</p><h2 id="grill-title">Fire up the grill</h2><p>A barbecue in the garden can be arranged on request, and campfires are seasonal. Mention it in your enquiry and the hosts will confirm.</p><a class="btn btn-dark" href="#enquire">Request a barbecue</a></div>
</section>"""


def farm():
    produce = [("g097", "Mangoes"), ("g088", "Bananas"), ("g087", "Chillies"), ("g091", "Cabbage"), ("g103", "Cauliflower"), ("g090", "Pomegranate")]
    tiles = "".join(f'<li>{photo_link(k, f"{n} on the farm", "nature", "(max-width: 760px) 33vw, 16vw")}<span>{n}</span></li>' for k, n in produce)
    return f"""<section id="farm" class="sec farm" aria-labelledby="farm-title">
<div class="farm-head"><p class="kick">{icon("sprout", 18)} Farm to table</p><h2 id="farm-title">Grown next door</h2><p>{FARM_TEXT}</p></div>
<ul class="pantry">{tiles}</ul>
</section>"""


def stays():
    cards = []
    for n, s in enumerate(STAYS, 1):
        feats = "".join(f"<li>{f}</li>" for f in s["features"])
        cards.append(f"""<article class="recipe">
<div class="recipe-top"><span class="big">0{n}</span><div><p class="kick">{s["rooms"]} · {s["water"]}</p><h3>{s["name"]}</h3></div></div>
{photo_link(s["photo"], s["name"], s["id"], "(max-width: 760px) 92vw, 30vw", "recipe-photo")}
<p class="serves"><strong>Serves</strong> {s["best"]}</p>
<p>{s["text"]}</p>
<h4>What’s inside</h4><ul>{feats}</ul>
<div class="recipe-actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Book this stay</a><button class="txt" type="button" data-open-set="{s['id']}">{icon("images", 18)} Photos</button></div>
</article>""")
    return f"""<section id="stays" class="sec stays" aria-labelledby="stays-title">
<header class="food-head light"><div><p class="kick">After the meal</p><h2 id="stays-title">Three places to sleep it off</h2></div><p>Book a whole bungalow for the family or a cottage room for two. Every stay comes with garden seating and a pool to swim in.</p></header>
<div class="recipes">{"".join(cards)}</div>
</section>"""


def experiences():
    def lst(items):
        return "".join(f'<li>{icon(ic, 22)}<span>{name}{f" <small>{note}</small>" if note else ""}</span></li>' for ic, name, note in items)
    return f"""<section id="experiences" class="sec sides" aria-labelledby="sides-title">
<div><p class="kick">On the side</p><h2 id="sides-title">Also on the table</h2><p>Between meals there’s swimming, cricket, badminton and card games. Comforts are covered too.</p></div>
<div class="side-lists"><div><h3>To do</h3><ul>{lst(TO_DO)}</ul></div><div><h3>Comforts</h3><ul>{lst(COMFORTS)}</ul></div>
<div class="group-box" id="groups">{icon("users", 26)}<p><strong>Cooking for a crowd?</strong> {GROUP_TEXT}</p></div></div>
</section>"""


def gallery():
    items = []
    frame = 0
    for gid, label, keys in GALLERY:
        cells = []
        for i, k in enumerate(keys, 1):
            frame += 1
            cells.append(photo_link(k, f"{label} · photo {i}", gid, "(max-width: 760px) 33vw, 18vw", inner=f'<span class="fr">{frame:03}</span>'))
        items.append((gid, f"{label} <small>{len(keys)}</small>", f'<div class="sheet">{"".join(cells)}</div>'))
    return f"""<section id="gallery" class="sec gallery" aria-labelledby="gallery-title">
<header class="food-head"><div><p class="kick">Contact sheet</p><h2 id="gallery-title">{PHOTO_COUNT} frames of Village 9</h2></div><p>Pick a roll, then tap a frame to view it full screen.</p></header>
{tabs("roll", items, "roll-tabs", "roll-switch", "Photo albums")}
</section>"""


def faq_visit():
    qa = "".join(f'<div class="qa"><h3>{q}</h3><p>{a}</p></div>' for q, a in FAQ)
    steps = "".join(f'<li>{icon(ic, 24)}<div><strong>{t}</strong><p>{d}</p></div></li>' for ic, t, d in JOURNEY)
    return f"""<section id="faq" class="sec faq" aria-labelledby="faq-title">
<header class="food-head light"><div><p class="kick">Kitchen talk</p><h2 id="faq-title">Questions we get asked</h2></div></header>
<div class="qa-grid">{qa}</div>
</section>
<section id="visit" class="sec visit" aria-labelledby="visit-title">
<div><p class="kick">Find the table</p><h2 id="visit-title">Getting to Village 9</h2><ol class="route">{steps}</ol>{contact_list()}</div>
{map_embed()}
</section>"""


def enquire():
    return f"""<section id="enquire" class="sec enquire" aria-labelledby="enq-title">
<div><p class="kick">Reserve a seat</p><h2 id="enq-title">Pull up a chair</h2><p>Tell us your dates, how many are coming and what you’d like to eat. The hosts reply on WhatsApp between 10 am and 10 pm.</p></div>
{enquiry_form(title="Table for…", intro="Your dates, headcount and meal choice.", button="Send to the kitchen")}
</section>"""


def footer():
    return f'<footer class="ftr"><p class="brand"><span class="logo" aria-hidden="true">V9</span><span>Village 9 <small>Alibag</small></span></p><nav aria-label="Footer">{links()}</nav><p>Satirje, Alibag · <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></p></footer>'


def render():
    return f"{header()}<main id='main'>{hero()}{food()}{farm()}{stays()}{experiences()}{gallery()}{faq_visit()}{enquire()}</main>{footer()}{mobile_bar(enquire_label='Book')}"
