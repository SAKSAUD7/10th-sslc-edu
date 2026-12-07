from ace_style import *

GRID_C = "#2A3563"


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def recipe(size=50):
    m = mt(r"x^2", r"-", r"(\text{sum})", r"x", r"+", r"(\text{product})", size=size)
    m[2].set_color(AMBER)
    m[5].set_color(LAV)
    return m


def finder(prod, summ, pair, size=32):
    r1 = VGroup(tx("multiply to", 22, MUTED), mt(prod, size=size, color=LAV)).arrange(RIGHT, buff=0.25)
    r2 = VGroup(tx("add to", 22, MUTED), mt(summ, size=size, color=AMBER)).arrange(RIGHT, buff=0.25)
    rows = VGroup(r1, r2).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    ans = VGroup(chip(pair[0], TEAL, 26), chip(pair[1], TEAL, 26)).arrange(RIGHT, buff=0.2)
    body = VGroup(rows, ans).arrange(RIGHT, buff=0.45)
    return boxed(body, GRID_C, 0.22), rows, ans


def given(s, p, size=40):
    return VGroup(chip("sum", AMBER, 22), mt(s, size=size, color=AMBER), chip("product", LAV, 22),
                  mt(p, size=size, color=LAV)).arrange(RIGHT, buff=0.25)


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        a = mt(r"p(x)", size=60, color=LAV).move_to([-3, 1.2, 0])
        b = VGroup(chip("α", TEAL, 34), chip("β", TEAL, 34)).arrange(RIGHT, buff=0.3).move_to([3, 1.2, 0])
        ar = Arrow(a.get_right(), b.get_left(), buff=0.4, stroke_color=MUTED, stroke_width=5)
        self.play(FadeIn(a), GrowArrow(ar), FadeIn(b), run_time=1.0)
        ar2 = Arrow(b.get_left() + DOWN * 0.6, a.get_right() + DOWN * 0.6, buff=0.4, stroke_color=AMBER, stroke_width=6)
        bk = tx("backwards", 24, AMBER, SEMIBOLD).next_to(ar2, DOWN, buff=0.1)
        self.play(GrowArrow(ar2), FadeIn(bk), run_time=0.8)
        self.at(1)
        self.play(*[FadeOut(m) for m in (a, b, ar, ar2, bk)], run_time=0.4)
        boxes = VGroup()
        for k in range(2):
            bx = RoundedRectangle(corner_radius=0.15, width=1.3, height=1.1, stroke_color=TEAL, stroke_width=3,
                                  fill_color=PANEL, fill_opacity=1)
            boxes.add(VGroup(bx, tx("?", 54, TEAL, BOLD).move_to(bx)))
        boxes.arrange(RIGHT, buff=1.4).move_to([0, 1.2, 0])
        self.play(LaggedStart(*[FadeIn(x, scale=0.7) for x in boxes], lag_ratio=0.3), run_time=0.8)
        g = given("5", "6", 48).next_to(boxes, DOWN, buff=0.6)
        self.play(FadeIn(g, shift=UP * 0.2), run_time=0.8)
        q = mt(r"p(x) = \;?", size=54).next_to(g, DOWN, buff=0.6)
        self.play(Write(q), run_time=0.7)
        self.at(2)
        self.play(Indicate(g, color=AMBER, scale_factor=1.06), run_time=1.0)
        self.at(3)
        self.clear_stage(0.6)
        t = tx("Polynomials", 90, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Forming a Quadratic", 48, INK, SEMIBOLD).next_to(t, DOWN, buff=0.2)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 2  ·  Polynomials  ·  Video 4", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 recipe derivation
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("The recipe", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        l0 = mt(r"(x - \alpha)(x - \beta)", size=52).move_to([0, 1.8, 0])
        self.play(Write(l0), run_time=1.0)
        self.at(1)
        l1 = mt(r"= x^2 - \alpha x - \beta x + \alpha\beta", size=48).next_to(l0, DOWN, buff=0.35)
        self.play(Write(l1), run_time=1.3)
        self.at(2)
        l2 = mt(r"= x^2", r"- (\alpha + \beta)", r"x", r"+", r"\alpha\beta", size=48).next_to(l1, DOWN, buff=0.35)
        l2[1].set_color(AMBER)
        l2[4].set_color(LAV)
        self.play(Write(l2), run_time=1.3)
        self.at(3)
        r = recipe(56)
        rb = boxed(r, AMBER, 0.32).move_to([0, -1.6, 0])
        self.play(FadeIn(rb, scale=0.92), run_time=0.9)
        self.play(Circumscribe(rb, color=AMBER), run_time=1.0)
        self.at(4)
        k = T_(r"any $k\,[\,x^2 - (\text{sum})x + \text{product}\,]$, \;$k \neq 0$, has the same zeroes", 32, MUTED)
        k.next_to(rb, DOWN, buff=0.3)
        self.play(FadeIn(k, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S3 puzzle solved
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        g = given("5", "6", 48).move_to([0, 2.1, 0])
        self.play(FadeIn(g), run_time=0.5)
        r = recipe(48).move_to([0, 1.0, 0])
        self.play(FadeIn(r), run_time=0.5)
        self.at(1)
        p = mt(r"x^2", r"- 5", r"x", r"+ 6", size=64).move_to([0, -0.2, 0])
        p[1].set_color(AMBER)
        p[3].set_color(LAV)
        self.play(TransformFromCopy(r, p), run_time=1.2)
        self.at(2)
        f = mt(r"= (x - 2)(x - 3)", size=52).next_to(p, DOWN, buff=0.35)
        self.play(Write(f), run_time=1.0)
        z = VGroup(chip("2", TEAL, 32), chip("3", TEAL, 32)).arrange(RIGHT, buff=0.3).next_to(f, DOWN, buff=0.35)
        ck = tx("2 + 3 = 5   ·   2 × 3 = 6", 28, MUTED).next_to(z, DOWN, buff=0.25)
        self.play(GrowFromCenter(z), run_time=0.5)
        self.play(FadeIn(ck), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S4 textbook Example 4
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find a quadratic polynomial, the sum and product of whose zeroes are", r"$-3$ and $2$, respectively."],
                   "Textbook Example 4  ·  p. 21", y=2.15, size=32, bcolor=LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        r = recipe(44).move_to([0, 0.75, 0])
        self.play(FadeIn(r), run_time=0.5)
        self.at(1)
        l1 = mt(r"x^2", r"- (-3)", r"x", size=56).move_to([-1.0, -0.45, 0])
        l1[1].set_color(AMBER)
        self.play(Write(l1), run_time=1.0)
        l1b = mt(r"x^2", r"+ 3", r"x", size=56).move_to(l1)
        l1b[1].set_color(AMBER)
        self.play(TransformMatchingTex(l1, l1b), run_time=0.9)
        self.at(2)
        l2 = mt(r"+ 2", size=56, color=LAV).next_to(l1b, RIGHT, buff=0.2)
        self.play(Write(l2), run_time=0.6)
        ans = boxed(mt(r"x^2 + 3x + 2", size=50), TEAL, 0.25).move_to([0, -1.75, 0])
        self.play(FadeIn(ans, scale=0.92), run_time=0.6)
        self.at(3)
        trap = VGroup(cross_mark(CORAL, 0.25), tx("negative sum  →  PLUS in the middle", 30, CORAL, SEMIBOLD)).arrange(RIGHT, buff=0.3)
        trap.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(trap, shift=UP * 0.2), Indicate(l1b[1], color=CORAL), run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S5 MQP4 Q25
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Write the quadratic polynomial whose sum of the zeroes is $2$ and product",
                    r"of the zeroes is $-15$. Also find the zeroes of this polynomial."],
                   "Model Paper 4 (2026-27)  ·  Q25  ·  3 marks", y=2.15, size=32, bcolor=LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        s1 = VGroup(chip("1", TEAL, 22), mt(r"p(x) = x^2 - (2)x + (-15)", r"= x^2 - 2x - 15", size=42)).arrange(RIGHT, buff=0.3)
        s1[1][1].set_color(TEAL)
        s1.move_to([0, 0.55, 0])
        self.play(FadeIn(s1[0]), Write(s1[1][0]), run_time=1.2)
        self.play(Write(s1[1][1]), run_time=0.9)
        self.at(2)
        fb, rows, ans = finder("-15", "-2", ("−5", "3"))
        fb.move_to([-3.4, -0.75, 0])
        self.play(FadeIn(fb[0]), FadeIn(rows), run_time=0.5)
        self.play(LaggedStart(*[GrowFromCenter(x) for x in ans], lag_ratio=0.3), run_time=0.6)
        self.at(3)
        s2 = VGroup(chip("2", TEAL, 22), mt(r"(x - 5)(x + 3)", size=42)).arrange(RIGHT, buff=0.3).move_to([2.6, -0.5, 0])
        z = VGroup(tx("zeroes:", 26, MUTED), chip("5", TEAL, 28), chip("−3", TEAL, 28)).arrange(RIGHT, buff=0.25).next_to(s2, DOWN, buff=0.3)
        self.play(FadeIn(s2[0]), Write(s2[1]), run_time=0.9)
        self.play(FadeIn(z), run_time=0.5)
        self.at(4)
        ck = VGroup(mt(r"5 + (-3) = 2", size=38, color=AMBER), tick_mark(TEAL, 0.28),
                    mt(r"5 \times (-3) = -15", size=38, color=LAV), tick_mark(TEAL, 0.28)).arrange(RIGHT, buff=0.3)
        ck.move_to([0, -2.4, 0])
        self.play(FadeIn(ck, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S6 MQP1 / MQP3 OR
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        b1 = exam_badge("Model Paper 1 · Q25 (OR) · 3 marks", color=LAV)
        g1 = given("2", "-8", 38)
        r1 = VGroup(b1, g1).arrange(RIGHT, buff=0.5).move_to([0, 2.2, 0])
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.8)
        self.at(1)
        p1 = mt(r"x^2 - 2x - 8 = (x - 4)(x + 2)", size=46).move_to([-1.3, 1.15, 0])
        z1 = VGroup(chip("4", TEAL, 26), chip("−2", TEAL, 26)).arrange(RIGHT, buff=0.2).next_to(p1, RIGHT, buff=0.4)
        self.play(Write(p1), run_time=1.3)
        self.play(FadeIn(z1), run_time=0.4)
        link = VGroup(tx("same polynomial as", 24, MUTED), exam_badge("SSLC 2026 · Q25")).arrange(RIGHT, buff=0.25).next_to(p1, DOWN, buff=0.25)
        self.play(FadeIn(link, shift=UP * 0.2), run_time=0.6)
        self.at(2)
        ln = Line([-6, -0.6, 0], [6, -0.6, 0], stroke_color=GRID_C, stroke_width=2)
        b2 = exam_badge("Model Paper 3 · Q25 (OR) · 3 marks", color=LAV)
        g2 = given("3", "-10", 38)
        r2 = VGroup(b2, g2).arrange(RIGHT, buff=0.5).move_to([0, -1.2, 0])
        self.play(Create(ln), FadeIn(r2, shift=UP * 0.2), run_time=0.8)
        p2 = mt(r"x^2 - 3x - 10 = (x - 5)(x + 2)", size=46).move_to([-1.3, -2.3, 0])
        z2 = VGroup(chip("5", TEAL, 26), chip("−2", TEAL, 26)).arrange(RIGHT, buff=0.2).next_to(p2, RIGHT, buff=0.4)
        self.play(Write(p2), run_time=1.3)
        self.play(FadeIn(z2), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S7 fractions
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        b = exam_badge("Textbook Exercise 2.2  ·  Q2 (i)", color=LAV)
        g = given(r"\tfrac{1}{4}", "-1", 42)
        r = VGroup(b, g).arrange(RIGHT, buff=0.5).move_to([0, 2.2, 0])
        self.play(FadeIn(r, shift=UP * 0.2), run_time=0.8)
        self.at(1)
        l1 = mt(r"x^2 - \tfrac{1}{4}x - 1", size=54).move_to([-2.5, 0.9, 0])
        self.play(Write(l1), run_time=1.0)
        self.at(2)
        k = chip("× 4", AMBER, 28).next_to(l1, RIGHT, buff=0.5)
        l2 = mt(r"4x^2 - x - 4", size=54, color=TEAL).next_to(k, RIGHT, buff=0.5)
        self.play(GrowFromCenter(k), run_time=0.4)
        self.play(Write(l2), run_time=0.8)
        n = tx("k = 4 clears the fraction  ·  same zeroes", 24, MUTED).next_to(VGroup(l1, l2), DOWN, buff=0.3)
        self.play(FadeIn(n), run_time=0.4)
        self.at(3)
        ln = Line([-6, -0.75, 0], [6, -0.75, 0], stroke_color=GRID_C, stroke_width=2)
        b2 = exam_badge("Q2 (ii)", color=LAV)
        g2 = given(r"\sqrt{2}", r"\tfrac{1}{3}", 42)
        r2 = VGroup(b2, g2).arrange(RIGHT, buff=0.5).move_to([0, -1.35, 0])
        self.play(Create(ln), FadeIn(r2, shift=UP * 0.2), run_time=0.7)
        m = mt(r"x^2 - \sqrt{2}\,x + \tfrac{1}{3}", r"\;\xrightarrow{\times 3}\;", r"3x^2 - 3\sqrt{2}\,x + 1", size=50).move_to([0, -2.5, 0])
        m[2].set_color(TEAL)
        self.play(Write(m), run_time=1.8)
        self.finish()


# ------------------------------------------------------------------ S8 SSLC 2019 Q23
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        qc = qcard([r"The sum and product of the zeroes of a quadratic polynomial",
                    r"$P(x) = ax^2 + bx + c$ are $-3$ and $2$ respectively. Show that $b + c = 5a$."], "SSLC 2019  ·  Q23  ·  2 marks", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        l1 = mt(r"-\dfrac{b}{a} = -3", r"\;\Rightarrow\;", r"b = 3a", size=48).move_to([0, 0.5, 0])
        l1[2].set_color(AMBER)
        self.play(Write(l1), run_time=1.4)
        self.at(2)
        l2 = mt(r"\dfrac{c}{a} = 2", r"\;\Rightarrow\;", r"c = 2a", size=48).next_to(l1, DOWN, buff=0.35)
        l2.align_to(l1, LEFT)
        l2[2].set_color(LAV)
        self.play(Write(l2), run_time=1.2)
        self.at(3)
        l3 = mt(r"b + c = 3a + 2a = 5a", size=52, color=TEAL)
        b3 = boxed(l3, TEAL, 0.25).next_to(l2, DOWN, buff=0.45).set_x(0)
        self.play(FadeIn(b3, scale=0.92), run_time=0.8)
        self.play(Create(tick_mark(TEAL, 0.4).next_to(b3, RIGHT, buff=0.3)), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S9 SSLC 2020 Q21
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        qc = qcard([r"If one zero of the polynomial $p(x) = x^2 - 6x + k$ is twice the other then",
                    r"find the value of $k$."], "SSLC 2020  ·  Q21  ·  2 marks", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        z = VGroup(chip("α", TEAL, 30), chip("2α", TEAL, 30)).arrange(RIGHT, buff=0.3).move_to([0, 0.65, 0])
        self.play(GrowFromCenter(z), run_time=0.6)
        self.at(2)
        l1 = mt(r"\alpha + 2\alpha = -\dfrac{(-6)}{1}", r"\;\Rightarrow\; 3\alpha = 6 \;\Rightarrow\; ", r"\alpha = 2", size=44)
        l1[2].set_color(TEAL)
        l1.move_to([0, -0.5, 0])
        self.play(Write(l1), run_time=2.0)
        zz = VGroup(tx("zeroes", 24, MUTED), chip("2", TEAL, 26), chip("4", TEAL, 26)).arrange(RIGHT, buff=0.2).next_to(l1, DOWN, buff=0.3)
        self.play(FadeIn(zz), run_time=0.5)
        self.at(3)
        l2 = mt(r"k = \dfrac{c}{a} = \alpha \times 2\alpha = 2 \times 4 = 8", size=46)
        b2 = boxed(l2, AMBER, 0.25).move_to([0, -2.5, 0])
        self.play(FadeIn(b2, shift=UP * 0.2), run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S10 MQP2 Q27
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        qc = qcard([r"In a quadratic polynomial sum of the zeroes is $1$ and the difference",
                    r"of the zeroes is $7$. Find the quadratic polynomial."], "Model Paper 2 (2026-27)  ·  Q27  ·  3 marks", y=2.15, size=32, bcolor=LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        e = VGroup(mt(r"\alpha + \beta = 1", size=46, color=AMBER), mt(r"\alpha - \beta = 7", size=46, color=AMBER)).arrange(DOWN, buff=0.25)
        e.move_to([-3.6, 0.0, 0])
        self.play(Write(e), run_time=1.2)
        self.at(2)
        s = VGroup(mt(r"2\alpha = 8 \;\Rightarrow\; \alpha = 4", size=44), mt(r"\beta = 1 - 4 = -3", size=44)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        s.move_to([2.4, 0.0, 0])
        br = Brace(e, RIGHT, color=MUTED)
        add = tx("add", 22, MUTED).next_to(br, RIGHT, buff=0.1)
        self.play(GrowFromCenter(br), FadeIn(add), run_time=0.5)
        self.play(Write(s), run_time=1.4)
        self.at(3)
        l = mt(r"\text{product} = 4 \times (-3) = -12", size=42, color=LAV).move_to([0, -1.5, 0])
        self.play(Write(l), run_time=1.0)
        a = boxed(mt(r"p(x) = x^2 - x - 12", size=50, color=TEAL), TEAL, 0.25).move_to([0, -2.6, 0])
        self.play(FadeIn(a, scale=0.92), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S11 practice
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"sum $0$, \; product $\sqrt{5}$", "x² − (sum)x + product", "Ex 2.2 Q2 (iii)"),
                 (r"sum $1$, \; product $1$", "careful with the signs", "Ex 2.2 Q2 (iv)"),
                 (r"sum $-\tfrac{1}{4}$, \; product $\tfrac{1}{4}$", "then multiply by 4", "Ex 2.2 Q2 (v)"),
                 (r"sum $4$, \; product $1$", "direct", "Ex 2.2 Q2 (vi)"),
                 (r"one zero is $3\times$ the other in $x^2 - 8x + k$; find $k$", "zeroes α and 3α", "like SSLC 2020 Q21")]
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


# ------------------------------------------------------------------ S12 chapter recap
class S12(Base):
    sid = "s12"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Chapter 2 recap", 46, INK, BOLD), chip("COMPLETE", TEAL, 22)).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        pts = [(r"Degree = highest power. \;Linear 1 \;·\; quadratic 2 \;·\; cubic 3", TEAL),
               (r"Zeroes = where the graph meets the $x$-axis. \;Degree $n$: at most $n$ zeroes.", SKY),
               (r"$\alpha + \beta = -\dfrac{b}{a}$, \qquad $\alpha\beta = \dfrac{c}{a}$", AMBER),
               (r"Build it: \; $x^2 - (\text{sum})\,x + \text{product}$", LAV)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 36)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, 0.5, 0])
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        for i in range(4):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(5)
        nx = VGroup(tx("NEXT  ·  CHAPTER 3", 22, MUTED, BOLD), tx("Pair of Linear Equations in Two Variables", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.4, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(6)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
