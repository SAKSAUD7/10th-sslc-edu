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
        ace_intro(self, "CHAPTER 12  ·  VIDEO 5", "Take something out:", "Cut-outs, Depressions and Water",
                  "Welcome back to ACE. Today we cut holes. When you scoop something out of a solid, the volume goes down, but the surface area can go up. And then we pour water.",
                  ["Cut-outs: what happens to SA and V", "Cone hollowed from a cylinder (textbook)", "Hemispheres scooped from both ends (textbook)",
                   "Board 2025 (OR): the bird-bath in reverse", "The pen stand and the lead shots (textbook)", "Board 2025: water left in a cylinder"],
                  [("First, the rule for cut-outs, with two textbook questions.", 2),
                   ("Then a twenty twenty-five board question worked backwards, the pen stand, and the lead shots.", 3),
                   ("And twenty twenty-five's water question.", 1)])


# =================================================================== P1 rule + Ex 12.1 Q8
class P1(AceScene):
    part = (1, "Cut-outs: volume down, surface can go up")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Cutting out a hollow", 34, INK, BOLD).move_to([0, 2.7, 0])
        cy = cylinder(0.9, 2.2, base=(-3.5, -1.8), color=SKY)
        cv = cone(0.9, 2.2, base=cy.top_c, down=True, color=CORAL, show_base=False, op=0.35)
        rows = VGroup(
            VGroup(chip("Volume", LAV, 22), tx("subtract the hollow's volume", 26, INK, SEMIBOLD)).arrange(RIGHT, buff=0.3),
            VGroup(chip("Surface", TEAL, 22), tx("remove the circle you cut through,", 26, INK, SEMIBOLD)).arrange(RIGHT, buff=0.3),
            tx("then add the hollow's inside curved surface", 26, INK, SEMIBOLD)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        rows[2].align_to(rows[1][1], LEFT)
        rows.scale_to_fit_width(min(rows.width, 7.4)).move_to([2.7, -0.3, 0])
        with self.say("Take a solid cylinder and hollow out a cone from the top."):
            self.play(FadeIn(hd), FadeIn(cy), run_time=0.6)
            self.play(FadeIn(cv), run_time=0.8)
        with self.say("Volume is easy: the cone's volume is gone, so subtract it."):
            self.play(FadeIn(rows[0]), run_time=0.5)
        with self.say("Surface area: the top circle is gone, but now there's a new inside surface, the cone's curved surface. Remove the circle, add the inside."):
            self.play(FadeIn(rows[1]), FadeIn(rows[2]), run_time=0.6)
        self.wait(0.8)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 12.1  ·  Q8", ["From a solid cylinder of height 2.4 cm and diameter 1.4 cm, a conical cavity of the same height and diameter is hollowed out. Find the total surface area of the remaining solid to the nearest cm²."], CORAL, y=2.6, size=25)
        show_q(self, g, "Exactly that, from the textbook. Exercise twelve point one, question eight. A cylinder of height two point four and diameter one point four. A cone of the same size is hollowed out. Find the surface area left.", think=5)
        cy = cylinder(0.7, 2.0, base=(-5.0, -2.5), color=SKY, top=False)
        cv = cone(0.7, 2.0, base=cy.top_c, down=True, color=CORAL, show_base=False, op=0.35)
        rim = _ell(cy.top_c, 0.7, SKY)
        self.play(FadeIn(cy), FadeIn(cv), FadeIn(rim), run_time=0.6)
        calc(self, ["r = 0.7,  h = 2.4,  l = √(0.49 + 5.76) = √6.25 = 2.5 cm",
                    "SA = 2πrh + πr² + πrl = πr(2h + r + l)",
                    ["=", F("22", "7"), "× 0.7 × (4.8 + 0.7 + 2.5) = 2.2 × 8"],
                    "= 17.6 cm²  ≈  18 cm²"],
             ["Radius point seven, height two point four. Slant height: root six point two five, two point five.",
              "What's left to touch? The outside wall, the bottom circle, and the inside of the cone. The top circle is gone.",
              "Pi r is two point two. The bracket is eight.",
              "Seventeen point six, which is eighteen square centimetres to the nearest whole number."],
             x=-3.3, y=0.85, size=27)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 Ex 12.1 Q9 + 2025 OR
class P2(AceScene):
    part = (2, "Scooped hemispheres, and Board 2025 (OR)")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 12.1  ·  Q9", ["A wooden article is made by scooping out a hemisphere from each end of a solid cylinder. The cylinder's height is 10 cm and its base radius is 3.5 cm. Find the total surface area of the article."], GREEN, y=2.6, size=25)
        show_q(self, g, "Question nine. A cylinder, height ten, radius three point five, with a hemisphere scooped out of each end. Find the surface area.", think=5)
        cy = cylinder(0.8, 2.2, base=(-5.0, -2.4), color=GREEN, top=False)
        b1 = hemisphere(0.8, base=cy.top_c, down=True, show_rim=True, color=AMBER, op=0.3)
        b2 = hemisphere(0.8, base=cy.bot_c, down=False, show_rim=False, color=AMBER, op=0.3)
        self.play(FadeIn(cy), FadeIn(b1), FadeIn(b2), run_time=0.6)
        calc(self, ["SA = 2πrh + 2πr² + 2πr² = 2πr(h + 2r)",
                    ["= 2 ×", F("22", "7"), "× 3.5 × (10 + 7)"],
                    "= 22 × 17 = 374 cm²"],
             ["Both end circles are gone. In their place, two bowls, each two pi r squared. Plus the outside wall, two pi r h. Factor: two pi r, bracket h plus two r.",
              "Two times twenty-two over seven times three point five is twenty-two. The bracket is seventeen.",
              "Three seventy-four square centimetres."],
             x=-3.3, y=0.95, size=28)
        self.sfx("correct", -12)
        self.wait(0.6)
        self.clear_content(0.5)

        g = q_card("SSLC 2025  ·  Q36 (OR)  ·  4 marks", ["A solid is made of a cylinder with a hemispherical depression of the same radius (r cm) at the top end. The volume of the hemispherical depression is 18000π cm³. If the height of the cylinder is 145 cm, find the total surface area of the solid."], TEAL, y=2.6, size=25)
        show_q(self, g, "Board twenty twenty-five, question thirty-six, the OR choice, four marks. It's the bird-bath from video three, but worked backwards. The depression's volume is eighteen thousand pi. Height one forty-five. Find the total surface area.", think=6)
        cy = cylinder(0.85, 2.2, base=(-5.2, -2.6), color=SKY, top=False)
        bowl = hemisphere(0.85, base=cy.top_c, down=True, show_rim=True, color=TEAL)
        self.play(FadeIn(cy), FadeIn(bowl), run_time=0.6)
        calc(self, ["(2/3)πr³ = 18000π  →  r³ = 27000  →  r = 30 cm",
                    "TSA = 2πrh + πr² + 2πr²   (wall + bottom + bowl)",
                    "= π(2 × 30 × 145 + 900 + 1800)",
                    "= π(8700 + 2700) = 11400π cm²"],
             ["Step one. Two thirds pi r cubed equals eighteen thousand pi. The pis cancel: r cubed is twenty-seven thousand, so r is thirty.",
              "Step two. The surfaces: the outside wall, the bottom circle, and the inside of the bowl. The top circle is gone.",
              "Pi times: two times thirty times one forty-five, plus nine hundred, plus eighteen hundred.",
              "Eleven thousand four hundred pi square centimetres. The question asks in terms of pi, so stop there."],
             x=-3.4, y=0.75, size=26)
        self.sfx("correct", -12)
        note(self, "Typical step marking: r 1, TSA expression 1–2, answer 1. The official key may differ.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P3 pen stand + lead shots
class P3(AceScene):
    part = (3, "The pen stand and the lead shots")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 12.2  ·  Q4", ["A wooden pen stand is a cuboid 15 cm × 10 cm × 3.5 cm with four conical depressions, each of radius 0.5 cm and depth 1.4 cm. Find the volume of wood."], AMBER, y=2.6, size=26)
        show_q(self, g, "Exercise twelve point two, question four. A pen stand: a cuboid fifteen by ten by three point five, with four conical holes, radius point five, depth one point four. Volume of wood?", think=5)
        cb = cuboid(2.0, 0.7, 1.2, base=(-5.4, -2.0), color=AMBER)
        self.play(FadeIn(cb), run_time=0.5)
        calc(self, ["Cuboid = 15 × 10 × 3.5 = 525 cm³",
                    ["One cone =", F("1", "3"), "×", F("22", "7"), "× 0.5 × 0.5 × 1.4 = 0.367 cm³"],
                    "Four cones = 1.47 cm³",
                    "Wood = 525 − 1.47 = 523.53 cm³"],
             ["The block: five twenty-five.", "One conical hole: about point three six seven.", "Four of them: one point four seven.",
              "Wood left: five twenty-three point five three cubic centimetres."],
             x=-2.6, y=0.95, size=28)
        self.sfx("correct", -12)
        self.wait(0.6)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 12.2  ·  Q5", ["An inverted cone, height 8 cm, open top of radius 5 cm, is full of water. Lead shots, each a sphere of radius 0.5 cm, are dropped in, and one-fourth of the water flows out. How many lead shots?"], SKY, y=2.6, size=26)
        show_q(self, g, "Question five. A cone full of water. Drop in lead shots of radius point five, until a quarter of the water spills out. How many shots?", think=5)
        cn = cone(1.0, 2.2, base=(-5.0, 0.0), down=True, color=SKY)
        self.play(FadeIn(cn), run_time=0.5)
        calc(self, ["Water = (1/3)π × 25 × 8 = 200π/3",
                    "Spilled = ¼ of it = 50π/3",
                    "One shot = (4/3)π(0.5)³ = π/6",
                    "n = (50π/3) ÷ (π/6) = 100 shots"],
             ["The cone holds one third pi times twenty-five times eight: two hundred pi over three.",
              "A quarter spills: fifty pi over three. That spilled water equals the volume of all the shots.",
              "One shot: four thirds pi times one eighth, pi over six.",
              "Divide: one hundred lead shots. Keep pi as pi. It cancels at the end."],
             x=-3.0, y=1.0, size=28)
        self.sfx("correct", -12)
        note(self, "Water that overflows = volume of whatever was dropped in.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P4 2025 water
class P4(AceScene):
    part = (4, "Board 2025: water left in the cylinder")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2025  ·  Q36  ·  4 marks", ["A solid of a cone (height 120 cm, radius 60 cm) standing on a hemisphere (radius 60 cm) is placed upright in a cylinder full of water, touching the bottom. The cylinder's radius is 60 cm and its height 180 cm. Find the volume of water left, in terms of π."], CORAL, y=2.6, size=24)
        show_q(self, g, "Board twenty twenty-five, question thirty-six, four marks. This is textbook exercise twelve point two, question seven, word for word. A cone on a hemisphere is lowered into a cylinder full of water. Find the water left.", think=6)
        cy = cylinder(0.75, 2.6, base=(-5.0, -2.7), color=SKY, op=0.25)
        hs = hemisphere(0.75, base=cy.bot_c + UP * 0.75, down=True, show_rim=False, color=AMBER, op=0.5)
        cn = cone(0.75, 1.85, base=cy.bot_c + UP * 0.75, color=AMBER, show_base=False, op=0.5)
        self.play(FadeIn(cy), run_time=0.4)
        with self.say("The solid fits exactly: hemisphere sixty plus cone one twenty is one eighty, the cylinder's height. Whatever space the solid takes, that water spills out."):
            self.play(FadeIn(hs, shift=DOWN * 0.5), FadeIn(cn, shift=DOWN * 0.5), run_time=1.0)
        col = calc(self, ["Cylinder = π(60²)(180) = 648000π",
                    "Cone = (1/3)π(60²)(120) = 144000π",
                    "Hemisphere = (2/3)π(60³) = 144000π",
                    "Water left = 648000π − 288000π = 360000π cm³"],
             ["Cylinder: pi times thirty-six hundred times one eighty, six lakh forty-eight thousand pi.",
              "Cone: one third pi times thirty-six hundred times one twenty, one lakh forty-four thousand pi.",
              "Hemisphere: two thirds pi times sixty cubed. Also one lakh forty-four thousand pi.",
              "Water left: cylinder minus the solid. Three lakh sixty thousand pi cubic centimetres."],
             x=-3.3, y=0.7, size=26)
        self.sfx("correct", -12)
        tb = tx("(With π = 22/7, as in the textbook: ≈ 1131428.57 cm³ ≈ 1.131 m³)", 22, SKY, SEMIBOLD)
        tb.next_to(col, DOWN, buff=0.2, aligned_edge=LEFT)
        with self.say("The board asked for pi form. The textbook uses twenty-two over seven, about one point one three one cubic metres."):
            self.play(FadeIn(tb), run_time=0.4)
        note(self, "Typical step marking: each volume 1, answer 1. The official key may differ.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P5 tricks
class P5(AceScene):
    part = (5, "Four habits for cut-out and water questions")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Four habits", 34, INK, BOLD).move_to([0, 2.6, 0])
        items = [("Draw it", "Sketch the solid and shade what was removed.", TEAL,
                  "One. Draw it, and shade what was removed. Half the marks are in seeing the shape."),
                 ("List surfaces", "Write: outside wall + bottom + inside hollow …", SKY,
                  "Two. For surface area, list every surface you can touch, in words, before any numbers."),
                 ("Keep π", "If the answer is 'in terms of π', never substitute.", AMBER,
                  "Three. If the answer is in terms of pi, keep pi all the way. It often cancels."),
                 ("Overflow", "Water spilled = volume of the solid dropped in.", CORAL,
                  "Four. Water that overflows, or rises, equals the volume of the solid put in. That's the key to every water question.")]
        rows = VGroup()
        for a, b, c, _ in items:
            ch = chip(a, c, 22)
            ch[0].stretch_to_fit_width(2.6)
            ch[1].move_to(ch[0])
            rows.add(VGroup(ch, tx(b, 26, INK, SEMIBOLD)).arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, -0.2, 0])
        with self.say("Four habits that make these questions safe."):
            self.play(FadeIn(hd), run_time=0.4)
        for r, t in zip(rows, items):
            with self.say(t[3]):
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        self.wait(0.8)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "A cone (r 7, h 24) is hollowed from a cylinder of the same r, h (cm). TSA left?", "l = 25; 2πrh + πr² + πrl"),
              ("Model", "Cube of edge 10 cm with a hemispherical depression, r 3 cm. SA and V? (π = 3.14)", "600 − πr² + 2πr²"),
              ("Model", "A sphere (r 3 cm) is dropped into a full cylinder of water. Overflow? (π = 22/7)", "overflow = sphere"),
              ("Model", "A sphere (r 3 cm) sinks in water in a cylinder of radius 6 cm. Rise in level?", "πR²(rise) = (4/3)πr³")]
        practice_board(self, "ACE model questions in board style", qs,
                       "Four for you. Draw each one, list the surfaces, and keep pi where you can. Pause now. Answers next.", hold=14)
        self.clear_content(0.5)
        answer_rows(self, [("1", "22/7 × 7 × (48 + 7 + 25) = 1760 cm²"), ("2", "SA = 600 + 28.26 = 628.26 cm²;  V = 1000 − 56.52 = 943.48 cm³"),
                           ("3", "(4/3) × 22/7 × 27 = 113.14 cm³"), ("4", "36 × rise = 36  →  rise = 1 cm")],
                    "Answers. Seventeen sixty square centimetres. Six twenty-eight point two six square centimetres and nine forty-three point four eight cubic centimetres. One thirteen point one four cubic centimetres. And the level rises exactly one centimetre.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Volume", "cut-out: subtract its volume", LAV),
                   ("Surface", "remove the circle, add the inside curve", TEAL),
                   ("Backwards", "from a given volume, find r first (2025 OR)", CORAL),
                   ("Overflow", "spilled or risen water = solid's volume", SKY),
                   ("π form", "keep π when asked 'in terms of π'", AMBER)],
                  ["Quick recap.", "A cut-out: subtract its volume.", "For surface: remove the circle, add the inside curve.",
                   "From a given volume, find r first.", "Spilled or risen water equals the solid's volume.", "And keep pi when the question asks for it."],
                  "NEXT VIDEO", "Ch 12 · Video 6:  Board 4- and 5-Markers Solved", "2019, 2026 and the 2026 OR, step by step",
                  "Next time: the big board questions, from twenty nineteen and twenty twenty-six, solved step by step. See you!")
