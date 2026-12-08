"""Shared helpers for Chapter 10 (Circles) ACE videos."""
import os
import sys
sys.path.insert(0, "/tmp/ace/c11")
from p11 import *            # noqa  (p11 -> p12 -> p13 -> p14 -> ace)
from p11 import _QB, _ell    # noqa
import ace as _ace
_ace.CH_TAG = os.environ["ACE_CH_TAG"] = "Ch 10  ·  Circles"


def V(x, y):
    return np.array([float(x), float(y), 0.0])


def on_c(c, r, ang):
    """Point on circle centre c (tuple/array), radius r, at angle ang (deg)."""
    a = ang * DEGREES
    return V(c[0], c[1]) + r * np.array([np.cos(a), np.sin(a), 0])


def tangent_at(c, r, ang, L=2.0, color=AMBER, sw=4):
    """Tangent line at the point at angle ang, half-length L each side."""
    p = on_c(c, r, ang)
    a = ang * DEGREES
    d = np.array([-np.sin(a), np.cos(a), 0])
    return Line(p - L * d, p + L * d, stroke_color=color, stroke_width=sw)


def touch_points(c, r, P):
    """Points of contact of the two tangents from external point P."""
    c = V(c[0], c[1])
    P = V(P[0], P[1])
    v = P - c
    d = np.linalg.norm(v)
    b = np.arctan2(v[1], v[0])
    f = np.arccos(r / d)
    return (c + r * np.array([np.cos(b + f), np.sin(b + f), 0]),
            c + r * np.array([np.cos(b - f), np.sin(b - f), 0]))


def rt(vertex, p1, p2, s=0.2, color=INK):
    """Right-angle marker at vertex between directions to p1 and p2."""
    u1 = (p1 - vertex) / np.linalg.norm(p1 - vertex)
    u2 = (p2 - vertex) / np.linalg.norm(p2 - vertex)
    a, b, cc = vertex + s * u1, vertex + s * (u1 + u2), vertex + s * u2
    return VMobject(stroke_color=color, stroke_width=2).set_points_as_corners([a, b, cc])


def dot(p, color=INK, r=0.06):
    return Dot(p, radius=r, color=color)


def seg(a, b, color=INK, sw=3):
    return Line(a, b, stroke_color=color, stroke_width=sw)


def proof(scene, rows, lines, x=-1.0, y=1.4, size=24, rx=None, buff=0.42):
    """rows: list of (statement, reason). Reason shown in MUTED at column rx. Narrates one line per row."""
    if rx is None:
        rx = x + 4.3
    out = VGroup()
    for i, ((st, rs), ln) in enumerate(zip(rows, lines)):
        yy = y - i * buff
        s = tx(st, size, INK, SEMIBOLD)
        s.move_to([x, yy, 0], aligned_edge=LEFT)
        g = VGroup(s)
        if rs:
            r = tx("(" + rs + ")", size - 4, MUTED, MEDIUM)
            r.move_to([max(rx, s.get_right()[0] + 0.3), yy, 0], aligned_edge=LEFT)
            g.add(r)
        if g.get_right()[0] > 6.9:
            g.scale_to_fit_width(6.9 - x).move_to([x, yy, 0], aligned_edge=LEFT)
        out.add(g)
        if ln:
            with scene.say(ln):
                scene.play(FadeIn(g, shift=RIGHT * 0.2), run_time=0.5)
        else:
            scene.play(FadeIn(g, shift=RIGHT * 0.2), run_time=0.5)
    return out


def tang_poly(c, r, angs):
    """Vertices of the polygon whose sides touch the circle at the given angles (deg, increasing)."""
    O = V(c[0], c[1])
    vs = []
    n = len(angs)
    for i in range(n):
        a1, a2 = angs[i], angs[(i + 1) % n]
        if a2 <= a1:
            a2 += 360
        m = (a1 + a2) / 2 * DEGREES
        h = (a2 - a1) / 2 * DEGREES
        vs.append(O + r / np.cos(h) * np.array([np.cos(m), np.sin(m), 0]))
    return vs
