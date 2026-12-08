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
        ace_intro(self, "CHAPTER 11  ·  VIDEO 3", "Sectors all around you:", "Fans, Clocks and Other Sectors",
                  "Welcome back to ACE. Sectors are everywhere: hand fans, wipers, umbrellas, lighthouses. Today, the word problems, starting with one the board has set twice.",
                  ["Board 2020 (OR) = 2026: the hand fan", "Board 2024: find r and θ", "The grazing horse and the brooch",
                   "Umbrella, wipers, lighthouse", "The table cover (six segments)", "Practice with answers"],
                  [("First, the hand fan from twenty twenty and twenty twenty-six, and the twenty twenty-four question.", 3),
                   ("Then the textbook's real-life sectors, one after another.", 3)])


# =================================================================== P1 hand fan
class P1(AceScene):
    part = (1, "Board 2020 (OR) = 2026: the hand fan")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2026  ·  Q30  =  SSLC 2020  ·  Q33 (OR)  ·  3 marks", ["A hand fan is made up of cloth fixed in between the metallic wires. It is in the shape of a sector of a circle of radius 21 cm and of angle 120°. Calculate the area of the cloth used and also find the total length of the metallic wire required to make such a fan."], AMBER, y=2.6, size=25)
        show_q(self, g, "This question came in twenty twenty as an OR choice, and again in twenty twenty-six. A hand fan, a sector of radius twenty-one and angle one twenty. Find the cloth, and the total wire.", think=6)
        c = (-5.0, -2.6)
        fan = sector(c, 2.0, 30, 120, AMBER, 0.4)
        self.play(FadeIn(fan), run_time=0.5)
        wire = VGroup(fan[1].copy().set_stroke(CORAL, 6), fan[2].copy().set_stroke(CORAL, 6), fan[3].copy().set_stroke(CORAL, 7))
        calc(self, [["Cloth = sector =", F("120", "360"), "×", F("22", "7"), "× 21 × 21 = 462 cm²"],
                    ["Arc =", F("120", "360"), "× 2 ×", F("22", "7"), "× 21 = 44 cm"],
                    "Wire = arc + 2 radii = 44 + 21 + 21 = 86 cm"],
             ["The cloth is the sector. One third of twenty-two over seven times four forty-one: four sixty-two square centimetres.",
              "The wire runs along the curved edge, the arc. One third of one thirty-two: forty-four centimetres.",
              None],
             x=-2.7, y=0.75, size=27)
        with self.say("But the wire also runs along both straight edges, the two radii. So forty-four plus twenty-one plus twenty-one: eighty-six centimetres. Missing the two radii is the most common mistake here."):
            self.play(FadeIn(wire), run_time=0.8)
        self.sfx("correct", -12)
        note(self, "Perimeter of a sector = arc + 2r.   Typical step marking: area 1, arc 1, total wire 1. The official key may differ.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 2024
class P2(AceScene):
    part = (2, "Board 2024: find r and θ")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2024  ·  Q29  ·  3 marks", ["In the figure, area of sector AOBPA of radius 'r' is 231 cm² and the length of the arc APB is 22 cm. Find the radius of the sector and angle θ."], SKY, y=2.6, size=27)
        show_q(self, g, "Twenty twenty-four, question twenty-nine. The sector's area is two thirty-one, its arc twenty-two. Find r and theta.", think=6)
        c = (-5.0, -2.0)
        s = sector(c, 1.9, 60, 60, SKY, 0.35)
        self.play(FadeIn(s), FadeIn(angle_mark(c, 60, 60, "θ", r=0.45)), run_time=0.5)
        calc(self, ["Area = ½ × arc × r",
                    "231 = ½ × 22 × r = 11r  →  r = 21 cm",
                    ["Arc:", F("θ", "360"), "× 2 ×", F("22", "7"), "× 21 = 22"],
                    ["", F("θ", "360"), "× 132 = 22  →  θ = 22 × 360 ÷ 132 = 60°"]],
             ["Use the shortcut from video one: area is half arc times radius.",
              "Two thirty-one equals eleven r, so r is twenty-one centimetres.",
              "Now the arc formula with r twenty-one.",
              "Theta over three sixty times one thirty-two is twenty-two. Theta is sixty degrees."],
             x=-3.0, y=1.0, size=28)
        self.sfx("correct", -12)
        alt = tx("Without the shortcut: divide area by arc:  (θ/360·πr²) ÷ (θ/360·2πr) = r/2", 22, SKY, SEMIBOLD).move_to([0.6, -2.45, 0])
        with self.say("If you forget the shortcut, divide the area formula by the arc formula. Everything cancels except r over two. Same result."):
            self.play(FadeIn(alt), run_time=0.4)
        self.wait(0.8)
        self.close_part()


# =================================================================== P3 horse + brooch
class P3(AceScene):
    part = (3, "The grazing horse and the brooch")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 11.1  ·  Q8", ["A horse is tied to a peg at one corner of a square-shaped grass field of side 15 m by a 5 m long rope. Find (i) the area of the field in which the horse can graze; (ii) the increase in the grazing area if the rope were 10 m long. (Use π = 3.14)"], GREEN, y=2.6, size=25)
        show_q(self, g, "Question eight. A horse tied at a corner of a square field with a five metre rope. Where can it graze? And how much more with a ten metre rope?", think=5)
        o = np.array([-6.0, -2.7, 0])
        field = Square(side_length=2.4, stroke_color=GREEN, stroke_width=2).move_to(o + np.array([1.2, 1.2, 0]))
        g5 = sector((o[0], o[1]), 0.8, 0, 90, AMBER, 0.5)
        g10 = sector((o[0], o[1]), 1.6, 0, 90, CORAL, 0.25)
        self.play(FadeIn(field), FadeIn(g10), FadeIn(g5), run_time=0.6)
        calc(self, ["The corner is 90°, so the horse grazes a quadrant",
                    "(i) ¼ × 3.14 × 5 × 5 = 19.625 m²",
                    "(ii) ¼ × 3.14 × 10 × 10 = 78.5 m²",
                    "Increase = 78.5 − 19.625 = 58.875 m²"],
             ["The rope swings around the corner of the square, which is a right angle. So the grazing area is a quadrant.",
              "Five metre rope: nineteen point six two five square metres.",
              "Ten metre rope: seventy-eight point five.",
              "Increase: fifty-eight point eight seven five square metres. Doubling the rope makes the area four times bigger."],
             x=-3.0, y=1.0, size=27)
        self.sfx("correct", -12)
        self.wait(0.6)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 11.1  ·  Q9", ["A brooch is made with silver wire in the form of a circle with diameter 35 mm. The wire is also used in making 5 diameters which divide the circle into 10 equal sectors. Find (i) the total length of the silver wire, (ii) the area of each sector of the brooch."], LAV, y=2.6, size=25)
        show_q(self, g, "Question nine. A brooch: a circle of diameter thirty-five millimetres, with five diameters making ten equal sectors.", think=5)
        c = (-5.0, -1.4)
        cc = circ(c, 1.2, LAV)
        dias = VGroup(*[Line(np.array([c[0], c[1], 0]) + 1.2 * np.array([np.cos(k * PI / 5), np.sin(k * PI / 5), 0]),
                             np.array([c[0], c[1], 0]) - 1.2 * np.array([np.cos(k * PI / 5), np.sin(k * PI / 5), 0]), stroke_color=LAV, stroke_width=2) for k in range(5)])
        self.play(FadeIn(cc), FadeIn(dias), run_time=0.5)
        calc(self, ["(i) Circumference = πd = 22/7 × 35 = 110 mm",
                    "Wire = 110 + 5 × 35 = 285 mm",
                    "(ii) Each sector = (1/10) × πr² = (1/10) × 22/7 × 17.5²",
                    "= 96.25 mm²"],
             ["The circle: pi d, one hundred ten millimetres.",
              "Plus five diameters of thirty-five: two eighty-five millimetres of wire.",
              "Ten equal sectors, so each is one tenth of the circle.",
              "Ninety-six point two five square millimetres."],
             x=-3.2, y=0.9, size=27)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P4 umbrella, wipers, lighthouse
class P4(AceScene):
    part = (4, "Umbrella, wipers, lighthouse")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 11.1  ·  Q10", ["An umbrella has 8 ribs which are equally spaced. Assuming the umbrella to be a flat circle of radius 45 cm, find the area between two consecutive ribs."], SKY, y=2.6, size=27)
        show_q(self, g, "Question ten. An umbrella with eight equally spaced ribs, radius forty-five. Area between two ribs?", think=4)
        calc(self, ["8 equal parts  →  θ = 360° ÷ 8 = 45°",
                    ["Area =", F("1", "8"), "×", F("22", "7"), "× 45 × 45 =", F("22275", "28"), "≈ 795.54 cm²"]],
             ["Eight equal parts: each is forty-five degrees, one eighth of the circle.",
              "One eighth of twenty-two over seven times two thousand and twenty-five: about seven ninety-five point five four square centimetres."],
             x=-3.0, y=1.2, size=29)
        self.sfx("correct", -12)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 11.1  ·  Q11", ["A car has two wipers which do not overlap. Each wiper has a blade of length 25 cm sweeping through an angle of 115°. Find the total area cleaned at each sweep of the blades."], TEAL, y=2.6, size=27)
        show_q(self, g, "Question eleven. Two wipers, each twenty-five centimetres, sweeping one fifteen degrees. Total area cleaned?", think=4)
        c1, c2 = (-5.6, -2.6), (-3.6, -2.6)
        self.play(FadeIn(sector(c1, 1.2, 30, 115, TEAL, 0.4)), FadeIn(sector(c2, 1.2, 30, 115, TEAL, 0.4)), run_time=0.5)
        calc(self, [["One wiper =", F("115", "360"), "×", F("22", "7"), "× 25 × 25 ≈ 627.48 cm²"],
                    "Two wipers ≈ 2 × 627.48 = 1254.96 cm²"],
             ["One wiper: one fifteen over three sixty, times twenty-two over seven, times six twenty-five. About six twenty-seven point four eight.",
              "Two wipers that don't overlap: double it. About twelve fifty-four point nine six square centimetres."],
             x=-2.2, y=1.1, size=28)
        self.sfx("correct", -12)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 11.1  ·  Q12", ["To warn ships for underwater rocks, a lighthouse spreads a red coloured light over a sector of angle 80° to a distance of 16.5 km. Find the area of the sea over which the ships are warned. (Use π = 3.14)"], CORAL, y=2.6, size=26)
        show_q(self, g, "Question twelve. A lighthouse beam: a sector of eighty degrees, reaching sixteen point five kilometres.", think=4)
        calc(self, [["Area =", F("80", "360"), "× 3.14 × 16.5 × 16.5"],
                    "= (2/9) × 854.865 ≈ 189.97 km²"],
             ["Eighty over three sixty is two ninths. Times three point one four times two seventy-two point two five.",
              "About one eighty-nine point nine seven square kilometres. The radius is in kilometres, so the area is in square kilometres."],
             x=-3.0, y=0.9, size=29)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P5 table cover
class P5(AceScene):
    part = (5, "The table cover: six segments")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 11.1  ·  Q13", ["A round table cover has six equal designs. If the radius of the cover is 28 cm, find the cost of making the designs at the rate of ₹0.35 per cm². (Use √3 = 1.7)"], AMBER, y=2.6, size=27)
        show_q(self, g, "Question thirteen. A round table cover, radius twenty-eight, with six equal designs. Each design is a segment cut off by a side of a regular hexagon. Find the cost at thirty-five paise per square centimetre.", think=5)
        c = (-5.0, -1.2)
        cc = circ(c, 1.4, DIM)
        segs = VGroup(*[segment(c, 1.4, 60 * k, 60, AMBER, 0.55) for k in range(6)])
        self.play(FadeIn(cc), FadeIn(segs), run_time=0.6)
        calc(self, ["6 designs  →  each is a 60° segment",
                    "Sector = (1/6) × 22/7 × 28² ≈ 410.67 cm²",
                    "Triangle (equilateral) = (1.7/4) × 784 = 333.2 cm²",
                    "One design ≈ 77.47;  six ≈ 464.8 cm²",
                    "Cost ≈ 464.8 × 0.35 ≈ ₹162.68"],
             ["Six equal designs around the centre: each chord makes sixty degrees, so each design is a sixty degree segment.",
              "One sector: one sixth of the circle, about four ten point six seven.",
              "The triangle is equilateral: one point seven over four times seven eighty-four, three thirty-three point two.",
              "One design: about seventy-seven point four seven. Six of them: about four sixty-four point eight.",
              "Times thirty-five paise: about one sixty-two rupees sixty-eight paise."],
             x=-3.3, y=0.95, size=26)
        self.sfx("correct", -12)
        note(self, "Six equal segments = circle − regular hexagon (six equilateral triangles).")
        self.wait(0.8)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "A fan is a sector of radius 14 cm and angle 90°. Find the cloth and the total wire.", "arc + 2r"),
              ("Model", "A pendulum 21 cm long swings through 30°. Find the length of its path.", "arc length"),
              ("Model", "The hour hand of a clock is 7 cm long. Find the area it sweeps in 2 hours.", "30° per hour"),
              ("Model", "A sector has area 77 cm² and arc 11 cm. Find r and θ.", "area = ½ × arc × r")]
        practice_board(self, "ACE model questions", qs,
                       "Four for you. Use twenty-two over seven. Pause now. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "cloth 154 cm²;  wire 22 + 28 = 50 cm"), ("2", "30/360 × 2 × 22/7 × 21 = 11 cm"),
                           ("3", "60° → 1/6 × 154 ≈ 25.67 cm²"), ("4", "r = 14 cm;  θ = 45°")],
                    "Answers. One fifty-four square centimetres of cloth and fifty centimetres of wire. Eleven centimetres. About twenty-five point six seven. And r fourteen, theta forty-five degrees.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Fan", "cloth = sector; wire = arc + 2r (2020, 2026)", AMBER),
                   ("Reverse", "area ÷ arc = r/2 (2024)", SKY),
                   ("Corner", "tied at a square's corner → quadrant", GREEN),
                   ("Equal parts", "n equal sectors → each is 1/n", LAV),
                   ("Clock", "minute hand 6°/min; hour hand 30°/h", TEAL)],
                  ["Quick recap.", "A fan's cloth is the sector; its wire is the arc plus two radii.", "Area divided by arc gives r over two.",
                   "Tied at a square's corner: a quadrant.", "n equal sectors: each is one nth of the circle.", "And on a clock, the minute hand turns six degrees a minute."],
                  "NEXT VIDEO", "Ch 11 · Video 4:  Shaded Regions, Board Questions Solved", "2020, 2023 and 2024 (OR), step by step",
                  "Next time: shaded regions, the figures that mix circles with rectangles and triangles, from twenty twenty, twenty twenty-three and twenty twenty-four. See you!")
