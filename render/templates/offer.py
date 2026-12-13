"""Template 'offer': headline + 2x2 fact tiles + strong CTA footer.

Spec: tiles [{big, small}] (max 4), cta (footer line 1).
Every tile value must come from today's site fetch.
"""
from .. import brand as b
from ..draw import BOLD, NORMAL, rgba, text, width, faded
from .common import BODY_TOP, header, footer, card, colors, p

TW, TH, GAP = 456, 262, 24


def draw(cr, spec, t=99):
    header(cr, spec, t)
    accent, tint = colors(spec)
    for i, tile in enumerate(spec["tiles"][:4]):
        x = 72 + (i % 2) * (TW + GAP)
        y = BODY_TOP + (i // 2) * (TH + GAP)
        k = p(t, 1.3 + i * 0.45, 0.45)
        hero = i == 0
        faded(cr, k, 24 * (1 - k), lambda x=x, y=y, tile=tile, hero=hero: _tile(cr, x, y, tile, hero, accent, tint))
    footer(cr, spec, t, spec.get("cta"))


def _tile(cr, x, y, tile, hero, accent, tint):
    card(cr, x, y, TW, TH, fill=accent if hero else b.CARD)
    big_c = b.CARD if hero else accent
    small_c = b.FOOT_SUB if hero else b.MUTED
    size = 76
    while width(cr, tile["big"], size, b.DISPLAY, BOLD) > TW - 72 and size > 40:
        size -= 4
    text(cr, tile["big"], x + 36, y + 132, size, big_c, b.DISPLAY, BOLD)
    text(cr, tile["small"], x + 36, y + 196, 30, small_c, b.SANS, BOLD if hero else NORMAL)
