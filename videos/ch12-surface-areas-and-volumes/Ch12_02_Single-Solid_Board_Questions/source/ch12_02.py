import sys
sys.path.insert(0, "/tmp/ace/c12")
from p12 import *
from p12 import _QB, _ell


def note(scene, text, y=-3.05):
    scene.play(FadeIn(scene.note(text, MUTED, y=y, size=18)), run_time=0.4)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 12  ·  VIDEO 2", "Put numbers in:", "Single-Solid Board Questions",
                  "Welcome back to ACE. You know the formulas. Now let's use them with numbers, on every single-solid question from the board papers: the one-markers, a two-marker and a three-marker.",
                  ["Four numerical one-markers", "Board 2016: cone CSA, and its OR", "Board 2022: work backwards from volume",
                   "Joining two cubes (textbook)", "A full cone: l, CSA, TSA, volume", "Practice with answers"],
                  [("First, four quick one-markers, then a two-marker with its OR choice.", 2),
                   ("Then a three-marker where you work backwards, two cubes joined end to end, and one cone done completely.", 3),
                   ("And practice.", 1)])


# =================================================================== P1 one-markers
class P1(AceScene):
    part = (1, "Four numerical one-markers")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = mcq2("SSLC 2017  ·  Q4  ·  1 mark", "The volume of a right circular cylinder whose circular base area is 154 sq.cm and height 10 cm is",
                 ["15.40 c.c.", "15400 c.c.", "1.540 c.c.", "1540 c.c."], SKY, y=1.4)
        show_mcq(self, g, "Twenty seventeen. The base area is given: one fifty-four. Height ten. Volume?", think=5)
        w = tx("V = base area × h = 154 × 10 = 1540 c.c.", 30, AMBER, BOLD).move_to([0, -1.2, 0])
        with self.say("Volume of a cylinder is pi r squared times h, and pi r squared is the base area. So one fifty-four times ten: fifteen forty cubic centimetres. Option D. c c means cubic centimetres."):
            self.play(FadeIn(w), run_time=0.4)
            mark_option(self, g, 3, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2020  ·  Q8  ·  1 mark", "If the area of the circular base of a cylinder is 22 cm² and its height is 10 cm, then the volume of the cylinder is",
                 ["2200 cm²", "2200 cm³", "220 cm³", "220 cm²"], AMBER, y=1.4)
        show_mcq(self, g, "Twenty twenty, almost the same idea. Base area twenty-two, height ten. Watch the units in the options.", think=5)
        w = tx("V = 22 × 10 = 220 cm³", 32, AMBER, BOLD).move_to([0, -1.2, 0])
        with self.say("Twenty-two times ten is two twenty. Two options say two twenty, but D is in square centimetres, which is an area. Volume is cubic: option C."):
            self.play(FadeIn(w), run_time=0.4)
            mark_option(self, g, 2, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2018  ·  Q8  ·  1 mark", "The surface area of a sphere of radius 7 cm is", ["88 cm²", "616 cm²", "661 cm²", "308 cm²"], LAV, y=1.5)
        show_mcq(self, g, "Twenty eighteen. Surface area of a sphere of radius seven.", think=5)
        w = eq_row(["4πr² = 4 ×", frac("22", "7", 26, INK), "× 7 × 7 = 4 × 22 × 7 =", tx("616 cm²", 34, AMBER, HEAVY)], 30).move_to([0, -1.0, 0])
        with self.say("Four pi r squared. The seven in twenty-two over seven cancels one seven: four times twenty-two times seven, six sixteen. Option B. And notice three oh eight is half of it, a hemisphere's curved surface. A classic distractor."):
            self.play(FadeIn(w), run_time=0.4)
            mark_option(self, g, 1, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2021  ·  Q36  ·  1 mark", "The surface area of a sphere is 616 sq.cm. Then the radius of the same sphere is", ["49 cm", "14 cm", "21 cm", "7 cm"], CORAL, y=1.5)
        show_mcq(self, g, "And twenty twenty-one turned it around. The surface area is six sixteen. Find the radius.", think=5)
        w = calc(self, ["4 × (22/7) × r² = 616", "r² = 616 × 7 ÷ 88 = 49", "r = 7 cm"],
                 ["Set four pi r squared equal to six sixteen.", "Eighty-eight over seven times r squared is six sixteen, so r squared is forty-nine.",
                  "r is seven. Option D. If you picked forty-nine, you stopped at r squared."], x=-3.0, y=-0.2, size=30)
        mark_option(self, g, 3, True)
        self.close_part()


# =================================================================== P2 2016 two-marker
class P2(AceScene):
    part = (2, "Board 2016: a two-marker and its OR")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2016  ·  Q24  ·  2 marks", ["The radius of a cone is 7 cm and its slant height is 10 cm. Calculate the curved surface area of the cone."], AMBER, y=2.55, size=27)
        show_q(self, g, "Twenty sixteen, question twenty-four, two marks. Radius seven, slant height ten. Find the curved surface area.", think=6)
        cn = cone(1.1, 2.2, base=(-4.6, -2.0))
        labs = VGroup(tx("r = 7", 24, INK, SEMIBOLD).next_to(cn.bot_c, DOWN, buff=0.35), tx("l = 10", 24, AMBER, SEMIBOLD).move_to(cn.apex + DOWN * 1.1 + RIGHT * 1.1))
        self.play(FadeIn(cn), FadeIn(labs), run_time=0.6)
        calc(self, [["CSA = πrl"], ["=", frac("22", "7", 28, INK), "× 7 × 10"], "= 22 × 10 = 220 cm²"],
             ["Curved surface area of a cone: pi r l.", "Twenty-two over seven, times seven, times ten.", "The sevens cancel: twenty-two times ten, two hundred twenty square centimetres."],
             x=-1.8, y=0.9, size=32)
        self.sfx("correct", -12)
        note(self, "Typical step marking: formula + substitution 1, answer with unit 1. The official key may differ.")
        self.wait(0.8)
        self.clear_content(0.5)

        g = q_card("SSLC 2016  ·  Q24 (OR)  ·  2 marks", ["Calculate the volume of a right circular cylinder whose radius is 7 cm and height is 10 cm."], LAV, y=2.55, size=27)
        show_q(self, g, "Its OR choice. A cylinder, radius seven, height ten. Find the volume.", think=6)
        cy = cylinder(1.0, 2.0, base=(-4.6, -2.0))
        labs = VGroup(tx("r = 7", 24, INK, SEMIBOLD).next_to(cy.top_c, UP, buff=0.3), tx("h = 10", 24, INK, SEMIBOLD).next_to(cy, RIGHT, buff=0.2))
        self.play(FadeIn(cy), FadeIn(labs), run_time=0.6)
        calc(self, [["V = πr²h"], ["=", frac("22", "7", 28, INK), "× 7 × 7 × 10"], "= 22 × 7 × 10 = 1540 cm³"],
             ["Volume of a cylinder: pi r squared h.", "Twenty-two over seven, times seven times seven, times ten.", "One seven cancels: twenty-two times seventy, fifteen forty cubic centimetres."],
             x=-1.8, y=0.9, size=32)
        self.sfx("correct", -12)
        tip = tx("Tip: with π = 22/7, cancel a 7 first. The arithmetic gets easy.", 24, SKY, SEMIBOLD).move_to([0, -2.1, 0])
        with self.say("A habit worth building: with twenty-two over seven, cancel a seven before you multiply anything."):
            self.play(FadeIn(tip), run_time=0.4)
        self.close_part()


# =================================================================== P3 2022 three-marker
class P3(AceScene):
    part = (3, "Board 2022: work backwards from the volume")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2022  ·  Q33  ·  3 marks", ["The volume of a solid right circular cylinder is 2156 cm³. If the height of the cylinder is 14 cm, then find its curved surface area. [Take π = 22/7]"], CORAL, y=2.55, size=27)
        show_q(self, g, "Twenty twenty-two, question thirty-three, three marks. The volume is twenty-one fifty-six, the height fourteen. We need the curved surface area, but we don't know r. So find r first.", think=8)
        cy = cylinder(0.7, 2.2, base=(-5.5, -2.4))
        q = tx("r = ?", 26, AMBER, BOLD).next_to(cy.top_c, UP, buff=0.3)
        hl = tx("h = 14", 24, INK, SEMIBOLD).next_to(cy, RIGHT, buff=0.15)
        self.play(FadeIn(cy), FadeIn(q), FadeIn(hl), run_time=0.6)
        calc(self, [["Step 1:  πr²h = 2156"],
                    ["", frac("22", "7", 26, INK), "× r² × 14 = 2156   →   44r² = 2156"],
                    ["r² = 49   →   r = 7 cm"],
                    ["Step 2:  CSA = 2πrh = 2 ×", frac("22", "7", 26, INK), "× 7 × 14"],
                    "= 44 × 14 = 616 cm²"],
             ["Step one. Volume, pi r squared h, equals twenty-one fifty-six.", "Twenty-two over seven times fourteen is forty-four. So forty-four r squared is twenty-one fifty-six.",
              "Divide: r squared is forty-nine, so r is seven.", "Step two. Curved surface area, two pi r h: two times twenty-two over seven, times seven, times fourteen.",
              "Forty-four times fourteen: six hundred sixteen square centimetres."],
             x=-3.5, y=0.6, size=26, buff=0.22)
        self.sfx("correct", -12)
        note(self, "Typical step marking: find r 1, CSA formula + substitution 1, answer 1. The official key may differ.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P4 two cubes, a full cone
class P4(AceScene):
    part = (4, "Two cubes joined, and a full cone")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 12.1  ·  Q1", ["2 cubes each of volume 64 cm³ are joined end to end. Find the surface area of the resulting cuboid."], GREEN, y=2.55, size=27)
        show_q(self, g, "Exercise twelve point one, question one. Two cubes of volume sixty-four are joined end to end. Find the surface area of the cuboid.", think=6)
        c1 = cuboid(1.4, 1.4, 1.0, base=(-5.0, -1.8), color=GREEN)
        c2 = cuboid(1.4, 1.4, 1.0, base=(-3.6, -1.8), color=GREEN)
        with self.say("Each cube: a cubed is sixty-four, so the edge is four centimetres. Join them: the cuboid is eight by four by four."):
            self.play(FadeIn(c1), FadeIn(c2), run_time=0.6)
        calc(self, ["a³ = 64  →  a = 4 cm", "Cuboid: l = 8, b = 4, h = 4",
                    "TSA = 2(lb + bh + hl) = 2(32 + 16 + 32)", "= 2 × 80 = 160 cm²"],
             [None, None, "Surface area: two, bracket thirty-two plus sixteen plus thirty-two.", "Two times eighty: one hundred sixty square centimetres."], x=-1.6, y=0.9, size=28)
        self.sfx("correct", -12)
        chk = tx("Check: 2 cubes = 2 × 96 = 192, minus the 2 hidden faces (2 × 16) = 160 ✓", 22, SKY, SEMIBOLD).move_to([0, -2.2, 0])
        with self.say("Check it another way. Two separate cubes have one ninety-two. Joining hides two faces of sixteen each. One ninety-two minus thirty-two: one sixty. Hidden faces disappear. That idea runs through the whole chapter."):
            self.play(FadeIn(chk), run_time=0.4)
        self.wait(0.6)
        self.clear_content(0.5)

        hd = tx("ACE model:  a cone with r = 7 cm, h = 24 cm.  Find l, CSA, TSA and volume.", 26, INK, BOLD).move_to([0, 2.6, 0])
        cn = cone(1.0, 2.6, base=(-5.0, -2.2))
        with self.say("Now one cone, done completely. An ACE model question: radius seven, height twenty-four. Find the slant height, the curved and total surface areas, and the volume."):
            self.play(FadeIn(hd), FadeIn(cn), run_time=0.6)
        calc(self, ["l = √(7² + 24²) = √(49 + 576) = √625 = 25 cm",
                    [ "CSA = πrl =", frac("22", "7", 26, INK), "× 7 × 25 = 550 cm²"],
                    ["TSA = CSA + πr² = 550 + 154 = 704 cm²"],
                    ["V =", frac("1", "3", 26, INK), "πr²h =", frac("1", "3", 26, INK), "×", frac("22", "7", 26, INK), "× 49 × 24"],
                    "= 22 × 7 × 8 = 1232 cm³"],
             ["Slant height first: root of forty-nine plus five seventy-six, root six twenty-five, twenty-five.",
              "Curved surface: twenty-two over seven, times seven, times twenty-five. Five fifty.",
              "Base circle: pi times forty-nine is one fifty-four. Total: seven oh four.",
              "Volume: one third pi r squared h, with h twenty-four, not the slant height.",
              "The three goes into twenty-four, the seven into forty-nine: twenty-two times seven times eight, twelve thirty-two cubic centimetres."],
             x=-3.4, y=1.7, size=28)
        self.sfx("correct", -12)
        self.close_part()


# =================================================================== P5 traps
class P5(AceScene):
    part = (5, "Five traps to avoid")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Five traps in single-solid questions", 34, INK, BOLD).move_to([0, 2.6, 0])
        traps = [("Units", "Area in cm², volume in cm³. 2020 Q8 had both in the options.", CORAL,
                  "One. Units. Area is square, volume is cubic. Twenty twenty put both in the options."),
                 ("Diameter", "If the diameter is given, halve it before using r.", AMBER,
                  "Two. If the question gives the diameter, halve it first."),
                 ("h vs l", "Cone volume uses h; cone CSA uses l.", SKY,
                  "Three. For a cone, the volume uses the height h, and the curved surface uses the slant height l."),
                 ("r² vs r", "If you solve for r², take the square root.", LAV,
                  "Four. When you work backwards, you often get r squared. Take the square root before you answer."),
                 ("Open or closed", "Open vessel: one base. Solid hemisphere: add the flat face.", TEAL,
                  "Five. Read open or closed. An open vessel has one base, and a solid hemisphere has a flat face as well.")]
        rows = VGroup()
        for a, b, c, _ in traps:
            ch = chip(a, c, 22)
            ch[0].stretch_to_fit_width(2.4)
            ch[1].move_to(ch[0])
            rows.add(VGroup(ch, tx(b, 26, INK, SEMIBOLD)).arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -0.2, 0])
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        with self.say("Before practice, the five traps students fall into most."):
            self.play(FadeIn(hd), run_time=0.4)
        for r, t in zip(rows, traps):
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
        qs = [("Model", "Find the surface area of a sphere of radius 3.5 cm.", "4πr²"),
              ("Model", "Find the volume of a solid hemisphere of radius 7 cm.", "(2/3)πr³"),
              ("Model", "A cylinder has CSA 88 cm² and height 7 cm. Find r and its volume.", "2πrh = 88"),
              ("Model", "A cone has r = 5 cm and h = 12 cm. Find its TSA.", "find l first"),
              ("Model", "A cube has TSA 216 cm². Find its volume.", "6a² = 216")]
        practice_board(self, "ACE model questions in board style", qs,
                       "Five for you. Pause, use twenty-two over seven, and write the units. Answers next.", hold=14)
        self.clear_content(0.5)
        answer_rows(self, [("1", "4 × 22/7 × 3.5 × 3.5 = 154 cm²"), ("2", "2/3 × 22/7 × 343 = 718.67 cm³"),
                           ("3", "r = 2 cm;  V = 22/7 × 4 × 7 = 88 cm³"), ("4", "l = 13;  TSA = πr(l + r) = 22/7 × 5 × 18 = 282.86 cm²"),
                           ("5", "a = 6 cm;  V = 216 cm³")],
                    "Answers. One fifty-four square centimetres. Seven eighteen point six seven cubic centimetres. Radius two, volume eighty-eight. Slant height thirteen and total surface area two eighty-two point eight six. And a cube of edge six, volume two sixteen.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Base area", "cylinder V = base area × h (2017, 2020)", SKY),
                   ("Backwards", "from SA or V, solve for r² then r (2021, 2022)", CORAL),
                   ("22/7", "cancel a 7 before multiplying", AMBER),
                   ("Joining", "hidden faces disappear from the surface area", GREEN),
                   ("Cone", "l by Pythagoras; V uses h, CSA uses l", LAV)],
                  ["Quick recap.", "A cylinder's volume is base area times height.", "Working backwards: solve for r squared, then r.",
                   "With twenty-two over seven, cancel a seven first.", "When solids join, the hidden faces disappear.", "And for a cone, volume uses h, curved surface uses l."],
                  "NEXT VIDEO", "Ch 12 · Video 3:  Surface Area of Combined Solids", "Tops, toys, rockets and bird-baths",
                  "Next time: we join solids together and find the surface area, using the textbook's tops, toys, rockets and bird-baths. See you there!")
