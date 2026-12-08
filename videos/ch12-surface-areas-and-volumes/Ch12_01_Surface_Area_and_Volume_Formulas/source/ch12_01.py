import sys
sys.path.insert(0, "/tmp/ace/c12")
from p12 import *
from p12 import _QB, _ell


def F(*parts, size=28):
    """formula row from str / Mobject parts"""
    return eq_row(list(parts), size)


def third(size=28):
    return frac("1", "3", size - 4, INK)


def formula_card(title, color, rows, x=3.3, y=0.4, size=28):
    """rows: list of (label, mobject-or-str)."""
    rr = VGroup()
    for lab, m in rows:
        l = tx(lab, size - 4, color, BOLD)
        mm = m if isinstance(m, Mobject) else tx(m, size, INK, BOLD)
        rr.add(VGroup(l, mm))
    lw = max(r[0].width for r in rr)
    for r in rr:
        r[1].next_to(r[0], RIGHT, buff=0.35 + lw - r[0].width)
    rr.arrange(DOWN, buff=0.32, aligned_edge=LEFT)
    return fbox(list(rr), color, title=title).move_to([x, y, 0])


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 12  ·  VIDEO 1", "Know your solids:", "Surface Area and Volume Formulas",
                  "Welcome to ACE. Chapter twelve, Surface Areas and Volumes, has come in every one of the twelve board papers we checked. And the one-mark questions keep asking the same thing: the formulas. So let's learn them properly, with the reason behind each one.",
                  ["Why combined solids need the basic ones", "The cylinder: CSA, TSA, volume", "The cone and its slant height",
                   "Sphere and hemisphere", "Cube and cuboid", "Board formula questions, 2015 to 2026"],
                  [("First, why this chapter starts with the basic solids.", 1),
                   ("Then the cylinder, the cone, the sphere and the hemisphere, and the cube and cuboid.", 4),
                   ("And every formula question the board has asked.", 1)])


# =================================================================== P1 why
class P1(AceScene):
    part = (1, "Combined solids are made of basic ones")

    def construct(self):
        self.backdrop()
        self.open_part()
        # tanker: cylinder lying down drawn as rectangle + two half circles
        r = 0.75
        body = Rectangle(width=3.6, height=2 * r, stroke_color=SKY, stroke_width=3, fill_color=SKY, fill_opacity=0.18).move_to([-3.4, 0.9, 0])
        lcap = Arc(radius=r, start_angle=PI / 2, angle=PI, stroke_color=TEAL, stroke_width=3).move_arc_center_to(body.get_left())
        rcap = Arc(radius=r, start_angle=-PI / 2, angle=PI, stroke_color=TEAL, stroke_width=3).move_arc_center_to(body.get_right())
        lcf = lcap.copy().set_stroke(width=0).set_fill(TEAL, 0.25)
        rcf = rcap.copy().set_stroke(width=0).set_fill(TEAL, 0.25)
        tank = VGroup(lcf, rcf, body, lcap, rcap)
        tl = tx("Tanker: cylinder + 2 hemispheres", 24, INK, SEMIBOLD).next_to(tank, DOWN, buff=0.35)
        # test tube: cylinder + hemisphere bottom
        tt = VGroup(cylinder(0.45, 1.8, base=(3.2, 0.0), top=True), hemisphere(0.45, base=(3.2, 0.0), show_rim=False))
        ttl = tx("Test tube: cylinder + hemisphere", 24, INK, SEMIBOLD).move_to([3.2, -1.0, 0])
        with self.say("Look at an oil tanker on the road. Is it a cylinder? Not quite. It's a cylinder with a hemisphere at each end."):
            self.play(FadeIn(tank), run_time=0.8)
            self.play(FadeIn(tl), run_time=0.4)
        with self.say("A test tube in your science lab: a cylinder with a hemisphere at the bottom."):
            self.play(FadeIn(tt), run_time=0.8)
            self.play(FadeIn(ttl), run_time=0.4)
        msg = tx("To handle combined solids, first know each basic solid cold.", 28, AMBER, BOLD).move_to([0, -2.1, 0])
        with self.say("Your textbook's idea: break the new solid into pieces you already know. So before we combine anything, we need every basic formula at our fingertips. That's this video."):
            self.play(FadeIn(msg, shift=UP * 0.2), run_time=0.5)
        self.wait(0.5)
        self.clear_content(0.5)

        words = [("CSA", "Curved Surface Area: only the curved part", SKY),
                 ("TSA", "Total Surface Area: curved part + flat faces", TEAL),
                 ("Volume", "Space inside, in cubic units (cm³)", AMBER)]
        rows = VGroup(*[VGroup(chip(a, c, 24), tx(b, 28, INK, SEMIBOLD)).arrange(RIGHT, buff=0.4) for a, b, c in words]).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.5, 0])
        lines = ["Three words first. C S A, curved surface area, is only the curved part, like the label on a tin.",
                 "T S A, total surface area, is the curved part plus every flat face.",
                 "And volume is the space inside, measured in cubic units, like centimetres cubed."]
        for r, l in zip(rows, lines):
            with self.say(l):
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        u = tx("Area → cm²        Volume → cm³", 30, CORAL, BOLD).move_to([0, -1.7, 0])
        with self.say("Keep the units straight. Area is in square units, volume in cubic units. The board has used that as a trap in the options."):
            self.play(FadeIn(u), run_time=0.4)
        self.close_part()


# =================================================================== P2 cylinder
class P2(AceScene):
    part = (2, "The cylinder")

    def construct(self):
        self.backdrop()
        self.open_part()
        cyl = cylinder(1.1, 2.4, base=(-4.6, -1.6))
        rl = rline(cyl.top_c, 1.1, "r")
        hd = dim(cyl.bot_c + RIGHT * 1.45, cyl.top_c + RIGHT * 1.45, "h")
        with self.say("A cylinder has radius r and height h."):
            self.play(FadeIn(cyl), run_time=0.8)
            self.play(FadeIn(rl), FadeIn(hd), run_time=0.5)
        # unroll
        rect = Rectangle(width=3.2, height=2.4, stroke_color=SKY, stroke_width=3, fill_color=SKY, fill_opacity=0.18).move_to([-0.3, -0.4, 0])
        wl = tx("2πr  (round the circle)", 22, SKY, SEMIBOLD).next_to(rect, DOWN, buff=0.12)
        hl = tx("h", 24, MUTED, SEMIBOLD).next_to(rect, LEFT, buff=0.12)
        with self.say("Cut the curved side and unroll it. You get a rectangle. Its height is h, and its length is the distance round the circle: two pi r."):
            self.play(TransformFromCopy(cyl[0], rect), run_time=1.0)
            self.play(FadeIn(wl), FadeIn(hl), run_time=0.4)
        card_ = formula_card("Cylinder", SKY, [("CSA", F("2πrh")), ("TSA", F("2πrh + 2πr² = 2πr(r + h)")), ("Volume", F("πr²h"))], x=4.3, y=0.2)
        if card_.width > 5.4:
            card_.scale_to_fit_width(5.4).move_to([4.3, 0.2, 0])
        with self.say("So the curved surface area is length times height: two pi r h."):
            self.play(FadeIn(card_[0]), FadeIn(card_[1][0]), FadeIn(card_[1][1][0]), run_time=0.6)
        with self.say("Add the two circular ends, two pi r squared, and you get the total surface area: two pi r h plus two pi r squared, which factorises to two pi r, bracket r plus h."):
            self.play(FadeIn(card_[1][1][1]), run_time=0.5)
        with self.say("Volume is base area times height: pi r squared h."):
            self.play(FadeIn(card_[1][1][2]), run_time=0.5)
        self.wait(0.6)
        self.clear_content(0.5)

        g = q_card("SSLC 2015 Q14  =  2016 Q14  =  2018 Q14  ·  1 mark", ["Write the formula to find the total surface area of a right circular cylinder."], SKY, y=2.5, size=28)
        show_q(self, g, "This exact question came three times: twenty fifteen, twenty sixteen and twenty eighteen. Write the formula for the total surface area of a cylinder.", think=4)
        a = F("TSA = 2πr(r + h)", size=40).move_to([0, 0.6, 0])
        a[0].set_color(AMBER)
        with self.say("Two pi r, bracket r plus h. Square units."):
            self.play(FadeIn(a, scale=0.95), run_time=0.5)
            self.sfx("correct", -12)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2023  ·  Q3  ·  1 mark", "The total surface area of a right circular cylinder having radius 'r' and height 'h' is",
                 ["πr(r + h)", "2πrh", "2πr(r − h)", "2πr(r + h)"], CORAL, y=1.3)
        show_mcq(self, g, "Twenty twenty-three asked the same thing as a multiple choice. Which one?", think=4)
        with self.say("D, two pi r, bracket r plus h. B is only the curved part. And C has a minus sign: the flat ends add, they never subtract."):
            mark_option(self, g, 3, True)
        self.wait(0.6)
        self.clear_content(0.5)

        g = mcq2("SSLC 2021  ·  Q38  ·  1 mark", "The total surface area of a cylindrical vessel of base radius r cm and height h cm, opened at one end, is",
                 ["(πr² + 2πrh) cm²", "2πrh cm²", "(1/3)πr²h cm³", "(πr² + h) cm²"], LAV, y=1.2)
        show_mcq(self, g, "Twenty twenty-one, a twist. The vessel is open at one end. What's its total surface area?", think=6)
        cup = cylinder(0.7, 1.3, base=(4.6, -2.5), top=False)
        cup_top = _ell(cup.top_c, 0.7, LAV, dashed_back=False)
        with self.say("Open at one end means only one circle, the bottom. So it's the curved part, two pi r h, plus one pi r squared. Option A."):
            self.play(FadeIn(cup), FadeIn(cup_top), run_time=0.6)
            mark_option(self, g, 0, True)
        self.close_part()


# =================================================================== P3 cone
class P3(AceScene):
    part = (3, "The cone and its slant height")

    def construct(self):
        self.backdrop()
        self.open_part()
        cn = cone(1.2, 2.6, base=(-4.4, -1.6))
        hline = DashedLine(cn.bot_c, cn.apex, stroke_color=MUTED, stroke_width=2)
        rl = Line(cn.bot_c, cn.bot_c + RIGHT * 1.2, stroke_color=INK, stroke_width=2)
        labs = VGroup(tx("h", 24, MUTED, SEMIBOLD).next_to(hline, LEFT, buff=0.08),
                      tx("r", 24, INK, SEMIBOLD).next_to(rl, DOWN, buff=0.08),
                      tx("l", 26, AMBER, BOLD).move_to(cn.apex + (cn.bot_c + RIGHT * 1.2 - cn.apex) * 0.5 + RIGHT * 0.3))
        with self.say("A cone has a base radius r, a height h straight up the middle, and a slant height l along the side."):
            self.play(FadeIn(cn), run_time=0.7)
            self.play(Create(hline), Create(rl), FadeIn(labs), run_time=0.8)
        tri = Polygon(cn.bot_c, cn.apex, cn.bot_c + RIGHT * 1.2, stroke_color=AMBER, stroke_width=4)
        py = F("l² = r² + h²", size=34).move_to([-0.6, 1.6, 0])
        py[0].set_color(AMBER)
        with self.say("r, h and l make a right-angled triangle. So by Pythagoras, l squared equals r squared plus h squared. Many questions give h and expect you to find l first."):
            self.play(Create(tri), run_time=0.6)
            self.play(FadeIn(py), run_time=0.4)
        card_ = formula_card("Cone", AMBER, [("CSA", F("πrl")), ("TSA", F("πrl + πr² = πr(l + r)")), ("Volume", eq_row([third(28), "πr²h"], 28))], x=3.6, y=-0.3)
        with self.say("Curved surface area of a cone: pi r l."):
            self.play(FadeIn(card_[0]), FadeIn(card_[1][0]), FadeIn(card_[1][1][0]), run_time=0.6)
        with self.say("Add the base circle for the total: pi r l plus pi r squared, or pi r, bracket l plus r."):
            self.play(FadeIn(card_[1][1][1]), run_time=0.5)
        with self.say("And volume: one third pi r squared h. Exactly one third of a cylinder with the same base and height. Use the height h here, not the slant height."):
            self.play(FadeIn(card_[1][1][2]), run_time=0.5)
        self.wait(0.6)
        self.clear_content(0.5)

        qa = [("SSLC 2020 Q16", "TSA of a cone, radius r, slant height l", "πr(r + l)",
               "Twenty twenty, question sixteen: the total surface area of a cone. Pi r, bracket r plus l."),
              ("SSLC 2022 Q16", "Curved surface area of the cone in the figure", "πrl",
               "Twenty twenty-two, question sixteen: the curved surface area. Just pi r l."),
              ("SSLC 2021 Q37", "Volume of a cone (MCQ)", "(1/3)πr²h",
               "Twenty twenty-one, question thirty-seven: the volume of a cone. One third pi r squared h.")]
        hd = tx("Board: cone formulas", 32, INK, BOLD).move_to([0, 2.55, 0])
        rows = VGroup()
        for tag, q, a, _ in qa:
            rows.add(VGroup(chip(tag, AMBER, 18), tx(q, 24, INK, SEMIBOLD), tx(a, 30, AMBER, HEAVY)))
        for i, r in enumerate(rows):
            r[0].move_to([-6.2, 1.5 - 1.0 * i, 0], aligned_edge=LEFT)
            r[1].next_to(r[0], RIGHT, buff=0.3)
            r[2].move_to([6.6, r[0].get_y(), 0], aligned_edge=RIGHT)
        with self.say("Now the board's cone questions. Try each before it appears."):
            self.play(FadeIn(hd), run_time=0.4)
        for r, (_, _, _, n) in zip(rows, qa):
            self.play(FadeIn(r[0]), FadeIn(r[1]), run_time=0.4)
            self.wait(1.5)
            with self.say(n):
                self.play(FadeIn(r[2], shift=LEFT * 0.2), run_time=0.4)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("SSLC 2024  ·  Exam-1  ·  Q10  ·  1 mark", ["The radii of the base and the height of a cylinder and a cone are same. If the volume of the cylinder is 27 cubic units, then find the volume of the cone."], CORAL, y=2.5, size=27)
        show_q(self, g, "Twenty twenty-four. A cylinder and a cone have the same radius and height. The cylinder holds twenty-seven cubic units. What about the cone?", think=5)
        c1 = cylinder(0.8, 1.6, base=(-4.8, -2.0))
        c2 = cone(0.8, 1.6, base=(-2.6, -2.0))
        self.play(FadeIn(c1), FadeIn(c2), run_time=0.5)
        ans = calc(self, ["Cone = (1/3) × cylinder", "= (1/3) × 27 = 9 cubic units"],
                   ["Same base, same height, so the cone is exactly one third of the cylinder.", "One third of twenty-seven: nine cubic units."], x=-0.8, y=-0.2, size=30)
        self.sfx("correct", -12)
        self.close_part()


# =================================================================== P4 sphere, hemisphere
class P4(AceScene):
    part = (4, "Sphere and hemisphere")

    def construct(self):
        self.backdrop()
        self.open_part()
        sp = sphere(1.0, c=(-4.6, 1.3))
        rl = rline(sp.c, 1.0, "r")
        card_ = formula_card("Sphere", LAV, [("Surface area", F("4πr²")), ("Volume", eq_row([frac("4", "3", 24, INK), "πr³"], 28))], x=-1.4, y=1.5)
        with self.say("A sphere has only one measurement, its radius r. It has no flat face, so there's just one surface area: four pi r squared."):
            self.play(FadeIn(sp), FadeIn(rl), run_time=0.7)
            self.play(FadeIn(card_[0]), FadeIn(card_[1][0]), FadeIn(card_[1][1][0]), run_time=0.6)
        with self.say("Its volume is four thirds pi r cubed. r cubed, because volume is cubic."):
            self.play(FadeIn(card_[1][1][1]), run_time=0.5)
        hm = hemisphere(1.1, base=(-4.6, -0.8), down=True)
        card2 = formula_card("Hemisphere", TEAL, [("CSA", F("2πr²  (half of 4πr²)")), ("TSA", F("2πr² + πr² = 3πr²")), ("Volume", eq_row([frac("2", "3", 24, INK), "πr³"], 28))], x=3.4, y=-1.1)
        with self.say("Cut it in half: a hemisphere. Its curved surface is half of four pi r squared: two pi r squared."):
            self.play(FadeIn(hm), run_time=0.6)
            self.play(FadeIn(card2[0]), FadeIn(card2[1][0]), FadeIn(card2[1][1][0]), run_time=0.6)
        with self.say("But a solid hemisphere also has a flat circular face, pi r squared. So its total surface area is three pi r squared."):
            self.play(FadeIn(card2[1][1][1]), run_time=0.5)
        with self.say("And its volume is half of four thirds: two thirds pi r cubed."):
            self.play(FadeIn(card2[1][1][2]), run_time=0.5)
        self.wait(0.6)
        self.clear_content(0.5)

        g = mcq2("SSLC 2025  ·  Exam-1  ·  Q5  ·  1 mark", "The volume of a sphere of radius 'r' units is",
                 [eq_row([frac("2", "3", 22, INK), "πr³"], 26), eq_row([frac("4", "3", 22, INK), "πr³"], 26), eq_row([frac("1", "3", 22, INK), "πr³"], 26), eq_row([frac("3", "2", 22, INK), "πr³"], 26)], AMBER, y=1.3)
        show_mcq(self, g, "This one came in twenty twenty-five and again in twenty twenty-six. The volume of a sphere.", think=4)
        with self.say("Four thirds pi r cubed. In twenty twenty-five that was option B. In twenty twenty-six the options were shuffled and some had r squared, so read them carefully."):
            mark_option(self, g, 1, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2022  ·  Q8  ·  1 mark", "Surface area of a sphere of radius 'r' unit is", ["πr²", "2πr²", "3πr²", "4πr² sq. units"], SKY, y=1.4)
        show_mcq(self, g, "Twenty twenty-two: the surface area of a sphere.", think=4)
        with self.say("D, four pi r squared. Two pi r squared is a hemisphere's curved part, and three pi r squared its total. Don't mix them up."):
            mark_option(self, g, 3, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = mcq2("SSLC 2021  ·  Q40  ·  1 mark", "The total surface area of a solid hemisphere is 462 cm². If its curved surface area is 308 cm², then the area of the base of the hemisphere is",
                 ["308 cm²", "231 cm²", "154 cm²", "1078 cm²"], CORAL, y=1.3)
        show_mcq(self, g, "Twenty twenty-one. A solid hemisphere has a total surface area of four sixty-two and a curved area of three oh eight. Find the area of its base.", think=6)
        with self.say("Total is curved plus base. So base equals four sixty-two minus three oh eight: one fifty-four. Option C. No formula needed, just the meaning of total."):
            mark_option(self, g, 2, True)
            w = tx("Base = TSA − CSA = 462 − 308 = 154 cm²", 30, AMBER, BOLD).move_to([0, -1.6, 0])
            self.play(FadeIn(w), run_time=0.4)
        self.close_part()


# =================================================================== P5 cube, cuboid, sheet
class P5(AceScene):
    part = (5, "Cube and cuboid, and the full formula sheet")

    def construct(self):
        self.backdrop()
        self.open_part()
        cb = cuboid(2.4, 1.6, 1.4, base=(-4.4, -0.8), color=GREEN)
        labs = VGroup(tx("l", 24, INK, SEMIBOLD).next_to(cb[1], DOWN, buff=0.1), tx("h", 24, INK, SEMIBOLD).next_to(cb[1], LEFT, buff=0.1),
                      tx("b", 24, INK, SEMIBOLD).move_to(cb[2].get_right() + DOWN * 0.6 + RIGHT * 0.15))
        card_ = formula_card("Cuboid", GREEN, [("TSA", F("2(lb + bh + hl)")), ("Volume", F("lbh"))], x=2.2, y=1.0)
        with self.say("A cuboid has length, breadth and height. Six rectangular faces in three matching pairs, so the total surface area is two, bracket l b plus b h plus h l. Volume: l b h."):
            self.play(FadeIn(cb), FadeIn(labs), run_time=0.7)
            self.play(FadeIn(card_), run_time=0.6)
        card2 = formula_card("Cube (all edges a)", GREEN, [("TSA", F("6a²")), ("Volume", F("a³"))], x=2.2, y=-1.5)
        with self.say("A cube is a cuboid with every edge equal to a. Six square faces: six a squared. Volume: a cubed."):
            self.play(FadeIn(card2), run_time=0.6)
        self.wait(0.5)
        self.clear_content(0.5)
        g = q_card("SSLC 2025 Q10  =  SSLC 2026 Q13  ·  1 mark", ["Write the formula to find the total surface area of a cube of edge 'a' units."], GREEN, y=2.5, size=28)
        show_q(self, g, "And yes, the board asked it: twenty twenty-five, and again in twenty twenty-six. The total surface area of a cube.", think=3)
        a = F("TSA = 6a² sq. units", size=40).move_to([0, 0.6, 0])
        with self.say("Six a squared."):
            self.play(FadeIn(a, scale=0.95), run_time=0.4)
            self.sfx("correct", -12)
        self.wait(0.5)
        self.clear_content(0.5)

        hd = tx("The formula sheet", 34, INK, BOLD).move_to([0, 2.7, 0])
        heads = ["Solid", "CSA", "TSA", "Volume"]
        rows = [["Cuboid", "—", "2(lb + bh + hl)", "lbh"], ["Cube", "—", "6a²", "a³"], ["Cylinder", "2πrh", "2πr(r + h)", "πr²h"],
                ["Cone", "πrl", "πr(l + r)", "(1/3)πr²h"], ["Sphere", "4πr²", "4πr²", "(4/3)πr³"], ["Hemisphere", "2πr²", "3πr²", "(2/3)πr³"]]
        T = ftable(heads, rows, cw=[2.3, 1.8, 3.0, 2.2], rh=0.54, size=26)
        T.move_to([0, -0.1, 0])
        with self.say("Here's the whole sheet in one place. Pause and copy it into your notebook. Notice the pattern: every surface area has r squared, or r times another length. Every volume has three lengths multiplied: r cubed, or r squared h."):
            self.play(FadeIn(hd), run_time=0.4)
            show_table(self, T, 1.2)
        tip = tx("Also: l² = r² + h² for the cone.   Use π = 22/7 unless told otherwise.", 24, AMBER, SEMIBOLD).move_to([0, -2.45, 0])
        with self.say("Plus the cone's slant height rule. And your textbook says: take pi as twenty-two by seven unless the question says otherwise."):
            self.play(FadeIn(tip), run_time=0.4)
        self.wait(3)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "Write the formula for the curved surface area of a cylinder.", "unroll it"),
              ("Model", "A cone has r = 6 cm and h = 8 cm. Find its slant height l.", "l² = r² + h²"),
              ("Model", "Write the total surface area of a solid hemisphere of radius r.", "curved + flat"),
              ("Model", "A cylinder and a cone have equal r and h. The cone holds 40 cm³. The cylinder?", "cone = (1/3) cylinder"),
              ("Model", "Volume of a cuboid 5 cm × 4 cm × 3 cm, and its TSA.", "lbh; 2(lb + bh + hl)")]
        practice_board(self, "ACE model questions", qs,
                       "Five quick ones to lock in the formulas. Pause and answer. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "CSA = 2πrh"), ("2", "l = √(36 + 64) = √100 = 10 cm"), ("3", "TSA = 3πr²"),
                           ("4", "Cylinder = 3 × 40 = 120 cm³"), ("5", "V = 60 cm³;  TSA = 2(20 + 12 + 15) = 94 cm²")],
                    "Answers. Two pi r h. Ten centimetres. Three pi r squared. One hundred twenty centimetres cubed. And sixty centimetres cubed, with a surface area of ninety-four square centimetres.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Cylinder", "CSA 2πrh · TSA 2πr(r + h) · V πr²h", SKY),
                   ("Cone", "l² = r² + h² · CSA πrl · TSA πr(l + r) · V (1/3)πr²h", AMBER),
                   ("Sphere", "4πr² · V (4/3)πr³", LAV),
                   ("Hemisphere", "CSA 2πr² · TSA 3πr² · V (2/3)πr³", TEAL),
                   ("Cube", "TSA 6a² · V a³  (cuboid: 2(lb + bh + hl), lbh)", GREEN)],
                  ["Quick recap.", "Cylinder: two pi r h, two pi r bracket r plus h, pi r squared h.",
                   "Cone: find l by Pythagoras; pi r l, pi r bracket l plus r, one third pi r squared h.",
                   "Sphere: four pi r squared, four thirds pi r cubed.", "Hemisphere: two pi r squared curved, three pi r squared total, two thirds pi r cubed.",
                   "Cube: six a squared and a cubed."],
                  "NEXT VIDEO", "Ch 12 · Video 2:  Single-Solid Board Questions", "Using the formulas with numbers: 1, 2 and 3-markers",
                  "Next time: we put numbers into these formulas, with every single-solid question from the board papers. See you there!")
