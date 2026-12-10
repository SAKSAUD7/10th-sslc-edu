"""ACE shared visual style for Karnataka SSLC maths videos (Manim CE).

Every video folder has narration.json + timing.json made by narr.py.
Set the env var ACE_DIR to that folder before rendering.
"""
from manim import *
import json, os, numpy as np

ACE_DIR = os.environ.get("ACE_DIR", ".")
T = json.load(open(os.path.join(ACE_DIR, "timing.json")))
TAG = os.environ.get("ACE_TAG", "Class 10 Maths  ·  Ch 1  Real Numbers")
TAIL = 0.8

BG = "#0B1026"
INK = "#F1F5F9"
MUTED = "#94A3B8"
TEAL = "#2EC4B6"
AMBER = "#FFB703"
CORAL = "#FF6B6B"
LAV = "#A78BFA"
SKY = "#4CB8D9"
GREEN = "#6EE7B7"
PANEL = "#141B3A"
PANEL2 = "#1C2550"
FONT = "Inter"

config.background_color = BG


def tx(s, size=36, color=INK, weight=MEDIUM, **kw):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def mt(*s, size=48, color=INK, **kw):
    m = MathTex(*s, font_size=size, color=color, **kw)
    return m


def para(lines, size=30, color=INK, weight=MEDIUM, buff=0.18, align=LEFT):
    g = VGroup(*[tx(l, size, color, weight) for l in lines]).arrange(DOWN, buff=buff, aligned_edge=align)
    return g


def card(w, h, color=TEAL, fill=PANEL, op=0.96, r=0.22, sw=2.5):
    return RoundedRectangle(corner_radius=r, width=w, height=h, stroke_color=color, stroke_width=sw,
                            fill_color=fill, fill_opacity=op)


def boxed(m, color=TEAL, pad=0.35, fill=PANEL, sw=2.5):
    c = card(m.width + 2 * pad, m.height + 2 * pad, color, fill, sw=sw).move_to(m)
    return VGroup(c, m)


def chip(s, color=AMBER, size=22, txt=BG):
    t = tx(s, size, txt, BOLD)
    b = RoundedRectangle(corner_radius=0.2, width=t.width + 0.45, height=t.height + 0.28, stroke_width=0,
                         fill_color=color, fill_opacity=1)
    t.move_to(b)
    return VGroup(b, t)


def node(n, color=INK, r=None, size=34, ring=None, fill=PANEL):
    t = mt(str(n), size=size, color=color) if not isinstance(n, Mobject) else n
    w = max(t.width + 0.42, 0.72)
    h = 0.66
    b = RoundedRectangle(corner_radius=0.2 if ring is None else h / 2, width=w, height=h,
                         stroke_color=ring or MUTED, stroke_width=2.5, fill_color=fill, fill_opacity=1)
    t.move_to(b)
    return VGroup(b, t)


def pnode(p, size=34):
    """a prime leaf: amber circle"""
    t = mt(str(p), size=size, color=BG)
    c = Circle(radius=max(0.34, t.width / 2 + 0.16), stroke_width=0, fill_color=AMBER, fill_opacity=1)
    glow = Circle(radius=c.radius + 0.09, stroke_color=AMBER, stroke_width=6, stroke_opacity=0.25)
    t.move_to(c)
    return VGroup(glow, c, t)


def tick_mark(color=TEAL, s=0.5):
    return VMobject(stroke_color=color, stroke_width=10).set_points_as_corners(
        [[-0.5, 0, 0], [-0.15, -0.35, 0], [0.55, 0.45, 0]]).scale(s)


def cross_mark(color=CORAL, s=0.4):
    return VGroup(Line([-0.5, -0.5, 0], [0.5, 0.5, 0]), Line([-0.5, 0.5, 0], [0.5, -0.5, 0])).set_stroke(
        color, 10).scale(s)


def ace_logo(scale=1.0):
    a = tx("ACE", 30, INK, HEAVY)
    a.set_color_by_gradient(TEAL, LAV)
    bar = RoundedRectangle(corner_radius=0.03, width=a.width, height=0.06, stroke_width=0,
                           fill_opacity=1).set_color_by_gradient(TEAL, LAV)
    bar.next_to(a, DOWN, buff=0.06)
    return VGroup(a, bar).scale(scale)


def exam_badge(src, marks=None, color=CORAL):
    s = src if marks is None else f"{src}  ·  {marks}"
    return chip(s, color, 22, BG)


class Base(Scene):
    sid = ""

    def m(self, i):
        return T[self.sid]["marks"][i][1]

    def mend(self, i):
        mk = T[self.sid]["marks"][i]
        return mk[1] + mk[2]

    def sync(self, t):
        if t > self.time + 1e-3:
            self.wait(t - self.time)

    def at(self, i, off=0.0):
        self.sync(self.m(i) + off)

    def clear_stage(self, rt=0.6, keep=()):
        out = [m for m in self.mobjects if not getattr(m, "_keep", False) and m not in keep]
        if out:
            self.play(*[FadeOut(m) for m in out], run_time=rt)

    def finish(self):
        self.sync(T[self.sid]["dur"] + 0.05)
        self.clear_stage(0.6)
        self.sync(T[self.sid]["dur"] + TAIL)

    def backdrop(self, tag=True):
        blobs = VGroup()
        for c, pos, r in [(TEAL, [-5.5, 2.6, 0], 3.2), (LAV, [5.8, -2.4, 0], 3.6), (AMBER, [4.5, 3.4, 0], 1.8)]:
            for k in range(6):
                blobs.add(Circle(radius=r * (1 - k * 0.14), stroke_width=0,
                                 fill_color=c, fill_opacity=0.018 + k * 0.006).move_to(pos))
        dots = VGroup(*[Dot([x, y, 0], radius=0.012, color="#2A3563")
                        for x in np.arange(-7, 7.01, 0.5) for y in np.arange(-4, 4.01, 0.5)])
        logo = ace_logo(0.85).to_corner(UL, buff=0.32)
        items = [VGroup(dots, blobs), logo]
        if tag:
            items.append(tx(TAG, 18, MUTED).to_corner(UR, buff=0.4))
        for m in items:
            m._keep = True
        self.add(*items)

    def heading(self, s, color=INK, size=40, sub=None):
        h = tx(s, size, color, BOLD).to_edge(UP, buff=0.95)
        g = VGroup(h)
        if sub:
            g.add(tx(sub, 24, MUTED).next_to(h, DOWN, buff=0.15))
        return g


def isprime(v):
    return v > 1 and all(v % d for d in range(2, int(v ** 0.5) + 1))


def tree_down(n, steps, top=(0, 2.4, 0), dy=0.82, dx=0.75, size=32):
    """Lopsided factor tree: at each step split current composite into (prime, quotient).
    steps: list of primes in order. Returns list of (edgeL, edgeR, primeNode, quotNode) plus root."""
    root = node(n, size=size).move_to(top)
    cur = root
    val = n
    out = []
    for p in steps:
        val //= p
        pos = cur.get_center()
        pn = pnode(p, size=size - 4).move_to(pos + np.array([-dx, -dy, 0]))
        qn = (pnode(val, size=size - 4) if isprime(val) else node(val, size=size)) \
            .move_to(pos + np.array([dx, -dy, 0]))
        eL = Line(cur.get_bottom(), pn.get_top(), stroke_color=MUTED, stroke_width=3, buff=0.04)
        eR = Line(cur.get_bottom(), qn.get_top(), stroke_color=MUTED, stroke_width=3, buff=0.04)
        out.append([eL, eR, pn, qn])
        cur = qn
    return root, out


def qcard(tex_lines, badge, width=11.5, y=1.55, size=36, bcolor=CORAL):
    """Question slip: exam badge + question text (LaTeX) in a card."""
    body = VGroup(*[Tex(r"\mbox{" + l + "}", font_size=size, color=INK) for l in tex_lines]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    c = card(max(width, body.width + 0.8), body.height + 0.8, LAV, PANEL)
    body.move_to(c)
    g = VGroup(c, body).move_to([0, y, 0])
    b = exam_badge(badge, color=bcolor).next_to(g, UP, buff=0.18, aligned_edge=LEFT)
    return VGroup(b, g)


def ptable(nums, primes, exps, center=(0, 0, 0), cw=1.5, rh=0.72, lw=1.7, size=40):
    """Prime-power table. exps[i][j] = exponent of primes[j] in nums[i].
    Returns dict: grid (lines+bg), head (prime chips), labels, cells[i][j], all."""
    nr, nc = len(nums), len(primes)
    W = lw + nc * cw
    H = (nr + 1) * rh
    bg = card(W + 0.2, H + 0.2, "#2A3563", PANEL, r=0.18, sw=2)
    x0 = -W / 2
    y0 = H / 2
    head = VGroup()
    for j, p in enumerate(primes):
        head.add(pnode(p, 30).scale(0.85).move_to([x0 + lw + (j + 0.5) * cw, y0 - rh / 2, 0]))
    labels = VGroup()
    cells = []
    for i, n in enumerate(nums):
        y = y0 - (i + 1.5) * rh
        labels.add(mt(str(n), size=size, color=INK).move_to([x0 + lw / 2, y, 0]))
        row = []
        for j, p in enumerate(primes):
            e = exps[i][j]
            if e == 0:
                m = mt(r"-", size=size, color=MUTED)
            elif e == 1:
                m = mt(f"{p}^1", size=size, color=INK)
            else:
                m = mt(f"{p}^{e}", size=size, color=INK)
            m.move_to([x0 + lw + (j + 0.5) * cw, y, 0])
            row.append(m)
        cells.append(row)
    lines = VGroup(Line([x0, y0 - rh, 0], [x0 + W, y0 - rh, 0], stroke_color="#2A3563", stroke_width=2),
                   Line([x0 + lw, y0, 0], [x0 + lw, y0 - H, 0], stroke_color="#2A3563", stroke_width=2))
    allg = VGroup(bg, lines, head, labels, *[VGroup(*r) for r in cells])
    allg.move_to(center)
    return dict(bg=bg, lines=lines, head=head, labels=labels, cells=cells, all=allg)


def fact_line(n, tex, size=44, ncol=INK):
    m = mt(f"{n}", "=", tex, size=size)
    m[0].set_color(ncol)
    return m
