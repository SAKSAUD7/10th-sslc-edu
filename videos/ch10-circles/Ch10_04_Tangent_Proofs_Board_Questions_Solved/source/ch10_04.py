import sys
sys.path.insert(0, "/tmp/ace/c10")
from p10 import *
from p10 import _QB, _ell


def note(scene, text, y=-3.05):
    scene.play(FadeIn(scene.note(text, MUTED, y=y, size=18)), run_time=0.4)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 10  ·  VIDEO 4", "Proofs with tangents:", "Tangent Proofs: Board Questions Solved",
                  "Welcome back to ACE. This is the last video of chapter ten. We prove the remaining exercise results, including one the board set in twenty nineteen, and see what the past papers show.",
                  ["Q4 and Q5: diameter and perpendicular", "Q9 = Board 2019 (OR): ∠AOB = 90°", "Q10 and Q11: supplementary angles, rhombus",
                   "Q13: opposite sides at the centre", "What past papers show", "Practice with answers"],
                  [("First the short proofs, then the twenty nineteen OR question.", 2),
                   ("Then the circumscribed quadrilateral proofs, and the evidence from twelve papers.", 3)])


# =================================================================== P1 Q4 Q5
class P1(AceScene):
    part = (1, "Q4 and Q5: diameter and perpendicular")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 10.2  ·  Q4", ["Prove that the tangents drawn at the ends of a diameter of a circle are parallel."], GREEN, y=2.75, size=27)
        show_q(self, g, "Question four. Prove that the tangents at the two ends of a diameter are parallel.", think=3)
        c = (4.4, -0.4)
        r = 1.2
        O = V(*c)
        A, B = on_c(c, r, 90), on_c(c, r, -90)
        fig = VGroup(circ(c, r, SKY), seg(A, B, INK, 2), seg(A + V(-1.9, 0), A + V(1.9, 0), AMBER, 4), seg(B + V(-1.9, 0), B + V(1.9, 0), AMBER, 4),
                     rt(A, O, A + V(1, 0), 0.16, GREEN), rt(B, O, B + V(1, 0), 0.16, GREEN), dot(O),
                     lab("O", O, LEFT, 18, buff=0.08), lab("A", A, UL, 18, buff=0.05), lab("B", B, DL, 18, buff=0.05),
                     lab("P", A + V(-1.9, 0), LEFT, 18), lab("Q", A + V(1.9, 0), RIGHT, 18), lab("R", B + V(-1.9, 0), LEFT, 18), lab("S", B + V(1.9, 0), RIGHT, 18))
        self.play(FadeIn(fig), run_time=0.6)
        rows = [("Let AB be a diameter; PQ, RS the tangents at A, B.", None),
                ("OA ⊥ PQ and OB ⊥ RS", "Theorem 10.1"),
                ("So ∠QAB = 90° and ∠ABR = 90°", None),
                ("These are equal alternate angles", "transversal AB"),
                ("So PQ ∥ RS", None)]
        lines = ["Let A B be a diameter, with tangents P Q at A and R S at B.",
                 "Each tangent is perpendicular to the radius at its point of contact.",
                 "So angle Q A B and angle A B R are both ninety degrees.",
                 "A B cuts both lines, and these alternate angles are equal.",
                 "So the tangents P Q and R S are parallel. Proved."]
        proof(self, rows, lines, x=-6.6, y=1.2, size=24, rx=-1.6, buff=0.5)
        self.sfx("correct", -12)
        self.wait(0.4)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 10.2  ·  Q5", ["Prove that the perpendicular at the point of contact to the tangent to a circle passes through the centre."], GREEN, y=2.75, size=27)
        show_q(self, g, "Question five. Prove that the perpendicular to a tangent at its point of contact passes through the centre.", think=3)
        Pp = on_c(c, r, -90)
        fig2 = VGroup(circ(c, r, SKY), seg(Pp + V(-2.0, 0), Pp + V(2.0, 0), AMBER, 4), seg(Pp, Pp + V(0, 2.9), CORAL, 3), dot(O), dot(Pp, AMBER),
                      rt(Pp, Pp + V(0, 1), Pp + V(1, 0), 0.16, GREEN), lab("O", O, RIGHT, 18, buff=0.1), lab("P", Pp, DOWN, 18, buff=0.1),
                      lab("A", Pp + V(-2.0, 0), LEFT, 18), lab("B", Pp + V(2.0, 0), RIGHT, 18))
        self.play(FadeIn(fig2), run_time=0.6)
        rows = [("Let AB touch the circle at P; O is the centre.", None),
                ("OP ⊥ AB", "Theorem 10.1"),
                ("At P, only one line can be ⊥ to AB", None),
                ("So the perpendicular at P is the line OP,", None),
                ("which passes through the centre O", None)]
        lines = ["Let the tangent A B touch the circle at P.",
                 "By theorem ten point one, the radius O P is perpendicular to A B.",
                 "But at a point on a line, only one line can be drawn perpendicular to it.",
                 "So the perpendicular at P must be the line O P itself,",
                 "and it passes through the centre. Proved."]
        proof(self, rows, lines, x=-6.6, y=1.2, size=24, rx=-1.6, buff=0.5)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 Q9 = 2019 OR
class P2(AceScene):
    part = (2, "Q9 = Board 2019 (OR): ∠AOB = 90°")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2019  ·  Q31 (OR)  =  Textbook Ex 10.2 Q9  ·  3 marks", ["In the given figure PQ and RS are two parallel tangents to a circle with centre O and another tangent AB with point of contact C intersecting PQ at A and RS at B. Prove that ∠AOB = 90°."], AMBER, y=2.65, size=25)
        show_q(self, g, "Twenty nineteen, question thirty-one, the OR choice. It is exercise question nine. Two parallel tangents P Q and R S, and a third tangent A B touching at C. Prove angle A O B is ninety.", think=4)
        c = (4.3, -0.75)
        r = 1.0
        O = V(*c)
        D, E = on_c(c, r, 90), on_c(c, r, -90)
        Cp = on_c(c, r, 20)
        # tangent at C meets y = D.y and y = E.y
        dC = np.array([-np.sin(20 * DEGREES), np.cos(20 * DEGREES), 0])
        A = Cp + dC * ((D[1] - Cp[1]) / dC[1])
        B = Cp + dC * ((E[1] - Cp[1]) / dC[1])
        fig = VGroup(circ(c, r, SKY), seg(V(c[0] - 2.2, D[1]), V(c[0] + 2.2, D[1]), AMBER, 4), seg(V(c[0] - 2.2, E[1]), V(c[0] + 2.2, E[1]), AMBER, 4),
                     seg(A, B, CORAL, 4), seg(O, A, INK, 2), seg(O, B, INK, 2), seg(O, Cp, MUTED, 2), seg(O, D, MUTED, 2), seg(O, E, MUTED, 2), dot(O),
                     lab("O", O, LEFT, 18, buff=0.1), lab("A", A, UR, 18, buff=0.04), lab("B", B, DL, 18, buff=0.04), lab("C", Cp, RIGHT, 18, buff=0.08),
                     lab("D", D, UP, 16, buff=0.08), lab("E", E, DOWN, 16, buff=0.08),
                     lab("P", V(c[0] - 2.2, D[1]), LEFT, 18), lab("Q", V(c[0] + 2.2, D[1]), RIGHT, 18), lab("R", V(c[0] - 2.2, E[1]), LEFT, 18), lab("S", V(c[0] + 2.2, E[1]), RIGHT, 18))
        self.play(FadeIn(fig), run_time=0.6)
        rows = [("Let PQ touch at D, RS at E. Join OC, OD, OE.", None),
                ("ΔODA ≅ ΔOCA: OD = OC, OA common, AD = AC", "SSS"),
                ("So ∠OAD = ∠OAC:  ∠OAB = ½∠DAB", None),
                ("Similarly ∠OBA = ½∠EBA", None),
                ("PQ ∥ RS, so ∠DAB + ∠EBA = 180°", "co-interior"),
                ("∠OAB + ∠OBA = ½ × 180° = 90°", None),
                ("In ΔAOB:  ∠AOB = 180° − 90° = 90°", None)]
        lines = ["Let the parallel tangents touch at D and E. Join O C, O D and O E.",
                 "Triangles O D A and O C A: radii O D and O C are equal, O A is common, and the tangents A D and A C from A are equal. Congruent by S S S.",
                 "So O A bisects angle D A B. Angle O A B is half of angle D A B.",
                 "In the same way, O B bisects angle E B A.",
                 "P Q and R S are parallel, so the co-interior angles D A B and E B A add to one eighty.",
                 "Their halves add to ninety.",
                 "So in triangle A O B, the third angle is ninety degrees. Proved."]
        proof(self, rows, lines, x=-6.6, y=0.5, size=23, rx=-1.2, buff=0.43)
        self.sfx("correct", -12)
        note(self, "Typical step marking: congruence 1; bisectors and co-interior angles 1; result 1. The official key may differ.", y=-2.75)
        self.wait(0.8)
        self.close_part()


# =================================================================== P3 Q10 Q11
class P3(AceScene):
    part = (3, "Q10 and Q11: supplementary angles, rhombus")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 10.2  ·  Q10", ["Prove that the angle between the two tangents drawn from an external point to a circle is supplementary to the angle subtended by the line-segment joining the points of contact at the centre."], LAV, y=2.65, size=25)
        show_q(self, g, "Question ten. The angle between the two tangents plus the angle at the centre is one eighty. Prove it.", think=3)
        c = (3.6, -0.7)
        r = 1.1
        O = V(*c)
        Pp = V(6.3, -0.7)
        A, B = touch_points(c, r, Pp)
        fig = VGroup(circ(c, r, SKY), seg(Pp, A, AMBER, 4), seg(Pp, B, AMBER, 4), seg(O, A, INK, 2), seg(O, B, INK, 2), dot(O), dot(Pp, AMBER),
                     rt(A, O, Pp, 0.15, GREEN), rt(B, O, Pp, 0.15, GREEN),
                     lab("O", O, LEFT, 18, buff=0.1), lab("A", A, UP, 18, buff=0.08), lab("B", B, DOWN, 18, buff=0.08), lab("P", Pp, RIGHT, 18, buff=0.08))
        self.play(FadeIn(fig), run_time=0.6)
        rows = [("PA, PB are tangents from P; O is the centre.", None),
                ("∠OAP = ∠OBP = 90°", "Theorem 10.1"),
                ("In quadrilateral OAPB, the angles add to 360°", None),
                ("∠AOB + ∠APB + 90° + 90° = 360°", None),
                ("∠AOB + ∠APB = 180°:  supplementary", None)]
        lines = ["Let P A and P B be the tangents from P.",
                 "The radii meet the tangents at right angles.",
                 "O A P B is a quadrilateral, so its four angles add to three sixty.",
                 "Two of them are ninety each.",
                 "So the other two add to one eighty. They are supplementary. Proved."]
        proof(self, rows, lines, x=-6.6, y=0.55, size=24, rx=-1.6, buff=0.5)
        self.sfx("correct", -12)
        self.wait(0.4)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 10.2  ·  Q11", ["Prove that the parallelogram circumscribing a circle is a rhombus."], LAV, y=2.75, size=27)
        show_q(self, g, "Question eleven. Prove that a parallelogram drawn around a circle is a rhombus.", think=3)
        I = V(4.3, -0.5)
        vs = tang_poly((I[0], I[1]), 1.0, [-90, 15, 90, 195])
        fig = VGroup(Polygon(*vs, stroke_color=INK, stroke_width=3), circ((I[0], I[1]), 1.0, SKY),
                     *[lab(n, v, d, 18, buff=0.05) for n, v, d in zip(["C", "B", "A", "D"], vs, [DR, UR, UL, DL])])
        self.play(FadeIn(fig), run_time=0.6)
        rows = [("ABCD is a parallelogram around a circle.", None),
                ("AB + CD = AD + BC", "Ex 10.2 Q8"),
                ("AB = CD and AD = BC", "opposite sides of ∥gm"),
                ("So 2AB = 2BC, i.e. AB = BC", None),
                ("All four sides equal: ABCD is a rhombus", None)]
        lines = ["Let A B C D be a parallelogram drawn around a circle.",
                 "From question eight, which we proved in the last video, A B plus C D equals A D plus B C.",
                 "In a parallelogram, opposite sides are equal.",
                 "So two A B equals two B C, which gives A B equals B C.",
                 "Adjacent sides are equal, so all four sides are equal. It is a rhombus. Proved."]
        proof(self, rows, lines, x=-6.6, y=1.2, size=24, rx=-1.6, buff=0.5)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P4 Q13
class P4(AceScene):
    part = (4, "Q13: opposite sides at the centre")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 10.2  ·  Q13", ["Prove that opposite sides of a quadrilateral circumscribing a circle subtend supplementary angles at the centre of the circle."], CORAL, y=2.7, size=26)
        show_q(self, g, "Question thirteen. A quadrilateral around a circle. Prove that opposite sides make supplementary angles at the centre.", think=3)
        I = V(4.3, -0.6)
        r = 1.0
        angs = [-90, 10, 100, 190]
        vs = tang_poly((I[0], I[1]), r, angs)
        tp = [on_c((I[0], I[1]), r, a) for a in angs]
        # vs[0] between -90 and 10 -> C; vs[1] between 10 and 100 -> B; vs[2] -> A; vs[3] -> D
        Cv, Bv, Av, Dv = vs
        fig = VGroup(Polygon(*vs, stroke_color=INK, stroke_width=3), circ((I[0], I[1]), r, SKY),
                     *[seg(I, v, CORAL, 2) for v in vs], *[seg(I, p, MUTED, 1.5) for p in tp], dot(I),
                     lab("O", I, DOWN, 16, buff=0.1),
                     *[lab(n, v, d, 18, buff=0.05) for n, v, d in zip(["C", "B", "A", "D"], vs, [DR, UR, UL, DL])],
                     lab("R", tp[0], DOWN, 15, buff=0.05), lab("Q", tp[1], RIGHT, 15, buff=0.05), lab("P", tp[2], UP, 15, buff=0.05), lab("S", tp[3], LEFT, 15, buff=0.05))
        self.play(FadeIn(fig), run_time=0.6)
        rows = [("AB, BC, CD, DA touch at P, Q, R, S. Join O to all.", None),
                ("ΔOAP ≅ ΔOAS", "RHS: OP = OS, OA common"),
                ("So ∠AOP = ∠AOS = a", None),
                ("Similarly the pairs at B, C, D: b, c, d", None),
                ("Angles round O:  2(a + b + c + d) = 360°", None),
                ("∠AOB + ∠COD = (a + b) + (c + d) = 180°", None),
                ("Similarly ∠BOC + ∠AOD = 180°", None)]
        lines = ["Let the sides touch the circle at P, Q, R and S, and join O to every vertex and every point of contact.",
                 "Triangles O A P and O A S are right-angled, with equal radii O P and O S, and O A common. Congruent by R H S.",
                 "So the two angles at O are equal. Call each one a.",
                 "In the same way, the angles at B, C and D pair up: b, c and d.",
                 "All eight angles round O make three sixty, so a plus b plus c plus d is one eighty.",
                 "Angle A O B is a plus b, and angle C O D is c plus d. Together, one eighty.",
                 "And the same for the other pair of opposite sides. Proved."]
        proof(self, rows, lines, x=-6.6, y=1.15, size=22, rx=-2.3, buff=0.45)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P5 evidence
class P5(AceScene):
    part = (5, "What past papers show")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = VGroup(chip("PAST PAPERS", SKY, 24), tx("12 verified papers, 2015–2026", 24, MUTED)).arrange(RIGHT, buff=0.3).move_to([0, 2.6, 0])
        rows = [("10 of 12", "papers had a question from this chapter", SKY),
                ("6 papers", "\"tangents from an external point are equal\" proof (2015, 2019, 2020, 2022, 2023, 2024)", AMBER),
                ("2 papers", "\"tangent ⊥ radius\" proof (2025, 2026)", CORAL),
                ("2026–27", "blueprint allocation: 1 × 2 marks and 1 × 3 marks", GREEN),
                ("Also", "one-markers on the 90° angle and tangent lengths; 2019 OR = Ex 10.2 Q9", LAV)]
        tb = VGroup()
        for a, b, col in rows:
            r = VGroup(chip(a, col, 18), tx(b, 22, INK, MEDIUM)).arrange(RIGHT, buff=0.3)
            tb.add(r)
        tb.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, 0.3, 0])
        if tb.width > 12.8:
            tb.scale_to_fit_width(12.8)
        with self.say("Here is what the twelve verified papers we checked show. This chapter appeared in ten of them."):
            self.play(FadeIn(hd), FadeIn(tb[0]), run_time=0.6)
        with self.say("The proof that tangents from an external point are equal appeared in six papers: twenty fifteen, twenty nineteen, twenty twenty, twenty twenty-two, twenty twenty-three and twenty twenty-four."):
            self.play(FadeIn(tb[1]), run_time=0.5)
        with self.say("The proof that the tangent is perpendicular to the radius came in twenty twenty-five and again in twenty twenty-six."):
            self.play(FadeIn(tb[2]), run_time=0.5)
        with self.say("The current blueprint gives this chapter one two-mark and one three-mark question."):
            self.play(FadeIn(tb[3]), run_time=0.5)
        with self.say("The one-markers keep using the ninety degree angle and equal tangent lengths."):
            self.play(FadeIn(tb[4]), run_time=0.5)
        note(self, "This is past evidence, not a prediction. Learn both proofs and practise the whole exercise.", y=-2.6)
        with self.say("That is what happened in the past, not a prediction. Learn both theorem proofs well, and practise the whole exercise."):
            self.wait(0.5)
        self.wait(0.6)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "Two parallel tangents of a circle are 10 cm apart. Find the radius.", "Q4"),
              ("Model", "In the Q9 figure, ∠OAB = 35°. Find ∠OBA.", "they add to 90°"),
              ("Model", "A parallelogram circumscribes a circle; one side is 6 cm. Find its perimeter.", "Q11"),
              ("Model", "ABCD circumscribes a circle with centre O; ∠AOB = 110°. Find ∠COD.", "Q13")]
        practice_board(self, "ACE model questions", qs, "Four for you. Pause now. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "10 cm is a diameter → r = 5 cm"), ("2", "90° − 35° = 55°"),
                           ("3", "rhombus → 4 × 6 = 24 cm"), ("4", "180° − 110° = 70°")],
                    "Answers. Five centimetres. Fifty-five degrees. Twenty-four centimetres. And seventy degrees.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Q4", "tangents at ends of a diameter are parallel", GREEN),
                   ("Q9 = 2019", "parallel tangents + third tangent → ∠AOB = 90°", AMBER),
                   ("Q10", "∠ between tangents + ∠ at centre = 180°", LAV),
                   ("Q11", "parallelogram around a circle is a rhombus", SKY),
                   ("Q13", "opposite sides: supplementary angles at O", CORAL)],
                  ["Quick recap.", "Tangents at the ends of a diameter are parallel.", "With two parallel tangents and a third, angle A O B is ninety.",
                   "The angle between tangents and the angle at the centre are supplementary.", "A parallelogram around a circle is a rhombus.",
                   "And opposite sides of a circumscribed quadrilateral make supplementary angles at the centre."],
                  "CHAPTER 10 COMPLETE", "Next: Ch 11 · Areas Related to Circles", "Sectors, segments and shaded regions",
                  "That completes chapter ten. Next in the book: areas related to circles. See you there!")
