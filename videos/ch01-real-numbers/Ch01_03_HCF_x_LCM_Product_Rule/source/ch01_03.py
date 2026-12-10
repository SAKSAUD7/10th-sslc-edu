from ace_style import *


def eqline(*parts, size=50, colors=None):
    m = mt(*parts, size=size)
    if colors:
        for k, c in colors.items():
            m[k].set_color(c)
    return m


def bag(label, balls, color, w=3.4, h=1.6):
    b = card(w, h, color, PANEL, r=0.3)
    lab = tx(label, 26, color, BOLD).next_to(b, UP, buff=0.12)
    return VGroup(b, lab)


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        a = VGroup(boxed(mt(r"\text{HCF}(6, 20) = 2", size=50, color=TEAL), TEAL),
                   boxed(mt(r"\text{LCM}(6, 20) = 60", size=50, color=AMBER), AMBER)).arrange(RIGHT, buff=0.7)
        a.move_to([0, 1.8, 0])
        self.play(FadeIn(a[0], shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(a[1], shift=UP * 0.2), run_time=0.6)
        self.at(1)
        l1 = eqline(r"2", r"\times", r"60", "=", "120", size=64, colors={0: TEAL, 2: AMBER, 4: INK}).move_to([0, 0.1, 0])
        self.play(TransformFromCopy(a[0][1], l1[0]), TransformFromCopy(a[1][1], l1[2]), FadeIn(l1[1]), run_time=1.0)
        self.play(Write(l1[3:]), run_time=0.7)
        self.at(2)
        l2 = eqline(r"6", r"\times", r"20", "=", "120", size=64).next_to(l1, DOWN, buff=0.5)
        self.play(Write(l2), run_time=1.2)
        r = SurroundingRectangle(VGroup(l1[4], l2[4]), color=CORAL, buff=0.15, corner_radius=0.12)
        self.play(Create(r), run_time=0.6)
        self.at(3)
        q = tx("coincidence?", 40, CORAL, BOLD).next_to(r, RIGHT, buff=0.5)
        self.play(FadeIn(q, scale=1.3), run_time=0.6)
        self.at(4)
        self.clear_stage(0.6)
        t = mt(r"\text{HCF}", r"\times", r"\text{LCM}", "=", r"a \times b", size=96).move_to([0, 0.6, 0])
        t[0].set_color(TEAL)
        t[2].set_color(AMBER)
        t[4].set_color(LAV)
        sub = chip("Chapter 1  ·  Real Numbers  ·  Video 3", TEAL, 26).next_to(t, DOWN, buff=0.7)
        self.play(FadeIn(t, scale=0.9), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S2 why it works
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("Why does it work?", 40, INK, BOLD).to_edge(UP, buff=0.95)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        A = bag("6 = 2 × 3", None, LAV).move_to([-3.4, 1.0, 0])
        B = bag("20 = 2 × 2 × 5", None, SKY).move_to([3.4, 1.0, 0])
        ba = [pnode(2, 32), pnode(3, 32)]
        bb = [pnode(2, 32), pnode(2, 32), pnode(5, 32)]
        VGroup(*ba).arrange(RIGHT, buff=0.3).move_to(A[0])
        VGroup(*bb).arrange(RIGHT, buff=0.3).move_to(B[0])
        self.play(FadeIn(A), FadeIn(B), run_time=0.6)
        self.play(LaggedStart(*[GrowFromCenter(x) for x in ba + bb], lag_ratio=0.12), run_time=1.2)
        self.at(1)
        H = bag("HCF", None, TEAL, w=2.6).move_to([-3.4, -1.7, 0])
        L = bag("LCM", None, AMBER, w=5.0).move_to([2.6, -1.7, 0])
        rule = tx("each prime:  smaller power → HCF,  bigger power → LCM", 26, MUTED).move_to([0, -0.35, 0])
        self.play(FadeIn(H), FadeIn(L), FadeIn(rule), run_time=0.8)
        self.add(*ba, *bb)
        self.at(2)
        slotsL = [L[0].get_center() + [x, 0, 0] for x in (-1.65, -0.55, 0.55, 1.65)]
        self.play(ba[0].animate.move_to(H[0]), run_time=0.9)
        self.play(bb[0].animate.move_to(slotsL[0]), bb[1].animate.move_to(slotsL[1]), run_time=0.9)
        self.at(3)
        self.play(ba[1].animate.move_to(slotsL[2]), run_time=0.8)
        self.play(bb[2].animate.move_to(slotsL[3]), run_time=0.8)
        hv = mt("= 2", size=44, color=TEAL).next_to(H[0], RIGHT, buff=0.15)
        lv = mt("= 60", size=44, color=AMBER).next_to(L[0], DOWN, buff=0.12)
        self.play(FadeIn(hv), FadeIn(lv), run_time=0.5)
        self.at(4)
        self.play(FadeOut(A), FadeOut(B), FadeOut(rule), run_time=0.4)
        msg = VGroup(tx("every prime ball from 6 and 20 is used", 28, INK, SEMIBOLD),
                     tx("exactly once", 28, AMBER, BOLD)).arrange(RIGHT, buff=0.25).move_to([0, 1.6, 0])
        self.play(FadeIn(msg, shift=DOWN * 0.2), run_time=0.7)
        e = mt(r"2 \times 60 = 120 = 6 \times 20", size=50).move_to([0, 0.7, 0])
        self.play(Write(e), run_time=1.1)
        self.at(5)
        self.clear_stage(0.5)
        f = mt(r"\text{HCF}(a, b)", r"\times", r"\text{LCM}(a, b)", "=", r"a \times b", size=66)
        f[0].set_color(TEAL)
        f[2].set_color(AMBER)
        fb = boxed(f, LAV, 0.45).move_to([0, 1.3, 0])
        src = tx("for any two positive integers a and b  ·  Textbook §1.2, p. 4", 22, MUTED).next_to(fb, DOWN, buff=0.18)
        self.play(FadeIn(fb, scale=0.95), FadeIn(src), run_time=1.0)
        self.at(6)
        f1 = VGroup(chip("Find LCM", AMBER, 22),
                    mt(r"\text{LCM} = \dfrac{a \times b}{\text{HCF}}", size=50)).arrange(RIGHT, buff=0.4)
        f1.scale(0.85).move_to([-3.5, -1.5, 0])
        self.play(FadeIn(f1, shift=UP * 0.2), run_time=0.8)
        self.at(7)
        f2 = VGroup(chip("Find other number", TEAL, 22),
                    mt(r"b = \dfrac{\text{HCF} \times \text{LCM}}{a}", size=50)).arrange(RIGHT, buff=0.4)
        f2.scale(0.85).move_to([3.0, -1.5, 0])
        self.play(FadeIn(f2, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S3 Example 3
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the HCF of $96$ and $404$ by the prime factorisation method.", r"Hence, find their LCM."],
                   "Textbook  ·  Example 3", y=1.85, bcolor=LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        f = VGroup(mt(r"96 = 2^5 \times 3", size=48), mt(r"404 = 2^2 \times 101", size=48)).arrange(DOWN, buff=0.3,
                                                                                                 aligned_edge=LEFT)
        f.move_to([-3.6, 0.0, 0])
        self.play(Write(f[0]), run_time=0.9)
        self.play(Write(f[1]), run_time=0.9)
        self.at(2)
        h = mt(r"\text{HCF} = 2^2 = 4", size=50, color=TEAL).next_to(f, DOWN, buff=0.5).align_to(f, LEFT)
        self.play(Write(h), run_time=0.9)
        self.at(3)
        l = mt(r"\text{LCM} = \dfrac{96 \times 404}{4}", size=52, color=AMBER).move_to([2.8, 0.0, 0])
        self.play(Write(l), run_time=1.2)
        self.at(4)
        l2 = mt(r"= 96 \times 101 = 9696", size=52, color=AMBER).next_to(l, DOWN, buff=0.45).align_to(l, LEFT)
        self.play(Write(l2), run_time=1.0)
        self.play(Create(SurroundingRectangle(l2, color=AMBER, buff=0.15, corner_radius=0.12)), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S4 Ex 1.1 Q4
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Given that HCF $(306, 657) = 9$, find LCM $(306, 657)$."], "Textbook  ·  Exercise 1.1  Q4",
                   y=2.0, bcolor=LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        a = mt(r"\text{LCM} = \dfrac{306 \times 657}{9}", size=58).move_to([0, 0.35, 0])
        self.play(Write(a), run_time=1.2)
        self.at(2)
        b = mt(r"306 \div 9 = 34", size=46, color=LAV).next_to(a, DOWN, buff=0.45)
        self.play(Write(b), run_time=0.9)
        self.at(3)
        c = boxed(mt(r"\text{LCM} = 34 \times 657 = 22338", size=54, color=AMBER), AMBER).next_to(b, DOWN, buff=0.5)
        self.play(FadeIn(c, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S5 exam intro
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        h = tx("HCF × LCM in the board papers", 42, INK, BOLD).move_to([0, 1.7, 0])
        yrs = VGroup(*[chip(y, CORAL, 32) for y in ("2016", "2019", "2024", "2025")]).arrange(RIGHT, buff=0.5)
        yrs.move_to([0, 0.2, 0])
        mp = chip("+ Model Question Paper 2 (2026-27)", LAV, 24).next_to(yrs, DOWN, buff=0.5)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        self.play(LaggedStart(*[GrowFromCenter(y) for y in yrs], lag_ratio=0.25), run_time=1.6)
        self.play(FadeIn(mp, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S6 2019 MCQ
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        qc = qcard([r"If $a$ and $b$ are any two positive integers then HCF $(a, b)$ $\times$ LCM $(a, b)$ is equal to",
                    r"(A) $a+b$ \qquad (B) $a-b$ \qquad (C) $a \times b$ \qquad (D) $a \div b$"],
                   "SSLC 2019  ·  Q6  ·  MCQ", y=1.6, size=34)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        ans = chip("Answer: (C)  a × b", TEAL, 34).move_to([0, -1.0, 0])
        self.play(GrowFromCenter(ans), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S7 2024 Q1
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qc = qcard([r"The product of HCF and LCM of two numbers $15$ and $20$ is",
                    r"(A) $15$ \qquad (B) $20$ \qquad (C) $300$ \qquad (D) $35$"], "SSLC 2024  ·  Q1  ·  MCQ", y=1.7)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        e = mt(r"\text{HCF} \times \text{LCM}", "=", r"15 \times 20", size=58).move_to([0, -0.4, 0])
        self.play(Write(e), run_time=1.1)
        self.at(2)
        e2 = mt("= 300", size=58, color=AMBER).next_to(e, RIGHT, buff=0.25)
        self.play(Write(e2), run_time=0.6)
        ans = chip("Answer: (C) 300", TEAL, 30).next_to(e, DOWN, buff=0.6)
        self.play(GrowFromCenter(ans), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S8 2016 Q10
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        qc = qcard([r"The H.C.F. of $12$ and $18$ is $6$. Find their L.C.M."], "SSLC 2016  ·  Q10  ·  1 mark", y=2.0)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        e = mt(r"\text{LCM} = \dfrac{12 \times 18}{6}", size=60).move_to([0, 0.2, 0])
        self.play(Write(e), run_time=1.1)
        self.at(2)
        e2 = boxed(mt(r"= 2 \times 18 = 36", size=58, color=AMBER), AMBER).next_to(e, DOWN, buff=0.5)
        self.play(FadeIn(e2, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S9 2025 Q18 OR
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        qc = qcard([r"The HCF and LCM of two positive integers are respectively $4$ and $60$.",
                    r"If one of the integers is $20$, then find the other integer."],
                   "SSLC 2025  ·  Q18 (OR)  ·  2 marks", y=1.85)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        e1 = mt(r"\text{HCF} \times \text{LCM} = a \times b", size=48).move_to([-2.6, 0.25, 0])
        self.play(Write(e1), run_time=1.0)
        self.at(2)
        e2 = mt(r"4 \times 60 = 20 \times b", size=48).next_to(e1, DOWN, buff=0.35).align_to(e1, LEFT)
        self.play(Write(e2), run_time=1.0)
        self.at(3)
        e3 = mt(r"240 = 20\,b \;\Rightarrow\; b = \dfrac{240}{20}", r"= 12", size=48).next_to(e2, DOWN, buff=0.35).align_to(e1, LEFT)
        e3[1].set_color(AMBER)
        self.play(Write(e3), run_time=1.2)
        bx = SurroundingRectangle(e3[1], color=AMBER, buff=0.1, corner_radius=0.1)
        self.play(Create(bx), run_time=0.4)
        self.at(4)
        ck = VGroup(chip("CHECK", TEAL, 22),
                    mt(r"\text{HCF}(20,12)=4", size=40, color=TEAL),
                    mt(r"\text{LCM}(20,12)=60", size=40, color=TEAL)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        ck.move_to([4.2, -0.8, 0])
        self.play(FadeIn(ck, shift=LEFT * 0.2), run_time=0.8)
        tm = tick_mark(TEAL, 0.6).next_to(ck, DOWN, buff=0.2)
        self.play(Create(tm), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S10 MQP-2 Q24 OR
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        b = exam_badge("KSEAB Model Question Paper 2 (2026-27)  ·  Q24 (OR)", color=LAV).move_to([-2.4, 2.85, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        qc = qcard([r"The HCF of two numbers is $14$ and their LCM is $28$ more than $10$ times the HCF.",
                    r"If one of the numbers is $56$, then find the other number. Also find the product",
                    r"of the numbers."], "", y=1.55, size=30)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=0.9)
        self.at(2)
        s1 = mt(r"\text{LCM} = 10 \times 14 + 28 = 168", size=44, color=AMBER).move_to([0, -0.05, 0]).to_edge(LEFT, buff=1.0)
        self.play(Write(s1), run_time=1.2)
        self.at(3)
        s2 = mt(r"\text{other} = \dfrac{14 \times 168}{56}", size=46).next_to(s1, DOWN, buff=0.35).align_to(s1, LEFT)
        self.play(Write(s2), run_time=1.1)
        self.at(4)
        s3 = mt(r"= \dfrac{168}{4} = 42", size=46, color=TEAL).next_to(s2, RIGHT, buff=0.3)
        self.play(Write(s3), run_time=1.0)
        self.at(5)
        s4 = mt(r"\text{product} = \text{HCF} \times \text{LCM} = 14 \times 168 = 2352", size=44, color=LAV)
        s4b = boxed(s4, LAV).next_to(s2, DOWN, buff=0.45).align_to(s1, LEFT)
        self.play(FadeIn(s4b, shift=UP * 0.2), run_time=0.9)
        self.finish()


# ------------------------------------------------------------------ S11 Ex1.1 Q2 (i) verify
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the LCM and HCF of $26$ and $91$ and verify that",
                    r"LCM $\times$ HCF $=$ product of the two numbers."], "Textbook  ·  Exercise 1.1  Q2 (i)",
                   y=1.85, bcolor=LAV)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        self.at(1)
        f = VGroup(mt(r"26 = 2 \times 13", size=44), mt(r"91 = 7 \times 13", size=44)).arrange(DOWN, buff=0.25,
                                                                                         aligned_edge=LEFT)
        f.move_to([-4.0, 0.15, 0])
        self.play(Write(f), run_time=1.2)
        self.at(2)
        hl = VGroup(mt(r"\text{HCF} = 13", size=44, color=TEAL),
                    mt(r"\text{LCM} = 2 \times 7 \times 13 = 182", size=44, color=AMBER)).arrange(DOWN, buff=0.25,
                                                                                                aligned_edge=LEFT)
        hl.next_to(f, DOWN, buff=0.4).align_to(f, LEFT)
        self.play(Write(hl), run_time=1.4)
        self.at(3)
        v1 = mt(r"\text{LCM} \times \text{HCF} = 182 \times 13 = 2366", size=44).move_to([2.6, 0.35, 0])
        self.play(Write(v1), run_time=1.2)
        self.at(4)
        v2 = mt(r"26 \times 91 = 2366", size=44).next_to(v1, DOWN, buff=0.35).align_to(v1, RIGHT)
        self.play(Write(v2), run_time=1.0)
        ok = VGroup(tick_mark(TEAL, 0.5), tx("Verified", 30, TEAL, BOLD)).arrange(RIGHT, buff=0.2).next_to(v2, DOWN, buff=0.35)
        self.play(FadeIn(ok, scale=1.2), run_time=0.6)
        self.at(5)
        tip = VGroup(chip("EXAM TIP", CORAL, 22), tx("write BOTH sides and show they are equal", 28, INK)) \
            .arrange(RIGHT, buff=0.3).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.7)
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
            (r"If the L.C.M of $(91, 26)$ is $182$, then find the H.C.F of $(91, 26)$.", "KSEAB LBA Question Bank",
             "HCF = product ÷ LCM"),
            (r"The L.C.M of $a$ and $18$ is $36$ and H.C.F of $a$ and $18$ is $2$. Find $a$.", "KSEAB LBA Question Bank",
             "2 × 36 = 18 × a"),
            (r"The H.C.F and L.C.M of two numbers $a$ and $b$ are $5$ and $200$. Find $a \times b$.",
             "KSEAB LBA Question Bank", "no need to find a and b"),
            (r"LCM, HCF of $510$, $92$ and of $336$, $54$; verify LCM $\times$ HCF $=$ product",
             "Textbook · Exercise 1.1 Q2 (ii), (iii)", "factorise each number first"),
            (r"LCM $\times$ HCF $= 2366$, HCF $= 13$. Find LCM. If one number is $91$, find the other",
             "KSEAB LBA Question Bank (cited: MQP 2026)", "2366 ÷ 13, then 2366 ÷ 91"),
        ]
        ys = [1.75, 0.7, -0.35, -1.4, -2.45]
        for k, ((q, src, hint), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            n = chip(str(k + 1), TEAL, 22)
            qt = Tex(r"\mbox{" + q + "}", font_size=30, color=INK)
            row = VGroup(n, qt).arrange(RIGHT, buff=0.3)
            s = tx(src, 17, MUTED)
            hn = VGroup(chip("Hint", AMBER, 16), tx(hint, 20, AMBER)).arrange(RIGHT, buff=0.15)
            sub = VGroup(s, hn).arrange(RIGHT, buff=0.4)
            sub.next_to(qt, DOWN, buff=0.08, aligned_edge=LEFT)
            VGroup(row, sub).move_to([0, y, 0]).to_edge(LEFT, buff=0.8)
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
        pts = [("HCF(a, b) × LCM(a, b) = a × b", LAV),
               ("Use it to find the LCM, or a missing number.", TEAL),
               ("Only for TWO numbers, never three.", CORAL)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, tx(s, 32, INK, MEDIUM)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.5, 0])
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("HCF and LCM Word Problems", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.2, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
