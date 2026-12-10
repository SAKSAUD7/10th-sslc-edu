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


MF = r"\left(\frac{x_1 + x_2}{2},\ \frac{y_1 + y_2}{2}\right)"


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        pl = Plane(0, 11, 0, 8, 0.5, center=(0, -0.6))
        self.play(FadeIn(pl.all), run_time=0.6)
        a = pl.pt(4, 1, "(4,\\,1)", TEAL, DOWN)
        b = pl.pt(10, 7, "(10,\\,7)", AMBER, UP)
        self.play(FadeIn(a, scale=1.5), FadeIn(b, scale=1.5), run_time=0.6)
        ln = DashedLine(pl.c(4, 1), pl.c(10, 7), color=MUTED, stroke_width=3)
        self.play(Create(ln), run_time=0.6)
        q = mt("?", size=48, color=LAV).next_to(pl.c(7, 4), UL, buff=0.15)
        self.play(FadeIn(q, scale=1.5), run_time=0.4)
        self.at(1)
        self.clear_stage(0.5)
        c = chip("Mid-point: 10 of 12 SSLC papers", TEAL, 30).move_to([0, 0.3, 0])
        self.play(FadeIn(c, scale=0.85), run_time=0.6)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Coordinate Geometry", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("The Mid-point Formula and Mixed Problems", 40, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 7  ·  Video 4", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        A, B = P(-5, 2.2), P(5, 2.2)
        g, Pp = seg_split(A, B, 1, 1)
        labs = VGroup(mt("A", size=32).next_to(A, UP), mt("B", size=32).next_to(B, UP), mt("P", size=32).next_to(Pp, UP),
                      mt("1", size=32, color=TEAL).next_to((A + Pp) / 2, DOWN), mt("1", size=32, color=AMBER).next_to((Pp + B) / 2, DOWN))
        self.play(Create(g), FadeIn(labs), run_time=0.9)
        e1 = mt(r"m_1 = m_2 = 1", size=40, color=LAV).move_to([0, 1.25, 0])
        self.play(Write(e1), run_time=0.6)
        self.at(1)
        f = mt(r"P = " + MF, size=44, color=AMBER)
        fb = boxed(f, AMBER, 0.3).move_to([0, -0.9, 0])
        hd = chip("mid-point formula", AMBER, 22).next_to(fb, UP, buff=0.12, aligned_edge=LEFT)
        self.play(FadeIn(fb[0]), Write(f), FadeIn(hd), run_time=1.1)
        av = chip("average of the x's,  average of the y's", TEAL, 24).next_to(fb, DOWN, buff=0.2)
        self.play(FadeIn(av), run_time=0.5)
        self.at(2)
        self.play(FadeOut(VGroup(g, labs, e1)), VGroup(fb, hd).animate.shift(UP * 2.8), FadeOut(av), run_time=0.7)
        b = exam_badge("SSLC 2020 · Q12  ·  SSLC 2021 · Q21 (MCQ)").align_to([-6.2, 0, 0], LEFT).set_y(0.3)
        self.play(FadeIn(b), run_time=0.4)
        opts = VGroup(mt(r"(A)\ \left(\frac{x_2 + x_1}{2},\ \frac{y_2 + y_1}{2}\right)", size=32, color=TEAL),
                      mt(r"(B)\ \left(\frac{x_2 - x_1}{2},\ \frac{y_2 - y_1}{2}\right)", size=32, color=CORAL))
        opts.arrange(RIGHT, buff=1.0).move_to([0, -1.3, 0])
        self.play(FadeIn(opts[0]), run_time=0.5)
        tk = tick_mark().scale(0.6).next_to(opts[0], DOWN, buff=0.2)
        self.play(FadeIn(tk), run_time=0.3)
        self.play(FadeIn(opts[1]), run_time=0.5)
        cr = cross_mark().scale(0.6).next_to(opts[1], DOWN, buff=0.2)
        tr = chip("minus sign: a trap", CORAL, 22).next_to(cr, DOWN, buff=0.15)
        self.play(FadeIn(cr), FadeIn(tr), run_time=0.4)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        pl = Plane(0, 11, 0, 8, 0.45, center=(3.9, -0.6))
        self.play(FadeIn(pl.all), run_time=0.5)
        plot_pts(self, pl, [(4, 1, "", RIGHT), (10, 7, "", RIGHT)], AMBER)
        self.play(Create(Line(pl.c(4, 1), pl.c(10, 7), color=INK, stroke_width=3)), run_time=0.4)
        g = work(self, [r"\left(\frac{4 + 10}{2},\ \frac{1 + 7}{2}\right) = (7, 4)"], y=1.6, size=36)
        self.play(FadeIn(pl.pt(7, 4, "(7,\\,4)", TEAL, LEFT), scale=1.5), run_time=0.4)
        self.at(1)
        self.clear_stage(0.5)
        b = exam_badge("SSLC 2016 · Q23  =  SSLC 2017 · Q28  =  SSLC 2026 · Q7").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = T_(r"Mid-point of the join of $(2, 3)$ and $(4, 7)$.", 32).align_to([-6.2, 0, 0], LEFT).set_y(1.9)
        self.play(FadeIn(b), Write(q), run_time=0.8)
        g = work(self, [r"\left(\frac{2 + 4}{2},\ \frac{3 + 7}{2}\right) = (3, 5)"], y=1.1, size=38)
        a = ans_left("(3, 5)  ·  option (A)", y=-0.2, size=26)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.4)
        self.at(2)
        b2 = exam_badge("SSLC 2022 · Q22 OR", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(-1.0)
        g2 = mt(r"P(3, 4),\ Q(5, 6):\ \left(\frac{3 + 5}{2},\ \frac{4 + 6}{2}\right) = (4, 5)", size=32).align_to([-6.2, 0, 0], LEFT).set_y(-1.6)
        self.play(FadeIn(b2), Write(g2), run_time=0.9)
        b3 = exam_badge("SSLC 2023 · Q14", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(-2.4)
        g3 = mt(r"(6, 3),\ (4, 7):\ \left(\frac{6 + 4}{2},\ \frac{3 + 7}{2}\right) = (5, 5)", size=32).align_to([-6.2, 0, 0], LEFT).set_y(-3.0)
        self.play(FadeIn(b3), Write(g3), run_time=0.9)
        self.finish()


def para(pl, pts, names, color=TEAL):
    cs = [pl.c(*p) for p in pts]
    poly = Polygon(*cs, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=0.12)
    d1 = DashedLine(cs[0], cs[2], color=AMBER, stroke_width=3)
    d2 = DashedLine(cs[1], cs[3], color=LAV, stroke_width=3)
    return poly, VGroup(d1, d2)


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        pl = Plane(4, 11, 0, 6, 0.7, center=(3.6, -0.6), labels=False)
        pts = [(6, 1), (8, 2), (9, 4), (7, 3)]
        poly, diag = para(pl, pts, "ABCD")
        self.play(FadeIn(pl.grid), run_time=0.4)
        self.play(Create(poly), run_time=0.7)
        self.play(Create(diag), run_time=0.6)
        m = Dot(pl.c(7.5, 2.5), radius=0.1, color=INK)
        self.play(FadeIn(m, scale=1.8), run_time=0.4)
        k = chip("diagonals bisect each other", AMBER, 26).align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        k2 = mt(r"\text{mid-point of } AC = \text{mid-point of } BD", size=32).align_to([-6.2, 0, 0], LEFT).set_y(1.8)
        self.play(FadeIn(k), Write(k2), run_time=0.8)
        self.at(1)
        b = exam_badge("Textbook Example 10 · p.109", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(0.9)
        q = T_(r"$A(6, 1),\ B(8, 2),\ C(9, 4),\ D(p, 3)$; find $p$.", 30).align_to([-6.2, 0, 0], LEFT).set_y(0.35)
        labs = VGroup(*[mt(n, size=26).next_to(pl.c(*p), d, buff=0.1) for n, p, d in
                        [("A", pts[0], DOWN), ("B", pts[1], RIGHT), ("C", pts[2], UP), ("D(p,\\,3)", pts[3], LEFT)]])
        self.play(FadeIn(b), Write(q), FadeIn(labs), run_time=0.8)
        self.at(2)
        g = work(self, [r"AC:\ \left(\tfrac{15}{2},\ \tfrac{5}{2}\right) \quad BD:\ \left(\tfrac{8 + p}{2},\ \tfrac{5}{2}\right)",
                        r"8 + p = 15"], y=-0.4, size=32)
        a = ans_left("p = 7")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2025 · Q24 · 2 marks",
              r"$A(1, y),\ B(4, 3),\ C(x, 6),\ D(3, 5)$ are the vertices of a parallelogram in order. Find $x$ and $y$.")
        pl = Plane(0, 7, 0, 7, 0.5, center=(4.3, -1.0))
        pts = [(1, 2), (4, 3), (6, 6), (3, 5)]
        poly, diag = para(pl, pts, "ABCD")
        self.play(FadeIn(pl.all), run_time=0.4)
        self.play(Create(poly), Create(diag), run_time=0.8)
        labs = VGroup(*[mt(n, size=24).next_to(pl.c(*p), d, buff=0.1) for n, p, d in
                        [("A(1,\\,y)", pts[0], DOWN), ("B(4,\\,3)", pts[1], RIGHT), ("C(x,\\,6)", pts[2], UP), ("D(3,\\,5)", pts[3], UL)]])
        self.play(FadeIn(labs), run_time=0.5)
        self.at(1)
        g = work(self, [r"BD:\ \left(\tfrac{4 + 3}{2},\ \tfrac{3 + 5}{2}\right) = \left(\tfrac{7}{2},\ 4\right)",
                        r"AC:\ \left(\tfrac{1 + x}{2},\ \tfrac{y + 6}{2}\right)"], y=1.1, size=32)
        self.play(FadeIn(Dot(pl.c(3.5, 4), radius=0.09, color=INK), scale=1.8), run_time=0.3)
        self.at(2)
        g2 = work(self, [r"1 + x = 7 \;\Rightarrow\; x = 6", r"y + 6 = 8 \;\Rightarrow\; y = 2"], y=g.get_bottom()[1] - 0.35, size=34, color=TEAL)
        a = ans_left("x = 6,  y = 2")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2026 · Q23 · 2 marks",
              r"$A(x, 5)$, $B(2, y)$ are the ends of a diameter of a circle with centre $P(4, 3)$. Find $x$, $y$ and the diameter.")
        pl = Plane(0, 8, -1, 7, 0.46, center=(4.4, -1.0))
        self.play(FadeIn(pl.all), run_time=0.4)
        cen = pl.c(4, 3)
        r = np.linalg.norm(pl.c(6, 5) - cen)
        circ = Circle(radius=r, color=SKY, stroke_width=3).move_to(cen)
        dm = Line(pl.c(6, 5), pl.c(2, 1), color=AMBER, stroke_width=4)
        self.play(Create(circ), run_time=0.7)
        self.play(Create(dm), FadeIn(pl.pt(4, 3, "P", INK, DR)), FadeIn(pl.pt(6, 5, "A", AMBER, UR)), FadeIn(pl.pt(2, 1, "B", AMBER, DL)), run_time=0.6)
        self.at(1)
        k = chip("centre = mid-point of the diameter", SKY, 24).align_to([-6.2, 0, 0], LEFT).set_y(1.3)
        self.play(FadeIn(k), run_time=0.4)
        g = work(self, [r"\frac{x + 2}{2} = 4 \;\Rightarrow\; x = 6", r"\frac{5 + y}{2} = 3 \;\Rightarrow\; y = 1"], y=0.7, size=34)
        self.at(2)
        g2 = work(self, [r"AB = \sqrt{(6-2)^2 + (5-1)^2} = \sqrt{32}"], y=g.get_bottom()[1] - 0.3, size=32, color=TEAL)
        a = ans_left("x = 6,  y = 1,  diameter 4√2 units")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2019 · Q35 · 3 marks",
              r"$A(-3, 2),\ B(-1, -4),\ C(5, 2)$; $M$, $N$ are mid-points of $AB$, $AC$. Show that $2MN = BC$.")
        pl = Plane(-4, 6, -5, 3, 0.42, center=(4.3, -1.1))
        self.play(FadeIn(pl.all), run_time=0.4)
        tri = Polygon(pl.c(-3, 2), pl.c(-1, -4), pl.c(5, 2), stroke_color=TEAL, stroke_width=4)
        self.play(Create(tri), FadeIn(pl.pt(-3, 2, "A", TEAL, UL)), FadeIn(pl.pt(-1, -4, "B", TEAL, DOWN)), FadeIn(pl.pt(5, 2, "C", TEAL, UR)), run_time=0.8)
        self.at(1)
        g = work(self, [r"M = \left(\tfrac{-3 - 1}{2},\ \tfrac{2 - 4}{2}\right) = (-2, -1)",
                        r"N = \left(\tfrac{-3 + 5}{2},\ \tfrac{2 + 2}{2}\right) = (1, 2)"], y=1.2, size=32)
        mn = Line(pl.c(-2, -1), pl.c(1, 2), color=AMBER, stroke_width=5)
        self.play(FadeIn(pl.pt(-2, -1, "M", AMBER, LEFT)), FadeIn(pl.pt(1, 2, "N", AMBER, UP)), Create(mn), run_time=0.7)
        self.at(2)
        g2 = work(self, [r"MN = \sqrt{3^2 + 3^2} = 3\sqrt{2}", r"BC = \sqrt{6^2 + 6^2} = 6\sqrt{2}"], y=g.get_bottom()[1] - 0.3, size=34, color=TEAL)
        a = ans_left("BC = 2MN  ✓")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2024 · Q31 · 3 marks",
              r"$A(x, 10),\ B(2, 2),\ C(12, 2)$; $Q(9, 6)$ is the mid-point of $AC$; ar$(\triangle APQ) = 12$ cm$^2$. Find ar$(PBCQ)$.")
        pl = Plane(0, 13, 0, 11, 0.36, center=(4.3, -1.2), lstep=2)
        self.play(FadeIn(pl.all), run_time=0.4)
        A_, B_, C_, Q_, P_ = pl.c(6, 10), pl.c(2, 2), pl.c(12, 2), pl.c(9, 6), pl.c(3.6, 5.2)
        big = Polygon(A_, B_, C_, stroke_color=TEAL, stroke_width=4)
        small = Polygon(A_, P_, Q_, stroke_color=AMBER, stroke_width=3, fill_color=AMBER, fill_opacity=0.35)
        quad = Polygon(P_, B_, C_, Q_, stroke_width=0, fill_color=TEAL, fill_opacity=0.25)
        labs = VGroup(mt("A", size=24).next_to(A_, UP, buff=0.08), mt("B", size=24).next_to(B_, DL, buff=0.06), mt("C", size=24).next_to(C_, DR, buff=0.06),
                      mt("Q", size=24).next_to(Q_, RIGHT, buff=0.1), mt("P", size=24).next_to(P_, LEFT, buff=0.1))
        self.play(Create(big), FadeIn(small), FadeIn(labs), Create(Line(P_, Q_, color=AMBER, stroke_width=3)), run_time=0.9)
        self.at(1)
        g = work(self, [r"\frac{x + 12}{2} = 9 \;\Rightarrow\; x = 6"], y=1.25, size=34)
        self.at(2)
        h = DashedLine(A_, pl.c(6, 2), color=LAV, stroke_width=3)
        hl = mt("8", size=26, color=LAV).next_to(pl.c(6, 3.5), RIGHT, buff=0.1)
        bl = mt("10", size=26, color=SKY).next_to(Line(B_, C_), DOWN, buff=0.35)
        self.play(Create(h), FadeIn(hl), FadeIn(bl), run_time=0.6)
        g2 = work(self, [r"ar(ABC) = \tfrac{1}{2}\times 10 \times 8 = 40"], y=g.get_bottom()[1] - 0.3, size=34)
        self.at(3)
        self.play(FadeIn(quad), run_time=0.5)
        g3 = work(self, [r"ar(PBCQ) = 40 - 12 = 28"], y=g2.get_bottom()[1] - 0.3, size=34, color=TEAL)
        a = ans_left("x = 6;  ar(PBCQ) = 28 cm²")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        f = mt(MF, size=40, color=AMBER)
        fb = boxed(f, AMBER, 0.3).move_to([0, 1.9, 0])
        self.play(FadeIn(fb[0]), Write(f), run_time=0.9)
        tips = VGroup(chip("parallelogram: diagonals share a mid-point", TEAL, 26),
                      chip("circle: centre = mid-point of a diameter", SKY, 26),
                      chip("3-mark questions: mid-point + distance formula", LAV, 26)).arrange(DOWN, buff=0.28).next_to(fb, DOWN, buff=0.45)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tips], lag_ratio=0.4), run_time=1.6)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 7.2 Q6: $(1, 2), (4, y), (x, 6), (3, 5)$ form a parallelogram in order. Find $x$, $y$.",
               r"2. Ex 7.2 Q7: $AB$ is a diameter, centre $(2, -3)$, $B(1, 4)$. Find $A$.",
               r"3. Ex 7.2 Q9: divide $A(-2, 2)$, $B(2, 8)$ into four equal parts.",
               r"4. Ex 7.2 Q10: area of the rhombus $(3, 0), (4, 5), (-1, 4), (-2, -1)$."]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Chapter 7 complete  ·  Next: Ch 8 Introduction to Trigonometry", TEAL, 26).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
