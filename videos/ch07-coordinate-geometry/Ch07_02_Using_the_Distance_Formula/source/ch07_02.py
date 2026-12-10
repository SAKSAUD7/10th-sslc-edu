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


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        pl = Plane(0, 9, 0, 7, 0.4, center=(-3.4, 0.2), labels=False)
        self.play(FadeIn(VGroup(pl.grid, pl.axes)), run_time=0.5)
        ds = VGroup(*[pl.pt(x, y, n, TEAL, UL, 24) for x, y, n in [(3, 1, "A"), (6, 4, "B"), (8, 6, "C")]])
        self.play(LaggedStart(*[FadeIn(d, scale=1.5) for d in ds], lag_ratio=0.3), run_time=0.8)
        ln = DashedLine(pl.c(2, 0), pl.c(9, 7), color=TEAL, stroke_width=3)
        self.play(Create(ln), run_time=0.6)
        pl2 = Plane(-5, 5, -2, 8, 0.33, center=(3.4, 0.2), labels=False)
        sq = [(1, 7), (4, 2), (-1, -1), (-4, 4)]
        self.play(FadeIn(VGroup(pl2.grid, pl2.axes)), run_time=0.5)
        poly = Polygon(*[pl2.c(*p) for p in sq], color=AMBER, stroke_width=4)
        self.play(Create(poly), run_time=0.9)
        q1 = mt("?", size=56, color=TEAL).move_to([-3.4, 2.6, 0])
        q2 = mt("?", size=56, color=AMBER).move_to([3.4, 2.6, 0])
        self.play(FadeIn(q1), FadeIn(q2), run_time=0.4)
        self.at(1)
        self.clear_stage(0.5)
        bs = VGroup(*[exam_badge(s) for s in ["SSLC 2020 · Q23 · 2", "SSLC 2025 · Q29 OR · 3", "SSLC 2026 · Q32 OR · 3"]]).arrange(RIGHT, buff=0.3).move_to([0, 0.3, 0])
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bs], lag_ratio=0.3), run_time=1.0)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Coordinate Geometry", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Using the Distance Formula", 44, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 7  ·  Video 2", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        A, B, C = P(-5.0, -0.6), P(-2.6, 1.4), P(-0.6, -0.8)
        tri = Polygon(A, B, C, color=TEAL, stroke_width=4)
        r1 = mt(r"AB + BC > AC", size=34, color=TEAL).next_to(tri, DOWN, buff=0.4)
        A2, B2, C2 = P(1.0, -0.8), P(3.2, 0.3), P(5.6, 1.5)
        ln = VGroup(Line(A2, C2, color=AMBER, stroke_width=4), *[Dot(p, radius=0.08, color=AMBER) for p in [A2, B2, C2]])
        r2 = mt(r"AB + BC = AC", size=34, color=AMBER).move_to([3.3, r1.get_y(), 0])
        cap = chip("collinear: on one line", AMBER, 24).next_to(r2, DOWN, buff=0.3)
        self.play(Create(tri), Write(r1), run_time=1.0)
        self.play(Create(ln), Write(r2), run_time=1.0)
        self.play(FadeIn(cap), run_time=0.5)
        self.at(1)
        self.clear_stage(0.5)
        b = exam_badge("Textbook Example 3 · p.102", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        pl = Plane(0, 9, 0, 7, 0.55, center=(3.6, -0.6))
        self.play(FadeIn(b), FadeIn(pl.all), run_time=0.6)
        pts = plot_pts(self, pl, [(3, 1, "A(3,\\,1)", DR), (6, 4, "B(6,\\,4)", DR), (8, 6, "C(8,\\,6)", LEFT)], TEAL)
        g = work(self, [r"AB = \sqrt{9 + 9} = 3\sqrt2", r"BC = \sqrt{4 + 4} = 2\sqrt2", r"AC = \sqrt{25 + 25} = 5\sqrt2"], y=1.8, size=36)
        self.at(2)
        self.play(Create(Line(pl.c(3, 1), pl.c(8, 6), color=AMBER, stroke_width=4)), run_time=0.6)
        g2 = work(self, [r"3\sqrt2 + 2\sqrt2 = 5\sqrt2 = AC"], y=g.get_bottom()[1] - 0.35, size=36, color=TEAL)
        a = ans_left("collinear: seated in a line")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        story(self, [r"The points $A(1, 1)$, $B(3, 2)$ and $C(5, 3)$ cannot be the vertices of the triangle $ABC$. Justify."],
              "SSLC 2020 · Q23 · 2 marks", y=2.4, size=30)
        pl = Plane(0, 6, 0, 4, 0.7, center=(3.9, -1.0))
        self.play(FadeIn(pl.all), run_time=0.5)
        pts = plot_pts(self, pl, [(1, 1, "A", UL), (3, 2, "B", UL), (5, 3, "C", UL)], TEAL)
        self.at(1)
        g = work(self, [r"AB = \sqrt{2^2 + 1^2} = \sqrt5", r"BC = \sqrt{2^2 + 1^2} = \sqrt5", r"AC = \sqrt{4^2 + 2^2} = \sqrt{20} = 2\sqrt5"], y=1.2, size=36)
        self.at(2)
        g2 = work(self, [r"AB + BC = 2\sqrt5 = AC"], y=g.get_bottom()[1] - 0.35, size=36, color=TEAL)
        self.play(Create(Line(pl.c(1, 1), pl.c(5, 3), color=AMBER, stroke_width=4)), run_time=0.5)
        a = ans_left("collinear, so no triangle")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        story(self, [r"Verify whether the points $A(1, 5)$, $B(2, 4)$ and $C(9, -3)$ are collinear with the help of `distance formula'."],
              "SSLC 2026 · Q32 OR · 3 marks", y=2.4, size=30)
        pl = Plane(0, 10, -4, 6, 0.38, center=(4.2, -1.2))
        self.play(FadeIn(pl.all), run_time=0.5)
        pts = plot_pts(self, pl, [(1, 5, "A", RIGHT), (2, 4, "B", RIGHT), (9, -3, "C", RIGHT)], TEAL)
        self.at(1)
        g = work(self, [r"AB = \sqrt{1 + 1} = \sqrt2", r"BC = \sqrt{49 + 49} = \sqrt{98} = 7\sqrt2", r"AC = \sqrt{64 + 64} = \sqrt{128} = 8\sqrt2"], y=1.2, size=34)
        self.at(2)
        g2 = work(self, [r"\sqrt2 + 7\sqrt2 = 8\sqrt2 = AC"], y=g.get_bottom()[1] - 0.35, size=36, color=TEAL)
        self.play(Create(Line(pl.c(1, 5), pl.c(9, -3), color=AMBER, stroke_width=4)), run_time=0.5)
        a = ans_left("A, B, C are collinear")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        b = exam_badge("Textbook Example 1 · p.101", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = T_(r"Do $P(3, 2)$, $Q(-2, -3)$, $R(2, 3)$ form a triangle? Name its type.", 32).align_to([-6.2, 0, 0], LEFT).set_y(1.95)
        self.play(FadeIn(b), Write(q), run_time=0.9)
        pl = Plane(-3, 4, -4, 4, 0.5, center=(4.4, -1.0))
        self.play(FadeIn(pl.all), run_time=0.5)
        pts = plot_pts(self, pl, [(3, 2, "P", RIGHT), (-2, -3, "Q", LEFT), (2, 3, "R", UP)], TEAL)
        self.play(Create(Polygon(pl.c(3, 2), pl.c(-2, -3), pl.c(2, 3), color=TEAL, stroke_width=3)), run_time=0.6)
        self.at(1)
        g = work(self, [r"PQ = \sqrt{50},\ \ QR = \sqrt{52},\ \ PR = \sqrt2", r"\sqrt2 + \sqrt{50} > \sqrt{52} \;\Rightarrow\; \text{triangle}"], y=1.4, size=34)
        self.at(2)
        g2 = work(self, [r"PQ^2 + PR^2 = 50 + 2 = 52 = QR^2"], y=g.get_bottom()[1] - 0.35, size=34, color=TEAL)
        u1 = (pl.c(-2, -3) - pl.c(3, 2)); u2 = (pl.c(2, 3) - pl.c(3, 2))
        Pp = pl.c(3, 2)
        rsq_ = VMobject(stroke_color=AMBER, stroke_width=3).set_points_as_corners([Pp + u1 / np.linalg.norm(u1) * 0.2, Pp + u1 / np.linalg.norm(u1) * 0.2 + u2 / np.linalg.norm(u2) * 0.2, Pp + u2 / np.linalg.norm(u2) * 0.2])
        self.play(Create(rsq_), run_time=0.4)
        a = ans_left("∠P = 90°: a right triangle")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        b = exam_badge("Textbook Example 2 · p.102", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = T_(r"Show that $A(1, 7)$, $B(4, 2)$, $C(-1, -1)$, $D(-4, 4)$ are the vertices of a square.", 30).align_to([-6.2, 0, 0], LEFT).set_y(1.95)
        self.play(FadeIn(b), Write(q), run_time=0.9)
        pl = Plane(-5, 5, -2, 8, 0.4, center=(4.4, -1.1))
        self.play(FadeIn(pl.all), run_time=0.5)
        sq = [(1, 7, "A", UP), (4, 2, "B", RIGHT), (-1, -1, "C", DOWN), (-4, 4, "D", LEFT)]
        pts = plot_pts(self, pl, sq, AMBER)
        self.at(1)
        sides = VGroup(*[Line(pl.c(*sq[i][:2]), pl.c(*sq[(i + 1) % 4][:2]), color=TEAL, stroke_width=4) for i in range(4)])
        self.play(Create(sides), run_time=0.8)
        g = work(self, [r"AB = BC = CD = DA = \sqrt{34}"], y=1.3, size=36)
        self.at(2)
        diag = VGroup(DashedLine(pl.c(1, 7), pl.c(-1, -1), color=LAV, stroke_width=3), DashedLine(pl.c(4, 2), pl.c(-4, 4), color=LAV, stroke_width=3))
        self.play(Create(diag), run_time=0.6)
        g2 = work(self, [r"AC = BD = \sqrt{68}"], y=g.get_bottom()[1] - 0.35, size=36, color=LAV)
        a = ans_left("equal sides + equal diagonals: a square", y=-1.2, size=24)
        nt = chip("equal sides alone: only a rhombus", AMBER, 22).align_to([-6.2, 0, 0], LEFT).set_y(-2.2)
        self.play(FadeIn(a, shift=UP * 0.2), FadeIn(nt), run_time=0.6)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        story(self, [r"Find a relation between $x$ and $y$ such that the point $(x, y)$ is equidistant from the points",
                     r"$(3, 6)$ and $(-3, 4)$."], "SSLC 2025 · Q29 OR · 3 marks  (= Ex 7.1 Q10)", y=2.4, size=30)
        self.at(1)
        g = work(self, [r"(x - 3)^2 + (y - 6)^2 = (x + 3)^2 + (y - 4)^2"], y=1.3, size=36)
        self.at(2)
        g2 = work(self, [r"x^2 - 6x + 9 + y^2 - 12y + 36 = x^2 + 6x + 9 + y^2 - 8y + 16",
                         r"-6x - 12y + 45 = 6x - 8y + 25"], y=g.get_bottom()[1] - 0.3, size=32)
        self.at(3)
        g3 = work(self, [r"12x + 4y = 20 \;\Rightarrow\; 3x + y - 5 = 0"], y=g2.get_bottom()[1] - 0.3, size=36, color=TEAL)
        a = ans_left("3x + y − 5 = 0", y=-2.0)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        pl = Plane(-4, 4, -1, 7, 0.24, center=(4.6, -2.2), labels=False)
        A, B = pl.c(3, 6), pl.c(-3, 4)
        ln = Line(pl.c(-0.6, 6.8), pl.c(1.8, -0.4), color=TEAL, stroke_width=3)
        mini = VGroup(pl.grid, pl.axes, Dot(A, radius=0.06, color=AMBER), Dot(B, radius=0.06, color=AMBER), DashedLine(A, B, color=AMBER, stroke_width=2), ln)
        cap = tx("perpendicular bisector", 20, TEAL).next_to(mini, UP, buff=0.1)
        self.play(FadeIn(mini), FadeIn(cap), run_time=0.7)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        b = exam_badge("Textbook Example 5 · p.103", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = T_(r"Find a point on the $y$-axis which is equidistant from $A(6, 5)$ and $B(-4, 3)$.", 32).align_to([-6.2, 0, 0], LEFT).set_y(1.95)
        self.play(FadeIn(b), Write(q), run_time=0.9)
        pl = Plane(-5, 7, 0, 10, 0.36, center=(4.4, -1.4))
        self.play(FadeIn(pl.all), run_time=0.5)
        pts = plot_pts(self, pl, [(6, 5, "A", RIGHT), (-4, 3, "B", LEFT)], AMBER)
        self.at(1)
        g = work(self, [r"P(0, y):\ \ 36 + (5 - y)^2 = 16 + (3 - y)^2"], y=1.3, size=34)
        self.at(2)
        g2 = work(self, [r"61 - 10y = 25 - 6y", r"4y = 36 \;\Rightarrow\; y = 9"], y=g.get_bottom()[1] - 0.3, size=36)
        g2[-1].set_color(TEAL)
        Pp = pl.pt(0, 9, "P(0,\\,9)", TEAL, LEFT)
        self.play(FadeIn(Pp, scale=1.5), Create(Line(pl.c(0, 9), pl.c(6, 5), color=TEAL, stroke_width=3)), Create(Line(pl.c(0, 9), pl.c(-4, 3), color=TEAL, stroke_width=3)), run_time=0.8)
        a = ans_left("(0, 9);  AP = BP = √52")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        rows = [("collinear", "the two shorter distances add to the longest", TEAL), ("right triangle", "the squares obey Pythagoras", AMBER),
                ("square", "4 equal sides + equal diagonals", LAV), ("equidistant", "equate squared distances", CORAL)]
        g = VGroup(*[VGroup(chip(a, c, 24), tx(b_, 30)).arrange(RIGHT, buff=0.4) for a, b_, c in rows]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        bx = boxed(g, TEAL, 0.35).move_to([0, 0.5, 0])
        self.play(FadeIn(bx[0]), run_time=0.3)
        for r in g:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 7.1 Q3: are $(1, 5)$, $(2, 3)$ and $(-2, -11)$ collinear?",
               r"2. Ex 7.1 Q4: are $(5, -2)$, $(6, 4)$ and $(7, -2)$ the vertices of an isosceles triangle?",
               r"3. Ex 7.1 Q6 (i): name the quadrilateral $(-1, -2)$, $(1, 0)$, $(-1, 2)$, $(-3, 0)$.",
               r"4. Ex 7.1 Q7: find the point on the $x$-axis equidistant from $(2, -5)$ and $(-2, 9)$."]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: the section formula", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
