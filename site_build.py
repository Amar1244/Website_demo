"""Production site for Village 9 Alibag, built on concept 01 (Coconut Grove).

Writes dist/index.html. Styles and behaviour live in dist/assets/site.css and
dist/assets/app.js; optimised photos in dist/img (see optimize_images.py).
"""
from html import escape
from pathlib import Path
import json

from property import AMENITIES, MENUS

root = Path(__file__).parent
dist = root / "dist"
SITE_URL = "https://village9alibag.com"
WHATSAPP = "919833005300"
PHONES = [("+919833005300", "+91 98330 05300"), ("+919659696967", "+91 96596 96967")]
EMAIL = "village9alibag@gmail.com"
MAPS = "https://www.google.com/maps/search/?api=1&query=Village+9+Alibag+Satirje"
MAP_EMBED = "https://www.google.com/maps?q=Village+9+Alibag+Satirje&output=embed"

ICONS = json.loads((root / "icons.json").read_text())
MANIFEST = json.loads((dist / "img" / "manifest.json").read_text())
GALLERY = json.loads((root / "gallery.json").read_text())
used_icons = set()


def icon(name, size=20, cls="icon"):
    used_icons.add(name)
    return f'<svg class="{cls}" width="{size}" height="{size}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


def sprite():
    symbols = "".join(
        f'<symbol id="i-{name}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</symbol>'
        for name in sorted(used_icons))
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{symbols}</svg>'


def key(filename):
    """gallery-014.jpg -> g014, 3.jpg -> f3"""
    stem = Path(filename).stem
    return stem.replace("gallery-", "g") if stem.startswith("gallery-") else f"f{stem}"


def img(name, alt, sizes="100vw", lazy=True, cls=""):
    info = MANIFEST[name]
    widths = info["widths"]
    largest = widths[-1]
    srcset = ", ".join(f"img/{name}-{w}.webp {w}w" for w in widths)
    height = round(largest * info["ratio"])
    loading = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    cls_attr = f' class="{cls}"' if cls else ""
    return (f'<img{cls_attr} src="img/{name}-{largest}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{largest}" height="{height}" alt="{escape(alt, quote=True)}" {loading} decoding="async">')


def heading(eyebrow, title, intro="", align=""):
    intro_html = f'<p class="lead">{intro}</p>' if intro else ""
    return f'<header class="section-head {align}" data-reveal><p class="eyebrow">{eyebrow}</p><h2>{title}</h2>{intro_html}</header>'


# ---------------------------------------------------------------- content
STAYS = [
    {
        "name": "Aarambh Bungalow", "group": "Aarambh Bungalow", "image": "g015",
        "badge": "Private pool",
        "facts": [("bed-double", "5 bedrooms"), ("waves", "Private pool"), ("trees", "Private garden")],
        "text": "The largest stay, with its own pool, a garden and poolside seating. Best for big families and groups who want the place to themselves.",
    },
    {
        "name": "Aatithya Bungalow", "group": "Aatithya Bungalow", "image": "f2",
        "badge": "Shared pool",
        "facts": [("bed-double", "3 bedrooms"), ("waves", "Shared swimming tank"), ("sun", "Open-air seating")],
        "text": "A bright three-bedroom bungalow among the trees, with open-air seating for slow mornings and long conversations.",
    },
    {
        "name": "Deluxe Rooms", "group": "Deluxe Rooms", "image": "g043",
        "badge": "Shared pool",
        "facts": [("bed-double", "4 rooms, 2 cottages"), ("waves", "Shared swimming tank"), ("trees", "Coconut garden")],
        "text": "Attached rooms in two cottages, with open-air seating in the coconut garden. Good for couples and smaller families.",
    },
]

HERO = [("f3", "Swimming tank beside the cottages, framed by coconut palms"),
        ("g014", "Aarambh's private pool with Kanakeshwar Mountain behind"),
        ("g021", "Aarambh Bungalow lit up in the evening"),
        ("g082", "Green paddy fields next to Village 9")]

FACTS = [("house", "3 stays", "Bungalows & cottages"), ("waves", "Private pool", "At Aarambh"),
         ("cooking-pot", "Home cooking", "Veg & non-veg"), ("ship", "15–20 min", "From Mandwa Jetty")]

DO = [a for a in AMENITIES if a[1] in ("Private swimming pool", "Shared swimming tank", "Cricket ground and playground",
                                         "Badminton", "Barbecue", "Campfire", "Party speaker", "Card games")]
COMFORT = [a for a in AMENITIES if a not in DO]
AMENITY_ICON = {"Private swimming pool": "waves", "Shared swimming tank": "waves", "Air-conditioned bedrooms": "snowflake",
                "Cricket ground and playground": "trophy", "Badminton": "trophy", "Party speaker": "speaker",
                "Card games": "spade", "Barbecue": "flame", "Hot water": "droplets", "Campfire": "flame",
                "Electricity backup": "zap", "Rickshaw on call": "car-taxi-front"}

FAQ = [
    ("Which stay has a private pool?", "Aarambh Bungalow has a private pool and garden. Aatithya Bungalow and the Deluxe Rooms share a swimming tank."),
    ("How do we get to Village 9?", "Take the ferry from Mumbai to Mandwa Jetty. The farm is about 15–20 minutes from the jetty by road, near the Panchayat School in Satirje, and about five minutes from Chondhi market. A rickshaw is available on call."),
    ("Can we arrange a barbecue or campfire?", "A barbecue is available on request, so mention it in your enquiry. Campfires are seasonal."),
    ("How do meals work?", "Meals are home-cooked, with vegetarian and non-vegetarian menus, including coastal seafood. Share your dates, headcount and preferences, and the hosts will confirm breakfast, lunch and dinner."),
    ("Is there hot water and power backup?", "Hot water is available on request. Electricity backup covers a limited period during power cuts. All bedrooms are air-conditioned."),
    ("Can we host a family gathering or event?", "Yes. Ask about the dining hall and group meals. Booking Aarambh with Aatithya or the Deluxe Rooms gives larger groups more room."),
    ("When can we call the hosts?", "Calls and WhatsApp messages are answered between 10 am and 10 pm."),
]

NAV = [("stays", "Stays"), ("food", "Food"), ("experiences", "Experiences"), ("gallery", "Gallery"), ("visit", "Getting here")]


# ---------------------------------------------------------------- sections
def header():
    links = "".join(f'<a href="#{i}">{label}</a>' for i, label in NAV)
    return f"""<header class="site-header" data-header>
<div class="bar">
  <a class="brand" href="#top" aria-label="Village 9 Alibag, home"><img src="img/logo-mark.png" width="34" height="34" alt=""><span>Village 9<small>Alibag</small></span></a>
  <nav class="nav" aria-label="Main">{links}</nav>
  <a class="btn btn-primary nav-cta" href="#enquire">Check availability</a>
  <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" data-menu-toggle>
    <span class="sr-only">Open menu</span>{icon("menu", 22, "icon i-open")}{icon("x", 22, "icon i-close")}
  </button>
</div>
<nav class="mobile-nav" id="mobile-nav" aria-label="Mobile" data-mobile-nav hidden>{links}<a class="btn btn-primary" href="#enquire">Check availability</a></nav>
</header>"""


def hero():
    slides = "".join(
        f'<div class="slide{" is-active" if i == 0 else ""}">{img(name, alt, "(min-width: 900px) 55vw, 100vw", lazy=i > 0)}</div>'
        for i, (name, alt) in enumerate(HERO))
    dots = "".join(f'<button type="button" aria-label="Show photo {i + 1} of {len(HERO)}"{" aria-current=\"true\"" if i == 0 else ""}></button>' for i in range(len(HERO)))
    facts = "".join(f'<li>{icon(ic, 20)}<span><strong>{a}</strong>{b}</span></li>' for ic, a, b in FACTS)
    return f"""<section class="hero" id="top" aria-labelledby="hero-title">
<div class="hero-inner">
  <div class="hero-copy">
    <p class="eyebrow">Farm homestay · Satirje, Alibag</p>
    <h1 id="hero-title">Make time for the <em>green.</em></h1>
    <p class="lead">Private-pool bungalows and cottage rooms in a coconut grove, with home-cooked Konkan food and Kanakeshwar Mountain on the horizon.</p>
    <div class="actions">
      <a class="btn btn-light btn-lg" href="#stays">Explore stays {icon("arrow-right", 18)}</a>
      <a class="btn btn-ghost-light btn-lg" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{icon("message-circle", 18)} WhatsApp us</a>
    </div>
  </div>
  <div class="hero-media" data-slideshow>
    <div class="slides">{slides}</div>
    <div class="dots" role="group" aria-label="Hero photos">{dots}</div>
  </div>
</div>
<ul class="hero-facts" aria-label="At a glance">{facts}</ul>
</section>"""


def stays():
    cards = []
    for i, stay in enumerate(STAYS):
        count = next(len(g["files"]) for g in GALLERY if g["label"] == stay["group"])
        facts = "".join(f"<li>{icon(ic, 18)}{label}</li>" for ic, label in stay["facts"])
        cards.append(f"""<article class="stay" data-reveal style="--i:{i}">
<button class="stay-media" type="button" data-open-group="{escape(stay['group'])}" aria-label="View {count} photos of {stay['name']}">
  {img(stay['image'], stay['name'], "(min-width: 900px) 33vw, 100vw")}
  <span class="badge">{icon("waves", 14)}{stay['badge']}</span>
  <span class="photo-count">{icon("images", 16)}{count} photos</span>
</button>
<div class="stay-body">
  <h3>{stay['name']}</h3>
  <ul class="facts">{facts}</ul>
  <p>{stay['text']}</p>
  <div class="stay-actions">
    <a class="btn btn-primary" href="#enquire" data-stay="{stay['name']}">Check availability</a>
    <button class="link-btn" type="button" data-open-group="{escape(stay['group'])}">View photos {icon("arrow-right", 16)}</button>
  </div>
</div>
</article>""")
    compare = "".join(f"<tr><th scope=\"row\">{s['name']}</th><td>{s['facts'][0][1]}</td><td>{s['facts'][1][1]}</td><td>{s['facts'][2][1]}</td></tr>" for s in STAYS)
    return f"""<section class="section" id="stays" aria-labelledby="stays-title">
<div class="wrap">
  {heading("Where you’ll stay", '<span id="stays-title">Three ways to stay on the farm</span>', "Book a whole bungalow for the family or a cottage room for two. Every stay comes with garden seating and a pool to swim in.")}
  <div class="stays">{"".join(cards)}</div>
  <details class="compare" data-reveal><summary>Compare the stays side by side {icon("chevron-down", 18)}</summary>
    <div class="table-wrap"><table><thead><tr><th scope="col">Stay</th><th scope="col">Rooms</th><th scope="col">Swimming</th><th scope="col">Outdoors</th></tr></thead><tbody>{compare}</tbody></table></div>
  </details>
</div>
</section>"""


def food():
    category_icon = {"Breakfast and snacks": "sun", "Mains": "cooking-pot", "Sweets and drinks": "droplets",
                     "Eggs and starters": "utensils", "Seafood": "fish", "Thalis": "utensils"}
    tabs, panels = [], []
    for i, (name, groups) in enumerate(MENUS.items()):
        ident = "menu-" + name.lower().replace(" ", "-").replace("-", "")
        tabs.append(f'<button type="button" role="tab" id="tab-{ident}" aria-controls="{ident}" aria-selected="{str(i == 0).lower()}" tabindex="{0 if i == 0 else -1}">{icon("leaf" if i == 0 else "fish", 18)}{name}</button>')
        blocks = "".join(
            f'<div class="menu-group"><h4>{icon(category_icon[cat], 16)}{cat}</h4><ul class="chips">{"".join(f"<li>{escape(d)}</li>" for d in dishes)}</ul></div>'
            for cat, dishes in groups.items())
        panels.append(f'<div class="menu-panel" role="tabpanel" id="{ident}" aria-labelledby="tab-{ident}"{"" if i == 0 else " hidden"}>{blocks}</div>')
    return f"""<section class="section section-tint" id="food" aria-labelledby="food-title">
<div class="wrap food">
  <div class="food-intro">
    {heading("Home cooking", '<span id="food-title">Konkan food, cooked on the farm</span>', "Start the morning with pohe or misal pav. For lunch and dinner there are home-style curries, chicken and fresh coastal seafood, with vegetables grown on the farm.")}
    <div class="food-photos" data-reveal>
      <figure>{img("f4", "Misal pav with farsan and pav from the Village 9 kitchen", "(min-width: 900px) 22vw, 50vw")}</figure>
      <figure>{img("f5", "Chicken barbecue on the grill in the garden", "(min-width: 900px) 22vw, 50vw")}</figure>
    </div>
  </div>
  <div class="menu" data-reveal>
    <div class="menu-head"><h3>The menu</h3><p>Ask the hosts which dishes are available on your dates.</p></div>
    <div class="tabs" role="tablist" aria-label="Menu type" data-tabs>{"".join(tabs)}</div>
    {"".join(panels)}
    <a class="btn btn-primary" href="#enquire" data-meals>{icon("utensils", 18)} Ask about meals</a>
  </div>
</div>
</section>"""


def experiences():
    def items(rows):
        return "".join(
            f'<li data-reveal style="--i:{i}"><span class="tile-icon">{icon(AMENITY_ICON[n], 20)}</span><span><strong>{n}</strong>{f"<small>{note}</small>" if note else ""}</span></li>'
            for i, (_, n, note) in enumerate(rows))
    return f"""<section class="section" id="experiences" aria-labelledby="exp-title">
<div class="wrap experiences">
  <figure class="exp-photo" data-reveal>{img("g059", "The swimming tank lit up at night under the coconut palms", "(min-width: 900px) 40vw, 100vw")}<figcaption>Evenings at the swimming tank</figcaption></figure>
  <div>
    {heading("On the farm", '<span id="exp-title">Pool days and campfire evenings</span>')}
    <h3 class="list-title">Things to do</h3>
    <ul class="amenities">{items(DO)}</ul>
    <h3 class="list-title">Comforts</h3>
    <ul class="amenities">{items(COMFORT)}</ul>
  </div>
</div>
</section>"""


def farm():
    tiles = [("g082", "Paddy fields with the hills behind"), ("g097", "Raw mangoes from the farm"),
             ("g064", "A cottage among coconut palms"), ("g101", "Hibiscus in the garden")]
    mosaic = "".join(f'<figure data-reveal style="--i:{i}">{img(n, a, "(min-width: 900px) 25vw, 50vw")}</figure>' for i, (n, a) in enumerate(tiles))
    return f"""<section class="section section-dark" id="farm" aria-labelledby="farm-title">
<div class="wrap farm">
  <div class="farm-copy" data-reveal>
    <p class="eyebrow">Around the farm</p>
    <h2 id="farm-title">Coconut gardens, paddy fields and Kanakeshwar views</h2>
    <p>Village 9 is a working farm. Vegetables grow beside the cottages, the fields turn green in the monsoon and gold in summer, and Kanakeshwar Mountain rises behind them.</p>
    <button class="btn btn-light" type="button" data-open-group="Nature and plants">{icon("sprout", 18)} See the farm photos</button>
  </div>
  <div class="mosaic">{mosaic}</div>
</div>
</section>"""


def gallery():
    filters = ['<button type="button" aria-pressed="true" data-filter="all">All</button>'] + [
        f'<button type="button" aria-pressed="false" data-filter="{escape(g["label"])}">{escape(g["label"].replace(" at Village 9", "").replace("Grounds and surroundings", "Grounds").replace("Nature and plants", "Nature"))}</button>'
        for g in GALLERY]
    items = []
    for group in GALLERY:
        for i, f in enumerate(group["files"], 1):
            name = key(f)
            caption = f'{group["label"]} · {i} of {len(group["files"])}'
            items.append(
                f'<li data-group="{escape(group["label"])}"><a href="img/{name}-{MANIFEST[name]["widths"][-1]}.webp" data-full data-caption="{escape(caption)}">'
                f'{img(name, f"{group["label"]}, photo {i}", "(min-width: 1100px) 25vw, (min-width: 640px) 33vw, 50vw")}</a></li>')
    return f"""<section class="section section-tint" id="gallery" aria-labelledby="gallery-title">
<div class="wrap">
  {heading("Gallery", '<span id="gallery-title">Take a look around</span>', f"{len(items)} photos of the bungalows, rooms, grounds and the farm.")}
  <div class="filters" role="group" aria-label="Filter photos" data-gallery-filters>{"".join(filters)}</div>
  <ul class="gallery" data-gallery>{"".join(items)}</ul>
  <div class="gallery-more"><button class="btn btn-secondary" type="button" data-more>Show more photos</button><p class="muted" aria-live="polite" data-gallery-status></p></div>
</div>
</section>"""


def visit():
    steps = [("ship", "Ferry to Mandwa Jetty", "Catch a ferry from Mumbai across the harbour to Mandwa."),
             ("car-taxi-front", "15–20 minutes by road", "Drive or take a rickshaw from the jetty to Satirje. A rickshaw is available on call."),
             ("map-pin", "Arrive at Village 9", "Near the Panchayat School in Satirje, about 5 minutes from Chondhi market.")]
    timeline = "".join(f'<li data-reveal style="--i:{i}"><span class="step-icon">{icon(ic, 20)}</span><div><strong>{t}</strong><p>{d}</p></div></li>' for i, (ic, t, d) in enumerate(steps))
    faq = "".join(f'<details class="faq-item"><summary>{q}{icon("chevron-down", 18)}</summary><div class="faq-body"><p>{a}</p></div></details>' for q, a in FAQ)
    return f"""<section class="section" id="visit" aria-labelledby="visit-title">
<div class="wrap visit">
  <div>
    {heading("Getting here", '<span id="visit-title">From Mumbai to the farm</span>')}
    <ol class="timeline">{timeline}</ol>
    <div class="actions"><a class="btn btn-primary" href="{MAPS}" target="_blank" rel="noopener">{icon("navigation", 18)} Get directions</a><a class="btn btn-secondary" href="{MAPS}" target="_blank" rel="noopener">{icon("star", 18)} Read Google reviews</a></div>
  </div>
  <div class="map" data-reveal data-map="{MAP_EMBED}">
    {img("g018", "View from Aarambh towards the hills", "(min-width: 900px) 50vw, 100vw")}
    <div class="map-card">
      <p class="map-label">{icon("map-pin", 18)} Village 9, Satirje</p>
      <p>Near Panchayat School, Satirje, Alibag, Maharashtra</p>
      <div class="actions"><button class="btn btn-primary" type="button" data-load-map>{icon("map-pin", 18)} Show map</button><a class="btn btn-secondary" href="{MAPS}" target="_blank" rel="noopener">Open Google Maps {icon("arrow-up-right", 16)}</a></div>
    </div>
  </div>
</div>
<div class="wrap faq" id="questions">
  <h2 class="faq-title" data-reveal>Good to know</h2>
  <div class="faq-list" data-reveal>{faq}</div>
</div>
</section>"""


def enquire():
    stay_options = "".join(f"<option>{s['name']}</option>" for s in STAYS)
    phones = " · ".join(f'<a href="tel:{n}">{label}</a>' for n, label in PHONES)
    return f"""<section class="section section-dark" id="enquire" aria-labelledby="enquire-title">
<div class="wrap enquire">
  <div class="enquire-copy" data-reveal>
    <p class="eyebrow">Plan your stay</p>
    <h2 id="enquire-title">Tell us your dates. We’ll reply on WhatsApp.</h2>
    <p>Fill in the form and WhatsApp opens with your enquiry ready to send. The hosts confirm availability, rates and meals directly.</p>
    <ul class="contact">
      <li>{icon("phone", 20)}<span>{phones}</span></li>
      <li>{icon("mail", 20)}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li>{icon("clock", 20)}<span>Replies 10 am – 10 pm, every day</span></li>
    </ul>
  </div>
  <form class="enquiry" novalidate data-enquiry data-reveal>
    <div class="field full"><label for="f-name">Your name <span class="optional">(optional)</span></label><input id="f-name" name="name" autocomplete="name"></div>
    <div class="field"><label for="f-in">Check-in</label><input id="f-in" name="arrival" type="date" required aria-describedby="e-in"><p class="error" id="e-in"></p></div>
    <div class="field"><label for="f-out">Check-out</label><input id="f-out" name="departure" type="date" required aria-describedby="e-out"><p class="error" id="e-out"></p></div>
    <div class="field"><label for="f-guests">Guests</label><input id="f-guests" name="guests" type="number" inputmode="numeric" min="1" max="60" required aria-describedby="e-guests"><p class="error" id="e-guests"></p></div>
    <div class="field"><label for="f-stay">Stay</label><select id="f-stay" name="stay"><option>Help me choose</option>{stay_options}</select></div>
    <div class="field full"><label for="f-meals">Meals</label><select id="f-meals" name="meals"><option>We’ll decide later</option><option>Vegetarian</option><option>Non-vegetarian</option><option>Both</option></select></div>
    <button class="btn btn-primary btn-lg full" type="submit">{icon("message-circle", 20)} Send enquiry on WhatsApp</button>
    <p class="form-note full">No booking is made until the hosts confirm.</p>
  </form>
</div>
</section>"""


def footer():
    links = "".join(f'<li><a href="#{i}">{label}</a></li>' for i, label in NAV)
    phones = "".join(f'<li><a href="tel:{n}">{label}</a></li>' for n, label in PHONES)
    return f"""<footer class="site-footer">
<div class="wrap footer-grid">
  <div class="footer-brand"><img src="img/logo-cream.png" width="120" height="157" alt="Village 9 Agro Hospitality" loading="lazy"><p>A farm homestay among coconut gardens in Satirje, Alibag.</p></div>
  <div><h3>Visit</h3><address>Near Panchayat School<br>Satirje, Alibag<br>Raigad, Maharashtra</address><a class="footer-link" href="{MAPS}" target="_blank" rel="noopener">Open in Google Maps {icon("arrow-up-right", 14)}</a></div>
  <div><h3>Contact</h3><ul>{phones}<li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li class="muted">10 am – 10 pm</li></ul></div>
  <div><h3>Explore</h3><ul>{links}<li><a href="#questions">Good to know</a></li></ul></div>
</div>
<div class="wrap footer-bottom"><p>© 2026 Village 9 Agro Hospitality, Alibag</p><a href="#top">Back to top</a></div>
</footer>
<div class="mobile-cta" data-mobile-cta>
  <a class="btn btn-secondary" href="tel:{PHONES[0][0]}">{icon("phone", 18)} Call</a>
  <a class="btn btn-primary" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{icon("message-circle", 18)} WhatsApp</a>
</div>
<dialog class="lightbox" aria-label="Photo viewer" data-lightbox>
  <div class="lb-top"><p class="lb-caption" aria-live="polite"></p><button class="lb-btn" type="button" data-lb-close aria-label="Close photo viewer">{icon("x", 22)}</button></div>
  <div class="lb-stage"><img alt=""></div>
  <button class="lb-btn lb-prev" type="button" data-lb-prev aria-label="Previous photo">{icon("chevron-left", 26)}</button>
  <button class="lb-btn lb-next" type="button" data-lb-next aria-label="Next photo">{icon("chevron-right", 26)}</button>
</dialog>"""


def structured_data():
    data = {
        "@context": "https://schema.org", "@type": "LodgingBusiness", "name": "Village 9 Alibag",
        "description": "Farm homestay in Satirje, Alibag, with private-pool bungalows, cottage rooms and home-cooked food.",
        "url": SITE_URL + "/", "image": f"{SITE_URL}/img/f3-1200.webp", "logo": f"{SITE_URL}/img/logo.png",
        "telephone": PHONES[0][0], "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Near Panchayat School, Satirje", "addressLocality": "Alibag",
                    "addressRegion": "Maharashtra", "addressCountry": "IN"},
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for _, n, _ in AMENITIES],
    }
    return json.dumps(data, ensure_ascii=False)


def build():
    used_icons.clear()
    body = header() + "<main id=\"main\">" + hero() + stays() + food() + experiences() + farm() + gallery() + visit() + enquire() + "</main>" + footer()
    title = "Village 9 Alibag | Farm homestay with private-pool bungalows"
    description = "Stay among coconut gardens in Satirje, Alibag: a 5-bedroom bungalow with a private pool, a 3-bedroom bungalow and cottage rooms, with home-cooked Konkan food. 15–20 minutes from Mandwa Jetty."
    hero_preload = f'<link rel="preload" as="image" href="img/{HERO[0][0]}-1200.webp" imagesrcset="img/{HERO[0][0]}-800.webp 800w, img/{HERO[0][0]}-1200.webp 1200w" imagesizes="(min-width: 900px) 55vw, 100vw">'
    html = f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<link rel="canonical" href="{SITE_URL}/">
<meta name="theme-color" content="#1b362c">
<meta property="og:type" content="website"><meta property="og:site_name" content="Village 9 Alibag">
<meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}">
<meta property="og:url" content="{SITE_URL}/"><meta property="og:image" content="{SITE_URL}/img/f3-1200.webp"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/logo-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600;9..40,700&family=Instrument+Serif:ital@0;1&display=swap">
{hero_preload}
<link rel="stylesheet" href="assets/site.css">
<script>document.documentElement.classList.add('js')</script>
<script src="assets/app.js" defer></script>
<script type="application/ld+json">{structured_data()}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{sprite()}
{body}
</body>
</html>
"""
    (dist / "index.html").write_text(html)
    print("wrote", dist / "index.html")


if __name__ == "__main__":
    build()
