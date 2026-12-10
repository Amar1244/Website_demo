"""14 · Konkan Postcard — vintage travel: "Greetings from" letters, postcard stays, an order-slip menu, stamp amenities."""
from .common import (STAYS, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, AMENITY_LIST, GALLERY, PHOTO_COUNT,
                     WHATSAPP, ADDRESS, icon, img, src, photo_link, vmark, tabs, menu, faq_items, contact_list,
                     map_embed, enquiry_form, mobile_bar, nav_toggle, nav_links)

FONTS = "family=Alfa+Slab+One&family=Courier+Prime:wght@400;700&family=Caveat:wght@500;700"


def postmark(top, bottom, cls="postmark"):
    """A round postmark drawn in SVG, with the words set on a circle."""
    return f"""<svg class="{cls}" viewBox="0 0 120 120" aria-hidden="true"><defs><path id="pm-{cls}-t" d="M18,60 a42,42 0 1,1 84,0"/><path id="pm-{cls}-b" d="M14,60 a46,46 0 0,0 92,0"/></defs>
<circle cx="60" cy="60" r="56" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="60" cy="60" r="32" fill="none" stroke="currentColor" stroke-width="2"/>
<text><textPath href="#pm-{cls}-t" startOffset="50%" text-anchor="middle">{top}</textPath></text><text><textPath href="#pm-{cls}-b" startOffset="50%" text-anchor="middle">{bottom}</textPath></text>
<text x="60" y="67" text-anchor="middle" class="pm-mid">V9</text></svg>"""


def header():
    return f"""<header class="hdr">
<a class="brand" href="#main">{postmark("SATIRJE", "ALIBAG", "pm-logo")}<span>Village 9<small>Alibag · Konkan coast</small></span></a>
<nav id="site-nav" class="nav" aria-label="Main">{nav_links()}<a class="nav-cta" href="#enquire">{icon("mail", 18)} Write to us</a></nav>
{nav_toggle()}
</header>"""


def hero():
    polaroids = [("f2", "Aatithya among the trees", "p1"), ("g059", "Poolside at dusk", "p2"), ("f3", "Deluxe Rooms", "p3")]
    pics = "".join(f'<figure class="pola {c}">{photo_link(k, cap, "views", "(max-width: 760px) 40vw, 18vw")}<figcaption>{cap}</figcaption></figure>' for k, cap, c in polaroids)
    return f"""<section class="hero" aria-labelledby="hero-title">
<div class="card-front">
<p class="greet">Greetings from</p>
<h1 id="hero-title" class="big" style="background-image:url('{src("f3")}')"><span>Village</span> <span class="nine">9</span></h1>
<p class="where">Alibag · Konkan coast · Maharashtra</p>
<p class="wish">Wish you were here!</p>
</div>
<div class="hero-side">
<p class="lede">A farm homestay in Satirje with three stays, pools, home cooking and a big green ground, 15–20 minutes from Mandwa Jetty.</p>
<div class="actions"><a class="btn" href="#stays">See the three stays {icon("arrow-right", 18)}</a><a class="btn btn-line" href="#food">Read the menu</a></div>
<div class="polas">{pics}</div>
</div>
</section>"""


def route():
    stops = [("Mumbai", "Where the trip starts"), *[(t, d) for _, t, d in JOURNEY]]
    icons = ["map-pin", *[ic for ic, _, _ in JOURNEY]]
    items = "".join(f'<li><span class="stop">{icon(ic, 22)}</span><strong>{t}</strong><small>{d}</small></li>' for ic, (t, d) in zip(icons, stops))
    return f"""<section class="route" aria-labelledby="route-title">
<h2 id="route-title" class="ticket-label">{icon("ship", 20)} The way here</h2>
<ol class="route-line">{items}</ol>
</section>"""


def stays():
    cards = []
    for n, s in enumerate(STAYS):
        feats = "".join(f"<li>{f}</li>" for f in s["features"])
        cards.append(f"""<article class="pcard pc{n}" aria-labelledby="st-{s['id']}">
<div class="pc-front">{photo_link(s["photo"], s["name"], s["id"], "(max-width: 760px) 92vw, 44vw")}<p class="pc-caption">{s["short"]}, Village 9</p></div>
<div class="pc-back">
<div class="pc-msg"><p class="pc-no">Card {n + 1} of 3</p><h3 id="st-{s['id']}">{s["name"]}</h3><p>{s["text"]}</p><ul class="ticks">{feats}</ul>
<div class="actions"><a class="btn" href="#enquire" data-stay="{s['name']}">Ask for dates</a><button class="btn btn-line" type="button" data-open-set="{s['id']}">{icon("images", 18)} Photos</button></div></div>
<div class="pc-addr"><div class="stamp"><strong>{s["rooms"].split()[0]}</strong><span>{" ".join(s["rooms"].split()[1:])}</span></div>
<dl><dt>Water</dt><dd>{s["water"]}</dd><dt>Best for</dt><dd>{s["best"]}</dd></dl></div>
</div>
</article>""")
    return f"""<section id="stays" class="sec stays" aria-labelledby="stays-title">
<header class="sec-head"><p class="kicker">Three postcards</p><h2 id="stays-title">Pick a place to stay</h2></header>
{"".join(cards)}
</section>"""


def food():
    panels = []
    for kind, label, cats in menu():
        blocks = "".join(f'<div class="slip-cat"><h3>{icon(ic, 22)} {cat}</h3><ul>{"".join(f"<li>{d}</li>" for d in dishes)}</ul></div>' for cat, ic, dishes in cats)
        count = sum(len(d) for _, _, d in cats)
        panels.append((kind, f'{vmark(kind)}<span>{label}</span><small>{count}</small>', f'<div class="slip-body">{blocks}</div>'))
    return f"""<section id="food" class="sec food" aria-labelledby="food-title">
<header class="sec-head"><p class="kicker">From the farm kitchen</p><h2 id="food-title">Today’s order slip</h2><p>{FOOD_TEXT}</p></header>
<div class="food-wrap">
<div class="slip">
<div class="slip-top"><p>Village 9 Kitchen</p><p>Satirje · Alibag</p></div>
{tabs("menu", panels, "slip-tabs", "stubs", "Vegetarian or non-vegetarian menu")}
<p class="slip-foot">{FOOD_NOTE}</p>
</div>
<div class="food-side">
<figure class="pola tilt-l">{photo_link("f4", "Misal pav for breakfast", "food", "(max-width: 760px) 80vw, 26vw")}<figcaption>Misal pav for breakfast</figcaption></figure>
<figure class="pola tilt-r">{photo_link("f5", "Barbecue at Village 9", "food", "(max-width: 760px) 80vw, 26vw")}<figcaption>Barbecue on request</figcaption></figure>
<p class="note">Tell the hosts what you’d like when you send your dates, and mention a barbecue if you want one.</p>
</div>
</div>
</section>"""


def amenities():
    stamps = "".join(f'<li class="st{n % 4}"><span class="st-in">{icon(ic, 34)}<strong>{name}</strong>{f"<small>{note}</small>" if note else "<small>&nbsp;</small>"}</span></li>' for n, (ic, name, note) in enumerate(AMENITY_LIST))
    return f"""<section id="experiences" class="sec amen" aria-labelledby="amen-title">
<header class="sec-head"><p class="kicker">The stamp collection</p><h2 id="amen-title">What you’ll find at the farm</h2></header>
<ul class="stamps">{stamps}</ul>
</section>"""


def farm_groups():
    produce = [("g097", "raw mangoes"), ("g088", "bananas"), ("g103", "cauliflower"), ("g090", "pomegranate")]
    pins = "".join(f'<figure class="pola mini m{n}">{photo_link(k, f"{name.capitalize()} on the farm", "nature", "(max-width: 760px) 40vw, 14vw")}<figcaption>{name}</figcaption></figure>' for n, (k, name) in enumerate(produce))
    return f"""<section id="farm" class="sec farm" aria-labelledby="farm-title">
<div class="scrap">
<figure class="taped">{photo_link("g092", "The farm at Village 9", "nature", "(max-width: 760px) 92vw, 40vw")}</figure>
<div class="farm-copy"><p class="kicker">Pressed from the garden</p><h2 id="farm-title">A working farm</h2><p>{FARM_TEXT}</p></div>
<div class="pins">{pins}</div>
</div>
<div class="telegram" id="groups">
<p class="tg-head"><span>Telegram</span><span>{icon("users", 20)} Groups &amp; gatherings</span></p>
<h3>Coming as a big group?</h3>
<p class="tg-body">{GROUP_TEXT}</p>
<a class="btn" href="#enquire">Plan a group stay</a>
</div>
</section>"""


def gallery():
    items = []
    for gid, label, keys in GALLERY:
        shown = "".join(f'<figure class="pola g{i % 4}">{photo_link(k, f"{label} · photo {i}", gid, "(max-width: 760px) 44vw, 20vw")}<figcaption>No. {i}</figcaption></figure>' for i, k in enumerate(keys[:8], 1))
        rest = "".join(f'<a href="{src(k)}" data-photo data-set="{gid}" data-caption="{label} · photo {i}" tabindex="-1">{label} photo {i}</a>' for i, k in enumerate(keys[8:], 9))
        more = f'<button class="btn" type="button" data-open-set="{gid}">{icon("images", 18)} See all {len(keys)} photos</button>' if len(keys) > 8 else ""
        items.append((gid, f"{label} <small>{len(keys)}</small>", f'<div class="board">{shown}</div><div hidden>{rest}</div><div class="board-more">{more}</div>'))
    return f"""<section id="gallery" class="sec gallery" aria-labelledby="gallery-title">
<header class="sec-head"><p class="kicker">{PHOTO_COUNT} snapshots</p><h2 id="gallery-title">The photo album</h2></header>
{tabs("alb", items, "albums", "labels", "Photo albums")}
</section>"""


def faq():
    return f"""<section id="faq" class="sec faq" aria-labelledby="faq-title">
<header class="sec-head"><p class="kicker">Questions from guests</p><h2 id="faq-title">Before you pack</h2></header>
<div class="notes">{faq_items("note-q", "chevron-down")}</div>
</section>"""


def visit():
    return f"""<section id="visit" class="sec visit" aria-labelledby="visit-title">
<header class="sec-head"><p class="kicker">Find us</p><h2 id="visit-title">Address &amp; directions</h2></header>
<div class="visit-grid">
<div class="map-frame">{map_embed()}</div>
<div class="addr-card"><p class="addr-to">To</p><p class="addr-big">Village 9<br>{ADDRESS.replace(", ", "<br>", 1)}</p>{contact_list()}</div>
</div>
</section>"""


def enquire():
    return f"""<section id="enquire" class="sec enquire" aria-labelledby="enq-title">
<div class="bigcard">
<div class="bc-left"><p class="kicker">Write to us</p><h2 id="enq-title">Send the hosts a postcard</h2>
{enquiry_form(title="Your dates", intro="It goes by WhatsApp, not by post. The hosts reply between 10 am and 10 pm.", button="Post it on WhatsApp")}</div>
<div class="bc-right" aria-hidden="true"><div class="stamp big-stamp"><strong>V9</strong><span>Alibag</span></div>{postmark("MANDWA", "SATIRJE", "pm-big")}
<p class="lines">The hosts<br>Village 9<br>Satirje, Alibag</p></div>
</div>
</section>"""


def footer():
    return f'<footer class="ftr"><p class="brand">{postmark("SATIRJE", "ALIBAG", "pm-foot")}<span>Village 9<small>Alibag</small></span></p><nav aria-label="Footer">{nav_links()}</nav><p>Satirje, Alibag · <a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></p></footer>'


def render():
    return (f"{header()}<main id='main'>{hero()}{route()}{stays()}{food()}{amenities()}{farm_groups()}{gallery()}{faq()}{visit()}{enquire()}</main>"
            f"{footer()}{mobile_bar(enquire_label='Write')}")
