from ace_style import *


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def eqrow(lhs, rhs, size=42, color=INK, tag=None):
    m = mt(lhs, "=", rhs, size=size, color=color)
    if tag:
        t = mt(tag, size=size - 12, color=MUTED)
        return VGroup(m, t)
    return VGroup(m)


def place(row, eqx, y):
    eq = row[0][1]
    row.shift(np.array([eqx - eq.get_center()[0], y - eq.get_center()[1], 0]))
    if len(row) > 1:
        row[1].next_to(row[0], RIGHT, buff=0.4)
    return row


def story(self, lines, badge, y=2.2, size=30, color=LAV):
    qc = qcard(lines, badge, y=y, size=size, bcolor=color)
    if qc.width > 11.4:
        qc.scale_to_fit_width(11.4)
    qc.shift(UP * (y - qc[1].get_center()[1]))
    self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
    return qc


def let_line(s, y=0.85, size=32):
    return T_(s, size, AMBER).move_to([0, y, 0])


def steps_col(lines, x, y, size=38, color=TEAL, buff=0.32):
    g = VGroup(*[mt(l, size=size, color=color) for l in lines]).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    g.move_to([0, 0, 0]).align_to([x, 0, 0], LEFT).align_to([0, y, 0], UP)
    return g


def answer(s, y=-3.05, color=TEAL, size=28, extra=None):
    items = [chip(s, color, size)]
    if extra is not None:
        items = [extra, tick_mark(TEAL, 0.26)] + items
    return VGroup(*items).arrange(RIGHT, buff=0.35).move_to([0, y, 0])


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        notes = VGroup()
        for k in range(10):
            c = TEAL if k % 2 == 0 else LAV
            r = RoundedRectangle(width=2.4, height=1.1, corner_radius=0.12, fill_color=c, fill_opacity=0.9,
                                 stroke_color=INK, stroke_width=1.5)
            lbl = tx("₹50" if k % 2 == 0 else "₹100", 28, BG, BOLD).move_to(r)
            notes.add(VGroup(r, lbl))
        for k, n in enumerate(notes):
            n.rotate((k - 4.5) * 0.08).shift(RIGHT * k * 0.28 + DOWN * abs(k - 4.5) * 0.04)
        notes.move_to([-3.0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.3) for n in notes], lag_ratio=0.12), run_time=1.6)
        info = VGroup(chip("25 notes", AMBER, 30), chip("₹ 2000", AMBER, 30)).arrange(DOWN, buff=0.3)
        q = tx("How many of each?", 38, INK, BOLD)
        right = VGroup(info, q).arrange(DOWN, buff=0.5).move_to([3.4, 0.6, 0])
        self.play(FadeIn(info, shift=LEFT * 0.2), run_time=0.7)
        self.play(Write(q), run_time=0.8)
        self.at(1)
        e = VGroup(mt(r"x + y = 25", size=42, color=TEAL), mt(r"50x + 100y = 2000", size=42, color=TEAL)).arrange(DOWN, buff=0.25)
        e.move_to([0, -2.4, 0])
        self.play(Write(e), run_time=1.4)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Pair of Linear Equations", 68, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Word Problems", 52, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 3  ·  Video 5", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 recipe
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("Story  →  two equations", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        steps = [("Name the two unknowns", "let x = …,  let y = …"),
                 ("One sentence  →  one equation", ""),
                 ("Solve the pair", "elimination or substitution"),
                 ("Check in the story, answer in words", "")]
        rows = VGroup()
        for k, (a, b) in enumerate(steps):
            r = VGroup(chip(str(k + 1), TEAL, 26), tx(a, 32, INK, SEMIBOLD))
            if b:
                r.add(tx(b, 24, MUTED))
            rows.add(r.arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.6, 0])
        for k in range(4):
            self.at(k + 1)
            self.play(FadeIn(rows[k], shift=RIGHT * 0.2), run_time=0.6)
        self.at(5)
        n1 = tx("Board papers 2019–2026: this chapter asked as plain equations", 24, MUTED)
        n2 = tx("Question Bank 2026-27: 1-mark “form the equation” · 3-mark word problems", 24, AMBER)
        nb = boxed(VGroup(n1, n2).arrange(DOWN, buff=0.18), AMBER, 0.3).move_to([0, -2.3, 0])
        self.play(FadeIn(nb, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S3 dictionary + Noori
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        h = tx("Translate the words", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        pairs = [("is  /  will be", "="), ("more than", "+"), ("less than", "−"),
                 ("twice  /  thrice", "2 ×   /   3 ×"), ("5 years ago", "every age − 5")]
        rows = VGroup()
        for a, b in pairs:
            ra = tx(a, 32, INK, SEMIBOLD)
            ar = Arrow(LEFT * 0.5, RIGHT * 0.5, color=MUTED, stroke_width=4, buff=0, max_tip_length_to_length_ratio=0.3)
            rb = chip(b, TEAL, 28)
            rows.add(VGroup(ra, ar, rb))
        for r in rows:
            r[0].move_to([-1.6, 0, 0], aligned_edge=RIGHT)
            r[1].move_to([-0.6, 0, 0])
            r[2].move_to([0.2, 0, 0], aligned_edge=LEFT)
        for i, r in enumerate(rows):
            r.shift(UP * (1.7 - i * 0.85))
        self.at(1)
        self.play(LaggedStart(*[FadeIn(rows[i], shift=RIGHT * 0.2) for i in range(3)], lag_ratio=0.5), run_time=1.6)
        self.at(2)
        self.play(LaggedStart(*[FadeIn(rows[i], shift=RIGHT * 0.2) for i in range(3, 5)], lag_ratio=0.5), run_time=1.2)
        self.at(3)
        self.clear_stage(0.5)
        story(self, [r"``Five years ago Noori's age ($x$) was thrice the age of Sonu ($y$).''",
                     r"Write the standard form of the linear equation in two variables."],
              "Question Bank 2026-27  ·  Q30  ·  1 mark", y=2.15, color=CORAL)
        self.at(4)
        st = steps_col([r"x - 5 = 3(y - 5)", r"x - 5 = 3y - 15"], -2.6, 0.7, size=46, color=INK)
        self.play(Write(st[0]), run_time=1.0)
        self.play(Write(st[1]), run_time=0.9)
        fin = mt(r"x - 3y + 10 = 0", size=52, color=TEAL)
        fb = boxed(fin, TEAL, 0.25).next_to(st, DOWN, buff=0.5).align_to(st, LEFT).shift(LEFT * 0.25)
        self.play(FadeIn(fb, scale=0.9), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S4 Meena notes
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        story(self, [r"Meena went to a bank to withdraw Rs 2000, in Rs 50 and Rs 100 notes only.",
                     r"She got 25 notes in all. How many notes of Rs 50 and Rs 100 did she receive?"],
              "Textbook Exercise 3.3  ·  Q2 (iv)")
        L = let_line(r"Let $x$ = number of Rs 50 notes, \quad $y$ = number of Rs 100 notes")
        self.play(FadeIn(L), run_time=0.7)
        self.at(1)
        r1 = place(eqrow(r"x + y", "25", tag=r"\cdots(1)"), -3.4, -0.1)
        self.play(Write(r1), run_time=0.9)
        self.at(2)
        r2a = place(eqrow(r"50x + 100y", "2000"), -3.4, -0.95)
        self.play(Write(r2a), run_time=1.0)
        d = chip("÷ 50", AMBER, 22).next_to(r2a, RIGHT, buff=0.4)
        self.play(FadeIn(d), run_time=0.4)
        r2 = place(eqrow(r"x + 2y", "40", tag=r"\cdots(2)"), -3.4, -0.95)
        self.play(FadeOut(d), ReplacementTransform(r2a, r2), run_time=0.9)
        self.at(3)
        s = steps_col([r"(2) - (1):\; y = 15", r"x = 25 - 15 = 10"], 1.4, -0.0, size=42)
        self.play(Write(s[0]), run_time=0.9)
        self.play(Write(s[1]), run_time=0.9)
        self.at(4)
        ck = T_(r"$10 \times 50 + 15 \times 100 = 2000$", 34, MUTED)
        a = answer("10 notes of ₹50,  15 notes of ₹100", extra=ck)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S5 Aftab ages
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        story(self, [r"Aftab tells his daughter, ``Seven years ago, I was seven times as old as you were then.",
                     r"Also, three years from now, I shall be three times as old as you will be.''",
                     r"Represent this algebraically and solve by substitution."],
              "Textbook Example 5", y=2.1, size=29)
        self.at(1)
        L = let_line(r"Aftab $= s$, \quad daughter $= t$", y=0.75, size=32)
        self.play(FadeIn(L), run_time=0.5)
        xs = [-5.0, -3.3, -1.6]
        line = Line([-5.8, 0.0, 0], [-0.9, 0.0, 0], stroke_color=MUTED, stroke_width=3)
        ticks = VGroup(*[Line([x, -0.12, 0], [x, 0.12, 0], stroke_color=MUTED, stroke_width=3) for x in xs])
        labs = VGroup(*[tx(s, 20, MUTED).move_to([x, 0.32, 0]) for s, x in zip(["7 years ago", "now", "in 3 years"], xs)])
        A = VGroup(*[mt(s, size=34, color=AMBER).move_to([x, -0.55, 0]) for s, x in zip(["s-7", "s", "s+3"], xs)])
        D = VGroup(*[mt(s, size=34, color=SKY).move_to([x, -1.15, 0]) for s, x in zip(["t-7", "t", "t+3"], xs)])
        tl = VGroup(line, ticks, labs, A, D)
        self.play(Create(line), FadeIn(ticks), FadeIn(labs), run_time=0.8)
        self.play(FadeIn(A[1]), FadeIn(D[1]), run_time=0.4)
        self.play(FadeIn(A[0], shift=LEFT * 0.2), FadeIn(D[0], shift=LEFT * 0.2), run_time=0.6)
        e1 = place(eqrow(r"s - 7", r"7(t - 7)", size=38), 2.6, 0.0)
        self.play(Write(e1), run_time=1.0)
        e1b = place(eqrow(r"s - 7t + 42", "0", size=38, tag=r"\cdots(1)"), 2.6, 0.0)
        self.play(ReplacementTransform(e1, e1b), run_time=0.9)
        self.at(2)
        self.play(FadeIn(A[2], shift=RIGHT * 0.2), FadeIn(D[2], shift=RIGHT * 0.2), run_time=0.6)
        e2 = place(eqrow(r"s + 3", r"3(t + 3)", size=38), 2.6, -0.8)
        self.play(Write(e2), run_time=1.0)
        e2b = place(eqrow(r"s - 3t", "6", size=38, tag=r"\cdots(2)"), 2.6, -0.8)
        self.play(ReplacementTransform(e2, e2b), run_time=0.9)
        self.at(3)
        self.play(FadeOut(tl), run_time=0.5)
        s = steps_col([r"\text{from (2): } s = 3t + 6",
                       r"(3t + 6) - 7t + 42 = 0",
                       r"4t = 48 \;\Rightarrow\; t = 12"], -6.0, 0.2, size=36)
        for m in s:
            self.play(Write(m), run_time=0.9)
        self.at(4)
        s4 = mt(r"s = 3(12) + 6 = 42", size=36, color=TEAL).next_to(s, DOWN, buff=0.32).align_to(s, LEFT)
        self.play(Write(s4), run_time=0.9)
        ck = T_(r"7 years ago: $35 = 7 \times 5$", 32, MUTED)
        a = answer("Aftab 42 years,  daughter 12 years", extra=ck)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S6 Nuri Sonu
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        story(self, [r"Five years ago, Nuri was thrice as old as Sonu. Ten years later,",
                     r"Nuri will be twice as old as Sonu. How old are Nuri and Sonu?"],
              "Textbook Exercise 3.3  ·  Q2 (ii)")
        self.at(1)
        L = let_line(r"Nuri $= x$, \quad Sonu $= y$")
        self.play(FadeIn(L), run_time=0.5)
        a1 = place(eqrow(r"x - 5", r"3(y - 5)", size=40), -3.6, -0.1)
        b1 = place(eqrow(r"x - 3y", r"-10", size=40, tag=r"\cdots(1)"), 2.4, -0.1)
        a2 = place(eqrow(r"x + 10", r"2(y + 10)", size=40), -3.6, -0.95)
        b2 = place(eqrow(r"x - 2y", r"10", size=40, tag=r"\cdots(2)"), 2.4, -0.95)
        ar1 = Arrow([-1.2, -0.1, 0], [0.3, -0.1, 0], color=MUTED, stroke_width=4, buff=0)
        ar2 = Arrow([-1.2, -0.95, 0], [0.3, -0.95, 0], color=MUTED, stroke_width=4, buff=0)
        self.play(Write(a1), run_time=0.9)
        self.play(GrowArrow(ar1), Write(b1), run_time=0.9)
        self.play(Write(a2), run_time=0.9)
        self.play(GrowArrow(ar2), Write(b2), run_time=0.9)
        self.at(2)
        s = mt(r"(2) - (1):\; y = 20 \;\Rightarrow\; x = 10 + 40 = 50", size=40, color=TEAL).move_to([0, -2.0, 0])
        self.play(Write(s), run_time=1.2)
        a = answer("Nuri 50 years,  Sonu 20 years")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S7 digits
def dbox(a, b, ca=AMBER, cb=SKY):
    s = VGroup()
    for v, c in ((a, ca), (b, cb)):
        sq = RoundedRectangle(width=0.85, height=0.95, corner_radius=0.1, stroke_color=c, stroke_width=3, fill_color=PANEL, fill_opacity=1)
        s.add(VGroup(sq, mt(v, size=44, color=c).move_to(sq)))
    return s.arrange(RIGHT, buff=0.08)


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        story(self, [r"The sum of a two-digit number and the number obtained by reversing the digits",
                     r"is 66. If the digits of the number differ by 2, find the number.",
                     r"How many such numbers are there?"],
              "Textbook Example 10", y=2.1, size=29)
        self.at(1)
        n1 = dbox("x", "y")
        e1 = mt(r"= 10x + y", size=42, color=INK)
        g1 = VGroup(n1, e1).arrange(RIGHT, buff=0.3).move_to([-3.4, 0.45, 0])
        self.play(FadeIn(n1, scale=0.9), run_time=0.6)
        self.play(Write(e1), run_time=0.8)
        ex = T_(r"e.g. \; $56 = 10(5) + 6$", 30, MUTED).next_to(g1, DOWN, buff=0.2)
        self.play(FadeIn(ex), run_time=0.5)
        n2 = dbox("y", "x", SKY, AMBER)
        e2 = mt(r"= 10y + x", size=42, color=INK)
        g2 = VGroup(n2, e2).arrange(RIGHT, buff=0.3).next_to(ex, DOWN, buff=0.3).align_to(g1, LEFT)
        rl = tx("reversed", 22, MUTED).next_to(n2, LEFT, buff=0.2)
        self.play(FadeIn(n2, scale=0.9), FadeIn(rl), Write(e2), run_time=1.0)
        self.at(2)
        s = steps_col([r"(10x + y) + (10y + x) = 66", r"11x + 11y = 66", r"x + y = 6 \quad \cdots(1)"], 0.6, 0.75, size=38)
        for m in s:
            self.play(Write(m), run_time=0.8)
        self.at(3)
        b1 = VGroup(mt(r"x - y = 2", size=36, color=AMBER),
                    mt(r"\Rightarrow x = 4,\ y = 2", size=36, color=TEAL), chip("42", TEAL, 30)).arrange(RIGHT, buff=0.3)
        b2 = VGroup(mt(r"y - x = 2", size=36, color=AMBER),
                    mt(r"\Rightarrow x = 2,\ y = 4", size=36, color=TEAL), chip("24", TEAL, 30)).arrange(RIGHT, buff=0.3)
        b1.move_to([-3.4, -2.2, 0])
        b2.move_to([3.4, -2.2, 0])
        self.play(FadeIn(b1, shift=UP * 0.2), run_time=0.9)
        self.play(FadeIn(b2, shift=UP * 0.2), run_time=0.9)
        self.at(4)
        a = answer("two numbers:  42  and  24", y=-3.15)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S8 fraction
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        story(self, [r"If we add 1 to the numerator and subtract 1 from the denominator, a fraction",
                     r"reduces to 1. It becomes $\tfrac{1}{2}$ if we only add 1 to the denominator. What is the fraction?"],
              "Textbook Exercise 3.3  ·  Q2 (i)", size=28)
        self.at(1)
        L = let_line(r"Let the fraction be $\dfrac{x}{y}$", y=0.75)
        self.play(FadeIn(L), run_time=0.5)
        a1 = mt(r"\frac{x + 1}{y - 1} = 1", size=42).move_to([-4.2, -0.35, 0])
        b1 = mt(r"x - y = -2 \quad \cdots(1)", size=40, color=TEAL).move_to([-4.2, -1.35, 0])
        self.play(Write(a1), run_time=0.9)
        self.play(Write(b1), run_time=0.9)
        self.at(2)
        a2 = mt(r"\frac{x}{y + 1} = \frac{1}{2}", size=42).move_to([0, -0.35, 0])
        b2 = mt(r"2x - y = 1 \quad \cdots(2)", size=40, color=TEAL).move_to([0, -1.35, 0])
        self.play(Write(a2), run_time=0.9)
        self.play(Write(b2), run_time=0.9)
        self.at(3)
        s = steps_col([r"(2) - (1):\; x = 3", r"y = 3 + 2 = 5"], 2.9, -0.1, size=40)
        self.play(Write(s[0]), run_time=0.8)
        self.play(Write(s[1]), run_time=0.8)
        ck = T_(r"$\tfrac{4}{4} = 1$, \; $\tfrac{3}{6} = \tfrac{1}{2}$", 34, MUTED)
        a = answer("fraction = 3/5", extra=ck)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S9 incomes
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        qc = story(self, [r"The ratio of incomes of two persons is 9 : 7 and the ratio of their expenditures",
                     r"is 4 : 3. If each of them manages to save Rs 2000 per month,",
                     r"find their monthly incomes."],
              "Textbook Example 8", y=2.1, size=29)
        qb = chip("also Question Bank 2026-27 · Q60 · 3 marks", CORAL, 18).move_to([-3.9, -2.3, 0])
        self.play(FadeIn(qb), run_time=0.4)
        self.at(1)
        L = let_line(r"Incomes $9x$ and $7x$, \quad expenditures $4y$ and $3y$", y=0.75)
        self.play(FadeIn(L), run_time=0.7)
        self.at(2)
        rule = chip("income − expenditure = saving", AMBER, 22).move_to([-3.6, 0.0, 0])
        self.play(FadeIn(rule), run_time=0.5)
        r1 = place(eqrow(r"9x - 4y", "2000", size=40, tag=r"\cdots(1)"), -3.9, -0.8)
        r2 = place(eqrow(r"7x - 3y", "2000", size=40, tag=r"\cdots(2)"), -3.9, -1.6)
        self.play(Write(r1), run_time=0.9)
        self.play(Write(r2), run_time=0.9)
        self.at(3)
        s = steps_col([r"(1)\times 3:\; 27x - 12y = 6000",
                       r"(2)\times 4:\; 28x - 12y = 8000",
                       r"\text{subtract: } x = 2000"], 0.9, 0.2, size=36)
        for m in s:
            self.play(Write(m), run_time=0.9)
        self.at(4)
        ck = T_(r"$9(2000) = 18000$, \; $7(2000) = 14000$", 32, MUTED)
        a = answer("incomes: ₹18,000 and ₹14,000", extra=ck, y=-2.9)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S10 taxi
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        story(self, [r"Taxi charges are a fixed charge plus a charge per km. For 10 km the charge is Rs 105,",
                     r"and for 15 km it is Rs 155. Find the fixed charge and the charge per km.",
                     r"How much does a person pay for 25 km?"],
              "Textbook Exercise 3.2  ·  Q3 (iv)", y=2.1, size=28)
        self.at(1)
        L = let_line(r"Fixed charge $= x$, \quad charge per km $= y$", y=0.75)
        self.play(FadeIn(L), run_time=0.5)
        r1 = place(eqrow(r"x + 10y", "105", size=42, tag=r"\cdots(1)"), -3.6, -0.15)
        r2 = place(eqrow(r"x + 15y", "155", size=42, tag=r"\cdots(2)"), -3.6, -1.0)
        self.play(Write(r1), run_time=0.9)
        self.play(Write(r2), run_time=0.9)
        self.at(2)
        s = steps_col([r"(2) - (1):\; 5y = 50", r"y = 10, \quad x = 5"], 1.6, 0.1, size=40)
        self.play(Write(s[0]), run_time=0.8)
        self.play(Write(s[1]), run_time=0.8)
        self.at(3)
        road = Line([-5.5, -2.15, 0], [5.5, -2.15, 0], stroke_color=MUTED, stroke_width=3)
        ticks = VGroup(*[Line([-5.5 + k * 0.44, -2.25, 0], [-5.5 + k * 0.44, -2.05, 0], stroke_color=MUTED, stroke_width=2) for k in range(26)])
        car = RoundedRectangle(width=0.7, height=0.35, corner_radius=0.08, fill_color=AMBER, fill_opacity=1, stroke_width=0).move_to([-5.5, -1.85, 0])
        self.play(Create(road), FadeIn(ticks), FadeIn(car), run_time=0.6)
        self.play(car.animate.move_to([5.5, -1.85, 0]), run_time=1.6, rate_func=smooth)
        a = answer("25 km:  5 + 25 × 10 = ₹255", y=-3.0)
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S11 practice
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [("10 students took a quiz; there are 4 more girls than boys. How many of each?",
                  "x + y = 10,  y − x = 4", "Ex 3.1 Q1 (i)"),
                 ("7 bats + 6 balls cost ₹3800;  3 bats + 5 balls cost ₹1750. Cost of each?",
                  "eliminate one variable", "Ex 3.2 Q3 (iii)"),
                 ("In 5 years Jacob will be 3 × his son's age; 5 years ago he was 7 × his son's age.",
                  "J + 5 = 3(S + 5)", "Ex 3.2 Q3 (vi)"),
                 ("A fraction becomes 9/11 if 2 is added to both parts, and 5/6 if 3 is added.",
                  "11(x + 2) = 9(y + 2)", "Ex 3.2 Q3 (v)"),
                 ("Ritu rows 20 km downstream in 2 h and 4 km upstream in 2 h. Find both speeds.",
                  "downstream u + v,  upstream u − v", "Question Bank Q59"),
                 ]
        ys = [1.75, 0.75, -0.25, -1.25, -2.25]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            top = VGroup(chip(str(k + 1), TEAL, 22), tx(q, 26, INK)).arrange(RIGHT, buff=0.35)
            bot = VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER), tx(src, 18, LAV)).arrange(RIGHT, buff=0.3)
            bot.next_to(top[1], DOWN, buff=0.12, aligned_edge=LEFT)
            row = VGroup(top, bot).move_to([0, y, 0]).to_edge(LEFT, buff=0.8)
            if row.width > 12.8:
                row.scale_to_fit_width(12.8).to_edge(LEFT, buff=0.8)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S12 recap
class S12(Base):
    sid = "s12"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Name two unknowns. \; Digits: $10x + y$. \; Ratios: $9x$ and $7x$.", TEAL),
               (r"Ages: move both ages by the same number of years.", AMBER),
               (r"One sentence, one equation. Solve, then check in the story.", LAV)]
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
        done = chip("Chapter 3 complete", TEAL, 26)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Chapter 4: Quadratic Equations", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35)
        g = VGroup(done, nb).arrange(RIGHT, buff=0.6).move_to([0, -2.1, 0])
        self.play(FadeIn(g, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
