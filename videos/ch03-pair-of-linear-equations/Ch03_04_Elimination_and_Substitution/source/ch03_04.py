from ace_style import *

GRID_C = "#2A3563"


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def eqrow(lhs, rhs, size=46, color=INK, tag=None):
    m = mt(lhs, "=", rhs, size=size, color=color)
    if tag:
        t = mt(tag, size=size - 12, color=MUTED)
        return VGroup(m, t)
    return VGroup(m)


def stack(rows, at, buff=0.28):
    """align rows on '=' ; rows are VGroups from eqrow. returns VGroup placed with first '=' at `at`."""
    g = VGroup(*rows)
    y = at[1]
    for r in rows:
        eq = r[0][1]
        r.shift(np.array([at[0] - eq.get_center()[0], y - eq.get_center()[1], 0]))
        if len(r) > 1:
            r[1].next_to(r[0], RIGHT, buff=0.5)
        y -= r[0].height + buff
    return g


def bar_under(g, w=None):
    w = w or g.width + 0.3
    return Line(LEFT * w / 2, RIGHT * w / 2, stroke_color=MUTED, stroke_width=3).next_to(g, DOWN, buff=0.15)


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        ax = NumberPlane(x_range=[0, 3, 0.5], y_range=[0, 1.5, 0.25], x_length=6, y_length=3.6,
                         background_line_style={"stroke_color": GRID_C, "stroke_width": 1.2}).move_to([-2.6, 0.2, 0])
        l1 = ax.plot(lambda x: (7 * x - 2) / 15, x_range=[0.3, 3], color=AMBER, stroke_width=4)
        l2 = ax.plot(lambda x: (3 - x) / 2, x_range=[0, 3], color=SKY, stroke_width=4)
        self.play(Create(ax), run_time=0.6)
        self.play(Create(l1), Create(l2), run_time=1.0)
        p = ax.c2p(49 / 29, 19 / 29)
        mag = Circle(radius=0.45, stroke_color=CORAL, stroke_width=5).move_to(p)
        q = tx("?", 44, CORAL, BOLD).next_to(mag, UR, buff=0.05)
        self.play(Create(mag), FadeIn(q), run_time=0.6)
        frac = mt(r"\left(\tfrac{49}{29},\; \tfrac{19}{29}\right)", size=52, color=TEAL).move_to([3.6, 0.6, 0])
        self.play(Write(frac), run_time=0.9)
        self.at(1)
        c = chip("algebra = exact  ·  2-mark question", TEAL, 26).move_to([3.4, -0.6, 0])
        self.play(GrowFromCenter(c), run_time=0.6)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Pair of Linear Equations", 68, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Elimination and Substitution", 48, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 3  ·  Video 4", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 steps
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("Elimination: make one variable vanish", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        steps = [("Match the coefficients of x or y", "multiply if needed"),
                 ("Opposite signs: ADD  ·  same: SUBTRACT", "one variable vanishes"),
                 ("Solve for the variable that's left", ""),
                 ("Substitute back to find the other", "then check")]
        rows = VGroup()
        for k, (a, b) in enumerate(steps):
            r = VGroup(chip(str(k + 1), TEAL, 26), tx(a, 30, INK, SEMIBOLD))
            if b:
                r.add(tx(b, 22, MUTED))
            rows.add(r.arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, -0.2, 0])
        for k in range(4):
            self.at(k + 1)
            self.play(FadeIn(rows[k], shift=RIGHT * 0.2), run_time=0.6)
        self.finish()


def elim(scene, e1, e2, op, res, marks, at=(-1.6, 1.1), size=48, solve_x=None, back=None):
    """e1,e2: (lhs,rhs). op '+' or '-'. res: (lhs,rhs) result line."""
    rows = [eqrow(*e1, size=size, tag=r"\cdots(1)"), eqrow(*e2, size=size, tag=r"\cdots(2)")]
    st = stack(rows, at)
    scene.play(Write(st[0]), run_time=0.8)
    scene.play(Write(st[1]), run_time=0.8)
    if marks[0] is not None:
        scene.at(marks[0])
    sign = mt("+" if op == "+" else "-", size=size + 8, color=AMBER).next_to(st[1][0], LEFT, buff=0.35)
    lab = chip("ADD" if op == "+" else "SUBTRACT", AMBER, 22).next_to(st, RIGHT, buff=0.6).shift(UP * 0.1)
    scene.play(FadeIn(sign), GrowFromCenter(lab), run_time=0.6)
    bar = Line(st.get_left() + LEFT * 0.5, st[1][0].get_right() + RIGHT * 0.2, stroke_color=MUTED, stroke_width=3)
    bar.next_to(st, DOWN, buff=0.15).align_to(st[1][0], RIGHT).shift(RIGHT * 0.2)
    if marks[1] is not None:
        scene.at(marks[1])
    r = eqrow(*res, size=size, color=TEAL)
    stack([r], (at[0], st[1][0].get_center()[1] - st[1][0].height - 0.55))
    scene.play(Create(bar), run_time=0.3)
    scene.play(Write(r), run_time=1.0)
    out = VGroup(st, sign, lab, bar, r)
    if solve_x:
        sx = mt(solve_x, size=size, color=TEAL).next_to(r, RIGHT, buff=0.6)
        scene.play(Write(sx), run_time=0.7)
        out.add(sx)
    return out


# ------------------------------------------------------------------ S3 2026 Q18 = 2024 Q18
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Solve the given pair of linear equations by elimination method:",
                    r"$2x + y = 8$ \qquad $3x - y = 7$"], "SSLC 2026  ·  Q18  ·  2 marks", y=2.15, size=32)
        also = chip("same pair: SSLC 2024 · Q18", CORAL, 20).next_to(qc, DOWN, buff=0.12).align_to(qc, RIGHT)
        self.play(FadeIn(qc, shift=UP * 0.2), FadeIn(also), run_time=0.9)
        self.at(1)
        g = elim(self, (r"2x + y", "8"), (r"3x - y", "7"), "+", (r"5x", "15"), [None, 2], at=(-2.4, 0.35),
                 solve_x=r"\Rightarrow x = 3")
        self.at(3)
        b = mt(r"2(3) + y = 8 \;\Rightarrow\; y = 2", size=44, color=TEAL).move_to([2.9, -2.2, 0])
        self.play(Write(b), run_time=1.0)
        self.at(4)
        ck = VGroup(T_(r"check in (2): \; $9 - 2 = 7$", 34, MUTED), tick_mark(TEAL, 0.28), chip("x = 3,  y = 2", TEAL, 30)).arrange(RIGHT, buff=0.35)
        ck.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(ck, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S4 2025 / 2022
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        rows = [("SSLC 2025 · Q19 · 2 marks", (r"2x + y", "10"), (r"x - y", "2"), (r"3x", "12"), r"x = 4,\; y = 2", -3.4),
                ("SSLC 2022 · Q17 · 2 marks", (r"2x + y", "8"), (r"x - y", "1"), (r"3x", "9"), r"x = 3,\; y = 2", 3.0)]
        for k, (b, e1, e2, res, ans, x) in enumerate(rows):
            if k == 1:
                self.at(2)
            bd = exam_badge(b).move_to([x, 2.3, 0])
            self.play(FadeIn(bd), run_time=0.4)
            r = [eqrow(*e1, size=46), eqrow(*e2, size=46)]
            st = stack(r, (x, 1.3))
            self.play(Write(st), run_time=1.0)
            if k == 0:
                self.at(1)
            sg = mt("+", size=54, color=AMBER).next_to(st[1], LEFT, buff=0.3)
            bar = Line(st.get_left() + LEFT * 0.4, st.get_right(), stroke_color=MUTED, stroke_width=3).next_to(st, DOWN, buff=0.15)
            rr = eqrow(*res, size=46, color=TEAL)
            stack([rr], (x, bar.get_center()[1] - 0.45))
            a = chip(ans.replace(r"\;", " ").replace(",", ", ").replace("  ", " "), TEAL, 28).next_to(rr, DOWN, buff=0.45)
            self.play(FadeIn(sg), Create(bar), run_time=0.4)
            self.play(Write(rr), run_time=0.7)
            self.play(GrowFromCenter(a), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S5 subtract
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Same signs", 36, INK, BOLD), chip("SUBTRACT", AMBER, 26)).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        data = [("SSLC 2023 · Q18", (r"3x + y", "12"), (r"x + y", "6"), (r"2x", "6"), "x = 3, y = 3", CORAL),
                ("SSLC 2020 · Q17", (r"2x + y", "11"), (r"x + y", "8"), (r"x", "3"), "x = 3, y = 5", CORAL),
                ("Model Paper 4 · Q19", (r"5x - y", "14"), (r"x - y", "-2"), (r"4x", "16"), "x = 4, y = 6", LAV)]
        xs = [-4.3, 0.0, 4.3]
        for k, (b, e1, e2, res, ans, c) in enumerate(data):
            self.at(k + 1)
            bd = exam_badge(b, color=c).move_to([xs[k], 1.9, 0])
            st = stack([eqrow(*e1, size=42), eqrow(*e2, size=42)], (xs[k], 1.0))
            self.play(FadeIn(bd), Write(st), run_time=1.0)
            sg = mt("-", size=52, color=AMBER).next_to(st[1], LEFT, buff=0.25)
            bar = Line(st.get_left() + LEFT * 0.4, st.get_right(), stroke_color=MUTED, stroke_width=3).next_to(st, DOWN, buff=0.15)
            rr = eqrow(*res, size=42, color=TEAL)
            stack([rr], (xs[k], bar.get_center()[1] - 0.42))
            self.play(FadeIn(sg), Create(bar), Write(rr), run_time=1.0)
            a = chip(ans, TEAL, 26).next_to(rr, DOWN, buff=0.4)
            self.play(GrowFromCenter(a), run_time=0.4)
            if k == 2:
                w = mt(r"14 - (-2) = 16", size=34, color=CORAL).next_to(a, DOWN, buff=0.3)
                self.play(FadeIn(w), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S6 multiply first
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        bd = exam_badge("Textbook Exercise 3.3 · Q1 (ii)", color=LAV).to_edge(UP, buff=0.95)
        st = stack([eqrow(r"3x + 4y", "10", size=46), eqrow(r"2x - 2y", "2", size=46)], (-2.6, 1.6))
        self.play(FadeIn(bd), Write(st), run_time=1.2)
        self.at(1)
        m = chip("× 2", AMBER, 26).next_to(st[1], RIGHT, buff=0.5)
        new = eqrow(r"4x - 4y", "4", size=46, color=AMBER)
        stack([new], (3.2, st[1][0][1].get_center()[1]))
        arr = Arrow(m.get_right(), new.get_left(), buff=0.15, stroke_color=AMBER, stroke_width=4)
        self.play(GrowFromCenter(m), run_time=0.4)
        self.play(GrowArrow(arr), Write(new), run_time=0.9)
        self.at(2)
        st2 = stack([eqrow(r"3x + 4y", "10", size=46), eqrow(r"4x - 4y", "4", size=46)], (0, -0.4))
        self.play(FadeIn(st2, shift=DOWN * 0.2), run_time=0.6)
        sg = mt("+", size=54, color=AMBER).next_to(st2[1], LEFT, buff=0.3)
        bar = Line(st2.get_left() + LEFT * 0.4, st2.get_right(), stroke_color=MUTED, stroke_width=3).next_to(st2, DOWN, buff=0.15)
        rr = eqrow(r"7x", "14", size=46, color=TEAL)
        stack([rr], (0, bar.get_center()[1] - 0.45))
        self.play(FadeIn(sg), Create(bar), Write(rr), run_time=1.0)
        a = mt(r"x = 2,\quad 2(2) - 2y = 2 \Rightarrow y = 1", size=42, color=TEAL).next_to(rr, DOWN, buff=0.35)
        self.play(Write(a), run_time=1.2)
        self.finish()


# ------------------------------------------------------------------ S7 substitution, SSLC 2019 Q18
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Substitution", 38, INK, BOLD), tx("write one variable in terms of the other", 26, MUTED)).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        self.at(1)
        bd = exam_badge("SSLC 2019  ·  Q18  ·  2 marks").move_to([-3.6, 2.0, 0])
        st = stack([eqrow(r"x + y", "5", size=44, tag=r"\cdots(1)"), eqrow(r"2x - 3y", "5", size=44, tag=r"\cdots(2)")], (-3.8, 1.1))
        self.play(FadeIn(bd), Write(st), run_time=1.2)
        self.at(2)
        s1 = mt(r"(1):\;\; y = 5 - x", size=44, color=AMBER).move_to([2.8, 1.1, 0])
        self.play(Write(s1), run_time=0.8)
        self.at(3)
        s2 = mt(r"2x - 3(5 - x) = 5", size=44).move_to([0, -0.5, 0])
        s3 = mt(r"2x - 15 + 3x = 5 \;\Rightarrow\; 5x = 20 \;\Rightarrow\; x = 4", size=44, color=TEAL).next_to(s2, DOWN, buff=0.3)
        self.play(TransformFromCopy(s1, s2), run_time=1.0)
        self.play(Write(s3), run_time=1.6)
        self.at(4)
        s4 = VGroup(mt(r"y = 5 - 4 = 1", size=44, color=TEAL), chip("x = 4,  y = 1", TEAL, 30)).arrange(RIGHT, buff=0.6).next_to(s3, DOWN, buff=0.4)
        self.play(FadeIn(s4, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S8 Textbook Example 4
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        bd = exam_badge("Textbook Example 4  ·  p. 30", color=LAV).to_edge(UP, buff=0.95)
        st = stack([eqrow(r"7x - 15y", "2", size=44, tag=r"\cdots(1)"), eqrow(r"x + 2y", "3", size=44, tag=r"\cdots(2)")], (-3.4, 1.5))
        self.play(FadeIn(bd), Write(st), run_time=1.2)
        self.at(1)
        s1 = mt(r"x = 3 - 2y", size=44, color=AMBER).move_to([3.0, 1.2, 0])
        self.play(Write(s1), run_time=0.7)
        s2 = mt(r"7(3 - 2y) - 15y = 2", size=44).move_to([0, -0.05, 0])
        self.play(TransformFromCopy(s1, s2), run_time=1.0)
        self.at(2)
        s3 = mt(r"21 - 14y - 15y = 2 \;\Rightarrow\; -29y = -19 \;\Rightarrow\; y = \dfrac{19}{29}", size=42, color=TEAL).next_to(s2, DOWN, buff=0.3)
        self.play(Write(s3), run_time=2.0)
        self.at(3)
        s4 = mt(r"x = 3 - 2\left(\dfrac{19}{29}\right) = \dfrac{49}{29}", size=42, color=TEAL).next_to(s3, DOWN, buff=0.3)
        self.play(Write(s4), run_time=1.4)
        c = chip("exact, no graph can show this", CORAL, 22).next_to(s4, RIGHT, buff=0.4)
        if c.get_right()[0] > 6.9:
            c.next_to(s4, DOWN, buff=0.2)
        self.play(GrowFromCenter(c), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S9 special outcomes
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = tx("Two surprises", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        b1 = exam_badge("Textbook Example 9", color=LAV).move_to([-3.4, 2.0, 0])
        st1 = stack([eqrow(r"4x + 6y", "16", size=40), eqrow(r"4x + 6y", "7", size=40)], (-3.4, 1.1))
        n1 = tx("(first equation × 2)", 18, MUTED).next_to(st1[0], RIGHT, buff=0.2)
        self.play(FadeIn(b1), Write(st1), FadeIn(n1), run_time=1.2)
        bar1 = Line(st1.get_left() + LEFT * 0.4, st1.get_right(), stroke_color=MUTED, stroke_width=3).next_to(st1, DOWN, buff=0.12)
        r1 = mt(r"0 = 9", size=48, color=CORAL).next_to(bar1, DOWN, buff=0.2)
        self.play(Create(bar1), Write(r1), run_time=0.8)
        c1 = VGroup(chip("FALSE", CORAL, 24), tx("no solution · parallel", 24, CORAL)).arrange(DOWN, buff=0.15).next_to(r1, DOWN, buff=0.3)
        self.play(FadeIn(c1), run_time=0.5)
        self.at(2)
        b2 = exam_badge("Textbook Example 6", color=LAV).move_to([3.4, 2.0, 0])
        st2 = stack([eqrow(r"2x + 3y", "9", size=40), eqrow(r"4x + 6y", "18", size=40)], (3.4, 1.1))
        self.play(FadeIn(b2), Write(st2), run_time=1.0)
        r2 = mt(r"18 = 18", size=48, color=TEAL).move_to([3.4, r1.get_center()[1], 0])
        self.play(Write(r2), run_time=0.8)
        c2 = VGroup(chip("ALWAYS TRUE", TEAL, 24), tx("infinitely many · coincident", 24, TEAL)).arrange(DOWN, buff=0.15).next_to(r2, DOWN, buff=0.3)
        self.play(FadeIn(c2), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S10 practice
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"$3x - y = 4$, \; $x + y = 8$", "add", "Model Paper 1 · Q19"),
                 (r"$4x + y = 13$, \; $x - y = 2$", "add", "Model Paper 2 · Q19"),
                 (r"$2x - y = 8$, \; $x + y = 7$", "add", "Model Paper 3 · Q18"),
                 (r"$x + y = 14$, \; $x - y = 4$", "add or substitute", "Ex 3.2 Q1 (i)"),
                 (r"$x + y = 5$, \; $2x - 3y = 4$", "y = 5 − x; answer is a fraction", "Ex 3.3 Q1 (i)")]
        ys = [1.6, 0.6, -0.4, -1.4, -2.4]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 38),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER)).arrange(RIGHT, buff=0.15),
                         tx(src, 18, LAV)).arrange(RIGHT, buff=0.45)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=1.0)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S11 recap
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Elimination: match a coefficient; opposite signs add, same signs subtract.", TEAL),
               (r"Substitution: write one variable in terms of the other.", AMBER),
               (r"Put the value back, check both. \; False $\Rightarrow$ no solution; \; true $\Rightarrow$ infinitely many.", LAV)]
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
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Word Problems: ages, digits, fractions, money", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
