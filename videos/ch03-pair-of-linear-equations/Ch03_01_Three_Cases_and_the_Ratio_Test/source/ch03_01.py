from ace_style import *

GRID_C = "#2A3563"


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def plane(xr, yr, w, h, xnums=None, ynums=None, fs=20):
    ax = NumberPlane(x_range=xr, y_range=yr, x_length=w, y_length=h,
                     background_line_style={"stroke_color": GRID_C, "stroke_width": 1.2, "stroke_opacity": 0.9},
                     axis_config={"stroke_color": MUTED, "stroke_width": 2.5})
    if xnums:
        ax.x_axis.add_numbers(xnums, font_size=fs)
        ax.x_axis.numbers.set_color(MUTED)
    if ynums:
        ax.y_axis.add_numbers(ynums, font_size=fs)
        ax.y_axis.numbers.set_color(MUTED)
    return ax


def ratios(fr, rels, size=44, cols=(INK, INK, INK)):
    """fr: three (num, den) strings; rels: two relation strings ('=' or '\\neq')."""
    parts = []
    for k, (n, d) in enumerate(fr):
        parts.append(r"\dfrac{" + n + "}{" + d + "}")
        if k < 2:
            parts.append(rels[k])
    m = mt(*parts, size=size)
    for k in range(3):
        m[2 * k].set_color(cols[k])
    for k in range(2):
        m[2 * k + 1].set_color(TEAL if rels[k] == "=" else CORAL)
    return m


def ratio_heads(size=34):
    return mt(r"\dfrac{a_1}{a_2}", r"\quad", r"\dfrac{b_1}{b_2}", r"\quad", r"\dfrac{c_1}{c_2}", size=size, color=MUTED)


def case_card(kind, w=3.6, h=2.4):
    ax = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=w, y_length=h, tips=False,
              axis_config={"stroke_color": MUTED, "stroke_width": 2})
    bg = card(w + 0.3, h + 0.3, GRID_C, PANEL, r=0.14, sw=1.5).move_to(ax)
    if kind == "int":
        l1 = ax.plot(lambda x: 0.8 * x + 0.4, x_range=[-3, 3], color=AMBER, stroke_width=4)
        l2 = ax.plot(lambda x: -0.9 * x + 0.4, x_range=[-3, 3], color=SKY, stroke_width=4)
        extra = VGroup(Dot(ax.c2p(0, 0.4), radius=0.1, color=TEAL))
    elif kind == "par":
        l1 = ax.plot(lambda x: 0.6 * x + 1.0, x_range=[-3, 3], color=AMBER, stroke_width=4)
        l2 = ax.plot(lambda x: 0.6 * x - 1.0, x_range=[-3, 3], color=SKY, stroke_width=4)
        extra = VGroup()
    else:
        l1 = ax.plot(lambda x: 0.6 * x + 0.2, x_range=[-3, 3], color=AMBER, stroke_width=9)
        l2 = DashedVMobject(ax.plot(lambda x: 0.6 * x + 0.2, x_range=[-3, 3], color=SKY, stroke_width=4), num_dashes=22)
        extra = VGroup()
    return VGroup(bg, ax, l1, l2, extra)


# ------------------------------------------------------------------ S1 hook (Akhila)
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        wheel = VGroup(Circle(radius=0.9, stroke_color=LAV, stroke_width=4),
                       *[Line(ORIGIN, 0.9 * np.array([np.cos(a), np.sin(a), 0]), stroke_color=LAV, stroke_width=2)
                         for a in np.linspace(0, 2 * PI, 9)[:-1]],
                       *[Dot(0.9 * np.array([np.cos(a), np.sin(a), 0]), radius=0.08, color=AMBER) for a in np.linspace(0, 2 * PI, 9)[:-1]])
        stand = VGroup(Line(ORIGIN, [-0.6, -1.4, 0], stroke_color=MUTED, stroke_width=4), Line(ORIGIN, [0.6, -1.4, 0], stroke_color=MUTED, stroke_width=4))
        w = VGroup(stand, wheel).move_to([-4.2, 1.0, 0])
        p1 = chip("ride  ₹3", AMBER, 24).next_to(w, DOWN, buff=0.3)
        ring = VGroup(Circle(radius=0.45, stroke_color=TEAL, stroke_width=8), Square(0.5, fill_color=CORAL, fill_opacity=1, stroke_width=0).shift(DOWN * 0.9))
        ring.move_to([-1.2, 1.1, 0])
        p2 = chip("hoopla  ₹4", TEAL, 24).next_to(ring, DOWN, buff=0.3).match_y(p1)
        self.play(FadeIn(w), FadeIn(p1), run_time=0.6)
        self.play(Rotate(wheel, PI / 2, about_point=wheel.get_center()), run_time=0.9)
        self.play(FadeIn(ring, shift=DOWN * 0.3), FadeIn(p2), run_time=0.8)
        self.at(1)
        info = VGroup(tx("hoopla = half the rides", 26, INK), tx("spent ₹20 in all", 26, INK), tx("rides = ?", 30, AMBER, BOLD)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        info.move_to([3.6, 1.2, 0])
        self.play(LaggedStart(*[FadeIn(i, shift=LEFT * 0.2) for i in info], lag_ratio=0.3), run_time=1.3)
        self.at(2)
        eqs = VGroup(mt(r"y = \tfrac{1}{2}x", size=44, color=SKY), mt(r"3x + 4y = 20", size=44, color=AMBER)).arrange(RIGHT, buff=0.8)
        eqs.move_to([0, -1.5, 0])
        self.play(Write(eqs[0]), run_time=0.8)
        self.play(Write(eqs[1]), run_time=0.8)
        self.at(3)
        self.play(*[FadeOut(m) for m in (w, p1, ring, p2, info)], eqs.animate.scale(0.85).move_to([3.6, 1.6, 0]).arrange(DOWN, buff=0.3), run_time=0.8)
        ax = plane([0, 8, 1], [0, 6, 1], 5.4, 4.2, xnums=[2, 4, 6], ynums=[2, 4]).move_to([-2.3, -0.4, 0])
        self.play(Create(ax), run_time=0.6)
        l1 = ax.plot(lambda x: x / 2, x_range=[0, 8], color=SKY, stroke_width=5)
        l2 = ax.plot(lambda x: (20 - 3 * x) / 4, x_range=[0, 6.67], color=AMBER, stroke_width=5)
        self.play(Create(l1), Create(l2), run_time=1.2)
        d = Dot(ax.c2p(4, 2), radius=0.12, color=TEAL)
        self.play(GrowFromCenter(d), Flash(d, color=TEAL), run_time=0.6)
        a = VGroup(chip("(4, 2)", TEAL, 28), tx("4 rides, 2 games", 26, INK)).arrange(DOWN, buff=0.2).move_to([3.6, -0.6, 0])
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.at(4)
        self.clear_stage(0.6)
        t = tx("Pair of Linear Equations", 68, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Three Cases", 48, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 3  ·  Video 1", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 general form
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        g = VGroup(mt(r"a_1x + b_1y + c_1 = 0", size=52, color=AMBER), mt(r"a_2x + b_2y + c_2 = 0", size=52, color=SKY)).arrange(DOWN, buff=0.35)
        g.move_to([0, 1.6, 0])
        self.play(Write(g[0]), run_time=1.0)
        self.play(Write(g[1]), run_time=1.0)
        self.at(1)
        self.play(g.animate.scale(0.8).move_to([3.4, 1.8, 0]), run_time=0.6)
        ax = plane([-4, 4, 1], [-3, 3, 1], 6.0, 4.4).move_to([-2.8, -0.6, 0])
        l1 = ax.plot(lambda x: 0.5 * x + 0.5, x_range=[-4, 4], color=AMBER, stroke_width=5)
        l2 = ax.plot(lambda x: -1.2 * x + 2.2, x_range=[-0.5, 4], color=SKY, stroke_width=5)
        self.play(Create(ax), run_time=0.6)
        self.play(Create(l1), run_time=0.7)
        self.play(Create(l2), run_time=0.7)
        self.at(2)
        x0 = 1.7 / 1.7
        p = ax.c2p(1.0, 1.0)
        d = Dot(p, radius=0.13, color=TEAL)
        self.play(GrowFromCenter(d), Flash(d, color=TEAL), run_time=0.6)
        lab = boxed(T_(r"solution $(x, y)$ = a point on \textbf{both} lines", 32), TEAL, 0.25).move_to([3.4, -0.6, 0])
        self.play(FadeIn(lab, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S3 three cases
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        h = tx("Only three possibilities", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        specs = [("int", "INTERSECTING", "one (unique) solution", "consistent", TEAL),
                 ("par", "PARALLEL", "no solution", "inconsistent", CORAL),
                 ("coi", "COINCIDENT", "infinitely many solutions", "dependent (consistent)", LAV)]
        cards = VGroup()
        for kind, n, s, c, col in specs:
            cc = case_card(kind)
            lab = VGroup(chip(n, col, 24), tx(s, 22, INK), tx(c, 20, col)).arrange(DOWN, buff=0.14).next_to(cc, DOWN, buff=0.25)
            cards.add(VGroup(cc, lab))
        cards.arrange(RIGHT, buff=0.45).move_to([0, -0.2, 0])
        for i, cd in enumerate(cards):
            self.at(i + 1)
            cc = cd[0]
            self.play(FadeIn(cc[0]), Create(cc[1]), run_time=0.5)
            self.play(Create(cc[2]), Create(cc[3]), run_time=0.9)
            if len(cc[4]):
                self.play(GrowFromCenter(cc[4]), run_time=0.4)
            self.play(FadeIn(cd[1], shift=UP * 0.2), run_time=0.6)
            if i == 1:
                rail = tx("like railway rails", 20, MUTED).next_to(cc, UP, buff=0.1)
                self.play(FadeIn(rail), run_time=0.4)
        src = tx("Textbook §3.2, p. 25", 18, MUTED).to_corner(DR, buff=0.25)
        self.play(FadeIn(src), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S4 ratio test, Table 3.1
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("The ratio test", 40, INK, BOLD), ratio_heads(34)).arrange(RIGHT, buff=0.6).to_edge(UP, buff=0.8)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.8)
        rows = [((r"x - 2y = 0", r"3x + 4y - 20 = 0"), (("1", "3"), ("-2", "4"), ("0", "-20")), (r"\neq", r"\quad"), "INTERSECTING", TEAL),
                ((r"2x + 3y - 9 = 0", r"4x + 6y - 18 = 0"), (("2", "4"), ("3", "6"), ("-9", "-18")), ("=", "="), "COINCIDENT", LAV),
                ((r"x + 2y - 4 = 0", r"2x + 4y - 12 = 0"), (("1", "2"), ("2", "4"), ("-4", "-12")), ("=", r"\neq"), "PARALLEL", CORAL)]
        ys = [1.55, 0.0, -1.55]
        for k, ((e1, e2), fr, rel, name, col) in enumerate(rows):
            self.at(k + 1)
            eq = VGroup(mt(e1, size=34), mt(e2, size=34)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([-4.3, ys[k], 0])
            if k == 0:
                r = mt(r"\dfrac{1}{3}", r"\neq", r"\dfrac{-2}{4}", size=42)
                r[1].set_color(CORAL)
            else:
                r = ratios(fr, rel, size=42)
            r.move_to([0.3, ys[k], 0])
            c = chip(name, col, 24).move_to([4.6, ys[k], 0])
            self.play(FadeIn(eq, shift=RIGHT * 0.2), run_time=0.6)
            self.play(Write(r), run_time=1.6)
            if k == 1:
                half = tx("all = ½", 20, LAV).next_to(r, DOWN, buff=0.08)
                self.play(FadeIn(half), run_time=0.3)
            if k == 2:
                n = tx("½ = ½ ≠ ⅓", 20, CORAL).next_to(r, DOWN, buff=0.08)
                self.play(FadeIn(n), run_time=0.3)
            self.play(GrowFromCenter(c), run_time=0.5)
        src = tx("Textbook Table 3.1, p. 26", 18, MUTED).to_corner(DR, buff=0.25)
        self.add(src)
        self.at(4)
        self.play(*[FadeOut(m) for m in self.mobjects if not getattr(m, "_keep", False) and m is not h and m is not src], run_time=0.5)
        rules = VGroup(
            VGroup(mt(r"\dfrac{a_1}{a_2} \neq \dfrac{b_1}{b_2}", size=42), chip("intersect · unique solution", TEAL, 24)),
            VGroup(mt(r"\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} = \dfrac{c_1}{c_2}", size=42), chip("coincident · infinitely many", LAV, 24)),
            VGroup(mt(r"\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} \neq \dfrac{c_1}{c_2}", size=42), chip("parallel · no solution", CORAL, 24)))
        for r in rules:
            r.arrange(RIGHT, buff=0.5)
        rules.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, -0.2, 0])
        for r in rules:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S5 SSLC 2019 Q2 + MQP3 Q13
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qc = qcard([r"The lines represented by $2x + 3y - 9 = 0$ and $4x + 6y - 18 = 0$ are",
                    r"(A) intersecting lines \quad (B) perpendicular lines to each other",
                    r"(C) parallel lines \quad (D) coincident lines"], "SSLC 2019  ·  Q2  ·  MCQ", y=1.9, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        r = ratios((("2", "4"), ("3", "6"), ("-9", "-18")), ("=", "="), size=48).move_to([-1.5, -0.4, 0])
        self.play(Write(r), run_time=1.5)
        a = chip("all = ½  →  (D) coincident", TEAL, 28).next_to(r, RIGHT, buff=0.6)
        self.play(GrowFromCenter(a), run_time=0.5)
        self.at(2)
        m = VGroup(exam_badge("Model Paper 3 (2026-27) · Q13", color=LAV), tx("same pair: how many solutions?", 26, INK),
                   chip("infinitely many", LAV, 26)).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(m, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S6 2022 Q1 + 2023 Q7 (parallel)
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        qc = qcard([r"The graphical representation of the pair of lines $x + 2y - 4 = 0$ and",
                    r"$2x + 4y - 12 = 0$ is \quad (A) intersecting lines \quad (B) parallel lines",
                    r"(C) coincident lines \quad (D) perpendicular lines"],
                   "SSLC 2022  ·  Q1  ·  MCQ", y=2.0, size=30)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        r = ratios((("1", "2"), ("2", "4"), ("-4", "-12")), ("=", r"\neq"), size=44).move_to([-2.6, 0.1, 0])
        self.play(Write(r), run_time=1.4)
        a = chip("(B) parallel", CORAL, 28).next_to(r, RIGHT, buff=0.5)
        self.play(GrowFromCenter(a), run_time=0.5)
        self.at(2)
        tags = VGroup(chip("Textbook Example 7 (rails)", LAV, 20), chip("Model Paper 2 · Q6", LAV, 20)).arrange(RIGHT, buff=0.25)
        tags.next_to(a, RIGHT, buff=0.3)
        if tags.get_right()[0] > 6.8:
            tags.arrange(DOWN, buff=0.12).next_to(a, RIGHT, buff=0.3)
        self.play(FadeIn(tags), run_time=0.5)
        self.at(3)
        ln = Line([-6.3, -0.85, 0], [6.3, -0.85, 0], stroke_color=GRID_C, stroke_width=2)
        q2 = VGroup(exam_badge("SSLC 2023 · Q7 · MCQ"), mt(r"4x + 5y - 10 = 0,\quad 8x + 10y + 20 = 0", size=40)).arrange(RIGHT, buff=0.4)
        q2.move_to([0, -1.4, 0])
        self.play(Create(ln), FadeIn(q2, shift=UP * 0.2), run_time=0.8)
        r2 = ratios((("4", "8"), ("5", "10"), ("-10", "20")), ("=", r"\neq"), size=44).move_to([-2.6, -2.6, 0])
        self.play(Write(r2[:4]), run_time=1.0)
        self.at(4)
        self.play(Write(r2[4]), run_time=0.6)
        sg = tx("= −½  (sign!)", 22, CORAL).next_to(r2[4], DOWN, buff=0.08)
        a2 = chip("(D) parallel", CORAL, 28).next_to(r2, RIGHT, buff=0.5)
        self.play(FadeIn(sg), GrowFromCenter(a2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S7 intersecting / one solution
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        rows = [("SSLC 2021 · Q3 · MCQ", r"x - 2y = 0,\;\; 3x + 4y - 20 = 0", r"\dfrac{1}{3} \neq \dfrac{-2}{4}", "(A) intersecting", 1.7),
                ("SSLC 2024 · Q12", r"2x - 3y + 4 = 0,\;\; 3x + 5y + 8 = 0", r"\dfrac{2}{3} \neq \dfrac{-3}{5}", "one solution", 0.0),
                ("SSLC 2025 · Q13", r"2x + 3y - 9 = 0,\;\; 3x + 2y - 6 = 0", r"\dfrac{2}{3} \neq \dfrac{3}{2}", "one solution", -1.7)]
        marks = [(0, 1), (2, 3), (4, None)]
        for k, (b, e, r, a, y) in enumerate(rows):
            self.at(marks[k][0])
            q = VGroup(exam_badge(b), mt(e, size=38)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([-3.0, y, 0])
            self.play(FadeIn(q, shift=RIGHT * 0.2), run_time=0.8)
            if marks[k][1] is not None:
                self.at(marks[k][1])
            rr = mt(r, size=42).move_to([1.9, y - 0.1, 0])
            ch = chip(a, TEAL, 26).next_to(rr, RIGHT, buff=0.4)
            self.play(Write(rr), run_time=1.0)
            self.play(GrowFromCenter(ch), run_time=0.4)
            if k == 0:
                t = tx("= textbook Table 3.1, pair 1", 18, LAV).next_to(ch, DOWN, buff=0.1)
                self.play(FadeIn(t), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S8 rule MCQs
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        h = tx("Asked as the rule itself", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        rows = [("SSLC 2020 · Q1  ·  SSLC 2026 · Q4", r"$\dfrac{a_1}{a_2} \neq \dfrac{b_1}{b_2}$ \;$\Rightarrow$", "unique solution", TEAL),
                ("SSLC 2021 · Q5", r"parallel \;$\Rightarrow$", "a₁/a₂ = b₁/b₂ ≠ c₁/c₂", CORAL),
                ("SSLC 2025 · Q2", r"coincident \;$\Rightarrow$", "a₁/a₂ = b₁/b₂ = c₁/c₂", LAV),
                ("SSLC 2022 · Q9", r"inconsistent \;$\Rightarrow$", "no solution", CORAL)]
        g = VGroup()
        for b, q, a, c in rows:
            g.add(VGroup(exam_badge(b), T_(q, 34), chip(a, c, 24)).arrange(RIGHT, buff=0.35))
        g.arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to([0, -0.1, 0])
        for k, r in enumerate(g):
            self.at(k + 1)
            self.play(FadeIn(r[:2], shift=RIGHT * 0.2), run_time=0.6)
            self.play(GrowFromCenter(r[2]), run_time=0.4)
        mq = tx("Model Papers 1, 3, 4 · Q1/Q2 ask the same relations", 22, LAV).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(mq), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S9 practice
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"$5x - 4y + 8 = 0$, \; $7x + 6y - 9 = 0$", "compare a and b first", "Ex 3.1 Q2 (i)"),
                 (r"$9x + 3y + 12 = 0$, \; $18x + 6y + 24 = 0$", "check all three", "Ex 3.1 Q2 (ii)"),
                 (r"$6x - 3y + 10 = 0$, \; $2x - y + 9 = 0$", "b₁/b₂ = −3/−1", "Ex 3.1 Q2 (iii)"),
                 (r"$2x - 3y = 8$, \; $4x - 6y = 9$", "consistent?", "Ex 3.1 Q3 (ii)"),
                 (r"$5x - 3y = 11$, \; $-10x + 6y = -22$", "mind the signs", "Ex 3.1 Q3 (iv)")]
        ys = [1.6, 0.6, -0.4, -1.4, -2.4]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 36),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER)).arrange(RIGHT, buff=0.15),
                         tx(src, 18, LAV)).arrange(RIGHT, buff=0.45)
            if row.width > 12.6:
                row.scale_to_fit_width(12.6)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=0.9)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S10 recap
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Each equation is a line. The solution is where the lines meet.", TEAL),
               (r"Intersecting: 1 solution \;·\; parallel: none \;·\; coincident: infinitely many", AMBER),
               (r"Compare $\dfrac{a_1}{a_2}$, $\dfrac{b_1}{b_2}$, $\dfrac{c_1}{c_2}$, and watch the signs.", LAV)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 36)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.6, 0])
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Find k, p, a and b from the ratios", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
