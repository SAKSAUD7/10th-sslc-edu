import sys
sys.path.insert(0, "/tmp/ace/c11")
from p11 import *
from p11 import _QB, _ell


def note(scene, text, y=-3.05):
    scene.play(FadeIn(scene.note(text, MUTED, y=y, size=18)), run_time=0.4)


def F(n, d, s=26, c=INK):
    return frac(n, d, s, c)


def P(x, y):
    return np.array([x, y, 0.0])


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 11  ·  VIDEO 4", "The 3-mark favourite:", "Shaded Regions: Board Questions Solved",
                  "Welcome back to ACE. This is the last video of chapter eleven. Shaded regions: a figure mixes a circle with a rectangle or a triangle, and you find the coloured part. We solve the board's own questions.",
                  ["The one rule: shaded = whole − unshaded", "Board 2020 (Q33)", "Board 2023 (Q30)",
                   "Board 2024 (Q29 OR)", "What past papers show", "Practice with answers"],
                  [("First the one rule, then three real board questions from twenty twenty, twenty twenty-three and twenty twenty-four.", 3),
                   ("Then what the last twelve papers show about this chapter.", 3)])


# =================================================================== P1 rule + 2020 Q33
class P1(AceScene):
    part = (1, "Board 2020 (Q33)")

    def construct(self):
        self.backdrop()
        self.open_part()
        rule = VGroup(chip("THE ONE RULE", AMBER, 22), tx("Shaded area = (whole figure) − (unshaded parts)", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.35).move_to([0, 0.6, 0])
        sub = tx("Name every piece as a shape you already know: sector, segment, triangle, rectangle.", 24, MUTED, MEDIUM).next_to(rule, DOWN, buff=0.5)
        with self.say("Every shaded region question uses one rule. Shaded area equals the whole figure minus the parts that are not shaded."):
            self.play(FadeIn(rule, shift=UP * 0.2), run_time=0.6)
        with self.say("The skill is to name every piece as a shape you already know: a sector, a segment, a triangle or a rectangle."):
            self.play(FadeIn(sub), run_time=0.5)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("SSLC 2020  ·  Q33  ·  3 marks", ["ABCD is a rectangle of length 20 cm and breadth 10 cm. OAPB is a sector of a circle of radius 10√2 cm. Calculate the area of the shaded region. (Take π = 3.14)"], CORAL, y=2.6, size=26)
        show_q(self, g, "Twenty twenty, question thirty-three. A rectangle twenty by ten. A sector O A P B of radius ten root two, with centre O below the side A B. The arc bulges up into the rectangle. Find the shaded area.", think=6)
        s = 0.12
        A, B = P(-5.9, -1.55), P(-3.5, -1.55)
        D, C = A + P(0, 10 * s), B + P(0, 10 * s)
        O = P(-4.7, -1.55 - 10 * s)
        R = 10 * np.sqrt(2) * s
        arc_pts = [O + R * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(PI / 4, 3 * PI / 4, 40)]
        shaded = Polygon(A, D, C, B, *arc_pts, stroke_width=0, fill_color=CORAL, fill_opacity=0.5)
        rect = Polygon(A, B, C, D, stroke_color=INK, stroke_width=2)
        rad = VGroup(Line(O, A, stroke_color=SKY, stroke_width=2), Line(O, B, stroke_color=SKY, stroke_width=2),
                     Arc(radius=R, start_angle=PI / 4, angle=PI / 2, stroke_color=SKY, stroke_width=3).shift(O))
        labs = VGroup(lab("A", A, LEFT, 18), lab("B", B, RIGHT, 18), lab("D", D, LEFT, 18), lab("C", C, RIGHT, 18),
                      lab("O", O, DOWN, 18, buff=0.06), lab("20", (A + B) / 2 + P(0, 0.05), DOWN, 16, MUTED, 0.05))
        self.play(FadeIn(shaded), Create(rect), FadeIn(rad), FadeIn(labs), run_time=0.8)
        calc(self, ["OA² + OB² = 200 + 200 = 400 = AB²",
                    "So ∠AOB = 90°",
                    "Quadrant OAPB = ¼ × 3.14 × 200 = 157",
                    "ΔAOB = ½ × 10√2 × 10√2 = 100",
                    "Segment APB = 157 − 100 = 57",
                    "Shaded = 20 × 10 − 57 = 143 cm²"],
                   ["The angle is not given. Find it. O A squared plus O B squared is two hundred plus two hundred, four hundred, which is A B squared.",
                    "By the converse of Pythagoras, angle A O B is ninety degrees.",
                    "So the sector is a quadrant: a quarter of three point one four times two hundred, one fifty-seven.",
                    "The right triangle is half of two hundred, one hundred.",
                    "Segment: one fifty-seven minus one hundred, fifty-seven.",
                    "The shaded part is the rectangle with the segment taken out. Two hundred minus fifty-seven: one hundred forty-three square centimetres."],
             x=-2.9, y=1.0, size=26)
        self.sfx("correct", -12)
        note(self, "Typical step marking: ∠AOB = 90° 1, segment 1, shaded area 1. The official key may differ.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 2023 Q30
class P2(AceScene):
    part = (2, "Board 2023 (Q30)")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2023  ·  Q30  ·  3 marks", ["In the given figure, 'O' is the centre of a circle and OAB is an equilateral triangle. P and Q are the mid-points of OA and OB respectively. If the area of ΔOAB is 36√3 cm², then find the area of the shaded region."], SKY, y=2.6, size=26)
        show_q(self, g, "Twenty twenty-three, question thirty. O is the centre of the circle, O A B is equilateral, and P and Q, the midpoints of O A and O B, lie on the circle. The triangle's area is thirty-six root three. The shaded part is the circle outside the triangle's corner.", think=6)
        O = P(-5.6, -1.7)
        r = 0.95
        shade = sector((O[0], O[1]), r, 30, 300, SKY, 0.45)
        A = O + 2 * r * np.array([np.cos(PI / 6), np.sin(PI / 6), 0])
        B = O + 2 * r * np.array([np.cos(-PI / 6), np.sin(-PI / 6), 0])
        tri = Polygon(O, A, B, stroke_color=INK, stroke_width=2)
        Pp, Qq = (O + A) / 2, (O + B) / 2
        labs = VGroup(lab("O", O, LEFT, 18, buff=0.08), lab("A", A, RIGHT, 18), lab("B", B, RIGHT, 18),
                      lab("P", Pp, UP, 18, buff=0.08), lab("Q", Qq, DOWN, 18, buff=0.08))
        self.play(FadeIn(shade), Create(tri), FadeIn(labs), run_time=0.8)
        calc(self, [["", F("√3", "4"), "a² = 36√3  →  a² = 144  →  a = 12"],
                    "Radius = OP = 12 ÷ 2 = 6 cm",
                    "∠O = 60°,  so shaded angle = 300°",
                    ["Shaded =", F("300", "360"), "× π × 6 × 6 = 30π"],
                    "≈ 30 × 3.14 = 94.2 cm²"],
                   ["Use the equilateral triangle formula. Root three over four, a squared, equals thirty-six root three. So a squared is one forty-four and a is twelve.",
                    "P is the midpoint of O A and lies on the circle, so the radius is six.",
                    "An equilateral triangle has sixty degree angles. The shaded part is everything except that sixty degree sector: three hundred degrees.",
                    "Five sixths of pi times thirty-six: thirty pi.",
                    "With pi as three point one four, ninety-four point two square centimetres."],
             x=-3.0, y=1.0, size=26)
        self.sfx("correct", -12)
        note(self, "With π = 22/7: 30 × 22/7 ≈ 94.29 cm². Leave it as 30π unless a value of π is given.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P3 2024 Q29 OR
class P3(AceScene):
    part = (3, "Board 2024 (Q29 OR)")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2024  ·  Q29 (OR)  ·  3 marks", ["In the figure a rectangle ROQP is inscribed in the quadrant of a circle. If the length and breadth of the rectangle are 16 cm and 12 cm respectively, find the area of the shaded region. (Use π = 3.14)"], GREEN, y=2.6, size=26)
        show_q(self, g, "Twenty twenty-four, question twenty-nine, the OR choice. A rectangle R O Q P sits inside a quadrant, with corner O at the centre and corner P on the arc. Sixteen by twelve. Find the shaded part, the quadrant outside the rectangle.", think=6)
        s = 0.085
        O = P(-6.2, -2.35)
        Q, Pp, Rr = O + P(16 * s, 0), O + P(16 * s, 12 * s), O + P(0, 12 * s)
        arc_pts = [O + 20 * s * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(PI / 2, 0, 50)]
        shaded = Polygon(Rr, O + P(0, 20 * s), *arc_pts, Q, Pp, stroke_width=0, fill_color=GREEN, fill_opacity=0.45)
        frame = VGroup(Line(O, O + P(0, 20 * s), stroke_color=INK, stroke_width=2), Line(O, O + P(20 * s, 0), stroke_color=INK, stroke_width=2),
                       Arc(radius=20 * s, start_angle=0, angle=PI / 2, stroke_color=INK, stroke_width=2).shift(O),
                       Polygon(O, Q, Pp, Rr, stroke_color=AMBER, stroke_width=3))
        diag = DashedLine(O, Pp, stroke_color=CORAL, stroke_width=3)
        labs = VGroup(lab("O", O, DL, 18, buff=0.06), lab("Q", Q, DOWN, 18, buff=0.06), lab("P", Pp, UR, 18, buff=0.04),
                      lab("R", Rr, LEFT, 18, buff=0.06), lab("16", (O + Q) / 2, UP, 16, MUTED, 0.05), lab("12", (Q + Pp) / 2, LEFT, 16, MUTED, 0.05))
        self.play(FadeIn(shaded), FadeIn(frame), FadeIn(labs), run_time=0.8)
        with self.say("The key step: the radius is not given. But O P, the diagonal of the rectangle, runs from the centre to the arc. So it is a radius."):
            self.play(Create(diag), run_time=0.8)
        calc(self, ["r = OP = √(16² + 12²) = √400 = 20 cm",
                    "Quadrant = ¼ × 3.14 × 400 = 314 cm²",
                    "Rectangle = 16 × 12 = 192 cm²",
                    "Shaded = 314 − 192 = 122 cm²"],
                   ["By Pythagoras, root of two fifty-six plus one forty-four, root four hundred: twenty centimetres.",
                    "The quadrant: a quarter of three point one four times four hundred, three fourteen.",
                    "The rectangle: sixteen times twelve, one ninety-two.",
                    "Shaded: three fourteen minus one ninety-two, one hundred twenty-two square centimetres."],
             x=-3.2, y=1.0, size=27)
        self.sfx("correct", -12)
        note(self, "Typical step marking: radius 1, quadrant 1, shaded area 1. The official key may differ.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P4 ACE model: corner quadrants
class P4(AceScene):
    part = (4, "ACE model: corner quadrants")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("ACE model  ·  3 marks", ["ABCD is a square of side 14 cm. With each corner as centre, quadrants of radius 7 cm are drawn. Find the area of the shaded region (the part of the square outside the four quadrants)."], LAV, y=2.6, size=26)
        show_q(self, g, "One more, in the same style. This is an ACE model question, not from a paper. A square of side fourteen, with a quadrant of radius seven at each corner. Find the part of the square left over.", think=5)
        s = 0.17
        c0 = P(-4.8, -1.55)
        h = 7 * s
        corners = [c0 + P(-h, -h), c0 + P(h, -h), c0 + P(h, h), c0 + P(-h, h)]
        sq = Polygon(*corners, stroke_color=INK, stroke_width=2, fill_color=LAV, fill_opacity=0.45)
        quads = VGroup(*[sector((p[0], p[1]), h, a, 90, BG, 1.0, 2) for p, a in zip(corners, [0, 90, 180, 270])])
        for q in quads:
            q[1:].set_stroke(MUTED, 2)
        labs = VGroup(*[lab(t, p, d, 18, buff=0.06) for t, p, d in zip("ABCD", corners, [DL, DR, UR, UL])])
        self.play(FadeIn(sq), FadeIn(quads), FadeIn(labs), run_time=0.8)
        calc(self, ["4 quadrants (r = 7) = 1 full circle",
                    ["Circle =", F("22", "7"), "× 7 × 7 = 154 cm²"],
                    "Square = 14 × 14 = 196 cm²",
                    "Shaded = 196 − 154 = 42 cm²"],
                   ["Here is the trick. Four quarter circles of the same radius make one whole circle.",
                    "So their total is one circle of radius seven: one fifty-four.",
                    "The square: one ninety-six.",
                    "Shaded: forty-two square centimetres."],
             x=-2.9, y=1.0, size=28)
        self.sfx("correct", -12)
        note(self, "Look for pieces that add up to a full circle or a semicircle: it saves a lot of arithmetic.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P5 past-paper evidence
class P5(AceScene):
    part = (5, "What past papers show")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = VGroup(chip("PAST PAPERS", SKY, 24), tx("12 verified papers, 2015–2026", 24, MUTED)).arrange(RIGHT, buff=0.3).move_to([0, 2.6, 0])
        rows = [("2019", "1 mark", "Perimeter from area (49π → 14π)"),
                ("2020", "3 marks", "Rectangle − segment (143)  ·  OR: hand fan"),
                ("2023", "3 marks", "Circle outside an equilateral triangle (30π)"),
                ("2024", "3 marks", "Find r and θ  ·  OR: rectangle in a quadrant"),
                ("2025", "1 + 3", "Arc → θ (80°)  ·  area of a segment (40.27)"),
                ("2026", "3 marks", "Hand fan  ·  OR: area of a segment")]
        tb = VGroup()
        for y, m, t in rows:
            tb.add(VGroup(tx(y, 24, AMBER, SEMIBOLD), tx(m, 20, MUTED, MEDIUM), tx(t, 24, INK, MEDIUM)))
        for r in tb:
            r[0].move_to([-5.4, 0, 0])
            r[1].move_to([-4.0, 0, 0])
            r[2].next_to(P(-2.9, 0), RIGHT, buff=0)
        tb.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, 0.2, 0])
        with self.say("Here is what the twelve verified papers we checked show. The chapter appeared in six of them, in twenty nineteen, twenty twenty, and every year from twenty twenty-three to twenty twenty-six."):
            self.play(FadeIn(hd), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in tb], lag_ratio=0.3), run_time=2.4)
        rep = tx("Repeated word for word:  2020 fan (OR) → 2026 Q30   ·   2025 segment → 2026 Q30 (OR)", 22, GREEN, SEMIBOLD).move_to([0, -2.25, 0])
        with self.say("Two questions came back word for word. The hand fan from twenty twenty returned in twenty twenty-six, and the segment from twenty twenty-five returned as the twenty twenty-six OR choice. Since twenty twenty-four, every paper has had a three-mark question from this chapter."):
            self.play(FadeIn(rep), run_time=0.5)
        note(self, "This is past evidence, not a prediction. Prepare the whole chapter.", y=-2.85)
        with self.say("That is what happened in the past. It is not a prediction of the next paper, so prepare the whole chapter."):
            self.wait(0.5)
        self.wait(0.6)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "Circle inscribed in a square of side 14 cm. Area outside the circle?", "square − circle"),
              ("Model", "Square of side 14 cm; quadrant of radius 14 cm at a corner. Rest of square?", "square − quadrant"),
              ("Model", "8 cm × 6 cm rectangle inscribed in a quadrant. Shaded? (π = 3.14)", "radius = diagonal"),
              ("Model", "Equilateral OAB, side 14; circle at O, r = 7. Circle area outside ΔOAB?", "300° sector")]
        practice_board(self, "ACE model questions", qs,
                       "Four for you. Use twenty-two over seven unless told otherwise. Pause now. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "196 − 154 = 42 cm²"), ("2", "196 − 154 = 42 cm²"),
                           ("3", "r = 10;  78.5 − 48 = 30.5 cm²"), ("4", "300/360 × 154 ≈ 128.33 cm²")],
                    "Answers. Forty-two. Forty-two again: the quadrant of radius fourteen equals the circle of radius seven. Thirty point five. And about one twenty-eight point three three.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Rule", "shaded = whole − unshaded", AMBER),
                   ("2020", "find ∠AOB first; rectangle − segment", CORAL),
                   ("2023", "triangle area → side → radius; 300° sector", SKY),
                   ("2024 OR", "diagonal of the rectangle = radius", GREEN),
                   ("Shortcut", "4 equal quadrants = 1 full circle", LAV)],
                  ["Quick recap.", "Shaded equals whole minus unshaded.", "Twenty twenty: find the angle first, then the rectangle minus the segment.",
                   "Twenty twenty-three: from the triangle's area to the side to the radius, then a three hundred degree sector.",
                   "Twenty twenty-four: the rectangle's diagonal is the radius.", "And four equal quadrants make one full circle."],
                  "CHAPTER 11 COMPLETE", "Next: Ch 10 · Circles", "Tangents and their properties",
                  "That completes chapter eleven. Next, chapter ten, circles and tangents. See you there!")
