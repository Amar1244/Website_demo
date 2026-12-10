"""Writes one concept page: shared shell (demo bar, dialogs, icons) around the concept's own body."""
import importlib

from . import common


def write_page(number, position, total, name, previous, following, path):
    module = importlib.import_module(f"sites.c{number:02}")
    common.used_icons.clear()
    body = (common.demo_bar(position, total, name, previous, following)
            + '<a class="skip" href="#main">Skip to content</a>'
            + module.render() + common.dialogs())
    path.write_text(common.document(f"{name} | Village 9 Alibag", number, module.FONTS, body))
