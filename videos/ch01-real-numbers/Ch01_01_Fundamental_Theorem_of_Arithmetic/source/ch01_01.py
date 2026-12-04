from ace_style import *


def qcard(tex_lines, badge, width=11.5, y=1.55, size=36):
    """Question slip: exam badge + question text (LaTeX) in a card."""
    body = VGroup(*[Tex(l, font_size=size, color=INK) for l in tex_lines]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    c = card(max(width, body.width + 0.8), body.height + 0.8, LAV, PANEL)
    body.move_to(c)
    g = VGroup(c, body).move_to([0, y, 0])
    b = exam_badge(badge).next_to(g, UP, buff=0.18, aligned_edge=LEFT)
    return VGroup(b, g)


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)

        def atom(sym, col, r=0.55):
            c = Circle(radius=r, stroke_width=0, fill_color=col, fill_opacity=1)
            g = Circle(radius=r + 0.12, stroke_color=col, stroke_width=8, stroke_opacity=0.25)
            return VGroup(g, c, tx(sym, int(r * 52), BG, BOLD).move_to(c))

        O = atom("O", CORAL, 0.7)
        H1 = atom("H", INK, 0.45).move_to(O.get_center() + [-0.95, -0.7, 0])
        H2 = atom("H", INK, 0.45).move_to(O.get_center() + [0.95, -0.7, 0])
        water = VGroup(Line(O.get_center(), H1.get_center(), stroke_width=8, color=MUTED),
                       Line(O.get_center(), H2.get_center(), stroke_width=8, color=MUTED), O, H1, H2)
        water.move_to([-3.6, 0.4, 0])
        wl = tx("Water  =  H₂O", 30, INK, SEMIBOLD).next_to(water, DOWN, buff=0.5)
        Na = atom("Na", LAV, 0.6)
        Cl = atom("Cl", TEAL, 0.7).next_to(Na, RIGHT, buff=0.15)
        salt = VGroup(Na, Cl).move_to([3.4, 0.4, 0])
        sl = tx("Salt  =  NaCl", 30, INK, SEMIBOLD).next_to(salt, DOWN, buff=0.5)
        self.play(LaggedStart(GrowFromCenter(O), GrowFromCenter(H1), GrowFromCenter(H2), lag_ratio=0.2),
                  Create(water[0]), Create(water[1]), run_time=1.4)
        self.play(FadeIn(wl, shift=UP * 0.2), run_time=0.5)
        self.play(GrowFromCenter(Na), GrowFromCenter(Cl), run_time=0.9)
        self.play(FadeIn(sl, shift=UP * 0.2), run_time=0.5)
        self.at(1)
        self.play(*[FadeOut(m) for m in (water, wl, salt, sl)], run_time=0.6)
        sixty = node(60, size=60).scale(1.3).move_to([0, 0.9, 0])
        self.play(GrowFromCenter(sixty), run_time=0.6)
        parts = VGroup(*[pnode(p, 40) for p in (2, 2, 3, 5)]).arrange(RIGHT, buff=0.7).move_to([0, -1.2, 0])
        self.play(*[TransformFromCopy(sixty, p) for p in parts], run_time=1.2)
        eq = mt(r"60 = 2 \times 2 \times 3 \times 5", size=54).move_to([0, -2.6, 0])
        self.play(Write(eq), run_time=1.0)
        self.at(2)
        self.play(*[FadeOut(m) for m in (sixty, parts, eq)], run_time=0.6)
        self.at(3, -0.3)
        title = VGroup(tx("Fundamental Theorem", 72, INK, BOLD), tx("of Arithmetic", 72, INK, BOLD)) \
            .arrange(DOWN, buff=0.15).move_to([0, 0.5, 0])
        under = Line(LEFT * 4.8, RIGHT * 4.8, stroke_width=6).set_color([TEAL, LAV]).next_to(title, DOWN, buff=0.3)
        self.play(FadeIn(title, scale=0.92), Create(under), run_time=1.2)
        self.at(4)
        sub = chip("Chapter 1  ·  Real Numbers  ·  Video 1", TEAL, 26).next_to(under, DOWN, buff=0.5)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S2 primes vs composites
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        cells = VGroup()
        for n in range(1, 31):
            b = RoundedRectangle(corner_radius=0.12, width=0.82, height=0.72, stroke_color="#2A3563",
                                 stroke_width=2, fill_color=PANEL, fill_opacity=1)
            t = tx(str(n), 28, INK, SEMIBOLD).move_to(b)
            cells.add(VGroup(b, t))
        cells.arrange_in_grid(5, 6, buff=0.12).move_to([-3.1, -0.25, 0])
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in cells], lag_ratio=0.03), run_time=2.0)
        self.at(1)
        d1 = VGroup(chip("PRIME", AMBER, 24), tx("exactly 2 factors:", 28, INK),
                    tx("1 and the number itself", 28, INK)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        d1.move_to([2.4, 1.6, 0])
        self.play(FadeIn(d1, shift=LEFT * 0.3), run_time=0.8)
        self.at(2)
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        self.play(LaggedStart(*[c[0].animate.set_fill(AMBER, 1).set_stroke(AMBER) for i, c in enumerate(cells)
                                if (i + 1) in primes], lag_ratio=0.12),
                  LaggedStart(*[c[1].animate.set_color(BG) for i, c in enumerate(cells) if (i + 1) in primes],
                              lag_ratio=0.12), run_time=2.0)
        self.at(3)
        d2 = VGroup(chip("COMPOSITE", TEAL, 24), tx("more than 2 factors", 28, INK),
                    mt(r"12 = 1,\,2,\,3,\,4,\,6,\,12", size=36, color=MUTED)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        d2.move_to([2.2, -0.6, 0]).align_to(d1, LEFT)
        comps = [i for i in range(4, 31) if i not in primes]
        self.play(FadeIn(d2, shift=LEFT * 0.3),
                  LaggedStart(*[cells[i - 1][0].animate.set_stroke(TEAL, 3).set_fill("#123B48", 1) for i in comps],
                              lag_ratio=0.04), run_time=2.0)
        self.at(4)
        one = cells[0]
        self.play(one[0].animate.set_fill("#2A3050", 1).set_stroke(MUTED, 3), one[1].animate.set_color(MUTED),
                  run_time=0.6)
        d3 = VGroup(chip("1", MUTED, 24), tx("neither prime nor composite", 26, MUTED)).arrange(RIGHT, buff=0.25)
        d3.move_to([2.2, -2.4, 0]).align_to(d1, LEFT)
        self.play(Indicate(one, color=MUTED, scale_factor=1.3), FadeIn(d3, shift=LEFT * 0.3), run_time=1.0)
        self.at(5)
        two = cells[1]
        ring = SurroundingRectangle(two, color=AMBER, buff=0.08, corner_radius=0.14, stroke_width=5)
        lbl = tx("the only even prime", 24, AMBER, SEMIBOLD).next_to(cells, UP, buff=0.2).align_to(cells, LEFT)
        self.play(Create(ring), FadeIn(lbl), run_time=0.8)
        self.play(Indicate(two, color=AMBER, scale_factor=1.25), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S3 building numbers from primes
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        h = self.heading("Primes are building blocks", sub="multiply them, repeat them as often as you like")
        ps = VGroup(*[pnode(p, 40) for p in (2, 3, 7, 11, 23)]).arrange(RIGHT, buff=0.55).move_to([0, 1.3, 0])
        self.play(FadeIn(h[0], shift=DOWN * 0.2), run_time=0.6)
        self.play(LaggedStart(*[GrowFromCenter(p) for p in ps], lag_ratio=0.15), run_time=1.3)
        self.at(1)
        self.play(FadeIn(h[1]), run_time=0.6)
        self.play(*[p.animate.shift(UP * 0.12) for p in ps], rate_func=there_and_back, run_time=0.6)
        self.at(2)
        e1 = mt(r"7 \times 11 \times 23", "=", "1771", size=52)
        e1[2].set_color(TEAL)
        e1.move_to([0, -0.2, 0])
        self.play(TransformFromCopy(VGroup(ps[2], ps[3], ps[4]), e1[0]), run_time=1.0)
        self.play(Write(e1[1:]), run_time=0.8)
        self.at(3)
        e2 = mt(r"3 \times 7 \times 11 \times 23", "=", "5313", size=52)
        e2[2].set_color(TEAL)
        e2.next_to(e1, DOWN, buff=0.4)
        self.play(TransformFromCopy(VGroup(ps[1], ps[2], ps[3], ps[4]), e2[0]), run_time=1.0)
        self.play(Write(e2[1:]), run_time=0.8)
        e3 = mt(r"2^3 \times 3 \times 7^3", "=", "8232", size=44, color=MUTED)
        e4 = mt(r"2^2 \times 3 \times 7 \times 11 \times 23", "=", "21252", size=44, color=MUTED)
        VGroup(e3, e4).arrange(RIGHT, buff=0.9).next_to(e2, DOWN, buff=0.4)
        self.play(FadeIn(e3, shift=UP * 0.2), FadeIn(e4, shift=UP * 0.2), run_time=0.8)
        self.at(4)
        inf = VGroup(tx("infinitely many primes", 30, AMBER, SEMIBOLD), mt(r"\Rightarrow", size=48),
                     tx("infinitely many products", 30, TEAL, SEMIBOLD)).arrange(RIGHT, buff=0.35)
        inf.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(inf, shift=UP * 0.2), run_time=0.9)
        self.at(5)
        self.play(*[FadeOut(m) for m in (e1, e2, e3, e4, inf, h)], ps.animate.move_to([0, 2.0, 0]), run_time=0.8)
        q = VGroup(tx("Can EVERY composite number", 50, INK, BOLD), tx("be built from primes?", 50, INK, BOLD)) \
            .arrange(DOWN, buff=0.2).move_to([0, -0.3, 0])
        q[1].set_color_by_gradient(AMBER, CORAL)
        self.play(Write(q), run_time=1.6)
        qm = tx("?", 120, AMBER, HEAVY).next_to(q, RIGHT, buff=0.4)
        self.play(FadeIn(qm, scale=1.6), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S4 factor tree of 32760
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        steps = [2, 2, 2, 3, 3, 5, 7]
        root, lv = tree_down(32760, steps, top=(-5.1, 2.65, 0), dy=0.74, dx=0.62, size=30)
        lab = chip("Textbook  ·  Section 1.2", LAV, 20).to_corner(UR, buff=0.4).shift(DOWN * 0.45)
        self.play(GrowFromCenter(root), FadeIn(lab), run_time=0.8)
        notes = ["even  →  divide by 2", "still even  →  2", "even  →  2",
                 "digit sum 4+0+9+5 = 18  →  3", "1+3+6+5 = 15  →  3", "ends in 5  →  5", "91 = 7 × 13"]
        nt_prev = None
        for i, (eL, eR, pn, qn) in enumerate(lv):
            self.at(i + 1)
            nt = tx(notes[i], 28, INK, SEMIBOLD)
            nt.move_to([3.0, 1.6, 0])
            anims = [Create(eL), Create(eR), GrowFromCenter(pn), FadeIn(qn, shift=DOWN * 0.15)]
            if nt_prev is not None:
                anims.append(FadeOut(nt_prev, shift=UP * 0.3))
            anims.append(FadeIn(nt, shift=UP * 0.3))
            self.play(*anims, run_time=0.9)
            nt_prev = nt
        self.at(8)
        self.play(FadeOut(nt_prev), run_time=0.4)
        leaves = [l[2] for l in lv] + [lv[-1][3]]
        self.play(LaggedStart(*[Indicate(l, color=AMBER, scale_factor=1.25) for l in leaves], lag_ratio=0.12),
                  run_time=1.6)
        row = mt(r"2", r"\times", r"2", r"\times", r"2", r"\times", r"3", r"\times", r"3", r"\times", r"5", r"\times",
                 r"7", r"\times", r"13", size=46)
        row.move_to([2.6, 0.9, 0])
        lhs = mt(r"32760 =", size=46).next_to(row, UP, buff=0.35).align_to(row, LEFT)
        self.play(FadeIn(lhs), *[TransformFromCopy(leaves[k][-1], row[2 * k]) for k in range(8)],
                  FadeIn(VGroup(*[row[2 * k + 1] for k in range(7)])), run_time=1.6)
        self.at(9)
        pw = mt(r"= 2^3", r"\times", r"3^2", r"\times", "5", r"\times", "7", r"\times", "13", size=56)
        pw.next_to(row, DOWN, buff=0.55).align_to(row, LEFT)
        for k, c in zip([0, 2, 4, 6, 8], [AMBER, TEAL, LAV, SKY, CORAL]):
            pw[k].set_color(c)
        self.play(Write(pw), run_time=1.6)
        box = SurroundingRectangle(pw, color=TEAL, buff=0.2, corner_radius=0.15)
        cap = tx("a product of powers of primes", 28, TEAL, SEMIBOLD).next_to(box, DOWN, buff=0.25)
        self.play(Create(box), FadeIn(cap, shift=UP * 0.2), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S5 uniqueness + theorem
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        q = tx("Different ways to split  →  different primes?", 36, INK, BOLD).to_edge(UP, buff=0.95)
        self.play(FadeIn(q, shift=DOWN * 0.2), run_time=0.8)

        def two_level(cx, a, b, la, lb):
            r = node(60, size=34).move_to([cx, 1.7, 0])
            na = node(a, size=32).move_to([cx - 1.3, 0.5, 0])
            nb = node(b, size=32).move_to([cx + 1.3, 0.5, 0])
            e = VGroup(Line(r.get_bottom(), na.get_top(), color=MUTED, stroke_width=3),
                       Line(r.get_bottom(), nb.get_top(), color=MUTED, stroke_width=3))
            lv = VGroup()
            ed = VGroup()
            for parent, kids in ((na, la), (nb, lb)):
                for j, k in enumerate(kids):
                    pn = pnode(k, 30).move_to(parent.get_center() + [(-0.6 if j == 0 else 0.6), -1.25, 0])
                    lv.add(pn)
                    ed.add(Line(parent.get_bottom(), pn.get_top(), color=MUTED, stroke_width=3))
            return r, na, nb, e, lv, ed

        A = two_level(-3.4, 6, 10, (2, 3), (2, 5))
        B = two_level(3.4, 4, 15, (2, 2), (3, 5))
        ta = tx("Student 1", 24, TEAL, SEMIBOLD).next_to(A[0], LEFT, buff=0.35)
        tb = tx("Student 2", 24, LAV, SEMIBOLD).next_to(B[0], RIGHT, buff=0.35)
        self.at(1)
        self.play(FadeIn(ta), GrowFromCenter(A[0]), run_time=0.5)
        self.play(Create(A[3]), GrowFromCenter(A[1]), GrowFromCenter(A[2]), run_time=0.8)
        self.at(2)
        self.play(FadeIn(tb), GrowFromCenter(B[0]), run_time=0.5)
        self.play(Create(B[3]), GrowFromCenter(B[1]), GrowFromCenter(B[2]), run_time=0.8)
        self.at(3)
        self.play(Create(A[5]), Create(B[5]), LaggedStart(*[GrowFromCenter(x) for x in A[4]], lag_ratio=0.15),
                  LaggedStart(*[GrowFromCenter(x) for x in B[4]], lag_ratio=0.15), run_time=1.6)
        self.at(4)
        ra = mt(r"2 \times 3 \times 2 \times 5", size=40, color=TEAL).move_to([-3.4, -1.95, 0])
        rb = mt(r"2 \times 2 \times 3 \times 5", size=40, color=LAV).move_to([3.4, -1.95, 0])
        self.play(Write(ra), Write(rb), run_time=1.0)
        same = mt(r"60 = 2^2 \times 3 \times 5", size=52, color=AMBER)
        sb = boxed(same, AMBER).move_to([0, -3.05, 0])
        self.play(FadeIn(sb, shift=UP * 0.2), run_time=0.8)
        eqs = mt(r"=", size=60, color=AMBER).move_to([0, -1.95, 0])
        self.play(FadeIn(eqs, scale=1.5), run_time=0.4)
        self.at(5)
        self.play(Circumscribe(sb, color=AMBER), run_time=1.2)
        self.at(6, -0.3)
        self.clear_stage(0.6)
        th = VGroup(
            chip("Theorem 1.1  ·  Fundamental Theorem of Arithmetic", TEAL, 24),
            para(["Every composite number can be expressed (factorised)",
                  "as a product of primes, and this factorisation is unique,",
                  "apart from the order in which the prime factors occur."], 32, INK, MEDIUM, 0.2),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        thb = boxed(th, TEAL, 0.45).move_to([0, 0.9, 0])
        self.play(FadeIn(thb[0]), FadeIn(th[0], shift=DOWN * 0.2), run_time=0.6)
        self.play(LaggedStart(*[Write(l) for l in th[1]], lag_ratio=0.5), run_time=5.0)
        self.at(7)
        fp = VGroup(*[Arc(radius=0.18 + 0.13 * k, start_angle=PI * 0.15 + k * 0.1, angle=PI * 1.5 - k * 0.1,
                          stroke_color=AMBER, stroke_width=4) for k in range(6)]).move_to([-3.6, -2.2, 0])
        ft = VGroup(tx("one number", 28, INK, SEMIBOLD), tx("→  one prime fingerprint", 28, AMBER, SEMIBOLD)) \
            .arrange(RIGHT, buff=0.25).next_to(fp, RIGHT, buff=0.5)
        self.play(Create(fp), run_time=1.0)
        self.play(FadeIn(ft, shift=LEFT * 0.2), run_time=0.7)
        self.at(8)
        self.play(FadeOut(fp), FadeOut(ft), run_time=0.5)
        hist = VGroup(
            VGroup(chip("Euclid's Elements", LAV, 22), tx("Book IX, Proposition 14", 22, MUTED)).arrange(DOWN, buff=0.12),
            mt(r"\longrightarrow", size=50, color=MUTED),
            VGroup(chip("C. F. Gauss (1777–1855)", AMBER, 22), tx("first correct proof", 22, MUTED)).arrange(DOWN, buff=0.12),
        ).arrange(RIGHT, buff=0.5).move_to([0, -2.3, 0])
        self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.2) for h in hist], lag_ratio=0.4), run_time=1.6)
        self.finish()


# ------------------------------------------------------------------ S6 Example 1: 4^n
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        b = chip("Textbook  ·  Example 1", LAV, 22).move_to([-4.6, 2.75, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        q = Tex(r"Check whether $4^n$ can end with the digit $0$ for any natural number $n$.", font_size=40,
                color=INK).move_to([0, 1.9, 0])
        self.play(Write(q), run_time=1.8)
        self.at(2)
        l1 = mt(r"\text{ends in } 0", r"\;\Rightarrow\;", r"\text{multiple of } 10", r"=", r"2", r"\times", r"5",
                size=44)
        l1[4].set_color(AMBER)
        l1[6].set_color(CORAL)
        l1.move_to([0, 0.75, 0])
        self.play(Write(l1), run_time=1.6)
        self.at(3)
        need = VGroup(tx("its prime fingerprint must contain", 28, MUTED), pnode(2, 30), pnode(5, 30)) \
            .arrange(RIGHT, buff=0.3).move_to([0, -0.2, 0])
        need[2][1].set_fill(CORAL)
        need[2][0].set_stroke(CORAL)
        self.play(FadeIn(need, shift=UP * 0.2), run_time=0.8)
        self.at(4)
        l2 = mt(r"4^n", "=", r"(2^2)^n", "=", r"2^{2n}", size=56).move_to([-1.6, -1.35, 0])
        l2[4].set_color(AMBER)
        self.play(Write(l2), run_time=1.4)
        only = VGroup(tx("primes:", 28, MUTED), pnode(2, 30)).arrange(RIGHT, buff=0.25).next_to(l2, RIGHT, buff=0.8)
        self.play(FadeIn(only, shift=LEFT * 0.2), run_time=0.6)
        five = pnode(5, 30).next_to(only, RIGHT, buff=0.35)
        five[1].set_fill(CORAL)
        five[0].set_stroke(CORAL)
        five.set_opacity(0.35)
        self.play(FadeIn(five), run_time=0.4)
        x = cross_mark(CORAL, 0.45).move_to(five)
        self.play(Create(x), run_time=0.5)
        self.at(5)
        concl = boxed(Tex(r"No 5 can ever appear, so $4^n$ never ends with $0$.", font_size=40, color=INK), TEAL)
        concl.move_to([0, -2.75, 0])
        self.play(FadeIn(concl, shift=UP * 0.2), run_time=0.8)
        concl.shift(UP * 0.15)
        u = Text("by uniqueness of prime factorisation", font=FONT, font_size=22, color=TEAL).next_to(concl, DOWN, buff=0.1)
        self.play(FadeIn(u), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S7 exam evidence
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        h = tx("In the SSLC board papers", 44, INK, BOLD).to_edge(UP, buff=0.95)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        rows = [("2017", "Is  7×11×13 + 13  prime or composite?", "MCQ · 1 mark"),
                ("2024", "If  200 = 2ᵐ × 5ⁿ,  find m and n", "1 mark"),
                ("2025", "If  40 = xʸ · z,  find x, y, z", "2 marks"),
                ("2026", "State the Fundamental Theorem of Arithmetic", "1 mark")]
        g = VGroup()
        for yr, qq, mk in rows:
            r = VGroup(chip(yr, CORAL, 24), tx(qq, 28, INK, MEDIUM), tx(mk, 22, MUTED))
            r[1].next_to(r[0], RIGHT, buff=0.4)
            r[2].next_to(r[1], RIGHT, buff=0.35)
            g.add(r)
        g.arrange(DOWN, buff=0.42, aligned_edge=LEFT).move_to([0, -0.1, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.4) for r in g], lag_ratio=0.35), run_time=2.6)
        src = tx("Source: Karnataka SSLC Mathematics (81-E) question papers", 20, MUTED).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(src), run_time=0.4)
        self.at(1)
        cta = chip("Real questions  ·  full solutions", TEAL, 28).next_to(g, DOWN, buff=0.45)
        self.play(GrowFromCenter(cta), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ helper for exam factor-tree questions
def solve_tree(scene, n, steps, top, marks):
    root, lv = tree_down(n, steps, top=top, dy=0.82, dx=0.7, size=32)
    scene.play(GrowFromCenter(root), run_time=0.5)
    for i, (eL, eR, pn, qn) in enumerate(lv):
        if i < len(marks) and marks[i] is not None:
            scene.sync(marks[i])
        scene.play(Create(eL), Create(eR), GrowFromCenter(pn), FadeIn(qn, shift=DOWN * 0.15), run_time=0.75)
    return root, lv


# ------------------------------------------------------------------ S8 SSLC 2024: 200 = 2^m 5^n
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        qc = qcard([r"If $200 = 2^m \times 5^n$, then find the values of $m$ and $n$."],
                   "SSLC 2024  ·  Q11  ·  1 mark", y=2.0)
        self.play(FadeIn(qc[0], shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=0.8)
        self.at(2)
        m = self.m
        solve_tree(self, 200, [2, 2, 2, 5], (-4.6, 0.75, 0), [None, m(3), m(3) + 1.6, m(3) + 3.2])
        self.at(4)
        r = mt(r"200", "=", r"2^3", r"\times", r"5^2", size=60).move_to([2.6, 0.0, 0])
        r[2].set_color(AMBER)
        r[4].set_color(CORAL)
        self.play(Write(r), run_time=1.2)
        self.at(5)
        cmp = mt(r"200", "=", r"2^m", r"\times", r"5^n", size=60, color=MUTED).next_to(r, DOWN, buff=0.5)
        self.play(FadeIn(cmp, shift=UP * 0.2), run_time=0.6)
        ans = mt(r"m = 3,\quad n = 2", size=60, color=TEAL)
        ab = boxed(ans, TEAL).next_to(cmp, DOWN, buff=0.55)
        self.play(Indicate(r[2]), Indicate(cmp[2]), run_time=0.8)
        self.play(Indicate(r[4]), Indicate(cmp[4]), run_time=0.8)
        self.play(FadeIn(ab, scale=0.9), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S9 SSLC 2025: 40 = x^y z
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        qc = qcard([r"According to Fundamental Theorem of Arithmetic, if $40 = x^y \cdot z$,",
                    r"then find the values of $x$, $y$ and $z$."], "SSLC 2025  ·  Q23  ·  2 marks", y=2.0)
        self.play(FadeIn(qc[0], shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=0.8)
        self.at(2)
        m = self.m
        solve_tree(self, 40, [2, 2, 2], (-4.6, 0.6, 0), [None, m(2) + 1.8, m(2) + 3.3])
        self.at(3)
        r = mt(r"40", "=", r"2^3", r"\cdot", r"5", size=62).move_to([2.6, 0.2, 0])
        r[2].set_color(AMBER)
        r[4].set_color(CORAL)
        self.play(Write(r), run_time=1.0)
        self.at(4)
        cmp = mt(r"40", "=", r"x^y", r"\cdot", r"z", size=62, color=MUTED).next_to(r, DOWN, buff=0.45)
        self.play(FadeIn(cmp, shift=UP * 0.2), run_time=0.5)
        ans = mt(r"x = 2,\quad y = 3,\quad z = 5", size=54, color=TEAL)
        ab = boxed(ans, TEAL).next_to(cmp, DOWN, buff=0.5)
        self.play(FadeIn(ab, scale=0.9), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S10 7x11x13+13
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        b = VGroup(exam_badge("Textbook  ·  Exercise 1.1  Q6", color=LAV), exam_badge("SSLC 2017  ·  Q6  ·  MCQ"))
        b.arrange(RIGHT, buff=0.3).move_to([-2.0, 2.75, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.6)
        self.at(1)
        e = mt(r"7 \times 11 \times", r"13", r"+", r"13", size=64).move_to([0, 1.5, 0])
        qq = tx("prime or composite?", 30, MUTED).next_to(e, DOWN, buff=0.25)
        self.play(Write(e), FadeIn(qq), run_time=1.2)
        self.at(2)
        self.play(e[1].animate.set_color(AMBER), e[3].animate.set_color(AMBER), run_time=0.5)
        self.play(Indicate(e[1], color=AMBER), Indicate(e[3], color=AMBER), run_time=0.9)
        self.at(3)
        f1 = mt(r"=", r"13", r"\,(7 \times 11 + 1)", size=60).next_to(e, DOWN, buff=0.75).align_to(e, LEFT)
        f1[1].set_color(AMBER)
        self.play(FadeOut(qq), TransformFromCopy(VGroup(e[1], e[3]), f1[1]), Write(f1[0]), Write(f1[2]), run_time=1.2)
        self.at(4)
        f2 = mt(r"=", r"13", r"\times 78", size=60).next_to(f1, DOWN, buff=0.35).align_to(f1, LEFT)
        f2[1].set_color(AMBER)
        self.play(Write(f2), run_time=0.9)
        self.at(5)
        v = chip("COMPOSITE", TEAL, 30).next_to(f2, RIGHT, buff=0.6)
        self.play(GrowFromCenter(v), run_time=0.5)
        why = tx("has factors other than 1 and itself", 24, MUTED).next_to(v, DOWN, buff=0.15)
        self.play(FadeIn(why), run_time=0.5)
        self.at(6)
        self.play(*[FadeOut(x) for x in (e, f1, f2, v, why)], run_time=0.5)
        g = mt(r"7 \times 6 \times", r"5", r"\times 4 \times 3 \times 2 \times 1", r"+", r"5", size=56).move_to([0, 1.5, 0])
        self.play(Write(g), run_time=1.6)
        self.play(g[1].animate.set_color(AMBER), g[4].animate.set_color(AMBER), run_time=0.5)
        self.at(7)
        g1 = mt(r"=", r"5", r"\,(7 \times 6 \times 4 \times 3 \times 2 \times 1 + 1)", size=52).next_to(g, DOWN, buff=0.6) \
            .align_to(g, LEFT)
        g1[1].set_color(AMBER)
        self.play(Write(g1), run_time=1.3)
        g2 = mt(r"=", r"5", r"\,(1008 + 1)", r"=", r"5", r"\times 1009", size=52).next_to(g1, DOWN, buff=0.35) \
            .align_to(g1, LEFT)
        g2[1].set_color(AMBER)
        g2[4].set_color(AMBER)
        self.play(Write(g2), run_time=1.5)
        v2 = chip("COMPOSITE", TEAL, 30).next_to(g2, DOWN, buff=0.45)
        self.play(GrowFromCenter(v2), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S11 6^n
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Check whether $6^n$ can end with the digit $0$ for any natural number $n$."],
                   "Textbook  ·  Exercise 1.1  Q5", y=2.0)
        qc[0][0].set_fill(LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        l = mt(r"6^n", "=", r"(2 \times 3)^n", "=", r"2^n", r"\times", r"3^n", size=62).move_to([0, 0.45, 0])
        l[4].set_color(AMBER)
        l[6].set_color(TEAL)
        self.play(Write(l), run_time=1.6)
        self.at(2)
        pr = VGroup(tx("primes:", 30, MUTED), pnode(2, 32), pnode(3, 32)).arrange(RIGHT, buff=0.3)
        five = pnode(5, 32)
        five[1].set_fill(CORAL)
        five[0].set_stroke(CORAL)
        five.set_opacity(0.35)
        grp = VGroup(pr, five).arrange(RIGHT, buff=0.5).move_to([0, -0.85, 0])
        x = cross_mark(CORAL, 0.45).move_to(five)
        self.play(FadeIn(pr, shift=UP * 0.2), run_time=0.7)
        self.play(FadeIn(five), Create(x), run_time=0.7)
        self.at(3)
        c = boxed(Tex(r"No factor 5 $\Rightarrow$ $6^n$ can never end with the digit $0$.", font_size=40, color=INK),
                  TEAL).move_to([0, -2.4, 0])
        self.play(FadeIn(c, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S12 state FTA (2026)
class S12(Base):
    sid = "s12"

    def construct(self):
        self.backdrop()
        qc = qcard([r"State the `fundamental theorem of arithmetic'."], "SSLC 2026  ·  Q9  ·  1 mark", y=2.0)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        lab = chip("Model answer", TEAL, 24).move_to([-4.4, 0.55, 0])
        self.play(FadeIn(lab, shift=RIGHT * 0.2), run_time=0.5)
        self.at(2)
        ans = para(["Every composite number can be expressed as a product",
                    "of primes, and this factorisation is unique, apart from",
                    "the order in which the prime factors occur."], 32, INK, MEDIUM, 0.22)
        ab = boxed(ans, TEAL, 0.4).move_to([0, -1.1, 0])
        self.play(FadeIn(ab[0]), run_time=0.4)
        self.play(LaggedStart(*[Write(l) for l in ans], lag_ratio=0.6), run_time=6.5)
        self.finish()


# ------------------------------------------------------------------ S13 practice
class S13(Base):
    sid = "s13"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)

        def item(num, tex, src, y):
            n = chip(str(num), TEAL, 24)
            t = Tex(tex, font_size=32, color=INK)
            s = tx(src, 18, MUTED)
            g = VGroup(n, t).arrange(RIGHT, buff=0.3)
            s.next_to(t, DOWN, buff=0.08, aligned_edge=LEFT)
            g.add(s)
            g.move_to([0, y, 0]).to_edge(LEFT, buff=0.9)
            return g

        def hint(s, ref):
            hb = chip("Hint", AMBER, 18)
            ht = tx(s, 22, AMBER, MEDIUM)
            g = VGroup(hb, ht).arrange(RIGHT, buff=0.2)
            g.next_to(ref[2], DOWN, buff=0.12, aligned_edge=LEFT)
            return g

        i1 = item(1, r"Express as a product of prime factors: $140,\ 156,\ 3825,\ 5005,\ 7429$",
                  "Textbook · Exercise 1.1 Q1", 1.95)
        self.at(1)
        self.play(FadeIn(i1, shift=RIGHT * 0.3), run_time=0.8)
        self.at(2)
        h1 = hint("try 2, then 3, then 5 ...", i1)
        self.play(FadeIn(h1), run_time=0.5)
        self.at(3)
        h1b = hint("7429: try 17", i1).next_to(h1, RIGHT, buff=0.4)
        self.play(FadeIn(h1b), run_time=0.5)
        self.at(4)
        i2 = item(2, r"Express $96$ as a product of its prime factors.", "KSEAB LBA Question Bank (cited: June 2019)", 0.6)
        h2 = hint("keep halving", i2)
        self.play(FadeIn(i2, shift=RIGHT * 0.3), run_time=0.7)
        self.play(FadeIn(h2), run_time=0.4)
        self.at(5)
        i3 = item(3, r"Write the smallest number which has only $7$ and $3$ as its prime factors.",
                  "KSEAB LBA Question Bank", -0.75)
        h3 = hint("use each prime once", i3)
        self.play(FadeIn(i3, shift=RIGHT * 0.3), run_time=0.7)
        self.play(FadeIn(h3), run_time=0.4)
        self.at(6)
        i4 = item(4, r"Check whether $12^n$ can end with the digit $0$ for any natural number $n$.",
                  "ACE practice", -2.1)
        h4 = hint("find its prime fingerprint", i4)
        self.play(FadeIn(i4, shift=RIGHT * 0.3), run_time=0.7)
        self.play(FadeIn(h4), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S14 recap + outro
class S14(Base):
    sid = "s14"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [("Primes are the atoms of numbers.", AMBER),
               ("Composite = product of primes, unique apart from order.", TEAL),
               ("Ends in 0?  The fingerprint needs both 2 and 5.", LAV)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, tx(s, 32, INK, MEDIUM)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.5, 0])
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("HCF and LCM by Prime Factorisation", 34, INK, SEMIBOLD)) \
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
