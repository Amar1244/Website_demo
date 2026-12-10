"""Distinct navigation structures and section compositions for the 20 concepts."""

NAVIGATION = [
    ("canopy", "Reserve a stay", "{brand}{nav}{cta}"),
    ("harbour", "Check dates", "{brand}<div>{nav}{cta}</div>"),
    ("courtyard", "Ask the hosts", "{nav}<div>{brand}{cta}</div>"),
    ("pool-club", "Ask about Aarambh", "{brand}{menu}{cta}"),
    ("journal", "Plan a weekend", "<div>{nav}{cta}</div>{brand}"),
    ("family-dock", "Family enquiry", "{brand}{cta}{nav}"),
    ("table-menu", "Ask about meals", "{brand}{menu}{cta}"),
    ("afterglow", "Plan an evening", "{nav}{brand}{cta}"),
    ("gazette", "Stay enquiries", "<div>{brand}{cta}</div>{nav}"),
    ("planner", "Group enquiry", "{brand}{nav}{cta}"),
    ("mango", "Check availability", "{brand}{cta}{nav}"),
    ("coral", "Plan a visit", "{brand}{menu}{cta}"),
    ("field-guide", "Plan a trip", "{brand}{nav}{cta}"),
    ("postcard", "Write to us", "{brand}<div>{nav}{cta}</div>"),
    ("kokum", "Ask about food", "{brand}{nav}{cta}"),
    ("aqua", "Find a pool stay", "{brand}{nav}{cta}"),
    ("room-tabs", "Find my stay", "<div>{brand}{cta}</div>{nav}"),
    ("sunflower", "Plan for a group", "{cta}{brand}{nav}"),
    ("guava", "Message the hosts", "{brand}{nav}{cta}"),
    ("monsoon", "Send an enquiry", "{brand}{menu}{cta}"),
]

# Side-by-side editorial sections follow the hero on selected concepts.
SECTION_GROUPS = {
    1: (1, 2), 2: (1, 2), 3: (0, 1), 4: (0, 1), 6: (0, 1),
    7: (0, 1), 9: (1, 2), 10: (0, 1), 11: (1, 2), 12: (1, 2),
    13: (0, 1), 14: (1, 2), 15: (1, 2), 16: (0, 1), 18: (0, 1),
    19: (1, 2), 20: (0, 1),
}

def compose_sections(number, order, sections):
    if number not in SECTION_GROUPS:
        return "".join(sections[item] for item in order)
    first, last = SECTION_GROUPS[number]
    before = "".join(sections[item] for item in order[:first])
    pair = "".join(sections[item] for item in order[first:last + 1])
    after = "".join(sections[item] for item in order[last + 1:])
    return f'{before}<div class="section-pair">{pair}</div>{after}'
