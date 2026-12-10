from ace_style import *


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def proof_scene(scene, header_badges, question, lines, groups, size=36, top=1.35):
    """header_badges: list of (text, color). lines: list of tex strings (or (tex, color)).
    groups: list of (mark, [indices])."""
    hb = VGroup(*[exam_badge(t, color=c) for t, c in header_badges]).arrange(RIGHT, buff=0.3)
    hb.move_to([0, 2.85, 0]).to_edge(LEFT, buff=0.9)
    scene.play(FadeIn(hb, shift=DOWN * 0.2), run_time=0.5)
    q = T_(question, 40).move_to([0, 2.15, 0])
    L = []
    for l in lines:
        if isinstance(l, tuple):
            L.append(T_(l[0], size, l[1]))
        else:
            L.append(T_(l, size))
    col = VGroup(*L).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    col.next_to([0, top, 0], DOWN, buff=0).align_to([-5.6, 0, 0], LEFT)
    nums = VGroup(*[tx(str(i + 1), 20, MUTED, BOLD).next_to(L[i], LEFT, buff=0.25) for i in range(len(L))])
    first = True
    for mk, idx in groups:
        if mk is not None:
            scene.at(mk)
        if first:
            scene.play(Write(q), run_time=1.0)
            first = False
        for i in idx:
            scene.play(FadeIn(nums[i]), Write(L[i]), run_time=1.0)
    return hb, q, L


# ------------------------------------------------------------------ S1 frequency hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        h = tx("The most repeated question in Chapter 1", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        self.at(1)
        q = T_(r"Prove that $5 + \sqrt{3}$ is an irrational number.", 48).move_to([0, 1.6, 0])
        self.play(Write(q), run_time=1.2)
        self.at(2)
        data = [("2015", r"3+\sqrt5", 1), ("2016", r"2+\sqrt5", 1), ("2017", r"5-\sqrt3", 1), ("2018", r"2+\sqrt5", 1),
                ("2019", r"3+\sqrt5", 1), ("2020", r"\sqrt5", 2), ("2021", "", 0), ("2022", "", 0),
                ("2023", r"5+\sqrt3", 1), ("2024", r"3+\sqrt2", 1), ("2025", r"6+\sqrt2", 1), ("2026", r"5+\sqrt3", 1)]
        cols = VGroup()
        for yr, ex, k in data:
            c = {1: TEAL, 2: LAV, 0: "#2A3050"}[k]
            bar = RoundedRectangle(corner_radius=0.1, width=0.85, height=1.6 if k else 0.35, stroke_width=0,
                                   fill_color=c, fill_opacity=1)
            lab = mt(ex, size=26, color=BG).rotate(PI / 2) if ex else VGroup()
            if ex:
                lab.move_to(bar)
            y = tx(yr, 18, MUTED, SEMIBOLD)
            g = VGroup(bar, lab)
            col = VGroup(g, y)
            y.next_to(bar, DOWN, buff=0.12)
            cols.add(col)
        cols.arrange(RIGHT, buff=0.18, aligned_edge=DOWN).move_to([0, -0.7, 0])
        for col in cols:
            col[1].align_to(cols[0][1], DOWN)
        self.play(LaggedStart(*[GrowFromEdge(c[0], DOWN) for c in cols], lag_ratio=0.25),
                  LaggedStart(*[FadeIn(c[1]) for c in cols], lag_ratio=0.25), run_time=9.0)
        self.at(3)
        cnt = VGroup(tx("10", 70, AMBER, HEAVY), tx("of the last 12 papers", 30, INK, SEMIBOLD)).arrange(RIGHT, buff=0.3)
        cnt.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(cnt, scale=1.2), run_time=0.8)
        self.at(4)
        self.clear_stage(0.6)
        t = VGroup(tx("Proving Numbers", 76, INK, BOLD), tx("Irrational", 76, INK, BOLD)).arrange(DOWN, buff=0.1)
        t[1].set_color_by_gradient(CORAL, AMBER)
        t.move_to([0, 0.6, 0])
        sub = chip("Chapter 1  ·  Real Numbers  ·  Video 6", TEAL, 26).next_to(t, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S2 key idea
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("The key idea", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        club = Ellipse(width=6.0, height=3.6, color=TEAL, stroke_width=4, fill_color="#123B48", fill_opacity=0.6) \
            .move_to([-3.2, -0.3, 0])
        cl = tx("RATIONAL club", 24, TEAL, BOLD).next_to(club, UP, buff=0.1)
        mem = VGroup(*[mt(s, size=40) for s in ("5", r"-\tfrac{2}{3}", "0.75", r"\tfrac{a}{b}")])
        for m, p in zip(mem, [[-4.6, 0.4], [-2.2, 0.6], [-4.0, -1.1], [-2.0, -0.9]]):
            m.move_to([p[0], p[1], 0])
        ops = mt(r"+\;\;-\;\;\times\;\;\div", size=40, color=AMBER).move_to(club.get_center())
        self.play(Create(club), FadeIn(cl), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(m, scale=0.6) for m in mem], lag_ratio=0.2), FadeIn(ops), run_time=1.4)
        ins = tx("always stays inside", 22, MUTED).next_to(club, DOWN, buff=0.15)
        self.play(FadeIn(ins), run_time=0.4)
        self.at(2)
        e1 = mt(r"5 + \sqrt{3}", "=", r"r", size=50).move_to([3.0, 1.2, 0])
        e1[2].set_color(TEAL)
        tag = tx("suppose rational", 22, TEAL).next_to(e1, UP, buff=0.15)
        self.play(Write(e1), FadeIn(tag), run_time=1.0)
        e2 = mt(r"\sqrt{3}", "=", r"r - 5", size=50).next_to(e1, DOWN, buff=0.5)
        e2[2].set_color(TEAL)
        self.play(TransformMatchingTex(e1.copy(), e2), run_time=1.2)
        self.at(3)
        arrow = Arrow(e2.get_left() + LEFT * 0.1, club.get_right() + LEFT * 0.3, color=TEAL, buff=0.1)
        lab = tx("would be rational!", 24, TEAL, SEMIBOLD).next_to(e2, DOWN, buff=0.3)
        self.play(GrowArrow(arrow), FadeIn(lab), run_time=0.8)
        self.at(4)
        x = cross_mark(CORAL, 0.5).move_to(e2[0])
        imp = chip("but √3 is irrational  →  impossible", CORAL, 24).next_to(lab, DOWN, buff=0.3)
        self.play(Create(x), FadeIn(imp, shift=UP * 0.2), run_time=0.8)
        self.at(5)
        tr = boxed(tx("Isolate the root  →  show it would be rational  →  contradiction", 28, INK, SEMIBOLD), AMBER)
        tr.to_edge(DOWN, buff=0.3)
        self.play(FadeIn(tr, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S3 Example 6 / 2017
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        proof_scene(self, [("Textbook  ·  Example 6", LAV), ("SSLC 2017  ·  Q17  ·  2 marks", CORAL)],
                    r"Show that $5 - \sqrt{3}$ is irrational.",
                    [r"Assume, to the contrary, that $5 - \sqrt{3}$ is rational.",
                     r"$5 - \sqrt{3} = \dfrac{a}{b}$, \; $a, b$ coprime, $b \neq 0$",
                     r"$\sqrt{3} = 5 - \dfrac{a}{b} = \dfrac{5b - a}{b}$",
                     r"$a, b$ integers $\Rightarrow \dfrac{5b - a}{b}$ is rational $\Rightarrow \sqrt{3}$ is rational",
                     (r"This contradicts the fact that $\sqrt{3}$ is irrational.", CORAL),
                     (r"$\therefore\; 5 - \sqrt{3}$ is irrational.", TEAL)],
                    [(0, []), (1, [0]), (2, [1]), (3, [2]), (4, [3]), (5, [4]), (6, [5])])
        self.finish()


# ------------------------------------------------------------------ S4 2026 Q17
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        _, _, L = proof_scene(self, [("SSLC 2026  ·  Q17  ·  2 marks", CORAL), ("also SSLC 2023  ·  Q17", CORAL)],
                              r"Prove that $5 + \sqrt{3}$ is an irrational number.",
                              [r"Assume, to the contrary, that $5 + \sqrt{3}$ is rational.",
                               r"$5 + \sqrt{3} = \dfrac{a}{b}$, \; $a, b$ coprime, $b \neq 0$",
                               r"$\sqrt{3} = \dfrac{a}{b} - 5 = \dfrac{a - 5b}{b}$",
                               r"$a, b$ integers $\Rightarrow \dfrac{a - 5b}{b}$ is rational $\Rightarrow \sqrt{3}$ is rational",
                               (r"But $\sqrt{3}$ is irrational. Contradiction.", CORAL),
                               (r"$\therefore\; 5 + \sqrt{3}$ is an irrational number.", TEAL)],
                              [(0, []), (1, []), (2, [0, 1]), (3, [2]), (4, [3]), (5, [4]), (6, [5])])
        m = chip("full 2-mark answer", TEAL, 24).next_to(L[5], RIGHT, buff=0.5)
        self.play(GrowFromCenter(m), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S5 Example 7
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        proof_scene(self, [("Textbook  ·  Example 7", LAV)], r"Show that $3\sqrt{2}$ is irrational.",
                    [r"Assume, to the contrary, $3\sqrt{2} = \dfrac{a}{b}$, \; $a, b$ coprime, $b \neq 0$",
                     r"$\sqrt{2} = \dfrac{a}{3b}$",
                     r"$3, a, b$ integers $\Rightarrow \dfrac{a}{3b}$ is rational $\Rightarrow \sqrt{2}$ is rational",
                     (r"But $\sqrt{2}$ is irrational. Contradiction.", CORAL),
                     (r"$\therefore\; 3\sqrt{2}$ is irrational.", TEAL)],
                    [(0, []), (1, [0]), (2, [1]), (3, [2]), (4, [3, 4])])
        self.finish()


# ------------------------------------------------------------------ S6 Ex 1.2 Q2
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        proof_scene(self, [("Textbook  ·  Exercise 1.2  Q2", LAV)], r"Prove that $3 + 2\sqrt{5}$ is irrational.",
                    [r"Assume $3 + 2\sqrt{5} = \dfrac{a}{b}$, \; $a, b$ coprime, $b \neq 0$",
                     r"$2\sqrt{5} = \dfrac{a}{b} - 3 = \dfrac{a - 3b}{b}$",
                     r"$\sqrt{5} = \dfrac{a - 3b}{2b}$ \; is rational $\Rightarrow \sqrt{5}$ is rational",
                     (r"But $\sqrt{5}$ is irrational. Contradiction.", CORAL),
                     (r"$\therefore\; 3 + 2\sqrt{5}$ is irrational.", TEAL)],
                    [(0, []), (1, [0]), (2, [1]), (3, [2]), (4, [3, 4])])
        self.finish()


# ------------------------------------------------------------------ S7 1/sqrt2
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        proof_scene(self, [("Textbook  ·  Exercise 1.2  Q3 (i)", LAV)], r"Prove that $\dfrac{1}{\sqrt{2}}$ is irrational.",
                    [r"Assume $\dfrac{1}{\sqrt{2}} = \dfrac{a}{b}$, \; $a, b$ coprime, $b \neq 0$ (and $a \neq 0$)",
                     r"$\sqrt{2} = \dfrac{b}{a}$",
                     r"$a, b$ integers, $a \neq 0 \Rightarrow \dfrac{b}{a}$ is rational $\Rightarrow \sqrt{2}$ is rational",
                     (r"But $\sqrt{2}$ is irrational. Contradiction.", CORAL),
                     (r"$\therefore\; \dfrac{1}{\sqrt{2}}$ is irrational.", TEAL)],
                    [(0, []), (1, [0]), (2, [1]), (3, [2]), (4, [3, 4])], top=1.25)
        self.finish()


# ------------------------------------------------------------------ S8 MQP-4 2 - sqrt5
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        _, _, L = proof_scene(self, [("KSEAB Model Question Paper 4 (2026-27)  ·  Q21", LAV)],
                              r"Prove that $2 - \sqrt{5}$ is an irrational number.",
                              [r"Assume $2 - \sqrt{5} = \dfrac{a}{b}$, \; $a, b$ coprime, $b \neq 0$",
                               r"$\sqrt{5} = 2 - \dfrac{a}{b} = \dfrac{2b - a}{b}$",
                               r"$\dfrac{2b - a}{b}$ is rational $\Rightarrow \sqrt{5}$ is rational",
                               (r"But $\sqrt{5}$ is irrational. Contradiction.", CORAL),
                               (r"$\therefore\; 2 - \sqrt{5}$ is irrational.", TEAL)],
                              [(0, []), (1, [0]), (2, [1]), (3, [2, 3, 4])])
        self.at(4)
        tip = VGroup(chip("SIGNS", AMBER, 22), T_(r"move $\sqrt{5}$ to one side, everything else to the other", 32)) \
            .arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(tip, shift=UP * 0.2), Indicate(L[1], color=AMBER), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S9 template
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = tx("The 5-line template", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        items = [r"Assume, to the contrary, that the number is rational.",
                 r"Write it $= \dfrac{a}{b}$, with $a, b$ coprime and $b \neq 0$.",
                 r"Rearrange so that $\sqrt{q}$ is alone on one side.",
                 r"The other side is rational ($a, b$ integers), so $\sqrt{q}$ is rational.",
                 r"Contradiction with $\sqrt{q}$ irrational. Hence the number is irrational."]
        rows = VGroup()
        for k, s in enumerate(items):
            rows.add(VGroup(chip(f"Line {k + 1}", TEAL, 22), T_(s, 34)).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 0.35, 0])
        for k in range(5):
            self.at(k + 1)
            self.play(FadeIn(rows[k], shift=RIGHT * 0.3), run_time=0.6)
        self.at(6)
        mk = VGroup(chip("AVOID", CORAL, 22), tx("missing b ≠ 0   ·   sign errors   ·   no final conclusion", 26, CORAL))
        mk.arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(mk, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S10 practice
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"$3 + \sqrt{2}$", "SSLC 2024 · Q17"), (r"$6 + \sqrt{2}$", "SSLC 2025 · Q18"),
                 (r"$3 + \sqrt{5}$", "SSLC 2015 · Q15,  2019 · Q22"), (r"$2 + \sqrt{5}$", "SSLC 2016 · Q16,  2018 · Q18"),
                 (r"$7 + \sqrt{5}$", "Model Paper 1 (2026-27) · Q18"), (r"$4 + \sqrt{3}$", "Model Paper 3 (2026-27) · Q17"),
                 (r"$7\sqrt{5}$", "Textbook · Exercise 1.2 Q3 (ii)")]
        cards = VGroup()
        for e, src in items:
            c = VGroup(T_(r"Prove " + e + " is irrational", 34), tx(src, 18, MUTED)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            cards.add(boxed(c, TEAL if "SSLC" in src else LAV, 0.22))
        cards.arrange_in_grid(4, 2, buff=(0.4, 0.25), col_alignments="ll").move_to([0, -0.5, 0])
        groups = [(1, [0]), (2, [1]), (3, [2, 3]), (4, [4, 5]), (5, [6])]
        for mk, idx in groups:
            self.at(mk)
            self.play(*[FadeIn(cards[i], shift=UP * 0.2) for i in idx], run_time=0.6)
        hint = chip("Hint: use the 5-line template", AMBER, 22).next_to(cards[6], RIGHT, buff=0.6)
        self.play(FadeIn(hint), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S11 chapter wrap
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        h = tx("Chapter 1 complete", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        self.at(1)
        vids = ["Fundamental Theorem of Arithmetic", "HCF and LCM by Prime Factorisation", "HCF × LCM = a × b",
                "HCF and LCM Word Problems", "Why √2 Is Irrational", "Proving Numbers Irrational"]
        rows = VGroup(*[VGroup(chip(f"{k + 1}", TEAL, 20), tx(v, 26, INK, MEDIUM), tick_mark(TEAL, 0.25))
                        .arrange(RIGHT, buff=0.3) for k, v in enumerate(vids)])
        rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-2.3, -0.2, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.25), run_time=3.0)
        self.at(2)
        bp = VGroup(tx("Board weight", 24, MUTED, SEMIBOLD), tx("5 marks", 56, AMBER, HEAVY),
                    tx("1 × 1-mark  +  2 × 2-mark", 24, INK)).arrange(DOWN, buff=0.15)
        bpb = boxed(bp, AMBER, 0.35).move_to([4.4, -0.2, 0])
        src = tx("KSEAB blueprint 2026-27", 16, MUTED).next_to(bpb, DOWN, buff=0.12)
        self.play(FadeIn(bpb, shift=LEFT * 0.2), FadeIn(src), run_time=0.8)
        self.at(3)
        nx = chip("NEXT  ·  Chapter 2  Polynomials", LAV, 28).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.at(4)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
