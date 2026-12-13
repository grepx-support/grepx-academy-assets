"""Template 'quiz': one question, three options. Video reveals the answer; still does not.

Spec: question, options [3 strings], answer (index 0-2).
"""
from .. import brand as b
from ..draw import BOLD, rgba, text, width, faded, wrap
from .common import BODY_TOP, header, footer, card, colors, p

LETTERS = "ABC"


def draw(cr, spec, t=99, reveal=None):
    header(cr, spec, t)
    accent, tint = colors(spec)
    show_answer = (t >= 4.2) if reveal is None else reveal
    if t >= 99:  # still image: keep the answer hidden
        show_answer = False

    k = p(t, 1.2, 0.5)
    faded(cr, k, 20 * (1 - k), lambda: _question(cr, spec, accent))
    for i, opt in enumerate(spec["options"][:3]):
        y = BODY_TOP + 170 + i * 135
        k = p(t, 1.8 + i * 0.5, 0.45)
        right = show_answer and i == spec["answer"]
        dim = show_answer and not right
        faded(cr, k * (0.45 if dim else 1), 20 * (1 - k),
              lambda y=y, i=i, opt=opt, right=right: _option(cr, y, i, opt, right, accent, tint))
    footer(cr, spec, t)


def _question(cr, spec, accent):
    card(cr, 72, BODY_TOP - 10, 936, 150, fill=b.INK, shadow=False)
    lines = wrap(cr, spec["question"], 42, b.SANS, BOLD, 856)[:2]
    y0 = BODY_TOP + 80 - (len(lines) - 1) * 25
    for j, ln in enumerate(lines):
        text(cr, ln, 112, y0 + j * 50, 42, b.CARD, b.SANS, BOLD)


def _option(cr, y, i, opt, right, accent, tint):
    card(cr, 72, y, 936, 110, fill=tint if right else b.CARD)
    cr.set_source_rgba(*rgba(accent))
    cr.arc(140, y + 55, 32, 0, 6.2832)
    cr.fill()
    L = LETTERS[i]
    text(cr, L, 140 - width(cr, L, 32, b.SANS, BOLD) / 2, y + 66, 32, b.CARD, b.SANS, BOLD)
    text(cr, opt, 200, y + 68, 38, b.INK, b.SANS, BOLD)
    if right:
        cr.set_source_rgba(*rgba(accent))
        cr.set_line_width(8)
        cr.move_to(930, y + 56)
        cr.line_to(952, y + 78)
        cr.line_to(990, y + 34)
        cr.stroke()
