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


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        A, T0, B = P(-4.5, -2.2), P(3.0, -2.2), P(3.0, 0.9)
        dA = VGroup(Dot(A, radius=0.1, color=TEAL), tx("town A", 26, TEAL, SEMIBOLD).next_to(A, DOWN, buff=0.15))
        dB = VGroup(Dot(B, radius=0.1, color=AMBER), tx("town B", 26, AMBER, SEMIBOLD).next_to(B, UP, buff=0.15))
        e = DashedLine(A, T0, color=MUTED, stroke_width=3)
        nn = DashedLine(T0, B, color=MUTED, stroke_width=3)
        le = tx("36 km east", 24, MUTED).next_to(e, DOWN, buff=0.15)
        ln = tx("15 km north", 24, MUTED).next_to(nn, RIGHT, buff=0.15)
        self.play(FadeIn(dA), FadeIn(dB), run_time=0.6)
        self.play(Create(e), FadeIn(le), run_time=0.7)
        self.play(Create(nn), FadeIn(ln), run_time=0.7)
        ab = Line(A, B, color=AMBER, stroke_width=5)
        q = mt("?", size=56, color=AMBER).move_to((A + B) / 2 + P(-0.3, 0.5))
        self.play(Create(ab), FadeIn(q), run_time=0.8)
        self.at(1)
        self.clear_stage(0.5)
        c = chip("Coordinate Geometry: in 12 of 12 SSLC papers (2015–2026)", TEAL, 30).move_to([0, 0.3, 0])
        self.play(FadeIn(c, scale=0.85), run_time=0.7)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Coordinate Geometry", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("The Distance Formula", 44, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 7  ·  Video 1", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        pl = Plane(-9, 6, -2, 5, 0.42, center=(2.6, -0.4))
        self.play(FadeIn(pl.all), run_time=0.8)
        p = pl.pt(4, 3, "(4,\\,3)", AMBER, UR)
        self.play(FadeIn(p, scale=1.5), run_time=0.5)
        vx = Line(pl.c(4, 3), pl.c(4, 0), color=TEAL, stroke_width=5)
        vy = Line(pl.c(4, 3), pl.c(0, 3), color=LAV, stroke_width=5)
        l1 = mt("3", size=28, color=TEAL).next_to(vx, RIGHT, buff=0.1)
        l2 = mt("4", size=28, color=LAV).next_to(vy, UP, buff=0.08)
        self.play(Create(vx), FadeIn(l1), Create(vy), FadeIn(l2), run_time=0.9)
        cap = VGroup(tx("distance from x-axis = y", 26, TEAL), tx("distance from y-axis = x", 26, LAV)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        cap.align_to([-6.2, 0, 0], LEFT).set_y(2.6)
        self.play(FadeIn(cap), run_time=0.6)
        self.at(1)
        b1 = exam_badge("SSLC 2022 · Q13 · 1 mark").align_to([-6.2, 0, 0], LEFT).set_y(1.4)
        a1 = ans_left("(4, 3) from x-axis: 3 units", y=0.8, size=24)
        self.play(FadeIn(b1), Indicate(vx, color=TEAL), run_time=0.7)
        self.play(FadeIn(a1, shift=UP * 0.2), run_time=0.5)
        self.at(2)
        p2 = pl.pt(-8, 3, "(-8,\\,3)", CORAL, UP)
        vx2 = Line(pl.c(-8, 3), pl.c(-8, 0), color=TEAL, stroke_width=5)
        l3 = mt("3", size=28, color=TEAL).next_to(vx2, RIGHT, buff=0.1)
        b2 = exam_badge("SSLC 2023 · Q8 · 1 mark").align_to([-6.2, 0, 0], LEFT).set_y(0.0)
        self.play(FadeIn(p2, scale=1.5), FadeIn(b2), run_time=0.6)
        self.play(Create(vx2), FadeIn(l3), run_time=0.6)
        a2 = ans_left("(B) 3 units", y=-0.6, size=24)
        nt = chip("a distance is never negative", AMBER, 22).align_to([-6.2, 0, 0], LEFT).set_y(-3.3)
        self.play(FadeIn(a2, shift=UP * 0.2), FadeIn(nt), run_time=0.6)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        pl = Plane(0, 7, 0, 9, 0.6, center=(-0.5, -0.4))
        self.play(FadeIn(pl.all), run_time=0.7)
        A, B = pl.pt(4, 0, "A(4,\\,0)", TEAL, DOWN), pl.pt(6, 0, "B(6,\\,0)", TEAL, DOWN)
        A[1].shift(DOWN * 0.3)
        B[1].shift(DOWN * 0.3)
        ab = Line(pl.c(4, 0), pl.c(6, 0), color=TEAL, stroke_width=7)
        self.play(FadeIn(A), FadeIn(B), Create(ab), run_time=0.7)
        r1 = mt(r"AB = 6 - 4 = 2", size=38, color=TEAL).move_to([4.6, 1.6, 0])
        self.play(Write(r1), run_time=0.7)
        self.at(1)
        C, D = pl.pt(0, 3, "C(0,\\,3)", LAV, RIGHT), pl.pt(0, 8, "D(0,\\,8)", LAV, RIGHT)
        cd = Line(pl.c(0, 3), pl.c(0, 8), color=LAV, stroke_width=7)
        self.play(FadeIn(C), FadeIn(D), Create(cd), run_time=0.7)
        r2 = mt(r"CD = 8 - 3 = 5", size=38, color=LAV).next_to(r1, DOWN, buff=0.45).align_to(r1, LEFT)
        self.play(Write(r2), run_time=0.7)
        self.at(2)
        ac = Line(pl.c(4, 0), pl.c(0, 3), color=AMBER, stroke_width=6)
        tri = Polygon(pl.c(0, 0), pl.c(4, 0), pl.c(0, 3), stroke_width=0, fill_color=AMBER, fill_opacity=0.2)
        self.play(FadeIn(tri), Create(ac), run_time=0.8)
        r3 = mt(r"AC = \sqrt{4^2 + 3^2} = 5", size=38, color=AMBER).next_to(r2, DOWN, buff=0.45).align_to(r1, LEFT)
        self.play(Write(r3), run_time=0.9)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        pl = Plane(0, 9, 0, 7, 0.55, center=(3.8, -0.6), labels=False)
        self.play(FadeIn(VGroup(pl.grid, pl.axes)), run_time=0.6)
        x1, y1, x2, y2 = 2, 2, 7.5, 6
        Pp, Q, T = pl.c(x1, y1), pl.c(x2, y2), pl.c(x2, y1)
        R, S = pl.c(x1, 0), pl.c(x2, 0)
        dots = VGroup(Dot(Pp, radius=0.08, color=TEAL), Dot(Q, radius=0.08, color=AMBER),
                      mt(r"P(x_1,\,y_1)", size=28, color=TEAL).next_to(Pp, UL, buff=0.05), mt(r"Q(x_2,\,y_2)", size=28, color=AMBER).next_to(Q, UP, buff=0.12))
        self.play(FadeIn(dots), run_time=0.6)
        perp = VGroup(DashedLine(Pp, R, color=MUTED, stroke_width=2.5), DashedLine(Q, S, color=MUTED, stroke_width=2.5),
                      mt("x_1", size=26, color=MUTED).next_to(R, DOWN, buff=0.1), mt("x_2", size=26, color=MUTED).next_to(S, DOWN, buff=0.1))
        pt = Line(Pp, T, color=TEAL, stroke_width=5)
        tl = mt("T", size=26).next_to(T, DR, buff=0.08)
        self.play(Create(perp), run_time=0.7)
        self.play(Create(pt), FadeIn(tl), run_time=0.6)
        self.at(1)
        qt = Line(T, Q, color=LAV, stroke_width=5)
        l1 = mt("x_2 - x_1", size=28, color=TEAL).next_to(pt, DOWN, buff=0.12)
        l2 = mt("y_2 - y_1", size=28, color=LAV).next_to(qt, RIGHT, buff=0.12)
        rs = VMobject(stroke_color=INK, stroke_width=3).set_points_as_corners([T + LEFT * 0.22, T + LEFT * 0.22 + UP * 0.22, T + UP * 0.22])
        self.play(Create(qt), FadeIn(l1), FadeIn(l2), Create(rs), run_time=0.9)
        self.at(2)
        hyp = Line(Pp, Q, color=AMBER, stroke_width=6)
        self.play(Create(hyp), run_time=0.6)
        f1 = mt(r"PQ^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2", size=34).align_to([-6.2, 0, 0], LEFT).set_y(2.6)
        f2 = mt(r"PQ = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}", size=40, color=AMBER)
        fb = boxed(f2, AMBER, 0.25).align_to([-6.2, 0, 0], LEFT).set_y(1.0)
        hd = chip("distance formula", AMBER, 22).next_to(fb, UP, buff=0.12, aligned_edge=LEFT)
        self.play(Write(f1), run_time=1.0)
        self.play(FadeIn(fb[0]), Write(f2), FadeIn(hd), run_time=1.0)
        self.at(3)
        f3 = mt(r"OP = \sqrt{x^2 + y^2}", size=40, color=TEAL)
        fb3 = boxed(f3, TEAL, 0.25).align_to([-6.2, 0, 0], LEFT).set_y(-0.8)
        hd3 = chip("from the origin", TEAL, 22).next_to(fb3, UP, buff=0.12, aligned_edge=LEFT)
        self.play(FadeIn(fb3[0]), Write(f3), FadeIn(hd3), run_time=0.9)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        q1 = mcq(self, [r"The distance between the points $(x_1, y_1)$ and $(x_2, y_2)$ is"],
                 [r"(A) $\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}$ \qquad (B) $\sqrt{(x_2 - x_1)^2 - (y_2 - y_1)^2}$",
                  r"(C) $\sqrt{(x_1 + x_2)^2 - (y_1 + y_2)^2}$ \qquad (D) $\sqrt{(x_2 + x_1)^2 + (y_2 + y_1)^2}$"],
                 "SSLC 2021 · Q22 · 1 mark", y=2.1, size=30)
        a1 = ans_left("(A)   squared, so the order does not matter", y=0.75, size=24)
        self.play(FadeIn(a1, shift=UP * 0.2), run_time=0.6)
        self.at(1)
        b2 = VGroup(exam_badge("SSLC 2022 · Q5"), exam_badge("SSLC 2025 · Q6"), exam_badge("SSLC 2018 · Q6: (p, q)")).arrange(RIGHT, buff=0.25)
        b2.align_to([-6.2, 0, 0], LEFT).set_y(0.0)
        f = mt(r"\text{distance of } P(x, y) \text{ from the origin} = \sqrt{x^2 + y^2}", size=36).align_to([-6.2, 0, 0], LEFT).set_y(-0.75)
        self.play(FadeIn(b2), Write(f), run_time=1.1)
        self.at(2)
        b3 = exam_badge("SSLC 2016 · Q5 · 1 mark").align_to([-6.2, 0, 0], LEFT).set_y(-1.7)
        f3 = mt(r"\text{origin to } (4, -3):\ \sqrt{16 + 9} = 5", size=36).next_to(b3, RIGHT, buff=0.4)
        self.play(FadeIn(b3), Write(f3), run_time=0.9)
        a3 = ans_left("(B) 5 units", y=-2.6, size=24)
        self.play(FadeIn(a3, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the distance between the points $(-5, 7)$ and $(-1, 3)$."], "SSLC 2020 · Q22 · 2 marks", y=2.4, size=30)
        pl = Plane(-6, 1, 0, 8, 0.46, center=(3.6, -1.0))
        self.play(FadeIn(pl.all), run_time=0.6)
        A, B = pl.pt(-5, 7, "(-5,\\,7)", TEAL, UP), pl.pt(-1, 3, "(-1,\\,3)", AMBER, RIGHT)
        self.play(FadeIn(A), FadeIn(B), run_time=0.5)
        self.at(1)
        lg = legs(pl, (-5, 7), (-1, 3), la="4", lb="4")
        self.play(Create(lg), run_time=0.8)
        g = work(self, [r"x_2 - x_1 = -1 - (-5) = 4", r"y_2 - y_1 = 3 - 7 = -4"], y=1.2, size=36)
        self.at(2)
        self.play(Create(Line(pl.c(-5, 7), pl.c(-1, 3), color=AMBER, stroke_width=5)), run_time=0.5)
        g2 = work(self, [r"d = \sqrt{4^2 + (-4)^2} = \sqrt{32} = 4\sqrt2"], y=g.get_bottom()[1] - 0.35, size=36, color=TEAL)
        a = ans_left("4√2 units")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2022 · Q22 · 2 marks").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = T_(r"Find the distance between $A(2, 6)$ and $B(5, 10)$.", 32).align_to([-6.2, 0, 0], LEFT).set_y(1.95)
        self.play(FadeIn(b), Write(q), run_time=0.9)
        g = work(self, [r"AB = \sqrt{(5-2)^2 + (10-6)^2}", r"= \sqrt{9 + 16} = 5"], y=1.5, size=36)
        a = ans_left("5 units", y=-0.4, size=24)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.at(1)
        pl = Plane(0, 6, 0, 5, 0.62, center=(3.9, -0.5))
        b2 = exam_badge("SSLC 2024 · Q22 · 2 marks").move_to([3.9, 2.5, 0])
        self.play(FadeIn(pl.all), FadeIn(b2), run_time=0.7)
        Pp, Q = pl.pt(1, 1, "P", TEAL, UL), pl.pt(5, 4, "Q", AMBER, UR)
        self.play(FadeIn(Pp, scale=1.5), FadeIn(Q, scale=1.5), run_time=0.5)
        rd = work(self, [r"P(1, 1),\ \ Q(5, 4)"], y=-1.2, size=36, color=AMBER)
        self.at(2)
        lg = legs(pl, (1, 1), (5, 4), la="4", lb="3")
        self.play(Create(lg), Create(Line(pl.c(1, 1), pl.c(5, 4), color=AMBER, stroke_width=5)), run_time=0.8)
        g3 = work(self, [r"PQ = \sqrt{4^2 + 3^2} = 5"], y=rd.get_bottom()[1] - 0.3, size=36, color=TEAL)
        a2 = ans_left("PQ = 5 units", y=-3.2, size=24)
        self.play(FadeIn(a2, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        story(self, [r"The distance between the points $(3, 1)$ and $(0, x)$ is 5 units. Find $x$."], "SSLC 2015 · Q26 · 2 marks", y=2.4, size=30)
        pl = Plane(-3, 8, -4, 6, 0.42, center=(3.9, -1.0))
        self.play(FadeIn(pl.all), run_time=0.6)
        C = pl.pt(3, 1, "(3,\\,1)", TEAL, RIGHT)
        self.play(FadeIn(C), run_time=0.4)
        self.at(1)
        g = work(self, [r"(3 - 0)^2 + (1 - x)^2 = 25", r"(1 - x)^2 = 16"], y=1.2, size=36)
        self.at(2)
        g2 = work(self, [r"1 - x = \pm 4", r"x = -3 \;\text{ or }\; x = 5"], y=g.get_bottom()[1] - 0.3, size=36)
        g2[-1].set_color(TEAL)
        circ = Circle(radius=5 * pl.u, color=LAV, stroke_width=3).move_to(pl.c(3, 1))
        p1, p2 = pl.pt(0, 5, "(0,\\,5)", AMBER, LEFT), pl.pt(0, -3, "(0,\\,-3)", AMBER, LEFT)
        r1 = Line(pl.c(3, 1), pl.c(0, 5), color=AMBER, stroke_width=4)
        r2 = Line(pl.c(3, 1), pl.c(0, -3), color=AMBER, stroke_width=4)
        self.play(Create(circ), run_time=0.9)
        self.play(FadeIn(p1), FadeIn(p2), Create(r1), Create(r2), run_time=0.8)
        a = ans_left("x = 5 or x = −3")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        pl = Plane(0, 40, 0, 20, 0.15, center=(3.4, -0.5), step=5)
        self.play(FadeIn(pl.all), run_time=0.6)
        A, B = pl.pt(0, 0, "A", TEAL, UL), pl.pt(36, 15, "B(36,\\,15)", AMBER, UP)
        self.play(FadeIn(A), FadeIn(B), run_time=0.5)
        lg = legs(pl, (0, 0), (36, 15), lb="15")
        self.play(Create(lg), run_time=0.7)
        self.at(1)
        self.play(Create(Line(pl.c(0, 0), pl.c(36, 15), color=AMBER, stroke_width=5)), run_time=0.6)
        g = work(self, [r"AB = \sqrt{36^2 + 15^2}", r"= \sqrt{1296 + 225}", r"= \sqrt{1521} = 39"], y=1.5, size=38)
        g[-1].set_color(TEAL)
        a = ans_left("39 km  (Exercise 7.1 Q2)", y=-1.6)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        rows = [(r"\text{from the } x\text{-axis}:\ |y|", TEAL), (r"PQ = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}", AMBER), (r"OP = \sqrt{x^2 + y^2}", LAV)]
        g = VGroup(*[mt(s, size=40, color=c) for s, c in rows]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        bx = boxed(g, TEAL, 0.35).move_to([0, 0.5, 0])
        self.play(FadeIn(bx[0]), run_time=0.3)
        for m in g:
            self.play(Write(m), run_time=0.8)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 7.1 Q1: distance between (i) $(2, 3), (4, 1)$ \quad (iii) $(a, b), (-a, -b)$.",
               r"2. Ex 7.1 Q8: find $y$ if the distance between $P(2, -3)$ and $Q(10, y)$ is 10 units.",
               r"3. Ex 7.1 Q9: $Q(0, 1)$ is equidistant from $P(5, -3)$ and $R(x, 6)$. Find $x$, $QR$ and $PR$.",
               r"4. Write the distance of $(-6, -5)$ from the $x$-axis and from the $y$-axis."]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: collinear points, triangles and squares", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
