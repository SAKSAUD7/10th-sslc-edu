"""Shared helpers for Chapter 11 (Areas Related to Circles) ACE videos."""
import os
import sys
sys.path.insert(0, "/tmp/ace/c12")
from p12 import *            # noqa  (p12 -> p13 -> p14 -> ace)
from p12 import _QB, _ell    # noqa
import ace as _ace
_ace.CH_TAG = os.environ["ACE_CH_TAG"] = "Ch 11  ·  Areas Related to Circles"


def sector(c, r, a0, theta, color=AMBER, op=0.35, sw=3):
    """Filled sector at centre c, radius r, from angle a0 (deg) sweeping theta (deg). Returns VGroup(fill, r1, r2, arc)."""
    c = np.array([c[0], c[1], 0.0])
    a0r, tr = a0 * DEGREES, theta * DEGREES
    fill = AnnularSector(inner_radius=0, outer_radius=r, angle=tr, start_angle=a0r, fill_opacity=op, color=color).shift(c)
    p1 = c + r * np.array([np.cos(a0r), np.sin(a0r), 0])
    p2 = c + r * np.array([np.cos(a0r + tr), np.sin(a0r + tr), 0])
    r1 = Line(c, p1, stroke_color=color, stroke_width=sw)
    r2 = Line(c, p2, stroke_color=color, stroke_width=sw)
    arc = Arc(radius=r, start_angle=a0r, angle=tr, stroke_color=color, stroke_width=sw + 1).shift(c)
    g = VGroup(fill, r1, r2, arc)
    g.c, g.p1, g.p2, g.r = c, p1, p2, r
    return g


def segment(c, r, a0, theta, color=CORAL, op=0.45):
    """Filled minor segment cut off by the chord between angles a0 and a0+theta."""
    c = np.array([c[0], c[1], 0.0])
    a0r, tr = a0 * DEGREES, theta * DEGREES
    pts = [c + r * np.array([np.cos(a0r + tr * k / 40), np.sin(a0r + tr * k / 40), 0]) for k in range(41)]
    poly = Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=op)
    chord = Line(pts[0], pts[-1], stroke_color=color, stroke_width=3)
    g = VGroup(poly, chord)
    g.p1, g.p2 = pts[0], pts[-1]
    return g


def circ(c, r, color=SKY, sw=3, op=0.0):
    return Circle(radius=r, stroke_color=color, stroke_width=sw, fill_color=color, fill_opacity=op).move_to([c[0], c[1], 0])


def angle_mark(c, a0, theta, label, r=0.45, color=INK, size=22):
    c = np.array([c[0], c[1], 0.0])
    a = Arc(radius=r, start_angle=a0 * DEGREES, angle=theta * DEGREES, stroke_color=color, stroke_width=2).shift(c)
    mid = (a0 + theta / 2) * DEGREES
    t = tx(label, size, color, SEMIBOLD).move_to(c + (r + 0.32) * np.array([np.cos(mid), np.sin(mid), 0]))
    return VGroup(a, t)


def lab(s, p, d=UP, size=22, color=INK, buff=0.12):
    return tx(s, size, color, SEMIBOLD).next_to(np.array([p[0], p[1], 0.0]), d, buff=buff)
