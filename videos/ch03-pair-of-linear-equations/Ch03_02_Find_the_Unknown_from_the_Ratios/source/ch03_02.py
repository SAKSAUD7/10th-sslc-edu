from ace_style import *

GRID_C = "#2A3563"


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def rule_chip(kind):
    d = {"coi": (r"\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} = \dfrac{c_1}{c_2}", LAV, "COINCIDENT"),
         "par": (r"\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} \neq \dfrac{c_1}{c_2}", CORAL, "PARALLEL / INCONSISTENT"),
         "uni": (r"\dfrac{a_1}{a_2} \neq \dfrac{b_1}{b_2}", TEAL, "UNIQUE SOLUTION")}[kind]
    m = mt(d[0], size=40)
    return VGroup(chip(d[2], d[1], 22), m).arrange(RIGHT, buff=0.35), d[1]


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        depot = VGroup(Square(0.6, fill_color=PANEL2, fill_opacity=1, stroke_color=MUTED), tx("depot", 18, MUTED)).arrange(DOWN, buff=0.1)
        depot.move_to([-5, -1.6, 0])
        self.play(FadeIn(depot), run_time=0.4)
        o = depot[0].get_center()
        r1 = Line(o, o + np.array([9, 3.6, 0]), stroke_color=AMBER, stroke_width=5)
        r2 = Line(o, o + np.array([9, 1.2, 0]), stroke_color=SKY, stroke_width=5)
        b1 = Dot(o, radius=0.12, color=AMBER)
        b2 = Dot(o, radius=0.12, color=SKY)
        self.play(Create(r1), Create(r2), MoveAlongPath(b1, r1), MoveAlongPath(b2, r2), run_time=2.0)
        qs = VGroup(chip("cross?", TEAL, 24), chip("never meet?", CORAL, 24), chip("same road?", LAV, 24)).arrange(RIGHT, buff=0.3).to_edge(UP, buff=1.0)
        self.play(LaggedStart(*[FadeIn(q, shift=DOWN * 0.2) for q in qs], lag_ratio=0.3), run_time=1.0)
        self.at(1)
        eq = mt(r"4x + ", r"p", r"y + 8 = 0", size=56).move_to([2.6, -2.3, 0])
        eq[1].set_color(AMBER)
        box = SurroundingRectangle(eq[1], color=AMBER, buff=0.1)
        self.play(Write(eq), run_time=0.8)
        self.play(Create(box), Indicate(eq[1], color=AMBER), run_time=0.8)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Pair of Linear Equations", 68, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Find the Unknown from the Ratios", 46, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 3  ·  Video 2", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 plan
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("The 3-step plan", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        s1 = VGroup(chip("1", TEAL, 24), tx("Read the case from the question", 30, INK)).arrange(RIGHT, buff=0.3).move_to([-2.2, 1.8, 0]).to_edge(LEFT, buff=1.2)
        self.play(FadeIn(s1, shift=RIGHT * 0.2), run_time=0.6)
        self.at(1)
        s2 = VGroup(chip("2", TEAL, 24), tx("Write the matching rule", 30, INK)).arrange(RIGHT, buff=0.3).next_to(s1, DOWN, buff=0.35).align_to(s1, LEFT)
        self.play(FadeIn(s2, shift=RIGHT * 0.2), run_time=0.5)
        rules = VGroup(*[rule_chip(k)[0] for k in ("coi", "par", "uni")]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        rules.next_to(s2, DOWN, buff=0.3).shift(RIGHT * 0.8)
        for r in rules:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
        self.at(2)
        s3 = VGroup(chip("3", TEAL, 24), tx("Put in the numbers and solve", 30, INK)).arrange(RIGHT, buff=0.3).next_to(rules, DOWN, buff=0.35).align_to(s1, LEFT)
        self.play(FadeIn(s3, shift=RIGHT * 0.2), run_time=0.6)
        self.at(3)
        w = boxed(tx("parallel?  always check the 3rd ratio", 26, CORAL, SEMIBOLD), CORAL, 0.2).move_to([3.3, -0.4, 0])
        self.play(FadeIn(w, scale=0.95), Indicate(rules[1], color=CORAL), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S3 SSLC 2023 Q10
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        qc = qcard([r"If the pair of lines represented by the linear equations $x + 2y - 4 = 0$ and",
                    r"$ax + by - 12 = 0$ are coincident lines, then find the values of $a$ and $b$."],
                   "SSLC 2023  ·  Q10  ·  1 mark", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        r = mt(r"\dfrac{1}{a}", "=", r"\dfrac{2}{b}", "=", r"\dfrac{-4}{-12}", "=", r"\dfrac{1}{3}", size=50).move_to([0, 0.4, 0])
        r[4].set_color(AMBER)
        r[6].set_color(AMBER)
        self.play(Write(r[:5]), run_time=1.2)
        self.play(Write(r[5:]), Indicate(r[4], color=AMBER), run_time=0.9)
        self.at(2)
        s1 = mt(r"\dfrac{1}{a} = \dfrac{1}{3} \Rightarrow a = 3", size=44, color=TEAL).move_to([-2.8, -1.1, 0])
        s2 = mt(r"\dfrac{2}{b} = \dfrac{1}{3} \Rightarrow b = 6", size=44, color=TEAL).move_to([2.8, -1.1, 0])
        self.play(Write(s1), run_time=1.0)
        self.play(Write(s2), run_time=1.0)
        self.at(3)
        n = VGroup(chip("a = 3, b = 6", TEAL, 30), T_(r"$3x + 6y - 12 = 0$ \;=\; $3 \times (x + 2y - 4)$", 34, MUTED)).arrange(RIGHT, buff=0.5)
        n.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(n, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S4 SSLC 2021 Q6
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        qc = qcard([r"If the pair of lines $2x + 3y + 7 = 0$ and $ax + by + 14 = 0$ are coincident",
                    r"lines then the values of $a$ and $b$ are respectively equal to",
                    r"(A) $2$ and $3$ \quad (B) $3$ and $2$ \quad (C) $4$ and $6$ \quad (D) $1$ and $2$"],
                   "SSLC 2021  ·  Q6  ·  MCQ", y=1.95, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        r = mt(r"\dfrac{2}{a} = \dfrac{3}{b} = \dfrac{7}{14} = \dfrac{1}{2}", size=50).move_to([0, -0.2, 0])
        self.play(Write(r), run_time=1.4)
        s = mt(r"a = 4,\qquad b = 6", size=48, color=TEAL).next_to(r, DOWN, buff=0.4)
        self.play(Write(s), run_time=0.9)
        self.at(2)
        a = VGroup(chip("(C)  4 and 6", TEAL, 30), T_(r"$4x + 6y + 14 = 0$ is the first equation $\times 2$", 32, MUTED)).arrange(RIGHT, buff=0.5)
        a.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S5 SSLC 2026 Q14 + MQP4 Q10
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qc = qcard([r"If the lines represented by the equations $4x + py + 8 = 0$ and",
                    r"$4x + 4y + 2 = 0$ are parallel, then find the value of $p$."], "SSLC 2026  ·  Q14  ·  1 mark", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        s = mt(r"\dfrac{4}{4} = \dfrac{p}{4}", r"\;\Rightarrow\;", r"p = 4", size=48).move_to([-2.6, 0.3, 0])
        s[2].set_color(TEAL)
        self.play(Write(s), run_time=1.4)
        self.at(2)
        c = VGroup(mt(r"\dfrac{c_1}{c_2} = \dfrac{8}{2} = 4 \neq 1", size=44, color=CORAL), tick_mark(TEAL, 0.3)).arrange(RIGHT, buff=0.3)
        c.move_to([3.2, 0.3, 0])
        self.play(Write(c[0]), run_time=1.0)
        self.play(Create(c[1]), run_time=0.4)
        a = chip("p = 4  (really parallel)", TEAL, 26).move_to([0, -0.85, 0])
        self.play(GrowFromCenter(a), run_time=0.5)
        self.at(3)
        ln = Line([-6.3, -1.45, 0], [6.3, -1.45, 0], stroke_color=GRID_C, stroke_width=2)
        q2 = VGroup(exam_badge("Model Paper 4 (2026-27) · Q10", color=LAV), mt(r"12x + py + 8 = 0,\;\; 4x + 2y + 2 = 0", size=38)).arrange(RIGHT, buff=0.4)
        q2.move_to([0, -2.0, 0])
        self.play(Create(ln), FadeIn(q2, shift=UP * 0.2), run_time=0.8)
        s2 = mt(r"\dfrac{12}{4} = 3 = \dfrac{p}{2} \Rightarrow p = 6", r"\qquad", r"\dfrac{8}{2} = 4 \neq 3", size=40).move_to([0, -3.0, 0])
        s2[2].set_color(CORAL)
        self.play(Write(s2), run_time=1.8)
        self.finish()


# ------------------------------------------------------------------ S6 SSLC 2020 Q19
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the value of $k$, if the pair of linear equations $2x - 3y = 8$ and",
                    r"$2(k - 4)x - ky = k + 3$ are inconsistent."], "SSLC 2020  ·  Q19  ·  2 marks", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        r = VGroup(chip("inconsistent = parallel", CORAL, 22), mt(r"\dfrac{a_1}{a_2} = \dfrac{b_1}{b_2} \neq \dfrac{c_1}{c_2}", size=40)).arrange(RIGHT, buff=0.4)
        r.move_to([0, 0.75, 0])
        self.play(FadeIn(r, shift=UP * 0.2), run_time=0.8)
        self.at(2)
        l1 = mt(r"\dfrac{2}{2(k - 4)} = \dfrac{-3}{-k}", size=44).move_to([-3.4, -0.6, 0])
        self.play(Write(l1), run_time=1.0)
        l2 = mt(r"2k = 6(k - 4) = 6k - 24", size=40).next_to(l1, RIGHT, buff=0.5)
        self.play(Write(l2), run_time=1.2)
        l3 = mt(r"4k = 24 \;\Rightarrow\; k = 6", size=46, color=TEAL).move_to([0, -1.75, 0])
        self.play(Write(l3), run_time=1.0)
        self.at(3)
        ck = VGroup(T_(r"check, $k = 6$: \; $4x - 6y = 9$", 32, MUTED),
                    mt(r"\dfrac{2}{4} = \dfrac{-3}{-6} = \dfrac{1}{2} \neq \dfrac{8}{9}", size=40), tick_mark(TEAL, 0.3)).arrange(RIGHT, buff=0.35)
        ck.move_to([0, -2.85, 0])
        self.play(FadeIn(ck, shift=UP * 0.2), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S7 Ex 3.1 Q6
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        b = exam_badge("Textbook Exercise 3.1  ·  Q6", color=LAV)
        g = mt(r"2x + 3y - 8 = 0", size=52, color=AMBER)
        top = VGroup(b, g).arrange(RIGHT, buff=0.5).move_to([0, 2.2, 0])
        self.play(FadeIn(top, shift=UP * 0.2), run_time=0.8)
        rows = [("intersecting", TEAL, r"3x + 2y - 7 = 0", r"\tfrac{2}{3} \neq \tfrac{3}{2}", "change the x : y ratio"),
                ("parallel", CORAL, r"4x + 6y - 9 = 0", r"\tfrac{2}{4} = \tfrac{3}{6} \neq \tfrac{-8}{-9}", "same x : y, new constant"),
                ("coincident", LAV, r"4x + 6y - 16 = 0", r"\tfrac{2}{4} = \tfrac{3}{6} = \tfrac{-8}{-16}", "multiply everything by 2")]
        ys = [0.8, -0.6, -2.0]
        for k, (n, c, e, r, how) in enumerate(rows):
            self.at(k + 1)
            row = VGroup(chip(n, c, 24), mt(e, size=44), mt(r, size=40, color=MUTED)).arrange(RIGHT, buff=0.5)
            row.move_to([0, ys[k], 0])
            hw = tx(how, 20, c).next_to(row, DOWN, buff=0.1)
            self.play(FadeIn(row[0]), Write(row[1]), run_time=0.9)
            self.play(FadeIn(row[2]), FadeIn(hw), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S8 practice
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"$3x + 2y - 5 = 0$, \; $6x + ky - 10 = 0$ coincident: $k$?", "all ratios = 1/2"),
                 (r"$2x + ky + 3 = 0$, \; $4x + 6y + 5 = 0$ parallel: $k$?", "check c at the end"),
                 (r"$x + 2y + 3 = 0$, \; $ax + 4y + 6 = 0$ coincident: $a$?", "b and c give 1/2"),
                 (r"A line parallel to $2x + 3y - 8 = 0$", "keep 2 : 3"),
                 (r"$kx + 2y = 5$, \; $3x + y = 1$ unique solution: $k$?", "k/3 ≠ 2/1")]
        ys = [1.6, 0.6, -0.4, -1.4, -2.4]
        for k, ((q, hint), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 34),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER)).arrange(RIGHT, buff=0.15)).arrange(RIGHT, buff=0.45)
            if row.width > 12.6:
                row.scale_to_fit_width(12.6)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=0.9)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        src = tx("ACE practice  ·  Q4 from Textbook Ex 3.1 Q6", 18, MUTED).to_edge(DOWN, buff=0.3)
        self.add(src)
        self.finish()


# ------------------------------------------------------------------ S9 recap
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Read the case $\rightarrow$ write the rule $\rightarrow$ solve for the unknown.", TEAL),
               (r"Coincident: all three ratios equal. Use the known ratio for each unknown.", LAV),
               (r"Parallel / inconsistent: first two equal, third different. Always check the third.", CORAL)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 34)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.6, 0])
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Graphical Method: the 4-mark question", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
