import sys
sys.path.insert(0, "/tmp/ace/c10")
from p10 import *
from p10 import _QB, _ell


def note(scene, text, y=-3.05):
    scene.play(FadeIn(scene.note(text, MUTED, y=y, size=18)), run_time=0.4)


def F(n, d, s=26, c=INK):
    return frac(n, d, s, c)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 10  ·  VIDEO 3", "Putting the theorems to work:", "Tangent Problems Solved",
                  "Welcome back to ACE. Two theorems, many problems. Today we work through the textbook's three examples, the triangle drawn around a circle, and a board question from twenty fifteen.",
                  ["Example 1 and Q7", "Example 2: ∠PTQ = 2∠OPQ", "Example 3: tangents at the ends of a chord",
                   "Q12: the triangle around a circle", "Board 2015 and Q8: equal tangents add up", "Practice with answers"],
                  [("First the three textbook examples, one by one.", 2),
                   ("Then the circumscribed triangle and quadrilateral, using equal tangents.", 3)])


# =================================================================== P1 Example 1 + Q7
class P1(AceScene):
    part = (1, "Example 1 and Q7")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Example 1", ["Prove that in two concentric circles, the chord of the larger circle, which touches the smaller circle, is bisected at the point of contact."], GREEN, y=2.7, size=27)
        show_q(self, g, "Example one. Two circles with the same centre. A chord of the big circle touches the small circle. Prove it is cut in half at the point of contact.", think=3)
        c = (4.4, -0.5)
        R, r = 1.7, 0.95
        O = V(*c)
        Pp = on_c(c, r, -90)
        hw = np.sqrt(R * R - r * r)
        A, B = Pp + V(-hw, 0), Pp + V(hw, 0)
        fig = VGroup(circ(c, R, SKY), circ(c, r, LAV), seg(A, B, AMBER, 4), seg(O, Pp, CORAL, 3), dot(O), dot(Pp, AMBER),
                     lab("O", O, UP, 20, buff=0.08), lab("A", A, LEFT, 20, buff=0.08), lab("B", B, RIGHT, 20, buff=0.08), lab("P", Pp, DOWN, 20, buff=0.1),
                     lab("C₁", on_c(c, R, 135), UL, 18, SKY, 0.05), lab("C₂", on_c(c, r, 135), DR, 18, LAV, 0.05))
        self.play(FadeIn(fig), run_time=0.6)
        rows = [("Given: concentric circles C₁, C₂, centre O;", None),
                ("chord AB of C₁ touches C₂ at P.  To prove: AP = BP.", None),
                ("Join OP. AB is a tangent to C₂ at P.", None),
                ("OP ⊥ AB", "Theorem 10.1"),
                ("AB is a chord of C₁ and OP ⊥ AB", None),
                ("So OP bisects AB:  AP = BP", "⊥ from centre bisects chord")]
        lines = ["Given: two concentric circles with centre O, and a chord A B of the bigger circle,",
                 "which touches the smaller circle at P. We prove A P equals B P.",
                 "Join O P. For the small circle, A B is a tangent at P, and O P is a radius.",
                 "So by theorem ten point one, O P is perpendicular to A B.",
                 "Now look at the big circle. A B is its chord, and O P is the perpendicular from the centre.",
                 "The perpendicular from the centre to a chord bisects the chord. So A P equals B P. Proved."]
        proof(self, rows, lines, x=-6.6, y=0.75, size=23, rx=-1.9, buff=0.43)
        self.play(Create(rt(Pp, O, B, 0.17, GREEN)), run_time=0.4)
        self.sfx("correct", -12)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 10.2  ·  Q7", ["Two concentric circles are of radii 5 cm and 3 cm. Find the length of the chord of the larger circle which touches the smaller circle."], GREEN, y=2.6, size=27)
        show_q(self, g, "Exercise question seven uses this result. Radii five and three. Find the chord.", think=4)
        self.play(FadeIn(fig), run_time=0.5)
        calc(self, ["OP = 3,  OA = 5,  ∠OPA = 90°",
                    "AP = √(5² − 3²) = √16 = 4 cm",
                    "AB = 2 × AP = 8 cm"],
             ["O P is the small radius, three. O A is the big radius, five. And the angle at P is ninety.",
              "Pythagoras: A P is root of twenty-five minus nine, four.",
              "The chord is bisected at P, so A B is twice four: eight centimetres."],
             x=-6.0, y=0.4, size=28)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 Example 2
class P2(AceScene):
    part = (2, "Example 2: ∠PTQ = 2∠OPQ")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Example 2", ["Two tangents TP and TQ are drawn to a circle with centre O from an external point T. Prove that ∠PTQ = 2 ∠OPQ."], LAV, y=2.7, size=27)
        show_q(self, g, "Example two. Tangents T P and T Q from an external point T. Prove that angle P T Q is twice angle O P Q.", think=3)
        c = (3.6, -0.5)
        r = 1.25
        O = V(*c)
        T = V(6.4, -0.5)
        Pp, Q = touch_points(c, r, T)
        fig = VGroup(circ(c, r, SKY), seg(T, Pp, AMBER, 4), seg(T, Q, AMBER, 4), seg(Pp, Q, CORAL, 3), seg(O, Pp, INK, 2), dot(O), dot(T, AMBER),
                     lab("O", O, LEFT, 20, buff=0.1), lab("P", Pp, UP, 20, buff=0.1), lab("Q", Q, DOWN, 20, buff=0.1), lab("T", T, RIGHT, 20, buff=0.1),
                     rt(Pp, O, T, 0.16, GREEN))
        self.play(FadeIn(fig), run_time=0.6)
        rows = [("Let ∠PTQ = θ.", None),
                ("TP = TQ, so ΔTPQ is isosceles", "Theorem 10.2"),
                ("∠TPQ = ∠TQP = ½(180° − θ) = 90° − ½θ", None),
                ("∠OPT = 90°", "Theorem 10.1"),
                ("∠OPQ = ∠OPT − ∠TPQ = 90° − (90° − ½θ)", None),
                ("∠OPQ = ½θ = ½∠PTQ", None),
                ("So ∠PTQ = 2∠OPQ", None)]
        lines = ["Call the angle between the tangents theta.",
                 "The two tangents from T are equal, so triangle T P Q is isosceles.",
                 "Its base angles are equal, each half of one eighty minus theta: ninety minus half theta.",
                 "The radius O P meets the tangent T P at ninety degrees.",
                 "So angle O P Q is ninety minus angle T P Q.",
                 "That leaves exactly half theta.",
                 "So angle P T Q is twice angle O P Q. Proved."]
        proof(self, rows, lines, x=-6.6, y=1.15, size=23, rx=-1.6, buff=0.45)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P3 Example 3
class P3(AceScene):
    part = (3, "Example 3: tangents at the ends of a chord")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Example 3", ["PQ is a chord of length 8 cm of a circle of radius 5 cm. The tangents at P and Q intersect at a point T. Find the length TP."], SKY, y=2.7, size=27)
        show_q(self, g, "Example three. A chord P Q of length eight in a circle of radius five. The tangents at P and Q meet at T. Find T P.", think=5)
        s = 0.27
        O = V(-5.6, -0.6)
        Rr = O + V(3 * s, 0)
        Pp, Q = Rr + V(0, 4 * s), Rr + V(0, -4 * s)
        T = O + V(25 / 3 * s, 0)
        fig = VGroup(circ((O[0], O[1]), 5 * s, SKY), seg(Pp, Q, CORAL, 3), seg(T, Pp, AMBER, 4), seg(T, Q, AMBER, 4), seg(O, T, INK, 2), seg(O, Pp, INK, 2),
                     rt(Rr, Pp, T, 0.13, GREEN), rt(Pp, O, T, 0.13, GREEN), dot(O),
                     lab("O", O, LEFT, 18, buff=0.08), lab("P", Pp, UP, 18, buff=0.1), lab("Q", Q, DOWN, 18, buff=0.1), lab("T", T, RIGHT, 18, buff=0.08), lab("R", Rr, DR, 16, MUTED, 0.04))
        self.play(FadeIn(fig), run_time=0.6)
        calc(self, ["ΔTPQ is isosceles and TO bisects ∠PTQ, so OT ⊥ PQ",
                    "PR = RQ = 4 cm;  OR = √(5² − 4²) = 3 cm",
                    "∠TPR = ∠POR  (both = 90° − ∠RPO), so ΔTRP ~ ΔPRO",
                    ["", F("TP", "PO"), "=", F("RP", "RO"), "→", F("TP", "5"), "=", F("4", "3"), "→  TP =", F("20", "3"), "cm"]],
             ["Join O T, meeting P Q at R. T P equals T Q and O T bisects the angle at T, so O T is perpendicular to P Q and cuts it in half.",
              "So P R is four. In right triangle O R P, O R is root of twenty-five minus sixteen: three.",
              "Angle T P R plus angle R P O is ninety, and angle P O R plus angle R P O is also ninety. So angle T P R equals angle P O R, and the right triangles T R P and P R O are similar.",
              "Corresponding sides: T P over P O equals R P over R O. T P over five is four over three. T P is twenty over three centimetres."],
             x=-2.9, y=0.85, size=24)
        self.sfx("correct", -12)
        note(self, "The textbook also shows a Pythagoras method (TP = x, TR = y). Both give TP = 20/3 ≈ 6.67 cm.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P4 Q12 triangle
class P4(AceScene):
    part = (4, "Q12: the triangle around a circle")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 10.2  ·  Q12", ["A triangle ABC is drawn to circumscribe a circle of radius 4 cm such that the segments BD and DC into which BC is divided by the point of contact D are of lengths 8 cm and 6 cm respectively. Find the sides AB and AC."], AMBER, y=2.6, size=25)
        show_q(self, g, "Question twelve. A triangle drawn around a circle of radius four. B D is eight and D C is six. Find A B and A C.", think=6)
        s = 0.16
        base = V(-6.6, -2.65)
        B, C, A = base, base + V(14 * s, 0), base + V(9 * s, 12 * s)
        I = base + V(8 * s, 4 * s)
        D = base + V(8 * s, 0)
        # touch points on AB and AC: tangent length from B is 8, from C is 6
        Fp = B + (A - B) / np.linalg.norm(A - B) * 8 * s
        E = C + (A - C) / np.linalg.norm(A - C) * 6 * s
        fig = VGroup(Polygon(A, B, C, stroke_color=INK, stroke_width=3), circ((I[0], I[1]), 4 * s, SKY), dot(I), dot(D, AMBER), dot(E, AMBER), dot(Fp, AMBER),
                     lab("A", A, UP, 18, buff=0.08), lab("B", B, DL, 18, buff=0.05), lab("C", C, DR, 18, buff=0.05), lab("D", D, DOWN, 16, buff=0.06),
                     lab("E", E, RIGHT, 16, buff=0.06), lab("F", Fp, LEFT, 16, buff=0.06))
        self.play(FadeIn(fig), run_time=0.6)
        calc(self, ["Tangents: AF = AE = x,  BF = BD = 8,  CE = CD = 6",
                    "AB = x + 8,  AC = x + 6,  BC = 14;  s = x + 14",
                    "Area = r × s = 4(x + 14)   (three triangles at the centre)",
                    "Heron: √((x + 14)·x·6·8) = 4(x + 14)",
                    "48x(x + 14) = 16(x + 14)²  →  3x = x + 14  →  x = 7",
                    "AB = 15 cm,  AC = 13 cm"],
             ["Use equal tangents from each vertex. From A, call both tangents x. From B, both are eight. From C, both are six.",
              "So A B is x plus eight, A C is x plus six, and B C is fourteen. Half the perimeter, s, is x plus fourteen.",
              "Joining the centre to A, B and C splits the triangle into three triangles, each with height four. Their total area is four times s.",
              "Heron's formula gives the same area: root of s, times s minus each side.",
              "Square both sides and cancel x plus fourteen: three x equals x plus fourteen, so x is seven.",
              "A B is fifteen centimetres and A C is thirteen centimetres."],
             x=-3.9, y=0.95, size=24)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P5 2015 Q27 + Q8
class P5(AceScene):
    part = (5, "Board 2015 and Q8: equal tangents add up")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2015  ·  Q27  ·  2 marks", ["In the given figure, AB, BC and AC are tangents to the circle at P, Q and R. If AB = AC, show that Q is the mid-point of BC."], CORAL, y=2.7, size=27)
        show_q(self, g, "Twenty fifteen, question twenty-seven. A triangle around a circle with A B equal to A C. Show that Q, the point of contact on B C, is its midpoint.", think=4)
        I = V(-5.0, -1.25)
        vs = tang_poly((I[0], I[1]), 0.8, [-90, 30, 150])
        Cc, A, B = vs[0], vs[1], vs[2]
        Bv, Cv, Av = vs[2], vs[0], vs[1]
        Qp, Rp, Pp = on_c((I[0], I[1]), 0.8, -90), on_c((I[0], I[1]), 0.8, 30), on_c((I[0], I[1]), 0.8, 150)
        fig = VGroup(Polygon(*vs, stroke_color=INK, stroke_width=3), circ((I[0], I[1]), 0.8, SKY), dot(Qp, AMBER), dot(Rp, AMBER), dot(Pp, AMBER),
                     lab("A", vs[1], UP, 18, buff=0.06), lab("B", vs[2], DL, 18, buff=0.05), lab("C", vs[0], DR, 18, buff=0.05),
                     lab("Q", Qp, DOWN, 16, buff=0.06), lab("R", Rp, UR, 16, buff=0.04), lab("P", Pp, UL, 16, buff=0.04))
        self.play(FadeIn(fig), run_time=0.6)
        rows = [("AP = AR", "tangents from A"),
                ("AB − AP = AC − AR, so BP = CR", "AB = AC"),
                ("BQ = BP and CQ = CR", "tangents from B, C"),
                ("So BQ = CQ: Q is the mid-point of BC", None)]
        lines = ["From A, the tangents A P and A R are equal.",
                 "A B equals A C. Take away the equal tangents: B P equals C R.",
                 "From B, B Q equals B P. From C, C Q equals C R.",
                 "So B Q equals C Q, and Q is the midpoint of B C."]
        proof(self, rows, lines, x=-3.4, y=0.75, size=24, rx=1.6, buff=0.5)
        self.sfx("correct", -12)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 10.2  ·  Q8", ["A quadrilateral ABCD is drawn to circumscribe a circle. Prove that AB + CD = AD + BC."], GREEN, y=2.7, size=27)
        show_q(self, g, "Question eight. A quadrilateral drawn around a circle. Prove A B plus C D equals A D plus B C.", think=3)
        I = V(-4.9, -1.1)
        angs = [-90, 10, 100, 190]
        vs = tang_poly((I[0], I[1]), 0.95, angs)
        tp = [on_c((I[0], I[1]), 0.95, a) for a in angs]
        # vertices: between touch points; name them D, C, B, A going round from bottom-right
        names = ["C", "B", "A", "D"]
        dirs = [DR, UR, UL, DL]
        fig = VGroup(Polygon(*vs, stroke_color=INK, stroke_width=3), circ((I[0], I[1]), 0.95, SKY), *[dot(p, AMBER) for p in tp],
                     *[lab(n, v, d, 18, buff=0.05) for n, v, d in zip(names, vs, dirs)],
                     lab("S", tp[0], DOWN, 16, buff=0.06), lab("R", tp[1], RIGHT, 16, buff=0.06), lab("Q", tp[2], UP, 16, buff=0.06), lab("P", tp[3], LEFT, 16, buff=0.06))
        self.play(FadeIn(fig), run_time=0.6)
        rows = [("Let the sides touch the circle at P, Q, R, S.", None),
                ("AP = AQ,  BQ = BR,  CR = CS,  DS = DP", "Theorem 10.2"),
                ("Add:  AQ + BQ + CS + DS = AP + BR + CR + DP", None),
                ("(AQ + QB) + (CS + SD) = (AP + PD) + (BR + RC)", None),
                ("AB + CD = AD + BC", None)]
        lines = ["Let the sides touch the circle at P, Q, R and S.",
                 "Tangents from each corner are equal. A P equals A Q, B Q equals B R, C R equals C S, and D S equals D P.",
                 "Add all four equations.",
                 "Group the pieces into whole sides.",
                 "A B plus C D equals A D plus B C. Proved."]
        proof(self, rows, lines, x=-3.3, y=0.75, size=23, rx=1.7, buff=0.48)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "Concentric circles of radii 13 cm and 5 cm. Find the chord of the larger touching the smaller.", "twice √(13² − 5²)"),
              ("Model", "TP, TQ are tangents and ∠OPQ = 25°. Find ∠PTQ.", "Example 2"),
              ("Model", "A quadrilateral circumscribes a circle: AB = 6, BC = 7, CD = 4. Find AD.", "AB + CD = AD + BC"),
              ("Model", "ΔABC circumscribes a circle; tangents from A, B, C are 3, 4 and 5 cm. Find its perimeter.", "each length twice")]
        practice_board(self, "ACE model questions", qs, "Four for you. Pause now. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "2 × 12 = 24 cm"), ("2", "2 × 25° = 50°"),
                           ("3", "6 + 4 = AD + 7 → AD = 3 cm"), ("4", "2(3 + 4 + 5) = 24 cm")],
                    "Answers. Twenty-four centimetres. Fifty degrees. Three centimetres. And twenty-four centimetres.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Concentric", "chord touching inner circle is bisected", GREEN),
                   ("Example 2", "∠PTQ = 2∠OPQ", LAV),
                   ("Example 3", "OT ⊥ PQ; similar right triangles; TP = 20/3", SKY),
                   ("Triangle", "call the tangent from each vertex x, y, z", AMBER),
                   ("Quadrilateral", "AB + CD = AD + BC", CORAL)],
                  ["Quick recap.", "A chord touching the inner circle is cut in half.", "The angle between tangents is twice angle O P Q.",
                   "Tangents at the ends of a chord: use the perpendicular and similar triangles.",
                   "Around a triangle, give each vertex its tangent length.", "Around a quadrilateral, opposite sides add up to the same total."],
                  "NEXT VIDEO", "Ch 10 · Video 4:  Tangent Proofs, Board Questions Solved", "2019 OR, Exercise 10.2 proofs and what past papers show",
                  "Next time: the remaining proofs, including the twenty nineteen OR question, and what the past papers show. See you!")
