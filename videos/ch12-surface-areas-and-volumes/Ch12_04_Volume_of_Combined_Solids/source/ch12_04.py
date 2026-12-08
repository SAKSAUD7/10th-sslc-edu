import sys
sys.path.insert(0, "/tmp/ace/c12")
from p12 import *
from p12 import _QB, _ell


def note(scene, text, y=-3.05):
    scene.play(FadeIn(scene.note(text, MUTED, y=y, size=18)), run_time=0.4)


def F(n, d, s=26, c=INK):
    return frac(n, d, s, c)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 12  ·  VIDEO 4", "Fill them up:", "Volume of Combined Solids",
                  "Welcome back to ACE. Last time, surfaces disappeared when solids were joined. Volume is kinder: nothing disappears. Today we add, and sometimes subtract, volumes.",
                  ["Volumes simply add", "Board 2017: the toy", "Board 2018 and the 2023 toy's volume",
                   "Textbook: shed, juice glass, toy in a cylinder", "Exercise 12.2: Q1 and Rachel's model", "Practice with answers"],
                  [("First, why volumes simply add, with a board question from twenty seventeen.", 2),
                   ("Then twenty eighteen, the volume half of twenty twenty-three, and the textbook's shed, juice glass and toy.", 3),
                   ("And practice.", 1)])


# =================================================================== P1 idea + 2017
class P1(AceScene):
    part = (1, "Volumes simply add")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Volume of a combined solid = sum of the volumes of its parts", 30, INK, BOLD).move_to([0, 2.7, 0])
        cn = cone(0.9, 1.8, base=(-2.2, 0.0))
        hs = hemisphere(0.9, base=(2.2, 0.6), down=True, show_rim=True)
        with self.say("When we join solids, some surface hides inside. But no space is lost. Every bit of the cone and every bit of the hemisphere is still there."):
            self.play(FadeIn(hd), FadeIn(cn), FadeIn(hs), run_time=0.8)
            t = np.array([-3.0, -0.2, 0])
            self.play(cn.animate.shift(t - cn.bot_c), hs.animate.shift(t - hs.bot_c), run_time=1.4)
        rule = fbox(["V of toy = V of cone + V of hemisphere", "        = (1/3)πr²h + (2/3)πr³"], LAV, 28, "VOLUMES ADD")
        rule.scale_to_fit_width(min(rule.width, 7.0)).move_to([2.9, -0.6, 0])
        with self.say("So the volume of the toy is one third pi r squared h, plus two thirds pi r cubed. Just add."):
            self.play(FadeIn(rule), run_time=0.6)
        self.wait(0.8)
        self.clear_content(0.5)

        g = q_card("SSLC 2017  ·  Q36  ·  3 marks", ["A toy is in the form of a cone mounted on a hemisphere. If the radius of each of these solids is 7/2 cm and height of the cone is 5 cm, find the volume of the toy."], CORAL, y=2.6, size=26)
        show_q(self, g, "Twenty seventeen, question thirty-six, three marks. A cone on a hemisphere, radius seven over two, cone height five. Find the volume.", think=5)
        hs = hemisphere(0.8, base=(-5.0, -1.2), down=True, show_rim=True)
        cn = cone(0.8, 1.7, base=(-5.0, -1.2), show_base=False)
        self.play(FadeIn(hs), FadeIn(cn), run_time=0.6)
        calc(self, ["V = (1/3)πr²h + (2/3)πr³ = (1/3)πr²(h + 2r)",
                    ["= ", F("1", "3"), "×", F("22", "7"), "×", F("7", "2"), "×", F("7", "2"), "× (5 + 7)"],
                    "= 22 × 7 = 154 cm³"],
             ["Add the two volumes, and take out one third pi r squared. That leaves h plus two r in the bracket.",
              "One third, times twenty-two over seven, times seven over two, times seven over two, times twelve.",
              "The twelve cancels with the three and the two twos. One seven cancels too. Twenty-two times seven: one fifty-four cubic centimetres."],
             x=-3.4, y=1.0, size=28)
        self.sfx("correct", -12)
        note(self, "Typical step marking: formula 1, substitution 1, answer 1. The official key may differ.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 2018 + 2023 volume
class P2(AceScene):
    part = (2, "Board 2018, and the 2023 toy's volume")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2018  ·  Q36  ·  3 marks", ["A solid is in the form of a cone mounted on a right circular cylinder, both having same radii. The radius of the base and height of the cone are 7 cm and 9 cm. If the total height of the solid is 30 cm, find the volume of the solid."], AMBER, y=2.6, size=25)
        show_q(self, g, "Twenty eighteen, question thirty-six. A cone on a cylinder, both radius seven. Cone height nine, total height thirty. Find the volume.", think=5)
        cy = cylinder(0.7, 1.7, base=(-5.0, -2.7), top=False)
        cn = cone(0.7, 0.75, base=cy.top_c, show_base=False)
        lab = VGroup(dim([-3.9, -2.7, 0], [-3.9, -1.0, 0], "21"), dim([-3.9, -1.0, 0], [-3.9, -0.25, 0], "9"))
        self.play(FadeIn(cy), FadeIn(cn), FadeIn(lab), run_time=0.6)
        calc(self, ["Cylinder h = 30 − 9 = 21 cm",
                    "V = πr²(21) + (1/3)πr²(9) = πr²(21 + 3)",
                    ["=", F("22", "7"), "× 49 × 24 = 22 × 7 × 24"],
                    "= 3696 cm³"],
             ["The cylinder's height is thirty minus nine, twenty-one.",
              "Cylinder plus cone. A third of nine is three, so it's pi r squared times twenty-four.",
              "Twenty-two over seven times forty-nine times twenty-four.",
              "Thirty-six ninety-six cubic centimetres."],
             x=-3.0, y=0.85, size=28)
        self.sfx("correct", -12)
        self.wait(0.6)
        self.clear_content(0.5)

        g = q_card("SSLC 2023  ·  Q38  ·  5 marks  (volume part)", ["A cone mounted on a hemisphere. Area of base of the cone 38.5 cm², total height 15.5 cm. Find the total surface area and volume of the toy."], CORAL, y=2.6, size=26)
        show_q(self, g, "Now the second half of twenty twenty-three. Last video we found its surface area, two fourteen point five. We already know r is three point five and the cone's height is twelve. Now the volume.", think=0)
        hs = hemisphere(0.7, base=(-5.0, -1.6), down=True, show_rim=True)
        cn = cone(0.7, 1.6, base=(-5.0, -1.6), show_base=False)
        self.play(FadeIn(hs), FadeIn(cn), run_time=0.6)
        calc(self, ["πr² = 38.5,  r = 3.5,  cone h = 12",
                    "V cone = (1/3) × 38.5 × 12 = 154 cm³",
                    "V hemisphere = (2/3)πr³ = (2/3) × 38.5 × 3.5 = 89.83 cm³",
                    "V toy = 154 + 89.83 = 243.83 cm³"],
             [None,
              "Smart move: pi r squared is already given, thirty-eight point five. Cone: one third times thirty-eight point five times twelve, one fifty-four.",
              "Hemisphere: two thirds pi r cubed is two thirds times pi r squared times r. Eighty-nine point eight three.",
              "Add: two forty-three point eight three cubic centimetres."],
             x=-3.3, y=1.2, size=27)
        self.sfx("correct", -12)
        note(self, "Full answer: TSA 214.5 cm², volume ≈ 243.83 cm³. Reuse πr² when the question gives it.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P3 shed
class P3(AceScene):
    part = (3, "Textbook: the shed")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Example 5", ["A shed is a cuboid surmounted by a half cylinder. Base 7 m × 15 m, cuboid height 8 m. Find the volume of air it holds. Machinery takes 300 m³ and 20 workers take 0.08 m³ each. How much air is then in the shed? (π = 22/7)"], GREEN, y=2.6, size=25)
        show_q(self, g, "Example five. Shanta's shed: a cuboid fifteen by seven by eight, with a half cylinder roof. Find the volume of air, then subtract the machinery and the workers.", think=5)
        cb = cuboid(1.2, 1.3, 1.5, base=(-5.6, -2.7), color=GREEN)
        roof = Arc(radius=0.6, start_angle=0, angle=PI, stroke_color=SKY, stroke_width=3).move_arc_center_to(cb.front_top)
        roof.set_fill(SKY, 0.2)
        self.play(FadeIn(cb), FadeIn(roof), run_time=0.6)
        calc(self, ["Half cylinder: r = 3.5 m, length (h) = 15 m",
                    ["V = 15 × 7 × 8 +", F("1", "2"), "×", F("22", "7"), "× 3.5 × 3.5 × 15"],
                    "= 840 + 288.75 = 1128.75 m³",
                    "Workers: 20 × 0.08 = 1.6 m³",
                    "Air = 1128.75 − (300 + 1.6) = 827.15 m³"],
             ["The roof is half a cylinder lying on its side. Its radius is half of seven, three point five, and its length is fifteen.",
              "Cuboid plus half the cylinder.",
              "Eight forty plus two eighty-eight point seven five: eleven twenty-eight point seven five cubic metres.",
              "Workers: twenty times point oh eight, one point six.",
              "Subtract the machinery and the workers: eight twenty-seven point one five cubic metres of air."],
             x=-3.3, y=0.75, size=26)
        self.sfx("correct", -12)
        note(self, "A cylinder lying down: its 'height' is its length.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P4 glass + toy in cylinder
class P4(AceScene):
    part = (4, "Subtracting: the juice glass and the toy")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Example 6", ["A cylindrical glass has inner diameter 5 cm and height 10 cm, but its bottom has a raised hemispherical portion. Find the apparent and the actual capacity. (π = 3.14)"], SKY, y=2.6, size=26)
        show_q(self, g, "Example six. A juice glass, diameter five, height ten. But the bottom has a raised hemisphere that steals space. Find the apparent capacity and the actual capacity.", think=5)
        cy = cylinder(0.75, 2.3, base=(-5.0, -2.5), color=SKY)
        bump = hemisphere(0.75, base=cy.bot_c, down=False, show_rim=False, color=AMBER, op=0.4)
        self.play(FadeIn(cy), FadeIn(bump), run_time=0.6)
        calc(self, ["Apparent = πr²h = 3.14 × 2.5 × 2.5 × 10 = 196.25 cm³",
                    "Hemisphere = (2/3)πr³ = (2/3) × 3.14 × 2.5³ = 32.71 cm³",
                    "Actual = 196.25 − 32.71 = 163.54 cm³"],
             ["What the customer thinks: a full cylinder. One ninety-six point two five.",
              "What the bump takes away: two thirds pi r cubed, thirty-two point seven one.",
              "Actual capacity: one sixty-three point five four cubic centimetres. Here we subtract, because the hemisphere is space the juice can't use."],
             x=-3.3, y=1.0, size=27)
        self.sfx("correct", -12)
        self.wait(0.6)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Example 7", ["A toy is a hemisphere surmounted by a cone. Cone height 2 cm, base diameter 4 cm. Find its volume. A cylinder circumscribes the toy: find the difference of the volumes. (π = 3.14)"], LAV, y=2.6, size=26)
        show_q(self, g, "Example seven. A cone on a hemisphere, radius two, cone height two. Find the volume. Then put the toy snugly inside a cylinder and find the empty space.", think=5)
        box = Rectangle(width=1.6, height=1.6, stroke_color=DIM, stroke_width=2).move_to([-5.0, -1.2, 0])
        hs = hemisphere(0.8, base=(-5.0, -1.2), down=True, show_rim=True)
        cn = cone(0.8, 0.8, base=(-5.0, -1.2), show_base=False)
        box.move_to([-5.0, -1.2, 0])
        self.play(FadeIn(hs), FadeIn(cn), FadeIn(box), run_time=0.6)
        calc(self, ["V toy = (2/3)π(2³) + (1/3)π(2²)(2) = 3.14 × 8 = 25.12 cm³",
                    "Cylinder: r = 2, height = 2 + 2 = 4 cm",
                    "V cylinder = 3.14 × 4 × 4 = 50.24 cm³",
                    "Difference = 50.24 − 25.12 = 25.12 cm³"],
             ["Hemisphere two thirds pi times eight, cone one third pi times four times two. Together eight pi: twenty-five point one two.",
              "The cylinder around it has radius two and height: cone two plus hemisphere two, four.",
              "Its volume: fifty point two four.",
              "Difference: twenty-five point one two. Exactly half the cylinder is empty."],
             x=-3.3, y=1.0, size=27)
        self.sfx("correct", -12)
        self.wait(1.0)
        self.close_part()


# =================================================================== P5 Ex 12.2 Q1, Q2
class P5(AceScene):
    part = (5, "Exercise 12.2: Q1 and Rachel's model")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 12.2  ·  Q1", ["A solid is a cone standing on a hemisphere, both radii 1 cm, and the height of the cone equals its radius. Find the volume in terms of π."], TEAL, y=2.6, size=26)
        show_q(self, g, "Exercise twelve point two, question one. A cone on a hemisphere, radius one, cone height one. Volume in terms of pi.", think=4)
        calc(self, ["V = (1/3)π(1²)(1) + (2/3)π(1³)", "= π/3 + 2π/3 = π cm³"],
             ["One third pi, plus two thirds pi.", "That's exactly pi cubic centimetres. Leave pi as pi when the question says so."], x=-3.0, y=0.9, size=32)
        self.sfx("correct", -12)
        self.wait(0.6)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 12.2  ·  Q2", ["Rachel's model is a cylinder with a cone at each end. Diameter 3 cm, total length 12 cm, each cone 2 cm high. Find the volume of air inside."], AMBER, y=2.6, size=26)
        show_q(self, g, "Question two. Rachel's model: a cylinder with a cone on each end. Diameter three, total length twelve, each cone two centimetres high.", think=5)
        cy = cylinder(0.55, 1.6, base=(-5.0, -1.9), top=False)
        c1 = cone(0.55, 0.6, base=cy.top_c, show_base=False)
        c2 = cone(0.55, 0.6, base=cy.bot_c, down=True, show_base=False)
        self.play(FadeIn(cy), FadeIn(c1), FadeIn(c2), run_time=0.6)
        calc(self, ["r = 1.5;  cylinder h = 12 − 2 − 2 = 8 cm",
                    "V = πr²(8) + 2 × (1/3)πr²(2) = πr²(8 + 4/3)",
                    ["=", F("22", "7"), "× 2.25 ×", F("28", "3"), "= 66 cm³"]],
             ["Radius one point five. The cylinder is twelve minus the two cones, eight.",
              "Cylinder plus two cones: pi r squared times eight plus four thirds.",
              "Twenty-two over seven, times two point two five, times twenty-eight over three: sixty-six cubic centimetres."],
             x=-3.3, y=0.95, size=28)
        self.sfx("correct", -12)
        self.wait(1.0)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 12.2 Q3", "45 gulab jamuns: cylinder + 2 hemispherical ends, length 5 cm, d 2.8 cm. Syrup = 30%. Total syrup?", "cylinder length = 5 − 2.8"),
              ("Ex 12.2 Q6", "Iron pole: cylinder h 220, d 24, plus cylinder h 60, r 8 (cm). Mass at 8 g/cm³? (π = 3.14)", "add the two volumes"),
              ("Ex 12.2 Q8", "Sphere d 8.5 cm + cylindrical neck 8 cm long, d 2 cm. Is 345 cm³ right? (π = 3.14)", "sphere + cylinder"),
              ("Model", "A cylinder (r = 7 cm, h = 10 cm) with a hemisphere on top. Find its volume.", "πr²h + (2/3)πr³")]
        practice_board(self, "textbook and ACE model questions", qs,
                       "Four for you. Name the parts, write each volume, then add or subtract. Pause now. Answers next.", hold=14)
        self.clear_content(0.5)
        answer_rows(self, [("1", "each ≈ 25.05 cm³;  45 × 25.05 × 0.3 ≈ 338 cm³"), ("2", "3.14 × 35520 = 111532.8 cm³  →  ≈ 892.26 kg"),
                           ("3", "321.39 + 25.12 = 346.51 cm³, so 345 is not correct"), ("4", "1540 + 718.67 = 2258.67 cm³")],
                    "Answers. About three thirty-eight cubic centimetres of syrup. About eight ninety-two point two six kilograms. Three forty-six point five one, so the child is not quite right. And twenty-two fifty-eight point six seven.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Add", "joined solids: add the volumes", LAV),
                   ("Subtract", "space taken away: subtract (glass, cavity)", SKY),
                   ("Heights", "split the total height into parts", AMBER),
                   ("Reuse", "if πr² is given, use it directly (2023)", CORAL),
                   ("Half", "half cylinder = half of πr²h (shed)", GREEN)],
                  ["Quick recap.", "Joined solids: add the volumes.", "Space taken away: subtract.",
                   "Split the total height into the heights of the parts.", "If the question gives pi r squared, use it directly.", "And a half cylinder is half of pi r squared h."],
                  "NEXT VIDEO", "Ch 12 · Video 5:  Cut-outs, Depressions and Water", "Hollows, pen stands, and water in a cylinder",
                  "Next time: cut-outs and depressions, where surface and volume both change, and water problems from the board. See you!")
