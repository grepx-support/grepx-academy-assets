"""Shared layout pieces: background, brand pill, headline block, footer, timing."""
from .. import brand as b
from ..draw import BOLD, rgba, rrect, text, width, faded, ease

BODY_TOP = 520   # body area starts here
BODY_BOTTOM = 1110
END = 5.5        # t at which every element is fully shown


def p(t, start, dur):
    return ease((t - start) / dur)


def colors(spec):
    s = spec["school"]
    return b.ACCENT[s], b.TINT[s]


def header(cr, spec, t):
    s = spec["school"]
    accent, tint = colors(spec)
    cr.set_source_rgba(*rgba(b.BG))
    cr.paint()

    a = p(t, 0.0, 1.2)
    cr.set_line_width(2)
    for i, r in enumerate((260, 330, 400)):
        cr.set_source_rgba(*rgba(accent, (0.10 - i * 0.025) * a))
        cr.arc(b.W + 40, -40, r * (0.85 + 0.15 * a), 0, 6.2832)
        cr.stroke()

    def pill():
        label = f"GrepX Academy  |  {b.SCHOOL_NAME[s]}"
        lw = width(cr, label, 24, b.SANS, BOLD)
        rrect(cr, 72, 72, lw + 48, 52, 26)
        cr.set_source_rgba(*rgba(tint))
        cr.fill()
        text(cr, label, 96, 107, 24, accent, b.SANS, BOLD)

    k = p(t, 0.1, 0.6)
    faded(cr, k, 20 * (1 - k), pill)
    k = p(t, 0.35, 0.7)
    faded(cr, k, 40 * (1 - k), lambda: text(cr, spec["headline_1"], 72, 262, 104, b.INK, b.DISPLAY, BOLD))
    k = p(t, 0.6, 0.7)
    faded(cr, k, 40 * (1 - k), lambda: text(cr, spec["headline_2"], 72, 376, 104, accent, b.DISPLAY, BOLD))
    if spec.get("subline"):
        k = p(t, 0.95, 0.6)
        faded(cr, k, 20 * (1 - k), lambda: text(cr, spec["subline"], 72, 444, 34, b.MUTED, b.SANS))


def footer(cr, spec, t, line1=None):
    accent, _ = colors(spec)
    k = p(t, 4.6, 0.7)
    if k <= 0:
        return
    fy = 1150 + (b.H - 1150) * (1 - k)
    cr.rectangle(0, fy, b.W, b.H - fy)
    cr.set_source_rgba(*rgba(accent))
    cr.fill()
    text(cr, line1 or f"Questions? WhatsApp {b.WHATSAPP}", 72, fy + 82, 36, b.CARD, b.SANS, BOLD)
    text(cr, f"Mention code {spec['code']}  |  {b.SITE}", 72, fy + 136, 28, b.FOOT_SUB, b.SANS)


def card(cr, x, y, w, h, fill=b.CARD, shadow=True, r=22):
    if shadow:
        cr.set_source_rgba(0, 0, 0, 0.05)
        rrect(cr, x + 2, y + 6, w, h, r)
        cr.fill()
    rrect(cr, x, y, w, h, r)
    cr.set_source_rgba(*rgba(fill))
    cr.fill()
