from ace_style import *


def T_(s, size=34, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def proof_lines(p, size=34):
    q = p * p
    L = [
        T_(rf"Assume, to the contrary, $\sqrt{{{p}}}$ is rational.", size),
        T_(rf"$\sqrt{{{p}}} = \dfrac{{a}}{{b}}$,\; $a, b$ coprime, $b \neq 0$", size),
        T_(rf"$b\sqrt{{{p}}} = a$", size),
        T_(rf"Squaring: $\;{p}b^2 = a^2$", size),
        T_(rf"${p} \mid a^2 \Rightarrow {p} \mid a$ \; (Theorem 1.2)", size),
        T_(rf"So $a = {p}c$ for some integer $c$", size),
        T_(rf"${p}b^2 = {q}c^2 \Rightarrow b^2 = {p}c^2$", size),
        T_(rf"${p} \mid b^2 \Rightarrow {p} \mid b$", size),
        T_(rf"${p}$ is a common factor of $a$ and $b$", size),
        T_(r"Contradiction: $a, b$ are coprime!", size, CORAL),
        T_(r"So our assumption is wrong.", size),
        T_(rf"$\therefore\; \sqrt{{{p}}}$ is irrational.", size + 4, TEAL),
    ]
    nums = VGroup(*[tx(str(i + 1), 18, MUTED, BOLD) for i in range(len(L))])
    left = VGroup(*L[:6]).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
    right = VGroup(*L[6:]).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
    left.move_to([0, -0.35, 0]).align_to([-6.3, 0, 0], LEFT)
    right.move_to([0, -0.35, 0]).align_to([0.5, 0, 0], LEFT)
    for i, l in enumerate(L):
        nums[i].next_to(l, LEFT, buff=0.18)
    return L, nums


def run_proof(scene, p, groups, size=34, divider=True):
    """groups: list of (mark_index, [line indices])"""
    L, nums = proof_lines(p, size)
    if divider:
        d = DashedLine([0.15, 1.7, 0], [0.15, -2.6, 0], color="#2A3563", stroke_width=2)
        scene.add(d)
    for mk, idx in groups:
        if mk is not None:
            scene.at(mk)
        for i in idx:
            scene.play(FadeIn(nums[i]), Write(L[i]), run_time=0.9)
    return L, nums


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        sq = Square(side_length=3.0, stroke_color=INK, stroke_width=4, fill_color=PANEL2, fill_opacity=1).move_to([-3.6, -0.2, 0])
        l1 = tx("1 m", 26, MUTED).next_to(sq, DOWN, buff=0.15)
        l2 = tx("1 m", 26, MUTED).next_to(sq, LEFT, buff=0.15)
        self.play(DrawBorderThenFill(sq), FadeIn(l1), FadeIn(l2), run_time=1.2)
        diag = Line(sq.get_corner(DL), sq.get_corner(UR), color=AMBER, stroke_width=7)
        self.play(Create(diag), run_time=0.8)
        qm = tx("?", 44, AMBER, BOLD).move_to(diag.get_center() + [0.35, -0.35, 0])
        self.play(FadeIn(qm), run_time=0.3)
        self.at(1)
        e = mt(r"d^2 = 1^2 + 1^2 = 2", size=48).move_to([2.6, 1.6, 0])
        e2 = mt(r"d = \sqrt{2}", size=60, color=AMBER).next_to(e, DOWN, buff=0.35)
        self.play(Write(e), run_time=1.0)
        self.play(Write(e2), Transform(qm, mt(r"\sqrt{2}", size=44, color=AMBER).move_to(qm)), run_time=0.9)
        tries = [(r"\left(\tfrac{7}{5}\right)^2 = 1.96", 2), (r"\left(\tfrac{17}{12}\right)^2 = 2.0069\ldots", 3),
                 (r"\left(\tfrac{41}{29}\right)^2 = 1.9988\ldots", 3)]
        rows = VGroup()
        for k, (t_, mk) in enumerate(tries):
            r = VGroup(mt(t_, size=40), cross_mark(CORAL, 0.25)).arrange(RIGHT, buff=0.35)
            rows.add(r)
        rows.arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(e2, DOWN, buff=0.5)
        self.at(2)
        self.play(FadeIn(rows[0][0]), run_time=0.6)
        self.play(Create(rows[0][1]), run_time=0.4)
        self.at(3)
        self.play(FadeIn(rows[1][0]), Create(rows[1][1]), run_time=0.8)
        self.play(FadeIn(rows[2][0]), Create(rows[2][1]), run_time=0.8)
        self.at(4)
        nf = chip("no fraction squares to exactly 2", CORAL, 26).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(nf, shift=UP * 0.2), run_time=0.6)
        self.at(5)
        self.clear_stage(0.6)
        t = VGroup(tx("Why", 80, INK, BOLD), mt(r"\sqrt{2}", size=110, color=AMBER), tx("is Irrational", 80, INK, BOLD)) \
            .arrange(RIGHT, buff=0.35).move_to([0, 0.5, 0])
        sub = chip("Chapter 1  ·  Real Numbers  ·  Video 5", TEAL, 26).next_to(t, DOWN, buff=0.6)
        self.play(FadeIn(t, scale=0.92), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S2 rational vs irrational
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("Rational or irrational?", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        L = card(6.0, 3.6, TEAL, PANEL).move_to([-3.25, 0.25, 0])
        R = card(6.0, 3.6, CORAL, PANEL).move_to([3.25, 0.25, 0])
        self.at(1)
        lh = chip("RATIONAL", TEAL, 26).move_to(L.get_top() + DOWN * 0.45)
        ld = VGroup(mt(r"\dfrac{p}{q}", size=56, color=TEAL), T_(r"$p, q$ integers, $q \neq 0$", 30)).arrange(RIGHT, buff=0.35)
        ld.next_to(lh, DOWN, buff=0.3)
        self.play(FadeIn(L), FadeIn(lh), FadeIn(ld), run_time=0.9)
        self.at(2)
        ex = mt(r"3,\;\; -\tfrac{2}{5},\;\; 0.75 = \tfrac{3}{4},\;\; 0.\overline{3} = \tfrac{1}{3}", size=38)
        ex.next_to(ld, DOWN, buff=0.35)
        self.play(Write(ex), run_time=1.4)
        self.at(3)
        rh = chip("IRRATIONAL", CORAL, 26).move_to(R.get_top() + DOWN * 0.45)
        rd = T_(r"cannot be written as $\dfrac{p}{q}$", 30).next_to(rh, DOWN, buff=0.3)
        rx = mt(r"\sqrt{2},\;\sqrt{3},\;\sqrt{15},\;\pi,", size=40).next_to(rd, DOWN, buff=0.3)
        rx2 = mt(r"0.10110111011110\ldots", size=36).next_to(rx, DOWN, buff=0.2)
        self.play(FadeIn(R), FadeIn(rh), FadeIn(rd), run_time=0.8)
        self.play(Write(rx), Write(rx2), run_time=1.6)
        self.at(4)
        digits = "1.41421356237309504880168872420969807..."
        dl = VGroup(mt(r"\sqrt{2} =", size=42, color=AMBER), tx(digits, 28, INK, MEDIUM)).arrange(RIGHT, buff=0.25)
        dl.move_to([0, -2.4, 0])
        dl[0].move_to([-5.6, -2.4, 0])
        clip = card(13.4, 0.9, "#2A3563", PANEL).move_to([0, -2.4, 0])
        self.play(FadeIn(clip), FadeIn(dl[0]), run_time=0.4)
        dl[1].next_to(dl[0], RIGHT, buff=0.3)
        self.play(AddTextLetterByLetter(dl[1]), run_time=3.0)
        nr = tx("never ends · never repeats", 22, MUTED).next_to(clip, UP, buff=0.1).align_to(clip, RIGHT)
        self.play(FadeIn(nr), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S3 Theorem 1.2
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        b = chip("Textbook  ·  Theorem 1.2", LAV, 22).move_to([-4.6, 2.85, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        th = T_(r"Let $p$ be a prime number. If $p$ divides $a^2$, then $p$ divides $a$, where $a$ is a positive integer.", 30)
        thb = boxed(th, LAV, 0.35).move_to([0, 1.9, 0])
        self.play(FadeIn(thb[0]), Write(th), run_time=2.2)
        self.at(2)
        la = mt("a", "=", size=48).move_to([-5.2, 0.4, 0])
        A = VGroup(*[pnode(x, 32) for x in (2, 3, 5)]).arrange(RIGHT, buff=0.25).next_to(la, RIGHT, buff=0.3)
        self.play(FadeIn(la), LaggedStart(*[GrowFromCenter(x) for x in A], lag_ratio=0.2), run_time=1.0)
        self.at(3)
        lb = mt("a^2", "=", size=48).move_to([-5.2, -0.8, 0])
        B = VGroup(*[pnode(x, 32) for x in (2, 2, 3, 3, 5, 5)]).arrange(RIGHT, buff=0.2).next_to(lb, RIGHT, buff=0.3)
        self.play(FadeIn(lb), *[TransformFromCopy(A[k // 2], B[k]) for k in range(6)], run_time=1.4)
        same = tx("same primes, each twice", 26, AMBER, SEMIBOLD).next_to(B, RIGHT, buff=0.4)
        self.play(FadeIn(same), run_time=0.5)
        self.at(4)
        arrow = Arrow(B.get_top() + UP * 0.05, A.get_bottom() + DOWN * 0.05, color=TEAL, buff=0.05)
        note = T_(r"a prime in $a^2$ $\Rightarrow$ the same prime is in $a$", 30, TEAL).next_to(A, RIGHT, buff=0.6)
        self.play(GrowArrow(arrow), FadeIn(note), run_time=1.0)
        self.at(5)
        ck = VGroup(chip("CHECK", TEAL, 22), mt(r"3 \mid 36 = 6^2", r"\;\Rightarrow\;", r"3 \mid 6", size=44)) \
            .arrange(RIGHT, buff=0.4).move_to([0, -2.4, 0])
        self.play(FadeIn(ck, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S4 contradiction idea
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        h = tx("Proof by contradiction", 44, INK, BOLD).to_edge(UP, buff=0.95)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        steps = [("1", "Suppose the\nopposite", LAV), ("2", "Follow the\nlogic", SKY),
                 ("3", "Reach the\nimpossible", CORAL), ("4", "So the statement\nis TRUE", TEAL)]
        boxes = VGroup()
        for n, s, c in steps:
            t = VGroup(tx(n, 40, c, HEAVY), tx(s, 22, INK, SEMIBOLD)).arrange(DOWN, buff=0.2)
            boxes.add(boxed(t, c, 0.3))
        for bx in boxes:
            bx[0].stretch_to_fit_width(2.8)
            bx[0].stretch_to_fit_height(2.0)
            bx[1].move_to(bx[0])
        boxes.arrange(RIGHT, buff=0.45).move_to([0, 0, 0])
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.05, color=MUTED,
                                stroke_width=4, max_tip_length_to_length_ratio=0.35) for i in range(3)])
        for i in range(4):
            self.at(i + 1 if i < 3 else 4)
            anims = [FadeIn(boxes[i], shift=UP * 0.2)]
            if i > 0:
                anims.append(GrowArrow(arrows[i - 1]))
            self.play(*anims, run_time=0.8)
            if i == 2:
                self.play(Wiggle(boxes[2]), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S5 sqrt 2 proof
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        h = VGroup(chip("Textbook  ·  Theorem 1.3", LAV, 22), T_(r"$\sqrt{2}$ is irrational.", 40)).arrange(RIGHT, buff=0.4)
        h.move_to([0, 2.55, 0])
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.7)
        L, nums = run_proof(self, 2, [(1, [0]), (2, [1]), (3, [2]), (4, [3]), (5, [4]), (6, [5]), (7, [6]), (8, [7]),
                                      (9, [8]), (10, [9]), (11, [10]), (12, [11])])
        self.play(Circumscribe(L[11], color=TEAL), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S6 sqrt 3 (Example 5)
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        h = VGroup(chip("Textbook  ·  Example 5", LAV, 22), T_(r"Prove that $\sqrt{3}$ is irrational.", 38)).arrange(RIGHT, buff=0.4)
        h.move_to([0, 2.55, 0])
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.7)
        sw = chip("same proof:  2  →  3", AMBER, 24).next_to(h, DOWN, buff=0.2)
        self.play(FadeIn(sw), run_time=0.5)
        self.at(1)
        self.play(FadeOut(sw), run_time=0.3)
        run_proof(self, 3, [(None, [0, 1]), (2, [2, 3, 4, 5]), (3, [6, 7]), (4, [8, 9, 10, 11])])
        self.finish()


# ------------------------------------------------------------------ S7 SSLC 2020 Q25 sqrt 5
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        b = VGroup(exam_badge("SSLC 2020  ·  Q25  ·  3 marks"), exam_badge("Textbook  ·  Exercise 1.2  Q1", color=LAV)) \
            .arrange(RIGHT, buff=0.3).move_to([-1.6, 2.85, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.6)
        self.at(1)
        q = T_(r"Prove that $\sqrt{5}$ is an irrational number.", 40).move_to([0, 2.1, 0])
        self.play(Write(q), run_time=1.2)
        run_proof(self, 5, [(2, [0, 1]), (3, [2, 3]), (4, [4, 5]), (5, [6]), (6, [7]), (7, [8, 9]), (8, [10, 11])])
        self.finish()


# ------------------------------------------------------------------ S8 checklist
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        h = tx("Answer-writing checklist", 42, INK, BOLD).to_edge(UP, buff=0.95)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [r"Assume the opposite: $\sqrt{p}$ is rational.",
                 r"Write $\sqrt{p} = \dfrac{a}{b}$, with $a, b$ coprime and $b \neq 0$.",
                 r"Square: $pb^2 = a^2$, so $p \mid a$.",
                 r"Put $a = pc$ and show $p \mid b$.",
                 r"State the contradiction and conclude $\sqrt{p}$ is irrational."]
        rows = VGroup()
        for k, s in enumerate(items):
            rows.add(VGroup(chip(str(k + 1), TEAL, 24), T_(s, 36)).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to([0, -0.4, 0])
        for k in range(5):
            self.at(k + 1)
            self.play(FadeIn(rows[k], shift=RIGHT * 0.3), run_time=0.6)
            t = tick_mark(TEAL, 0.35).next_to(rows[k], RIGHT, buff=0.3)
            self.play(Create(t), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S9 practice
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"Prove that $\sqrt{3}$ is an irrational number (without looking).", "Textbook · Example 5", "follow the 5-step checklist"),
                 (r"Prove that $\sqrt{7}$ is irrational.", "ACE practice", "7 is prime, so Theorem 1.2 applies"),
                 (r"Why does this proof fail for $\sqrt{4}$?", "ACE thinking question", r"what is √4?"),
                 (r"Is $\dfrac{22}{7}$ equal to $\pi$?", "ACE thinking question", "22/7 is a fraction")]
        ys = [1.5, 0.3, -0.9, -2.1]
        for k, ((q, src, hint), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            n = chip(str(k + 1), TEAL, 22)
            qt = T_(q, 34)
            row = VGroup(n, qt).arrange(RIGHT, buff=0.3)
            s = tx(src, 18, MUTED)
            hn = VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER)).arrange(RIGHT, buff=0.15)
            sub = VGroup(s, hn).arrange(RIGHT, buff=0.4).next_to(qt, DOWN, buff=0.1, aligned_edge=LEFT)
            VGroup(row, sub).move_to([0, y, 0]).to_edge(LEFT, buff=1.0)
            self.play(FadeIn(row, shift=RIGHT * 0.3), FadeIn(s), run_time=0.7)
            self.play(FadeIn(hn, shift=LEFT * 0.1), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S10 recap
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Rational: can be written as $\tfrac{p}{q}$. Irrational: cannot.", LAV),
               (r"If a prime $p$ divides $a^2$, then $p$ divides $a$.", TEAL),
               (r"$\sqrt{p}$: assume rational, reach a contradiction about coprime $a, b$.", AMBER)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 38)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.5, 0])
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), T_(r"Proving $5 + \sqrt{3}$, $3\sqrt{2}$, $\frac{1}{\sqrt{2}}$ irrational", 38)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.2, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
