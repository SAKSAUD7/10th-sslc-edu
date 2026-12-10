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


def tri_pts(A, B, C, t):
    return A + t * (B - A), A + t * (C - A)


def foot(p, a, b):
    u = (b - a) / np.linalg.norm(b - a)
    return a + np.dot(p - a, u) * u


def rmark(f, p, a, s=0.16, color=MUTED):
    """right-angle mark at foot f, with p the point off the line and a a point on the line"""
    u = (a - f) / np.linalg.norm(a - f)
    v = (p - f) / np.linalg.norm(p - f)
    return VMobject(stroke_color=color, stroke_width=3).set_points_as_corners([f + u * s, f + u * s + v * s, f + v * s])


A0, B0, C0 = P(3.6, 2.1), P(0.9, -2.9), P(6.5, -2.9)


class Fig:
    def __init__(self, A=A0, B=B0, C=C0, t=0.42, scale=1.0):
        self.A, self.B, self.C = A, B, C
        self.D, self.E = tri_pts(A, B, C, t)
        self.M = foot(self.D, A, C)
        self.N = foot(self.E, A, B)
        A, B, C, D, E, M, N = self.A, self.B, self.C, self.D, self.E, self.M, self.N
        self.tri = Polygon(A, B, C, stroke_color=INK, stroke_width=4)
        self.de = seg(D, E, AMBER, 4)
        self.pm = VGroup(parmark(D, E), parmark(B, C))
        self.labs = VGroup(lab("A", A, UP), lab("B", B, DL), lab("C", C, DR), lab("D", D, LEFT), lab("E", E, RIGHT))
        self.be = DashedLine(B, E, color=SKY, stroke_width=3)
        self.cd = DashedLine(C, D, color=SKY, stroke_width=3)
        self.dm = seg(D, M, LAV, 3)
        self.en = seg(E, N, CORAL, 3)
        self.rms = VGroup(rmark(M, D, A), rmark(N, E, A))
        self.mn = VGroup(lab("M", M, UR, LAV, 26, 0.08), lab("N", N, UL, CORAL, 26, 0.08))

    def base(self):
        return VGroup(self.tri, self.de, self.pm, self.labs)

    def cons(self):
        return VGroup(self.be, self.cd, self.dm, self.en, self.rms, self.mn)

    def shade(self, pts, color, op=0.35):
        return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=op)


def eqn(s, size=38, color=INK):
    return mt(s, size=size, color=color)


def stack(items, x=-6.2, y=1.0, buff=0.3):
    g = VGroup(*items).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    g.align_to([x, 0, 0], LEFT).align_to([0, y, 0], UP)
    return g


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        q = tx("State and prove the Basic Proportionality Theorem.", 36, INK, SEMIBOLD).move_to([0, 2.0, 0])
        self.play(Write(q), run_time=1.4)
        yrs = VGroup(*[exam_badge(f"SSLC {y} · 4 marks") for y in ["2017 Q38", "2018 Q39", "2024 Q37", "2025 Q35"]]).arrange_in_grid(2, 2, buff=(0.4, 0.3)).move_to([0, 0.0, 0])
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in yrs], lag_ratio=0.3), run_time=1.4)
        br = Brace(VGroup(yrs[0], yrs[1]), UP, color=MUTED)
        bt = tx("near-identical wording", 24, MUTED).next_to(br, UP, buff=0.1)
        q.shift(UP * 0.4)
        self.play(GrowFromCenter(br), FadeIn(bt), run_time=0.8)
        self.at(1)
        big = chip("4 marks you can bank", TEAL, 34).move_to([0, -2.0, 0])
        self.play(FadeIn(big, scale=0.8), run_time=0.7)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Triangles", 80, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Proof of the Basic Proportionality Theorem", 42, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 6  ·  Video 2", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        parts = ["Statement", "Figure", "Data", "To prove", "Construction", "Proof"]
        cols = [TEAL, SKY, AMBER, CORAL, LAV, GREEN]
        rows = VGroup(*[VGroup(chip(str(i + 1), c, 24), tx(p, 34, INK, SEMIBOLD)).arrange(RIGHT, buff=0.35)
                        for i, (p, c) in enumerate(zip(parts, cols))]).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([-2.5, 0, 0])
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.45)
        self.at(1)
        fig = Fig(P(3.6, 1.6), P(1.6, -1.9), P(5.8, -1.9))
        self.play(Create(fig.tri), run_time=0.7)
        self.play(Create(fig.de), FadeIn(fig.pm), FadeIn(fig.labs), Indicate(rows[1], color=SKY), run_time=1.0)
        self.at(2)
        nt = chip("one idea  →  six-part answer", AMBER, 26).move_to([3.6, -3.0, 0])
        self.play(FadeIn(nt, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        a, b, c = P(-4.6, 1.6), P(-5.8, -1.0), P(-2.6, -1.0)
        t = Polygon(a, b, c, stroke_color=INK, stroke_width=4, fill_color=TEAL, fill_opacity=0.2)
        f = P(a[0], -1.0)
        h = DashedLine(a, f, color=AMBER, stroke_width=3)
        hl = lab("h", (a + f) / 2, RIGHT, AMBER, 30)
        bl = lab("b", (b + c) / 2, DOWN, TEAL, 30)
        fm = eqn(r"\text{area} = \tfrac{1}{2} \times b \times h", 40).move_to([-4.2, -2.4, 0])
        self.play(Create(t), run_time=0.7)
        self.play(Create(h), FadeIn(hl), FadeIn(bl), run_time=0.6)
        self.play(Write(fm), run_time=0.9)
        self.at(1)
        apex = P(2.4, 1.6)
        p0, p1, p2 = P(0.6, -1.0), P(2.0, -1.0), P(5.4, -1.0)
        t1 = Polygon(apex, p0, p1, stroke_color=INK, stroke_width=4, fill_color=TEAL, fill_opacity=0.3)
        t2 = Polygon(apex, p1, p2, stroke_color=INK, stroke_width=4, fill_color=AMBER, fill_opacity=0.3)
        ft = P(2.4, -1.0)
        h2 = DashedLine(apex, ft, color=CORAL, stroke_width=3)
        b1 = lab("b_1", (p0 + p1) / 2, DOWN, TEAL, 30)
        b2 = lab("b_2", (p1 + p2) / 2, DOWN, AMBER, 30)
        self.play(Create(t1), Create(t2), run_time=0.9)
        self.play(Create(h2), FadeIn(b1), FadeIn(b2), run_time=0.6)
        r = eqn(r"\frac{\text{ar}_1}{\text{ar}_2} = \frac{\tfrac12\, b_1\, h}{\tfrac12\, b_2\, h} = \frac{b_1}{b_2}", 40).move_to([3.0, -2.4, 0])
        self.play(Write(r), run_time=1.2)
        self.at(2)
        self.clear_stage(0.5)
        top = Line(P(-4.5, 1.5), P(4.5, 1.5), color=SKY, stroke_width=3)
        bot = Line(P(-4.5, -1.5), P(4.5, -1.5), color=SKY, stroke_width=3)
        q1, q2 = P(-1.5, -1.5), P(1.5, -1.5)
        xt = ValueTracker(-3.0)
        tri = always_redraw(lambda: Polygon(P(xt.get_value(), 1.5), q1, q2, stroke_color=INK, stroke_width=4, fill_color=LAV, fill_opacity=0.35))
        cap = tx("same base, same parallels  →  same height  →  same area", 28, LAV, SEMIBOLD).move_to([0, -2.4, 0])
        self.play(Create(top), Create(bot), run_time=0.6)
        self.play(FadeIn(tri), run_time=0.5)
        self.play(xt.animate.set_value(3.2), run_time=3.0, rate_func=there_and_back_with_pause)
        self.play(FadeIn(cap), run_time=0.6)
        self.at(3)
        self.clear_stage(0.5)
        k1 = chip("equal heights:  area ratio = base ratio", TEAL, 30)
        k2 = chip("same base + same parallels:  equal areas", LAV, 30)
        VGroup(k1, k2).arrange(DOWN, buff=0.4).move_to([0, 0.3, 0])
        self.play(FadeIn(k1, shift=UP * 0.2), FadeIn(k2, shift=UP * 0.2), run_time=0.8)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        st = VGroup(*[tx(s, 32, INK) for s in [
            "If a line is drawn parallel to one side of a triangle",
            "to intersect the other two sides in distinct points,",
            "the other two sides are divided in the same ratio."]]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        bx = boxed(st, TEAL, 0.4).move_to([0, 0.3, 0])
        hdr = chip("Statement", TEAL, 26).next_to(bx, UP, buff=0.25, aligned_edge=LEFT)
        self.play(FadeIn(hdr), FadeIn(bx[0]), run_time=0.5)
        write_lines(self, st, 1.4)
        self.at(1)
        self.clear_stage(0.5)
        f = Fig()
        self.play(Create(f.tri), FadeIn(f.labs[:3]), run_time=0.9)
        self.play(Create(f.de), FadeIn(f.pm), FadeIn(f.labs[3:]), run_time=0.9)
        self.at(2)
        d = VGroup(chip("Data", AMBER, 26), T_(r"In $\triangle ABC$, $DE \parallel BC$,", 36)).arrange(RIGHT, buff=0.3)
        d2 = T_(r"$D$ on $AB$, $E$ on $AC$.", 36)
        g = stack([d, d2], y=1.6, buff=0.2)
        d2.shift(RIGHT * 1.3)
        self.play(FadeIn(d[0]), Write(d[1]), run_time=0.9)
        self.play(Write(d2), run_time=0.7)
        self.at(3)
        tp = VGroup(chip("To prove", CORAL, 26), eqn(r"\frac{AD}{DB} = \frac{AE}{EC}", 44)).arrange(RIGHT, buff=0.35)
        tp.align_to([-6.2, 0, 0], LEFT).set_y(-0.4)
        self.play(FadeIn(tp[0]), Write(tp[1]), run_time=0.9)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        f = Fig()
        self.add(f.base())
        c = VGroup(chip("Construction", LAV, 26), T_(r"Join $BE$ and $CD$.", 36)).arrange(RIGHT, buff=0.3)
        c.align_to([-6.2, 0, 0], LEFT).set_y(1.4)
        self.play(FadeIn(c[0]), Write(c[1]), run_time=0.7)
        self.play(Create(f.be), Create(f.cd), run_time=1.0)
        self.at(1)
        c2 = T_(r"Draw $DM \perp AC$ and $EN \perp AB$.", 36).next_to(c, DOWN, buff=0.3).align_to(c[1], LEFT)
        self.play(Write(c2), run_time=0.8)
        self.play(Create(f.dm), Create(f.en), run_time=0.9)
        self.play(FadeIn(f.rms), FadeIn(f.mn), run_time=0.5)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        f = Fig()
        self.add(f.base(), f.cons())
        s1 = f.shade([f.A, f.D, f.E], TEAL)
        s2 = f.shade([f.B, f.D, f.E], AMBER)
        hd = chip("Proof", GREEN, 26).align_to([-6.2, 0, 0], LEFT).set_y(2.3)
        self.play(FadeIn(hd), FadeIn(s1), run_time=0.6)
        self.play(FadeIn(s2), Indicate(f.en, color=CORAL, scale_factor=1.0), run_time=0.9)
        self.at(1)
        e1 = eqn(r"\text{ar}(ADE) = \tfrac12 \times AD \times EN", 36, TEAL)
        e2 = eqn(r"\text{ar}(BDE) = \tfrac12 \times DB \times EN", 36, AMBER)
        g = stack([e1, e2], y=1.7)
        write_lines(self, g, 1.0)
        self.at(2)
        e3 = eqn(r"\frac{\text{ar}(ADE)}{\text{ar}(BDE)} = \frac{\tfrac12 \cdot AD \cdot EN}{\tfrac12 \cdot DB \cdot EN} = \frac{AD}{DB}", 38)
        tag = chip("(1)", TEAL, 24)
        r = VGroup(e3, tag).arrange(RIGHT, buff=0.3)
        r.align_to([-6.2, 0, 0], LEFT).set_y(-1.0)
        if r.get_right()[0] > 0.8:
            r.scale_to_fit_width(7.0).align_to([-6.2, 0, 0], LEFT)
        self.play(Write(e3), run_time=1.3)
        self.play(FadeIn(tag, scale=0.8), run_time=0.4)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        f = Fig()
        self.add(f.base(), f.cons())
        s1 = f.shade([f.A, f.D, f.E], TEAL)
        s2 = f.shade([f.D, f.E, f.C], AMBER)
        prev = VGroup(eqn(r"\frac{\text{ar}(ADE)}{\text{ar}(BDE)} = \frac{AD}{DB}", 32, MUTED), chip("(1)", MUTED, 22)).arrange(RIGHT, buff=0.3)
        prev.align_to([-6.2, 0, 0], LEFT).set_y(2.2)
        self.add(prev)
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.7)
        self.play(Indicate(f.dm, color=LAV, scale_factor=1.0), run_time=0.8)
        self.at(1)
        e1 = eqn(r"\text{ar}(ADE) = \tfrac12 \times AE \times DM", 36, TEAL)
        e2 = eqn(r"\text{ar}(DEC) = \tfrac12 \times EC \times DM", 36, AMBER)
        g = stack([e1, e2], y=1.4)
        write_lines(self, g, 1.0)
        self.at(2)
        e3 = eqn(r"\frac{\text{ar}(ADE)}{\text{ar}(DEC)} = \frac{AE}{EC}", 40)
        tag = chip("(2)", TEAL, 24)
        r = VGroup(e3, tag).arrange(RIGHT, buff=0.3).align_to([-6.2, 0, 0], LEFT).set_y(-1.1)
        self.play(Write(e3), run_time=1.0)
        self.play(FadeIn(tag, scale=0.8), run_time=0.4)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        f = Fig()
        self.add(f.base(), f.be, f.cd)
        s1 = f.shade([f.B, f.D, f.E], SKY, 0.4)
        s2 = f.shade([f.D, f.E, f.C], LAV, 0.4)
        self.play(FadeIn(s1), run_time=0.6)
        self.play(FadeIn(s2), run_time=0.6)
        hl = VGroup(seg(f.D, f.E, AMBER, 8), seg(f.B, f.C, AMBER, 8))
        self.play(Create(hl), run_time=0.8)
        r1 = T_(r"$\triangle BDE$ and $\triangle DEC$: same base $DE$,", 36)
        r2 = T_(r"between the same parallels $DE$ and $BC$.", 36)
        g = stack([r1, r2], y=1.6, buff=0.2)
        write_lines(self, g, 1.0)
        self.at(1)
        e = VGroup(eqn(r"\text{ar}(BDE) = \text{ar}(DEC)", 42, LAV), chip("(3)", TEAL, 24)).arrange(RIGHT, buff=0.3)
        e.align_to([-6.2, 0, 0], LEFT).set_y(-0.3)
        self.play(Write(e[0]), FadeIn(e[1]), run_time=1.0)
        w = chip("write the reason: it carries a mark", AMBER, 24).align_to([-6.2, 0, 0], LEFT).set_y(-1.4)
        self.play(FadeIn(w, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        e1 = VGroup(eqn(r"\frac{\text{ar}(ADE)}{\text{ar}(BDE)} = \frac{AD}{DB}", 40), chip("(1)", TEAL, 22)).arrange(RIGHT, buff=0.3)
        e2 = VGroup(eqn(r"\frac{\text{ar}(ADE)}{\text{ar}(DEC)} = \frac{AE}{EC}", 40), chip("(2)", TEAL, 22)).arrange(RIGHT, buff=0.3)
        e3 = VGroup(eqn(r"\text{ar}(BDE) = \text{ar}(DEC)", 40, LAV), chip("(3)", TEAL, 22)).arrange(RIGHT, buff=0.3)
        g = VGroup(e1, e2, e3).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([-2.0, 0.9, 0])
        self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in g], lag_ratio=0.3), run_time=1.2)
        arr = tx("left sides equal", 26, MUTED).next_to(VGroup(e1, e2), RIGHT, buff=0.6)
        self.play(FadeIn(arr), Indicate(e1[0][0][0:10]), Indicate(e2[0][0][0:10]), run_time=1.0)
        self.at(1)
        res = mt(r"\frac{AD}{DB} = \frac{AE}{EC}", size=60, color=TEAL)
        rb = boxed(res, TEAL, 0.3).move_to([0, -2.1, 0])
        self.play(FadeIn(rb[0]), Write(res), run_time=1.0)
        q = tx("Hence proved.", 28, MUTED).next_to(rb, RIGHT, buff=0.4)
        self.play(FadeIn(q), run_time=0.4)
        self.at(2)
        self.clear_stage(0.5)
        L = [r"\textbf{Statement:} If a line is drawn parallel to one side of a triangle to intersect",
             r"the other two sides in distinct points, the other two sides are divided in the same ratio.",
             r"\textbf{Data:} In $\triangle ABC$, $DE \parallel BC$; $D$ on $AB$, $E$ on $AC$.",
             r"\textbf{To prove:} $\dfrac{AD}{DB} = \dfrac{AE}{EC}$",
             r"\textbf{Construction:} Join $BE$, $CD$. Draw $DM \perp AC$, $EN \perp AB$.",
             r"\textbf{Proof:} $\dfrac{ar(ADE)}{ar(BDE)} = \dfrac{\frac12 AD\cdot EN}{\frac12 DB \cdot EN} = \dfrac{AD}{DB}$ \;(1)",
             r"$\dfrac{ar(ADE)}{ar(DEC)} = \dfrac{\frac12 AE\cdot DM}{\frac12 EC \cdot DM} = \dfrac{AE}{EC}$ \;(2)",
             r"$ar(BDE) = ar(DEC)$ (same base $DE$, between parallels $DE$, $BC$) \;(3)",
             r"From (1), (2), (3): $\dfrac{AD}{DB} = \dfrac{AE}{EC}$. \quad Hence proved."]
        body = VGroup(*[T_(l, 26) for l in L]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        body = VGroup(*[T_(l, 30) for l in L]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        body[6:9].shift(RIGHT * 1.2)
        card_ = boxed(body, LAV, 0.3)
        if card_.width > 12.8 or card_.height > 6.4:
            card_.scale(min(12.8 / card_.width, 6.4 / card_.height))
        card_.move_to([0, -0.35, 0])
        self.play(FadeIn(card_[0]), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in body], lag_ratio=0.25), run_time=3.0)
        self.finish()


class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        hd = tx("Three mark-losing mistakes", 36, CORAL, BOLD).move_to([0, 2.4, 0])
        ms = ["figure drawn without construction lines",
              "ar(BDE) = ar(DEC) written with no reason",
              "heights mixed up:  EN for bases on AB,  DM for bases on AC"]
        rows = VGroup(*[VGroup(cross_mark(CORAL, 0.22), tx(m, 30)).arrange(RIGHT, buff=0.35) for m in ms]).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, 0.6, 0])
        self.play(FadeIn(hd), run_time=0.5)
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.7)
        self.at(1)
        self.clear_stage(0.5)
        b = exam_badge("Textbook Ex 6.2 · Q7", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(2.4)
        q = T_(r"$D$ is the mid-point of $AB$ and $DE \parallel BC$. Show that $E$ is the mid-point of $AC$.", 32)
        q.align_to([-6.2, 0, 0], LEFT).set_y(1.8)
        f = Fig(P(3.8, 1.0), P(1.6, -2.9), P(6.3, -2.9), t=0.5)
        tk = VGroup()
        for p, qq in [(f.A, f.D), (f.D, f.B)]:
            u = (qq - p) / np.linalg.norm(qq - p)
            v = np.array([-u[1], u[0], 0])
            m = (p + qq) / 2
            tk.add(Line(m - v * 0.13, m + v * 0.13, color=TEAL, stroke_width=4))
        self.play(FadeIn(b), Write(q), run_time=1.0)
        self.play(FadeIn(f.base(), shift=LEFT * 0.2), FadeIn(tk), run_time=0.9)
        self.at(2)
        g = stack([eqn(r"\frac{AD}{DB} = 1 \;\Rightarrow\; \frac{AE}{EC} = 1", 40), eqn(r"AE = EC", 40, TEAL)], y=1.0, buff=0.35)
        write_lines(self, g, 0.9)
        tk2 = VGroup()
        for p, qq in [(f.A, f.E), (f.E, f.C)]:
            u = (qq - p) / np.linalg.norm(qq - p)
            v = np.array([-u[1], u[0], 0])
            m = (p + qq) / 2
            tk2.add(Line(m - v * 0.13, m + v * 0.13, color=AMBER, stroke_width=4))
        self.play(FadeIn(tk2), run_time=0.5)
        a = ans_left("E is the mid-point of AC", y=-1.6)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        k1 = chip("equal heights  →  area ratio = base ratio", TEAL, 28)
        k2 = chip("same base + same parallels  →  equal areas", LAV, 28)
        k3 = chip("together  →  AD/DB = AE/EC", AMBER, 28)
        g = VGroup(k1, k2, k3).arrange(DOWN, buff=0.35).move_to([0, 0.6, 0])
        for k in g:
            self.play(FadeIn(k, shift=UP * 0.2), run_time=0.6)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        items = [r"1. Write the full proof of Theorem 6.1 from memory in under 6 minutes.",
                 r"2. Ex 6.2 Q3: $LM \parallel CB$, $LN \parallel CD$. Prove $\dfrac{AM}{AB} = \dfrac{AN}{AD}$. \;Hint: use $\triangle ABC$ and $\triangle ADC$.",
                 r"3. Ex 6.2 Q4: $DE \parallel AC$, $DF \parallel AE$. Prove $\dfrac{BF}{FE} = \dfrac{BE}{EC}$. \;Hint: both equal $\dfrac{BD}{DA}$.",
                 r"4. Ex 6.2 Q5: $DE \parallel OQ$, $DF \parallel OR$. Show $EF \parallel QR$. \;Hint: BPT twice, then the converse."]
        pg = VGroup(*[T_(s, 28) for s in items]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: similarity criteria AA, SSS, SAS", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
