"""Shared helpers for Chapter 14 (Probability) ACE videos."""
import os
os.environ.setdefault("ACE_CH_TAG", "Ch 14  ·  Probability")
import sys
sys.path.insert(0, "/tmp/ace")
from ace import *

_QB = [9.0]
_show_q = show_q


def show_q(scene, g, line, think=0):
    _QB[0] = g.get_bottom()[1]
    return _show_q(scene, g, line, think)


def solve_block(scene, lines, narr, x=-6.2, y=0.4, size=32, hl_last=True):
    y = min(y, _QB[0] - 0.3)
    _QB[0] = 9.0
    g = steps_col(lines, x=x, y=y, size=size, hl={len(lines) - 1} if hl_last else set())
    for l, n in zip(g, narr):
        if n:
            with scene.say(n):
                scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
        else:
            scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
            scene.wait(0.4)
    return g


def coin(face="H", r=0.55, color=AMBER):
    c = Circle(radius=r, stroke_color="#B8860B", stroke_width=4, fill_color=color, fill_opacity=1)
    ring = Circle(radius=r * 0.8, stroke_color="#B8860B", stroke_width=2, stroke_opacity=0.6)
    t = tx(face, int(r * 70), BG, HEAVY).move_to(c)
    return VGroup(c, ring, t)


PIPS = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)],
        5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}


def die(n, s=0.9, color=INK, pip=BG):
    b = RoundedRectangle(corner_radius=s * 0.18, width=s, height=s, stroke_color=MUTED, stroke_width=2,
                         fill_color=color, fill_opacity=1)
    dots = VGroup(*[Dot([x * s * 0.27, y * s * 0.27, 0], radius=s * 0.075, color=pip) for x, y in PIPS[n]])
    return VGroup(b, dots.move_to(b.get_center()))


def ball(color, r=0.28):
    return Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=1).set_sheen(-0.4, DR)


def frac_eq(lhs, n, d, size=40, color=INK, rhs=None):
    """'lhs = n/d [= rhs]' as a row."""
    parts = [tx(lhs + "  =", size, color, BOLD), frac(n, d, size, color)]
    if rhs is not None:
        parts += [tx("=", size, color, BOLD), rhs if isinstance(rhs, Mobject) else tx(str(rhs), size, AMBER, BOLD)]
    return VGroup(*parts).arrange(RIGHT, buff=0.25)


def p_formula(size=40):
    lab = tx("P(E)  =", size, INK, BOLD)
    f = frac("number of outcomes favourable to E", "number of all possible outcomes", int(size * 0.7), INK)
    f[0].set_color(GREEN)
    f[2].set_color(SKY)
    return VGroup(lab, f).arrange(RIGHT, buff=0.3)


def answer_rows(scene, ans, line, title="Answers"):
    hd = tx(title, 40, GREEN, BOLD).move_to([0, 2.6, 0])
    rows = VGroup(*[VGroup(chip(r, PANEL2, 18, AMBER, h=0.5), tx(a, 27, INK, SEMIBOLD)).arrange(RIGHT, buff=0.35) for r, a in ans])
    rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT)
    if rows.height > 4.8:
        rows.scale_to_fit_height(4.8)
    rows.move_to([0, -0.2, 0])
    with scene.say(line):
        scene.play(FadeIn(hd), run_time=0.4)
        scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.5), run_time=min(7, 1.0 * len(ans)))
    scene.wait(2)
