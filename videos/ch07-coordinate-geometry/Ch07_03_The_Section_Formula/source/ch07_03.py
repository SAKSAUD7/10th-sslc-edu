from ace_style import *


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def story(self, lines, badge, y=2.2, size=30, color=CORAL):
    qc = qcard(lines, badge, y=y, size=size, bcolor=color)
    if qc.width > 11.4:
        qc.scale_to_fit_width(11.4)
    qc.shift(UP * (y - qc[1].get_center()[1]))
    self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
    return qc


def col(lines, x, y, size=40, color=INK, buff=0.3):
    g = VGroup(*[mt(l, size=size, color=color) for l in lines]).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    g.align_to([x, 0, 0], LEFT).align_to([0, y, 0], UP)
    return g


def answer(s, y=-3.05, color=TEAL, size=28, extra=None):
    items = [chip(s, color, size)]
    if extra is not None:
        items = [extra, tick_mark(TEAL, 0.26)] + items
    return VGroup(*items).arrange(RIGHT, buff=0.35).move_to([0, y, 0])


def write_lines(self, g, rt=0.9):
    for m in g:
        self.play(Write(m), run_time=rt)




# ---------- geometry helpers ----------
def P(x, y):
    return np.array([x, y, 0.0])


def lab(s, p, d, color=INK, size=30, buff=0.12):
    return mt(s, size=size, color=color).next_to(p, d, buff=buff)


def seg(p, q, color=INK, sw=4):
    return Line(p, q, color=color, stroke_width=sw)


def parmark(p, q, color=AMBER, n=1, at=0.5):
    u = (q - p) / np.linalg.norm(q - p)
    v = np.array([-u[1], u[0], 0])
    g = VGroup()
    mid = p + (q - p) * at
    for k in range(n):
        c = mid + u * (k - (n - 1) / 2) * 0.18
        g.add(VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(
            [c - u * 0.1 + v * 0.11, c + u * 0.06, c - u * 0.1 - v * 0.11]))
    return g


def side_lab(s, p, q, color=INK, size=28, off=0.32, flip=False):
    u = (q - p) / np.linalg.norm(q - p)
    v = np.array([-u[1], u[0], 0])
    if flip:
        v = -v
    return mt(s, size=size, color=color).move_to((p + q) / 2 + v * off)


def dot(p, color=INK):
    return Dot(p, radius=0.06, color=color)


def ans_left(s, y=-3.15, color=TEAL, size=28):
    a = VGroup(tick_mark(TEAL, 0.26), chip(s, color, size)).arrange(RIGHT, buff=0.3)
    return a.align_to([-6.2, 0, 0], LEFT).set_y(y)


def mcq(self, q, opts, badge, y=2.0, size=30, color=CORAL):
    lines = (q if isinstance(q, list) else [q]) + opts
    return story(self, lines, badge, y=y, size=size, color=color)


def photo(w, h, color=SKY):
    fr = Rectangle(width=w, height=h, stroke_color=INK, stroke_width=3, fill_color=PANEL2, fill_opacity=1)
    s = w / 2
    mtn = Polygon([-0.9 * s, -0.5 * h, 0], [-0.25 * s, 0.15 * h, 0], [0.1 * s, -0.15 * h, 0], [0.45 * s, 0.25 * h, 0],
                  [0.95 * s, -0.5 * h, 0], stroke_width=0, fill_color=color, fill_opacity=0.9)
    sun = Circle(radius=0.12 * h, stroke_width=0, fill_color=AMBER, fill_opacity=1).move_to([-0.5 * s, 0.28 * h, 0])
    g = VGroup(fr, mtn, sun)
    return g


def eq_tri(c, r, color):
    return RegularPolygon(3, radius=r, stroke_color=color, stroke_width=4).move_to(c)


class Plane:
    """simple coordinate plane: grid, axes, tick labels"""
    def __init__(self, xmin, xmax, ymin, ymax, unit=0.5, center=(3.6, -0.8), step=1, lstep=None, labels=True, lsize=18):
        self.u = unit
        cx = (xmin + xmax) / 2
        cy = (ymin + ymax) / 2
        self.o = P(center[0] - cx * unit, center[1] - cy * unit)
        lstep = lstep or step
        g = VGroup()
        for x in np.arange(xmin, xmax + 1e-6, step):
            g.add(Line(self.c(x, ymin), self.c(x, ymax), color="#26305E", stroke_width=1.2))
        for y in np.arange(ymin, ymax + 1e-6, step):
            g.add(Line(self.c(xmin, y), self.c(xmax, y), color="#26305E", stroke_width=1.2))
        ax = VGroup(Arrow(self.c(xmin - 0.4 * step, 0), self.c(xmax + 0.6 * step, 0), buff=0, color=MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.03, tip_length=0.15),
                    Arrow(self.c(0, ymin - 0.4 * step), self.c(0, ymax + 0.6 * step), buff=0, color=MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.03, tip_length=0.15))
        lab_ = VGroup(mt("x", size=24, color=MUTED).next_to(self.c(xmax + 0.6 * step, 0), DOWN, buff=0.1),
                      mt("y", size=24, color=MUTED).next_to(self.c(0, ymax + 0.6 * step), LEFT, buff=0.1))
        nums = VGroup()
        if labels:
            for x in np.arange(xmin, xmax + 1e-6, lstep):
                if abs(x) > 1e-6:
                    nums.add(mt(f"{x:g}", size=lsize, color=MUTED).next_to(self.c(x, 0), DOWN, buff=0.08))
            for y in np.arange(ymin, ymax + 1e-6, lstep):
                if abs(y) > 1e-6:
                    nums.add(mt(f"{y:g}", size=lsize, color=MUTED).next_to(self.c(0, y), LEFT, buff=0.08))
            nums.add(mt("O", size=lsize, color=MUTED).next_to(self.c(0, 0), DL, buff=0.05))
        self.grid, self.axes, self.nums = g, VGroup(ax, lab_), nums
        self.all = VGroup(g, self.axes, nums)

    def c(self, x, y):
        return self.o + P(x * self.u, y * self.u)

    def pt(self, x, y, name=None, color=AMBER, d=UR, size=26):
        p = self.c(x, y)
        g = VGroup(Dot(p, radius=0.07, color=color))
        if name:
            g.add(mt(name, size=size, color=color).next_to(p, d, buff=0.1))
        return g


def legs(pl, a, b, ca=TEAL, cb=LAV, la=None, lb=None, size=24):
    """right-angle legs from point a=(x1,y1) to b=(x2,y2): horizontal then vertical"""
    A_, T_p, B_ = pl.c(*a), pl.c(b[0], a[1]), pl.c(*b)
    g = VGroup(DashedLine(A_, T_p, color=ca, stroke_width=3), DashedLine(T_p, B_, color=cb, stroke_width=3))
    if la:
        g.add(mt(la, size=size, color=ca).next_to((A_ + T_p) / 2, DOWN if b[1] >= a[1] else UP, buff=0.1))
    if lb:
        g.add(mt(lb, size=size, color=cb).next_to((T_p + B_) / 2, RIGHT if b[0] >= a[0] else LEFT, buff=0.1))
    return g


def work(self, lines, x=-6.2, y=1.0, size=36, color=INK, rt=0.85, buff=0.3):
    g = col(lines, x, y, size=size, color=color, buff=buff)
    write_lines(self, g, rt)
    return g


def plot_pts(self, pl, pts, color=AMBER, rt=0.6):
    g = VGroup(*[pl.pt(x, y, n, color, d) for x, y, n, d in pts])
    self.play(LaggedStart(*[FadeIn(m, scale=1.5) for m in g], lag_ratio=0.25), run_time=rt)
    return g


SF = r"\left(\frac{m_1x_2 + m_2x_1}{m_1 + m_2},\ \frac{m_1y_2 + m_2y_1}{m_1 + m_2}\right)"


def qline(self, badge, text, color=CORAL, size=30):
    b = exam_badge(badge, color=color).align_to([-6.2, 0, 0], LEFT).set_y(2.5)
    q = T_(text, size).align_to([-6.2, 0, 0], LEFT).set_y(1.95)
    if q.width > 12.8:
        q.scale_to_fit_width(12.8).align_to([-6.2, 0, 0], LEFT)
    self.play(FadeIn(b), Write(q), run_time=0.9)
    return VGroup(b, q)


def seg_split(A, B, m1, m2, ca=TEAL, cb=AMBER):
    Pp = A + (B - A) * m1 / (m1 + m2)
    return VGroup(Line(A, Pp, color=ca, stroke_width=7), Line(Pp, B, color=cb, stroke_width=7),
                  Dot(A, radius=0.08), Dot(B, radius=0.08), Dot(Pp, radius=0.1, color=INK)), Pp


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        A, B = P(-5.0, -2.0), P(4.6, 2.0)
        road = Line(A, B, color=MUTED, stroke_width=5)
        ta = VGroup(Dot(A, radius=0.12, color=TEAL), tx("town A", 26, TEAL, SEMIBOLD).next_to(A, DOWN, buff=0.15))
        tb = VGroup(Dot(B, radius=0.12, color=AMBER), tx("town B", 26, AMBER, SEMIBOLD).next_to(B, UP, buff=0.15))
        self.play(Create(road), FadeIn(ta), FadeIn(tb), run_time=0.8)
        Pp = A + (B - A) / 3
        tower = VGroup(Line(Pp, Pp + UP * 1.0, color=LAV, stroke_width=6), Triangle(color=LAV, fill_opacity=1).scale(0.12).move_to(Pp + UP * 1.05))
        l1 = mt("d", size=34, color=TEAL).next_to((A + Pp) / 2, DR, buff=0.1)
        l2 = mt("2d", size=34, color=AMBER).next_to((Pp + B) / 2, DR, buff=0.1)
        self.play(GrowFromEdge(tower, DOWN), run_time=0.6)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.5)
        q = mt("P = ?", size=44, color=LAV).next_to(tower, UL, buff=0.2)
        self.play(Write(q), run_time=0.5)
        self.at(1)
        self.clear_stage(0.5)
        c = chip("Section formula: 7 of 12 SSLC papers", TEAL, 30).move_to([0, 0.3, 0])
        self.play(FadeIn(c, scale=0.85), run_time=0.6)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Coordinate Geometry", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("The Section Formula", 44, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 7  ·  Video 3", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        A, B = P(-5, 1.2), P(5, 1.2)
        g, Pp = seg_split(A, B, 2, 3)
        labs = VGroup(mt("A", size=34).next_to(A, UP), mt("B", size=34).next_to(B, UP), mt("P", size=34).next_to(Pp, UP),
                      mt("m_1", size=34, color=TEAL).next_to((A + Pp) / 2, DOWN), mt("m_2", size=34, color=AMBER).next_to((Pp + B) / 2, DOWN))
        self.play(Create(g), FadeIn(labs), run_time=1.0)
        d = mt(r"\frac{PA}{PB} = \frac{m_1}{m_2}", size=44).move_to([0, 2.5, 0])
        self.play(Write(d), run_time=0.8)
        self.at(1)
        A2, B2 = P(-5, -1.0), P(5, -1.0)
        g1, P1 = seg_split(A2, B2, 1, 2)
        t1 = VGroup(*[Line(A2 + (B2 - A2) * k / 3 + UP * 0.15, A2 + (B2 - A2) * k / 3 + DOWN * 0.15, color=MUTED, stroke_width=3) for k in range(1, 3)])
        c1 = mt("1 : 2", size=34, color=TEAL).next_to(A2, LEFT, buff=0.3)
        A3, B3 = P(-5, -2.6), P(5, -2.6)
        g3, P3 = seg_split(A3, B3, 3, 1)
        t3 = VGroup(*[Line(A3 + (B3 - A3) * k / 4 + UP * 0.15, A3 + (B3 - A3) * k / 4 + DOWN * 0.15, color=MUTED, stroke_width=3) for k in range(1, 4)])
        c3 = mt("3 : 1", size=34, color=TEAL).next_to(A3, LEFT, buff=0.3)
        self.play(Create(g1), FadeIn(t1), FadeIn(c1), run_time=0.8)
        self.play(Create(g3), FadeIn(t3), FadeIn(c3), run_time=0.8)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        pl = Plane(0, 10, 0, 7, 0.55, center=(3.8, -0.4), labels=False)
        self.play(FadeIn(VGroup(pl.grid, pl.axes)), run_time=0.5)
        a, b = (1.5, 1.5), (9, 6.5)
        p = (1.5 + 0.4 * 7.5, 1.5 + 0.4 * 5)
        A, Pp, B = pl.c(*a), pl.c(*p), pl.c(*b)
        Q, C = pl.c(p[0], a[1]), pl.c(b[0], p[1])
        main = VGroup(Line(A, B, color=INK, stroke_width=4), *[Dot(x, radius=0.08, color=c) for x, c in [(A, TEAL), (Pp, INK), (B, AMBER)]],
                      mt(r"A(x_1, y_1)", size=26, color=TEAL).next_to(A, DOWN, buff=0.15), mt(r"P(x, y)", size=26).next_to(Pp, UL, buff=0.08),
                      mt(r"B(x_2, y_2)", size=26, color=AMBER).next_to(B, UP, buff=0.12))
        self.play(FadeIn(main), run_time=0.7)
        t1 = Polygon(A, Q, Pp, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.25)
        t2 = Polygon(Pp, C, B, stroke_color=AMBER, stroke_width=3, fill_color=AMBER, fill_opacity=0.25)
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.7)
        aa = chip("similar (AA)", LAV, 22).move_to([3.8, 2.6, 0])
        self.play(FadeIn(aa), run_time=0.4)
        self.at(1)
        l1 = mt("x - x_1", size=24, color=TEAL).next_to(Line(A, Q), DOWN, buff=0.08)
        l2 = mt("x_2 - x", size=24, color=AMBER).next_to(Line(Pp, C), DOWN, buff=0.08)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.5)
        e1 = mt(r"\frac{x - x_1}{x_2 - x} = \frac{m_1}{m_2}", size=40).align_to([-6.2, 0, 0], LEFT).set_y(2.0)
        e2 = mt(r"x = \frac{m_1x_2 + m_2x_1}{m_1 + m_2}", size=40, color=TEAL).align_to([-6.2, 0, 0], LEFT).set_y(0.6)
        self.play(Write(e1), run_time=0.9)
        self.play(Write(e2), run_time=0.9)
        self.at(2)
        f = mt(r"P = " + SF, size=36, color=AMBER)
        fb = boxed(f, AMBER, 0.25).align_to([-6.4, 0, 0], LEFT).set_y(-1.9)
        hd = chip("section formula", AMBER, 22).next_to(fb, UP, buff=0.12, aligned_edge=LEFT)
        self.play(FadeIn(fb[0]), Write(f), FadeIn(hd), run_time=1.1)
        cr = chip("m₁ × second point,  m₂ × first point", LAV, 22).next_to(fb, DOWN, buff=0.15, aligned_edge=LEFT)
        self.play(FadeIn(cr), run_time=0.5)
        self.finish()


def sec_work(self, m1, m2, a, b, y=1.25, size=36):
    x1, y1 = a
    x2, y2 = b
    def f(v):
        return f"({v})" if v < 0 else f"{v}"
    xs = rf"x = \frac{{{m1}\times {f(x2)} + {m2}\times {f(x1)}}}{{{m1} + {m2}}} = {frac_s(m1 * x2 + m2 * x1, m1 + m2)}"
    ys = rf"y = \frac{{{m1}\times {f(y2)} + {m2}\times {f(y1)}}}{{{m1} + {m2}}} = {frac_s(m1 * y2 + m2 * y1, m1 + m2)}"
    return xs, ys


def frac_s(n, d):
    from fractions import Fraction
    fr = Fraction(n, d)
    if fr.denominator == 1:
        return f"{fr.numerator}"
    s = "-" if fr < 0 else ""
    return rf"{s}\tfrac{{{abs(fr.numerator)}}}{{{fr.denominator}}}"


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2019 · Q21  =  SSLC 2024 · Q22 OR  =  Example 6",
              r"Find the point which divides the join of $(4, -3)$ and $(8, 5)$ in the ratio $3 : 1$ internally.")
        pl = Plane(0, 9, -4, 6, 0.42, center=(4.4, -1.2))
        self.play(FadeIn(pl.all), run_time=0.5)
        pts = plot_pts(self, pl, [(4, -3, "A", RIGHT), (8, 5, "B", RIGHT)], AMBER)
        self.play(Create(Line(pl.c(4, -3), pl.c(8, 5), color=INK, stroke_width=3)), run_time=0.4)
        mm = mt(r"m_1 = 3,\ m_2 = 1", size=34, color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(1.2)
        self.play(Write(mm), run_time=0.6)
        self.at(1)
        xs, ys = sec_work(self, 3, 1, (4, -3), (8, 5))
        g = work(self, [xs], y=0.7, size=34)
        self.at(2)
        g2 = work(self, [ys], y=g.get_bottom()[1] - 0.3, size=34)
        Pp = pl.pt(7, 3, "P(7,\\,3)", TEAL, LEFT)
        self.play(FadeIn(Pp, scale=1.5), run_time=0.4)
        a = ans_left("(7, 3)")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2022 · Q28  =  SSLC 2025 · Q29  =  Ex 7.2 Q1",
              r"Find the point which divides the join of $(-1, 7)$ and $(4, -3)$ internally in the ratio $2 : 3$.")
        pl = Plane(-2, 5, -4, 8, 0.36, center=(4.6, -1.2))
        self.play(FadeIn(pl.all), run_time=0.5)
        pts = plot_pts(self, pl, [(-1, 7, "A", LEFT), (4, -3, "B", RIGHT)], AMBER)
        self.play(Create(Line(pl.c(-1, 7), pl.c(4, -3), color=INK, stroke_width=3)), run_time=0.4)
        self.at(1)
        xs, ys = sec_work(self, 2, 3, (-1, 7), (4, -3))
        g = work(self, [xs], y=1.2, size=34)
        self.at(2)
        g2 = work(self, [ys], y=g.get_bottom()[1] - 0.3, size=34)
        Pp = pl.pt(1, 3, "P(1,\\,3)", TEAL, RIGHT)
        self.play(FadeIn(Pp, scale=1.5), run_time=0.4)
        a = ans_left("(1, 3)")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2020 · Q22 OR · 2 marks").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = T_(r"Divide the join of $(1, 6)$ and $(4, 3)$ in the ratio $1 : 2$.", 30).align_to([-6.2, 0, 0], LEFT).set_y(1.95)
        self.play(FadeIn(b), Write(q), run_time=0.8)
        xs, ys = sec_work(self, 1, 2, (1, 6), (4, 3))
        g = work(self, [xs, ys], y=1.5, size=32)
        a = ans_left("(2, 5)", y=-0.6, size=24)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.4)
        self.at(1)
        pl = Plane(0, 6, 0, 6, 0.55, center=(4.2, -0.4))
        b2 = exam_badge("SSLC 2026 · Q32 · 3 marks").move_to([4.2, 2.5, 0])
        self.play(FadeIn(pl.all), FadeIn(b2), run_time=0.6)
        pts = plot_pts(self, pl, [(2, 5, "A", UP), (5, 2, "B", RIGHT)], AMBER)
        self.play(Create(Line(pl.c(2, 5), pl.c(5, 2), color=INK, stroke_width=3)), run_time=0.4)
        rd = work(self, [r"A(2, 5),\ B(5, 2),\ 1 : 2"], y=-1.1, size=32, color=AMBER)
        self.at(2)
        xs2, ys2 = sec_work(self, 1, 2, (2, 5), (5, 2))
        g2 = work(self, [r"x = \frac{5 + 4}{3} = 3,\quad y = \frac{2 + 10}{3} = 4"], y=rd.get_bottom()[1] - 0.25, size=32, color=TEAL)
        Pp = pl.pt(3, 4, "(3,\\,4)", TEAL, UR)
        self.play(FadeIn(Pp, scale=1.5), run_time=0.4)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2023 · Q28 · 3 marks  (= Example 7)",
              r"In what ratio does the point $(-4, 6)$ divide the line segment joining $A(-6, 10)$ and $B(3, -8)$?")
        self.at(1)
        g = work(self, [r"\text{ratio } k : 1:\quad x = \frac{3k - 6}{k + 1} = -4"], y=1.3, size=36)
        self.at(2)
        g2 = work(self, [r"-4k - 4 = 3k - 6", r"7k = 2 \;\Rightarrow\; k = \tfrac{2}{7}"], y=g.get_bottom()[1] - 0.3, size=36)
        a = ans_left("2 : 7")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.at(3)
        g3 = work(self, [r"\text{check } y:\ \frac{-8k + 10}{k + 1} = \frac{54/7}{9/7} = 6 \;\checkmark"], y=g2.get_bottom()[1] - 0.3, size=34, color=TEAL)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 8 · p.108", r"Find the points of trisection of the segment joining $A(2, -2)$ and $B(-7, 4)$.", LAV)
        pl = Plane(-8, 3, -3, 5, 0.42, center=(3.9, -1.0))
        self.play(FadeIn(pl.all), run_time=0.5)
        pts = plot_pts(self, pl, [(2, -2, "A", RIGHT), (-7, 4, "B", LEFT)], AMBER)
        self.play(Create(Line(pl.c(2, -2), pl.c(-7, 4), color=INK, stroke_width=3)), run_time=0.4)
        self.at(1)
        g = work(self, [r"P\ (1 : 2):\ \left(\frac{-7 + 4}{3},\ \frac{4 - 4}{3}\right) = (-1, 0)"], y=1.3, size=34)
        self.play(FadeIn(pl.pt(-1, 0, "P", TEAL, DOWN), scale=1.5), run_time=0.4)
        self.at(2)
        g2 = work(self, [r"Q\ (2 : 1):\ \left(\frac{-14 + 2}{3},\ \frac{8 - 2}{3}\right) = (-4, 2)"], y=g.get_bottom()[1] - 0.35, size=34)
        self.play(FadeIn(pl.pt(-4, 2, "Q", TEAL, UP), scale=1.5), run_time=0.4)
        a = ans_left("(−1, 0) and (−4, 2)")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 9 · p.109", r"Find the ratio in which the $y$-axis divides the join of $(5, -6)$ and $(-1, -4)$. Also find the point.", LAV)
        pl = Plane(-2, 6, -7, 1, 0.42, center=(4.2, -0.9))
        self.play(FadeIn(pl.all), run_time=0.5)
        pts = plot_pts(self, pl, [(5, -6, "A", RIGHT), (-1, -4, "B", LEFT)], AMBER)
        self.play(Create(Line(pl.c(5, -6), pl.c(-1, -4), color=INK, stroke_width=3)), run_time=0.4)
        self.at(1)
        g = work(self, [r"\text{on the } y\text{-axis: } x = 0", r"\frac{-k + 5}{k + 1} = 0 \;\Rightarrow\; k = 5"], y=1.3, size=36)
        a = ans_left("5 : 1", y=-0.6, size=26)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.4)
        self.at(2)
        g2 = work(self, [r"y = \frac{-4(5) - 6}{6} = -\tfrac{13}{3}"], y=-1.2, size=36, color=TEAL)
        self.play(FadeIn(pl.pt(0, -13 / 3, r"(0,\,-\tfrac{13}{3})", TEAL, UR), scale=1.5), run_time=0.5)
        self.finish()


class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        f = mt(SF, size=40, color=AMBER)
        fb = boxed(f, AMBER, 0.3).move_to([0, 1.6, 0])
        self.play(FadeIn(fb[0]), Write(f), run_time=1.0)
        tips = VGroup(chip("find a ratio: use k : 1, solve with x, check with y", TEAL, 26),
                      chip("on the y-axis x = 0   ·   on the x-axis y = 0", LAV, 26)).arrange(DOWN, buff=0.3).next_to(fb, DOWN, buff=0.5)
        self.play(FadeIn(tips[0], shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(tips[1], shift=UP * 0.2), run_time=0.5)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 7.2 Q2: points of trisection of the join of $(4, -1)$ and $(-2, -3)$.",
               r"2. Ex 7.2 Q4: ratio in which $(-1, 6)$ divides the join of $(-3, 10)$ and $(6, -8)$.",
               r"3. Ex 7.2 Q5: ratio in which the $x$-axis divides $A(1, -5)$, $B(-4, 5)$; the point of division.",
               r"4. Ex 7.2 Q8: $A(-2, -2)$, $B(2, -4)$; find $P$ on $AB$ with $AP = \tfrac{3}{7}AB$."]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: the mid-point formula and mixed problems", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
