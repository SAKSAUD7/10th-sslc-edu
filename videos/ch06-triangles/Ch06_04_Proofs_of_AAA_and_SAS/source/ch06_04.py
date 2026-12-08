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


class TwoTri:
    def __init__(self, bs=1.5, bb=3.2, angB=70, angC=50, B=P(0.6, -2.8), E=P(3.5, -2.8)):
        self.A, self.B, self.C = tri_ang(bs, angB, angC, B)
        self.D, self.E, self.F = tri_ang(bb, angB, angC, E)
        k = bs / bb
        self.P_ = self.D + (self.E - self.D) * k
        self.Q = self.D + (self.F - self.D) * k
        A, B, C, D, E, F = self.A, self.B, self.C, self.D, self.E, self.F
        self.t1 = tri_mob(A, B, C, "ABC", size=28)
        self.t2 = tri_mob(D, E, F, "DEF", size=28)
        cols = [TEAL, AMBER, LAV]
        self.arcs1 = VGroup(*[arc_at(V, P1, P2, 0.28, c) for (V, P1, P2), c in zip([(A, B, C), (B, C, A), (C, A, B)], cols)])
        self.arcs2 = VGroup(*[arc_at(V, P1, P2, 0.33, c) for (V, P1, P2), c in zip([(D, E, F), (E, F, D), (F, D, E)], cols)])
        self.pq = seg(self.P_, self.Q, AMBER, 4)
        self.pql = VGroup(lab("P", self.P_, LEFT, AMBER, 26), lab("Q", self.Q, RIGHT, AMBER, 26))
        self.parm = VGroup(parmark(self.P_, self.Q), parmark(E, F))
        self.parc = arc_at(self.P_, E, self.Q, 0.28, AMBER)

    def figs(self):
        return VGroup(self.t1, self.t2)


def proof_lines(self, items, x=-6.2, y=1.6, size=32, buff=0.28, rt=0.9):
    """items: list of (tex, reason)"""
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


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        q = tx("Prove: equal angles  ⇒  sides in the same ratio", 36, INK, SEMIBOLD).move_to([0, 2.2, 0])
        self.play(Write(q), run_time=1.2)
        ys = VGroup(*[exam_badge(f"SSLC {y} · 4 marks") for y in ["2015 Q39", "2016 Q37", "2023 Q36", "2026 Q36"]]).arrange_in_grid(2, 2, buff=(0.4, 0.3)).move_to([0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in ys], lag_ratio=0.3), run_time=1.4)
        self.at(1)
        orb = exam_badge("SSLC 2026 · Q36 OR · SAS proof", color=LAV).move_to([0, -1.2, 0])
        nt = chip("one construction, two proofs", TEAL, 30).move_to([0, -2.4, 0])
        self.play(FadeIn(orb, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(nt, scale=0.8), run_time=0.6)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Triangles", 80, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Proofs of the AAA and SAS Criteria", 42, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 6  ·  Video 4", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        th = theorem(self, "Theorem 6.3  ·  AAA criterion", ["If in two triangles, corresponding angles are equal,",
                                                              "then their corresponding sides are in the same ratio",
                                                              "(or proportion) and hence the two triangles are similar."], y=0.4)
        self.at(1)
        self.play(FadeOut(th), run_time=0.4)
        f = TwoTri()
        self.play(Create(f.t1[0]), Create(f.t2[0]), FadeIn(f.t1[1]), FadeIn(f.t2[1]), run_time=1.0)
        self.at(2)
        self.play(Create(f.arcs1), Create(f.arcs2), run_time=0.7)
        d = VGroup(chip("Data", AMBER, 24), mt(r"\angle A = \angle D,\ \angle B = \angle E,\ \angle C = \angle F", size=34)).arrange(RIGHT, buff=0.3)
        d.align_to([-6.2, 0, 0], LEFT).set_y(1.4)
        self.play(FadeIn(d[0]), Write(d[1]), run_time=1.0)
        self.at(3)
        tp = VGroup(chip("To prove", CORAL, 24), mt(r"\frac{AB}{DE} = \frac{BC}{EF} = \frac{AC}{DF}", size=40)).arrange(RIGHT, buff=0.3)
        tp.align_to([-6.2, 0, 0], LEFT).set_y(0.0)
        self.play(FadeIn(tp[0]), Write(tp[1]), run_time=1.0)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        f = TwoTri()
        self.add(f.figs(), f.arcs1, f.arcs2)
        cp = VGroup(Polygon(f.A, f.B, f.C, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.25))
        self.play(FadeIn(cp), run_time=0.4)
        self.play(cp.animate.shift(f.D - f.A), run_time=1.6)
        self.at(1)
        c = VGroup(chip("Construction", LAV, 24), T_(r"Cut $DP = AB$ on $DE$, $DQ = AC$ on $DF$. Join $PQ$.", 32)).arrange(RIGHT, buff=0.3)
        c.align_to([-6.2, 0, 0], LEFT).set_y(2.3)
        self.play(FadeIn(c[0]), Write(c[1]), run_time=1.0)
        self.play(FadeIn(f.pql), Create(f.pq), run_time=0.8)
        self.at(2)
        n1 = chip("ΔDPQ = copy of ΔABC", TEAL, 24).align_to([-6.2, 0, 0], LEFT).set_y(0.9)
        n2 = chip("goal: PQ || EF, then BPT", AMBER, 24).next_to(n1, DOWN, buff=0.3).align_to(n1, LEFT)
        self.play(FadeIn(n1, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(n2, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        f = TwoTri()
        self.add(f.figs(), f.arcs1, f.arcs2, f.pq, f.pql)
        hd = chip("Proof", GREEN, 24).align_to([-6.2, 0, 0], LEFT).set_y(2.4)
        self.play(FadeIn(hd), run_time=0.3)
        s1 = Polygon(f.A, f.B, f.C, stroke_width=0, fill_color=TEAL, fill_opacity=0.35)
        s2 = Polygon(f.D, f.P_, f.Q, stroke_width=0, fill_color=TEAL, fill_opacity=0.35)
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.5)
        r1 = proof_lines(self, [(r"AB = DP,\ \angle A = \angle D,\ AC = DQ", None),
                                (r"\triangle ABC \cong \triangle DPQ", "(SAS)")], y=1.9)
        self.at(1)
        self.play(Create(f.parc), run_time=0.5)
        r2 = proof_lines(self, [(r"\angle B = \angle DPQ", "(congruent triangles)"),
                                (r"\angle B = \angle E", "(data)"),
                                (r"\angle DPQ = \angle E", None)], y=r1.get_bottom()[1] - 0.3)
        self.at(2)
        r3 = proof_lines(self, [(r"PQ \parallel EF", "(corresponding angles equal)")], y=r2.get_bottom()[1] - 0.3)
        r3[0][0].set_color(AMBER)
        self.play(FadeIn(f.parm), Indicate(f.pq, color=AMBER), run_time=0.8)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        f = TwoTri()
        self.add(f.figs(), f.pq, f.pql, f.parm)
        top = VGroup(mt(r"PQ \parallel EF", size=32, color=AMBER)).align_to([-6.2, 0, 0], LEFT).set_y(2.3)
        self.add(top)
        r1 = proof_lines(self, [(r"\frac{DP}{DE} = \frac{DQ}{DF}", "(BPT)")], y=1.8, size=36)
        self.at(1)
        r2 = proof_lines(self, [(r"\frac{AB}{DE} = \frac{AC}{DF}", "(DP = AB, DQ = AC)")], y=r1.get_bottom()[1] - 0.3, size=36)
        self.at(2)
        r3 = proof_lines(self, [(r"\text{Similarly } \frac{AB}{DE} = \frac{BC}{EF}", "(construction at E)")], y=r2.get_bottom()[1] - 0.3, size=36)
        self.at(3)
        res = mt(r"\frac{AB}{DE} = \frac{BC}{EF} = \frac{AC}{DF}", size=44, color=TEAL)
        rb = boxed(res, TEAL, 0.25).align_to([-6.2, 0, 0], LEFT).set_y(-2.45)
        self.play(FadeIn(rb[0]), Write(res), run_time=1.0)
        hp = tx("Hence proved.", 26, MUTED).next_to(rb, DOWN, buff=0.15, aligned_edge=LEFT)
        self.play(FadeIn(hp), run_time=0.4)
        self.finish()


def answer_card(self, L, indent_from=None, size=29):
    body = VGroup(*[T_(l, size) for l in L]).arrange(DOWN, buff=0.13, aligned_edge=LEFT)
    if indent_from is not None:
        body[indent_from:].shift(RIGHT * 1.2)
    card_ = boxed(body, LAV, 0.3)
    if card_.width > 12.8 or card_.height > 6.5:
        card_.scale(min(12.8 / card_.width, 6.5 / card_.height))
    card_.move_to([0, -0.35, 0])
    self.play(FadeIn(card_[0]), run_time=0.4)
    self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in body], lag_ratio=0.25), run_time=3.0)
    return card_


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        L = [r"\textbf{Statement:} If in two triangles, corresponding angles are equal, then their corresponding",
             r"sides are in the same ratio (or proportion) and hence the two triangles are similar.",
             r"\textbf{Data:} In $\triangle ABC$ and $\triangle DEF$, $\angle A = \angle D$, $\angle B = \angle E$, $\angle C = \angle F$.",
             r"\textbf{To prove:} $\dfrac{AB}{DE} = \dfrac{BC}{EF} = \dfrac{AC}{DF}$",
             r"\textbf{Construction:} Cut $DP = AB$ on $DE$ and $DQ = AC$ on $DF$. Join $PQ$.",
             r"\textbf{Proof:} In $\triangle ABC$ and $\triangle DPQ$: $AB = DP$, $\angle A = \angle D$, $AC = DQ$ $\Rightarrow$ $\triangle ABC \cong \triangle DPQ$ (SAS)",
             r"$\therefore \angle B = \angle DPQ$; but $\angle B = \angle E$ (data) $\Rightarrow \angle DPQ = \angle E$ $\Rightarrow PQ \parallel EF$ (corr. angles)",
             r"$\therefore \dfrac{DP}{DE} = \dfrac{DQ}{DF}$ (BPT) $\Rightarrow \dfrac{AB}{DE} = \dfrac{AC}{DF}$. \;Similarly $\dfrac{AB}{DE} = \dfrac{BC}{EF}$.",
             r"$\therefore \dfrac{AB}{DE} = \dfrac{BC}{EF} = \dfrac{AC}{DF}$, so $\triangle ABC \sim \triangle DEF$. \quad Hence proved."]
        answer_card(self, L, indent_from=6, size=28)
        self.at(1)
        tip = chip("a reason beside every line earns the marks", AMBER, 24).move_to([0, -3.55, 0])
        self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.6)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        th = theorem(self, "Theorem 6.5  ·  SAS criterion  ·  SSLC 2026 Q36 OR", ["If one angle of a triangle is equal to one angle of the other",
                                                                                 "triangle and the sides including these angles are",
                                                                                 "proportional, then the two triangles are similar."], LAV, y=0.4)
        self.at(1)
        self.play(FadeOut(th), run_time=0.4)
        f = TwoTri()
        self.play(Create(f.t1[0]), Create(f.t2[0]), FadeIn(f.t1[1]), FadeIn(f.t2[1]), FadeIn(f.arcs1[0]), FadeIn(f.arcs2[0]), run_time=1.0)
        d = VGroup(chip("Data", AMBER, 24), mt(r"\angle A = \angle D,\ \ \frac{AB}{DE} = \frac{AC}{DF}", size=36)).arrange(RIGHT, buff=0.3)
        d.align_to([-6.2, 0, 0], LEFT).set_y(1.4)
        self.play(FadeIn(d[0]), Write(d[1]), run_time=1.0)
        self.at(2)
        tp = VGroup(chip("To prove", CORAL, 24), mt(r"\triangle ABC \sim \triangle DEF", size=40)).arrange(RIGHT, buff=0.3)
        tp.align_to([-6.2, 0, 0], LEFT).set_y(0.0)
        self.play(FadeIn(tp[0]), Write(tp[1]), run_time=0.9)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        f = TwoTri()
        self.add(f.figs(), f.arcs1[0], f.arcs2[0])
        c = VGroup(chip("Construction", LAV, 22), T_(r"$DP = AB$, $DQ = AC$, join $PQ$.", 30)).arrange(RIGHT, buff=0.3)
        c.align_to([-6.2, 0, 0], LEFT).set_y(2.4)
        self.play(FadeIn(c[0]), Write(c[1]), run_time=0.8)
        self.play(FadeIn(f.pql), Create(f.pq), run_time=0.7)
        self.at(1)
        r1 = proof_lines(self, [(r"\frac{DP}{DE} = \frac{DQ}{DF}", "(data)"),
                                (r"PQ \parallel EF", "(converse of BPT)")], y=1.9, size=32)
        r1[1][0].set_color(AMBER)
        self.play(FadeIn(f.parm), run_time=0.4)
        self.at(2)
        r2 = proof_lines(self, [(r"\angle DPQ = \angle E,\ \angle DQP = \angle F", "(corr. angles)")], y=r1.get_bottom()[1] - 0.25, size=32)
        self.at(3)
        r3 = proof_lines(self, [(r"\triangle ABC \cong \triangle DPQ", "(SAS)"),
                                (r"\angle B = \angle E,\ \angle C = \angle F", None)], y=r2.get_bottom()[1] - 0.25, size=32)
        self.at(4)
        res = mt(r"\triangle ABC \sim \triangle DEF \;(\text{AAA})", size=40, color=TEAL)
        rb = boxed(res, TEAL, 0.22).align_to([-6.2, 0, 0], LEFT).set_y(-2.95)
        self.play(FadeIn(rb[0]), Write(res), run_time=0.9)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        same = chip("same construction:  DP = AB,  DQ = AC,  join PQ", INK, 28, BG).move_to([0, 2.3, 0])
        self.play(FadeIn(same, shift=UP * 0.2), run_time=0.6)
        def flow(title, steps, color, x):
            h = chip(title, color, 28)
            bs = VGroup(*[boxed(tx(s, 26), color, 0.2) for s in steps]).arrange(DOWN, buff=0.45)
            arrows = VGroup(*[Arrow(bs[i].get_bottom(), bs[i + 1].get_top(), buff=0.05, color=color, stroke_width=4, max_tip_length_to_length_ratio=0.3) for i in range(len(bs) - 1)])
            g = VGroup(h, VGroup(bs, arrows)).arrange(DOWN, buff=0.35)
            g.move_to([x, -0.6, 0])
            return g, h, bs, arrows
        g1, h1, b1, a1 = flow("AAA (Thm 6.3)", ["equal angles", "PQ || EF", "BPT  →  ratios"], TEAL, -3.3)
        g2, h2, b2, a2 = flow("SAS (Thm 6.5)", ["ratios", "converse of BPT  →  PQ || EF", "equal angles"], LAV, 3.3)
        self.play(FadeIn(h1), run_time=0.4)
        for i, b in enumerate(b1):
            self.play(FadeIn(b, shift=DOWN * 0.1), *([GrowArrow(a1[i - 1])] if i else []), run_time=0.6)
        self.at(1)
        self.play(FadeIn(h2), run_time=0.4)
        for i, b in enumerate(b2):
            self.play(FadeIn(b, shift=DOWN * 0.1), *([GrowArrow(a2[i - 1])] if i else []), run_time=0.6)
        self.finish()


class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        steps = ["1. Copy ΔABC into the corner D:  DP = AB, DQ = AC", "2. Show PQ || EF", "3. AAA: BPT gives the ratios", "    SAS: the converse gives PQ || EF, then the angles"]
        g = VGroup(*[tx(s, 28) for s in steps]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        bx = boxed(g, TEAL, 0.35).move_to([0, 0.6, 0])
        self.play(FadeIn(bx[0]), run_time=0.3)
        for m in g:
            self.play(FadeIn(m, shift=RIGHT * 0.2), run_time=0.7)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        items = [r"1. Write the proofs of Theorem 6.3 (AAA) and Theorem 6.5 (SAS) from memory.",
                 r"2. Ex 6.3 Q4: $\dfrac{QR}{QS} = \dfrac{QT}{PR}$ and $\angle 1 = \angle 2$. Show $\triangle PQS \sim \triangle TQR$. \;Hint: $\angle 1 = \angle 2 \Rightarrow PQ = PR$.",
                 r"3. Ex 6.3 Q5: $S$, $T$ on $PR$, $QR$ with $\angle P = \angle RTS$. Show $\triangle RPQ \sim \triangle RTS$. \;Hint: AA.",
                 r"4. Challenge: follow the same construction to prove Theorem 6.4 (SSS), textbook p.87--88."]
        pg = VGroup(*[T_(s, 28) for s in items]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: 3-mark questions proving triangles similar", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
