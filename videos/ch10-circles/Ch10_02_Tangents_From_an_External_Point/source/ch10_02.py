import sys
sys.path.insert(0, "/tmp/ace/c10")
from p10 import *
from p10 import _QB, _ell


def note(scene, text, y=-3.05):
    scene.play(FadeIn(scene.note(text, MUTED, y=y, size=18)), run_time=0.4)


def ext_fig(c, r, P, names=("O", "Q", "R", "P"), color=AMBER, join=True, size=20):
    """Circle with two tangents from external point P. Returns (group, O, T1, T2, P)."""
    O = V(*c)
    P = V(*P)
    T1, T2 = touch_points(c, r, P)
    g = VGroup(circ(c, r, SKY), seg(P, T1, color, 4), seg(P, T2, color, 4), dot(O), dot(P, color), dot(T1, color), dot(T2, color))
    if join:
        g.add(seg(O, T1, INK, 2), seg(O, T2, INK, 2))
    u1, u2, uP = (T1 - O) / r, (T2 - O) / r, (P - O) / np.linalg.norm(P - O)
    g.add(lab(names[0], O, -uP, size, buff=0.12), lab(names[1], T1, u1, size, buff=0.1),
          lab(names[2], T2, u2, size, buff=0.1), lab(names[3], P, uP, size, buff=0.12))
    return g, O, T1, T2, P


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 10  ·  VIDEO 2", "The board's favourite proof:", "Tangents From an External Point",
                  "Welcome back to ACE. Today: the two tangents from a point outside a circle. Their proof, theorem ten point two, was asked in six of the twelve papers we checked.",
                  ["Inside, on, outside: 0, 1 or 2 tangents", "Theorem 10.2, proved (six board papers)", "Two facts that come free with it",
                   "Tangent lengths: board and textbook", "Angles between tangents: board and textbook", "Practice with answers"],
                  [("First, how many tangents a point can have, then the proof, step by step.", 3),
                   ("Then the length and angle questions the board builds on it.", 3)])


# =================================================================== P1 three cases
class P1(AceScene):
    part = (1, "Inside, on, outside: 0, 1 or 2 tangents")

    def construct(self):
        self.backdrop()
        self.open_part()
        xs = [-4.4, 0.0, 4.2]
        r = 1.05
        cy = 0.9
        # inside
        c0 = (xs[0], cy)
        P0_ = V(xs[0] + 0.35, cy + 0.2)
        f0 = VGroup(circ(c0, r, SKY), dot(P0_, CORAL), lab("P", P0_, UP, 18, buff=0.08),
                    seg(P0_ + V(-1.5, -0.5), P0_ + V(1.5, 0.5), MUTED, 2), seg(P0_ + V(-1.2, 0.9), P0_ + V(1.2, -0.9), MUTED, 2))
        # on
        c1 = (xs[1], cy)
        P1_ = on_c(c1, r, 90)
        f1 = VGroup(circ(c1, r, SKY), tangent_at(c1, r, 90, 1.5, GREEN), dot(P1_, GREEN), lab("P", P1_, UP, 18, buff=0.1))
        # outside
        f2, O2, T1, T2, Pp = ext_fig((xs[2] - 0.6, cy), 0.9, (xs[2] + 1.6, cy), ("O", "T₁", "T₂", "P"), AMBER, join=False, size=18)
        names = [("Point inside", "no tangent", CORAL), ("Point on the circle", "exactly one tangent", GREEN), ("Point outside", "exactly two tangents", AMBER)]
        lines = ["Take a point P inside the circle. Every line through it cuts the circle twice. So no tangent passes through a point inside.",
                 "If P is on the circle, there is exactly one tangent, the one at P.",
                 "And from a point outside, you can draw exactly two tangents, touching the circle at T one and T two."]
        for x, f, (n, s, col), ln in zip(xs, [f0, f1, f2], names, lines):
            t = VGroup(tx(n, 26, col, BOLD), tx(s, 20, MUTED, MEDIUM)).arrange(DOWN, buff=0.1).move_to([x, -1.0, 0])
            with self.say(ln):
                self.play(FadeIn(f), FadeIn(t, shift=UP * 0.2), run_time=0.7)
        d = tx("Length of the tangent from P = PT₁ (from P to the point of contact)", 24, SKY, SEMIBOLD).move_to([0, -2.0, 0])
        with self.say("The length of the tangent from P means the segment from P to the point of contact, P T one. Measure P T one and P T two, and you'll find they are always equal. That is our theorem."):
            self.play(FadeIn(d), run_time=0.5)
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 Theorem 10.2
class P2(AceScene):
    part = (2, "Theorem 10.2, proved")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2019 Q31 = 2020 Q31 = 2022 Q31 = 2023 Q29 = 2024 Q28  ·  3 marks", ["Prove that \"the lengths of tangents drawn from an external point to a circle are equal\"."], AMBER, y=2.75, size=27)
        show_q(self, g, "This exact question was set in twenty nineteen, twenty twenty, twenty twenty-two, twenty twenty-three and twenty twenty-four, and in twenty fifteen with slightly different words. Prove that the lengths of tangents from an external point are equal.", think=3)
        fig, O, Q, R, Pp = ext_fig((3.3, -0.4), 1.25, (6.2, -0.4), ("O", "Q", "R", "P"), AMBER, join=False)
        self.play(FadeIn(fig), run_time=0.6)
        join = VGroup(seg(O, Q, INK, 2), seg(O, R, INK, 2), seg(O, Pp, CORAL, 2))
        rows = [("Given: circle, centre O; P outside; tangents PQ, PR.", None),
                ("To prove: PQ = PR.", None),
                ("Construction: join OP, OQ, OR.", None),
                ("∠OQP = ∠ORP = 90°", "tangent ⊥ radius"),
                ("In ΔOQP and ΔORP:  OQ = OR", "radii"),
                ("OP = OP", "common side"),
                ("ΔOQP ≅ ΔORP", "RHS"),
                ("PQ = PR", "CPCT")]
        lines = ["Given: a circle with centre O, a point P outside it, and two tangents P Q and P R.",
                 "To prove: P Q equals P R.",
                 None,
                 "By theorem ten point one, each tangent is perpendicular to the radius at its point of contact. So angles O Q P and O R P are both ninety degrees.",
                 "Now compare the two right triangles. O Q equals O R: both are radii.",
                 "O P is common to both.",
                 "Right angle, hypotenuse, side. So the triangles are congruent by R H S.",
                 "Corresponding parts of congruent triangles are equal: P Q equals P R. Proved."]
        for i, (row, ln) in enumerate(zip(rows, lines)):
            if i == 2:
                with self.say("Construction: join O P, O Q and O R."):
                    self.play(Create(join), run_time=0.6)
                    proof(self, [row], [None], x=-6.6, y=1.0 - i * 0.42, size=23, rx=-2.2)
            else:
                proof(self, [row], [ln], x=-6.6, y=1.0 - i * 0.42, size=23, rx=-2.2)
            if i == 3:
                self.play(Create(rt(Q, O, Pp, 0.18, GREEN)), Create(rt(R, O, Pp, 0.18, GREEN)), run_time=0.4)
        self.sfx("correct", -12)
        note(self, "Typical step marking: figure and given 1; congruence with reasons 1; PQ = PR 1. The official key may differ.", y=-2.75)
        self.wait(0.8)
        self.close_part()


# =================================================================== P3 two facts
class P3(AceScene):
    part = (3, "Two facts that come free with it")

    def construct(self):
        self.backdrop()
        self.open_part()
        fig, O, Q, R, Pp = ext_fig((-5.3, 0.2), 1.05, (-2.75, 0.2), ("O", "Q", "R", "P"), AMBER)
        self.play(FadeIn(fig), Create(seg(O, Pp, CORAL, 2)), run_time=0.6)
        self.play(Create(rt(Q, O, Pp, 0.18, GREEN)), Create(rt(R, O, Pp, 0.18, GREEN)), run_time=0.4)
        b1 = fbox([tx("PQ² = OP² − OQ² = OP² − OR² = PR²", 24, INK, SEMIBOLD)], SKY, 24, "ANOTHER PROOF (PYTHAGORAS)")
        b2 = fbox([tx("∠OPQ = ∠OPR:  OP bisects ∠QPR", 24, INK, SEMIBOLD),
                   tx("(also ∠POQ = ∠POR)", 22, MUTED, MEDIUM)], AMBER, 24, "FACT 1")
        b3 = fbox([tx("∠QOR + ∠QPR = 180°", 26, INK, BOLD),
                   tx("(OQPR has two 90° angles)", 22, MUTED, MEDIUM)], GREEN, 24, "FACT 2")
        col = VGroup(b1, b2, b3).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        if col.height > 5.0:
            col.scale_to_fit_height(5.0)
        if col.width > 8.6:
            col.scale_to_fit_width(8.6)
        col.move_to([-1.9, 0.0, 0], aligned_edge=LEFT)
        with self.say("The textbook also gives a one-line proof with Pythagoras. P Q squared is O P squared minus O Q squared, which is O P squared minus O R squared, which is P R squared. You may use either proof."):
            self.play(FadeIn(b1), run_time=0.5)
        with self.say("Fact one, from the same congruent triangles. Angle O P Q equals angle O P R. So O P cuts the angle between the tangents exactly in half. The angles at O are equal too."):
            self.play(FadeIn(b2), run_time=0.5)
        with self.say("Fact two. In the quadrilateral O Q P R, two angles are ninety. The four angles add to three sixty. So the angle at the centre plus the angle between the tangents is one eighty. Exercise question ten asks you to prove exactly this."):
            self.play(FadeIn(b3), run_time=0.5)
        note(self, "Fact 2 is Textbook Exercise 10.2 Q10: the angle between the tangents is supplementary to ∠QOR.", y=-2.75)
        self.wait(0.8)
        self.close_part()


# =================================================================== P4 lengths
class P4(AceScene):
    part = (4, "Tangent lengths: board and textbook")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = mcq2("Textbook  ·  Exercise 10.2  ·  Q1", "From a point Q, the length of the tangent to a circle is 24 cm and the distance of Q from the centre is 25 cm. The radius of the circle is",
                 ["7 cm", "12 cm", "15 cm", "24.5 cm"], GREEN, y=2.1)
        show_mcq(self, g, "Exercise ten point two, question one. Tangent twenty-four, distance from the centre twenty-five. Find the radius.", think=4)
        calc(self, ["Tangent ⊥ radius → right triangle with hypotenuse 25",
                    "r² = 25² − 24² = 625 − 576 = 49  →  r = 7 cm"],
             ["The radius meets the tangent at ninety degrees, so the distance twenty-five is the hypotenuse.",
              "r squared is six twenty-five minus five seventy-six, forty-nine. The radius is seven. Option A."],
             x=-5.5, y=-0.4, size=28)
        mark_option(self, g, 0, True)
        t = tx("Exercise 10.2 Q6 is the same idea: distance 5, tangent 4 → r = √(25 − 16) = 3 cm", 22, SKY, SEMIBOLD).move_to([0, -2.1, 0])
        with self.say("Question six of the exercise is the same idea. Distance five, tangent four: the radius is three centimetres."):
            self.play(FadeIn(t), run_time=0.4)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("SSLC 2015  ·  Q12  ·  1 mark", ["PQ and PR are tangents to given circle as shown in the figure. If ∠RPQ = 90° and PQ = 8 cm, find the radius of the circle."], SKY, y=2.6, size=27)
        show_q(self, g, "Twenty fifteen, question twelve. Two tangents P Q and P R at right angles, and P Q is eight. Find the radius.", think=4)
        c = (-4.6, -1.0)
        r = 1.05
        O = V(*c)
        Q, R = on_c(c, r, 0), on_c(c, r, 90)
        Pp = V(c[0] + r, c[1] + r)
        fig = VGroup(circ(c, r, SKY), seg(Pp, Q, AMBER, 4), seg(Pp, R, AMBER, 4), seg(O, Q), seg(O, R), rt(Q, O, Pp, 0.15, GREEN), rt(R, O, Pp, 0.15, GREEN), rt(Pp, Q, R, 0.15, GREEN),
                     lab("O", O, DL, 18, buff=0.06), lab("Q", Q, RIGHT, 18, buff=0.1), lab("R", R, UP, 18, buff=0.1), lab("P", Pp, UR, 18, buff=0.06))
        self.play(FadeIn(fig), run_time=0.5)
        calc(self, ["∠Q = ∠R = 90° (tangent ⊥ radius),  ∠P = 90°  →  ∠O = 90°",
                    "OQ = OR and PQ = PR, so OQPR is a square",
                    "Radius = OQ = PQ = 8 cm"],
             ["Angles Q and R are ninety because of the tangents, and angle P is given as ninety. So angle O is ninety too.",
              "All angles are right angles and adjacent sides are equal, O Q equals O R and P Q equals P R. So O Q P R is a square.",
              "In a square all sides are equal. The radius equals P Q: eight centimetres."],
             x=-3.0, y=0.6, size=26)
        self.sfx("correct", -12)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2021  ·  Q33  ·  1 mark", "In the given figure PA, PBC and CD are the tangents to a circle with centre O. If PC = 8 cm and AP = 5 cm, the length of the tangent CD is",
                 ["5 cm", "3 cm", "8 cm", "13 cm"], LAV, y=2.1)
        show_mcq(self, g, "Twenty twenty-one, question thirty-three. P A, P B C and C D are tangents. P C is eight, A P is five. Find C D.", think=5)
        calc(self, ["PB = PA = 5 cm  (tangents from P)",
                    "CB = PC − PB = 8 − 5 = 3 cm",
                    "CD = CB = 3 cm  (tangents from C)"],
             ["From P there are two tangents, P A and P B. So P B is five.",
              "Then C B is eight minus five, three.",
              "From C, the tangents C B and C D are equal. C D is three centimetres. Option B."],
             x=-4.2, y=-0.3, size=28)
        mark_option(self, g, 1, True)
        self.wait(0.8)
        self.close_part()


# =================================================================== P5 angles
class P5(AceScene):
    part = (5, "Angles between tangents: board and textbook")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = mcq2("Textbook  ·  Exercise 10.2  ·  Q2", "If TP and TQ are the two tangents to a circle with centre O so that ∠POQ = 110°, then ∠PTQ is equal to",
                 ["60°", "70°", "80°", "90°"], GREEN, y=1.85)
        show_mcq(self, g, "Exercise question two. Angle P O Q is one ten. Find the angle between the tangents.", think=4)
        calc(self, ["∠PTQ + ∠POQ = 180°  (Fact 2)", "∠PTQ = 180° − 110° = 70°"],
             ["Use fact two. The angle at the centre and the angle between the tangents add to one eighty.", "One eighty minus one ten: seventy degrees. Option B."],
             x=-4.0, y=-0.4, size=28)
        mark_option(self, g, 1, True)
        self.wait(0.4)
        self.clear_content(0.5)

        g = mcq2("Textbook  ·  Exercise 10.2  ·  Q3", "If tangents PA and PB from a point P to a circle with centre O are inclined to each other at angle of 80°, then ∠POA is equal to",
                 ["50°", "60°", "70°", "80°"], GREEN, y=1.85)
        show_mcq(self, g, "Question three. The tangents make eighty degrees. Find angle P O A.", think=4)
        calc(self, ["∠OPA = 80° ÷ 2 = 40°  (OP bisects ∠APB)", "∠POA = 180° − 90° − 40° = 50°"],
             ["O P bisects the angle between the tangents, so angle O P A is forty.", "In triangle O A P, angle A is ninety. So angle P O A is fifty degrees. Option A."],
             x=-4.4, y=-0.4, size=28)
        mark_option(self, g, 0, True)
        self.wait(0.4)
        self.clear_content(0.5)

        g = q_card("SSLC 2020  ·  Q14  ·  1 mark", ["In the figure AB and AC are the two tangents drawn from the point A to the circle with centre O. If ∠BOC = 130° then find ∠BAC."], SKY, y=2.6, size=27)
        show_q(self, g, "Twenty twenty, question fourteen. Angle B O C is one thirty. Find angle B A C.", think=3)
        calc(self, ["∠BAC = 180° − ∠BOC = 180° − 130° = 50°"],
             ["Fact two again. One eighty minus one thirty: fifty degrees."],
             x=-4.0, y=0.6, size=30)
        self.sfx("correct", -12)
        self.wait(0.4)
        self.clear_content(0.5)

        g = q_card("SSLC 2025  ·  Q22  ·  2 marks", ["In the given figure, PA and PB are tangents to the circle with centre 'O'. If PA = 4 cm and ∠APO = 40°, then find the measure of ∠AOB and length of PB."], CORAL, y=2.6, size=27)
        show_q(self, g, "Twenty twenty-five, question twenty-two. P A is four and angle A P O is forty. Find angle A O B and P B.", think=5)
        fig, O, A, B, Pp = ext_fig((-5.0, -1.2), 1.0, (-2.6, -1.2), ("O", "A", "B", "P"), AMBER, size=18)
        self.play(FadeIn(fig), Create(seg(O, Pp, CORAL, 2)), run_time=0.5)
        calc(self, ["PB = PA = 4 cm  (tangents from P)",
                    "∠APB = 2 × 40° = 80°  (OP bisects ∠APB)",
                    "∠AOB = 180° − 80° = 100°"],
             ["Tangents from P are equal: P B is four centimetres.",
              "O P bisects the angle between the tangents, so angle A P B is eighty.",
              "The angle at the centre is one eighty minus eighty: one hundred degrees."],
             x=-1.6, y=0.6, size=27)
        self.sfx("correct", -12)
        note(self, "Typical step marking: PB 1, ∠AOB 1. The official key may differ.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "A point is 17 cm from the centre; the tangent from it is 15 cm. Find the radius.", "Pythagoras"),
              ("Model", "Tangents PA, PB make ∠APB = 60°. Find ∠AOB.", "they add to 180°"),
              ("Model", "PA = 6 cm is a tangent from P and ∠APB = 60°. Find AB.", "ΔPAB is equilateral"),
              ("Model", "Tangents from P meet the circle at A, B; ∠AOB = 120°. Find ∠OPA.", "half of ∠APB")]
        practice_board(self, "ACE model questions", qs, "Four for you. Pause now. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "√(289 − 225) = 8 cm"), ("2", "180° − 60° = 120°"),
                           ("3", "PA = PB, ∠P = 60° → AB = 6 cm"), ("4", "∠APB = 60° → ∠OPA = 30°")],
                    "Answers. Eight centimetres. One twenty degrees. Six centimetres, because the triangle is equilateral. And thirty degrees.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Count", "inside 0, on 1, outside 2 tangents", SKY),
                   ("Thm 10.2", "tangents from an external point are equal", AMBER),
                   ("Proof", "join OP, OQ, OR; RHS; CPCT", CORAL),
                   ("Bisector", "OP bisects the angle between the tangents", GREEN),
                   ("180°", "∠ at centre + ∠ between tangents = 180°", LAV)],
                  ["Quick recap.", "Inside: no tangent. On: one. Outside: two.", "The two tangents from an outside point are equal.",
                   "Proof: join O P, O Q, O R, then R H S and C P C T.", "O P bisects the angle between the tangents.",
                   "And the angle at the centre plus the angle between the tangents is one eighty."],
                  "NEXT VIDEO", "Ch 10 · Video 3:  Tangent Problems Solved", "Textbook examples and the circumscribed triangle",
                  "Next time: the textbook's three examples and the triangle drawn around a circle. See you!")
