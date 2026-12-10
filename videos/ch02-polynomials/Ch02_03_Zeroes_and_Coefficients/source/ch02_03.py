from ace_style import *


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def finder(prod, summ, pair, size=34):
    """card: multiply to / add to, then the pair."""
    r1 = VGroup(tx("multiply to", 22, MUTED), mt(prod, size=size, color=LAV)).arrange(RIGHT, buff=0.25)
    r2 = VGroup(tx("add to", 22, MUTED), mt(summ, size=size, color=AMBER)).arrange(RIGHT, buff=0.25)
    rows = VGroup(r1, r2).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    ans = VGroup(chip(pair[0], TEAL, 28), chip(pair[1], TEAL, 28)).arrange(RIGHT, buff=0.2)
    body = VGroup(rows, ans).arrange(RIGHT, buff=0.5)
    return boxed(body, GRID_C, 0.25), rows, ans


GRID_C = "#2A3563"


def check_row(lhs, mid, rhs, size=40):
    m = mt(lhs, "=", mid, size=size)
    r = mt(rhs, size=size)
    t = tick_mark(TEAL, 0.32)
    return VGroup(m, r, t)


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        p = mt(r"x^2 - 7x + 10", size=72).move_to([0, 1.6, 0])
        self.play(Write(p), run_time=1.0)
        boxes = VGroup()
        for k in range(2):
            b = RoundedRectangle(corner_radius=0.15, width=1.3, height=1.1, stroke_color=LAV, stroke_width=3,
                                 fill_color=PANEL, fill_opacity=1)
            q = tx("?", 54, LAV, BOLD).move_to(b)
            boxes.add(VGroup(b, q))
        boxes.arrange(RIGHT, buff=1.4).move_to([0, -0.3, 0])
        self.play(LaggedStart(*[FadeIn(b, scale=0.7) for b in boxes], lag_ratio=0.3), run_time=0.9)
        self.at(1)
        plus = mt("+", size=60, color=AMBER).move_to(boxes)
        self.play(Write(plus), run_time=0.4)
        s = VGroup(tx("sum", 26, AMBER), tx("= ?", 30, AMBER)).arrange(RIGHT, buff=0.15).next_to(boxes, DOWN, buff=0.4).shift(LEFT * 1.6)
        pr = VGroup(tx("product", 26, LAV), tx("= ?", 30, LAV)).arrange(RIGHT, buff=0.15).next_to(boxes, DOWN, buff=0.4).shift(RIGHT * 1.6)
        self.play(FadeIn(s, shift=UP * 0.2), FadeIn(pr, shift=UP * 0.2), run_time=0.7)
        self.at(2)
        self.play(Indicate(p, color=TEAL, scale_factor=1.08), run_time=1.0)
        self.at(3)
        self.clear_stage(0.6)
        t = tx("Polynomials", 90, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Zeroes and Coefficients", 48, INK, SEMIBOLD).next_to(t, DOWN, buff=0.2)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 2  ·  Polynomials  ·  Video 3", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 splitting middle term
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("Splitting the middle term", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        p = mt(r"2x^2", r"- 8x", r"+ 6", size=60).move_to([0, 1.7, 0])
        self.play(Write(p), run_time=0.8)
        ac = mt(r"2 \times 6 = 12", size=44, color=LAV).move_to([0, 0.7, 0])
        self.play(Indicate(p[0], color=LAV), Indicate(p[2], color=LAV), FadeIn(ac), run_time=1.0)
        self.at(2)
        fb, rows, ans = finder("12", "-8", ("−6", "−2"))
        fb.move_to([0, -0.5, 0])
        self.play(FadeOut(ac), FadeIn(fb[0]), FadeIn(rows), run_time=0.6)
        self.play(LaggedStart(*[GrowFromCenter(a) for a in ans], lag_ratio=0.3), run_time=0.7)
        self.at(3)
        self.play(FadeOut(fb[0]), FadeOut(rows), FadeOut(ans), run_time=0.4)
        l1 = mt(r"= 2x^2 - 6x - 2x + 6", size=46).move_to([0.6, 0.5, 0])
        l2 = mt(r"= 2x(x - 3) - 2(x - 3)", size=46).next_to(l1, DOWN, buff=0.3).align_to(l1, LEFT)
        self.play(Write(l1), run_time=1.0)
        self.play(Write(l2), run_time=1.0)
        self.at(4)
        l3 = mt(r"= 2(x - 1)(x - 3)", size=46).next_to(l2, DOWN, buff=0.3).align_to(l1, LEFT)
        self.play(Write(l3), run_time=0.9)
        z = VGroup(tx("zeroes:", 30, MUTED), chip("1", TEAL, 30), chip("3", TEAL, 30)).arrange(RIGHT, buff=0.25)
        z.next_to(l3, DOWN, buff=0.45)
        self.play(FadeIn(z, shift=UP * 0.2), run_time=0.6)
        src = tx("Textbook §2.3, pp. 18-19", 18, MUTED).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(src), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S3 observe pattern
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        p = mt(r"2x^2 - 8x + 6", size=50, color=LAV).move_to([-3.4, 2.5, 0])
        z = VGroup(tx("zeroes", 24, MUTED), chip("1", TEAL, 26), chip("3", TEAL, 26)).arrange(RIGHT, buff=0.2)
        z.next_to(p, RIGHT, buff=0.6)
        self.play(FadeIn(p), FadeIn(z), run_time=0.6)
        self.at(1)
        s = mt(r"1 + 3 = ", r"4", r"\qquad -\dfrac{b}{a} = -\dfrac{(-8)}{2} = ", r"4", size=42).move_to([0, 1.35, 0])
        s[1].set_color(AMBER)
        s[3].set_color(AMBER)
        self.play(Write(s[:2]), run_time=0.8)
        self.play(Write(s[2:]), run_time=1.2)
        self.at(2)
        pr = mt(r"1 \times 3 = ", r"3", r"\qquad \dfrac{c}{a} = \dfrac{6}{2} = ", r"3", size=42).next_to(s, DOWN, buff=0.3)
        pr[1].set_color(LAV)
        pr[3].set_color(LAV)
        self.play(Write(pr[:2]), run_time=0.8)
        self.play(Write(pr[2:]), run_time=1.0)
        self.at(3)
        line = Line([-6, -0.65, 0], [6, -0.65, 0], stroke_color=GRID_C, stroke_width=2)
        p2 = mt(r"3x^2 + 5x - 2 = (3x - 1)(x + 2)", size=44, color=LAV).move_to([-1.2, -1.2, 0])
        z2 = VGroup(chip("1/3", TEAL, 24), chip("−2", TEAL, 24)).arrange(RIGHT, buff=0.2).next_to(p2, RIGHT, buff=0.5)
        self.play(Create(line), Write(p2), run_time=1.2)
        self.play(FadeIn(z2), run_time=0.5)
        self.at(4)
        s2 = mt(r"\tfrac{1}{3} + (-2) = -\tfrac{5}{3} = -\tfrac{b}{a}", r"\qquad", r"\tfrac{1}{3} \times (-2) = -\tfrac{2}{3} = \tfrac{c}{a}", size=40)
        s2.move_to([0, -2.4, 0])
        s2[0].set_color(AMBER)
        s2[2].set_color(LAV)
        self.play(Write(s2[0]), run_time=1.0)
        self.play(Write(s2[2]), run_time=1.0)
        t1, t2 = tick_mark(TEAL, 0.3).next_to(s2[0], DOWN, buff=0.15), tick_mark(TEAL, 0.3).next_to(s2[2], DOWN, buff=0.15)
        self.play(Create(t1), Create(t2), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S4 proof
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        h = T_(r"Zeroes $\alpha$, $\beta$ of $ax^2 + bx + c$", 44).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        self.at(1)
        l1 = mt(r"ax^2 + bx + c", "=", r"k(x - \alpha)(x - \beta)", size=46).move_to([0, 1.7, 0])
        self.play(Write(l1), run_time=1.2)
        self.at(2)
        l2 = mt(r"=", r"k", r"x^2", r"- k(\alpha + \beta)", r"x", r"+ k\alpha\beta", size=46)
        l2.next_to(l1, DOWN, buff=0.35).align_to(l1[1], LEFT)
        self.play(Write(l2), run_time=1.4)
        self.at(3)
        cmp = VGroup(mt(r"a = k", size=42, color=INK), mt(r"b = -k(\alpha + \beta)", size=42, color=AMBER),
                     mt(r"c = k\alpha\beta", size=42, color=LAV)).arrange(RIGHT, buff=0.8).move_to([0, -0.2, 0])
        self.play(Indicate(l2[1]), FadeIn(cmp[0], shift=UP * 0.2), run_time=0.7)
        self.play(Indicate(l2[3], color=AMBER), FadeIn(cmp[1], shift=UP * 0.2), run_time=0.7)
        self.play(Indicate(l2[5], color=LAV), FadeIn(cmp[2], shift=UP * 0.2), run_time=0.7)
        self.at(4)
        f1 = boxed(mt(r"\alpha + \beta = -\dfrac{b}{a}", size=54, color=AMBER), AMBER, 0.3)
        f2 = boxed(mt(r"\alpha\beta = \dfrac{c}{a}", size=54, color=LAV), LAV, 0.3)
        ff = VGroup(f1, f2).arrange(RIGHT, buff=0.8).move_to([0, -1.75, 0])
        self.play(FadeIn(f1, scale=0.9), run_time=0.7)
        self.play(FadeIn(f2, scale=0.9), run_time=0.7)
        self.at(5)
        n1 = chip("minus sign", CORAL, 20).next_to(f1, DOWN, buff=0.15)
        n2 = chip("no minus", TEAL, 20).next_to(f2, DOWN, buff=0.15)
        self.play(GrowFromCenter(n1), GrowFromCenter(n2), Circumscribe(f1, color=CORAL), run_time=1.0)
        src = tx("Textbook §2.3, pp. 19-20", 18, MUTED).to_corner(DR, buff=0.3)
        self.play(FadeIn(src), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S5 MCQs
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        h = tx("Asked directly: 1-mark MCQs", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        qc = qcard([r"If $\alpha$ and $\beta$ are the zeroes of the quadratic polynomial $p(x) = ax^2 + bx + c$, then $\alpha\beta$ is",
                    r"(A) $\dfrac{b}{a}$ \qquad (B) $\dfrac{-b}{a}$ \qquad (C) $\dfrac{-c}{a}$ \qquad (D) $\dfrac{c}{a}$"],
                   "SSLC 2024  ·  Q2  ·  MCQ", y=0.55, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(2)
        a = chip("(D)   c / a", TEAL, 32).next_to(qc, DOWN, buff=0.35)
        self.play(GrowFromCenter(a), run_time=0.5)
        self.at(3)
        r = VGroup(exam_badge("Model Paper 3 (2026-27) · Q2 · MCQ", color=LAV),
                   T_(r"$\alpha + \beta$ \;=\; ?", 38), mt(r"= -\dfrac{b}{a}", size=44, color=AMBER)).arrange(RIGHT, buff=0.4)
        r.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(r, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S6 x^2+7x+10 find zeroes
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        h = chip("THE 3-MARK QUESTION", CORAL, 26).to_edge(UP, buff=0.95)
        self.play(GrowFromCenter(h), run_time=0.5)
        self.at(1)
        self.play(FadeOut(h), run_time=0.3)
        qc = qcard([r"Find the zeroes of the quadratic polynomial $p(x) = x^2 + 7x + 10$ and",
                    r"verify the relationship between the zeroes and the coefficients."],
                   "SSLC 2025  ·  Q25  ·  3 marks", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        also = VGroup(chip("SSLC 2023 · Q25 (OR)", CORAL, 18), chip("Textbook Example 2", LAV, 18)).arrange(RIGHT, buff=0.2)
        also.next_to(qc, DOWN, buff=0.15).align_to(qc, RIGHT)
        self.play(FadeIn(also), run_time=0.5)
        self.at(2)
        s1 = VGroup(chip("1", TEAL, 22), mt(r"a = 1,\; b = 7,\; c = 10", size=42)).arrange(RIGHT, buff=0.3)
        s1.move_to([-2.8, -0.15, 0])
        self.play(FadeIn(s1, shift=RIGHT * 0.2), run_time=0.7)
        self.at(3)
        fb, rows, ans = finder("10", "7", ("5", "2"), size=32)
        fb.move_to([3.6, -0.15, 0])
        self.play(FadeIn(fb[0]), FadeIn(rows), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(x) for x in ans], lag_ratio=0.3), run_time=0.6)
        self.at(4)
        s2 = VGroup(chip("2", TEAL, 22), mt(r"x^2 + 5x + 2x + 10 = x(x + 5) + 2(x + 5) = (x + 2)(x + 5)", size=40)).arrange(RIGHT, buff=0.3)
        s2.move_to([0, -1.3, 0])
        self.play(FadeIn(s2[0]), Write(s2[1]), run_time=2.0)
        self.at(5)
        s3 = VGroup(chip("3", TEAL, 22), mt(r"x + 2 = 0 \;\text{or}\; x + 5 = 0", size=40),
                    tx("zeroes:", 28, MUTED), chip("α = −2", TEAL, 28), chip("β = −5", TEAL, 28)).arrange(RIGHT, buff=0.3)
        s3.move_to([0, -2.4, 0])
        self.play(FadeIn(s3[:2], shift=RIGHT * 0.2), run_time=0.8)
        self.play(FadeIn(s3[2]), GrowFromCenter(s3[3]), GrowFromCenter(s3[4]), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S7 verify + marking
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        top = VGroup(mt(r"x^2 + 7x + 10", size=42, color=LAV), tx("a = 1, b = 7, c = 10", 24, MUTED),
                     chip("α = −2", TEAL, 24), chip("β = −5", TEAL, 24)).arrange(RIGHT, buff=0.35).to_edge(UP, buff=0.95)
        self.add(top)
        lab1 = VGroup(chip("4", TEAL, 22), tx("Sum", 30, AMBER, SEMIBOLD)).arrange(RIGHT, buff=0.25).move_to([-5.2, 1.4, 0])
        self.play(FadeIn(lab1), run_time=0.5)
        self.at(1)
        a1 = mt(r"\alpha + \beta = -2 + (-5) = ", r"-7", size=42).next_to(lab1, RIGHT, buff=0.4)
        a1[1].set_color(AMBER)
        b1 = mt(r"-\dfrac{b}{a} = -\dfrac{7}{1} = ", r"-7", size=42).next_to(a1, RIGHT, buff=0.6)
        b1[1].set_color(AMBER)
        self.play(Write(a1), run_time=1.0)
        self.play(Write(b1), run_time=1.0)
        t1 = tick_mark(TEAL, 0.35).next_to(b1, RIGHT, buff=0.3)
        self.play(Create(t1), run_time=0.4)
        self.at(2)
        lab2 = VGroup(chip("5", TEAL, 22), tx("Product", 30, LAV, SEMIBOLD)).arrange(RIGHT, buff=0.25).move_to([-4.85, 0.0, 0])
        lab2.align_to(lab1, LEFT)
        a2 = mt(r"\alpha\beta = (-2)(-5) = ", r"10", size=42).next_to(lab2, RIGHT, buff=0.4)
        a2[1].set_color(LAV)
        b2 = mt(r"\dfrac{c}{a} = \dfrac{10}{1} = ", r"10", size=42).next_to(a2, RIGHT, buff=0.6)
        b2[1].set_color(LAV)
        self.play(FadeIn(lab2), Write(a2), run_time=1.0)
        self.play(Write(b2), run_time=0.9)
        t2 = tick_mark(TEAL, 0.35).next_to(b2, RIGHT, buff=0.3)
        self.play(Create(t2), run_time=0.4)
        v = chip("VERIFIED", TEAL, 26).next_to(t2, RIGHT, buff=0.35)
        self.play(GrowFromCenter(v), run_time=0.4)
        self.at(3)
        steps = ["split", "zeroes", "sum", "sum check", "product", "product check"]
        row = VGroup(*[VGroup(chip("½", AMBER, 22), tx(s, 20, INK)).arrange(DOWN, buff=0.12) for s in steps]).arrange(RIGHT, buff=0.45)
        tot = chip("= 3 marks", CORAL, 26)
        full = VGroup(row, tot).arrange(RIGHT, buff=0.5)
        hd = tx("Answer-key marking (Model Paper 3 key)", 22, MUTED)
        g = VGroup(hd, full).arrange(DOWN, buff=0.25).move_to([0, -2.1, 0])
        self.play(FadeIn(hd), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in row], lag_ratio=0.2), run_time=1.5)
        self.play(GrowFromCenter(tot), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S8 SSLC 2026 Q25
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the zeroes of the quadratic polynomial $p(x) = x^2 - 2x - 8$ and verify",
                    r"the relationship between the zeroes and the coefficients."],
                   "SSLC 2026  ·  Q25  ·  3 marks", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        abc = mt(r"a = 1,\; b = -2,\; c = -8", size=40).move_to([-3.3, 0.6, 0])
        self.play(Write(abc), run_time=0.8)
        fb, rows, ans = finder("-8", "-2", ("−4", "2"), size=32)
        fb.move_to([3.4, 0.6, 0])
        self.play(FadeIn(fb[0]), FadeIn(rows), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(x) for x in ans], lag_ratio=0.3), run_time=0.6)
        self.at(2)
        f = mt(r"x^2 - 4x + 2x - 8 = x(x - 4) + 2(x - 4) = (x - 4)(x + 2)", size=40).move_to([0, -0.5, 0])
        self.play(Write(f), run_time=2.0)
        self.at(3)
        z = VGroup(tx("zeroes:", 28, MUTED), chip("α = 4", TEAL, 28), chip("β = −2", TEAL, 28)).arrange(RIGHT, buff=0.3)
        z.move_to([0, -1.4, 0])
        self.play(FadeIn(z, shift=UP * 0.2), run_time=0.6)
        self.at(4)
        v1 = mt(r"\alpha + \beta = 4 + (-2) = 2 = -\dfrac{(-2)}{1}", size=38, color=AMBER)
        v2 = mt(r"\alpha\beta = 4 \times (-2) = -8 = \dfrac{-8}{1}", size=38, color=LAV)
        vv = VGroup(VGroup(v1, tick_mark(TEAL, 0.28)).arrange(RIGHT, buff=0.2),
                    VGroup(v2, tick_mark(TEAL, 0.28)).arrange(RIGHT, buff=0.2)).arrange(RIGHT, buff=0.7).move_to([0, -2.55, 0])
        self.play(Write(vv[0]), run_time=1.6)
        self.play(Write(vv[1]), run_time=1.6)
        self.at(5)
        tb = chip("= Textbook Exercise 2.2, Q1 (i)", LAV, 22).to_edge(DOWN, buff=0.25)
        self.play(GrowFromCenter(tb), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S9 MQP1 + 2018
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        b1 = exam_badge("Model Paper 1 (2026-27)  ·  Q25  ·  3 marks", color=LAV)
        q1 = T_(r"Find the zeroes of $P(x) = x^2 - 5x - 14$ and verify the relationship.", 32)
        g1 = VGroup(b1, q1).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([0, 2.3, 0])
        self.play(FadeIn(g1, shift=UP * 0.2), run_time=0.8)
        self.at(1)
        fb, rows, ans = finder("-14", "-5", ("−7", "2"), size=30)
        fb.move_to([-3.2, 0.95, 0])
        self.play(FadeIn(fb[0]), FadeIn(rows), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(x) for x in ans], lag_ratio=0.3), run_time=0.5)
        f = mt(r"(x - 7)(x + 2)", size=40).move_to([2.6, 1.25, 0])
        z = VGroup(chip("7", TEAL, 26), chip("−2", TEAL, 26)).arrange(RIGHT, buff=0.2).next_to(f, DOWN, buff=0.2)
        self.play(Write(f), run_time=0.8)
        self.play(FadeIn(z), run_time=0.4)
        self.at(2)
        v = mt(r"7 + (-2) = 5 = -\dfrac{(-5)}{1}", r"\qquad", r"7 \times (-2) = -14 = \dfrac{-14}{1}", size=36).move_to([0, -0.4, 0])
        v[0].set_color(AMBER)
        v[2].set_color(LAV)
        self.play(Write(v[0]), run_time=1.0)
        self.play(Write(v[2]), run_time=1.0)
        self.at(3)
        ln = Line([-6, -1.25, 0], [6, -1.25, 0], stroke_color=GRID_C, stroke_width=2)
        b2 = exam_badge("SSLC 2018  ·  Q23 (OR)  ·  2 marks")
        q2 = T_(r"Find the zeros of the polynomial $p(x) = x^2 - 15x + 50$.", 32)
        g2 = VGroup(b2, q2).arrange(RIGHT, buff=0.35).move_to([0, -1.85, 0])
        self.play(Create(ln), FadeIn(g2, shift=UP * 0.2), run_time=0.8)
        s = mt(r"(-10)(-5) = 50,\; -10 - 5 = -15 \;\Rightarrow\; (x - 10)(x - 5)", size=36).move_to([-1.4, -2.85, 0])
        zz = VGroup(chip("10", TEAL, 26), chip("5", TEAL, 26)).arrange(RIGHT, buff=0.2).next_to(s, RIGHT, buff=0.4)
        self.play(Write(s), run_time=1.6)
        self.play(FadeIn(zz), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S10 special shapes
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = tx("Two special shapes", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        c1 = chip("no x term", AMBER, 22).move_to([-4.6, 1.9, 0])
        e1 = mt(r"x^2 - 3 = (x - \sqrt{3})(x + \sqrt{3})", size=42).next_to(c1, RIGHT, buff=0.4)
        self.play(GrowFromCenter(c1), Write(e1), run_time=1.3)
        z1 = VGroup(chip("√3", TEAL, 24), chip("−√3", TEAL, 24), tx("Textbook Example 3", 18, LAV)).arrange(RIGHT, buff=0.2)
        z1.next_to(e1, DOWN, buff=0.2).align_to(e1, LEFT)
        self.play(FadeIn(z1), run_time=0.5)
        self.at(2)
        v1 = mt(r"\text{sum} = 0 = -\dfrac{0}{1}", r"\qquad", r"\text{product} = -3 = \dfrac{-3}{1}", size=36).next_to(z1, DOWN, buff=0.25).align_to(e1, LEFT)
        v1[0].set_color(AMBER)
        v1[2].set_color(LAV)
        self.play(Write(v1), run_time=1.6)
        self.at(3)
        ln = Line([-6, -0.75, 0], [6, -0.75, 0], stroke_color=GRID_C, stroke_width=2)
        c2 = chip("no constant", AMBER, 22).move_to([-4.6, -1.25, 0])
        e2 = mt(r"4u^2 + 8u = 4u(u + 2)", size=42).next_to(c2, RIGHT, buff=0.4)
        self.play(Create(ln), GrowFromCenter(c2), Write(e2), run_time=1.3)
        z2 = VGroup(chip("0", TEAL, 24), chip("−2", TEAL, 24), tx("Exercise 2.2, Q1 (iv)", 18, LAV)).arrange(RIGHT, buff=0.2)
        z2.next_to(e2, DOWN, buff=0.2).align_to(e2, LEFT)
        self.play(FadeIn(z2), run_time=0.5)
        self.at(4)
        v2 = mt(r"\text{sum} = -2 = -\dfrac{8}{4}", r"\qquad", r"\text{product} = 0 = \dfrac{0}{4}", size=36).next_to(z2, DOWN, buff=0.25).align_to(e2, LEFT)
        v2[0].set_color(AMBER)
        v2[2].set_color(LAV)
        self.play(Write(v2), run_time=1.6)
        self.finish()


# ------------------------------------------------------------------ S11 practice
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        sub = tx("Find the zeroes and verify the relationship with the coefficients", 24, MUTED).next_to(h, DOWN, buff=0.2)
        self.play(FadeIn(sub), run_time=0.4)
        items = [(r"$x^2 + 6x + 8$", "multiply to 8, add to 6", "Model Paper 3 · Q25"),
                 (r"$4s^2 - 4s + 1$", "multiply to 4, add to −4", "Ex 2.2 Q1 (ii)"),
                 (r"$6x^2 - 3 - 7x$", "write as 6x² − 7x − 3 first", "Ex 2.2 Q1 (iii)"),
                 (r"$3x^2 - x - 4$", "multiply to −12, add to −1", "Ex 2.2 Q1 (vi)"),
                 (r"$t^2 - 15$", "a² − b² with b = √15", "Ex 2.2 Q1 (v)")]
        ys = [1.2, 0.3, -0.6, -1.5, -2.4]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 38),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER)).arrange(RIGHT, buff=0.15),
                         tx(src, 18, LAV)).arrange(RIGHT, buff=0.45)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=1.2)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S12 recap
class S12(Base):
    sid = "s12"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Split the middle term: two numbers with product $ac$ and sum $b$.", TEAL),
               (r"$\alpha + \beta = -\dfrac{b}{a}$ \qquad $\alpha\beta = \dfrac{c}{a}$", AMBER),
               (r"Verify: work out both sides and show they are equal. Every step earns marks.", LAV)]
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
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Forming a Quadratic from Sum and Product", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.2, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
