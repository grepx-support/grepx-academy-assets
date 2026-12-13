"""Cairo drawing primitives shared by all templates."""
import cairocffi as cairo

BOLD = cairo.FONT_WEIGHT_BOLD
NORMAL = cairo.FONT_WEIGHT_NORMAL


def rgba(c, a=1.0):
    return (c[0] / 255, c[1] / 255, c[2] / 255, a)


def rrect(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -1.5708, 0)
    cr.arc(x + w - r, y + h - r, r, 0, 1.5708)
    cr.arc(x + r, y + h - r, r, 1.5708, 3.1416)
    cr.arc(x + r, y + r, r, 3.1416, 4.7124)
    cr.close_path()


def font(cr, family, size, weight=NORMAL):
    cr.select_font_face(family, cairo.FONT_SLANT_NORMAL, weight)
    cr.set_font_size(size)


def text(cr, s, x, y, size, color, family, weight=NORMAL):
    font(cr, family, size, weight)
    cr.set_source_rgba(*rgba(color))
    cr.move_to(x, y)
    cr.show_text(s)


def width(cr, s, size, family, weight=NORMAL):
    font(cr, family, size, weight)
    return cr.text_extents(s)[4]


def faded(cr, alpha, dy, draw):
    """Draw a group with opacity and vertical offset (for animation)."""
    if alpha <= 0:
        return
    cr.save()
    cr.translate(0, dy)
    cr.push_group()
    draw()
    cr.pop_group_to_source()
    cr.paint_with_alpha(alpha)
    cr.restore()


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def wrap(cr, s, size, family, weight, maxw):
    """Greedy word wrap; returns list of lines."""
    line, out = "", []
    for w in s.split():
        cand = (line + " " + w).strip()
        if line and width(cr, cand, size, family, weight) > maxw:
            out.append(line)
            line = w
        else:
            line = cand
    out.append(line)
    return out
