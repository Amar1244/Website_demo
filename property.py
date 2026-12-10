"""Property details sourced from the official Village 9 website."""
from html import escape
import json
from pathlib import Path

GLYPHS = {
    "leaf": '<path d="M5 19c5-1 8-5 11-9M6 17C2 8 10 4 20 4c0 10-4 17-14 13Z"/>',
    "menu": '<path d="M4 3v6a3 3 0 0 0 6 0V3M7 3v18M17 3c-2 2-3 5-3 9h5m0-9v18"/>',
    "fish": '<path d="M3 12c4-6 10-6 15 0-5 6-11 6-15 0Zm15 0 4-4v8l-4-4Z"/><path d="M8 12h.01"/>',
    "pool": '<path d="M7 14V6a2 2 0 0 1 4 0m4 8V6a2 2 0 0 1 4 0M7 9h8m-8 4h8M2 17q2-3 5 0t5 0 5 0 5 0M2 21q2-3 5 0t5 0 5 0 5 0"/>',
    "snow": '<path d="M12 2v20M3 7l18 10M3 17 21 7M8 4l4 3 4-3m-8 16 4-3 4 3"/>',
    "cricket": '<path d="m4 20 9-9m-2-2 2 2 7-7-2-2-7 7Zm-7 7 4 4"/><circle cx="18" cy="16" r="2"/>',
    "game": '<path d="m4 4 8 2 5 6-5 5-6-5-2-8Zm8 13 5-5 4 4-5 5-4-4Z"/>',
    "speaker": '<rect x="6" y="3" width="12" height="18" rx="2"/><circle cx="12" cy="14" r="3"/><path d="M12 7h.01"/>',
    "cards": '<rect x="8" y="5" width="12" height="16" rx="2"/><path d="M5 17H4V3h11m0 7-3 3 3 3 3-3-3-3Z"/>',
    "fire": '<path d="M12 22c-5 0-8-3-8-7 0-3 2-6 5-8 0 3 1 4 2 4 2-3 2-6 1-9 5 3 8 8 8 13 0 4-3 7-8 7Z"/>',
    "water": '<path d="M12 2C9 7 5 11 5 15a7 7 0 0 0 14 0c0-4-4-8-7-13Z"/><path d="M9 15a3 3 0 0 0 3 3"/>',
    "bolt": '<path d="m13 2-8 12h7l-1 8 8-12h-7l1-8Z"/>',
    "ride": '<path d="M4 17h16l-1-7-3-4H8l-3 4-1 7Zm0-6h15M7 17v3m10-3v3"/>',
    "mountain": '<path d="m2 20 7-11 4 5 3-10 6 16H2Zm12-10 2 2 2-2"/>',
    "group": '<circle cx="9" cy="7" r="3"/><path d="M3 20v-2a6 6 0 0 1 12 0v2m2-15a3 3 0 0 1 0 6m1 3a5 5 0 0 1 3 4v2"/>',
    "phone": '<path d="M5 3h4l2 5-3 2a13 13 0 0 0 6 6l2-3 5 2v4c-1 5-9 1-13-3S1 4 5 3Z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 7 9-7"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v6h4"/>',
    "pin": '<path d="M19 10c0 5-7 10-7 10s-7-5-7-10a7 7 0 1 1 14 0Z"/><circle cx="12" cy="10" r="2"/>',
    "camera": '<path d="M3 7h4l2-3h6l2 3h4v13H3V7Z"/><circle cx="12" cy="13" r="4"/>',
}

def pictogram(name):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{GLYPHS[name]}</svg>'

MENUS = {
    "Vegetarian": {
        "Breakfast and snacks": ["Pohe", "Upma", "Sheera", "Usal Pav", "Misal Pav", "Veg salad", "French fries", "Kanda Bhaji / Batata Bhaji", "Paneer Pakoda"],
        "Mains": ["Veg Thali", "Home-cooked curries and Pulav", "Pav Bhaji"],
        "Sweets and drinks": ["Gulab Jamun", "Kheer", "Aamras (seasonal)", "Solkadhi", "Chaas / Taak"],
    },
    "Non-vegetarian": {
        "Eggs and starters": ["Omelette Pav", "Bhurji Pav", "Masala Omelette", "Egg Pakoda", "Chicken Fry", "Ghee Chicken", "Chicken Sukha"],
        "Seafood": ["Fish Tava Fry (pomfret, prawns, surmai, bombil, mandeli or bangda)", "Dry Prawns Masala", "Stuffed Pomfret Fry"],
        "Thalis": ["Egg Thali", "Chicken Thali", "Fish Thali", "Mutton Thali"],
    },
}

AMENITIES = [
    ("pool", "Private swimming pool", "Aarambh Bungalow"),
    ("pool", "Shared swimming tank", "Aatithya and Deluxe Rooms"),
    ("snow", "Air-conditioned bedrooms", ""),
    ("cricket", "Cricket ground and playground", ""),
    ("game", "Badminton", ""),
    ("speaker", "Party speaker", ""),
    ("cards", "Card games", ""),
    ("fire", "Barbecue", "On request"),
    ("water", "Hot water", "On request"),
    ("fire", "Campfire", "Seasonal"),
    ("bolt", "Electricity backup", "For a limited period"),
    ("ride", "Rickshaw on call", ""),
]

def menu():
    panels = []
    for (name, groups), glyph in zip(MENUS.items(), ("leaf", "fish")):
        items = "".join(f'<div><h4>{pictogram({"Breakfast and snacks":"menu","Mains":"leaf","Sweets and drinks":"water","Eggs and starters":"menu","Seafood":"fish","Thalis":"menu"}[category])} {category}</h4><ul>{"".join(f"<li>{escape(dish)}</li>" for dish in dishes)}</ul></div>' for category, dishes in groups.items())
        panels.append(f'<article class="menu-panel"><h3>{pictogram(glyph)} {name}</h3>{items}</article>')
    return f'<div class="full-menu"><div class="dining-intro"><div><h3>At the Village 9 table</h3><p>Start the morning with pohe or misal pav. For lunch or dinner, explore vegetable curries, chicken dishes and coastal seafood. Ask the hosts which dishes are available on your dates.</p></div><img src="../photos/4.jpg" alt="Food from the Village 9 kitchen" loading="lazy"><img src="../photos/5.jpg" alt="Another dish served at Village 9" loading="lazy"></div><h3>Explore the menu</h3><p>{pictogram("menu")} Ask the hosts about breakfast, lunch and dinner for your stay.</p><div class="menu-columns">{"".join(panels)}</div><a class="button" href="#enquire">Ask about meals</a></div>'

def amenities():
    return '<ul class="amenity-grid">' + "".join(
        f'<li>{pictogram(glyph)}<div><strong>{name}</strong>{f"<span>{note}</span>" if note else ""}</div></li>'
        for glyph, name, note in AMENITIES
    ) + '</ul>'

def details():
    return f"""<div class="property-details">
<article><h3>{pictogram('mountain')} Farm and mountain views</h3><p>The homestay sits among coconut gardens and agricultural fields with Kanakeshwar Mountain in the background. The property also grows vegetables.</p></article>
<article><h3>{pictogram('group')} Groups and special events</h3><p>Ask about the dining hall, space for group meals, and stays for families or special events. Share your dates and headcount to confirm which spaces are available.</p><a href="#enquire">Make a group enquiry</a></article>
<article><h3>{pictogram('pin')} Getting here</h3><p>Near Panchayat School in Satirje, Alibag, Maharashtra. The property lists around 15–20 minutes from Mandwa Jetty and around 5 minutes from Chondhi market.</p><a href="https://www.google.com/maps/search/?api=1&query=Village+9+Alibag+Satirje" target="_blank" rel="noopener">Open maps and reviews</a></article>
<article><h3>{pictogram('phone')} Contact Village 9</h3><ul class="contact-list"><li>{pictogram('clock')} 10 am–10 pm</li><li>{pictogram('phone')} <a href="tel:+919833005300">+91 98330 05300</a> · <a href="tel:+919659696967">+91 96596 96967</a></li><li>{pictogram('mail')} <a href="mailto:village9alibag@gmail.com">village9alibag@gmail.com</a></li></ul></article>
</div>"""

def photo_collection():
    path = Path(__file__).with_name("gallery.json")
    groups = json.loads(path.read_text())
    collections = []
    for group in groups:
        label, files = escape(group["label"]), group["files"]
        def thumbnail(filename, index):
            url = "../photos/" + escape(filename, quote=True)
            caption = f"{label} · Photo {index}"
            return f'<a href="{url}" data-photo data-caption="{caption}"><img src="{url}" alt="{caption}" loading="lazy" decoding="async"></a>'
        photos = "".join(thumbnail(filename, i) for i, filename in enumerate(files[:3], 1))
        rest = "".join(thumbnail(filename, i) for i, filename in enumerate(files[3:], 4))
        extra = f'<details><summary>Show all {len(files)} photos</summary><div class="gallery">{rest}</div></details>' if rest else ""
        collections.append(f'<section class="photo-group"><h3>{pictogram("camera")} {label}</h3><div class="gallery">{photos}</div>{extra}</section>')
    return '<div class="photo-collections">' + "".join(collections) + '</div>'
