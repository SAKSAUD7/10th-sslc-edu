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


def steps(self, items, x=-6.2, y=1.0, size=32, buff=0.26, rt=0.85):
    rows = VGroup()
    for tex_, why in items:
        r = VGroup(mt(tex_, size=size))
        if why:
            r.add(tx(why, 20, MUTED))
            r.arrange(RIGHT, buff=0.3)
        rows.add(r)
    rows.arrange(DOWN, buff=buff, aligned_edge=LEFT).align_to([x, 0, 0], LEFT).align_to([0, y, 0], UP)
    for r in rows:
        self.play(Write(r[0]), *([FadeIn(r[1])] if len(r) > 1 else []), run_time=rt)
    return rows


def cross_fig(Aa, Bb, Cc, Dd, O, names, dirs, par=True):
    """lines Aa-Bb and Cc-Dd cross at O; Aa-Cc and Dd-Bb joined"""
    g = VGroup(seg(Aa, Bb), seg(Cc, Dd), seg(Aa, Cc), seg(Dd, Bb))
    if par:
        g.add(parmark(Aa, Cc), parmark(Dd, Bb))
    g.add(*[lab(n, p, d) for n, p, d in zip(names, [Aa, Bb, Cc, Dd, O], dirs)])
    return g


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        q = tx("Prove that the two triangles are similar.", 36, INK, SEMIBOLD).move_to([0, 2.2, 0])
        self.play(Write(q), run_time=1.0)
        ys = VGroup(*[exam_badge(s) for s in ["SSLC 2019 · Q17 OR · 2", "SSLC 2024 · Q27 · 3", "SSLC 2024 · Q27 OR · 3", "SSLC 2025 · Q33 · 3"]]).arrange_in_grid(2, 2, buff=(0.4, 0.3)).move_to([0, 0.6, 0])
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in ys], lag_ratio=0.3), run_time=1.4)
        self.at(1)
        aa = chip("AA: find two pairs of equal angles", TEAL, 32).move_to([0, -1.3, 0])
        self.play(FadeIn(aa, scale=0.8), run_time=0.7)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Triangles", 80, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Proving Triangles Similar", 44, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 6  ·  Video 5", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        s1 = VGroup(chip("1", TEAL, 26), tx("name the triangles, vertices in matching order", 30)).arrange(RIGHT, buff=0.3)
        s1.align_to([-6.2, 0, 0], LEFT).set_y(2.3)
        self.play(FadeIn(s1, shift=RIGHT * 0.2), run_time=0.6)
        self.at(1)
        s2 = VGroup(chip("2", AMBER, 26), tx("find two pairs of equal angles:", 30)).arrange(RIGHT, buff=0.3)
        s2.align_to([-6.2, 0, 0], LEFT).set_y(1.4)
        self.play(FadeIn(s2, shift=RIGHT * 0.2), run_time=0.5)
        srcs = ["common angle", "vertically opposite", "alternate (parallel lines)", "right angles", "given equal"]
        cols = [SKY, LAV, AMBER, CORAL, GREEN]
        cs = VGroup(*[chip(s, c, 24) for s, c in zip(srcs, cols)]).arrange(RIGHT, buff=0.22)
        if cs.width > 12.6:
            cs.scale_to_fit_width(12.6)
        cs.move_to([0, 0.5, 0])
        # icons
        icons = VGroup()
        for c, kind in zip(cs, range(5)):
            o = c.get_center() + DOWN * 1.2
            if kind == 0:
                ic = VGroup(Line(o, o + P(0.7, 0.5)), Line(o, o + P(0.8, -0.1)), Line(o + P(0.45, 0.32), o + P(0.5, -0.06)), arc_at(o, o + P(1, 0.7), o + P(1, -0.1), 0.25, SKY))
            elif kind == 1:
                ic = VGroup(Line(o + P(-0.5, -0.35), o + P(0.5, 0.35)), Line(o + P(-0.5, 0.35), o + P(0.5, -0.35)),
                            arc_at(o, o + P(-1, 0.7), o + P(-1, -0.7), 0.2, LAV), arc_at(o, o + P(1, 0.7), o + P(1, -0.7), 0.2, LAV))
            elif kind == 2:
                ic = VGroup(Line(o + P(-0.6, 0.3), o + P(0.6, 0.3)), Line(o + P(-0.6, -0.3), o + P(0.6, -0.3)), Line(o + P(-0.35, -0.5), o + P(0.35, 0.5)),
                            parmark(o + P(-0.6, 0.3), o + P(0.6, 0.3), AMBER), parmark(o + P(-0.6, -0.3), o + P(0.6, -0.3), AMBER))
            elif kind == 3:
                ic = VGroup(Line(o + P(-0.4, -0.35), o + P(0.5, -0.35)), Line(o + P(-0.4, -0.35), o + P(-0.4, 0.45)), rsq(o + P(-0.4, -0.35), o + P(0.5, -0.35), o + P(-0.4, 0.45), 0.2, CORAL))
            else:
                ic = mt(r"\angle 1 = \angle 2", size=28, color=GREEN).move_to(o)
            if kind < 4:
                ic.set_stroke(INK, 3) if kind != 3 else None
            icons.add(ic)
        for c, ic in zip(cs, icons):
            self.play(FadeIn(c, shift=UP * 0.2), FadeIn(ic), run_time=0.5)
        self.at(2)
        s3 = VGroup(chip("3", LAV, 26), tx("write the criterion (AA)", 30)).arrange(RIGHT, buff=0.3)
        s4 = VGroup(chip("4", CORAL, 26), tx("write the side ratio, then rearrange if asked", 30)).arrange(RIGHT, buff=0.3)
        g = VGroup(s3, s4).arrange(DOWN, buff=0.3, aligned_edge=LEFT).align_to([-6.2, 0, 0], LEFT).set_y(-2.4)
        self.play(FadeIn(s3, shift=RIGHT * 0.2), run_time=0.5)
        self.play(FadeIn(s4, shift=RIGHT * 0.2), run_time=0.5)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        story(self, [r"In the given figure if $PQ \parallel RS$, prove that $\triangle POQ \sim \triangle SOR$."],
              "SSLC 2019 · Q17 OR · 2 marks  (= Example 4)", y=2.4, size=30)
        O = P(4.0, -0.7)
        Pp, Q = P(2.9, 0.5), P(5.0, 0.5)
        S, R = O + 1.6 * (O - Pp), O + 1.6 * (O - Q)
        fig = VGroup(seg(Pp, Q), seg(R, S), seg(Pp, S), seg(Q, R), parmark(Pp, Q), parmark(R, S),
                     lab("P", Pp, UL), lab("Q", Q, UR), lab("O", O, LEFT, buff=0.25), lab("S", S, DR), lab("R", R, DL))
        self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        a1 = VGroup(arc_at(Pp, Q, S, 0.35, TEAL), arc_at(S, R, Pp, 0.35, TEAL))
        a2 = VGroup(arc_at(Q, R, Pp, 0.3, AMBER), arc_at(R, Q, S, 0.3, AMBER))
        r1 = steps(self, [(r"\angle P = \angle S", "(alternate angles)")], y=1.2)
        self.play(Create(a1), run_time=0.5)
        r2 = steps(self, [(r"\angle Q = \angle R", "(alternate angles)")], y=r1.get_bottom()[1] - 0.3)
        self.play(Create(a2), run_time=0.5)
        self.at(2)
        a3 = VGroup(arc_at(O, Pp, Q, 0.3, LAV), arc_at(O, S, R, 0.3, LAV))
        r3 = steps(self, [(r"\angle POQ = \angle SOR", "(vertically opposite)")], y=r2.get_bottom()[1] - 0.3)
        self.play(Create(a3), run_time=0.5)
        a = ans_left("ΔPOQ ~ ΔSOR  (AAA)", y=-2.0)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        story(self, [r"Two line segments $AB$ and $CD$ intersect each other at a point $O$. Join $AC$ and $BD$ such that",
                     r"$AC \parallel BD$ and prove that $\triangle AOC \sim \triangle BOD$."],
              "SSLC 2025 · Q33 · 3 marks", y=2.4, size=30)
        self.at(1)
        O = P(4.0, -0.8)
        A, C = P(2.7, 0.4), P(4.7, 0.4)
        B, D = O + 1.4 * (O - A), O + 1.4 * (O - C)
        fig = VGroup(seg(A, B), seg(C, D), seg(A, C), seg(D, B), parmark(A, C), parmark(D, B),
                     lab("A", A, UL), lab("C", C, UR), lab("O", O, LEFT, buff=0.25), lab("B", B, DR), lab("D", D, DL))
        self.play(Create(fig[0]), Create(fig[1]), FadeIn(fig[-1]), run_time=0.8)
        self.play(FadeIn(fig[2:]), run_time=0.7)
        self.at(2)
        r1 = steps(self, [(r"\angle CAO = \angle DBO", "(alternate angles, AB transversal)"),
                          (r"\angle ACO = \angle BDO", "(alternate angles, CD transversal)")], y=1.1)
        self.play(Create(VGroup(arc_at(A, C, B, 0.35, TEAL), arc_at(B, D, A, 0.35, TEAL), arc_at(C, D, A, 0.3, AMBER), arc_at(D, C, B, 0.3, AMBER))), run_time=0.6)
        self.at(3)
        r2 = steps(self, [(r"\angle AOC = \angle BOD", "(vertically opposite)")], y=r1.get_bottom()[1] - 0.3)
        self.play(Create(VGroup(arc_at(O, A, C, 0.3, LAV), arc_at(O, B, D, 0.3, LAV))), run_time=0.5)
        a = ans_left("ΔAOC ~ ΔBOD  (AAA)", y=-1.6)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        tip = chip("parallel lines + crossing point  →  similar triangles", AMBER, 24).align_to([-6.2, 0, 0], LEFT).set_y(-2.6)
        self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        story(self, [r"In the figure, $\triangle ABC$ and $\triangle AMP$ are right angled triangles, right angled at $B$ and $M$",
                     r"respectively. Then prove that $\dfrac{CA}{PA} = \dfrac{BC}{MP}$."],
              "SSLC 2024 · Q27 OR · 3 marks  (= Ex 6.3 Q9)", y=2.4, size=30)
        A, B, Pp = P(1.2, -2.8), P(4.6, -2.8), P(6.6, -2.8)
        C = P(4.6, 0.3)
        u = (C - A) / np.linalg.norm(C - A)
        M = A + np.dot(Pp - A, u) * u
        fig = VGroup(seg(A, Pp), seg(B, C), seg(A, C), seg(Pp, M), rsq(B, A, C), rsq(M, A, Pp),
                     lab("A", A, LEFT), lab("B", B, DOWN), lab("P", Pp, RIGHT), lab("C", C, UP), lab("M", M, UL))
        self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        r1 = steps(self, [(r"\angle A \text{ is common}", None), (r"\angle ABC = \angle AMP = 90^\circ", None)], y=1.0)
        self.play(Create(arc_at(A, Pp, C, 0.45, TEAL)), Indicate(fig[4], color=CORAL), Indicate(fig[5], color=CORAL), run_time=0.8)
        self.at(2)
        t1 = Polygon(A, B, C, stroke_width=0, fill_color=TEAL, fill_opacity=0.3)
        t2 = Polygon(A, M, Pp, stroke_width=0, fill_color=AMBER, fill_opacity=0.2)
        r2 = steps(self, [(r"\triangle ABC \sim \triangle AMP", "(AA)")], y=r1.get_bottom()[1] - 0.3)
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.6)
        self.at(3)
        r3 = steps(self, [(r"\frac{CA}{PA} = \frac{BC}{MP}", "(corresponding sides)")], y=r2.get_bottom()[1] - 0.3, size=36)
        a = ans_left("Hence proved", y=-2.6)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        story(self, [r"'D' is a point on the side $BC$ of a $\triangle ABC$ such that $\angle ADC = \angle BAC$.",
                     r"Then prove that $CA^2 = CB \cdot CD$."],
              "SSLC 2024 · Q27 · 3 marks  (= Ex 6.3 Q13)", y=2.4, size=30)
        B, C = P(1.0, -2.8), P(6.6, -2.8)
        A = P(4.0, 0.5)
        # choose D on BC with angle ADC = angle BAC: CA^2 = CB*CD
        CA = np.linalg.norm(A - C)
        CB = np.linalg.norm(B - C)
        D = C + (B - C) * (CA * CA / CB) / CB
        fig = VGroup(Polygon(A, B, C, stroke_color=INK, stroke_width=4), seg(A, D, AMBER, 4),
                     lab("A", A, UP), lab("B", B, DL), lab("C", C, DR), lab("D", D, DOWN))
        self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.9)
        ang = VGroup(arc_at(D, C, A, 0.35, TEAL), arc_at(A, B, C, 0.35, TEAL))
        self.play(Create(ang), run_time=0.5)
        self.at(1)
        t1 = Polygon(A, D, C, stroke_width=0, fill_color=TEAL, fill_opacity=0.35)
        self.play(FadeIn(t1), run_time=0.5)
        nt = T_(r"use $\triangle ADC$ and $\triangle BAC$ (both contain $\angle C$)", 30).align_to([-6.2, 0, 0], LEFT).set_y(1.1)
        self.play(Write(nt), run_time=0.9)
        self.at(2)
        r1 = steps(self, [(r"\angle ADC = \angle BAC", "(given)"), (r"\angle C \text{ common}", None),
                          (r"\triangle ADC \sim \triangle BAC", "(AA)")], y=0.6, size=32)
        self.play(Create(arc_at(C, B, A, 0.5, AMBER)), run_time=0.4)
        self.at(3)
        r2 = steps(self, [(r"\frac{CA}{CB} = \frac{CD}{CA} \;\Rightarrow\; CA^2 = CB \cdot CD", None)], y=r1.get_bottom()[1] - 0.3, size=34)
        r2[0][0].set_color(TEAL)
        a = ans_left("Hence proved", y=-3.1)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        story(self, [r"In the figure, $OA \cdot OB = OC \cdot OD$. Show that $\angle A = \angle C$ and $\angle B = \angle D$."],
              "Textbook Example 6 · p.91", y=2.4, size=30, color=LAV)
        O = P(4.1, -0.9)
        A, D = P(2.6, 0.5), P(5.0, 0.6)
        B = O + (O - A) * 0.75
        C = O + (O - D) * (np.linalg.norm(A - O) * np.linalg.norm(B - O) / np.linalg.norm(D - O) ** 2)
        fig = VGroup(seg(A, B), seg(C, D), seg(A, D), seg(C, B),
                     lab("A", A, UL), lab("D", D, UR), lab("O", O, LEFT, buff=0.25), lab("B", B, DR), lab("C", C, DL))
        self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        r1 = steps(self, [(r"\frac{OA}{OC} = \frac{OD}{OB}", "(from the given product)"),
                          (r"\angle AOD = \angle COB", "(vertically opposite)")], y=1.3, size=34)
        self.play(Create(VGroup(arc_at(O, A, D, 0.3, LAV), arc_at(O, C, B, 0.3, LAV))), run_time=0.5)
        self.at(2)
        r2 = steps(self, [(r"\triangle AOD \sim \triangle COB", "(SAS)"),
                          (r"\angle A = \angle C,\ \angle D = \angle B", None)], y=r1.get_bottom()[1] - 0.3, size=34)
        r2[1][0].set_color(TEAL)
        self.play(Create(VGroup(arc_at(A, D, O, 0.35, TEAL), arc_at(C, B, O, 0.35, TEAL), arc_at(D, O, A, 0.3, AMBER), arc_at(B, O, C, 0.3, AMBER))), run_time=0.6)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        story(self, [r"Altitudes $AD$ and $CE$ of $\triangle ABC$ intersect each other at the point $P$. Show that $\triangle AEP \sim \triangle CDP$."],
              "Textbook Ex 6.3 · Q7 (i)", y=2.4, size=28, color=LAV)
        A, B, C = P(4.6, 0.9), P(1.4, -2.8), P(6.6, -2.8)
        Dd = foot = B + np.dot(A - B, (C - B) / np.linalg.norm(C - B)) * (C - B) / np.linalg.norm(C - B)
        u = (B - A) / np.linalg.norm(B - A)
        E = A + np.dot(C - A, u) * u
        # P = intersection of AD and CE
        d1, d2 = Dd - A, E - C
        M_ = np.array([[d1[0], -d2[0]], [d1[1], -d2[1]]])
        s, _ = np.linalg.solve(M_, (C - A)[:2])
        Pp = A + s * d1
        fig = VGroup(Polygon(A, B, C, stroke_color=INK, stroke_width=4), seg(A, Dd, AMBER, 3), seg(C, E, AMBER, 3),
                     rsq(Dd, C, A), rsq(E, A, C),
                     lab("A", A, UP), lab("B", B, DL), lab("C", C, DR), lab("D", Dd, DOWN), lab("E", E, UL), lab("P", Pp, RIGHT, buff=0.15))
        self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.9)
        self.at(1)
        t1 = Polygon(A, E, Pp, stroke_width=0, fill_color=TEAL, fill_opacity=0.4)
        t2 = Polygon(C, Dd, Pp, stroke_width=0, fill_color=LAV, fill_opacity=0.4)
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.5)
        r = steps(self, [(r"\angle AEP = \angle CDP = 90^\circ", "(altitudes)"),
                         (r"\angle APE = \angle CPD", "(vertically opposite)"),
                         (r"\triangle AEP \sim \triangle CDP", "(AA)")], y=1.0, size=32)
        r[2][0].set_color(TEAL)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        hd = tx("Chapter 6 in the exam  ·  9 marks  ·  12 of 12 papers", 32, INK, SEMIBOLD).move_to([0, 2.3, 0])
        items = [("BPT statement, ratio or similarity MCQ", "2 × 1 mark", TEAL),
                 ("similarity proof or problem", "1 × 3 marks", LAV), ("BPT, AAA or SAS theorem proof", "1 × 4 marks", CORAL)]
        rows = VGroup(*[VGroup(chip(m, c, 24), tx(a, 30)).arrange(RIGHT, buff=0.4) for a, m, c in items]).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 0.3, 0])
        self.play(FadeIn(hd), run_time=0.5)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
        self.at(1)
        self.clear_stage(0.5)
        hp = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 6.3 Q7 (ii)--(iv): altitudes $AD$, $CE$ meet at $P$. Show $\triangle ABD \sim \triangle CBE$, $\triangle AEP \sim \triangle ADB$, $\triangle PDC \sim \triangle BEC$.",
               r"2. Ex 6.3 Q8: $E$ on $AD$ produced of parallelogram $ABCD$; $BE$ meets $CD$ at $F$. Show $\triangle ABE \sim \triangle CFB$.",
               r"3. Ex 6.3 Q6: $\triangle ABE \cong \triangle ACD$. Show $\triangle ADE \sim \triangle ABC$.",
               r"4. Ex 6.3 Q3: diagonals of trapezium $ABCD$ ($AB \parallel DC$) meet at $O$. Show $\dfrac{OA}{OC} = \dfrac{OB}{OD}$."]
        pg = VGroup(*[T_(s, 28) for s in its]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hp), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Chapter 6 complete", TEAL, 30).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, scale=0.8), run_time=0.6)
        self.finish()
