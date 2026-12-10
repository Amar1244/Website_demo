"""Writes one concept page: shared shell (demo bar, design switcher, dialogs, icons) around the concept's own body."""
from html import escape
import importlib

from . import common
from .picker import CARDS


def switcher(concepts, current):
    """Fixed tab on the right edge that opens a panel listing every design (behaviour in concept.js)."""
    items = "".join(
        f'<li><a href="{file}"{' aria-current="page"' if number == current else ""}>'
        f'{common.img(CARDS[number][0], "", "72px", cls="sw-thumb")}'
        f'<span><small>{position:02}</small><strong>{escape(name)}</strong><em>{CARDS[number][1]}</em></span></a></li>'
        for position, number, name, file in concepts)
    return (f'<details class="switcher" data-switcher><summary><span class="sw-open">All {len(concepts)} designs</span>'
            f'<span class="sw-close">Close</span></summary>'
            f'<nav class="sw-panel" aria-label="All designs"><p class="sw-head">Village 9 · {len(concepts)} designs</p>'
            f'<ol>{items}</ol><a class="sw-all" href="./">View all designs side by side →</a></nav></details>')


def write_page(number, concepts, path):
    """concepts = [(position, number, name, file_name)] in display order."""
    index = [c[1] for c in concepts].index(number)
    position, _, name, _ = concepts[index]
    previous, following = concepts[index - 1][3], concepts[(index + 1) % len(concepts)][3]
    module = importlib.import_module(f"sites.c{number:02}")
    common.used_icons.clear()
    body = (common.demo_bar(position, len(concepts), name, previous, following)
            + '<a class="skip" href="#main">Skip to content</a>'
            + switcher(concepts, number) + module.render() + common.dialogs())
    path.write_text(common.document(f"{name} | Village 9 Alibag", number, module.FONTS, body))
