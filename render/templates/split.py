"""Template 'split': up to 3 rows of 'instead of' (struck, muted) -> 'do this' (accent).

Spec: left_label, right_label, rows [{old, new}].
"""
from .. import brand as b
from ..draw import BOLD, NORMAL, rgba, text, width, faded, wrap
from .common import BODY_TOP, header, footer, card, colors, p

LX, RX, CW, CH = 72, 566, 442, 150


def draw(cr, spec, t=99):
    header(cr, spec, t)
    accent, tint = colors(spec)
    k = p(t, 1.1, 0.4)
    faded(cr, k, 0, lambda: (
        text(cr, spec.get("left_label", "INSTEAD OF").upper(), LX + 8, BODY_TOP + 6, 24, b.MUTED, b.SANS, BOLD),
        text(cr, spec.get("right_label", "TRY THIS").upper(), RX + 8, BODY_TOP + 6, 24, accent, b.SANS, BOLD)))
    for i, row in enumerate(spec["rows"][:3]):
        y = BODY_TOP + 36 + i * (CH + 28)
        k1 = p(t, 1.4 + i * 0.9, 0.4)
        k2 = p(t, 1.8 + i * 0.9, 0.4)
        faded(cr, k1, 20 * (1 - k1), lambda y=y, row=row: _old(cr, y, row["old"]))
        faded(cr, k2, 20 * (1 - k2), lambda y=y, row=row: _new(cr, y, row["new"], accent, tint))
    footer(cr, spec, t)


def _lines(cr, s, x, y, size, color, weight, maxw):
    out = wrap(cr, s, size, b.SANS, weight, maxw)
    y0 = y - (len(out) - 1) * size * 0.6
    for j, ln in enumerate(out):
        text(cr, ln, x, y0 + j * size * 1.2, size, color, b.SANS, weight)
    return out, y0


def _old(cr, y, s):
    card(cr, LX, y, CW, CH, fill=(0xEE, 0xF0, 0xEF), shadow=False)
    lines, y0 = _lines(cr, s, LX + 32, y + CH / 2 + 12, 32, b.MUTED, NORMAL, CW - 64)
    cr.set_source_rgba(*rgba(b.MUTED, 0.8))
    cr.set_line_width(3)
    for j, ln in enumerate(lines):
        yy = y0 + j * 32 * 1.2 - 11
        cr.move_to(LX + 30, yy)
        cr.line_to(LX + 34 + width(cr, ln, 32, b.SANS), yy)
        cr.stroke()


def _new(cr, y, s, accent, tint):
    card(cr, RX, y, CW, CH, fill=b.CARD)
    cr.set_source_rgba(*rgba(accent))
    cr.rectangle(RX, y + 20, 8, CH - 40)
    cr.fill()
    _lines(cr, s, RX + 36, y + CH / 2 + 12, 34, b.INK, BOLD, CW - 70)
