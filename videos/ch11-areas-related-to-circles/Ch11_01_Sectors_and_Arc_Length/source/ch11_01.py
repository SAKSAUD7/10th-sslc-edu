import sys
sys.path.insert(0, "/tmp/ace/c11")
from p11 import *
from p11 import _QB, _ell


def note(scene, text, y=-3.05):
    scene.play(FadeIn(scene.note(text, MUTED, y=y, size=18)), run_time=0.4)


def F(n, d, s=26, c=INK):
    return frac(n, d, s, c)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 11  ·  VIDEO 1", "Slices of a circle:", "Sectors and Arc Length",
                  "Welcome to ACE. Chapter eleven is about parts of a circle: slices called sectors, and pieces cut off by a chord, called segments. Today, sectors and the length of their arcs.",
                  ["Sector, segment, minor and major", "Area of a sector (unitary method)", "Length of an arc",
                   "Board one-markers: 2019, 2020, 2025", "Textbook Exercise 11.1 Q1, Q2, Q3", "A shortcut: area = ½ × arc × r"],
                  [("First the words, then the two formulas, built from the whole circle.", 2),
                   ("Then three board one-markers and three textbook questions.", 2),
                   ("And a shortcut that solved a 2024 board question.", 2)])


# =================================================================== P1 vocabulary
class P1(AceScene):
    part = (1, "Sector and segment")

    def construct(self):
        self.backdrop()
        self.open_part()
        c1 = (-3.4, -0.2)
        cc = circ(c1, 1.9, DIM)
        sec = sector(c1, 1.9, 20, 80, AMBER, 0.45)
        t1 = VGroup(tx("Sector", 30, AMBER, BOLD), tx("two radii + an arc", 22, MUTED, SEMIBOLD)).arrange(DOWN, buff=0.1).move_to([-3.4, 2.4, 0])
        with self.say("A sector is a slice of a circle, like a slice of pizza. It is enclosed by two radii and the arc between them."):
            self.play(Create(cc), run_time=0.6)
            self.play(FadeIn(sec), FadeIn(t1), run_time=0.8)
        ang = angle_mark(sec.c, 20, 80, "θ", r=0.5, color=AMBER)
        with self.say("The angle between the radii, at the centre, is the angle of the sector. We call it theta."):
            self.play(FadeIn(ang), run_time=0.5)
        c2 = (3.4, -0.2)
        cc2 = circ(c2, 1.9, DIM)
        seg = segment(c2, 1.9, 30, 110, CORAL, 0.5)
        t2 = VGroup(tx("Segment", 30, CORAL, BOLD), tx("a chord + an arc", 22, MUTED, SEMIBOLD)).arrange(DOWN, buff=0.1).move_to([3.4, 2.4, 0])
        with self.say("A segment is different. It is the piece cut off by a chord: a straight line and the arc above it. No centre involved."):
            self.play(Create(cc2), run_time=0.6)
            self.play(FadeIn(seg), FadeIn(t2), run_time=0.8)
        mm = tx("Smaller piece = minor;  bigger piece = major.  'Sector' alone means the minor one.", 24, SKY, SEMIBOLD).move_to([0, -2.6, 0])
        with self.say("Each one comes in two sizes. The smaller piece is the minor sector or minor segment, the rest is the major one. When a question just says sector or segment, it means the minor one."):
            self.play(FadeIn(mm), run_time=0.5)
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 area of sector
class P2(AceScene):
    part = (2, "Area of a sector")

    def construct(self):
        self.backdrop()
        self.open_part()
        c = (-4.2, 0.2)
        cc = circ(c, 1.8, DIM)
        sec = sector(c, 1.8, 0, 60, AMBER, 0.45)
        self.play(Create(cc), FadeIn(sec), run_time=0.8)
        calc(self, ["360° at the centre  →  area πr²",
                    ["1° at the centre  →  ", F("πr²", "360", 26)],
                    ["θ at the centre  →  ", F("θ", "360°", 26), "× πr²"]],
             ["The whole circle is a sector of three hundred sixty degrees. Its area is pi r squared.",
              "So one degree gets one three-sixtieth of that.",
              "And theta degrees get theta over three sixty times pi r squared. That's the unitary method."],
             x=-1.6, y=2.2, size=30)
        box = fbox([eq_row(["Area of sector =", F("θ", "360°", 30), "× πr²"], 34)], AMBER, 34, "FORMULA").move_to([1.6, -1.6, 0])
        with self.say("So: area of a sector equals theta over three sixty, times pi r squared. A fraction of the whole circle."):
            self.play(FadeIn(box), run_time=0.6)
        self.wait(0.8)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Example 1", ["Find the area of the sector of a circle with radius 4 cm and of angle 30°. Also, find the area of the corresponding major sector. (Use π = 3.14)"], SKY, y=2.6, size=27)
        show_q(self, g, "The textbook's first example. Radius four, angle thirty degrees. Find the sector, and the major sector.", think=5)
        c = (-5.0, -1.0)
        cc = circ(c, 1.3, DIM, op=0.0)
        major = sector(c, 1.3, 30, 330, TEAL, 0.18, sw=2)
        sec = sector(c, 1.3, 0, 30, AMBER, 0.5)
        self.play(FadeIn(cc), FadeIn(major), FadeIn(sec), run_time=0.6)
        calc(self, [["Sector =", F("30", "360"), "× 3.14 × 4 × 4 =", F("12.56", "3"), "≈ 4.19 cm²"],
                    "Major sector = πr² − sector = 50.24 − 4.19 = 46.05 cm²",
                    ["Or: ", F("330", "360"), "× 3.14 × 16 ≈ 46.05 ≈ 46.1 cm²"]],
             ["Thirty over three sixty is one twelfth. One twelfth of three point one four times sixteen: about four point one nine.",
              "The major sector is the rest of the circle. Fifty point two four minus four point one nine: forty-six point oh five.",
              "Or use its own angle, three sixty minus thirty, three thirty degrees. Same answer, about forty-six point one."],
             x=-3.3, y=1.0, size=28)
        self.sfx("correct", -12)
        note(self, "Major sector angle = 360° − θ.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P3 arc length + MCQs
class P3(AceScene):
    part = (3, "Arc length, and three board one-markers")

    def construct(self):
        self.backdrop()
        self.open_part()
        c = (-4.2, 0.0)
        cc = circ(c, 1.8, DIM)
        sec = sector(c, 1.8, 10, 70, AMBER, 0.15)
        arc = Arc(radius=1.8, start_angle=10 * DEGREES, angle=70 * DEGREES, stroke_color=CORAL, stroke_width=8).shift(np.array([c[0], c[1], 0]))
        self.play(Create(cc), FadeIn(sec), run_time=0.6)
        with self.say("Now the length of the curved edge, the arc. Same idea: the whole circumference is two pi r, for three sixty degrees."):
            self.play(Create(arc), run_time=0.8)
        box = fbox([eq_row(["Arc length  l =", F("θ", "360°", 30), "× 2πr"], 34)], CORAL, 34, "FORMULA").move_to([2.0, 0.6, 0])
        with self.say("So the arc of a sector of angle theta is theta over three sixty, times two pi r."):
            self.play(FadeIn(box), run_time=0.6)
        tip = tx("Area uses πr² (square units).  Arc uses 2πr (length units).", 26, SKY, SEMIBOLD).move_to([0, -2.4, 0])
        with self.say("Don't mix them up. Area uses pi r squared. Arc length uses two pi r."):
            self.play(FadeIn(tip), run_time=0.5)
        self.wait(0.6)
        self.clear_content(0.5)

        g = mcq2("SSLC 2020  ·  Q7  ·  1 mark", "Length of an arc of a sector of a circle of radius r and angle θ is",
                 ["(θ/360°) × πr²", "(θ/360°) × 2πr²", "(θ/180°) × 2πr", "(θ/360°) × 2πr"], SKY, y=1.4)
        show_mcq(self, g, "Twenty twenty, question seven. Which is the arc length?", think=4)
        with self.say("Theta over three sixty, times two pi r. Option D. A is the area, and B and C are traps."):
            mark_option(self, g, 3, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2025  ·  Q8  ·  1 mark", "O is the centre and the length of the arc APB is 4π cm. If OB = 9 cm, then the measure of angle θ is",
                 ["60°", "80°", "85°", "70°"], AMBER, y=1.6)
        show_mcq(self, g, "Twenty twenty-five, question eight. The arc is four pi, the radius nine. Find theta.", think=5)
        calc(self, ["(θ/360) × 2π × 9 = 4π", "θ/360 × 18 = 4  →  θ = 4 × 360 ÷ 18 = 80°"],
             ["Arc length formula, equal to four pi.", "The pis cancel. Theta is four times three sixty over eighteen: eighty degrees. Option B."],
             x=-3.0, y=-0.3, size=30)
        mark_option(self, g, 1, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2019  ·  Q4  ·  1 mark", "If the area of a circle is 49π sq. units then its perimeter is",
                 ["7π units", "9π units", "14π units", "49π units"], LAV, y=1.6)
        show_mcq(self, g, "And a warm-up from twenty nineteen. The area is forty-nine pi. Find the perimeter.", think=4)
        calc(self, ["πr² = 49π  →  r = 7", "Perimeter = 2πr = 14π units"],
             ["Pi r squared is forty-nine pi, so r is seven.", "Perimeter, the circumference, two pi r: fourteen pi. Option C."],
             x=-3.0, y=-0.3, size=30)
        mark_option(self, g, 2, True)
        self.close_part()


# =================================================================== P4 Ex 11.1 Q1-Q3
class P4(AceScene):
    part = (4, "Textbook Exercise 11.1: Q1 to Q3")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 11.1  ·  Q1", ["Find the area of a sector of a circle with radius 6 cm if angle of the sector is 60°."], GREEN, y=2.6, size=27)
        show_q(self, g, "Exercise eleven point one, question one. Radius six, angle sixty.", think=4)
        calc(self, [["Area =", F("60", "360"), "×", F("22", "7"), "× 6 × 6 =", F("1", "6"), "×", F("792", "7")],
                    ["=", F("132", "7"), "≈ 18.86 cm²"]],
             ["Sixty over three sixty is one sixth. Times twenty-two over seven times thirty-six.",
              "One thirty-two over seven, about eighteen point eight six square centimetres."], x=-3.0, y=1.2, size=30)
        self.sfx("correct", -12)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 11.1  ·  Q2", ["Find the area of a quadrant of a circle whose circumference is 22 cm."], TEAL, y=2.6, size=27)
        show_q(self, g, "Question two. A quadrant, a quarter circle. The circumference is twenty-two.", think=4)
        calc(self, ["2πr = 22  →  2 × 22/7 × r = 22  →  r = 3.5 cm",
                    ["Quadrant =", F("1", "4"), "πr² =", F("1", "4"), "×", F("22", "7"), "× 3.5 × 3.5"],
                    ["=", F("77", "8"), "= 9.625 cm²"]],
             ["First the radius. Two pi r is twenty-two, so r is seven over two, three point five.",
              "A quadrant is a sector of ninety degrees: one quarter of pi r squared.",
              "Seventy-seven over eight: nine point six two five square centimetres."], x=-3.0, y=1.2, size=30)
        self.sfx("correct", -12)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 11.1  ·  Q3", ["The length of the minute hand of a clock is 14 cm. Find the area swept by the minute hand in 5 minutes."], AMBER, y=2.6, size=27)
        show_q(self, g, "Question three. A minute hand fourteen centimetres long. What area does it sweep in five minutes?", think=5)
        c = (-5.0, -1.0)
        clock = circ(c, 1.2, DIM)
        sw = sector(c, 1.2, 60, 30, AMBER, 0.5)
        self.play(FadeIn(clock), FadeIn(sw), run_time=0.5)
        calc(self, ["60 minutes = 360°  →  5 minutes = 30°",
                    ["Area =", F("30", "360"), "×", F("22", "7"), "× 14 × 14 =", F("154", "3")],
                    "≈ 51.33 cm²"],
             ["The hand goes all the way round, three sixty degrees, in sixty minutes. So six degrees a minute, and thirty degrees in five minutes.",
              "One twelfth of twenty-two over seven times one ninety-six: one fifty-four over three.",
              "About fifty-one point three three square centimetres."], x=-3.3, y=1.2, size=28)
        self.sfx("correct", -12)
        note(self, "Clock: minute hand turns 6° per minute; hour hand turns 30° per hour.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P5 shortcut + Q14
class P5(AceScene):
    part = (5, "A shortcut: area = ½ × arc × r")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Area and arc are linked", 32, INK, BOLD).move_to([0, 2.6, 0])
        self.play(FadeIn(hd), run_time=0.4)
        calc(self, [["Area =", F("θ", "360"), "× πr²  =  ", F("1", "2"), "×", "(", F("θ", "360"), "× 2πr", ")", "× r"],
                    ["Area =", F("1", "2"), "× l × r"]],
             ["Look closely. Theta over three sixty pi r squared is one half, times theta over three sixty two pi r, times r.",
              "And the bracket is the arc length. So area of a sector is half times arc times radius. Just like a triangle with base l and height r."],
             x=-4.0, y=1.6, size=32)
        use = tx("Board 2024 Q29: sector area 231 cm², arc 22 cm  →  231 = ½ × 22 × r  →  r = 21 cm", 24, SKY, SEMIBOLD).move_to([0, -1.2, 0])
        with self.say("This exact shortcut solved a twenty twenty-four board question. The area was two thirty-one, the arc twenty-two. Two thirty-one equals eleven r, so r is twenty-one. We'll do the whole question in video three."):
            self.play(FadeIn(use), run_time=0.5)
        self.wait(0.6)
        self.clear_content(0.5)

        opts = [eq_row([F("p", "180", 22), "× 2πR"], 26), eq_row([F("p", "180", 22), "× πR²"], 26),
                eq_row([F("p", "360", 22), "× 2πR"], 26), eq_row([F("p", "720", 22), "× 2πR²"], 26)]
        g = mcq2("Textbook  ·  Exercise 11.1  ·  Q14", "Area of a sector of angle p (in degrees) of a circle with radius R is", opts, GREEN, y=1.5)
        show_mcq(self, g, "Textbook question fourteen. A different-looking formula. Area of a sector of angle p, radius R.", think=5)
        calc(self, [["", F("p", "720"), "× 2πR²  =  ", F("p", "360"), "× πR²   ✓"]],
             ["Option D. Two over seven twenty is one over three sixty, so D is just p over three sixty pi R squared, in disguise."],
             x=-3.0, y=-0.6, size=32)
        mark_option(self, g, 3, True)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "A sector has r = 14 cm and θ = 45°. Find its area and arc length.", "θ/360 × πr²;  θ/360 × 2πr"),
              ("Model", "Find the arc length of a quadrant of a circle of radius 7 cm.", "θ = 90°"),
              ("Model", "An arc of a circle of radius 21 cm is 44 cm long. Find the angle.", "θ/360 × 2πr = 44"),
              ("Model", "A sector of radius 14 cm has area 154 cm². Find its angle.", "θ/360 × πr² = 154"),
              ("Model", "Radius 7 cm, θ = 60°. Find the area of the major sector.", "angle 300°")]
        practice_board(self, "ACE model questions", qs,
                       "Five for you. Use twenty-two over seven. Pause now. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "area = 77 cm²;  arc = 11 cm"), ("2", "¼ × 2 × 22/7 × 7 = 11 cm"), ("3", "θ = 120°"),
                           ("4", "θ = 90°"), ("5", "300/360 × 154 = 128.33 cm²")],
                    "Answers. Seventy-seven square centimetres and eleven centimetres. Eleven centimetres. One twenty degrees. Ninety degrees. And one twenty-eight point three three square centimetres.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Sector", "two radii + arc;  segment = chord + arc", AMBER),
                   ("Area", "θ/360 × πr²", TEAL),
                   ("Arc", "θ/360 × 2πr  (2020, 2025)", CORAL),
                   ("Shortcut", "area = ½ × arc × r  (2024)", SKY),
                   ("Major", "use 360° − θ, or πr² − minor", LAV)],
                  ["Quick recap.", "A sector is two radii and an arc. A segment is a chord and an arc.", "Area of a sector: theta over three sixty pi r squared.",
                   "Arc: theta over three sixty, two pi r.", "Shortcut: area is half arc times radius.", "And the major sector uses three sixty minus theta."],
                  "NEXT VIDEO", "Ch 11 · Video 2:  Area of a Segment", "Sector minus triangle, and the 2025 and 2026 question",
                  "Next time: segments. Sector minus triangle, including a question that came in both twenty twenty-five and twenty twenty-six. See you!")
