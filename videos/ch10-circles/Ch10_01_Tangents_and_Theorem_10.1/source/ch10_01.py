import sys
sys.path.insert(0, "/tmp/ace/c10")
from p10 import *
from p10 import _QB, _ell


def note(scene, text, y=-3.05):
    scene.play(FadeIn(scene.note(text, MUTED, y=y, size=18)), run_time=0.4)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 10  ·  VIDEO 1", "Touching a circle:", "Tangents and Theorem 10.1",
                  "Welcome to ACE. Chapter ten is about tangents: lines that just touch a circle. It is small, but it appeared in ten of the twelve board papers we checked.",
                  ["Line and circle: three cases", "Theorem 10.1, proved (board 2025 = 2026)", "Board one-markers on tangents",
                   "Exercise 10.1 solved", "Board 2021, 2023 and 2026: using the 90°", "Practice with answers"],
                  [("First, how a line can meet a circle, then the big theorem the board asked in twenty twenty-five and again in twenty twenty-six.", 3),
                   ("Then the one-markers, the textbook exercise, and three board questions that use the right angle.", 3)])


# =================================================================== P1 three cases
class P1(AceScene):
    part = (1, "Line and circle: three cases")

    def construct(self):
        self.backdrop()
        self.open_part()
        xs = [-4.4, 0.0, 4.4]
        r = 1.15
        cy = 0.95
        figs = []
        # (i) non-intersecting
        c0 = (xs[0], cy)
        f0 = VGroup(circ(c0, r, SKY), seg(V(xs[0] - 1.9, cy + 1.6), V(xs[0] + 1.9, cy + 1.6), MUTED),
                    lab("P", V(xs[0] - 1.9, cy + 1.6), LEFT, 18), lab("Q", V(xs[0] + 1.9, cy + 1.6), RIGHT, 18))
        # (ii) secant
        c1 = (xs[1], cy)
        A1, B1 = on_c(c1, r, 160), on_c(c1, r, 20)
        d = (B1 - A1) / np.linalg.norm(B1 - A1)
        f1 = VGroup(circ(c1, r, SKY), seg(A1 - 0.6 * d, B1 + 0.6 * d, CORAL), dot(A1, CORAL), dot(B1, CORAL),
                    lab("A", A1, UL, 18, buff=0.05), lab("B", B1, UR, 18, buff=0.05))
        # (iii) tangent
        c2 = (xs[2], cy)
        T = on_c(c2, r, 90)
        f2 = VGroup(circ(c2, r, SKY), tangent_at(c2, r, 90, 1.9, GREEN), dot(T, GREEN), lab("A", T, UP, 18, buff=0.1))
        names = [("Non-intersecting line", "no common point", MUTED), ("Secant", "two common points", CORAL), ("Tangent", "exactly one common point", GREEN)]
        lines = ["A line and a circle can meet in three ways. First, the line misses the circle completely. No common point. It is called a non-intersecting line.",
                 "Second, the line cuts the circle at two points, A and B. That line is a secant.",
                 "Third, the line touches the circle at exactly one point. That line is a tangent, and the common point is called the point of contact."]
        for x, f, (n, s, col), ln in zip(xs, [f0, f1, f2], names, lines):
            t = VGroup(tx(n, 26, col, BOLD), tx(s, 20, MUTED, MEDIUM)).arrange(DOWN, buff=0.1).move_to([x, -1.05, 0])
            with self.say(ln):
                self.play(FadeIn(f), FadeIn(t, shift=UP * 0.2), run_time=0.7)
        facts = VGroup(tx("One tangent at each point of a circle  ·  a circle has infinitely many tangents", 22, SKY, SEMIBOLD),
                       tx("At most two tangents can be parallel to a given line", 22, SKY, SEMIBOLD)).arrange(DOWN, buff=0.15).move_to([0, -2.05, 0])
        with self.say("At each point of a circle there is exactly one tangent, so a circle has infinitely many tangents. And at most two of them can be parallel to a given line, one on each side."):
            self.play(FadeIn(facts), run_time=0.6)
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 Theorem 10.1
class P2(AceScene):
    part = (2, "Theorem 10.1, proved")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2025  ·  Q26  =  SSLC 2026  ·  Q26  ·  3 marks", ["Prove that \"The tangent at any point of a circle is perpendicular to the radius through the point of contact\"."], AMBER, y=2.75, size=27)
        show_q(self, g, "Twenty twenty-five, question twenty-six. Word for word the same in twenty twenty-six. Prove that the tangent at any point is perpendicular to the radius through the point of contact. This is theorem ten point one.", think=3)
        c = (4.4, -0.2)
        r = 1.3
        Pp = on_c(c, r, -90)
        O = V(*c)
        X, Y = Pp + V(-2.1, 0), Pp + V(2.1, 0)
        Q = Pp + V(1.5, 0)
        fig = VGroup(circ(c, r, SKY), seg(X, Y, AMBER, 4), seg(O, Pp, INK, 3), dot(O), dot(Pp, AMBER),
                     lab("O", O, UP, 20, buff=0.08), lab("P", Pp, DOWN, 20, buff=0.1), lab("X", X, DOWN, 20, buff=0.1), lab("Y", Y, DOWN, 20, buff=0.1))
        self.play(FadeIn(fig), run_time=0.6)
        oq = VGroup(seg(O, Q, CORAL, 3), dot(Q, CORAL), lab("Q", Q, DOWN, 20, CORAL, 0.1))
        rows = [("Given: circle, centre O; tangent XY at P.", None),
                ("To prove: OP ⊥ XY.", None),
                ("Take any point Q on XY, other than P. Join OQ.", "construction"),
                ("Q lies outside the circle.", "else XY would be a secant"),
                ("So OQ > OP.", "OP is a radius"),
                ("This is true for every point of XY except P.", None),
                ("So OP is the shortest distance from O to XY.", None),
                ("The shortest one is the perpendicular:  OP ⊥ XY.", None)]
        lines = ["Write what is given. A circle with centre O, and a tangent X Y touching it at P.",
                 "We must prove that O P is perpendicular to X Y.",
                 None,
                 "Q must lie outside the circle. If it were inside, the line would cut the circle twice and be a secant, not a tangent.",
                 "So O Q is longer than the radius O P.",
                 "And this happens for every point of X Y except P itself.",
                 "So O P is the shortest distance from O to the line.",
                 "Of all the segments from a point to a line, the shortest is the perpendicular. So O P is perpendicular to X Y. Proved."]
        out = VGroup()
        for i, (row, ln) in enumerate(zip(rows, lines)):
            if i == 2:
                with self.say("Construction. Take any other point Q on the line X Y and join O Q."):
                    self.play(FadeIn(oq), run_time=0.5)
                    out.add(proof(self, [row], [None], x=-6.6, y=1.0 - i * 0.42, size=23, rx=-1.2))
            else:
                out.add(proof(self, [row], [ln], x=-6.6, y=1.0 - i * 0.42, size=23, rx=-1.2))
        self.play(Create(rt(Pp, O, Y, 0.22, GREEN)), run_time=0.4)
        self.sfx("correct", -12)
        note(self, "Typical step marking: figure with given and to prove 1; OQ > OP for every Q 1; conclusion 1. The official key may differ.", y=-2.75)
        self.wait(0.8)
        self.close_part()


# =================================================================== P3 one-markers
class P3(AceScene):
    part = (3, "Board one-markers on tangents")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = mcq2("SSLC 2022  ·  Q6  ·  1 mark", "In a circle, the angle between the tangent and the radius at the point of contact is",
                 ["30°", "60°", "90°", "180°"], SKY, y=1.4)
        show_mcq(self, g, "Twenty twenty-two, question six. The angle between the tangent and the radius at the point of contact?", think=3)
        with self.say("Ninety degrees, by theorem ten point one. Option C. Twenty seventeen asked the same idea: its answer was also ninety degrees."):
            mark_option(self, g, 2, True)
        t = tx("SSLC 2017 Q3 asked the same: angle between a radius and the tangent at its end = 90°", 22, MUTED, MEDIUM).move_to([0, -1.6, 0])
        self.play(FadeIn(t), run_time=0.4)
        self.wait(0.6)
        self.clear_content(0.5)

        g = mcq2("SSLC 2024  ·  Q5  ·  1 mark", "The secant of the circle in the figure, is", ["MN", "OE", "CD", "AB"], CORAL, y=2.3)
        self.play(FadeIn(g), run_time=0.5)
        c = (-3.6, -1.3)
        r = 1.15
        O = V(*c)
        Pt = on_c(c, r, 90)
        M, N = on_c(c, r, 200) + V(-0.7, -0.25), on_c(c, r, 20) + V(0.7, 0.25)
        C_, D_ = on_c(c, r, 235), on_c(c, r, 305)
        E = on_c(c, r, 160)
        fig = VGroup(circ(c, r, SKY), tangent_at(c, r, 90, 1.7, AMBER), seg(M, N, CORAL), seg(C_, D_, LAV), seg(O, E, GREEN), dot(O),
                     lab("A", Pt + V(-1.7, 0), LEFT, 18), lab("B", Pt + V(1.7, 0), RIGHT, 18), lab("P", Pt, UP, 18, buff=0.08),
                     lab("M", M, LEFT, 18), lab("N", N, RIGHT, 18), lab("C", C_, DL, 18, buff=0.05), lab("D", D_, DR, 18, buff=0.05),
                     lab("E", E, LEFT, 18, buff=0.08), lab("O", O, DOWN, 18, buff=0.08))
        self.play(FadeIn(fig), run_time=0.6)
        with self.say("Twenty twenty-four, question five. Which line is the secant? Look at the figure."):
            self.wait(3.0)
        rows = VGroup(tx("AB touches at P only → tangent", 24, AMBER, SEMIBOLD), tx("CD ends on the circle → chord", 24, LAV, SEMIBOLD),
                      tx("OE → radius", 24, GREEN, SEMIBOLD), tx("MN cuts the circle at two points → secant", 24, CORAL, BOLD)).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([2.4, -1.3, 0])
        with self.say("A B touches only at P: a tangent. C D is a segment ending on the circle: a chord. O E is a radius. M N is a line cutting the circle at two points: the secant. Option A."):
            self.play(LaggedStart(*[FadeIn(x) for x in rows], lag_ratio=0.5), run_time=2.0)
            mark_option(self, g, 0, True)
        self.wait(0.6)
        self.clear_content(0.5)

        g = mcq2("SSLC 2021  ·  Q34  ·  1 mark", "The wrong statement in the following is",
                 ["a tangent to a circle touches the circle exactly at one point",
                  "when a straight line is drawn to a circle it always passes through a point on the circle",
                  "the point common to the circle and its tangent is called the point of contact",
                  "the tangent drawn at any point to a circle is perpendicular to the radius at the point of contact"], LAV, y=0.9, size=22)
        show_mcq(self, g, "Twenty twenty-one, question thirty-four. Find the wrong statement.", think=5)
        with self.say("B is wrong. A line does not always meet the circle. A non-intersecting line has no common point at all. A, C and D are all true."):
            mark_option(self, g, 1, False)
        self.wait(0.8)
        self.close_part()


# =================================================================== P4 Exercise 10.1
class P4(AceScene):
    part = (4, "Exercise 10.1 solved")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 10.1  ·  Q1, Q2", ["1. How many tangents can a circle have?", "2. Fill in the blanks: (i) A tangent to a circle intersects it in ___ point(s). (ii) A line intersecting a circle in two points is called a ___. (iii) A circle can have ___ parallel tangents at the most. (iv) The common point of a tangent to a circle and the circle is called ___."], GREEN, y=2.6, size=24)
        show_q(self, g, "Exercise ten point one. Questions one and two are quick checks.", think=4)
        calc(self, ["1.  Infinitely many (one at every point)",
                    "2. (i) one   (ii) secant   (iii) two   (iv) point of contact"],
             ["One: a circle has infinitely many tangents, one at each of its points.",
              "Two: one point. A secant. Two parallel tangents at most. And the point of contact."],
             x=-6.0, y=-0.2, size=28)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("Textbook  ·  Exercise 10.1  ·  Q3", "A tangent PQ at a point P of a circle of radius 5 cm meets a line through the centre O at a point Q so that OQ = 12 cm. Length PQ is",
                 ["12 cm", "13 cm", "8.5 cm", "√119 cm"], GREEN, y=2.0)
        show_mcq(self, g, "Question three. Radius five, O Q twelve. Find the tangent P Q.", think=5)
        c = (-4.6, -1.4)
        r = 0.75
        O = V(*c)
        Pp = on_c(c, r, 90)
        Q = Pp + V(1.75, 0)
        fig = VGroup(circ(c, r, SKY), seg(Pp + V(-0.6, 0), Q + V(0.3, 0), AMBER), seg(O, Pp), seg(O, Q, CORAL), rt(Pp, O, Q, 0.16, GREEN),
                     lab("O", O, DOWN, 18, buff=0.08), lab("P", Pp, UP, 18, buff=0.08), lab("Q", Q, UP, 18, buff=0.08), lab("5", (O + Pp) / 2, LEFT, 16, MUTED, 0.06), lab("12", (O + Q) / 2, DOWN, 16, MUTED, 0.04))
        self.play(FadeIn(fig), run_time=0.5)
        calc(self, ["∠OPQ = 90°  (tangent ⊥ radius)",
                    "PQ² = OQ² − OP² = 144 − 25 = 119",
                    "PQ = √119 cm"],
             ["The radius O P is perpendicular to the tangent, so triangle O P Q is right-angled at P.",
              "Pythagoras: twelve squared minus five squared, one forty-four minus twenty-five, one nineteen.",
              "P Q is root one nineteen. Option D."],
             x=-1.9, y=-0.5, size=27)
        mark_option(self, g, 3, True)
        note(self, "Exercise 10.1 Q4 (draw a tangent and a secant parallel to a line) is a construction: try it with a ruler.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P5 board numericals
class P5(AceScene):
    part = (5, "Board 2021, 2023, 2026: using the 90°")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = mcq2("SSLC 2023  ·  Q5  ·  1 mark", "In the given figure, PB is a tangent drawn at the point A to the circle with centre 'O'. If ∠AOP = 45°, then the measure of ∠OPA is",
                 ["45°", "90°", "35°", "65°"], SKY, y=2.1)
        show_mcq(self, g, "Twenty twenty-three, question five. P B is a tangent at A, and angle A O P is forty-five. Find angle O P A.", think=4)
        c = (-4.8, -1.6)
        r = 0.8
        O = V(*c)
        A = on_c(c, r, 90)
        Pp = A + V(r, 0)
        fig = VGroup(circ(c, r, SKY), seg(A + V(-1.2, 0), Pp + V(0.5, 0), AMBER), seg(O, A), seg(O, Pp, CORAL), rt(A, O, Pp, 0.15, GREEN),
                     lab("O", O, DOWN, 18, buff=0.08), lab("A", A, UP, 18, buff=0.08), lab("P", Pp, UP, 18, buff=0.08))
        self.play(FadeIn(fig), run_time=0.5)
        calc(self, ["∠OAP = 90°  (tangent ⊥ radius)", "∠OPA = 180° − 90° − 45° = 45°"],
             ["The radius O A meets the tangent at ninety degrees.", "Angles of the triangle add to one eighty. One eighty minus ninety minus forty-five: forty-five degrees. Option A."],
             x=-2.8, y=-0.6, size=28)
        mark_option(self, g, 0, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2021  ·  Q32  ·  1 mark", "In the given figure AT is a tangent drawn at the point A to the circle with centre O such that OT = 4 cm. If ∠OTA = 30° then AT is",
                 ["4 cm", "2 cm", "2√3 cm", "4√3 cm"], LAV, y=2.1)
        show_mcq(self, g, "Twenty twenty-one, question thirty-two. O T is four, angle O T A is thirty. Find the tangent A T.", think=4)
        c = (-5.2, -1.6)
        r = 0.7
        O = V(*c)
        A = on_c(c, r, 90)
        T = A + V(r * np.sqrt(3), 0)
        fig = VGroup(circ(c, r, SKY), seg(A + V(-0.8, 0), T + V(0.3, 0), AMBER), seg(O, A), seg(O, T, CORAL), rt(A, O, T, 0.14, GREEN),
                     lab("O", O, DOWN, 18, buff=0.08), lab("A", A, UP, 18, buff=0.08), lab("T", T, UP, 18, buff=0.08))
        self.play(FadeIn(fig), run_time=0.5)
        calc(self, ["∠OAT = 90°, so in right ΔOAT:", "AT = OT × cos 30° = 4 × √3/2 = 2√3 cm"],
             ["Again the right angle is at A, where the radius meets the tangent.", "A T is adjacent to the thirty degree angle, so it is O T times cos thirty: four times root three over two, two root three. Option C."],
             x=-3.2, y=-0.6, size=28)
        mark_option(self, g, 2, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("SSLC 2026  ·  Q24  ·  2 marks", ["AB is a tangent to the circle with centre 'O' and 'A' is the point of contact. If ∠OBA = 45°, then prove that ΔAOB is an isosceles triangle. If OB = 5√2 cm, then find the radius of the circle."], CORAL, y=2.6, size=26)
        show_q(self, g, "Twenty twenty-six, question twenty-four. A B is a tangent at A, angle O B A is forty-five. Prove the triangle is isosceles and find the radius if O B is five root two.", think=5)
        c = (-5.3, -1.7)
        r = 0.85
        O = V(*c)
        A = on_c(c, r, 90)
        B = A + V(r, 0)
        fig = VGroup(circ(c, r, SKY), seg(A + V(-0.9, 0), B + V(0.5, 0), AMBER), seg(O, A), seg(O, B, CORAL), rt(A, O, B, 0.15, GREEN),
                     lab("O", O, DOWN, 18, buff=0.08), lab("A", A, UP, 18, buff=0.08), lab("B", B, UP, 18, buff=0.08))
        self.play(FadeIn(fig), run_time=0.5)
        calc(self, ["∠OAB = 90°  (tangent ⊥ radius)",
                    "∠AOB = 180° − 90° − 45° = 45° = ∠OBA",
                    "Equal angles → OA = AB, so ΔAOB is isosceles",
                    "OA² + AB² = OB²  →  2r² = 50  →  r = 5 cm"],
             ["Angle O A B is ninety, because the radius is perpendicular to the tangent.",
              "So angle A O B is forty-five, the same as angle O B A.",
              "Sides opposite equal angles are equal: O A equals A B. The triangle is isosceles.",
              "Pythagoras: r squared plus r squared is fifty, so r squared is twenty-five and the radius is five centimetres."],
             x=-3.6, y=0.7, size=26)
        self.sfx("correct", -12)
        note(self, "Typical step marking: isosceles with reason 1, radius 1. The official key may differ.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "A point is 13 cm from the centre of a circle of radius 5 cm. Find the tangent length.", "Pythagoras"),
              ("Model", "AT is a tangent at A. OT = 10 cm and ∠OTA = 30°. Find the radius OA.", "sin 30°"),
              ("Model", "A tangent at A meets OP at P. ∠OPA = 35°. Find ∠AOP.", "∠OAP = 90°"),
              ("Model", "How many tangents can be drawn parallel to a given secant?", "one on each side")]
        practice_board(self, "ACE model questions", qs, "Four for you. Pause now. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "√(169 − 25) = 12 cm"), ("2", "OA = 10 × sin 30° = 5 cm"),
                           ("3", "180° − 90° − 35° = 55°"), ("4", "Two")],
                    "Answers. Twelve centimetres. Five centimetres. Fifty-five degrees. And two.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Secant", "meets the circle at 2 points", CORAL),
                   ("Tangent", "meets it at exactly 1 point (point of contact)", GREEN),
                   ("Thm 10.1", "tangent ⊥ radius at the point of contact", AMBER),
                   ("Proof", "OQ > OP for every other Q → OP shortest", SKY),
                   ("Use it", "find the 90°, then Pythagoras or trig", LAV)],
                  ["Quick recap.", "A secant meets the circle twice.", "A tangent meets it exactly once, at the point of contact.",
                   "The tangent is perpendicular to the radius there.", "Proof: every other point of the tangent is farther from O.",
                   "In problems, mark the ninety degree angle first."],
                  "NEXT VIDEO", "Ch 10 · Video 2:  Tangents From an External Point", "Theorem 10.2: the board's favourite proof",
                  "Next time: the two tangents from an outside point, and the proof the board asked five times. See you!")
