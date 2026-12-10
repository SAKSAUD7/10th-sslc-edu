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


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        p1 = photo(1.4, 1.0).move_to([-4.6, 1.2, 0])
        p2 = photo(3.6, 2.6).move_to([-0.6, 1.0, 0])
        l1 = tx("passport size", 22, MUTED).next_to(p1, DOWN, buff=0.2)
        l2 = tx("postcard size", 22, MUTED).next_to(p2, DOWN, buff=0.2)
        self.play(FadeIn(p1, scale=0.8), FadeIn(l1), run_time=0.8)
        self.play(TransformFromCopy(p1, p2), FadeIn(l2), run_time=1.3)
        k = tx("same shape,\ndifferent size", 36, AMBER, BOLD).move_to([4.4, 1.0, 0])
        self.play(Write(k), run_time=1.0)
        self.at(1)
        self.play(*[FadeOut(m) for m in [p1, p2, l1, l2, k]], run_time=0.5)
        yrs = [str(y) for y in range(2015, 2027)]
        chips = VGroup(*[chip(y, TEAL, 24) for y in yrs]).arrange_in_grid(2, 6, buff=0.3).move_to([0, 0.8, 0])
        cap = tx("Basic Proportionality Theorem: in 12 of 12 SSLC papers", 30, INK, SEMIBOLD).next_to(chips, DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in chips], lag_ratio=0.1), run_time=2.0)
        self.play(FadeIn(cap, shift=UP * 0.2), run_time=0.7)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Triangles", 80, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Similar Figures and the Basic Proportionality Theorem", 38, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 6  ·  Video 1", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h1 = tx("congruent", 30, TEAL, BOLD).move_to([-3.6, 2.4, 0])
        h2 = tx("similar", 30, AMBER, BOLD).move_to([3.4, 2.4, 0])
        t1 = Polygon(P(-5.2, -0.2), P(-3.8, 1.6), P(-3.0, -0.2), stroke_color=TEAL, stroke_width=4)
        t2 = t1.copy().shift(RIGHT * 2.6)
        s1 = Polygon(P(1.6, 0.2), P(2.4, 1.2), P(2.85, 0.2), stroke_color=AMBER, stroke_width=4)
        s2 = s1.copy().scale(1.9, about_point=P(1.6, 0.2)).shift(RIGHT * 1.8 + DOWN * 0.4)
        c1 = tx("same shape, same size", 24, MUTED).next_to(VGroup(t1, t2), DOWN, buff=0.3)
        c2 = tx("same shape, any size", 24, MUTED).move_to([3.6, c1.get_y(), 0])
        self.play(FadeIn(h1), Create(t1), run_time=0.7)
        self.play(TransformFromCopy(t1, t2), FadeIn(c1), run_time=0.8)
        self.play(FadeIn(h2), Create(s1), run_time=0.7)
        self.play(TransformFromCopy(s1, s2), FadeIn(c2), run_time=0.8)
        self.at(1)
        self.clear_stage(0.5)
        row = VGroup(
            VGroup(Circle(0.35, color=SKY, stroke_width=4), Circle(0.6, color=SKY, stroke_width=4), Circle(0.9, color=SKY, stroke_width=4)).arrange(RIGHT, buff=0.3),
            VGroup(Square(0.6, color=LAV, stroke_width=4), Square(1.0, color=LAV, stroke_width=4), Square(1.5, color=LAV, stroke_width=4)).arrange(RIGHT, buff=0.3),
            VGroup(eq_tri(ORIGIN, 0.4, CORAL), eq_tri(ORIGIN, 0.7, CORAL), eq_tri(ORIGIN, 1.0, CORAL)).arrange(RIGHT, buff=0.3),
        ).arrange(RIGHT, buff=0.8).move_to([0, 1.2, 0])
        for g in row:
            g.arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
        row.arrange(RIGHT, buff=0.8, aligned_edge=DOWN).move_to([0, 1.2, 0])
        caps = VGroup(*[tx(s, 26, c, SEMIBOLD).next_to(g, DOWN, buff=0.3) for s, c, g in
                        [("all circles", SKY, row[0]), ("all squares", LAV, row[1]), ("all equilateral triangles", CORAL, row[2])]])
        for g, c in zip(row, caps):
            self.play(LaggedStart(*[Create(m) for m in g], lag_ratio=0.3), FadeIn(c), run_time=1.1)
        note = chip("every congruent pair is similar, not every similar pair is congruent", AMBER, 24).move_to([0, -1.9, 0])
        self.play(FadeIn(note, shift=UP * 0.2), run_time=0.7)
        self.at(2)
        self.clear_stage(0.5)
        hd = tx("Two polygons (same number of sides) are similar if", 32, INK, SEMIBOLD).move_to([0, 2.3, 0])
        r1 = VGroup(chip("1", TEAL, 26), tx("corresponding angles are equal", 32, INK)).arrange(RIGHT, buff=0.3)
        r2 = VGroup(chip("2", AMBER, 26), tx("corresponding sides are in the same ratio", 32, INK)).arrange(RIGHT, buff=0.3)
        rr = VGroup(r1, r2).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, 1.0, 0])
        self.play(FadeIn(hd), run_time=0.6)
        self.play(FadeIn(r1, shift=RIGHT * 0.2), run_time=0.7)
        self.play(FadeIn(r2, shift=RIGHT * 0.2), run_time=0.7)
        self.at(3)
        a = photo(1.4, 1.0).move_to([-3.6, -1.6, 0])
        b = photo(1.8, 1.286).move_to([-0.6, -1.6, 0])
        la = tx("35 mm", 22, MUTED).next_to(a, DOWN, buff=0.15)
        lb = tx("45 mm", 22, MUTED).next_to(b, DOWN, buff=0.15)
        sf = mt(r"\text{scale factor} = \frac{45}{35}", size=40, color=AMBER).move_to([3.6, -1.6, 0])
        self.play(FadeIn(a), FadeIn(la), run_time=0.6)
        self.play(TransformFromCopy(a, b), FadeIn(lb), run_time=1.0)
        self.play(Write(sf), run_time=0.9)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        sq = Square(1.6, color=TEAL, stroke_width=4).move_to([-4.8, 1.1, 0])
        rc = Rectangle(width=3.0, height=1.3, color=TEAL, stroke_width=4).move_to([-1.6, 1.1, 0])
        c1 = tx("angles equal, sides not in one ratio", 24, MUTED).move_to([-3.2, -0.2, 0])
        x1 = cross_mark(CORAL, 0.35).next_to(c1, DOWN, buff=0.25)
        self.play(Create(sq), Create(rc), run_time=0.9)
        self.play(FadeIn(c1), run_time=0.5)
        self.play(Create(x1), run_time=0.4)
        self.at(1)
        sq2 = Square(1.6, color=LAV, stroke_width=4).move_to([2.0, 1.1, 0])
        rh = Polygon(P(3.6, 0.3), P(5.2, 0.3), P(6.0, 1.9), P(4.4, 1.9), color=LAV, stroke_width=4)
        c2 = tx("sides in one ratio, angles not equal", 24, MUTED).move_to([4.0, -0.2, 0])
        x2 = cross_mark(CORAL, 0.35).next_to(c2, DOWN, buff=0.25)
        self.play(Create(sq2), Create(rh), run_time=0.9)
        self.play(FadeIn(c2), run_time=0.5)
        self.play(Create(x2), run_time=0.4)
        self.at(2)
        self.clear_stage(0.5)
        qc = mcq(self, [r"In the following, the shapes which are always similar, are"],
                 [r"(A) any two equilateral triangles \qquad (B) square and rectangle",
                  r"(C) square and rhombus \qquad\qquad\quad (D) any two trapeziums"],
                 "SSLC 2025 · Q4 · 1 mark", y=1.6, size=32)
        self.at(3)
        t1 = eq_tri([-2.0, -1.7, 0], 0.7, AMBER)
        t2 = eq_tri([1.2, -1.45, 0], 1.1, AMBER)
        a1 = tx("60°, 60°, 60°", 24, AMBER).next_to(VGroup(t1, t2), RIGHT, buff=0.5)
        self.play(Create(t1), TransformFromCopy(t1, t2), FadeIn(a1), run_time=1.0)
        a = ans_left("(A) any two equilateral triangles", y=-3.2)
        a.move_to([0, -3.2, 0])
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


def tri_pts(A, B, C, t):
    return A + t * (B - A), A + t * (C - A)


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        d1 = VGroup(chip("1", TEAL, 24), tx("corresponding angles equal", 30)).arrange(RIGHT, buff=0.25)
        d2 = VGroup(chip("2", AMBER, 24), tx("corresponding sides in the same ratio", 30)).arrange(RIGHT, buff=0.25)
        hd = tx("Two triangles are similar if", 32, INK, SEMIBOLD)
        dd = VGroup(hd, d1, d2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 0.6, 0])
        self.play(FadeIn(hd), run_time=0.5)
        self.play(FadeIn(d1, shift=RIGHT * 0.2), FadeIn(d2, shift=RIGHT * 0.2), run_time=0.9)
        self.at(1)
        self.play(FadeOut(dd), run_time=0.4)
        A, B, C = P(-2.0, 2.2), P(-4.6, -2.6), P(1.0, -2.6)
        tri = Polygon(A, B, C, stroke_color=INK, stroke_width=4)
        labs = VGroup(lab("A", A, UP), lab("B", B, DL), lab("C", C, DR))
        self.play(Create(tri), FadeIn(labs), run_time=1.0)
        ticks = VGroup()
        for k in range(1, 5):
            p = A + k / 5 * (B - A)
            ticks.add(dot(p, MUTED))
        self.play(LaggedStart(*[FadeIn(t, scale=2) for t in ticks], lag_ratio=0.2), run_time=1.0)
        D, E = tri_pts(A, B, C, 0.6)
        dD = dot(D, TEAL)
        lD = lab("D", D, LEFT)
        self.play(FadeIn(dD, scale=2), FadeIn(lD), run_time=0.5)
        self.at(2)
        de = seg(D, E, AMBER, 5)
        pm = VGroup(parmark(D, E, AMBER), parmark(B, C, AMBER))
        lE = lab("E", E, RIGHT)
        self.play(Create(de), FadeIn(pm), FadeIn(lE), run_time=1.0)
        r1 = mt(r"\frac{AD}{DB} = \frac{3}{2}", size=44, color=TEAL).move_to([4.0, 1.2, 0])
        r2 = mt(r"\frac{AE}{EC} = \frac{3}{2}", size=44, color=AMBER).move_to([4.0, -0.4, 0])
        self.play(Write(r1), run_time=0.8)
        self.play(Write(r2), run_time=0.8)
        self.at(3)
        self.clear_stage(0.5)
        st = VGroup(*[tx(s, 32, INK) for s in [
            "If a line is drawn parallel to one side of a triangle",
            "to intersect the other two sides in distinct points,",
            "the other two sides are divided in the same ratio."]]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        bx = boxed(st, TEAL, 0.4).move_to([0, 0.5, 0])
        hdr = chip("Theorem 6.1  ·  Basic Proportionality (Thales) Theorem", TEAL, 26).next_to(bx, UP, buff=0.25)
        self.play(FadeIn(hdr), FadeIn(bx[0]), run_time=0.6)
        for m in st:
            self.play(Write(m), run_time=1.3)
        self.at(4)
        b1 = exam_badge("SSLC 2020 · Q13 · 1 mark")
        b2 = exam_badge("SSLC 2022 · Q15 · 1 mark")
        b3 = exam_badge("Proof: 4 marks · next video", color=LAV)
        bb = VGroup(b1, b2, b3).arrange(RIGHT, buff=0.3).next_to(bx, DOWN, buff=0.5).set_x(0)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bb], lag_ratio=0.3), run_time=1.0)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        A, B, C = P(4.2, 2.0), P(1.8, -2.6), P(6.4, -2.6)
        D, E = tri_pts(A, B, C, 0.45)
        tri = Polygon(A, B, C, stroke_color=INK, stroke_width=4)
        ad = seg(A, D, TEAL, 7)
        db = seg(D, B, AMBER, 7)
        ae = seg(A, E, TEAL, 7)
        ec = seg(E, C, AMBER, 7)
        de = seg(D, E, INK, 4)
        labs = VGroup(lab("A", A, UP), lab("B", B, DL), lab("C", C, DR), lab("D", D, LEFT), lab("E", E, RIGHT))
        pm = VGroup(parmark(D, E), parmark(B, C))
        self.play(Create(tri), FadeIn(labs), run_time=0.8)
        self.play(Create(de), FadeIn(pm), run_time=0.6)
        self.play(Create(ad), Create(ae), run_time=0.5)
        self.play(Create(db), Create(ec), run_time=0.5)
        f1 = mt(r"\frac{AD}{DB} = \frac{AE}{EC}", size=50).move_to([-3.2, 1.5, 0])
        f1.set_color_by_tex("", INK)
        c1 = tx("piece ÷ piece", 24, MUTED).next_to(f1, RIGHT, buff=0.4)
        self.play(Write(f1), FadeIn(c1), run_time=1.0)
        self.at(1)
        f2 = mt(r"\frac{AD}{AB} = \frac{AE}{AC}", size=50).next_to(f1, DOWN, buff=0.5).align_to(f1, LEFT)
        c2 = tx("piece ÷ whole", 24, MUTED).next_to(f2, RIGHT, buff=0.4)
        f3 = mt(r"\frac{DB}{AB} = \frac{EC}{AC}", size=50).next_to(f2, DOWN, buff=0.5).align_to(f1, LEFT)
        c3 = tx("piece ÷ whole", 24, MUTED).next_to(f3, RIGHT, buff=0.4)
        self.play(Write(f2), FadeIn(c2), run_time=1.0)
        self.play(Write(f3), FadeIn(c3), run_time=1.0)
        self.at(2)
        self.clear_stage(0.5)
        mcq(self, [r"In the figure, if $DE \parallel BC$, then the correct relation among the following is"],
            [r"(A) $\dfrac{AD}{AB}=\dfrac{AE}{EC}$ \qquad (B) $\dfrac{AD}{DB}=\dfrac{EC}{AE}$ \qquad "
             r"(C) $\dfrac{AD}{DB}=\dfrac{AE}{EC}$ \qquad (D) $\dfrac{DB}{AD}=\dfrac{AE}{EC}$"],
            "SSLC 2023 · Q6 · 1 mark", y=1.9, size=30)
        a = ans_left("(C)   AD/DB = AE/EC", y=-0.2)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.at(3)
        b = exam_badge("SSLC 2021 · Q28 · 1 mark")
        q2 = mt(r"XY \parallel BC:\quad (A)\ \frac{AX}{AB}=\frac{AC}{AY}\quad (B)\ \frac{AX}{BX}=\frac{AY}{CY}\quad (C)\ \frac{AX}{BX}=\frac{XY}{AY}\quad (D)\ \frac{AB}{BX}=\frac{AC}{AY}",
                size=34)
        if q2.width > 12:
            q2.scale_to_fit_width(12)
        g = VGroup(b, q2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([0, -1.7, 0])
        self.play(FadeIn(b), Write(q2), run_time=1.4)
        a2 = ans_left("(B)   AX/BX = AY/CY", y=-3.2)
        self.play(FadeIn(a2, shift=UP * 0.2), run_time=0.6)
        self.finish()


def bpt_fig(A, B, C, t, names=("A", "B", "C", "D", "E"), dirs=(UP, DL, DR, LEFT, RIGHT)):
    D, E = tri_pts(A, B, C, t)
    tri = Polygon(A, B, C, stroke_color=INK, stroke_width=4)
    de = seg(D, E, AMBER, 4)
    pm = VGroup(parmark(D, E), parmark(B, C))
    labs = VGroup(*[lab(n, p, d) for n, p, d in zip(names, [A, B, C, D, E], dirs)])
    return VGroup(tri, de, pm, labs), D, E


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        story(self, [r"In $\triangle ABC$, $DE \parallel BC$. If $AD = 5$ cm, $BD = 7$ cm and $AC = 18$ cm, find the length of $AE$."],
              "SSLC 2019 · Q17 · 2 marks", y=2.4, size=30)
        A, B, C = P(4.0, 1.2), P(1.9, -2.8), P(6.4, -2.8)
        fig, D, E = bpt_fig(A, B, C, 5 / 12)
        l5 = side_lab("5", A, D, TEAL, off=0.3)
        l7 = side_lab("7", D, B, TEAL, off=0.3)
        self.play(FadeIn(fig, shift=LEFT * 0.2), FadeIn(l5), FadeIn(l7), run_time=0.9)
        self.at(1)
        lx = side_lab("x", A, E, AMBER, off=0.3, flip=True)
        l18 = side_lab("18 - x", E, C, AMBER, off=0.55, flip=True)
        g = col([r"AE = x \;\Rightarrow\; EC = 18 - x"], -6.2, 1.0, size=38)
        self.play(FadeIn(lx), FadeIn(l18), Write(g[0]), run_time=1.0)
        self.at(2)
        g2 = col([r"\frac{AD}{DB} = \frac{AE}{EC}\;\Rightarrow\;\frac{5}{7} = \frac{x}{18 - x}",
                  r"5(18 - x) = 7x", r"90 = 12x"], -6.2, g.get_bottom()[1] - 0.35, size=38)
        write_lines(self, g2, 0.9)
        self.at(3)
        g3 = col([r"x = 7.5"], -6.2, g2.get_bottom()[1] - 0.3, size=40, color=TEAL)
        self.play(Write(g3), run_time=0.6)
        a = ans_left("AE = 7.5 cm   (7.5 : 10.5 = 5 : 7)")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        story(self, [r"In the following figure, $DE \parallel AB$. If $AD = 7$ cm, $CD = 5$ cm and $BC = 18$ cm, find $CE$."],
              "SSLC 2016 · Q21 · 2 marks", y=2.4, size=30)
        C, A, B = P(4.0, 1.2), P(1.9, -2.8), P(6.4, -2.8)
        fig, D, E = bpt_fig(C, A, B, 5 / 12, names=("C", "A", "B", "D", "E"))
        l5 = side_lab("5", C, D, TEAL, off=0.3)
        l7 = side_lab("7", D, A, TEAL, off=0.3)
        self.play(FadeIn(fig, shift=LEFT * 0.2), FadeIn(l5), FadeIn(l7), run_time=0.9)
        self.at(1)
        hl = VGroup(seg(C, D, TEAL, 8), seg(C, E, TEAL, 8))
        self.play(Create(hl), run_time=0.6)
        g = col([r"\frac{CD}{DA} = \frac{CE}{EB}"], -6.2, 1.0, size=40)
        self.play(Write(g), run_time=0.8)
        self.at(2)
        lx = side_lab("x", C, E, AMBER, off=0.3, flip=True)
        l18 = side_lab("18 - x", E, B, AMBER, off=0.55, flip=True)
        self.play(FadeIn(lx), FadeIn(l18), run_time=0.5)
        g2 = col([r"\frac{5}{7} = \frac{x}{18 - x}", r"12x = 90", r"x = 7.5"], -6.2, g.get_bottom()[1] - 0.35, size=38)
        g2[-1].set_color(TEAL)
        write_lines(self, g2, 0.8)
        a = ans_left("CE = 7.5 cm", y=-2.65)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.at(3)
        tip = chip("start the ratio at the vertex the line cuts off", AMBER, 24).align_to([-6.2, 0, 0], LEFT).set_y(-3.35)
        self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        story(self, [r"In the following figure, $AC \parallel BD$ and $CE \parallel DF$. If $OA = 12$ cm, $AB = 9$ cm,",
                     r"$OC = 8$ cm and $EF = 4.5$ cm, find $OE$."],
              "SSLC 2015 · Q23 · 2 marks", y=2.4, size=30)
        O, B, D, F = P(3.4, 1.0), P(1.6, -2.9), P(5.0, -2.9), P(6.5, -1.6)
        k = 4 / 7
        A, C, E = O + k * (B - O), O + k * (D - O), O + k * (F - O)
        lines = VGroup(seg(O, B), seg(O, D), seg(O, F), seg(A, C, SKY), seg(B, D, SKY), seg(C, E, LAV), seg(D, F, LAV))
        pm = VGroup(parmark(A, C, SKY), parmark(B, D, SKY), parmark(C, E, LAV, 2), parmark(D, F, LAV, 2))
        labs = VGroup(lab("O", O, UP), lab("A", A, LEFT), lab("B", B, DL), lab("C", C, DOWN, buff=0.15),
                      lab("D", D, DOWN), lab("E", E, UR, buff=0.08), lab("F", F, RIGHT))
        fig = VGroup(lines, pm, labs)
        self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        t1 = Polygon(O, B, D, stroke_width=0, fill_color=SKY, fill_opacity=0.25)
        self.play(FadeIn(t1), run_time=0.5)
        g = col([r"\triangle OBD:\ \frac{OA}{AB} = \frac{OC}{CD}", r"\frac{12}{9} = \frac{8}{CD} \;\Rightarrow\; CD = 6"],
                -6.2, 1.3, size=34)
        write_lines(self, g, 0.9)
        self.at(2)
        t2 = Polygon(O, D, F, stroke_width=0, fill_color=LAV, fill_opacity=0.25)
        self.play(FadeOut(t1), FadeIn(t2), run_time=0.5)
        g2 = col([r"\triangle ODF:\ \frac{OC}{CD} = \frac{OE}{EF} \Rightarrow \frac{8}{6} = \frac{OE}{4.5}"],
                 -6.2, g.get_bottom()[1] - 0.3, size=34)
        write_lines(self, g2, 0.9)
        self.at(3)
        g3 = col([r"OE = \frac{4.5 \times 8}{6} = 6"], -6.2, g2.get_bottom()[1] - 0.3, size=34, color=TEAL)
        self.play(Write(g3), run_time=0.8)
        a = ans_left("OE = 6 cm")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        story(self, [r"In trapezium $ABCD$, $AB \parallel DC$; $P$, $Q$ are on $AD$ and $BC$ with $PQ \parallel DC$.",
                     r"If $PD = 18$ cm, $BQ = 35$ cm and $QC = 15$ cm, then $AD$ is",
                     r"(A) 5 cm \quad (B) 50 cm \quad (C) 57 cm \quad (D) 60 cm"],
              "SSLC 2026 · Q8 · 1 mark", y=2.3, size=30)
        A, B, C, D = P(2.6, 0.4), P(5.0, 0.4), P(6.5, -2.8), P(1.4, -2.8)
        t = 0.7
        Pp, Q = A + t * (D - A), B + t * (C - B)
        G = A + t * (C - A)
        trap = Polygon(A, B, C, D, stroke_color=INK, stroke_width=4)
        pq = seg(Pp, Q, AMBER, 4)
        pm = VGroup(parmark(A, B), parmark(Pp, Q), parmark(D, C))
        labs = VGroup(lab("A", A, UL), lab("B", B, UR), lab("C", C, DR), lab("D", D, DL), lab("P", Pp, LEFT), lab("Q", Q, RIGHT))
        nums = VGroup(side_lab("18", Pp, D, TEAL, off=0.32, flip=True), side_lab("35", B, Q, TEAL, off=0.35),
                      side_lab("15", Q, C, TEAL, off=0.35))
        self.play(FadeIn(VGroup(trap, pq, pm, labs, nums), shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        ac = DashedLine(A, C, color=SKY, stroke_width=4)
        lg = lab("G", G, DOWN + LEFT * 0.3, SKY, 26)
        self.play(Create(ac), FadeIn(dot(G, SKY)), FadeIn(lg), run_time=0.9)
        self.at(2)
        g = col([r"\triangle ADC:\ \frac{AP}{PD} = \frac{AG}{GC}", r"\triangle CAB:\ \frac{CQ}{QB} = \frac{CG}{GA}",
                 r"\Rightarrow\ \frac{AP}{PD} = \frac{BQ}{QC}"], -6.2, 1.1, size=34)
        g[-1].set_color(AMBER)
        write_lines(self, g, 0.9)
        self.at(3)
        g2 = col([r"\frac{AP}{18} = \frac{35}{15} \Rightarrow AP = 42,\ AD = 60"], -6.2, g.get_bottom()[1] - 0.3, size=34)
        g2[-1].set_color(TEAL)
        write_lines(self, g2, 0.8)
        a = ans_left("(D) 60 cm", y=-3.15)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        st = VGroup(*[tx(s, 30, INK) for s in [
            "If a line divides any two sides of a triangle in the same ratio,",
            "then the line is parallel to the third side."]]).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        bx = boxed(st, LAV, 0.35).move_to([0, 1.85, 0])
        hdr = chip("Theorem 6.2  ·  converse of BPT", LAV, 24).next_to(bx, UP, buff=0.2, aligned_edge=LEFT)
        self.play(FadeIn(hdr), FadeIn(bx[0]), run_time=0.5)
        write_lines(self, st, 1.1)
        self.at(1)
        Pt, Qt, R = P(4.0, 0.6), P(1.9, -2.9), P(6.3, -2.9)
        E, F = tri_pts(Pt, Qt, R, 8 / 17)
        tri = Polygon(Pt, Qt, R, stroke_color=INK, stroke_width=4)
        ef = seg(E, F, AMBER, 4)
        labs = VGroup(lab("P", Pt, UP), lab("Q", Qt, DL), lab("R", R, DR), lab("E", E, LEFT), lab("F", F, RIGHT))
        nums = VGroup(side_lab("4", Pt, E, TEAL, off=0.3), side_lab("4.5", E, Qt, TEAL, off=0.4),
                      side_lab("8", Pt, F, TEAL, off=0.3, flip=True), side_lab("9", F, R, TEAL, off=0.3, flip=True))
        bdg = exam_badge("Textbook Ex 6.2 · Q2 (ii)", color=LAV).move_to([-3.4, 0.55, 0])
        self.play(FadeIn(bdg), FadeIn(VGroup(tri, ef, labs, nums), shift=LEFT * 0.2), run_time=0.9)
        g = col([r"\frac{PE}{EQ} = \frac{4}{4.5} = \frac{8}{9}", r"\frac{PF}{FR} = \frac{8}{9}"], -6.2, -0.1, size=38)
        write_lines(self, g, 0.9)
        a = ans_left("same ratio  ⇒  EF || QR", y=-2.6)
        self.play(FadeIn(a, shift=UP * 0.2), FadeIn(VGroup(parmark(E, F), parmark(Qt, R))), run_time=0.7)
        self.at(2)
        self.clear_stage(0.5)
        story(self, [r"In the figure, $D$ and $E$ are the mid-points of sides $AB$ and $AC$ respectively.",
                     r"If $DE = 4$ cm, then write the measure of $BC$."], "SSLC 2026 · Q12 · 1 mark", y=2.3, size=30)
        A, B, C = P(4.0, 0.7), P(1.8, -2.9), P(6.4, -2.9)
        fig, D, E2 = bpt_fig(A, B, C, 0.5)
        fig[2].set_opacity(0)
        def tick(p, q):
            u = (q - p) / np.linalg.norm(q - p)
            v = np.array([-u[1], u[0], 0])
            m = (p + q) / 2
            return Line(m - v * 0.13, m + v * 0.13, color=TEAL, stroke_width=4)
        ticks = VGroup(*[tick(p, q) for p, q in [(A, D), (D, B), (A, E2), (E2, C)]])
        l4 = side_lab("4", D, E2, AMBER, off=0.3)
        self.play(FadeIn(fig, shift=LEFT * 0.2), FadeIn(ticks), FadeIn(l4), run_time=0.9)
        self.at(3)
        g = col([r"\frac{AD}{DB} = 1 = \frac{AE}{EC}", r"\Rightarrow DE \parallel BC", r"DE = \tfrac{1}{2}\,BC", r"BC = 2 \times 4 = 8"],
                -6.2, 0.6, size=38)
        g[-1].set_color(TEAL)
        write_lines(self, g, 0.8)
        self.play(FadeIn(VGroup(parmark(D, E2), parmark(B, C))), run_time=0.4)
        a = ans_left("BC = 8 cm")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        rows = [("similar", "equal angles + sides in one ratio", TEAL),
                ("BPT", "DE || BC  ⇒  AD/DB = AE/EC", AMBER),
                ("converse", "AD/DB = AE/EC  ⇒  DE || BC", LAV)]
        g = VGroup(*[VGroup(chip(a, c, 24), tx(b, 30)).arrange(RIGHT, buff=0.4) for a, b, c in rows]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        bx = boxed(g, TEAL, 0.35).move_to([0, 1.2, 0])
        self.play(FadeIn(bx[0]), run_time=0.4)
        for r in g:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.7)
        self.at(1)
        ex = VGroup(exam_badge("statement · 1"), exam_badge("ratio MCQ · 1"), exam_badge("numerical · 2"),
                    exam_badge("proof · 4", color=LAV)).arrange(RIGHT, buff=0.3).next_to(bx, DOWN, buff=0.45)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in ex], lag_ratio=0.25), run_time=1.0)
        self.at(2)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        items = [
            r"1.\ DE \parallel BC,\ AD = 1.5,\ DB = 3,\ AE = 1.\ \text{Find } EC.",
            r"2.\ DE \parallel BC,\ DB = 7.2,\ AE = 1.8,\ EC = 5.4.\ \text{Find } AD.",
            r"3.\ PE = 3.9,\ EQ = 3,\ PF = 3.6,\ FR = 2.4.\ \text{Is } EF \parallel QR?",
            r"4.\ DE \parallel AB,\ CD = 3,\ EC = 4,\ BE = 6.\ \text{Find } DA.",
            r"5.\ DE \parallel BC,\ AD = x,\ DB = x - 2,\ AE = x + 2,\ EC = x - 1.\ \text{Find } x."]
        pg = VGroup(*[mt(s, size=34) for s in items]).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 0.0, 0])
        src = tx("Q1–3: Exercise 6.2 Q1, Q2(i)  ·  Q4–5: LBA Question Bank 2026-27  ·  answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.4)
        nx = chip("Next: proof of the Basic Proportionality Theorem", TEAL, 26).move_to([0, -3.2, 0])
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.25), run_time=2.0)
        self.play(FadeIn(src), FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
