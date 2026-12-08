import sys
sys.path.insert(0, "/tmp/ace/c11")
from p11 import *
from p11 import _QB, _ell


def note(scene, text, y=-3.05):
    scene.play(FadeIn(scene.note(text, MUTED, y=y, size=18)), run_time=0.4)


def F(n, d, s=26, c=INK):
    return frac(n, d, s, c)


def seg_fig(c, r, theta, a0=None, label="θ"):
    """Circle with sector (amber outline), triangle and shaded segment, chord at top."""
    a0 = 90 - theta / 2 if a0 is None else a0
    cc = circ(c, r, DIM)
    sec = sector(c, r, a0, theta, AMBER, 0.12)
    seg = segment(c, r, a0, theta, CORAL, 0.55)
    tri = Polygon(sec.c, sec.p1, sec.p2, stroke_color=SKY, stroke_width=2, fill_color=SKY, fill_opacity=0.18)
    ang = angle_mark(c, a0, theta, label, r=0.38, color=INK, size=20)
    return VGroup(cc, sec, tri, seg, ang)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 11  ·  VIDEO 2", "Cut by a chord:", "Area of a Segment",
                  "Welcome back to ACE. A segment is the piece of a circle cut off by a chord. Its area comes from one subtraction: sector minus triangle.",
                  ["Segment = sector − triangle", "The triangle for 90°, 60° and 120°", "Textbook Ex 11.1 Q4 (a right angle)",
                   "Board 2025 = 2026 (OR): the 60° segment", "Textbook Example 2 and Q7 (120°)", "Minor and major segments (Q6)"],
                  [("First the one idea, and how to find the triangle for the three angles that keep coming up.", 3),
                   ("Then the board question asked in both twenty twenty-five and twenty twenty-six, and the textbook's segments.", 3)])


# =================================================================== P1 idea
class P1(AceScene):
    part = (1, "Segment = sector − triangle")

    def construct(self):
        self.backdrop()
        self.open_part()
        c = (-3.6, -0.3)
        cc = circ(c, 2.0, DIM)
        sec = sector(c, 2.0, 50, 80, AMBER, 0.4)
        self.play(Create(cc), run_time=0.5)
        with self.say("Start with the sector O A P B."):
            self.play(FadeIn(sec), run_time=0.6)
        tri = Polygon(sec.c, sec.p1, sec.p2, stroke_color=SKY, stroke_width=3, fill_color=SKY, fill_opacity=0.5)
        with self.say("Draw the chord A B. The sector is now split into the triangle O A B and the segment on top."):
            self.play(FadeIn(tri), run_time=0.6)
        seg = segment(c, 2.0, 50, 80, CORAL, 0.7)
        with self.say("Take the triangle away, and what's left is the segment."):
            self.play(FadeOut(tri), FadeIn(seg), run_time=0.8)
        labs = VGroup(lab("O", sec.c, DOWN), lab("A", sec.p1, RIGHT), lab("B", sec.p2, LEFT), lab("P", np.array(c) + np.array([0, 2.0]), UP))
        self.play(FadeIn(labs), run_time=0.3)
        box = fbox(["Segment APB = sector OAPB − ΔOAB", "Major segment = πr² − minor segment"], CORAL, 28, "FORMULA").move_to([2.8, 0.8, 0])
        with self.say("So: segment equals sector minus triangle. And the major segment is the whole circle minus the minor one."):
            self.play(FadeIn(box), run_time=0.6)
        self.wait(0.6)
        self.clear_content(0.5)

        hd = tx("Area of ΔOAB (OA = OB = r)", 32, INK, BOLD).move_to([0, 2.6, 0])
        self.play(FadeIn(hd), run_time=0.4)
        figs = VGroup()
        data = [(90, "90°", "½ × r × r = ½ r²", GREEN, "If the angle is ninety degrees, the radii are base and height: half r squared."),
                (60, "60°", "equilateral:  (√3/4) r²", AMBER, "If the angle is sixty, the triangle is equilateral, all sides r. Root three over four, r squared."),
                (120, "120°", "(√3/4) r²", LAV, "And for one twenty, the area is also root three over four r squared. The textbook proves it in example two, which we'll do shortly.")]
        for i, (th, lb, f, col, line) in enumerate(data):
            x = -4.4 + i * 4.4
            fig = seg_fig((x, -0.6), 1.15, th, label=lb)
            ft = tx(f, 24, col, BOLD).move_to([x, -2.25, 0])
            if th == 120:
                ft = VGroup(ft, tx("(shown in Example 2)", 18, MUTED, MEDIUM).move_to([x, -2.65, 0]))
            with self.say(line):
                self.play(FadeIn(fig), FadeIn(ft), run_time=0.6)
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 Ex 11.1 Q4
class P2(AceScene):
    part = (2, "A right angle: Exercise 11.1 Q4")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 11.1  ·  Q4", ["A chord of a circle of radius 10 cm subtends a right angle at the centre. Find the area of the corresponding: (i) minor segment (ii) major sector. (Use π = 3.14)"], GREEN, y=2.6, size=26)
        show_q(self, g, "Exercise eleven point one, question four. Radius ten, and the chord makes a right angle at the centre. Find the minor segment and the major sector.", think=5)
        fig = seg_fig((-5.0, -1.4), 1.3, 90, label="90°")
        self.play(FadeIn(fig), run_time=0.5)
        calc(self, ["Sector = ¼ × 3.14 × 10 × 10 = 78.5 cm²",
                    "ΔOAB = ½ × 10 × 10 = 50 cm²",
                    "(i) Minor segment = 78.5 − 50 = 28.5 cm²",
                    "(ii) Major sector = 314 − 78.5 = 235.5 cm²"],
             ["Ninety degrees is a quarter circle: seventy-eight point five.",
              "The triangle has a right angle, so half times ten times ten: fifty.",
              "Minor segment: seventy-eight point five minus fifty, twenty-eight point five square centimetres.",
              "Major sector: the whole circle, three fourteen, minus the minor sector: two thirty-five point five."],
             x=-3.3, y=1.0, size=28)
        self.sfx("correct", -12)
        note(self, "Read carefully: (ii) asks for the major SECTOR, not the major segment.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P3 60 degrees: board
class P3(AceScene):
    part = (3, "Board 2025 = 2026 (OR)")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2025  ·  Q28  =  SSLC 2026  ·  Q30 (OR)  ·  3 marks", ["In the given figure 'O' is the centre of the circle of radius 21 cm. If ∠AOB = 60°, then find the area of the segment APB. [Take √3 = 1.73]"], CORAL, y=2.6, size=26)
        show_q(self, g, "Here is a board question that came twice: twenty twenty-five question twenty-eight, and again as the OR choice in twenty twenty-six. Radius twenty-one, angle sixty. Find the segment.", think=6)
        fig = seg_fig((-5.0, -1.6), 1.35, 60, label="60°")
        self.play(FadeIn(fig), run_time=0.5)
        calc(self, [["Sector =", F("60", "360"), "×", F("22", "7"), "× 21 × 21 = 231 cm²"],
                    ["ΔAOB is equilateral:", F("√3", "4"), "× 21² =", F("1.73 × 441", "4"), "= 190.73 cm²"],
                    "Segment APB = 231 − 190.73 = 40.27 cm²"],
             ["Sector: one sixth of twenty-two over seven times four forty-one. Two thirty-one.",
              "With a sixty degree angle and two equal radii, the triangle is equilateral. Root three over four times twenty-one squared: one ninety point seven three.",
              "Segment: two thirty-one minus one ninety point seven three. Forty point two seven square centimetres."],
             x=-3.4, y=1.0, size=24)
        self.sfx("correct", -12)
        note(self, "Typical step marking: sector 1, triangle 1, segment 1. The official key may differ.")
        self.wait(0.8)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 11.1  ·  Q5", ["In a circle of radius 21 cm, an arc subtends an angle of 60° at the centre. Find: (i) the length of the arc (ii) area of the sector formed by the arc (iii) area of the segment formed by the corresponding chord"], SKY, y=2.6, size=25)
        show_q(self, g, "And that board question is really textbook question five. Radius twenty-one, angle sixty. Arc, sector and segment.", think=0)
        calc(self, [["(i) Arc =", F("60", "360"), "× 2 ×", F("22", "7"), "× 21 = 22 cm"],
                    "(ii) Sector = 231 cm²",
                    ["(iii) Segment = 231 −", F("441√3", "4"), "cm²  (≈ 40.27 with √3 = 1.73)"]],
             ["Arc: one sixth of one thirty-two, twenty-two centimetres.",
              "Sector: two thirty-one, as before.",
              "Segment: two thirty-one minus four forty-one root three over four. The textbook leaves root three in. The board gave root three as one point seven three."],
             x=-3.3, y=0.9, size=24)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P4 120 degrees
class P4(AceScene):
    part = (4, "120°: Example 2 and Exercise Q7")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Example 2", ["Find the area of the segment AYB, if the radius of the circle is 21 cm and ∠AOB = 120°. (Use π = 22/7)"], AMBER, y=2.6, size=27)
        show_q(self, g, "Example two. Radius twenty-one, angle one twenty degrees. Find the segment.", think=4)
        c = (-4.8, -0.9)
        fig = seg_fig(c, 1.5, 120, label="")
        cc = np.array([c[0], c[1], 0.0])
        M = cc + UP * 0.75
        om = DashedLine(cc, M, stroke_color=GREEN, stroke_width=3)
        ml = VGroup(lab("O", cc, DOWN), lab("M", M, RIGHT, size=20), angle_mark(c, 90, 60, "60°", r=0.35, size=18))
        self.play(FadeIn(fig), run_time=0.5)
        with self.say("For the triangle, drop a perpendicular O M from the centre to the chord. It cuts the one-twenty degree angle into two sixties."):
            self.play(Create(om), FadeIn(ml), run_time=0.8)
        calc(self, [["Sector =", F("120", "360"), "×", F("22", "7"), "× 21 × 21 = 462 cm²"],
                    ["OM = 21 cos 60° =", F("21", "2"), ";  AM = 21 sin 60° =", F("21√3", "2")],
                    ["ΔOAB = ½ × AB × OM = ½ × 21√3 ×", F("21", "2"), "=", F("441√3", "4")],
                    ["Segment = 462 −", F("441√3", "4"), "=", F("21", "4"), "(88 − 21√3) cm²"]],
             ["Sector: one third of twenty-two over seven times four forty-one: four sixty-two.",
              "In triangle O M A: O M is twenty-one cos sixty, twenty-one over two. A M is twenty-one sin sixty, twenty-one root three over two.",
              "A B is twice A M, twenty-one root three. Triangle: half base times height, four forty-one root three over four.",
              "Segment: four sixty-two minus that, which the textbook writes as twenty-one over four, bracket eighty-eight minus twenty-one root three."],
             x=-2.9, y=0.95, size=25)
        self.sfx("correct", -12)
        note(self, "For 120° the triangle is (√3/4) r², the same as for 60°.")
        self.wait(0.8)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 11.1  ·  Q7", ["A chord of a circle of radius 12 cm subtends an angle of 120° at the centre. Find the area of the corresponding segment of the circle. (Use π = 3.14 and √3 = 1.73)"], LAV, y=2.6, size=26)
        show_q(self, g, "Question seven. Radius twelve, angle one twenty. Use three point one four and one point seven three.", think=5)
        calc(self, ["Sector = ⅓ × 3.14 × 144 = 150.72 cm²",
                    "ΔOAB = (1.73/4) × 144 = 62.28 cm²",
                    "Segment = 150.72 − 62.28 = 88.44 cm²"],
             ["Sector: one third of three point one four times one forty-four, one fifty point seven two.",
              "Triangle: one point seven three over four times one forty-four, sixty-two point two eight.",
              "Segment: eighty-eight point four four square centimetres."],
             x=-3.0, y=1.0, size=30)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P5 minor and major
class P5(AceScene):
    part = (5, "Minor and major segments: Exercise Q6")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 11.1  ·  Q6", ["A chord of a circle of radius 15 cm subtends an angle of 60° at the centre. Find the areas of the corresponding minor and major segments of the circle. (Use π = 3.14 and √3 = 1.73)"], TEAL, y=2.6, size=26)
        show_q(self, g, "Question six. Radius fifteen, sixty degrees. Find both the minor and the major segment.", think=5)
        c = (-5.0, -1.3)
        cc = circ(c, 1.4, TEAL, op=0.15)
        seg = segment(c, 1.4, 60, 60, CORAL, 0.6)
        self.play(FadeIn(cc), FadeIn(seg), run_time=0.5)
        calc(self, ["Sector = (60/360) × 3.14 × 225 = 117.75 cm²",
                    "ΔOAB = (1.73/4) × 225 = 97.3125 cm²",
                    "Minor segment = 117.75 − 97.3125 = 20.4375 cm²",
                    "Circle = 3.14 × 225 = 706.5 cm²",
                    "Major segment = 706.5 − 20.4375 = 686.0625 cm²"],
             ["Sector: one sixth of three point one four times two twenty-five: one seventeen point seven five.",
              "The triangle is equilateral: ninety-seven point three one two five.",
              "Minor segment: twenty point four three seven five.",
              "The whole circle: seven oh six point five.",
              "Major segment: everything else. Six eighty-six point oh six two five square centimetres."],
             x=-3.4, y=1.0, size=27)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "Radius 14 cm, angle 90°. Find the area of the minor segment. (π = 22/7)", "quadrant − ½r²"),
              ("Model", "Radius 7 cm, angle 60°. Find the minor segment. (π = 22/7, √3 = 1.73)", "equilateral triangle"),
              ("Model", "Radius 6 cm, angle 120°. Find the segment. (π = 3.14, √3 = 1.73)", "(√3/4) r²"),
              ("Model", "In Q1, find the area of the major segment.", "πr² − minor")]
        practice_board(self, "ACE model questions", qs,
                       "Four for you. Sector minus triangle every time. Pause now. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "154 − 98 = 56 cm²"), ("2", "25.67 − 21.19 ≈ 4.47 cm²"),
                           ("3", "37.68 − 15.57 = 22.11 cm²"), ("4", "616 − 56 = 560 cm²")],
                    "Answers. Fifty-six square centimetres. About four point four seven. Twenty-two point one one. And five sixty.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Segment", "sector − triangle", CORAL),
                   ("90°", "triangle = ½ r²", GREEN),
                   ("60°/120°", "triangle = (√3/4) r²", AMBER),
                   ("Major", "πr² − minor segment", TEAL),
                   ("Board", "2025 Q28 = 2026 Q30 OR: 40.27 cm²", SKY)],
                  ["Quick recap.", "Segment equals sector minus triangle.", "For ninety degrees, the triangle is half r squared.",
                   "For sixty or one twenty, it is root three over four r squared.", "The major segment is the circle minus the minor one.",
                   "And the sixty degree segment came in both twenty twenty-five and twenty twenty-six."],
                  "NEXT VIDEO", "Ch 11 · Video 3:  Fans, Clocks and Other Sectors", "The hand fan (2020, 2026), 2024, and real-life sectors",
                  "Next time: real-life sectors. The hand fan from twenty twenty and twenty twenty-six, twenty twenty-four's question, and more. See you!")
