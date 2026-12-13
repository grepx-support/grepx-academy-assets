"""Template 'steps': headline + up to 3 numbered steps + WhatsApp footer.

Spec keys: school (T|A), code, headline_1, headline_2, subline,
steps: [{chip, title, detail}], chip_mono (bool).
Frame time t (seconds) drives the reveal; t >= END gives the still.
"""
from .. import brand as b
from ..draw import BOLD, rgba, rrect, text, width, faded, ease

END = 5.5  # all elements fully shown


def _p(t, start, dur):
    return ease((t - start) / dur)


def draw(cr, spec, t=END):
    s = spec["school"]
    accent, tint = b.ACCENT[s], b.TINT[s]
    cr.set_source_rgba(*rgba(b.BG))
    cr.paint()

    a = _p(t, 0.0, 1.2)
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

    p = _p(t, 0.1, 0.6)
    faded(cr, p, 20 * (1 - p), pill)
    p = _p(t, 0.35, 0.7)
    faded(cr, p, 40 * (1 - p), lambda: text(cr, spec["headline_1"], 72, 262, 104, b.INK, b.DISPLAY, BOLD))
    p = _p(t, 0.6, 0.7)
    faded(cr, p, 40 * (1 - p), lambda: text(cr, spec["headline_2"], 72, 376, 104, accent, b.DISPLAY, BOLD))
    p = _p(t, 0.95, 0.6)
    faded(cr, p, 20 * (1 - p), lambda: text(cr, spec["subline"], 72, 444, 34, b.MUTED, b.SANS))

    _steps(cr, spec, t, accent)
    _footer(cr, spec, t, accent)


def _steps(cr, spec, t, accent):
    steps = spec["steps"][:3]
    chip_font = b.MONO if spec.get("chip_mono", True) else b.SANS
    top, step_h, cx = 520, 200, 112
    lp = _p(t, 1.3, 1.1 * len(steps))
    if lp > 0 and len(steps) > 1:
        cr.set_source_rgba(*rgba(b.LINE))
        cr.set_line_width(4)
        cr.move_to(cx, top + 60)
        cr.line_to(cx, top + 60 + step_h * (len(steps) - 1) * lp)
        cr.stroke()
    for i, st in enumerate(steps):
        y = top + i * step_h
        start = 1.3 + i * 1.1
        p = _p(t, start, 0.5)
        chip = st["chip"]
        typed = int(len(chip) * max(0.0, min(1.0, (t - start - 0.2) / 0.5)) + 1e-4)
        sub = _p(t, start + 0.6, 0.4)

        def card(i=i, y=y, st=st, chip=chip, typed=typed, sub=sub):
            cr.set_source_rgba(*rgba(accent))
            cr.arc(cx, y + 60, 34, 0, 6.2832)
            cr.fill()
            n = str(i + 1)
            text(cr, n, cx - width(cr, n, 34, b.SANS, BOLD) / 2 - 1, y + 72, 34, b.CARD, b.SANS, BOLD)
            x0, cw, ch = 180, 828, 150
            cr.set_source_rgba(0, 0, 0, 0.05)
            rrect(cr, x0 + 2, y - 4, cw, ch, 22)
            cr.fill()
            rrect(cr, x0, y - 10, cw, ch, 22)
            cr.set_source_rgba(*rgba(b.CARD))
            cr.fill()
            cmw = width(cr, chip, 40, chip_font, BOLD)
            rrect(cr, x0 + 30, y + 22, cmw + 44, 76, 16)
            cr.set_source_rgba(*rgba(b.INK))
            cr.fill()
            shown = chip[:typed]
            text(cr, shown, x0 + 52, y + 74, 40, b.CODE_FG, chip_font, BOLD)
            if typed < len(chip):
                cr.set_source_rgba(*rgba(b.CODE_FG))
                cr.rectangle(x0 + 54 + width(cr, shown, 40, chip_font, BOLD), y + 40, 4, 40)
                cr.fill()
            tx = x0 + 30 + cmw + 44 + 32
            cr.push_group()
            text(cr, st["title"], tx, y + 54, 32, b.INK, b.SANS, BOLD)
            text(cr, st["detail"], tx, y + 96, 28, b.MUTED, b.SANS)
            cr.pop_group_to_source()
            cr.paint_with_alpha(sub)

        faded(cr, p, 30 * (1 - p), card)


def _footer(cr, spec, t, accent):
    p = _p(t, 4.6, 0.7)
    if p <= 0:
        return
    fy = 1150 + (b.H - 1150) * (1 - p)
    cr.rectangle(0, fy, b.W, b.H - fy)
    cr.set_source_rgba(*rgba(accent))
    cr.fill()
    text(cr, f"Questions? WhatsApp {b.WHATSAPP}", 72, fy + 82, 36, b.CARD, b.SANS, BOLD)
    text(cr, f"Mention code {spec['code']}  |  {b.SITE}", 72, fy + 136, 28, b.FOOT_SUB, b.SANS)
