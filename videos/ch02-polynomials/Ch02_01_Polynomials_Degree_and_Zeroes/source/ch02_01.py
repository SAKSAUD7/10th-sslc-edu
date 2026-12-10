from ace_style import *


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def powered(terms, size=60):
    """terms: list of (tex, power). returns MathTex with one part per term (incl. signs)"""
    m = mt(*[t for t, _ in terms], size=size)
    return m


def scan_degree(scene, m, powers, hi_color=AMBER):
    """Show power labels under each term, then ring the highest."""
    labs = VGroup()
    for part, p in zip(m, powers):
        if p is None:
            labs.add(VGroup())
            continue
        l = mt(str(p), size=30, color=MUTED).next_to(part, DOWN, buff=0.3)
        labs.add(l)
    scene.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in labs if len(l.get_family()) > 0], lag_ratio=0.2),
               run_time=1.2)
    hi = max(p for p in powers if p is not None)
    k = powers.index(hi)
    r = SurroundingRectangle(m[k], color=hi_color, buff=0.1, corner_radius=0.12, stroke_width=4)
    scene.play(Create(r), labs[k].animate.set_color(hi_color).scale(1.3), run_time=0.7)
    return labs, r, hi


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        ax = Axes(x_range=[0, 4.2, 1], y_range=[0, 22, 5], x_length=6.5, y_length=4.0, tips=False,
                  axis_config={"color": MUTED, "stroke_width": 2}).move_to([-2.6, -0.3, 0])
        f = lambda t: 20 * t - 5 * t * t
        curve = ax.plot(f, x_range=[0, 4], color=AMBER, stroke_width=6)
        ball = Dot(ax.c2p(0, 0), radius=0.14, color=CORAL)
        lab = mt(r"h = 20t - 5t^2", size=46, color=AMBER).move_to([3.6, 1.6, 0])
        self.play(Create(ax), run_time=0.7)
        self.play(Create(curve), MoveAlongPath(ball, curve), run_time=2.5, rate_func=linear)
        self.play(Write(lab), run_time=0.8)
        self.at(1)
        tags = VGroup(*[chip(s, c, 24) for s, c in (("profit", TEAL), ("area", LAV), ("rocket path", CORAL))]) \
            .arrange(DOWN, buff=0.25).next_to(lab, DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.3) for t in tags], lag_ratio=0.3), run_time=1.2)
        self.at(2)
        self.play(Indicate(curve, color=AMBER, scale_factor=1.02), run_time=1.0)
        self.at(3)
        self.clear_stage(0.6)
        t = tx("Polynomials", 90, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Degree and Zeroes", 48, INK, SEMIBOLD).next_to(t, DOWN, buff=0.2)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 2  ·  Polynomials  ·  Video 1", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 what is a polynomial
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("What is a polynomial?", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        yes = VGroup(mt(r"4x + 2", size=48), mt(r"2y^2 - 3y + 4", size=48),
                     mt(r"5x^3 - 4x^2 + x - \sqrt{2}", size=48)).arrange(DOWN, buff=0.4)
        Y = VGroup(chip("POLYNOMIALS", TEAL, 24), yes).arrange(DOWN, buff=0.4).move_to([-3.3, -0.3, 0])
        self.play(FadeIn(Y[0]), LaggedStart(*[Write(m) for m in yes], lag_ratio=0.3), run_time=1.8)
        self.at(2)
        rule = tx("powers must be 0, 1, 2, 3, ...", 28, AMBER, SEMIBOLD).next_to(h, DOWN, buff=0.3)
        self.play(FadeIn(rule, shift=DOWN * 0.2), run_time=0.6)
        self.at(3)
        no = VGroup(mt(r"\dfrac{1}{x - 1}", size=48), mt(r"\sqrt{x} + 2", size=48),
                    mt(r"\dfrac{1}{x^2 + 2x + 3}", size=48)).arrange(DOWN, buff=0.35)
        N = VGroup(chip("NOT POLYNOMIALS", CORAL, 24), no).arrange(DOWN, buff=0.4).move_to([2.4, -0.3, 0])
        self.play(FadeIn(N[0]), run_time=0.4)
        reasons = ["x in the denominator", "power ½", "x in the denominator"]
        for m, r in zip(no, reasons):
            self.play(Write(m), run_time=0.7)
            rr = tx(r, 18, CORAL).next_to(m, RIGHT, buff=0.2)
            self.play(FadeIn(rr), run_time=0.3)
        src = tx("Textbook §2.1, p. 10", 18, MUTED).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(src), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S3 degree & names
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        d = VGroup(chip("DEGREE", AMBER, 28), tx("= the highest power of x", 34, INK, SEMIBOLD)).arrange(RIGHT, buff=0.3)
        d.to_edge(UP, buff=0.95)
        self.play(FadeIn(d, shift=DOWN * 0.2), run_time=0.7)
        self.at(1)
        ex = VGroup(VGroup(mt(r"4x + 2", size=44), chip("degree 1", PANEL2, 20, AMBER)).arrange(RIGHT, buff=0.4),
                    VGroup(mt(r"2y^2 - 3y + 4", size=44), chip("degree 2", PANEL2, 20, AMBER)).arrange(RIGHT, buff=0.4))
        ex.arrange(RIGHT, buff=1.0).move_to([0, 1.5, 0])
        self.play(FadeIn(ex[0], shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(ex[1], shift=UP * 0.2), run_time=0.6)
        self.at(2)
        e3 = VGroup(mt(r"5x^3 - 4x^2 + x - \sqrt{2}", size=44), chip("degree 3", PANEL2, 20, AMBER)).arrange(RIGHT, buff=0.4)
        e3.next_to(ex, DOWN, buff=0.35)
        self.play(FadeIn(e3, shift=UP * 0.2), run_time=0.6)
        names = [("LINEAR", "degree 1", r"2x - 3", TEAL), ("QUADRATIC", "degree 2", r"ax^2 + bx + c,\; a \neq 0", LAV),
                 ("CUBIC", "degree 3", r"ax^3 + bx^2 + cx + d,\; a \neq 0", CORAL)]
        cards = VGroup()
        for n, dg, f, c in names:
            g = VGroup(chip(n, c, 24), tx(dg, 22, MUTED), mt(f, size=30)).arrange(DOWN, buff=0.18)
            cards.add(boxed(g, c, 0.3))
        for cd in cards:
            cd[0].stretch_to_fit_width(4.3)
            cd[1].move_to(cd[0])
        cards.arrange(RIGHT, buff=0.3).move_to([0, -1.6, 0])
        for i in range(3):
            self.at(i + 3)
            self.play(FadeIn(cards[i], shift=UP * 0.3), run_time=0.7)
        q = tx("quadrate = square", 20, LAV).next_to(cards[1], UP, buff=0.12)
        self.play(FadeIn(q), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S4 trap
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        h = tx("The #1 one-mark question:  find the degree", 38, INK, BOLD).to_edge(UP, buff=0.95)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        self.at(1)
        m = mt(r"2x^2", r"-4x^3", r"+3x", r"+5", size=72).move_to([0, 0.6, 0])
        self.play(Write(m), run_time=1.0)
        first = SurroundingRectangle(m[0], color=CORAL, buff=0.1, corner_radius=0.1)
        tr = tx("first term ≠ highest power!", 28, CORAL, SEMIBOLD).next_to(m, UP, buff=0.5)
        self.play(Create(first), FadeIn(tr), run_time=0.7)
        self.at(2)
        self.play(FadeOut(first), FadeOut(tr), run_time=0.3)
        scan_degree(self, m, [2, 3, 1, 0])
        rule = boxed(tx("Scan EVERY term  ·  pick the highest power  ·  ignore order and coefficients", 26, INK, SEMIBOLD), AMBER)
        rule.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(rule, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S5 2016/2018/2019
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qc = qcard([r"The degree of the polynomial $2x^2 - 4x^3 + 3x + 5$ is",
                    r"(A) $0$ \qquad (B) $1$ \qquad (C) $2$ \qquad (D) $3$"], "SSLC 2016  ·  Q4  ·  MCQ", y=1.9)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        m = mt(r"2x^2", r"-4x^3", r"+3x", r"+5", size=60).move_to([-2.5, 0.0, 0])
        self.play(Write(m), run_time=0.7)
        scan_degree(self, m, [2, 3, 1, 0])
        a = chip("degree 3  ·  (D)", TEAL, 30).move_to([3.3, 0.0, 0])
        self.play(GrowFromCenter(a), run_time=0.5)
        self.at(2)
        more = VGroup(
            VGroup(exam_badge("SSLC 2018 · Q11"), mt(r"x^2 - 3x^3 + 2", size=44), chip("3", TEAL, 26)).arrange(RIGHT, buff=0.4),
            VGroup(exam_badge("SSLC 2019 · Q12"), mt(r"2x^2 - x^3 + 5", size=44), chip("3", TEAL, 26)).arrange(RIGHT, buff=0.4),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -2.1, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in more], lag_ratio=0.4), run_time=1.4)
        self.finish()


# ------------------------------------------------------------------ S6 2023 / MQP1
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Write the degree of the polynomial $P(x) = 3x^3 - x^4 + 2x^2 + 5x + 2$."],
                   "SSLC 2023  ·  Q15  ·  1 mark", y=2.0)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        m = mt(r"3x^3", r"-x^4", r"+2x^2", r"+5x", r"+2", size=62).move_to([0, 0.5, 0])
        self.play(Write(m), run_time=0.8)
        self.at(1)
        scan_degree(self, m, [3, 4, 2, 1, 0])
        a = chip("degree 4", TEAL, 30).next_to(m, RIGHT, buff=0.6)
        self.play(GrowFromCenter(a), run_time=0.5)
        self.at(2)
        r = VGroup(exam_badge("Model Paper 1 (2026-27) · Q10", color=LAV), mt(r"x^3 + 2x^2 - 5x^4 - 6", size=44),
                   chip("4", TEAL, 26)).arrange(RIGHT, buff=0.4).move_to([0, -2.3, 0])
        self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S7 2024 expand
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Write the degree of the polynomial $p(x) = x(x^2 + 3) + 5x^2 + 7$."],
                   "SSLC 2024  ·  Q14  ·  1 mark", y=2.0)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        a = mt(r"x(x^2 + 3)", "=", r"x^3", "+", r"3x", size=58).move_to([0, 0.5, 0])
        self.play(Write(a), run_time=1.4)
        self.at(2)
        b = mt(r"p(x) = ", r"x^3", r"+ 5x^2 + 3x + 7", size=58).next_to(a, DOWN, buff=0.5)
        b[1].set_color(AMBER)
        self.play(Write(b), run_time=1.2)
        c = chip("degree 3", TEAL, 30).next_to(b, DOWN, buff=0.5)
        self.play(GrowFromCenter(c), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S8 names questions
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        rows = [("SSLC 2020 · Q3 (MCQ)", "The degree of a linear polynomial is", "1"),
                ("SSLC 2025 · Q9", "Write the degree of a linear polynomial.", "1"),
                ("SSLC 2026 · Q11", "Write the degree of a cubic polynomial.", "3")]
        g = VGroup()
        for b, q, a in rows:
            g.add(VGroup(exam_badge(b), tx(q, 30, INK), chip(a, TEAL, 30)).arrange(RIGHT, buff=0.4))
        g.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, 0.3, 0])
        for i, r in enumerate(g):
            if i == 2:
                self.at(1)
            self.play(FadeIn(r[:2], shift=RIGHT * 0.3), run_time=0.7)
            self.play(GrowFromCenter(r[2]), run_time=0.4)
        self.at(2)
        tip = tx("linear 1  ·  quadratic 2  ·  cubic 3", 32, AMBER, SEMIBOLD).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S9 value of a polynomial
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = tx("The value of a polynomial", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        p = mt(r"p(x) = x^2 - 3x - 4", size=60, color=LAV).move_to([0, 1.5, 0])
        self.play(Write(p), run_time=1.0)
        self.at(2)
        e = mt(r"p(2) = 2^2 - 3 \times 2 - 4 = 4 - 6 - 4 = ", r"-6", size=50).move_to([0, 0.1, 0])
        e[1].set_color(AMBER)
        self.play(Write(e), run_time=2.2)
        self.at(3)
        e2 = mt(r"p(0) = 0 - 0 - 4 = ", r"-4", size=50).next_to(e, DOWN, buff=0.4)
        e2[1].set_color(AMBER)
        self.play(Write(e2), run_time=1.2)
        note = T_(r"$p(k)$ = the value of $p(x)$ at $x = k$", 34, TEAL).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S10 zeroes
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        p = mt(r"p(x) = x^2 - 3x - 4", size=54, color=LAV).to_edge(UP, buff=0.95)
        self.add(p)
        e1 = mt(r"p(-1) = 1 + 3 - 4 = ", r"0", size=50).move_to([0, 1.3, 0])
        e1[1].set_color(TEAL)
        self.play(Write(e1), run_time=1.4)
        self.play(Flash(e1[1], color=TEAL), run_time=0.5)
        self.at(1)
        e2 = mt(r"p(4) = 16 - 12 - 4 = ", r"0", size=50).next_to(e1, DOWN, buff=0.4)
        e2[1].set_color(TEAL)
        self.play(Write(e2), run_time=1.4)
        self.play(Flash(e2[1], color=TEAL), run_time=0.5)
        self.at(2)
        d = boxed(T_(r"$k$ is a \textbf{zero} of $p(x)$ if $p(k) = 0$", 40), TEAL).move_to([0, -1.2, 0])
        self.play(FadeIn(d, scale=0.95), run_time=0.8)
        self.at(3)
        z = VGroup(tx("zeroes:", 30, MUTED), chip("−1", TEAL, 30), chip("4", TEAL, 30)).arrange(RIGHT, buff=0.3)
        z.next_to(d, DOWN, buff=0.45)
        self.play(FadeIn(z, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S11 linear zero
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        h = tx("Zero of a linear polynomial", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        a = mt(r"2x + 3 = 0", size=56).move_to([-3.2, 1.2, 0])
        self.play(Write(a), run_time=0.8)
        self.at(1)
        b = mt(r"2k + 3 = 0 \;\Rightarrow\; k = -\dfrac{3}{2}", size=52, color=TEAL).next_to(a, DOWN, buff=0.4).align_to(a, LEFT)
        self.play(Write(b), run_time=1.2)
        nl = NumberLine(x_range=[-3, 2, 1], length=5.5, include_numbers=True, font_size=26, color=MUTED).move_to([3.3, 1.0, 0])
        dt = Dot(nl.n2p(-1.5), radius=0.12, color=TEAL)
        self.play(Create(nl), run_time=0.6)
        self.play(GrowFromCenter(dt), Flash(dt, color=TEAL), run_time=0.6)
        self.at(2)
        g = mt(r"\text{zero of } ax + b", "=", r"-\dfrac{b}{a}", "=", r"\dfrac{-(\text{constant term})}{\text{coefficient of } x}", size=46)
        g[2].set_color(AMBER)
        gb = boxed(g, AMBER, 0.35).move_to([0, -1.5, 0])
        self.play(FadeIn(gb, shift=UP * 0.2), run_time=1.0)
        src = tx("Textbook §2.1, p. 11", 18, MUTED).next_to(gb, DOWN, buff=0.15)
        self.play(FadeIn(src), run_time=0.3)
        self.at(3)
        self.play(Circumscribe(gb, color=LAV), run_time=1.2)
        self.finish()


# ------------------------------------------------------------------ S12 exam zeroes
class S12(Base):
    sid = "s12"

    def construct(self):
        self.backdrop()
        self.at(1)
        qc = qcard([r"Find the zeroes of the polynomial $P(x) = x^2 - 3$."], "SSLC 2019  ·  Q11  ·  1 mark", y=2.0)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(2)
        a = mt(r"x^2 - 3 = x^2 - (\sqrt{3})^2 = (x - \sqrt{3})(x + \sqrt{3})", size=48).move_to([0, 0.6, 0])
        self.play(Write(a), run_time=1.8)
        self.at(3)
        z = VGroup(tx("zeroes:", 30, MUTED), chip("√3", TEAL, 30), chip("−√3", TEAL, 30)).arrange(RIGHT, buff=0.3)
        z.next_to(a, DOWN, buff=0.45)
        n = tx("also Textbook Example 3", 20, LAV).next_to(z, RIGHT, buff=0.5)
        self.play(FadeIn(z, shift=UP * 0.2), FadeIn(n), run_time=0.7)
        self.at(4)
        q2 = VGroup(exam_badge("KSEAB LBA Question Bank · Unit 2 Q8", color=LAV),
                    T_(r"$p(x) = x^2 - 1$: \;\; $p(2) = 4 - 1 = $ \textbf{3}", 40)).arrange(RIGHT, buff=0.4)
        q2.to_edge(DOWN, buff=0.8)
        self.play(FadeIn(q2, shift=UP * 0.2), run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S13 practice
class S13(Base):
    sid = "s13"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"Write the degree of $5x^4 - x^6 + 2$.", "look for the highest power anywhere"),
                 (r"Write the degree of $x^2(x + 1)$.", "expand first"),
                 (r"Find the zero of $3x - 6$.", "−b / a"),
                 (r"For $p(x) = x^2 - 9x + 20$, find $p(0)$.", "put x = 0"),
                 (r"Check whether $2$ and $3$ are zeroes of $x^2 - 5x + 6$.", "find p(2) and p(3)")]
        ys = [1.7, 0.7, -0.3, -1.3, -2.3]
        for k, ((q, hint), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 34),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 20, AMBER)).arrange(RIGHT, buff=0.15)).arrange(RIGHT, buff=0.4)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=1.0)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.7)
        src = tx("ACE practice", 18, MUTED).to_edge(DOWN, buff=0.3)
        self.add(src)
        self.finish()


# ------------------------------------------------------------------ S14 recap
class S14(Base):
    sid = "s14"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Degree = highest power of $x$, wherever it is written.", AMBER),
               (r"Linear $1$ \;·\; quadratic $2$ \;·\; cubic $3$", LAV),
               (r"$k$ is a zero if $p(k) = 0$. \; Zero of $ax + b$ is $-\frac{b}{a}$.", TEAL)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 38)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.5, 0])
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Zeroes on a Graph", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.2, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
