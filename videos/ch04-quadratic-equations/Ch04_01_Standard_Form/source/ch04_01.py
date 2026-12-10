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


# ------------------------------------------------------------------ S1 prayer hall
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        hall = Rectangle(width=5.0, height=2.4, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.12)
        hall.move_to([-3.0, 0.3, 0])
        area = tx("300 m²", 40, TEAL, BOLD).move_to(hall)
        self.play(Create(hall), run_time=1.0)
        self.play(FadeIn(area), run_time=0.5)
        self.at(1)
        bx = mt("x", size=40, color=AMBER).next_to(hall, LEFT, buff=0.25)
        lx = mt("2x + 1", size=40, color=SKY).next_to(hall, DOWN, buff=0.25)
        self.play(FadeIn(bx), FadeIn(lx), run_time=0.7)
        e1 = mt(r"x(2x + 1) = 300", size=46).move_to([3.4, 1.0, 0])
        self.play(Write(e1), run_time=1.0)
        self.at(2)
        e2 = mt(r"2x^2 + x - 300 = 0", size=50, color=TEAL).move_to([3.4, -0.2, 0])
        self.play(TransformFromCopy(e1, e2), run_time=1.0)
        hl = SurroundingRectangle(e2[0][0:3], color=AMBER, buff=0.08)
        lab = chip("x² → quadratic", AMBER, 24).next_to(e2, DOWN, buff=0.4)
        self.play(Create(hl), FadeIn(lab), run_time=0.7)
        self.at(3)
        self.clear_stage(0.6)
        t = tx("Quadratic Equations", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Standard Form", 52, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 4  ·  Video 1", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 definition
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        f = mt("a", "x^2", "+", "b", "x", "+", "c", "=", "0", size=84)
        f[0].set_color(AMBER)
        f[3].set_color(SKY)
        f[6].set_color(LAV)
        f.move_to([0, 1.7, 0])
        self.play(Write(f), run_time=1.4)
        cond = mt(r"a \neq 0", size=50, color=CORAL).next_to(f, RIGHT, buff=0.6)
        self.play(FadeIn(cond, scale=0.9), run_time=0.6)
        self.at(1)
        why = VGroup(mt(r"a = 0:", size=40, color=CORAL), mt(r"bx + c = 0", size=40), tx("only linear", 28, MUTED)).arrange(RIGHT, buff=0.35)
        why.move_to([0, 0.3, 0])
        self.play(FadeIn(why, shift=UP * 0.2), run_time=0.8)
        self.at(2)
        self.play(FadeOut(why), run_time=0.4)
        pts = VGroup(tx("all terms on one side,  = 0 on the other", 30, INK),
                     tx("powers in descending order:  x²,  x,  number", 30, INK)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        pts.move_to([0, 0.15, 0])
        self.play(FadeIn(pts, shift=RIGHT * 0.2), run_time=0.9)
        b = exam_badge("SSLC 2022 · Q11 · 1 mark: write the standard form").next_to(pts, DOWN, buff=0.45)
        self.play(FadeIn(b), run_time=0.5)
        self.at(3)
        ex = mt("2", "x^2", "+", "x", "-", "300", "=", "0", size=54).move_to([0, -2.1, 0])
        self.play(FadeOut(b), Write(ex), run_time=1.0)
        labs = VGroup(mt("a = 2", size=36, color=AMBER), mt("b = 1", size=36, color=SKY), mt("c = -300", size=36, color=LAV))
        labs.arrange(RIGHT, buff=0.9).next_to(ex, DOWN, buff=0.35)
        self.play(ex[0].animate.set_color(AMBER), ex[3].animate.set_color(SKY), ex[4:6].animate.set_color(LAV), FadeIn(labs), run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S3 spot the quadratic
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        story(self, [r"The quadratic equation among the following is"], "SSLC 2026 · Q3 · 1 mark  =  SSLC 2025 · Q3", y=2.4)
        opts = [("A", r"x^{-2} - 3x + 2 = 0", "power −2: not allowed"),
                ("B", r"2x + 3 = 0", "linear"),
                ("C", r"x^2 - 5x + 6 = 0", ""),
                ("D", r"2x^3 + 7x + 1 = 0", "cubic")]
        rows = VGroup()
        for k, (l, e, why) in enumerate(opts):
            r = VGroup(chip(l, LAV, 22), mt(e, size=42)).arrange(RIGHT, buff=0.35)
            r.move_to([-1.8, 1.05 - k * 0.85, 0]).align_to([-5.4, 0, 0], LEFT)
            rows.add(r)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.2), run_time=1.2)
        self.at(1)
        whys = VGroup()
        for k in (0, 1):
            w = VGroup(cross_mark(CORAL, 0.24), tx(opts[k][2], 26, CORAL)).arrange(RIGHT, buff=0.2).next_to(rows[k], RIGHT, buff=0.6)
            whys.add(w)
            self.play(FadeIn(w), rows[k].animate.set_opacity(0.45), run_time=0.6)
        self.at(2)
        w = VGroup(cross_mark(CORAL, 0.24), tx("cubic", 26, CORAL)).arrange(RIGHT, buff=0.2).next_to(rows[3], RIGHT, buff=0.6)
        self.play(FadeIn(w), rows[3].animate.set_opacity(0.45), run_time=0.6)
        box = SurroundingRectangle(rows[2], color=TEAL, buff=0.12)
        self.play(Create(box), rows[2][1].animate.set_color(TEAL), run_time=0.7)
        self.at(3)
        y5 = VGroup(exam_badge("SSLC 2025 · Q3", color=CORAL),
                    T_(r"$x^3 - 6x$ \quad $p(x) = x^2 + 7x$ \quad $3x = 9$ \quad \textbf{$x^2 + 3x + 4 = 0$}", 34)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        y5.move_to([0, -2.55, 0])
        self.play(FadeIn(y5, shift=UP * 0.2), run_time=0.8)
        a = chip("(D)", TEAL, 24).next_to(y5[1], RIGHT, buff=0.35)
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S4 rewrite into standard form
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        h = tx("Write in standard form", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        steps = VGroup(*[VGroup(chip(str(i + 1), TEAL, 22), tx(s, 28, INK)).arrange(RIGHT, buff=0.25)
                         for i, s in enumerate(["open brackets", "move every term to the left (sign flips)", "descending powers,  = 0"])])
        steps.arrange(RIGHT, buff=0.6).move_to([0, 2.1, 0])
        if steps.width > 13:
            steps.scale_to_fit_width(13)
        self.play(LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.3), run_time=1.2)
        items = [("SSLC 2022 · Q3", [r"2x^2 = x - 7", r"2x^2 - x + 7 = 0"], "(C)"),
                 ("SSLC 2021 · Q2", [r"5x^2 = 2(2x + 3) = 4x + 6", r"5x^2 - 4x - 6 = 0"], "c = −6  (D)"),
                 ("SSLC 2023 · Q12", [r"x(2 + x) = 3 \Rightarrow 2x + x^2 = 3", r"x^2 + 2x - 3 = 0"], ""),
                 ("Model Paper 3 · Q19", [r"(2x + 3)x = x^2 + 1 \Rightarrow 2x^2 + 3x - x^2 - 1 = 0", r"x^2 + 3x - 1 = 0"], "")]
        ys = [1.05, -0.05, -1.15, -2.25]
        prev = None
        for k, ((b, (e1, e2), tag), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            badge = exam_badge(b, color=CORAL if "SSLC" in b else LAV).move_to([-5.3, y, 0])
            m1 = mt(e1, size=34).next_to(badge, RIGHT, buff=0.35)
            ar = mt(r"\Rightarrow", size=34, color=MUTED).next_to(m1, RIGHT, buff=0.25)
            m2 = mt(e2, size=36, color=TEAL).next_to(ar, RIGHT, buff=0.25)
            row = VGroup(badge, m1, ar, m2)
            if tag:
                row.add(chip(tag, AMBER, 20).next_to(m2, RIGHT, buff=0.3))
            if row.width > 13.2:
                row.scale_to_fit_width(13.2)
            row.move_to([0, y, 0])
            self.play(FadeIn(badge), Write(m1), run_time=1.0)
            self.play(FadeIn(ar), Write(m2), *[FadeIn(r) for r in row[4:]], run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S5 2020 Q15 fraction
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        story(self, [r"Write $\dfrac{x + 1}{2} = \dfrac{1}{x}$ in the standard form of a quadratic equation."], "SSLC 2020 · Q15 · 1 mark", y=2.0)
        e0 = mt(r"\frac{x + 1}{2} = \frac{1}{x}", size=58).move_to([-3.5, -0.2, 0])
        self.play(Write(e0), run_time=0.9)
        self.at(1)
        arr1 = CurvedArrow(e0.get_corner(DL) + RIGHT * 0.4, e0.get_corner(UR) + LEFT * 0.4, color=AMBER, angle=-TAU / 6)
        arr2 = CurvedArrow(e0.get_corner(UL) + RIGHT * 0.4, e0.get_corner(DR) + LEFT * 0.4, color=AMBER, angle=TAU / 6)
        self.play(Create(arr1), Create(arr2), run_time=0.7)
        g = col([r"x(x + 1) = 2", r"x^2 + x = 2"], 0.6, 0.6, size=44)
        write_lines(self, g, 0.8)
        fin = boxed(mt(r"x^2 + x - 2 = 0", size=50, color=TEAL), TEAL, 0.22).next_to(g, DOWN, buff=0.4).align_to(g, LEFT)
        self.play(FadeIn(fin, scale=0.9), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S6 careful
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Simplify first", 42, INK, BOLD), exam_badge("Textbook Example 2", color=LAV)).arrange(RIGHT, buff=0.5)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        L = col([r"x(x + 1) + 8 = (x + 2)(x - 2)"], -6.3, 2.0, size=36)
        self.play(Write(L), run_time=1.0)
        self.at(1)
        L2 = col([r"x^2 + x + 8 = x^2 - 4", r"x + 12 = 0"], -6.3, 1.15, size=36, color=INK)
        self.play(Write(L2[0]), run_time=0.8)
        self.play(Write(L2[1]), run_time=0.6)
        v1 = VGroup(cross_mark(CORAL, 0.24), tx("linear: NOT quadratic", 26, CORAL)).arrange(RIGHT, buff=0.2).next_to(L2, DOWN, buff=0.35).align_to(L2, LEFT)
        self.play(FadeIn(v1), run_time=0.5)
        self.at(2)
        R = col([r"(x + 2)^3 = x^3 - 4", r"x^3 + 6x^2 + 12x + 8 = x^3 - 4"], 0.6, 2.0, size=34)
        write_lines(self, R, 0.9)
        self.at(3)
        R2 = col([r"6x^2 + 12x + 12 = 0", r"x^2 + 2x + 2 = 0"], 0.6, R.get_bottom()[1] - 0.3, size=36, color=TEAL)
        write_lines(self, R2, 0.8)
        v2 = VGroup(tick_mark(TEAL, 0.26), tx("looked cubic: IS quadratic", 26, TEAL)).arrange(RIGHT, buff=0.2).next_to(R2, DOWN, buff=0.35).align_to(R2, LEFT)
        self.play(FadeIn(v2), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S7 situations
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        story(self, [r"``The product of two consecutive positive integers is 30.'' This can be expressed",
                     r"algebraically as \; (A) $x(x+2)=30$ \; (B) $x(x-2)=30$ \; (C) $x(x-3)=30$ \; (D) $x(x+1)=30$"],
              "SSLC 2019 · Q5 · 1 mark", y=2.3, size=28)
        self.at(1)
        n = VGroup(chip("x", AMBER, 30), chip("x + 1", AMBER, 30)).arrange(RIGHT, buff=0.4).move_to([-3.8, 0.7, 0])
        self.play(FadeIn(n), run_time=0.5)
        e = mt(r"x(x + 1) = 30", size=44, color=TEAL).next_to(n, RIGHT, buff=0.8)
        a = chip("(D)", TEAL, 24).next_to(e, RIGHT, buff=0.35)
        self.play(Write(e), FadeIn(a), run_time=0.9)
        self.at(2)
        b = exam_badge("Textbook Example 1 (ii)", color=LAV).move_to([-4.5, -0.45, 0])
        s = T_(r"cost of each toy $= 55 -$ (number of toys); \; total cost $=$ Rs 750", 30, MUTED).next_to(b, RIGHT, buff=0.35)
        g = VGroup(b, s)
        if g.width > 13.2:
            g.scale_to_fit_width(13.2)
        g.move_to([0, -0.45, 0])
        self.play(FadeIn(g), run_time=0.8)
        self.at(3)
        c = col([r"x(55 - x) = 750", r"55x - x^2 = 750", r"x^2 - 55x + 750 = 0"], -2.0, -1.0, size=38)
        c[2].set_color(TEAL)
        write_lines(self, c, 0.8)
        self.finish()


# ------------------------------------------------------------------ S8 roots
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        h = tx("What is a root?", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        d = tx("a value of x that makes the equation true", 30, AMBER).next_to(h, DOWN, buff=0.3)
        self.play(FadeIn(d), run_time=0.6)
        self.at(1)
        e = mt(r"2(1)^2 - 3(1) + 1 = 2 - 3 + 1 = 0", size=40).move_to([0, 1.2, 0])
        ok = VGroup(tick_mark(TEAL, 0.26), tx("1 is a root of 2x² − 3x + 1 = 0", 26, TEAL)).arrange(RIGHT, buff=0.2).next_to(e, DOWN, buff=0.25)
        self.play(Write(e), run_time=1.0)
        self.play(FadeIn(ok), run_time=0.5)
        self.at(2)
        b = VGroup(exam_badge("SSLC 2021 · Q10 · 1 mark"), exam_badge("Model Paper 4 · Q3", color=LAV)).arrange(RIGHT, buff=0.3)
        q = T_(r"If one root of $2x^2 + ax + 6 = 0$ is 2, then the value of $a$ is \; (A) 7 \; (B) $\tfrac{7}{2}$ \; (C) $-7$ \; (D) $-\tfrac{7}{2}$", 30)
        qg = VGroup(b, q).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0, -0.55, 0])
        if qg.width > 13:
            qg.scale_to_fit_width(13)
        self.play(FadeIn(qg, shift=UP * 0.2), run_time=0.8)
        self.at(3)
        s = mt(r"2(2)^2 + 2a + 6 = 0 \;\Rightarrow\; 14 + 2a = 0 \;\Rightarrow\; a = -7", size=40, color=TEAL).move_to([0, -2.0, 0])
        self.play(Write(s), run_time=1.2)
        a = chip("(C)  a = −7", TEAL, 26).move_to([0, -2.9, 0])
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S9 practice
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"Is $(x + 1)^2 = 2(x - 3)$ quadratic?", "expand both sides", "Ex 4.1 Q1 (i)"),
                 (r"Is $(x - 2)(x + 1) = (x - 1)(x + 3)$ quadratic?", "watch the x² terms", "Ex 4.1 Q1 (iii)"),
                 (r"Product of two consecutive positive integers is 306", "x(x + 1) = 306", "Ex 4.1 Q2 (ii)"),
                 (r"Plot of area 528 m$^2$, length $=$ 2 $\times$ breadth $+ 1$", "x(2x + 1) = 528", "Ex 4.1 Q2 (i)"),
                 (r"Mother is 26 years older than Rohan; in 3 years product of ages $= 360$", "(x + 3)(x + 29)", "Ex 4.1 Q2 (iii)")]
        ys = [1.6, 0.6, -0.4, -1.4, -2.4]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 32),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER)).arrange(RIGHT, buff=0.15),
                         tx(src, 18, LAV)).arrange(RIGHT, buff=0.4)
            if row.width > 13.2:
                row.scale_to_fit_width(13.2)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=0.6)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S10 recap
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"$ax^2 + bx + c = 0$, \; $a \neq 0$", TEAL),
               (r"Standard form: open brackets, everything to the left, descending powers", AMBER),
               (r"Simplify before deciding. \; A root makes the equation true.", LAV)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 36)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, 0.6, 0])
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Solving by Factorisation", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.wait(1.2)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
