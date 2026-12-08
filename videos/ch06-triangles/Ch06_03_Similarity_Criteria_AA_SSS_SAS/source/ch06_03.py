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


import math


def tri_pts(A, B, C, t):
    return A + t * (B - A), A + t * (C - A)


def tri_sides(a, b, c, B, s=1.0):
    """BC=a, CA=b, AB=c; B is the bottom-left point; returns A, B, C"""
    x = (c * c - b * b + a * a) / (2 * a)
    y = math.sqrt(max(c * c - x * x, 0))
    return B + P(x * s, y * s), B, B + P(a * s, 0)


def tri_ang(base, angB, angC, B, s=1.0):
    angA = 180 - angB - angC
    c = base * math.sin(math.radians(angC)) / math.sin(math.radians(angA))
    A = B + P(c * math.cos(math.radians(angB)) * s, c * math.sin(math.radians(angB)) * s)
    return A, B, B + P(base * s, 0)


def arc_at(V, P1, P2, r=0.4, color=AMBER, sw=3):
    a1 = math.atan2(P1[1] - V[1], P1[0] - V[0])
    a2 = math.atan2(P2[1] - V[1], P2[0] - V[0])
    d = (a2 - a1 + PI) % TAU - PI
    return Arc(radius=r, start_angle=a1, angle=d, arc_center=V, color=color, stroke_width=sw)


def ang_lab(s, V, P1, P2, r=0.75, color=AMBER, size=24):
    u1 = (P1 - V) / np.linalg.norm(P1 - V)
    u2 = (P2 - V) / np.linalg.norm(P2 - V)
    m = (u1 + u2) / np.linalg.norm(u1 + u2)
    return mt(s, size=size, color=color).move_to(V + m * r)


def rsq(V, P1, P2, s=0.2, color=MUTED):
    u = (P1 - V) / np.linalg.norm(P1 - V)
    v = (P2 - V) / np.linalg.norm(P2 - V)
    return VMobject(stroke_color=color, stroke_width=3).set_points_as_corners([V + u * s, V + u * s + v * s, V + v * s])


def tri_mob(A, B, C, names, color=INK, dirs=(UP, DL, DR), size=30, fill=None):
    t = Polygon(A, B, C, stroke_color=color, stroke_width=4)
    if fill:
        t.set_fill(fill, 0.18)
    labs = VGroup(*[lab(n, p, d, INK, size) for n, p, d in zip(names, [A, B, C], dirs)])
    return VGroup(t, labs)


def theorem(self, title, lines, color=TEAL, y=0.3, size=32):
    st = VGroup(*[tx(s, size, INK) for s in lines]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    bx = boxed(st, color, 0.38).move_to([0, y, 0])
    hdr = chip(title, color, 26).next_to(bx, UP, buff=0.22, aligned_edge=LEFT)
    self.play(FadeIn(hdr), FadeIn(bx[0]), run_time=0.5)
    for m in st:
        self.play(Write(m), run_time=1.1)
    return VGroup(hdr, bx)


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        g0 = Line(P(-6.5, -2.2), P(6.5, -2.2), color=MUTED, stroke_width=3)
        tw = Rectangle(width=0.7, height=4.0, stroke_color=INK, stroke_width=3, fill_color=PANEL2, fill_opacity=1).move_to([-3.0, -0.2, 0])
        st = Line(P(2.6, -2.2), P(2.6, -1.0), color=AMBER, stroke_width=6)
        T1, T2 = P(-3.0, 1.8), P(2.6, -1.0)
        S1_, S2_ = P(3.2, -2.2), P(4.4, -2.2)
        sh1 = Line(P(-3.0, -2.2), S1_, color=LAV, stroke_width=6)
        sh2 = Line(P(2.6, -2.2), S2_, color=LAV, stroke_width=6)
        r1 = DashedLine(T1, S1_, color=AMBER, stroke_width=3)
        r2 = DashedLine(T2, S2_, color=AMBER, stroke_width=3)
        self.play(Create(g0), FadeIn(tw), Create(st), run_time=1.0)
        self.play(Create(sh1), Create(sh2), Create(r1), Create(r2), run_time=1.2)
        f1 = Polygon(T1, P(-3.0, -2.2), S1_, stroke_width=0, fill_color=TEAL, fill_opacity=0.18)
        f2 = Polygon(T2, P(2.6, -2.2), S2_, stroke_width=0, fill_color=TEAL, fill_opacity=0.4)
        q = tx("same shape  →  similar triangles", 30, TEAL, SEMIBOLD).move_to([0, 2.6, 0])
        self.play(FadeIn(f1), FadeIn(f2), FadeIn(q), run_time=0.8)
        self.at(1)
        self.clear_stage(0.5)
        cs = VGroup(chip("AA", TEAL, 40), chip("SSS", AMBER, 40), chip("SAS", LAV, 40)).arrange(RIGHT, buff=0.8).move_to([0, 0.4, 0])
        n6 = tx("not 6 checks, just 3 quick tests", 30, MUTED).next_to(cs, DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in cs], lag_ratio=0.3), run_time=1.2)
        self.play(FadeIn(n6), run_time=0.5)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Triangles", 80, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Criteria for Similarity: AA, SSS, SAS", 42, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 6  ·  Video 3", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        A, B, C = tri_ang(3.0, 60, 45, P(-5.8, -2.2), 0.8)
        D, E, F = tri_ang(3.0, 60, 45, P(1.0, -2.4), 1.3)
        t1 = tri_mob(A, B, C, "ABC")
        t2 = tri_mob(D, E, F, "DEF")
        cols = [TEAL, AMBER, LAV]
        arcs = VGroup(*[arc_at(V, P1, P2, 0.35, c) for (V, P1, P2), c in zip([(A, B, C), (B, C, A), (C, A, B)], cols)],
                      *[arc_at(V, P1, P2, 0.4, c) for (V, P1, P2), c in zip([(D, E, F), (E, F, D), (F, D, E)], cols)])
        nt = mt(r"\triangle ABC \sim \triangle DEF", size=56).move_to([0, 2.3, 0])
        self.play(Create(t1[0]), Create(t2[0]), FadeIn(t1[1]), FadeIn(t2[1]), run_time=1.0)
        self.play(Write(nt), run_time=0.9)
        self.at(1)
        self.play(FadeIn(arcs), run_time=0.6)
        pairs = VGroup(*[chip(f"{a} ↔ {b}", c, 24) for a, b, c in zip("ABC", "DEF", cols)]).arrange(RIGHT, buff=0.3).move_to([-2.6, 1.3, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pairs], lag_ratio=0.3), run_time=1.0)
        r = mt(r"\frac{AB}{DE} = \frac{BC}{EF} = \frac{CA}{FD}", size=40, color=INK).next_to(pairs, RIGHT, buff=0.6)
        self.play(Write(r), run_time=1.0)
        self.at(2)
        self.play(FadeOut(nt), run_time=0.3)
        w = mt(r"\triangle ABC \sim \triangle EDF", size=48, color=CORAL).move_to([-2.8, 2.4, 0])
        x = cross_mark(CORAL, 0.3).next_to(w, RIGHT, buff=0.4)
        ok = mt(r"\triangle BAC \sim \triangle EDF", size=48, color=TEAL).move_to([3.6, 2.4, 0])
        tk = tick_mark(TEAL, 0.3).next_to(ok, LEFT, buff=0.3)
        self.play(Write(w), Create(x), run_time=0.9)
        self.play(Write(ok), Create(tk), run_time=0.9)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        A, B, C = tri_ang(3, 60, 40, P(-5.8, -2.4), 0.75)
        D, E, F = tri_ang(5, 60, 40, P(0.2, -2.4), 0.75)
        bc = seg(B, C, INK, 4)
        ef = seg(E, F, INK, 4)
        l3 = lab(r"3\text{ cm}", (B + C) / 2, DOWN, MUTED, 26)
        l5 = lab(r"5\text{ cm}", (E + F) / 2, DOWN, MUTED, 26)
        self.play(Create(bc), Create(ef), FadeIn(l3), FadeIn(l5), run_time=0.8)
        t1 = tri_mob(A, B, C, "ABC")
        t2 = tri_mob(D, E, F, "DEF")
        ang = VGroup(arc_at(B, C, A, 0.35, TEAL), arc_at(C, A, B, 0.35, AMBER), arc_at(E, F, D, 0.4, TEAL), arc_at(F, D, E, 0.4, AMBER),
                     ang_lab(r"60^\circ", B, C, A, 0.75, TEAL), ang_lab(r"40^\circ", C, A, B, 0.8), ang_lab(r"60^\circ", E, F, D, 0.8, TEAL), ang_lab(r"40^\circ", F, D, E, 0.85))
        self.play(FadeIn(ang), run_time=0.6)
        self.play(Create(t1[0]), Create(t2[0]), FadeIn(t1[1]), FadeIn(t2[1]), run_time=1.2)
        a80 = VGroup(ang_lab(r"80^\circ", A, B, C, 0.6, LAV), ang_lab(r"80^\circ", D, E, F, 0.7, LAV))
        self.play(FadeIn(a80), run_time=0.5)
        self.at(1)
        r = VGroup(*[mt(s, size=36, color=TEAL) for s in [r"\frac{BC}{EF} = \frac{3}{5} = 0.6", r"\frac{AB}{DE} = 0.6", r"\frac{CA}{FD} = 0.6"]]).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.8, 0.3, 0])
        write_lines(self, r, 0.7)
        self.at(2)
        self.clear_stage(0.5)
        th = theorem(self, "Theorem 6.3  ·  AAA criterion", ["If in two triangles, corresponding angles are equal,",
                                                              "then their corresponding sides are in the same ratio",
                                                              "(or proportion) and hence the two triangles are similar."])
        self.at(3)
        aa = chip("AA:  two angles equal  ⇒  third equal (sum 180°)  ⇒  similar", AMBER, 26).next_to(th, DOWN, buff=0.5)
        self.play(FadeIn(aa, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        A, B, C = tri_sides(6, 8, 3, P(-6.0, -2.4), 0.36)
        D, E, F = tri_sides(9, 12, 4.5, P(-2.6, -2.4), 0.36)
        t1 = tri_mob(A, B, C, "ABC")
        t2 = tri_mob(D, E, F, "DEF")
        sl = VGroup(side_lab("3", A, B, MUTED, 24, flip=False), side_lab("6", B, C, MUTED, 24, flip=True), side_lab("8", C, A, MUTED, 24, flip=True),
                    side_lab("4.5", D, E, MUTED, 24, 0.4), side_lab("9", E, F, MUTED, 24, flip=True), side_lab("12", F, D, MUTED, 24, flip=True))
        self.play(Create(t1[0]), Create(t2[0]), FadeIn(t1[1]), FadeIn(t2[1]), FadeIn(sl), run_time=1.2)
        self.at(1)
        r = mt(r"\frac{AB}{DE} = \frac{3}{4.5},\;\; \frac{BC}{EF} = \frac{6}{9},\;\; \frac{CA}{FD} = \frac{8}{12}", size=34).move_to([3.2, 1.4, 0])
        r2 = mt(r"\text{each} = \frac{2}{3}", size=40, color=AMBER).next_to(r, DOWN, buff=0.35)
        self.play(Write(r), run_time=1.0)
        self.play(Write(r2), run_time=0.6)
        cols = [TEAL, AMBER, LAV]
        arcs = VGroup(*[arc_at(V, P1, P2, 0.3, c) for (V, P1, P2), c in zip([(A, B, C), (B, C, A), (C, A, B)], cols)],
                      *[arc_at(V, P1, P2, 0.35, c) for (V, P1, P2), c in zip([(D, E, F), (E, F, D), (F, D, E)], cols)])
        self.play(Create(arcs), run_time=0.8)
        self.at(2)
        self.clear_stage(0.5)
        theorem(self, "Theorem 6.4  ·  SSS criterion", ["If in two triangles, sides of one triangle are proportional to",
                                                         "the sides of the other triangle, then their corresponding",
                                                         "angles are equal and hence the two triangles are similar."])
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        def sas(Apos, ab, ac, s):
            A = Apos
            B = A + P(ab * s, 0)
            C = A + P(ac * s * math.cos(math.radians(50)), ac * s * math.sin(math.radians(50)))
            return A, B, C
        A, B, C = sas(P(-6.0, -2.0), 2, 4, 0.75)
        D, E, F = sas(P(-2.6, -2.2), 3, 6, 0.75)
        t1 = tri_mob(A, B, C, "ABC", dirs=(DL, DR, UP))
        t2 = tri_mob(D, E, F, "DEF", dirs=(DL, DR, UP))
        sl = VGroup(side_lab("2", A, B, TEAL, 24, flip=True), side_lab("4", A, C, TEAL, 24),
                    side_lab("3", D, E, TEAL, 24, flip=True), side_lab("6", D, F, TEAL, 24))
        an = VGroup(arc_at(A, B, C, 0.4, AMBER), arc_at(D, E, F, 0.45, AMBER), ang_lab(r"50^\circ", A, B, C, 0.75), ang_lab(r"50^\circ", D, E, F, 0.8))
        self.play(Create(t1[0]), Create(t2[0]), FadeIn(t1[1]), FadeIn(t2[1]), run_time=1.0)
        self.play(FadeIn(sl), FadeIn(an), run_time=0.7)
        self.at(1)
        hl = VGroup(seg(A, B, TEAL, 8), seg(A, C, TEAL, 8), seg(D, E, TEAL, 8), seg(D, F, TEAL, 8))
        self.play(Create(hl), Indicate(an, color=AMBER), run_time=1.0)
        r = mt(r"\frac{AB}{DE} = \frac{AC}{DF} = \frac{2}{3},\;\; \angle A = \angle D", size=36).move_to([3.4, 1.4, 0])
        nt = chip("the angle between the two sides", AMBER, 24).next_to(r, DOWN, buff=0.4)
        self.play(Write(r), run_time=1.0)
        self.play(FadeIn(nt), run_time=0.5)
        self.at(2)
        self.clear_stage(0.5)
        theorem(self, "Theorem 6.5  ·  SAS criterion", ["If one angle of a triangle is equal to one angle of the other",
                                                         "triangle and the sides including these angles are",
                                                         "proportional, then the two triangles are similar."], LAV)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        story(self, [r"In the given figure, write the similarity criterion used to show that $\triangle ABC \sim \triangle QRP$."],
              "SSLC 2025 · Q16 · 1 mark", y=2.4, size=30)
        A, B, C = tri_sides(2.5, 3, 2, P(0.5, -2.6), 0.62)
        Q, R, Pp = tri_sides(5, 6, 4, P(3.2, -2.6), 0.62)
        t1 = tri_mob(A, B, C, "ABC")
        t2 = tri_mob(Q, R, Pp, "QRP")
        sl = VGroup(side_lab("2", A, B, MUTED, 24, 0.3), side_lab("2.5", B, C, MUTED, 24, 0.3, flip=True), side_lab("3", C, A, MUTED, 24, 0.3, flip=True),
                    side_lab("4", Q, R, MUTED, 24, 0.3), side_lab("5", R, Pp, MUTED, 24, 0.3, flip=True), side_lab("6", Pp, Q, MUTED, 24, 0.3, flip=True))
        self.play(FadeIn(VGroup(t1, t2, sl), shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        g = col([r"\frac{AB}{QR} = \frac{2}{4} = \frac{1}{2}", r"\frac{BC}{RP} = \frac{2.5}{5} = \frac{1}{2}", r"\frac{CA}{PQ} = \frac{3}{6} = \frac{1}{2}"], -6.2, 1.2, size=38)
        write_lines(self, g, 0.8)
        self.at(2)
        a = ans_left("SSS similarity criterion")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        story(self, [r"Observe the given two triangles and then identify the length of $DF$:",
                     r"(A) $6\sqrt2$ cm \quad (B) $3\sqrt2$ cm \quad (C) 4.2 cm \quad (D) 8.4 cm"],
              "SSLC 2021 · Q29 · 1 mark", y=2.4, size=30)
        A, B, C = tri_ang(6, 60, 40, P(0.0, -2.7), 0.3)
        D, E, F = tri_ang(12, 60, 40, P(2.7, -2.7), 0.3)
        t1 = tri_mob(A, B, C, "ABC", size=26)
        t2 = tri_mob(D, E, F, "DEF", size=26)
        sl = VGroup(side_lab("3.8", A, B, MUTED, 22, 0.35, flip=True), side_lab("6", B, C, MUTED, 22, 0.25, flip=True), side_lab(r"3\sqrt2", C, A, MUTED, 22, 0.45, flip=True),
                    side_lab("7.6", D, E, MUTED, 22, 0.35, flip=True), side_lab("12", E, F, MUTED, 22, 0.25, flip=True), side_lab("?", F, D, CORAL, 26, 0.3, flip=True))
        an = VGroup(arc_at(B, C, A, 0.3, AMBER), arc_at(E, F, D, 0.35, AMBER), ang_lab(r"60^\circ", B, C, A, 0.55, AMBER, 18), ang_lab(r"60^\circ", E, F, D, 0.65, AMBER, 20))
        self.play(FadeIn(VGroup(t1, t2, sl, an), shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        g = col([r"\frac{DE}{AB} = \frac{7.6}{3.8} = 2,\;\; \frac{EF}{BC} = \frac{12}{6} = 2", r"\angle E = \angle B = 60^\circ", r"\triangle DEF \sim \triangle ABC \;(\text{SAS})"], -6.2, 1.0, size=34)
        write_lines(self, g, 0.9)
        self.at(2)
        g2 = col([r"DF = 2 \times AC = 2 \times 3\sqrt2 = 6\sqrt2"], -6.2, g.get_bottom()[1] - 0.3, size=34, color=TEAL)
        self.play(Write(g2), run_time=0.8)
        a = ans_left("(A) 6√2 cm")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        story(self, [r"Observe the figure and find $\angle P$. \;($\angle A = 80^\circ$, $\angle B = 60^\circ$; $AB = 3.8$, $BC = 6$, $CA = 3\sqrt3$;",
                     r"$RQ = 7.6$, $QP = 12$, $PR = 6\sqrt3$)"],
              "Textbook Example 5 · p.90", y=2.4, size=28, color=LAV)
        A, B, C = tri_ang(6, 60, 40, P(0.0, -2.7), 0.3)
        R, Q, Pp = tri_ang(12, 60, 40, P(2.7, -2.7), 0.3)
        t1 = tri_mob(A, B, C, "ABC", size=26)
        t2 = tri_mob(R, Q, Pp, "RQP", size=26)
        an = VGroup(ang_lab(r"80^\circ", A, B, C, 0.42, AMBER, 18), ang_lab(r"60^\circ", B, C, A, 0.6, AMBER, 18), ang_lab("?", Pp, R, Q, 0.6, CORAL, 26))
        self.play(FadeIn(VGroup(t1, t2, an), shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        g = col([r"\frac{AB}{RQ} = \frac{BC}{QP} = \frac{CA}{PR} = \frac{1}{2}", r"\triangle ABC \sim \triangle RQP \;(\text{SSS})", r"C \leftrightarrow P \;\Rightarrow\; \angle P = \angle C"], -6.2, 1.0, size=34)
        write_lines(self, g, 0.9)
        self.at(2)
        g2 = col([r"\angle C = 180^\circ - 80^\circ - 60^\circ = 40^\circ"], -6.2, g.get_bottom()[1] - 0.3, size=34, color=TEAL)
        self.play(Write(g2), run_time=0.8)
        a = ans_left("∠P = 40°")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        story(self, [r"In the figure, if $\triangle POQ \sim \triangle SOR$ and $PQ : RS = 1 : 2$, then $OP : OS$ is",
                     r"(A) 1 : 2 \quad (B) 2 : 1 \quad (C) 3 : 1 \quad (D) 1 : 3"],
              "SSLC 2020 · Q5 · 1 mark", y=2.4, size=30)
        O = P(4.0, -0.6)
        Pp, Q = P(2.9, 0.5), P(4.8, 0.5)
        S, R = O + 2 * (O - Pp), O + 2 * (O - Q)
        fig = VGroup(seg(Pp, Q), seg(S, R), seg(Pp, S), seg(Q, R), parmark(Pp, Q), parmark(R, S),
                     lab("P", Pp, UL), lab("Q", Q, UR), lab("O", O, LEFT, buff=0.2), lab("S", S, DR), lab("R", R, DL))
        self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        pairs = VGroup(*[chip(s, c, 24) for s, c in [("P ↔ S", TEAL), ("O ↔ O", AMBER), ("Q ↔ R", LAV)]]).arrange(RIGHT, buff=0.3)
        pairs.align_to([-6.2, 0, 0], LEFT).set_y(0.9)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pairs], lag_ratio=0.3), run_time=1.0)
        hl = VGroup(seg(O, Pp, TEAL, 7), seg(O, S, TEAL, 7))
        self.play(Create(hl), run_time=0.6)
        self.at(2)
        g = col([r"\frac{OP}{OS} = \frac{PQ}{SR} = \frac{1}{2}"], -6.2, 0.1, size=42)
        self.play(Write(g), run_time=0.9)
        a = ans_left("(A) 1 : 2", y=-1.6)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        story(self, [r"$\triangle ABC \sim \triangle PQR$. In $\triangle ABC$, $\angle A = 55^\circ$, $\angle C = 35^\circ$ and the sides of $\triangle ABC$ are in the",
                     r"ratio $3 : 4 : 5$. If the perimeter of $\triangle PQR$ is 60 cm, find the measure of sides and angles of $\triangle PQR$."],
              "SSLC 2026 · Q27 · 3 marks", y=2.4, size=28)
        Q = P(3.2, -2.7)
        Pp = Q + P(0, 2.4)
        R = Q + P(3.2, 0)
        fig = VGroup(Polygon(Pp, Q, R, stroke_color=INK, stroke_width=4), rsq(Q, R, Pp),
                     lab("P", Pp, UP), lab("Q", Q, DL), lab("R", R, DR))
        self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.8)
        self.at(1)
        g = col([r"\angle B = 180^\circ - 55^\circ - 35^\circ = 90^\circ", r"\angle P = 55^\circ,\ \angle Q = 90^\circ,\ \angle R = 35^\circ"], -6.2, 1.1, size=34)
        write_lines(self, g, 0.9)
        an = VGroup(ang_lab(r"55^\circ", Pp, Q, R, 0.65, AMBER, 22), ang_lab(r"35^\circ", R, Pp, Q, 0.85, AMBER, 22))
        self.play(FadeIn(an), run_time=0.5)
        self.at(2)
        g2 = col([r"3k + 4k + 5k = 60 \;\Rightarrow\; k = 5"], -6.2, g.get_bottom()[1] - 0.35, size=34)
        self.play(Write(g2), run_time=0.9)
        self.at(3)
        g3 = col([r"15,\ 20,\ 25 \text{ cm}", r"15^2 + 20^2 = 25^2 \;\checkmark"], -6.2, g2.get_bottom()[1] - 0.3, size=34, color=TEAL)
        write_lines(self, g3, 0.8)
        sl = VGroup(side_lab("15", Pp, Q, TEAL, 26, 0.35), side_lab("20", Q, R, TEAL, 26, 0.35), side_lab("25", R, Pp, TEAL, 26, 0.35))
        self.play(FadeIn(sl), run_time=0.5)
        a = ans_left("sides 15, 20, 25 cm;  ∠P 55°, ∠Q 90°, ∠R 35°", size=24)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        story(self, [r"In $\triangle XYZ$ ($\angle Y = 90^\circ$), $P$ is any point on $XY$ and $PQ \perp XZ$.",
                     r"If $XP = 4$ cm, $XY = 16$ cm and $XZ = 24$ cm, find $XQ$."],
              "SSLC 2017 · Q25 · 2 marks", y=2.4, size=30)
        X, Y, Z = P(1.4, -2.7), P(5.0, -2.7), P(5.0, 0.6)
        u = (Z - X) / np.linalg.norm(Z - X)
        Pp = X + (Y - X) * 0.42
        Q = X + np.dot(Pp - X, u) * u
        fig = VGroup(Polygon(X, Y, Z, stroke_color=INK, stroke_width=4), seg(Pp, Q, AMBER, 4), rsq(Y, X, Z), rsq(Q, Pp, Z),
                     lab("X", X, DL), lab("Y", Y, DR), lab("Z", Z, UR), lab("P", Pp, DOWN), lab("Q", Q, UL))
        self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        sm = Polygon(X, Q, Pp, stroke_width=0, fill_color=TEAL, fill_opacity=0.4)
        self.play(FadeIn(sm), run_time=0.5)
        g = col([r"\angle X \text{ common},\ \angle XQP = \angle XYZ = 90^\circ", r"\triangle XQP \sim \triangle XYZ \;(\text{AA})"], -6.2, 1.1, size=34)
        write_lines(self, g, 0.9)
        self.at(2)
        g2 = col([r"\frac{XQ}{XY} = \frac{XP}{XZ} \;\Rightarrow\; \frac{XQ}{16} = \frac{4}{24}"], -6.2, g.get_bottom()[1] - 0.35, size=34)
        self.play(Write(g2), run_time=0.9)
        self.at(3)
        g3 = col([r"XQ = \frac{16 \times 4}{24} = \frac{8}{3}"], -6.2, g2.get_bottom()[1] - 0.3, size=34, color=TEAL)
        self.play(Write(g3), run_time=0.8)
        a = ans_left("XQ = 8/3 cm")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S12(Base):
    sid = "s12"

    def construct(self):
        self.backdrop()
        story(self, [r"A girl of height 90 cm walks away from the base of a lamp-post at 1.2 m/s.",
                     r"The lamp is 3.6 m above the ground. Find the length of her shadow after 4 seconds."],
              "Textbook Example 7 · p.91", y=2.4, size=30, color=LAV)
        Bp, Ap = P(0.6, -2.7), P(0.6, 0.9)
        Dp, Cp = P(4.6, -2.7), P(4.6, -1.8)
        Ep = P(6.0, -2.7)
        g0 = Line(P(0.2, -2.7), P(6.6, -2.7), color=MUTED, stroke_width=3)
        post = seg(Bp, Ap, INK, 6)
        bulb = Dot(Ap, radius=0.12, color=AMBER)
        girl = seg(Dp, Cp, TEAL, 7)
        ray = DashedLine(Ap, Ep, color=AMBER, stroke_width=3)
        sh = seg(Dp, Ep, LAV, 7)
        labs = VGroup(lab("A", Ap, LEFT), lab("B", Bp, DOWN), lab("C", Cp, UP + RIGHT * 0.3), lab("D", Dp, DOWN), lab("E", Ep, DOWN),
                      side_lab("3.6", Bp, Ap, MUTED, 24, 0.35), side_lab("0.9", Dp, Cp, MUTED, 24, 0.35), lab("4.8", (Bp + Dp) / 2, DOWN, MUTED, 24),
                      lab("x", (Dp + Ep) / 2, DOWN, LAV, 26))
        self.play(Create(g0), Create(post), FadeIn(bulb), run_time=0.7)
        self.play(Create(girl), Create(ray), Create(sh), FadeIn(labs), run_time=1.0)
        self.at(1)
        g = col([r"BD = 1.2 \times 4 = 4.8 \text{ m}", r"\angle B = \angle D = 90^\circ,\ \angle E \text{ common}", r"\triangle ABE \sim \triangle CDE \;(\text{AA})"], -6.2, 1.1, size=32)
        write_lines(self, g, 0.85)
        big = Polygon(Ap, Bp, Ep, stroke_width=0, fill_color=AMBER, fill_opacity=0.15)
        small = Polygon(Cp, Dp, Ep, stroke_width=0, fill_color=TEAL, fill_opacity=0.45)
        self.play(FadeIn(big), FadeIn(small), run_time=0.6)
        self.at(2)
        g2 = col([r"\frac{4.8 + x}{x} = \frac{3.6}{0.9} = 4", r"4.8 + x = 4x \;\Rightarrow\; x = 1.6"], -6.2, g.get_bottom()[1] - 0.3, size=32)
        g2[-1].set_color(TEAL)
        write_lines(self, g2, 0.9)
        a = ans_left("shadow = 1.6 m")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S13(Base):
    sid = "s13"

    def construct(self):
        self.backdrop()
        rows = [("AA", "two angles equal", TEAL), ("SSS", "three sides in one ratio", AMBER),
                ("SAS", "two sides in one ratio + included angle equal", LAV)]
        g = VGroup(*[VGroup(chip(a, c, 28), tx(b, 32)).arrange(RIGHT, buff=0.4) for a, b, c in rows]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        bx = boxed(g, TEAL, 0.35).move_to([0, 0.9, 0])
        nt = chip("then write the vertices in matching order", AMBER, 26).next_to(bx, DOWN, buff=0.45)
        self.play(FadeIn(bx[0]), run_time=0.3)
        for r in g:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
        self.play(FadeIn(nt), run_time=0.5)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        items = [r"1. Ex 6.3 Q2: $\triangle ODC \sim \triangle OBA$, $\angle BOC = 125^\circ$, $\angle CDO = 70^\circ$. Find $\angle DOC$, $\angle DCO$, $\angle OAB$.",
                 r"2. $\triangle ABC \sim \triangle DEF$, $2AB = DE$ and $BC = 8$ cm. Find $EF$. \;(LBA bank)",
                 r"3. Ex 6.3 Q3: diagonals of trapezium $ABCD$ ($AB \parallel DC$) meet at $O$. Show $\dfrac{OA}{OC} = \dfrac{OB}{OD}$.",
                 r"4. Which criterion? Sides 3, 4, 5 and 6, 8, 10. \quad 5. State the AA, SSS and SAS criteria."]
        pg = VGroup(*[T_(s, 28) for s in items]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: proofs of the AAA and SAS criteria", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
