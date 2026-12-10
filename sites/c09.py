"""09 · The Alibag Journal — editorial newspaper: masthead, front page, columns, classifieds."""
from .common import (STAYS, FAQ, FOOD_TEXT, FOOD_NOTE, FARM_TEXT, GROUP_TEXT, JOURNEY, AMENITY_LIST, GALLERY, PHOTO_COUNT,
                     HOURS, WHATSAPP, icon, img, photo_link, vmark, tabs, menu, dish_count, contact_list, map_embed,
                     enquiry_form, mobile_bar, nav_toggle)

FONTS = "family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;0,6..72,800;1,6..72,400;1,6..72,600&family=IBM+Plex+Mono:wght@400;500;600"
SECTIONS = [("stays", "Stays"), ("food", "Kitchen"), ("experiences", "Leisure"), ("gallery", "Photo essay"), ("faq", "Letters"), ("visit", "Directions")]


def links():
    return "".join(f'<a href="#{i}">{t}</a>' for i, t in SECTIONS)


def header():
    return f"""<header class="hdr">
<div class="ribbon"><span>Vol. 9</span><span>Satirje · Alibag · Maharashtra</span><span>Calls &amp; WhatsApp {HOURS}</span></div>
<a class="masthead" href="#main"><span class="mh-the">The</span> Alibag Journal<small>Dispatches from Village 9, a farm homestay</small></a>
<div class="navrow">{nav_toggle("Sections")}<nav id="site-nav" class="nav" aria-label="Sections">{links()}<a class="nav-cta" href="#enquire">Reserve</a></nav></div>
</header>"""


def front():
    index = "".join(f'<li><a href="#{i}"><span>{t}</span><i aria-hidden="true"></i><b>{n:02}</b></a></li>' for n, (i, t) in enumerate(SECTIONS + [("enquire", "Reservations")], 2))
    return f"""<section class="front" aria-labelledby="lead-title">
<aside class="col-index" aria-label="In this issue"><h2 class="label">In this issue</h2><ol>{index}</ol>
<div class="glance"><h2 class="label">At a glance</h2><dl><div><dt>Stays</dt><dd>3</dd></div><div><dt>Private pool</dt><dd>Aarambh</dd></div><div><dt>From Mandwa</dt><dd>15–20 min</dd></div><div><dt>Kitchen</dt><dd>Veg &amp; non-veg</dd></div></dl></div></aside>
<article class="lead">
<p class="kicker">Cover story</p>
<h1 id="lead-title">Postcards from Village 9.</h1>
<p class="deck">A look inside the bungalows, cottage rooms and kitchen of a farm homestay among coconut palms, a short ferry ride from Mumbai.</p>
<figure>{photo_link("f2", "Aatithya Bungalow among the trees", "aatithya", "(max-width: 760px) 100vw, 48vw")}<figcaption>Aatithya Bungalow, a three-bedroom stay among the trees. <span>Photo: Village 9</span></figcaption></figure>
<p class="byline">From the hosts · Satirje, Alibag</p>
<div class="cols2"><p class="dropcap">Village 9 is a working farm. {FARM_TEXT.split('. ', 1)[1]}</p><p>Book a whole bungalow for the family or a cottage room for two. Every stay comes with garden seating and a pool to swim in, and meals are cooked in the Village 9 kitchen. <a href="#stays">Continued in Stays →</a></p></div>
</article>
<aside class="col-side" aria-label="More stories">
<article class="brief">{photo_link("f1", "Aarambh Bungalow", "aarambh", "(max-width: 760px) 100vw, 22vw")}<p class="kicker">Stays</p><h2>A pool of your own</h2><p>Aarambh, the five-bedroom bungalow, has a private pool and garden.</p><a href="#stays">Read more</a></article>
<article class="brief">{photo_link("f4", "Misal pav from the Village 9 kitchen", "food", "(max-width: 760px) 100vw, 22vw")}<p class="kicker">Kitchen</p><h2>Come hungry</h2><p>Pohe and misal pav for breakfast, coastal seafood for dinner.</p><a href="#food">See the menu</a></article>
</aside>
</section>"""


def stays():
    arts = []
    for s in STAYS:
        arts.append(f"""<article class="listing">
<p class="kicker">{s["rooms"]} · {s["water"]}</p>
<h3>{s["name"]}</h3>
<figure>{photo_link(s["photo"], s["name"], s["id"], "(max-width: 760px) 100vw, 30vw")}<figcaption>{s["name"]}. <button type="button" data-open-set="{s['id']}">View all photos →</button></figcaption></figure>
<p class="dropcap">{s["text"]}</p>
<table><tbody>{"".join(f"<tr><th scope='row'>{k}</th><td>{v}</td></tr>" for k, v in (("Rooms", s["rooms"]), ("Swimming", s["water"]), ("Best for", s["best"])))}</tbody></table>
<a class="btn" href="#enquire" data-stay="{s['name']}">Reserve {s["short"]}</a>
</article>""")
    return f"""<section id="stays" class="sec" aria-labelledby="stays-title">
<header class="sec-head"><p class="label">Section B</p><h2 id="stays-title">The stays</h2><p>Three places to stay, reviewed by the people who run them.</p></header>
<div class="listings">{"".join(arts)}</div>
</section>"""


def food():
    cols = []
    for kind, label, cats in menu():
        blocks = "".join(f'<div class="entry"><h4>{icon(ic, 18)} {cat}</h4><p>{" <span>·</span> ".join(dishes)}</p></div>' for cat, ic, dishes in cats)
        cols.append(f'<div class="menu-col"><h3>{vmark(kind)} {label}</h3>{blocks}</div>')
    return f"""<section id="food" class="sec food" aria-labelledby="food-title">
<header class="sec-head"><p class="label">Section C · Kitchen notes</p><h2 id="food-title">What’s on the table</h2><p>{dish_count()} home-cooked dishes, vegetarian and non-vegetarian.</p></header>
<div class="food-grid">
<div class="food-story"><blockquote>“Start the morning with pohe or misal pav.”</blockquote><p class="dropcap">{FOOD_TEXT}</p><p>{FOOD_NOTE}</p>
<figure>{photo_link("f5", "Chicken barbecue on the grill in the garden", "food", "(max-width: 760px) 100vw, 28vw")}<figcaption>Barbecue in the garden, available on request.</figcaption></figure></div>
<div class="menu-cols">{"".join(cols)}</div>
</div>
</section>"""


def classifieds():
    ads = "".join(f'<li>{icon(ic, 24)}<h3>{name}</h3><p>{note or "Available at Village 9"}</p></li>' for ic, name, note in AMENITY_LIST)
    return f"""<section id="experiences" class="sec classifieds" aria-labelledby="cl-title">
<header class="sec-head"><p class="label">Section D</p><h2 id="cl-title">Classifieds</h2><p>Everything on offer at the farm, in brief.</p></header>
<ul class="ads">{ads}</ul>
<div class="notice" id="groups"><p class="label">{icon("users", 18)} Notice to families and groups</p><p>{GROUP_TEXT}</p><a href="#enquire">Make a group enquiry →</a></div>
</section>"""


def farm():
    return f"""<section id="farm" class="sec farm" aria-labelledby="farm-title">
<figure>{photo_link("g094", "Green fields beside Village 9", "nature", "(max-width: 760px) 100vw, 50vw")}<figcaption>Fields beside the farm in the monsoon.</figcaption></figure>
<div><p class="label">Feature · The farm</p><h2 id="farm-title">Under Kanakeshwar</h2><p class="dropcap">{FARM_TEXT}</p><blockquote>“Green in the monsoon and gold in summer.”</blockquote></div>
</section>"""


def gallery():
    items = []
    for gid, label, keys in GALLERY:
        first, rest = keys[0], keys[1:]
        figs = "".join(f'<figure>{photo_link(k, f"{label} · fig. {i}", gid, "(max-width: 760px) 50vw, 20vw")}<figcaption>Fig. {i}</figcaption></figure>' for i, k in enumerate(rest, 2))
        lead = f'<figure class="essay-lead">{photo_link(first, f"{label} · fig. 1", gid, "(max-width: 760px) 100vw, 40vw")}<figcaption><b>Fig. 1</b> {label}. {len(keys)} photographs.</figcaption></figure>'
        items.append((gid, label, f'<div class="essay">{lead}<div class="essay-grid">{figs}</div></div>'))
    return f"""<section id="gallery" class="sec" aria-labelledby="gallery-title">
<header class="sec-head"><p class="label">Section E</p><h2 id="gallery-title">Photo essay</h2><p>{PHOTO_COUNT} photographs from around Village 9. Tap any to enlarge.</p></header>
{tabs("essay", items, "essay-tabs", "essay-switch", "Photo essay chapters")}
</section>"""


def letters_visit():
    letters = "".join(f'<div class="letter"><h3>{q}</h3><p><b>The hosts reply:</b> {a}</p></div>' for q, a in FAQ)
    steps = "".join(f'<li><b>{n}.</b> <strong>{t}.</strong> {d}</li>' for n, (_, t, d) in enumerate(JOURNEY, 1))
    return f"""<section id="faq" class="sec" aria-labelledby="faq-title">
<header class="sec-head"><p class="label">Section F</p><h2 id="faq-title">Letters to the hosts</h2></header>
<div class="letters">{letters}</div>
</section>
<section id="visit" class="sec visit" aria-labelledby="visit-title">
<div><p class="label">Section G</p><h2 id="visit-title">Directions</h2><ol class="steps">{steps}</ol>{contact_list()}</div>
<figure>{map_embed()}<figcaption>Village 9, near the Panchayat School, Satirje.</figcaption></figure>
</section>"""


def enquire():
    return f"""<section id="enquire" class="sec enquire" aria-labelledby="enq-title">
<div class="slip"><p class="cut" aria-hidden="true">✂ - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -</p>
<div class="slip-in"><div><p class="label">Reservations</p><h2 id="enq-title">Reservation slip</h2><p>Fill in your dates and party size. We’ll turn the slip into a WhatsApp message for the hosts, who reply between 10 am and 10 pm.</p></div>
{enquiry_form(title="Your details", intro="All fields required except meals.", button="Send slip on WhatsApp")}</div></div>
</section>"""


def footer():
    return f'<footer class="ftr"><p class="masthead small"><span class="mh-the">The</span> Alibag Journal</p><nav aria-label="Footer">{links()}</nav><p class="ribbon"><span>Published by Village 9 · Satirje, Alibag</span><a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp the hosts</a></p></footer>'


def render():
    return f"{header()}<main id='main'>{front()}{stays()}{food()}{classifieds()}{farm()}{gallery()}{letters_visit()}{enquire()}</main>{footer()}{mobile_bar(enquire_label='Reserve')}"
