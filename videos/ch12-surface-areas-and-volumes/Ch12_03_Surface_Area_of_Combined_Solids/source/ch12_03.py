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
        ace_intro(self, "CHAPTER 12  ·  VIDEO 3", "Join solids together:", "Surface Area of Combined Solids",
                  "Welcome back to ACE. Real objects are rarely one solid. A top is a cone and a hemisphere. A rocket is a cone on a cylinder. Today we find the surface area of solids joined together.",
                  ["The one idea: only what you can see", "Textbook: the top, the block, the bird-bath", "Textbook: the two-colour rocket",
                   "Board 2023: the toy (surface area)", "Capsule and tent (textbook)", "Practice with answers"],
                  [("First, the one idea that makes every question easy.", 2),
                   ("Then the textbook's four examples, a board question from twenty twenty-three, and the capsule and tent.", 3),
                   ("And practice.", 1)])


# =================================================================== P1 idea + top
class P1(AceScene):
    part = (1, "Only what you can see")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Surface area of a combined solid = the surfaces you can still touch", 30, INK, BOLD).move_to([0, 2.7, 0])
        cn = cone(0.9, 1.8, base=(-2.2, 0.2), down=True, show_base=False)
        cb = Ellipse(width=1.8, height=1.8 * K, stroke_color=AMBER, stroke_width=3, fill_color=AMBER, fill_opacity=0.45).move_to(cn.bot_c)
        hs = hemisphere(0.9, base=(2.2, -0.6), down=False, show_rim=False)
        hb = Ellipse(width=1.8, height=1.8 * K, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.45).move_to(hs.bot_c)
        with self.say("Here is the one idea for this whole video. Take a cone and a hemisphere. Each has a flat circular face."):
            self.play(FadeIn(hd), FadeIn(cn), FadeIn(cb), FadeIn(hs), FadeIn(hb), run_time=0.8)
        target = np.array([-3.0, -0.2, 0])
        with self.say("Stick the flat faces together to make a toy. Those two circles are now inside. You can't paint them, so they are not part of the surface area."):
            self.play(VGroup(cn, cb).animate.shift(target - cn.bot_c), VGroup(hs, hb).animate.shift(target - hs.bot_c), run_time=1.4)
            self.play(FadeOut(cb), FadeOut(hb), run_time=0.8)
        rule = fbox(["TSA of toy = CSA of hemisphere + CSA of cone", "        = 2πr²  +  πrl"], TEAL, 28, "WHAT YOU CAN SEE")
        rule.scale_to_fit_width(min(rule.width, 7.0)).move_to([2.9, -0.6, 0])
        with self.say("So the surface area of the toy is the curved surface of the hemisphere, two pi r squared, plus the curved surface of the cone, pi r l. It is not the sum of the two total surface areas."):
            self.play(FadeIn(rule), run_time=0.6)
        self.wait(0.8)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Example 1", ["A top is a cone surmounted by a hemisphere. The entire top is 5 cm high and its diameter is 3.5 cm. Find the area to be coloured. (π = 22/7)"], SKY, y=2.6, size=26)
        show_q(self, g, "The textbook's first example. Rasheed's top: a cone with a hemisphere on it. Total height five, diameter three point five. Find the area he has to colour.", think=5)
        hs = hemisphere(0.9, base=(-5.0, -0.9), down=False, show_rim=True)
        cn = cone(0.9, 1.65, base=(-5.0, -0.9), down=True, show_base=False)
        labs = VGroup(dim([-3.8, 0.0, 0], [-3.8, -2.55, 0], "5 cm"), tx("d = 3.5", 22, INK, SEMIBOLD).move_to([-5.0, 0.3, 0]))
        self.play(FadeIn(hs), FadeIn(cn), FadeIn(labs), run_time=0.6)
        calc(self, ["r = 1.75 cm;  cone h = 5 − 1.75 = 3.25 cm",
                    "l = √(1.75² + 3.25²) ≈ 3.7 cm",
                    ["CSA hemisphere = 2πr² = 2 ×", F("22", "7"), "× 1.75 × 1.75 = 19.25"],
                    ["CSA cone = πrl =", F("22", "7"), "× 1.75 × 3.7 = 20.35"],
                    "Area to colour ≈ 19.25 + 20.35 = 39.6 cm²"],
             ["Radius is half the diameter: one point seven five. The cone's height is the total, five, minus the hemisphere's height, which is its radius. Three point two five.",
              "Slant height by Pythagoras: about three point seven.",
              "Curved surface of the hemisphere: two pi r squared, nineteen point two five.",
              "Curved surface of the cone: pi r l, twenty point three five.",
              "Add them: about thirty-nine point six square centimetres."],
             x=-3.0, y=1.05, size=26)
        self.sfx("correct", -12)
        note(self, "Height of a hemisphere = its radius. Subtract it to get the cone's height.")
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 block + bird-bath
class P2(AceScene):
    part = (2, "Covering and uncovering: block and bird-bath")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Example 2", ["A decorative block is a cube of edge 5 cm with a hemisphere of diameter 4.2 cm fixed on top. Find the total surface area of the block. (π = 22/7)"], GREEN, y=2.6, size=26)
        show_q(self, g, "Example two. A cube of edge five, with a hemisphere of diameter four point two fixed on top. Find the total surface area.", think=5)
        cb = cuboid(2.0, 2.0, 1.2, base=(-5.0, -2.6), color=GREEN)
        hs = hemisphere(0.75, base=cb.top_c, down=False, show_rim=True)
        self.play(FadeIn(cb), FadeIn(hs), run_time=0.6)
        calc(self, ["TSA of cube = 6 × 5² = 150 cm²",
                    "Block = 150 − πr² + 2πr² = 150 + πr²",
                    ["πr² =", F("22", "7"), "× 2.1 × 2.1 = 13.86 cm²"],
                    "TSA of block = 150 + 13.86 = 163.86 cm²"],
             ["The cube alone: six times twenty-five, one fifty.",
              "The hemisphere covers a circle of the top face, so take away pi r squared. But it adds its own curved surface, two pi r squared. Net effect: plus pi r squared.",
              "With r two point one: thirteen point eight six.",
              "Total: one sixty-three point eight six square centimetres."],
             x=-2.9, y=1.05, size=28)
        self.sfx("correct", -12)
        note(self, "Covered: subtract the circle. Added: the new curved surface.")
        self.wait(0.8)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Example 4", ["A bird-bath is a cylinder with a hemispherical depression at one end. The cylinder's height is 1.45 m and its radius is 30 cm. Find its total surface area. (π = 22/7)"], TEAL, y=2.6, size=26)
        show_q(self, g, "Example four. Mayank's bird-bath: a cylinder, with a hemisphere scooped out of the top. Height one point four five metres, radius thirty centimetres.", think=5)
        cy = cylinder(0.9, 2.4, base=(-5.0, -2.5), color=SKY, top=False)
        bowl = hemisphere(0.9, base=cy.top_c, down=True, show_rim=True, color=TEAL)
        self.play(FadeIn(cy), FadeIn(bowl), run_time=0.6)
        calc(self, ["Surfaces: CSA of cylinder + CSA of hemisphere",
                    "= 2πrh + 2πr² = 2πr(h + r)",
                    ["= 2 ×", F("22", "7"), "× 30 × (145 + 30)"],
                    "= 33000 cm² = 3.3 m²"],
             ["Which surfaces can you touch? The outside wall of the cylinder, and the inside of the bowl. The top circle is gone, scooped out. The textbook leaves the bottom out too.",
              "Two pi r h plus two pi r squared. Take out two pi r: two pi r, bracket h plus r.",
              "Change one point four five metres to one forty-five centimetres first. Then two times twenty-two over seven, times thirty, times one seventy-five.",
              "Thirty-three thousand square centimetres, which is three point three square metres."],
             x=-3.3, y=1.05, size=28)
        self.sfx("correct", -12)
        note(self, "Same units first: 1.45 m = 145 cm. 10000 cm² = 1 m². Board 2025 (OR) used this shape and also counted the bottom.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P3 rocket
class P3(AceScene):
    part = (3, "The two-colour rocket: a ring of base")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Example 3", ["A toy rocket is a cone on a cylinder. Total height 26 cm, cone height 6 cm. Cone base diameter 5 cm, cylinder base diameter 3 cm. The cone is painted orange and the cylinder yellow. Find each area. (π = 3.14)"], AMBER, y=2.6, size=25)
        show_q(self, g, "Example three, the rocket. A cone sits on a cylinder, but the cone is wider. Cone diameter five, cylinder diameter three. Total height twenty-six, cone height six. Find the area painted orange and the area painted yellow. Use three point one four.", think=6)
        cy = cylinder(0.42, 2.1, base=(-5.2, -2.75), color=AMBER, top=False)
        cn = cone(0.75, 1.0, base=cy.top_c, color=CORAL)
        ring = Annulus(inner_radius=0.42, outer_radius=0.75, fill_color=CORAL, fill_opacity=0.6, stroke_width=0).stretch(K, 1).move_to(cy.top_c)
        self.play(FadeIn(cy), FadeIn(cn), run_time=0.6)
        with self.say("Look under the cone. Its base is bigger than the top of the cylinder, so a ring of the cone's base shows. That ring gets painted orange too."):
            self.play(FadeIn(ring), Indicate(ring, color=CORAL), run_time=1.2)
        calc(self, ["Cone: r = 2.5, h = 6, l = √(2.5² + 6²) = 6.5 cm",
                    "Orange = πrl + πr² − πr'²",
                    "= 3.14 × (16.25 + 6.25 − 2.25) = 3.14 × 20.25 = 63.585 cm²",
                    "Cylinder: r' = 1.5, h' = 26 − 6 = 20 cm",
                    "Yellow = 2πr'h' + πr'² = 3.14 × 1.5 × 41.5 = 195.465 cm²"],
             ["Cone: radius two point five, height six, slant height six point five.",
              "Orange is the cone's curved surface, plus its base circle, minus the cylinder's circle it sits on. That's the ring.",
              "Three point one four times twenty point two five: sixty-three point five eight five.",
              "Cylinder: radius one point five, height twenty-six minus six, twenty.",
              "Yellow is the cylinder's curved surface plus its bottom circle: pi r, bracket two h plus r. One ninety-five point four six five."],
             x=-3.6, y=0.75, size=25)
        self.sfx("correct", -12)
        note(self, "Ask: which circles are hidden, which are visible? A wider base leaves a ring.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P4 2023 toy (TSA)
class P4(AceScene):
    part = (4, "Board 2023: the toy, surface area")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2023  ·  Q38  ·  5 marks", ["A wooden solid toy is made by mounting a cone on the circular base of a hemisphere. If the area of base of the cone is 38.5 cm² and the total height of the toy is 15.5 cm, find the total surface area and volume of the toy."], CORAL, y=2.6, size=25)
        show_q(self, g, "Now a real board question. Twenty twenty-three, question thirty-eight, five marks. A cone on a hemisphere. The base area of the cone is thirty-eight point five, the total height fifteen point five. Find the surface area and the volume. Today, the surface area. The volume comes in the next video.", think=6)
        hs = hemisphere(0.7, base=(-5.2, -1.6), down=True, show_rim=True)
        cn = cone(0.7, 1.8, base=(-5.2, -1.6), show_base=False)
        lab = dim([-4.2, 0.2, 0], [-4.2, -2.3, 0], "15.5")
        self.play(FadeIn(hs), FadeIn(cn), FadeIn(lab), run_time=0.6)
        calc(self, ["πr² = 38.5  →  r² = 38.5 × 7 ÷ 22 = 12.25  →  r = 3.5 cm",
                    "Cone h = 15.5 − 3.5 = 12 cm;  l = √(3.5² + 12²) = √156.25 = 12.5 cm",
                    ["TSA = πrl + 2πr² = πr(l + 2r) =", F("22", "7"), "× 3.5 × 19.5"],
                    "= 11 × 19.5 = 214.5 cm²"],
             ["Base area pi r squared is thirty-eight point five. So r squared is twelve point two five, and r is three point five.",
              "The hemisphere's height is its radius, so the cone's height is fifteen point five minus three point five, twelve. Slant height: root one fifty-six point two five, twelve point five.",
              "Surface: cone's curved surface plus hemisphere's curved surface. Pi r, bracket l plus two r: twenty-two over seven times three point five times nineteen point five.",
              "Eleven times nineteen point five: two fourteen point five square centimetres."],
             x=-3.2, y=0.85, size=25)
        self.sfx("correct", -12)
        tb = tx("Same toy as textbook Exercise 12.1 Q3 (r = 3.5, height 15.5).", 22, SKY, SEMIBOLD).move_to([0.3, -2.45, 0])
        with self.say("This is exactly textbook exercise twelve point one, question three. The board just gave the base area instead of the radius."):
            self.play(FadeIn(tb), run_time=0.4)
        note(self, "Typical step marking: r 1, l 1, TSA 1 (volume carries the rest). The official key may differ.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P5 capsule + tent
class P5(AceScene):
    part = (5, "Capsule and tent")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  ·  Exercise 12.1  ·  Q6", ["A medicine capsule is a cylinder with two hemispheres stuck to its ends. The whole capsule is 14 mm long and its diameter is 5 mm. Find its surface area."], LAV, y=2.6, size=26)
        show_q(self, g, "Exercise twelve point one, question six. A capsule: a cylinder with a hemisphere on each end. Total length fourteen millimetres, diameter five.", think=5)
        cy = cylinder(0.6, 1.6, base=(-5.0, -1.5), color=LAV, top=False)
        h1 = hemisphere(0.6, base=cy.top_c, down=False, show_rim=False, color=LAV)
        h2 = hemisphere(0.6, base=cy.bot_c, down=True, show_rim=False, color=LAV)
        self.play(FadeIn(cy), FadeIn(h1), FadeIn(h2), run_time=0.6)
        calc(self, ["r = 2.5 mm;  cylinder h = 14 − 2.5 − 2.5 = 9 mm",
                    "SA = 2πr² + 2πrh + 2πr² = 2πr(2r + h)",
                    ["= 2 ×", F("22", "7"), "× 2.5 × 14 = 220 mm²"]],
             ["Radius two point five. Each hemisphere takes two point five of the length, so the cylinder is fourteen minus five, nine.",
              "Two hemispheres make a sphere, four pi r squared, plus the cylinder's curved surface. Factor: two pi r, bracket two r plus h.",
              "Two r plus h is fourteen, and the sevens cancel: two hundred twenty square millimetres."],
             x=-3.3, y=1.05, size=28)
        self.sfx("correct", -12)
        self.wait(0.6)
        self.clear_content(0.5)

        g = q_card("Textbook  ·  Exercise 12.1  ·  Q7", ["A tent is a cylinder with a conical top. The cylinder is 2.1 m high with diameter 4 m, and the slant height of the top is 2.8 m. Find the canvas used, and its cost at ₹500 per m². (No canvas on the base.)"], GREEN, y=2.6, size=25)
        show_q(self, g, "Question seven, the tent. A cylinder two point one metres high, diameter four, with a cone on top of slant height two point eight. Find the canvas, and its cost at five hundred rupees a square metre.", think=5)
        cy = cylinder(1.0, 1.3, base=(-5.0, -2.4), color=GREEN, top=False)
        cn = cone(1.0, 1.0, base=cy.top_c, color=GREEN, show_base=False)
        self.play(FadeIn(cy), FadeIn(cn), run_time=0.6)
        calc(self, ["Canvas = CSA cylinder + CSA cone = 2πrh + πrl",
                    ["= πr(2h + l) =", F("22", "7"), "× 2 × (4.2 + 2.8)"],
                    "= 22/7 × 2 × 7 = 44 m²",
                    "Cost = 44 × 500 = ₹22000"],
             ["Canvas covers the cylinder's wall and the cone's slope. No base, and the join is hidden.",
              "Pi r, bracket two h plus l. Radius two, two h is four point two, plus two point eight.",
              "That bracket is seven, so the seven cancels: forty-four square metres.",
              "At five hundred rupees: twenty-two thousand rupees."],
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
        qs = [("Ex 12.1 Q2", "Hollow hemisphere (d = 14 cm) with a hollow cylinder on top; total height 13 cm. Inner surface area?", "cylinder h = 13 − 7"),
              ("Ex 12.1 Q4", "A cube of side 7 cm is topped by a hemisphere. Greatest diameter? Surface area of the solid?", "6a² − πr² + 2πr²"),
              ("Ex 12.1 Q5", "A hemisphere of diameter l is cut out of one face of a cube of edge l. Surface area left?", "6l² − πr² + 2πr²"),
              ("Model", "A closed cylinder (r = 7 cm, h = 10 cm) has a hemisphere on top. Total surface area?", "wall + bottom + dome"),
              ("Model", "A cone (r = 3 cm, l = 5 cm) sits on a cylinder (r = 3 cm, h = 8 cm, closed bottom). Surface area? (π = 3.14)", "πrl + 2πrh + πr²")]
        practice_board(self, "textbook and ACE model questions", qs,
                       "Five for you. For each one, first list the surfaces you can touch. Then add. Pause now. Answers next.", hold=14)
        self.clear_content(0.5)
        answer_rows(self, [("1", "2πr(r + h) = 2 × 22/7 × 7 × 13 = 572 cm²"), ("2", "d = 7 cm;  294 + 38.5 = 332.5 cm²"),
                           ("3", "6l² + πl²/4 = (l²/4)(24 + π)"), ("4", "440 + 154 + 308 = 902 cm²"),
                           ("5", "3.14 × (15 + 48 + 9) = 3.14 × 72 = 226.08 cm²")],
                    "Answers. Five seventy-two square centimetres. Diameter seven, area three thirty-two point five. l squared over four, times twenty-four plus pi. Nine oh two. And two twenty-six point oh eight.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Touch test", "count only surfaces you can still touch", TEAL),
                   ("Hidden faces", "joined flat faces drop out", SKY),
                   ("Covered", "subtract the circle, add the curved part (block)", GREEN),
                   ("Ring", "a wider base leaves a visible ring (rocket)", CORAL),
                   ("Heights", "hemisphere height = r; subtract it", AMBER)],
                  ["Quick recap.", "Count only the surfaces you can still touch.", "Flat faces that are joined drop out.",
                   "If a solid covers part of a face, subtract that circle and add its curved surface.", "A wider base leaves a ring that still shows.",
                   "And a hemisphere's height is its radius."],
                  "NEXT VIDEO", "Ch 12 · Video 4:  Volume of Combined Solids", "Sheds, juice glasses, toys, and 2023's volume",
                  "Next time: volume of combined solids. Good news, volumes simply add. We finish the twenty twenty-three toy there. See you!")
