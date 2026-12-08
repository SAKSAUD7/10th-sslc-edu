"""Shared helpers for Chapter 12 (Surface Areas and Volumes) ACE videos."""
import os
import sys
os.environ["ACE_CH_TAG"] = "Ch 12  ·  Surface Areas and Volumes"
sys.path.insert(0, "/tmp/ace/c13")
from p13 import *          # noqa  (p13 -> p14 -> ace; keeps ftable, eq_row, show_q etc.)
from p13 import _QB        # noqa
import ace as _ace
_ace.CH_TAG = os.environ["ACE_CH_TAG"] = "Ch 12  ·  Surface Areas and Volumes"

K = 0.32   # ellipse flattening for the oblique view


def _ell(c, r, color, sw=3, dashed_back=False, fill=None, op=0.0):
    """Ellipse centred at c (3-vector) with x-radius r. If dashed_back, back half is dashed."""
    e = Ellipse(width=2 * r, height=2 * r * K, stroke_color=color, stroke_width=sw)
    e.move_to(c)
    if fill:
        e.set_fill(fill, op)
    if not dashed_back:
        return e
    front = Arc(radius=r, start_angle=PI, angle=PI, stroke_color=color, stroke_width=sw).stretch(K, 1).move_to(c, aligned_edge=UP).shift(UP * 0)
    front.move_to([c[0], c[1] - r * K / 2, 0])
    back = DashedVMobject(Arc(radius=r, start_angle=0, angle=PI, stroke_color=color, stroke_width=sw - 1).stretch(K, 1), num_dashes=14)
    back.move_to([c[0], c[1] + r * K / 2, 0])
    back.set_stroke(opacity=0.55)
    return VGroup(front, back)


def cylinder(r, h, base=(0, 0), color=SKY, fill=None, op=0.18, top=True, label=None):
    """Upright cylinder; base = centre of bottom face. Returns VGroup with attrs top_c, bot_c, r."""
    fill = fill or color
    bx, by = base[0], base[1]
    b = np.array([bx, by, 0.0])
    t = b + UP * h
    body = Polygon(b + LEFT * r, t + LEFT * r, t + RIGHT * r, b + RIGHT * r, stroke_width=0, fill_color=fill, fill_opacity=op)
    lo = Arc(radius=r, start_angle=PI, angle=PI).stretch(K, 1)
    lo.move_to([bx, by - r * K / 2, 0])
    body2 = VGroup(lo.copy().set_stroke(width=0).set_fill(fill, op))
    sides = VGroup(Line(b + LEFT * r, t + LEFT * r), Line(b + RIGHT * r, t + RIGHT * r)).set_stroke(color, 3)
    bot = _ell(b, r, color, dashed_back=True)
    g = VGroup(body, body2, sides, bot)
    if top:
        g.add(_ell(t, r, color, fill=fill, op=op + 0.1))
    g.top_c, g.bot_c, g.r = t, b, r
    return g


def cone(r, h, base=(0, 0), color=AMBER, fill=None, op=0.18, down=False, show_base=True):
    """Cone with base centre at base; apex up (or down if down=True)."""
    fill = fill or color
    bx, by = base[0], base[1]
    b = np.array([bx, by, 0.0])
    a = b + (DOWN if down else UP) * h
    body = Polygon(b + LEFT * r, a, b + RIGHT * r, stroke_width=0, fill_color=fill, fill_opacity=op)
    sides = VGroup(Line(b + LEFT * r, a), Line(b + RIGHT * r, a)).set_stroke(color, 3)
    g = VGroup(body, sides)
    if show_base:
        g.add(_ell(b, r, color, dashed_back=not down, fill=fill if down else None, op=op + 0.1 if down else 0))
    g.apex, g.bot_c, g.r = a, b, r
    return g


def hemisphere(r, base=(0, 0), color=TEAL, fill=None, op=0.18, down=True, show_rim=True):
    """Hemisphere with flat face centred at base; bowl hangs down (down=True) or dome up."""
    fill = fill or color
    bx, by = base[0], base[1]
    b = np.array([bx, by, 0.0])
    arc = Arc(radius=r, start_angle=PI if down else 0, angle=PI, stroke_color=color, stroke_width=3).move_arc_center_to(b)
    body = arc.copy().set_stroke(width=0).set_fill(fill, op)
    g = VGroup(body, arc)
    if show_rim:
        g.add(_ell(b, r, color, dashed_back=down, fill=None if down else fill, op=0 if down else op + 0.1))
    g.bot_c, g.r = b, r
    return g


def sphere(r, c=(0, 0), color=LAV, op=0.2):
    cc = np.array([c[0], c[1], 0.0])
    s = Circle(radius=r, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=op).move_to(cc)
    eq = _ell(cc, r, color, sw=2, dashed_back=True)
    g = VGroup(s, eq)
    g.c, g.r = cc, r
    return g


def cuboid(w, h, d, base=(0, 0), color=GREEN, op=0.15):
    """Cuboid: front face w × h with bottom-centre at base; depth d drawn up-right."""
    bx, by = base[0], base[1]
    o = np.array([bx - w / 2, by, 0.0])
    dv = np.array([d * 0.55, d * 0.35, 0])
    A, B, C, D = o, o + RIGHT * w, o + RIGHT * w + UP * h, o + UP * h
    front = Polygon(A, B, C, D, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=op)
    topf = Polygon(D, C, C + dv, D + dv, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=op + 0.1)
    side = Polygon(B, B + dv, C + dv, C, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=op - 0.05)
    hidden = VGroup(DashedLine(A + dv, B + dv), DashedLine(A + dv, D + dv), DashedLine(A, A + dv)).set_stroke(color, 2, 0.5)
    g = VGroup(hidden, front, side, topf)
    g.top_c = (D + C) / 2 + dv / 2
    g.front_top = (D + C) / 2
    return g


def dim(p1, p2, label, color=MUTED, side=RIGHT, buff=0.25, size=22):
    """Dimension line between two points with a label."""
    p1, p2 = np.array(p1, dtype=float), np.array(p2, dtype=float)
    ln = DoubleArrow(p1, p2, buff=0, stroke_width=2, tip_length=0.14, color=color, max_tip_length_to_length_ratio=0.2)
    t = tx(label, size, color, SEMIBOLD).next_to(ln, side, buff=buff * 0.5)
    return VGroup(ln, t)


def rline(c, r, label, color=INK, size=22, up=True):
    """Radius line from centre c to the right rim, labelled above."""
    c = np.array(c, dtype=float)
    ln = Line(c, c + RIGHT * r, stroke_color=color, stroke_width=2)
    d = Dot(c, radius=0.04, color=color)
    t = tx(label, size, color, SEMIBOLD).next_to(ln, UP if up else DOWN, buff=0.06)
    return VGroup(ln, d, t)


def fbox(lines, color=TEAL, size=26, title=None, w=None):
    """Formula card: optional chip title, then rows of text/mobjects."""
    rows = VGroup(*[l if isinstance(l, Mobject) else tx(l, size, INK, SEMIBOLD) for l in lines]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    items = VGroup(chip(title, color, 22), rows).arrange(DOWN, buff=0.25, aligned_edge=LEFT) if title else rows
    bw = (w or items.width + 0.6)
    box = RoundedRectangle(width=bw, height=items.height + 0.5, corner_radius=0.18, stroke_color=color, stroke_width=3,
                           fill_color=PANEL, fill_opacity=0.92)
    items.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.3)
    return VGroup(box, items)


_LAST = [None]
_q_card0 = q_card


def q_card(*a, **k):
    g = _q_card0(*a, **k)
    _LAST[0] = g
    return g


def _card_on(scene):
    c = _LAST[0]
    if c is None:
        return None
    fam = scene.get_mobject_family_members()
    return c if any(m in fam for m in c) else None


def calc(scene, rows, narr, x=-0.6, y=1.0, size=28, buff=0.26, last_color=AMBER):
    """Reveal a left-aligned column of working lines; each row str or list (eq_row parts)."""
    ms = []
    for i, r in enumerate(rows):
        if isinstance(r, Mobject):
            ms.append(r)
        elif isinstance(r, (list, tuple)):
            ms.append(eq_row(list(r), size))
        else:
            ms.append(tx(r, size, last_color if (i == len(rows) - 1 and last_color) else INK, BOLD if i == len(rows) - 1 else SEMIBOLD))
    col = VGroup(*ms).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    c = _card_on(scene)
    if c is not None:
        y = min(y, c.get_bottom()[1] - 0.3)
    col.align_to([x, 0, 0], LEFT).shift(UP * (y - col.get_top()[1]))
    if col.get_right()[0] > 6.9:
        col.scale_to_fit_width(6.9 - x).align_to([x, 0, 0], LEFT).shift(UP * (y - col.get_top()[1]))
    if col.get_bottom()[1] < -2.75:
        col.scale_to_fit_height(y + 2.75).align_to([x, 0, 0], LEFT).shift(UP * (y - col.get_top()[1]))
    for m, n in zip(col, narr):
        if n:
            with scene.say(n):
                scene.play(FadeIn(m, shift=UP * 0.15), run_time=0.45)
        else:
            scene.play(FadeIn(m, shift=UP * 0.15), run_time=0.45)
            scene.wait(0.3)
    return col


def mcq2(tag, question, options, color=AMBER, y=1.4, size=26, qsize=28):
    """MCQ card with options in a 2 × 2 grid sized to the text. Works with mark_option/show_mcq."""
    t = chip(tag, color, 20)
    import textwrap as _tw
    ql = VGroup(*[tx(l, qsize, INK, SEMIBOLD) for l in _tw.wrap(question, 62)]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    opts = VGroup()
    for L, o in zip("ABCD", options):
        lt = tx(f"({L})", 20, MUTED, BOLD)
        ot = o if isinstance(o, Mobject) else tx(o, size, INK, BOLD)
        inner = VGroup(lt, ot).arrange(RIGHT, buff=0.2)
        b = RoundedRectangle(corner_radius=0.16, width=max(2.6, inner.width + 0.6), height=max(0.75, inner.height + 0.3),
                             stroke_color=DIM, stroke_width=2, fill_color=PANEL, fill_opacity=1)
        inner.move_to(b)
        opts.add(VGroup(b, lt, ot))
    wmax = max(o[0].width for o in opts)
    for o in opts:
        o[0].stretch_to_fit_width(wmax)
        VGroup(o[1], o[2]).move_to(o[0]).align_to(o[0], LEFT).shift(RIGHT * 0.3)
    if 2 * wmax + 0.4 < 12.6 and wmax > 2.9:
        opts.arrange_in_grid(2, 2, buff=(0.4, 0.25))
    elif wmax <= 2.9:
        opts.arrange(RIGHT, buff=0.3)
    else:
        opts.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    g = VGroup(t, ql, opts).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    if g.width > 12.8:
        g.scale_to_fit_width(12.8)
    g.move_to([0, y, 0])
    return g
