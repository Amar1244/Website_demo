"""Shared data and HTML helpers for the concept sites.

Each concept module (c01.py, c02.py ...) builds its own page structure from these
pieces, and has its own stylesheet in dist/concepts/css/. Facts come from
property.py, gallery.json and the production site copy, so every concept says
the same true things about Village 9.
"""
from html import escape
from pathlib import Path
import json

from property import AMENITIES, MENUS

root = Path(__file__).resolve().parent.parent
dist = root / "dist"

ICONS = json.loads((root / "icons.json").read_text())
MANIFEST = json.loads((dist / "img" / "manifest.json").read_text())

WHATSAPP = "https://wa.me/919833005300"
PHONES = [("+919833005300", "+91 98330 05300"), ("+919659696967", "+91 96596 96967")]
EMAIL = "village9alibag@gmail.com"
HOURS = "10 am – 10 pm"
MAPS = "https://www.google.com/maps/search/?api=1&query=Village+9+Alibag+Satirje"
MAP_EMBED = "https://www.google.com/maps?q=Village+9+Alibag+Satirje&output=embed"
ADDRESS = "Near Panchayat School, Satirje, Alibag, Maharashtra"

STAYS = [
    {"id": "aarambh", "name": "Aarambh Bungalow", "short": "Aarambh", "photo": "f1",
     "rooms": "5 bedrooms", "water": "Private pool", "best": "Big families and groups",
     "text": "The largest stay, with its own pool, a garden and poolside seating. Best for big families and groups who want the place to themselves.",
     "features": ["5 air-conditioned bedrooms", "Private pool", "Private garden", "Poolside seating"],
     "photos": ["g015", "g014", "g016", "g005", "g009", "g021"]},
    {"id": "aatithya", "name": "Aatithya Bungalow", "short": "Aatithya", "photo": "f2",
     "rooms": "3 bedrooms", "water": "Shared swimming tank", "best": "Families who want a whole bungalow",
     "text": "A bright three-bedroom bungalow among the trees, with open-air seating for slow mornings and long conversations.",
     "features": ["3 air-conditioned bedrooms", "Shared swimming tank", "Open-air seating", "Among the trees"],
     "photos": ["g023", "g025", "g026", "g030", "g028", "g033"]},
    {"id": "deluxe", "name": "Deluxe Rooms", "short": "Deluxe", "photo": "f3",
     "rooms": "4 rooms", "water": "Shared swimming tank", "best": "Couples and smaller families",
     "text": "Attached rooms in two cottages, with open-air seating in the coconut garden. Good for couples and smaller families.",
     "features": ["4 attached rooms in two cottages", "Shared swimming tank", "Seating in the coconut garden", "Air-conditioned"],
     "photos": ["g043", "g037", "g042", "g039", "g036", "g047"]},
]

FAQ = [
    ("Which stay has a private pool?", "Aarambh Bungalow has a private pool and garden. Aatithya Bungalow and the Deluxe Rooms share a swimming tank."),
    ("How do we get to Village 9?", "Take the ferry from Mumbai to Mandwa Jetty. The farm is about 15–20 minutes from the jetty by road, near the Panchayat School in Satirje, and about five minutes from Chondhi market. A rickshaw is available on call."),
    ("Can we arrange a barbecue or campfire?", "A barbecue is available on request, so mention it in your enquiry. Campfires are seasonal."),
    ("How do meals work?", "Meals are home-cooked, with vegetarian and non-vegetarian menus, including coastal seafood. Share your dates, headcount and preferences, and the hosts will confirm breakfast, lunch and dinner."),
    ("Is there hot water and power backup?", "Hot water is available on request. Electricity backup covers a limited period during power cuts. All bedrooms are air-conditioned."),
    ("Can we host a family gathering or event?", "Yes. Ask about the dining hall and group meals. Booking Aarambh with Aatithya or the Deluxe Rooms gives larger groups more room."),
    ("When can we call the hosts?", "Calls and WhatsApp messages are answered between 10 am and 10 pm."),
]

FOOD_TEXT = "Start the morning with pohe or misal pav. For lunch and dinner there are home-style curries, chicken and fresh coastal seafood, with vegetables grown on the farm."
FOOD_NOTE = "Ask the hosts which dishes are available on your dates."
FARM_TEXT = "Village 9 is a working farm. Vegetables grow beside the cottages, the fields turn green in the monsoon and gold in summer, and Kanakeshwar Mountain rises behind them."
GROUP_TEXT = "Plan a family gathering or special event. Ask about the dining hall and group meals. Booking Aarambh with Aatithya or the Deluxe Rooms gives larger groups more room."
JOURNEY = [
    ("ship", "Ferry to Mandwa", "Catch a ferry from Mumbai across the harbour to Mandwa Jetty."),
    ("car-taxi-front", "15–20 min by road", "Drive or take a rickshaw from the jetty to Satirje. A rickshaw is available on call."),
    ("map-pin", "Village 9, Satirje", "Near the Panchayat School, about 5 minutes from Chondhi market."),
]

AMENITY_ICON = {"Private swimming pool": "waves", "Shared swimming tank": "waves", "Air-conditioned bedrooms": "snowflake",
                "Cricket ground and playground": "trophy", "Badminton": "trophy", "Party speaker": "speaker",
                "Card games": "spade", "Barbecue": "flame", "Hot water": "droplets", "Campfire": "flame",
                "Electricity backup": "zap", "Rickshaw on call": "car-taxi-front"}
# (icon, name, note) for all 12 amenities, split into things to do and comforts.
AMENITY_LIST = [(AMENITY_ICON[name], name, note) for _, name, note in AMENITIES]
DO_NAMES = {"Private swimming pool", "Shared swimming tank", "Cricket ground and playground", "Badminton",
            "Barbecue", "Campfire", "Party speaker", "Card games"}
TO_DO = [a for a in AMENITY_LIST if a[1] in DO_NAMES]
COMFORTS = [a for a in AMENITY_LIST if a[1] not in DO_NAMES]

CATEGORY_ICON = {"Breakfast and snacks": "sun", "Mains": "cooking-pot", "Sweets and drinks": "droplets",
                 "Eggs and starters": "utensils", "Seafood": "fish", "Thalis": "salad"}


def menu():
    """[(kind, label, [(category, icon, [dish, ...]), ...]), ...] with kind 'veg' or 'nonveg'."""
    result = []
    for (label, groups), kind in zip(MENUS.items(), ("veg", "nonveg")):
        result.append((kind, label, [(cat, CATEGORY_ICON[cat], dishes) for cat, dishes in groups.items()]))
    return result


def dish_count():
    return sum(len(d) for _, _, cats in menu() for _, _, d in cats)


def _gallery():
    groups = json.loads((root / "gallery.json").read_text())
    ids = {"Aarambh Bungalow": "aarambh", "Aatithya Bungalow": "aatithya", "Deluxe Rooms": "deluxe",
           "Views at Village 9": "views", "Grounds and surroundings": "grounds", "Nature and plants": "nature",
           "Food at Village 9": "food"}
    # gallery-001/002/003/106/107 are the same pictures as the high-resolution feature photos f1–f5.
    same = {"g001": "f1", "g002": "f2", "g003": "f3", "g106": "f4", "g107": "f5"}
    def key(filename):
        k = filename.replace("gallery-", "g").removesuffix(".jpg")
        return same.get(k, k)
    return [(ids[g["label"]], g["label"], [key(f) for f in g["files"]]) for g in groups]


GALLERY = _gallery()
# Album each photo belongs to, so the lightbox always browses the photo's own album.
SET_OF = {k: gid for gid, _, keys in GALLERY for k in keys}
PHOTO_COUNT = sum(len(keys) for _, _, keys in GALLERY)

# ---------------------------------------------------------------- helpers
used_icons = set()


def icon(name, size=20, cls="i"):
    used_icons.add(name)
    return f'<svg class="{cls}" width="{size}" height="{size}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


def sprite():
    symbols = "".join(
        f'<symbol id="i-{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</symbol>'
        for n in sorted(used_icons))
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{symbols}</svg>'


def src(key):
    """URL of the largest optimised version of a photo."""
    return f"../img/{key}-{MANIFEST[key]['widths'][-1]}.webp"


def img(key, alt, sizes="100vw", eager=False, cls=""):
    info = MANIFEST[key]
    widths = info["widths"]
    srcset = ", ".join(f"../img/{key}-{w}.webp {w}w" for w in widths)
    height = round(widths[-1] * info["ratio"])
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    klass = f' class="{cls}"' if cls else ""
    return (f'<img{klass} src="{src(key)}" srcset="{srcset}" sizes="{sizes}" width="{widths[-1]}" height="{height}" '
            f'alt="{escape(alt, quote=True)}" {loading} decoding="async">')


def photo_link(key, caption, photo_set, sizes="(max-width: 700px) 50vw, 25vw", cls="", inner=""):
    """A thumbnail that opens the shared lightbox, browsing the album the photo belongs to
    (photo_set is only used for photos that are in no album)."""
    photo_set = SET_OF.get(key, photo_set)
    klass = f' class="{cls}"' if cls else ""
    return (f'<a{klass} href="{src(key)}" data-photo data-set="{photo_set}" data-caption="{escape(caption, quote=True)}">'
            f'{img(key, caption, sizes)}{inner}</a>')


def vmark(kind):
    label = "Vegetarian" if kind == "veg" else "Non-vegetarian"
    return f'<span class="vmark vmark-{kind}" role="img" aria-label="{label}" title="{label}"></span>'


def tabs(name, items, cls="tabs", list_cls="tablist", label="", selected=0):
    """Accessible tabs. items = [(id, tab_html, panel_html)]. Behaviour lives in concept.js ([data-tabs])."""
    buttons, panels = [], []
    for i, (ident, tab_html, panel_html) in enumerate(items):
        on = i == selected
        buttons.append(f'<button type="button" role="tab" id="{name}-tab-{ident}" aria-controls="{name}-{ident}" '
                       f'aria-selected="{str(on).lower()}" tabindex="{0 if on else -1}">{tab_html}</button>')
        panels.append(f'<div role="tabpanel" id="{name}-{ident}" aria-labelledby="{name}-tab-{ident}" tabindex="0"{"" if on else " hidden"}>{panel_html}</div>')
    aria = f' aria-label="{escape(label, quote=True)}"' if label else ""
    return f'<div class="{cls}" data-tabs><div class="{list_cls}" role="tablist"{aria}>{"".join(buttons)}</div>{"".join(panels)}</div>'


def faq_items(cls="faq-item", icon_name="chevron-down", open_first=False):
    return "".join(
        f'<details class="{cls}"{" open" if open_first and i == 0 else ""}><summary><span>{escape(q)}</span>{icon(icon_name, 20, "i faq-i")}</summary><p>{escape(a)}</p></details>'
        for i, (q, a) in enumerate(FAQ))


def phone_links(sep=" · "):
    return sep.join(f'<a href="tel:{num}">{label}</a>' for num, label in PHONES)


def contact_list(cls="contact"):
    return (f'<ul class="{cls}">'
            f'<li>{icon("phone")}<span>{phone_links()}</span></li>'
            f'<li>{icon("message-circle")}<a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp the hosts</a></li>'
            f'<li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>'
            f'<li>{icon("clock")}<span>Calls and WhatsApp: {HOURS}</span></li>'
            f'<li>{icon("map-pin")}<span>{ADDRESS}</span></li></ul>')


def map_embed(cls="map"):
    return (f'<div class="{cls}"><iframe src="{MAP_EMBED}" title="Map showing Village 9 in Satirje, Alibag" loading="lazy" '
            f'referrerpolicy="no-referrer-when-downgrade"></iframe>'
            f'<a class="map-link" href="{MAPS}" target="_blank" rel="noopener">{icon("navigation", 18)} Open in Google Maps</a></div>')


def enquiry_form(cls="form", title="Plan your stay", intro="Send your dates and we’ll reply on WhatsApp.",
                 button="Send on WhatsApp", heading_tag="h3"):
    stays = "".join(f'<option>{s["name"]}</option>' for s in STAYS)
    return f"""<form class="{cls}" action="{WHATSAPP}" method="get" data-enquiry novalidate>
<div class="form-head"><{heading_tag}>{title}</{heading_tag}><p>{intro}</p></div>
<label class="field"><span>Check-in</span><input name="arrival" type="date" required></label>
<label class="field"><span>Check-out</span><input name="departure" type="date" required></label>
<label class="field"><span>Guests</span><input name="guests" type="number" inputmode="numeric" min="1" max="60" placeholder="How many?" required></label>
<label class="field"><span>Stay</span><select name="stay"><option>Help me choose</option>{stays}</select></label>
<label class="field"><span>Meals</span><select name="meals"><option>We’ll decide later</option><option>Vegetarian</option><option>Non-vegetarian</option><option>Both</option></select></label>
<p class="form-error" role="alert" hidden></p>
<button class="form-submit" type="submit">{icon("message-circle")}<span>{button}</span></button>
</form>"""


def dialogs():
    return f"""<dialog id="lightbox" class="lightbox" aria-label="Photo viewer">
<button class="lb-close" type="button" data-close aria-label="Close photo viewer">{icon("x", 26)}</button>
<figure><img alt=""><figcaption aria-live="polite"></figcaption></figure>
<button class="lb-prev" type="button" data-prev aria-label="Previous photo">{icon("chevron-left", 30)}</button>
<button class="lb-next" type="button" data-next aria-label="Next photo">{icon("chevron-right", 30)}</button>
</dialog>
<dialog id="enquiry-dialog" class="sent" aria-labelledby="sent-title">
<button class="lb-close" type="button" data-close aria-label="Close">{icon("x", 24)}</button>
<h2 id="sent-title">Your WhatsApp message</h2><p class="message"></p>
<a class="sent-link" href="{WHATSAPP}" target="_blank" rel="noopener">{icon("message-circle")} Open WhatsApp</a>
</dialog>"""


def mobile_bar(cls="mbar", enquire_label="Enquire"):
    """Sticky call / WhatsApp / enquire bar shown on phones only (base.css)."""
    return (f'<nav class="{cls}" aria-label="Quick contact">'
            f'<a href="tel:{PHONES[0][0]}">{icon("phone", 22)}<span>Call</span></a>'
            f'<a class="mb-main" href="#enquire">{icon("calendar-check", 24)}<span>{enquire_label}</span></a>'
            f'<a href="{WHATSAPP}" target="_blank" rel="noopener">{icon("message-circle", 22)}<span>WhatsApp</span></a></nav>')


def nav_toggle(label="Menu"):
    return (f'<button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="site-nav">'
            f'{icon("menu", 24, "i open-i")}{icon("x", 24, "i close-i")}<span>{label}</span></button>')


NAV = [("stays", "Stays"), ("food", "Food"), ("experiences", "Things to do"), ("gallery", "Gallery"), ("visit", "Getting here")]


def nav_links(items=NAV):
    return "".join(f'<a href="#{i}">{label}</a>' for i, label in items)


def demo_bar(position, total, name, previous, following):
    return (f'<div class="demo-bar"><a href="./">All concepts</a><span>{position:02} / {total} · {escape(name)}</span>'
            f'<div><a href="{previous}" aria-label="Previous concept">‹</a><a href="{following}" aria-label="Next concept">›</a></div></div>')


def document(title, number, fonts, body):
    used_icons.add("x")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="Village 9 Alibag: a farm homestay in Satirje with a private-pool bungalow, a three-bedroom bungalow, cottage rooms and home-cooked Konkan food.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<script>if (window.self !== window.top) document.documentElement.classList.add("in-frame");</script>
<link rel="stylesheet" href="css/base.css"><link rel="stylesheet" href="css/c{number:02}.css">
<script src="js/concept.js" defer></script></head>
<body class="c{number:02}">{body}{sprite()}</body></html>"""
