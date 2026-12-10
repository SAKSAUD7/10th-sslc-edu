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




def finder(prod, s):
    rows = VGroup(T_(r"multiply to \; $" + prod + "$", 30), T_(r"add to \; $" + s + "$", 30)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    return boxed(rows, AMBER, 0.25)


def pair(p, q):
    return VGroup(chip(p, TEAL, 30), chip(q, TEAL, 30)).arrange(RIGHT, buff=0.3)


def worked(self, fx, prod, s, p, q, lines, ans, marks, fy=0.55, lx=-1.0, ly=1.0, size=40):
    """marks: at-indices for (pair, lines, answer). Finder shown immediately."""
    f = finder(prod, s).move_to([-4.6, fy, 0])
    self.play(FadeIn(f, shift=RIGHT * 0.2), run_time=0.7)
    if marks[0] is not None:
        self.at(marks[0])
    pr = pair(p, q).next_to(f, DOWN, buff=0.35)
    self.play(FadeIn(pr, scale=0.8), run_time=0.6)
    if marks[1] is not None:
        self.at(marks[1])
    g = col(lines, lx, ly, size=size)
    g[-1].set_color(TEAL)
    write_lines(self, g, 0.85)
    if marks[2] is not None:
        self.at(marks[2])
    a = answer(ans)
    self.play(FadeIn(a, shift=UP * 0.2), run_time=0.7)
    return VGroup(f, pr, g, a)


# ------------------------------------------------------------------ S1 zero product
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        rule = mt(r"A \times B = 0", r"\;\Rightarrow\;", r"A = 0 \;\text{ or }\; B = 0", size=56).move_to([0, 2.0, 0])
        rule[0].set_color(AMBER)
        rule[2].set_color(TEAL)
        self.play(Write(rule), run_time=1.4)
        self.at(1)
        e = mt(r"(x - 3)", r"(x + 2)", r"= 0", size=54).move_to([0, 0.7, 0])
        e[0].set_color(AMBER)
        e[1].set_color(SKY)
        self.play(Write(e), run_time=0.9)
        r1 = mt(r"x - 3 = 0 \Rightarrow x = 3", size=40, color=AMBER).move_to([-3.0, -0.5, 0])
        r2 = mt(r"x + 2 = 0 \Rightarrow x = -2", size=40, color=SKY).move_to([3.0, -0.5, 0])
        self.play(TransformFromCopy(e[0], r1), run_time=0.8)
        self.play(TransformFromCopy(e[1], r2), run_time=0.8)
        self.at(2)
        b = VGroup(exam_badge("SSLC 2021 · Q14 · 1 mark"), chip("(B)  3, −2", TEAL, 26)).arrange(RIGHT, buff=0.4).move_to([0, -1.5, 0])
        self.play(FadeIn(b), run_time=0.6)
        self.at(3)
        rows = VGroup(
            VGroup(exam_badge("SSLC 2025 · Q15"), mt(r"x(x + 2) = 0", size=36), chip("0,  −2", TEAL, 24)).arrange(RIGHT, buff=0.35),
            VGroup(exam_badge("Model Paper 3 · Q10", color=LAV), mt(r"(x - 1)(x + 3) = 0", size=36), chip("1,  −3", TEAL, 24)).arrange(RIGHT, buff=0.35))
        rows.arrange(RIGHT, buff=0.8).move_to([0, -2.6, 0])
        if rows.width > 13.2:
            rows.scale_to_fit_width(13.2)
        self.play(FadeIn(rows[0], shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(rows[1], shift=UP * 0.2), run_time=0.6)
        self.at(4)
        self.clear_stage(0.6)
        t = tx("Quadratic Equations", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Solving by Factorisation", 52, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 4  ·  Video 2", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 recipe
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("Splitting the middle term", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        f = mt("a", "x^2", "+", "b", "x", "+", "c", "=", "0", size=64).move_to([0, 1.7, 0])
        f[0].set_color(AMBER); f[3].set_color(SKY); f[6].set_color(AMBER)
        self.play(Write(f), run_time=0.9)
        fd = VGroup(chip("two numbers", TEAL, 26), tx("multiply to  a × c", 32, AMBER, SEMIBOLD), tx("add to  b", 32, SKY, SEMIBOLD)).arrange(RIGHT, buff=0.5)
        fd.move_to([0, 0.5, 0])
        self.play(FadeIn(fd, shift=UP * 0.2), run_time=0.8)
        self.at(1)
        steps = VGroup(*[VGroup(chip(str(i + 2), TEAL, 22), tx(s, 30, INK)).arrange(RIGHT, buff=0.3)
                         for i, s in enumerate(["split bx into two terms", "group in pairs, take the common factor"])])
        steps.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -0.85, 0])
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in steps], lag_ratio=0.4), run_time=1.2)
        self.at(2)
        s4 = VGroup(chip("4", TEAL, 22), tx("each factor = 0  →  one root each", 30, INK)).arrange(RIGHT, buff=0.3)
        s4.next_to(steps, DOWN, buff=0.35).align_to(steps, LEFT)
        self.play(FadeIn(s4, shift=RIGHT * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S3 2026 Q21
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the roots of the quadratic equation $x^2 + 4x - 60 = 0$ by factorisation method."], "SSLC 2026 · Q21 · 2 marks", y=2.3)
        self.at(1)
        worked(self, None, "-60", "4", "10", "−6",
               [r"x^2 + 10x - 6x - 60 = 0", r"x(x + 10) - 6(x + 10) = 0", r"(x + 10)(x - 6) = 0", r"x = -10 \quad\text{or}\quad x = 6"],
               "roots:  6  and  −10", [None, 2, 3])
        self.finish()


# ------------------------------------------------------------------ S4 2025 Q20
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the roots of the quadratic equation $x^2 + 8x + 12 = 0$."], "SSLC 2025 · Q20 · 2 marks", y=2.3)
        self.at(1)
        worked(self, None, "12", "8", "6", "2",
               [r"x^2 + 6x + 2x + 12 = 0", r"x(x + 6) + 2(x + 6) = 0", r"(x + 6)(x + 2) = 0", r"x = -6 \quad\text{or}\quad x = -2"],
               "roots:  −2  and  −6", [None, 2, 2])
        self.finish()


# ------------------------------------------------------------------ S5 Ex 3 and MQP1
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        h = VGroup(exam_badge("Textbook Example 3", color=LAV), mt(r"2x^2 - 5x + 3 = 0", size=46)).arrange(RIGHT, buff=0.5)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.7)
        self.at(1)
        f = finder(r"2 \times 3 = 6", "-5").move_to([-4.6, 1.3, 0])
        self.play(FadeIn(f), run_time=0.6)
        pr = pair("−2", "−3").next_to(f, DOWN, buff=0.3)
        self.play(FadeIn(pr, scale=0.8), run_time=0.6)
        self.at(2)
        g = col([r"2x^2 - 2x - 3x + 3 = 0", r"2x(x - 1) - 3(x - 1) = 0", r"(2x - 3)(x - 1) = 0"], -1.0, 2.0, size=38)
        write_lines(self, g, 0.85)
        self.at(3)
        r = mt(r"x = \tfrac{3}{2} \quad\text{or}\quad x = 1", size=40, color=TEAL).next_to(g, DOWN, buff=0.3).align_to(g, LEFT)
        self.play(Write(r), run_time=0.8)
        note = chip("by formula: SSLC 2019 · 2023", CORAL, 20).next_to(r, RIGHT, buff=0.4)
        self.play(FadeIn(note), run_time=0.5)
        self.at(4)
        b = VGroup(exam_badge("Model Paper 1 · Q20 (OR)", color=LAV), mt(r"3x^2 - 5x + 2 = 0", size=38),
                   pair("−3", "−2").scale(0.8)).arrange(RIGHT, buff=0.4).move_to([0, -1.7, 0])
        self.play(FadeIn(b, shift=UP * 0.2), run_time=0.7)
        s = mt(r"3x(x - 1) - 2(x - 1) = (3x - 2)(x - 1) = 0", size=36).move_to([0, -2.5, 0])
        self.play(Write(s), run_time=1.0)
        a = chip("roots:  2/3  and  1", TEAL, 26).move_to([0, -3.25, 0])
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S6 Ex 4
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the roots of the quadratic equation $6x^2 - x - 2 = 0$."], "Textbook Example 4", y=2.3, color=LAV)
        self.at(1)
        worked(self, None, r"6 \times (-2) = -12", "-1", "3", "−4",
               [r"6x^2 + 3x - 4x - 2 = 0", r"3x(2x + 1) - 2(2x + 1) = 0", r"(3x - 2)(2x + 1) = 0", r"x = \tfrac{2}{3} \quad\text{or}\quad x = -\tfrac{1}{2}"],
               "roots:  2/3  and  −1/2", [None, 2, 3], lx=-0.6)
        self.finish()


# ------------------------------------------------------------------ S7 prayer hall
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        h = VGroup(exam_badge("Textbook Example 6", color=LAV), mt(r"2x^2 + x - 300 = 0", size=46)).arrange(RIGHT, buff=0.5)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.7)
        hall = Rectangle(width=2.5, height=1.2, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.12).move_to([4.8, -1.9, 0])
        self.play(Create(hall), run_time=0.6)
        self.at(1)
        f = finder(r"2 \times (-300) = -600", "1").move_to([-4.3, 1.3, 0])
        self.play(FadeIn(f), run_time=0.6)
        pr = pair("25", "−24").next_to(f, DOWN, buff=0.3)
        self.play(FadeIn(pr, scale=0.8), run_time=0.6)
        self.at(2)
        g = col([r"2x^2 - 24x + 25x - 300 = 0", r"2x(x - 12) + 25(x - 12) = 0", r"(x - 12)(2x + 25) = 0"], -0.9, 2.0, size=38)
        write_lines(self, g, 0.85)
        self.at(3)
        r = mt(r"x = 12 \quad\text{or}\quad x = -12.5", size=40).next_to(g, DOWN, buff=0.3).align_to(g, LEFT)
        self.play(Write(r), run_time=0.8)
        rej = VGroup(cross_mark(CORAL, 0.22), tx("breadth can't be negative", 24, CORAL)).arrange(RIGHT, buff=0.2).next_to(r, DOWN, buff=0.25).align_to(r, LEFT)
        self.play(FadeIn(rej), run_time=0.5)
        bl = tx("12 m", 26, AMBER).next_to(hall, LEFT, buff=0.15)
        ll = tx("25 m", 26, SKY).next_to(hall, DOWN, buff=0.15)
        self.play(FadeIn(bl), FadeIn(ll), run_time=0.5)
        a = answer("breadth 12 m,  length 25 m", y=-3.1)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S8 repeated root
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        story(self, [r"Find the roots by factorisation: \; $100x^2 - 20x + 1 = 0$"], "Textbook Exercise 4.2 · Q1 (v)", y=2.3, color=LAV)
        self.at(1)
        worked(self, None, "100", "-20", "−10", "−10",
               [r"100x^2 - 10x - 10x + 1 = 0", r"10x(10x - 1) - 1(10x - 1) = 0", r"(10x - 1)(10x - 1) = (10x - 1)^2 = 0"],
               "roots:  1/10  and  1/10  (equal)", [None, None, 2], lx=-1.3, size=38)
        self.finish()


# ------------------------------------------------------------------ S9 practice
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"$x^2 - 3x - 10 = 0$", "multiply to −10, add to −3", "Ex 4.2 Q1 (i)"),
                 (r"$2x^2 + x - 6 = 0$", "a × c = −12", "Ex 4.2 Q1 (ii)"),
                 (r"two numbers: sum 27, product 182", "x(27 − x) = 182", "Ex 4.2 Q3"),
                 (r"consecutive positive integers: sum of squares 365", "x² + (x + 1)² = 365", "Ex 4.2 Q4"),
                 (r"$2x^2 - x + \tfrac{1}{8} = 0$", "multiply by 8 first", "Ex 4.2 Q1 (iv)")]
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
        pts = [(r"Product $= 0$ $\Rightarrow$ one factor $= 0$", TEAL),
               (r"Split the middle term: multiply to $ac$, add to $b$", AMBER),
               (r"Group, factor, each factor $= 0$. \; Reject roots that make no sense.", LAV)]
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
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Discriminant and Nature of Roots", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.wait(1.0)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
