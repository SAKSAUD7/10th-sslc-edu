from ace_style import *


def ring(m, color, buff=0.1):
    return SurroundingRectangle(m, color=color, buff=buff, corner_radius=0.12, stroke_width=4)


def table_solve(scene, nums, primes, exps, center, marks_hcf=None, marks_lcm=None, hcf_tex=None, lcm_tex=None,
                res_x=3.6, size=40, cw=1.5):
    """Animate min/max picking. Returns created mobjects."""
    t = ptable(nums, primes, exps, center=center, size=size, cw=cw)
    return t


def show_table(scene, t, rt=1.2):
    scene.play(FadeIn(t["bg"]), Create(t["lines"]), run_time=0.5)
    scene.play(LaggedStart(*[GrowFromCenter(h) for h in t["head"]], lag_ratio=0.15),
               LaggedStart(*[FadeIn(l, shift=RIGHT * 0.2) for l in t["labels"]], lag_ratio=0.15), run_time=0.8)
    scene.play(LaggedStart(*[FadeIn(c, scale=0.7) for r in t["cells"] for c in r], lag_ratio=0.06), run_time=rt)


def pick(scene, t, exps, mode, color):
    """mode 'min' (common primes only) or 'max'. Returns rings and list of chosen (j, e)."""
    rings = VGroup()
    chosen = []
    crosses = VGroup()
    nc = len(exps[0])
    for j in range(nc):
        col = [exps[i][j] for i in range(len(exps))]
        if mode == "min":
            if min(col) == 0:
                crosses.add(cross_mark(CORAL, 0.28).move_to(t["head"][j]))
                continue
            e = min(col)
        else:
            e = max(col)
        i = col.index(e)
        rings.add(ring(t["cells"][i][j], color))
        chosen.append((j, e))
    anims = [Create(r) for r in rings] + [Create(c) for c in crosses]
    scene.play(LaggedStart(*anims, lag_ratio=0.3), run_time=1.2)
    return rings, crosses, chosen


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        u = 0.42
        p1 = RoundedRectangle(corner_radius=0.08, width=12 * u, height=0.5, stroke_width=0, fill_color="#B07A4A",
                              fill_opacity=1).move_to([-2.0, 1.6, 0], aligned_edge=LEFT).shift(LEFT * 3)
        p2 = RoundedRectangle(corner_radius=0.08, width=18 * u, height=0.5, stroke_width=0, fill_color="#C68B57",
                              fill_opacity=1).next_to(p1, DOWN, buff=0.6, aligned_edge=LEFT)
        l1 = tx("12 ft", 26, INK, SEMIBOLD).next_to(p1, LEFT, buff=0.3)
        l2 = tx("18 ft", 26, INK, SEMIBOLD).next_to(p2, LEFT, buff=0.3)
        self.play(GrowFromEdge(p1, LEFT), GrowFromEdge(p2, LEFT), FadeIn(l1), FadeIn(l2), run_time=1.2)
        self.at(1)
        q = tx("longest equal pieces, nothing left over?", 28, MUTED).next_to(p2, DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(FadeIn(q), run_time=0.6)
        self.at(2)
        cuts = VGroup()
        for p, n in ((p1, 2), (p2, 3)):
            for k in range(1, n):
                x = p.get_left()[0] + k * 6 * u
                cuts.add(DashedLine([x, p.get_top()[1] + 0.15, 0], [x, p.get_bottom()[1] - 0.15, 0], color=AMBER,
                                    stroke_width=4))
        self.play(LaggedStart(*[Create(c) for c in cuts], lag_ratio=0.3), run_time=1.0)
        labs = VGroup()
        for p, n in ((p1, 2), (p2, 3)):
            for k in range(n):
                labs.add(tx("6", 22, BG, BOLD).move_to([p.get_left()[0] + (k + 0.5) * 6 * u, p.get_center()[1], 0]))
        self.play(FadeIn(labs), run_time=0.5)
        hc = chip("HCF = 6", TEAL, 30).next_to(p2, RIGHT, buff=0.6).shift(UP * 0.55)
        self.play(GrowFromCenter(hc), run_time=0.5)
        self.at(3)
        self.play(*[FadeOut(m) for m in (p1, p2, l1, l2, q, cuts, labs, hc)], run_time=0.6)
        nl = NumberLine(x_range=[0, 36, 6], length=11, include_numbers=True, font_size=28,
                        color=MUTED).move_to([0, -0.6, 0])
        self.play(Create(nl), run_time=1.0)
        r1 = tx("every 12 min", 24, TEAL, SEMIBOLD).move_to([-3.5, 1.6, 0])
        r2 = tx("every 18 min", 24, LAV, SEMIBOLD).move_to([-3.5, -2.4, 0])
        arcs1 = VGroup(*[ArcBetweenPoints(nl.n2p(a), nl.n2p(a + 12), angle=-PI / 2, color=TEAL, stroke_width=5)
                         for a in (0, 12, 24)])
        arcs2 = VGroup(*[ArcBetweenPoints(nl.n2p(a), nl.n2p(a + 18), angle=PI / 2, color=LAV, stroke_width=5)
                         for a in (0, 18)])
        self.play(FadeIn(r1), LaggedStart(*[Create(a) for a in arcs1], lag_ratio=0.5), run_time=1.6)
        self.play(FadeIn(r2), LaggedStart(*[Create(a) for a in arcs2], lag_ratio=0.5), run_time=1.3)
        self.at(4)
        d = Dot(nl.n2p(36), radius=0.16, color=AMBER)
        lc = chip("LCM = 36", AMBER, 30).next_to(d, UP, buff=1.6)
        self.play(GrowFromCenter(d), Flash(d, color=AMBER), run_time=0.8)
        self.play(GrowFromCenter(lc), run_time=0.5)
        self.at(5)
        self.clear_stage(0.6)
        title = tx("HCF and LCM", 84, INK, BOLD).move_to([0, 0.8, 0])
        t2 = tx("by Prime Factorisation", 48, INK, SEMIBOLD).next_to(title, DOWN, buff=0.2)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 1  ·  Real Numbers  ·  Video 2", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(title, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S2 meaning
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("What do HCF and LCM mean?", 40, INK, BOLD).to_edge(UP, buff=0.95)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)

        def chips(vals, hl, col):
            g = VGroup()
            for v in vals:
                c = chip(str(v), PANEL2 if v not in hl else col, 26, INK if v not in hl else BG)
                g.add(c)
            return g.arrange(RIGHT, buff=0.18)

        self.at(1)
        f12 = chips([1, 2, 3, 4, 6, 12], [], TEAL)
        f18 = chips([1, 2, 3, 6, 9, 18], [], TEAL)
        L1 = tx("Factors of 12", 26, MUTED).move_to([-4.6, 1.75, 0])
        L2 = tx("Factors of 18", 26, MUTED).move_to([-4.6, 1.1, 0])
        f12.next_to(L1, RIGHT, buff=0.5)
        f18.next_to(L2, RIGHT, buff=0.5).align_to(f12, LEFT)
        self.play(FadeIn(L1), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in f12], lag_ratio=0.1), run_time=1.2)
        self.at(2)
        self.play(FadeIn(L2), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in f18], lag_ratio=0.1), run_time=1.2)
        self.at(3)
        com12 = [0, 1, 2, 4]
        com18 = [0, 1, 2, 3]
        self.play(*[f12[i][0].animate.set_fill(TEAL) for i in com12], *[f12[i][1].animate.set_color(BG) for i in com12],
                  *[f18[i][0].animate.set_fill(TEAL) for i in com18], *[f18[i][1].animate.set_color(BG) for i in com18],
                  run_time=0.8)
        self.play(Indicate(f12[4], color=AMBER, scale_factor=1.35), Indicate(f18[3], color=AMBER, scale_factor=1.35),
                  run_time=0.9)
        self.at(4)
        hb = VGroup(tx("Highest Common Factor", 30, TEAL, BOLD), mt("= 6", size=44, color=TEAL)).arrange(RIGHT, buff=0.3)
        hb.next_to(f18, DOWN, buff=0.3).align_to(f18, LEFT)
        self.play(FadeIn(hb, shift=LEFT * 0.2), run_time=0.7)
        self.at(5)
        M1 = tx("Multiples of 12", 26, MUTED).move_to([-4.5, -0.75, 0])
        M2 = tx("Multiples of 18", 26, MUTED).move_to([-4.5, -1.4, 0])
        m12 = chips([12, 24, 36, 48, 60, 72], [], AMBER).next_to(M1, RIGHT, buff=0.5)
        m18 = chips([18, 36, 54, 72], [], AMBER).next_to(M2, RIGHT, buff=0.5).align_to(m12, LEFT)
        self.play(FadeIn(M1), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in m12], lag_ratio=0.1), run_time=1.2)
        self.at(6)
        self.play(FadeIn(M2), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in m18], lag_ratio=0.1), run_time=1.0)
        self.at(7)
        self.play(m12[2][0].animate.set_fill(AMBER), m12[2][1].animate.set_color(BG),
                  m18[1][0].animate.set_fill(AMBER), m18[1][1].animate.set_color(BG), run_time=0.6)
        lb = VGroup(tx("Least Common Multiple", 30, AMBER, BOLD), mt("= 36", size=44, color=AMBER)).arrange(RIGHT, buff=0.3)
        lb.next_to(m18, DOWN, buff=0.3).align_to(m12, LEFT)
        self.play(FadeIn(lb, shift=LEFT * 0.2), run_time=0.7)
        self.at(8)
        slow = chip("listing is slow for big numbers  →  use primes", CORAL, 24).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(slow, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S3 the rule
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        h = tx("The prime factorisation method", 40, INK, BOLD).to_edge(UP, buff=0.95)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        self.at(1)
        a = mt("12", "=", r"2^2 \times 3", size=50).move_to([-3.6, 1.5, 0])
        b = mt("18", "=", r"2 \times 3^2", size=50).move_to([3.0, 1.5, 0])
        self.play(Write(a), run_time=0.9)
        self.play(Write(b), run_time=0.9)
        self.at(2)
        exps = [[2, 1], [1, 2]]
        t = ptable([12, 18], [2, 3], exps, center=(-4.0, -0.5, 0), size=42, cw=1.5)
        show_table(self, t, 1.0)
        self.at(3)
        rule1 = VGroup(chip("HCF", TEAL, 26), tx("smallest power of each common prime", 24, INK)).arrange(RIGHT, buff=0.3)
        rule1.move_to([0, 0.4, 0]).align_to([-1.2, 0, 0], LEFT)
        self.play(FadeIn(rule1, shift=LEFT * 0.2), run_time=0.7)
        self.at(4)
        r_h, _, _ = pick(self, t, exps, "min", TEAL)
        self.at(5)
        hres = mt(r"\text{HCF} = 2^1 \times 3^1 = 6", size=46, color=TEAL).next_to(rule1, DOWN, buff=0.35)
        self.play(Write(hres), run_time=1.0)
        self.at(6)
        rule2 = VGroup(chip("LCM", AMBER, 26), tx("greatest power of every prime", 24, INK)).arrange(RIGHT, buff=0.3)
        rule2.next_to(hres, DOWN, buff=0.6).align_to(rule1, LEFT)
        self.play(FadeOut(r_h), FadeIn(rule2, shift=LEFT * 0.2), run_time=0.7)
        self.at(7)
        r_l, _, _ = pick(self, t, exps, "max", AMBER)
        self.at(8)
        lres = mt(r"\text{LCM} = 2^2 \times 3^2 = 36", size=46, color=AMBER).next_to(rule2, DOWN, buff=0.35)
        self.play(Write(lres), run_time=1.0)
        self.at(9)
        self.clear_stage(0.5)
        box = VGroup(
            VGroup(chip("HCF", TEAL, 32), tx("product of the SMALLEST power of each common prime factor", 26, INK)).arrange(RIGHT, buff=0.35),
            VGroup(chip("LCM", AMBER, 32), tx("product of the GREATEST power of each prime factor involved", 26, INK)).arrange(RIGHT, buff=0.35),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        bb = boxed(box, LAV, 0.5).move_to([0, 0, 0])
        src = tx("Textbook §1.2, p. 4", 20, MUTED).next_to(bb, DOWN, buff=0.2)
        self.play(FadeIn(bb, scale=0.95), FadeIn(src), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S4 Example 2
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the LCM and HCF of $6$ and $20$ by the prime factorisation method."],
                   "Textbook  ·  Example 2", y=2.05, bcolor=LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        exps = [[1, 1, 0], [2, 0, 1]]
        t = ptable([6, 20], [2, 3, 5], exps, center=(-3.0, -0.6, 0))
        f = VGroup(mt(r"6 = 2 \times 3", size=42), mt(r"20 = 2^2 \times 5", size=42)).arrange(DOWN, buff=0.3,
                                                                                          aligned_edge=LEFT)
        f.move_to([3.0, 0.5, 0]).align_to([0.6, 0, 0], LEFT)
        self.play(Write(f), run_time=1.2)
        show_table(self, t, 0.9)
        self.at(2)
        pick(self, t, exps, "min", TEAL)
        hr = mt(r"\text{HCF}(6,20) = 2^1 = 2", size=44, color=TEAL).move_to([3.0, -0.9, 0]).align_to([0.6, 0, 0], LEFT)
        self.play(Write(hr), run_time=0.9)
        self.at(3)
        pick(self, t, exps, "max", AMBER)
        lr = mt(r"\text{LCM}(6,20) = 2^2 \times 3 \times 5 = 60", size=44, color=AMBER).next_to(hr, DOWN, buff=0.4)
        lr.align_to(hr, LEFT)
        self.play(Write(lr), run_time=1.1)
        self.finish()


# ------------------------------------------------------------------ S5 Example 4 (three numbers)
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the HCF and LCM of $6$, $72$ and $120$, using the prime", r"factorisation method."],
                   "Textbook  ·  Example 4", y=1.85, bcolor=LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        exps = [[1, 1, 0], [3, 2, 0], [3, 1, 1]]
        t = ptable([6, 72, 120], [2, 3, 5], exps, center=(-3.4, -0.65, 0))
        show_table(self, t, 1.6)
        self.at(2)
        _, cr, _ = pick(self, t, exps, "min", TEAL)
        hr = mt(r"\text{HCF} = 2^1 \times 3^1 = 6", size=46, color=TEAL).move_to([3.3, 0.3, 0]).align_to([0.5, 0, 0], LEFT)
        self.play(Write(hr), run_time=0.9)
        self.at(3)
        note = tx("5 is not common  →  left out", 26, CORAL, SEMIBOLD).next_to(hr, DOWN, buff=0.3).align_to(hr, LEFT)
        self.play(FadeIn(note), Indicate(t["head"][2], color=CORAL), run_time=0.9)
        self.at(4)
        pick(self, t, exps, "max", AMBER)
        lr = mt(r"\text{LCM} = 2^3 \times 3^2 \times 5 = 360", size=46, color=AMBER).next_to(note, DOWN, buff=0.4).align_to(hr, LEFT)
        self.play(Write(lr), run_time=1.1)
        self.at(5)
        w = VGroup(chip("Remark", CORAL, 22),
                   mt(r"6 \times 72 \times 120 \neq \text{HCF} \times \text{LCM}", size=40, color=INK)).arrange(RIGHT, buff=0.3)
        w2 = tx("(51840 vs 2160)  ·  the product rule is only for TWO numbers", 22, MUTED)
        wg = VGroup(w, w2).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(wg, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S6 exam intro
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        rows = [("SSLC 2018", "HCF of 14 and 21", "1 mark"), ("SSLC 2025", "LCM of 2 and 3", "MCQ"),
                ("SSLC 2026", "HCF of 135 and 75, then LCM with 20", "2 marks"),
                ("Model paper 2026-27", "LCM and HCF of 72 and 120", "2 marks")]
        g = VGroup()
        for a, b, c in rows:
            r = VGroup(chip(a, CORAL if "SSLC" in a else LAV, 22), tx(b, 28, INK), tx(c, 22, MUTED))
            r[1].next_to(r[0], RIGHT, buff=0.35)
            r[2].next_to(r[1], RIGHT, buff=0.3)
            g.add(r)
        g.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, 0, 0])
        h = tx("Board exam questions", 42, INK, BOLD).next_to(g, UP, buff=0.5)
        self.play(FadeIn(h, shift=DOWN * 0.2), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in g], lag_ratio=0.25),
                  run_time=2.2)
        self.finish()


# ------------------------------------------------------------------ S7 2018 Q9
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the HCF of $14$ and $21$."], "SSLC 2018  ·  Q9  ·  1 mark", y=2.05)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        a = mt("14", "=", "2", r"\times", "7", size=60).move_to([-2.6, 0.2, 0])
        b = mt("21", "=", "3", r"\times", "7", size=60).next_to(a, DOWN, buff=0.5)
        self.play(Write(a), run_time=0.8)
        self.play(Write(b), run_time=0.8)
        self.at(2)
        self.play(a[4].animate.set_color(TEAL), b[4].animate.set_color(TEAL), run_time=0.4)
        self.play(Circumscribe(a[4], color=TEAL), Circumscribe(b[4], color=TEAL), run_time=0.8)
        ans = boxed(mt(r"\text{HCF}(14, 21) = 7", size=56, color=TEAL), TEAL).move_to([3.0, -0.35, 0])
        self.play(FadeIn(ans, scale=0.9), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S8 2025 Q1
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        qc = qcard([r"LCM of $2$ and $3$ is", r"(A) $2$ \qquad (B) $3$ \qquad (C) $5$ \qquad (D) $6$"],
                   "SSLC 2025  ·  Q1  ·  MCQ", y=1.85)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        ps = VGroup(pnode(2, 40), pnode(3, 40)).arrange(RIGHT, buff=1.2).move_to([-3.0, -0.6, 0])
        t = tx("no common prime", 24, MUTED).next_to(ps, DOWN, buff=0.3)
        self.play(GrowFromCenter(ps[0]), GrowFromCenter(ps[1]), FadeIn(t), run_time=0.8)
        self.at(2)
        ans = boxed(mt(r"\text{LCM} = 2 \times 3 = 6", size=52, color=AMBER), AMBER).move_to([2.6, -0.4, 0])
        self.play(FadeIn(ans, scale=0.9), run_time=0.6)
        opt = chip("Answer: (D) 6", TEAL, 28).next_to(ans, DOWN, buff=0.35)
        self.play(GrowFromCenter(opt), run_time=0.5)
        self.at(3)
        tip = VGroup(chip("TIP", LAV, 22), tx("two different primes p, q:   HCF = 1,   LCM = p × q", 28, INK)) \
            .arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S9 2026 Q22
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        self.play(FadeIn(exam_badge("SSLC 2026  ·  Q22  ·  2 marks").move_to([-4.2, 2.85, 0]), shift=DOWN * 0.2),
                  run_time=0.5)
        self.at(1)
        qc = qcard([r"Find the HCF of $135$ and $75$ by prime factorisation method and then",
                    r"find the LCM of HCF $(135, 75)$ and $20$."], "", y=1.75, size=34)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=0.9)
        self.at(2)
        s1 = chip("Step 1", TEAL, 22).move_to([-5.6, 0.5, 0])
        a = mt("135", "=", r"3^3 \times 5", size=46).next_to(s1, RIGHT, buff=0.4)
        self.play(FadeIn(s1), Write(a), run_time=1.0)
        self.at(3)
        b = mt("75", "=", r"3 \times 5^2", size=46).next_to(a, DOWN, buff=0.25).align_to(a, LEFT)
        self.play(Write(b), run_time=0.9)
        self.at(4)
        h = mt(r"\text{HCF} = 3^1 \times 5^1 = 15", size=46, color=TEAL).next_to(b, DOWN, buff=0.3).align_to(a, LEFT)
        self.play(Write(h), run_time=1.0)
        self.at(5)
        s2 = chip("Step 2", AMBER, 22).move_to([0.9, 0.5, 0])
        c0 = mt(r"\text{LCM}(15, 20)", size=46).next_to(s2, RIGHT, buff=0.4)
        self.play(FadeIn(s2), Write(c0), run_time=0.9)
        self.at(6)
        c = VGroup(mt(r"15 = 3 \times 5", size=44), mt(r"20 = 2^2 \times 5", size=44)).arrange(DOWN, buff=0.25,
                                                                                            aligned_edge=LEFT)
        c.next_to(c0, DOWN, buff=0.25).align_to(c0, LEFT)
        self.play(Write(c), run_time=1.2)
        self.at(7)
        l = mt(r"\text{LCM} = 2^2 \times 3 \times 5 = 60", size=42, color=AMBER).next_to(c, DOWN, buff=0.3).align_to(c0, LEFT)
        self.play(Write(l), run_time=1.0)
        self.at(8)
        fin = VGroup(boxed(mt(r"\text{HCF} = 15", size=48, color=TEAL), TEAL),
                     boxed(mt(r"\text{LCM} = 60", size=48, color=AMBER), AMBER)).arrange(RIGHT, buff=0.8)
        fin.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(fin, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S10 MQP-1 72,120
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the L.C.M and H.C.F of $72$ and $120$ by prime factorization method."],
                   "KSEAB Model Question Paper 1 (2026-27)  ·  Q17", y=2.05, bcolor=LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        exps = [[3, 2, 0], [3, 1, 1]]
        t = ptable([72, 120], [2, 3, 5], exps, center=(-3.2, -0.55, 0))
        self.at(1)
        f = VGroup(mt(r"72 = 2^3 \times 3^2", size=42), mt(r"120 = 2^3 \times 3 \times 5", size=42)) \
            .arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.2, 0.6, 0]).align_to([0.6, 0, 0], LEFT)
        self.play(Write(f), run_time=1.2)
        show_table(self, t, 0.9)
        self.at(2)
        r1, c1, _ = pick(self, t, exps, "min", TEAL)
        hr = mt(r"\text{HCF} = 2^3 \times 3 = 24", size=44, color=TEAL).move_to([3.2, -0.8, 0]).align_to([0.6, 0, 0], LEFT)
        self.play(Write(hr), run_time=0.9)
        self.at(3)
        self.play(FadeOut(r1), FadeOut(c1), run_time=0.3)
        pick(self, t, exps, "max", AMBER)
        lr = mt(r"\text{LCM} = 2^3 \times 3^2 \times 5 = 360", size=44, color=AMBER).next_to(hr, DOWN, buff=0.35).align_to(hr, LEFT)
        self.play(Write(lr), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S11 17,23,29
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the LCM and HCF of $17$, $23$ and $29$ by applying the prime", r"factorisation method."],
                   "Textbook  ·  Exercise 1.1  Q3 (ii)", y=1.85, bcolor=LAV, size=34)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        ps = VGroup(pnode(17, 40), pnode(23, 40), pnode(29, 40)).arrange(RIGHT, buff=0.9).move_to([0, 0.35, 0])
        self.play(LaggedStart(*[GrowFromCenter(p) for p in ps], lag_ratio=0.2), run_time=1.0)
        lab = tx("all prime  ·  nothing in common", 26, MUTED).next_to(ps, DOWN, buff=0.3)
        self.play(FadeIn(lab), run_time=0.5)
        self.at(2)
        h = boxed(mt(r"\text{HCF} = 1", size=50, color=TEAL), TEAL).move_to([-3.4, -1.9, 0])
        self.play(FadeIn(h, scale=0.9), run_time=0.6)
        self.at(3)
        l = boxed(mt(r"\text{LCM} = 17 \times 23 \times 29 = 11339", size=46, color=AMBER), AMBER).move_to([2.4, -1.9, 0])
        self.play(FadeIn(l, scale=0.9), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S12 practice
class S12(Base):
    sid = "s12"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [
            (r"LCM and HCF of $12$, $15$ and $21$", "Textbook · Exercise 1.1 Q3 (i)", "3 is the only common prime"),
            (r"LCM and HCF of $8$, $9$ and $25$", "Textbook · Exercise 1.1 Q3 (iii)", "any common prime at all?"),
            (r"HCF and LCM of $68$ and $72$ by prime factorisation", "KSEAB Model Question Paper 3 (2026-27) · Q22",
             "68 = 2² × 17"),
            (r"HCF of the smallest composite number and the smallest prime number",
             "KSEAB LBA Question Bank (cited: September 2020)", "name the two numbers first"),
            (r"HCF of any two consecutive natural numbers", "KSEAB LBA Question Bank", "try 8 and 9, 14 and 15"),
        ]
        ys = [1.75, 0.7, -0.35, -1.4, -2.45]
        for k, ((q, src, hint), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            n = chip(str(k + 1), TEAL, 22)
            qt = Tex(q, font_size=32, color=INK)
            row = VGroup(n, qt).arrange(RIGHT, buff=0.3)
            s = tx(src, 17, MUTED)
            hn = VGroup(chip("Hint", AMBER, 16), tx(hint, 20, AMBER)).arrange(RIGHT, buff=0.15)
            sub = VGroup(s, hn).arrange(RIGHT, buff=0.4)
            sub.next_to(qt, DOWN, buff=0.08, aligned_edge=LEFT)
            g = VGroup(row, sub).move_to([0, y, 0]).to_edge(LEFT, buff=0.9)
            self.play(FadeIn(row, shift=RIGHT * 0.3), FadeIn(s), run_time=0.7)
            self.play(FadeIn(hn, shift=LEFT * 0.1), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S13 recap
class S13(Base):
    sid = "s13"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [("Write each number as a product of powers of primes.", LAV),
               ("HCF: smallest power of each COMMON prime.", TEAL),
               ("LCM: greatest power of EVERY prime involved.", AMBER)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, tx(s, 32, INK, MEDIUM)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.5, 0])
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("HCF × LCM = Product of the Numbers", 34, INK, SEMIBOLD)) \
            .arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.2, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
