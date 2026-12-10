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


def drow(badge, eq, calc, verdict, vcol, y, bcol=CORAL):
    b = exam_badge(badge, color=bcol)
    e = mt(eq, size=36)
    c = mt(calc, size=34, color=MUTED)
    v = chip(verdict, vcol, 22)
    r = VGroup(b, e, c, v).arrange(RIGHT, buff=0.4)
    if r.width > 13.4:
        r.scale_to_fit_width(13.4)
    return r.move_to([0, y, 0])


def show_row(self, r):
    self.play(FadeIn(r[0]), Write(r[1]), run_time=0.8)
    self.play(Write(r[2]), run_time=0.9)
    self.play(FadeIn(r[3], scale=0.8), run_time=0.4)


VERD = {"two distinct real roots": TEAL, "two equal real roots": AMBER, "no real roots": CORAL}


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        q = tx("How many roots, without solving?", 44, INK, BOLD).move_to([0, 2.6, 0])
        self.play(FadeIn(q, shift=DOWN * 0.2), run_time=0.8)
        self.at(1)
        specs = [(lambda x: x * x - 1.2, TEAL, "D > 0", "two roots"), (lambda x: x * x, AMBER, "D = 0", "one touch"),
                 (lambda x: x * x + 1.0, CORAL, "D < 0", "never meets")]
        groups = VGroup()
        for k, (f, c, d, w) in enumerate(specs):
            ax = Axes(x_range=[-2, 2, 1], y_range=[-1.5, 3, 1], x_length=3.4, y_length=2.8,
                      axis_config={"stroke_color": MUTED, "stroke_width": 2, "include_ticks": False}).move_to([(k - 1) * 4.4, 0.0, 0])
            cv = ax.plot(f, x_range=[-1.9 if k else -1.9, 1.9], color=c, stroke_width=5)
            if k == 2:
                cv = ax.plot(f, x_range=[-1.4, 1.4], color=c, stroke_width=5)
            dots = VGroup()
            if k == 0:
                dots = VGroup(*[Dot(ax.c2p(s * 1.2 ** 0.5, 0), color=INK, radius=0.09) for s in (-1, 1)])
            elif k == 1:
                dots = VGroup(Dot(ax.c2p(0, 0), color=INK, radius=0.09))
            lab = tx(w, 26, c, SEMIBOLD).next_to(ax, DOWN, buff=0.2)
            groups.add(VGroup(ax, cv, dots, lab))
        for g in groups:
            self.play(Create(g[0]), run_time=0.4)
            self.play(Create(g[1]), FadeIn(g[2]), FadeIn(g[3]), run_time=0.8)
        self.at(2)
        ds = VGroup(*[chip(s[2], s[1], 26).next_to(groups[k], DOWN, buff=0.25) for k, s in enumerate(specs)])
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.2) for d in ds], lag_ratio=0.3), run_time=1.0)
        self.at(3)
        self.clear_stage(0.6)
        t = tx("Quadratic Equations", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Discriminant and Nature of Roots", 50, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 4  ·  Video 3", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 formula and rule
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        f = mt(r"D = b^2 - 4ac", size=76, color=TEAL)
        fb = boxed(f, TEAL, 0.3).move_to([0, 2.1, 0])
        self.play(FadeIn(fb, scale=0.9), run_time=1.0)
        self.at(1)
        b1 = VGroup(exam_badge("SSLC 2015 · Q13 · 1 mark"), tx("write the discriminant", 24, MUTED)).arrange(RIGHT, buff=0.3)
        b2 = VGroup(exam_badge("SSLC 2021 · Q11 · 1 mark"), mt(r"px^2 + qx + r = 0 \;\Rightarrow\; q^2 - 4pr", size=36), chip("(A)", TEAL, 22)).arrange(RIGHT, buff=0.3)
        bb = VGroup(b1, b2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([0, 0.7, 0])
        self.play(FadeIn(b1), run_time=0.5)
        self.play(FadeIn(b2), run_time=0.9)
        rows = []
        specs = [(r"D > 0", "two distinct real roots", TEAL), (r"D = 0", "two equal real roots", AMBER), (r"D < 0", "no real roots", CORAL)]
        for k, (d, w, c) in enumerate(specs):
            self.at(k + 2)
            r = VGroup(mt(d, size=46, color=c), mt(r"\Rightarrow", size=40, color=MUTED), tx(w, 32, c, SEMIBOLD)).arrange(RIGHT, buff=0.4)
            r.move_to([-0.6, -0.65 - k * 0.85, 0]).align_to([-4.2, 0, 0], LEFT)
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.7)
            if k == 1:
                t = exam_badge("SSLC 2024 · Q15").next_to(r, RIGHT, buff=0.4)
                self.play(FadeIn(t), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S3 2x^2-4x+3
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the value of the discriminant of the quadratic equation $2x^2 - 4x + 3 = 0$."],
              "SSLC 2019 & 2023 · Q13  =  Textbook Ex 7", y=2.3)
        self.at(1)
        abc = VGroup(chip("a = 2", AMBER, 28), chip("b = −4", SKY, 28), chip("c = 3", LAV, 28)).arrange(RIGHT, buff=0.5).move_to([0, 1.0, 0])
        self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in abc], lag_ratio=0.3), run_time=1.0)
        self.at(2)
        g = col([r"D = b^2 - 4ac", r"= (-4)^2 - 4(2)(3)", r"= 16 - 24", r"= -8"], -2.0, 0.3, size=42)
        g[-1].set_color(CORAL)
        write_lines(self, g, 0.75)
        self.at(3)
        v = VGroup(mt(r"-8 < 0", size=40, color=CORAL), chip("no real roots", CORAL, 26)).arrange(RIGHT, buff=0.4).move_to([3.4, -1.3, 0])
        self.play(FadeIn(v, shift=LEFT * 0.2), run_time=0.7)
        s17 = VGroup(exam_badge("SSLC 2017 · Q24"), mt(r"x^2 - 2x + 3 = 0:\; 4 - 12 = -8", size=34, color=MUTED)).arrange(RIGHT, buff=0.3).move_to([0, -3.0, 0])
        self.play(FadeIn(s17, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S4 board 2-markers
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        h = tx("Find D, write the nature of roots  ·  2 marks", 38, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        data = [("SSLC 2020 · Q20", r"2x^2 - 5x + 3 = 0", r"25 - 24 = 1", "two distinct real roots"),
                ("SSLC 2022 · Q21", r"x^2 + 4x + 4 = 0", r"16 - 16 = 0", "two equal real roots"),
                ("SSLC 2025 · Q20 OR", r"x^2 + 4x + 5 = 0", r"16 - 20 = -4", "no real roots"),
                ("SSLC 2026 · Q21 OR", r"2x^2 + 3x - 7 = 0", r"9 - 4(2)(-7) = 9 + 56 = 65", "two distinct real roots")]
        for k, (b, e, c, v) in enumerate(data):
            self.at(k + 1)
            r = drow(b, e, c, v, VERD[v], 1.5 - k * 1.15)
            show_row(self, r)
        self.finish()


# ------------------------------------------------------------------ S5 model papers
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        h = tx("Same pattern in the model papers", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        r1 = drow("Model Paper 1 · Q20", r"3x^2 + 5x - 3 = 0", r"25 + 36 = 61", "two distinct real roots", TEAL, 1.0, LAV)
        show_row(self, r1)
        self.at(1)
        r2 = drow("Model Paper 4 · Q18", r"x^2 - 9 = 0", r"b = 0:\; 0 - 4(1)(-9) = 36", "two distinct real roots", TEAL, -0.4, LAV)
        show_row(self, r2)
        chk = mt(r"x^2 = 9 \Rightarrow x = 3,\; -3", size=38, color=MUTED).move_to([0, -1.6, 0])
        self.play(Write(chk), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S6 equal roots -> unknown
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Equal roots", 42, INK, BOLD), mt(r"\Rightarrow D = 0", size=46, color=AMBER)).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.7)
        data = [("Model Paper 1 · Q3", r"x^2 + 6x + k = 0", r"36 - 4k = 0", "k = 9  (D)"),
                ("Model Paper 3 · Q19 OR", r"kx^2 + 6x + 1 = 0", r"36 - 4k = 0", "k = 9"),
                ("Model Paper 2 · Q21", r"x^2 + bx + 9 = 0", r"b^2 - 36 = 0", "b = ±6")]
        rows = []
        for k, (b, e, c, v) in enumerate(data):
            self.at(k + 1)
            r = drow(b, e, c, v, AMBER, 1.5 - k * 1.1, LAV)
            show_row(self, r)
            rows.append(r)
        eqs = mt(r"x^2 + 6x + 9 = 0 \quad\text{and}\quad x^2 - 6x + 9 = 0", size=38, color=TEAL).move_to([0, -1.9, 0])
        self.play(Write(eqs), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S7 Ex 9
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the discriminant of $3x^2 - 2x + \tfrac{1}{3} = 0$ and hence find the nature of its roots. Find them, if they are real."],
              "Textbook Example 9", y=2.3, size=28, color=LAV)
        rule = mt(r"D = 0 \;\Rightarrow\; x = -\frac{b}{2a},\; -\frac{b}{2a}", size=42, color=AMBER).move_to([0, 0.9, 0])
        self.play(Write(rule), run_time=1.0)
        self.at(1)
        g = col([r"D = (-2)^2 - 4(3)\left(\tfrac{1}{3}\right) = 4 - 4 = 0"], -4.5, 0.0, size=40)
        write_lines(self, g, 1.0)
        v = chip("two equal real roots", AMBER, 24).next_to(g, DOWN, buff=0.3).align_to(g, LEFT)
        self.play(FadeIn(v), run_time=0.4)
        self.at(2)
        r = mt(r"x = \frac{2}{2 \times 3} = \frac{1}{3}", size=44, color=TEAL).move_to([0, -2.0, 0])
        self.play(Write(r), run_time=0.9)
        a = answer("roots:  1/3  and  1/3", y=-3.15)
        self.play(FadeIn(a), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S8 park possible?
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        story(self, [r"Is it possible to design a rectangular park of perimeter 80 m and area 400 m$^2$?",
                     r"If so, find its length and breadth."], "Textbook Exercise 4.3 · Q5", y=2.3, color=LAV)
        self.at(1)
        g = col([r"l + b = 40,\quad b = x,\; l = 40 - x", r"x(40 - x) = 400", r"x^2 - 40x + 400 = 0"], -6.0, 1.0, size=38)
        write_lines(self, g, 0.85)
        self.at(2)
        d = mt(r"D = 1600 - 1600 = 0", size=40, color=AMBER).next_to(g, DOWN, buff=0.4).align_to(g, LEFT)
        self.play(Write(d), run_time=0.9)
        ok = VGroup(tick_mark(TEAL, 0.26), tx("real roots: possible", 26, TEAL)).arrange(RIGHT, buff=0.2).next_to(d, RIGHT, buff=0.4)
        self.play(FadeIn(ok), run_time=0.5)
        sq = Square(side_length=2.2, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.12).move_to([4.6, 0.0, 0])
        l1 = tx("20 m", 24, AMBER).next_to(sq, DOWN, buff=0.15)
        l2 = tx("20 m", 24, AMBER).next_to(sq, LEFT, buff=0.15)
        self.play(Create(sq), FadeIn(l1), FadeIn(l2), run_time=0.8)
        a = answer("x = 20:  a 20 m × 20 m square park", y=-3.0)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S9 practice
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"Nature of roots: \; $2x^2 - 3x + 5 = 0$", "a = 2, b = −3, c = 5", "Ex 4.3 Q1 (i)"),
                 (r"Nature of roots: \; $2x^2 - 6x + 3 = 0$", "find them if real", "Ex 4.3 Q1 (iii)"),
                 (r"Equal roots: \; $2x^2 + kx + 3 = 0$", "k² − 24 = 0", "Ex 4.3 Q2 (i)"),
                 (r"Equal roots: \; $kx(x - 2) + 6 = 0$", "expand first; k ≠ 0", "Ex 4.3 Q2 (ii)"),
                 (r"Friends: sum of ages 20; 4 years ago product 48. Possible?", "(x − 4)(16 − x) = 48", "Ex 4.3 Q4")]
        ys = [1.6, 0.6, -0.4, -1.4, -2.4]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 34),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER)).arrange(RIGHT, buff=0.15),
                         tx(src, 18, LAV)).arrange(RIGHT, buff=0.4)
            if row.width > 13.2:
                row.scale_to_fit_width(13.2)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=0.8)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S10 recap
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"$D = b^2 - 4ac$ \; (write $a$, $b$, $c$ with signs)", TEAL),
               (r"$D > 0$ distinct, \; $D = 0$ equal, \; $D < 0$ no real roots", AMBER),
               (r"Equal roots: put $D = 0$ and solve for the unknown", LAV)]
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
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("The Quadratic Formula", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.wait(1.0)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
