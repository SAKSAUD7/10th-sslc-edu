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


FORM = r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}"


def abc(a, b, c, y=1.15):
    return VGroup(chip("a = " + a, AMBER, 26), chip("b = " + b, SKY, 26), chip("c = " + c, LAV, 26)).arrange(RIGHT, buff=0.4).move_to([-3.4, y, 0])


def fsolve(self, a, b, c, dcalc, sub, roots, ans, marks, ys=(1.15, 0.3, -0.85, -2.0)):
    g = abc(a, b, c, ys[0])
    self.play(LaggedStart(*[FadeIn(x, scale=0.8) for x in g], lag_ratio=0.25), run_time=0.9)
    d = mt(dcalc, size=38, color=AMBER)
    d.align_to([-5.9, 0, 0], LEFT).set_y(ys[1])
    self.play(Write(d), run_time=1.0)
    if marks[0] is not None:
        self.at(marks[0])
    s = mt(sub, size=44)
    s.align_to([-5.9, 0, 0], LEFT).set_y(ys[2])
    self.play(Write(s), run_time=1.1)
    if marks[1] is not None:
        self.at(marks[1])
    r = mt(roots, size=40, color=TEAL)
    r.align_to([-5.9, 0, 0], LEFT).set_y(ys[3])
    self.play(Write(r), run_time=1.1)
    a_ = answer(ans, y=-3.1)
    self.play(FadeIn(a_, shift=UP * 0.2), run_time=0.6)


def side_formula(self):
    f = boxed(mt(FORM, size=34, color=TEAL), TEAL, 0.18).move_to([4.6, 0.6, 0])
    self.play(FadeIn(f), run_time=0.5)
    return f


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        e = mt(r"x^2 + 5x + 2 = 0", size=60).move_to([0, 2.2, 0])
        self.play(Write(e), run_time=0.9)
        tries = VGroup(T_(r"multiply to 2, add to 5 \; ?", 34, AMBER),
                       VGroup(mt(r"1 \times 2 = 2,\; 1 + 2 = 3", size=36, color=MUTED), cross_mark(CORAL, 0.22)).arrange(RIGHT, buff=0.3)).arrange(DOWN, buff=0.25)
        tries.move_to([0, 0.9, 0])
        self.play(FadeIn(tries[0]), run_time=0.5)
        self.play(FadeIn(tries[1]), run_time=0.7)
        self.at(1)
        st = chip("factorisation stuck  →  use the formula", CORAL, 26).move_to([0, -0.2, 0])
        self.play(FadeIn(st, scale=0.9), run_time=0.6)
        self.at(2)
        b = exam_badge("SSLC 2021 · Q13 · 1 mark").move_to([0, -1.2, 0])
        f = mt(FORM, size=54, color=TEAL).next_to(b, DOWN, buff=0.3)
        a = chip("(A)", TEAL, 24).next_to(f, RIGHT, buff=0.4)
        self.play(FadeIn(b), Write(f), run_time=1.3)
        self.play(FadeIn(a), run_time=0.4)
        self.at(3)
        self.clear_stage(0.6)
        t = tx("Quadratic Equations", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("The Quadratic Formula", 52, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 4  ·  Video 4", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 formula
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        f = mt(r"x = \frac{-b \pm \sqrt{", r"b^2 - 4ac", r"}}{2a}", size=80, color=TEAL)
        fb = boxed(f, TEAL, 0.35).move_to([0, 1.6, 0])
        self.play(FadeIn(fb, scale=0.9), run_time=1.2)
        who = tx("Sridharacharya, C.E. 1025", 26, MUTED).next_to(fb, DOWN, buff=0.2)
        self.play(FadeIn(who), run_time=0.5)
        self.at(1)
        hl = SurroundingRectangle(f[1], color=AMBER, buff=0.08)
        lab = chip("discriminant D", AMBER, 24).next_to(who, DOWN, buff=0.25)
        self.play(Create(hl), FadeIn(lab), f[1].animate.set_color(AMBER), run_time=0.8)
        self.at(2)
        steps = VGroup(*[VGroup(chip(str(i + 1), TEAL, 22), tx(s, 28, INK)).arrange(RIGHT, buff=0.25)
                         for i, s in enumerate(["a, b, c with signs", "find D", "substitute", "take + and − separately"])])
        steps.arrange(RIGHT, buff=0.5).move_to([0, -1.6, 0])
        if steps.width > 13.2:
            steps.scale_to_fit_width(13.2)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in steps], lag_ratio=0.4), run_time=2.0)
        self.finish()


# ------------------------------------------------------------------ S3 2019=2023
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the roots of the equation $2x^2 - 5x + 3 = 0$ by using `quadratic formula'."], "SSLC 2019 Q25 = SSLC 2023 Q20 · 2 marks", y=2.3)
        side_formula(self)
        self.at(1)
        fsolve(self, "2", "−5", "3", r"D = (-5)^2 - 4(2)(3) = 25 - 24 = 1",
               r"x = \frac{-(-5) \pm \sqrt{1}}{2(2)} = \frac{5 \pm 1}{4}",
               r"x = \frac{6}{4} = \frac{3}{2} \quad\text{or}\quad x = \frac{4}{4} = 1", "roots:  3/2  and  1", [2, 3])
        self.finish()


# ------------------------------------------------------------------ S4 2024
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the roots of the quadratic equation $2x^2 - 3x - 1 = 0$ using quadratic formula."], "SSLC 2024 · Q20 · 2 marks", y=2.3)
        side_formula(self)
        self.at(1)
        fsolve(self, "2", "−3", "−1", r"D = 9 - 4(2)(-1) = 9 + 8 = 17",
               r"x = \frac{3 \pm \sqrt{17}}{2(2)} = \frac{3 \pm \sqrt{17}}{4}",
               r"x = \frac{3 + \sqrt{17}}{4} \quad\text{or}\quad x = \frac{3 - \sqrt{17}}{4}", "roots:  (3 + √17)/4  and  (3 − √17)/4", [2, 3])
        self.finish()


# ------------------------------------------------------------------ S5 2022
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the roots of $x^2 + 5x + 2 = 0$ by using quadratic formula."], "SSLC 2022 · Q20 · 2 marks", y=2.3)
        side_formula(self)
        self.at(1)
        fsolve(self, "1", "5", "2", r"D = 25 - 4(1)(2) = 17",
               r"x = \frac{-5 \pm \sqrt{17}}{2}",
               r"x = \frac{-5 + \sqrt{17}}{2} \quad\text{or}\quad x = \frac{-5 - \sqrt{17}}{2}", "roots:  (−5 ± √17)/2", [2, 2])
        self.finish()


# ------------------------------------------------------------------ S6 2016
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        story(self, [r"Solve the quadratic equation $x^2 - 4x + 2 = 0$ by formula method."], "SSLC 2016 · Q25 · 2 marks", y=2.3)
        side_formula(self)
        self.at(1)
        fsolve(self, "1", "−4", "2", r"D = 16 - 8 = 8, \quad \sqrt{8} = \sqrt{4 \times 2} = 2\sqrt{2}",
               r"x = \frac{4 \pm 2\sqrt{2}}{2}",
               r"x = 2 + \sqrt{2} \quad\text{or}\quad x = 2 - \sqrt{2}", "roots:  2 + √2  and  2 − √2", [2, 2])
        self.finish()


# ------------------------------------------------------------------ S7 2015
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the roots of the equation $x^2 + 7x + 12 = 0$ by using the formula."], "SSLC 2015 · Q21 · 2 marks", y=2.3)
        side_formula(self)
        self.at(1)
        g = abc("1", "7", "12")
        self.play(FadeIn(g), run_time=0.5)
        s = mt(r"D = 49 - 48 = 1, \quad x = \frac{-7 \pm 1}{2} = -3 \;\text{or}\; -4", size=40, color=TEAL)
        s.align_to([-5.9, 0, 0], LEFT).set_y(-0.1)
        self.play(Write(s), run_time=1.4)
        self.at(2)
        tip = VGroup(chip("TIP", AMBER, 22), T_(r"$D$ a perfect square $\Rightarrow$ it also factorises: \; $(x + 3)(x + 4) = 0$", 32, INK)).arrange(RIGHT, buff=0.3)
        tip.move_to([0, -1.6, 0])
        self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.8)
        w = tx("but if the question says “use the formula”, use it", 26, CORAL).move_to([0, -2.5, 0])
        self.play(FadeIn(w), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S8 pole Ex 8
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        story(self, [r"A pole is erected on the boundary of a circular park of diameter 13 m so that the difference",
                     r"of its distances from two diametrically opposite gates A and B is 7 m. Possible? Where?"],
              "Textbook Example 8", y=2.3, size=28, color=LAV)
        O = np.array([-4.0, -0.9, 0])
        R = 1.9
        circ = Circle(radius=R, stroke_color=MUTED, stroke_width=3).move_to(O)
        A = O + LEFT * R
        B = O + RIGHT * R
        ang = np.arccos(-7 / 13 * 1.0) if False else None
        # P with BP = 5, AP = 12 on a circle of diameter 13: angle from B
        th = 2 * np.arcsin(5 / 13)
        P = O + R * np.array([np.cos(th), np.sin(th), 0])
        ab = Line(A, B, stroke_color=INK, stroke_width=3)
        pa = Line(P, A, stroke_color=AMBER, stroke_width=4)
        pb = Line(P, B, stroke_color=SKY, stroke_width=4)
        dots = VGroup(*[Dot(p, color=INK, radius=0.07) for p in (A, B, P)])
        la = tx("A", 26, INK).next_to(A, LEFT, buff=0.12)
        lb = tx("B", 26, INK).next_to(B, RIGHT, buff=0.12)
        lp = tx("P", 26, INK).next_to(P, UR, buff=0.08)
        l13 = tx("13 m", 22, MUTED).next_to(ab, DOWN, buff=0.1)
        self.play(Create(circ), Create(ab), FadeIn(dots), FadeIn(la), FadeIn(lb), FadeIn(l13), run_time=1.0)
        self.at(1)
        self.play(Create(pa), Create(pb), FadeIn(lp), run_time=0.8)
        lx = mt("x", size=32, color=SKY).next_to(pb.get_center(), RIGHT, buff=0.12)
        lx7 = mt("x + 7", size=32, color=AMBER).next_to(pa.get_center(), UL, buff=0.05)
        ra = RightAngle(Line(P, A), Line(P, B), length=0.22, stroke_color=TEAL, quadrant=(1, 1))
        self.play(FadeIn(lx), FadeIn(lx7), Create(ra), run_time=0.7)
        self.at(2)
        g = col([r"(x + 7)^2 + x^2 = 13^2", r"2x^2 + 14x - 120 = 0", r"x^2 + 7x - 60 = 0"], -0.9, 0.95, size=38)
        write_lines(self, g, 0.85)
        self.at(3)
        d = mt(r"D = 49 + 240 = 289 > 0, \;\; \sqrt{289} = 17", size=36, color=AMBER).next_to(g, DOWN, buff=0.3).align_to(g, LEFT)
        self.play(Write(d), run_time=1.0)
        self.at(4)
        r = mt(r"x = \frac{-7 \pm 17}{2} = 5 \;\text{or}\; -12", size=40, color=TEAL).next_to(d, DOWN, buff=0.3).align_to(g, LEFT)
        self.play(Write(r), run_time=1.0)
        a = answer("5 m from gate B,  12 m from gate A", y=-3.15)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S9 practice
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn: use the formula", 44, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"$2x^2 - 6x + 3 = 0$", "D = 12, √12 = 2√3", "Ex 4.3 Q1 (iii)"),
                 (r"$3x^2 - 5x + 2 = 0$", "D = 1", "Model Paper 1 · Q20 OR"),
                 (r"$x^2 + 4x - 60 = 0$", "compare with video 2", "SSLC 2026 · Q21"),
                 (r"$2x^2 + x - 6 = 0$", "D = 49", "Ex 4.2 Q1 (ii)"),
                 (r"$3x^2 - 4\sqrt{3}x + 4 = 0$", "D = 48 − 48", "Ex 4.3 Q1 (ii)")]
        ys = [1.6, 0.6, -0.4, -1.4, -2.4]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 38),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER)).arrange(RIGHT, buff=0.15),
                         tx(src, 18, LAV)).arrange(RIGHT, buff=0.45)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=1.2)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S10 recap
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        f = mt(FORM, size=54, color=TEAL).move_to([0, 1.5, 0])
        self.at(1)
        self.play(Write(f), run_time=1.0)
        pts = [(r"$a$, $b$, $c$ with signs; \; find $D$ first, then substitute", AMBER),
               (r"Simplify the root; take $+$ and $-$ separately", LAV)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 36)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, -0.1, 0])
        for i in range(2):
            self.at(i + 2)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Word Problems", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.wait(1.0)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
