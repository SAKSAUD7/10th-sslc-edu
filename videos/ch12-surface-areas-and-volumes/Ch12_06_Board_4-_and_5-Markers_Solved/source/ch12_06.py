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
        ace_intro(self, "CHAPTER 12  ·  VIDEO 6", "The big ones:", "Board 4- and 5-Markers Solved",
                  "Welcome to the last video of chapter twelve. Today, the biggest questions the board has set from this chapter, solved the way you'd write them in the exam.",
                  ["What past papers show", "Board 2019: the milk vessel", "Board 2026: the drilled block (TSA)",
                   "Board 2026: the drilled block (volume)", "Board 2026 (OR): water rising", "Practice with answers"],
                  [("First, what twelve years of papers show about this chapter.", 2),
                   ("Then twenty nineteen's milk vessel, and both choices of twenty twenty-six's five-marker.", 3),
                   ("And a final practice set.", 1)])


# =================================================================== P1 board map
class P1(AceScene):
    part = (1, "What past papers show")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Chapter 12 in 12 verified board papers (2015–2026)", 32, INK, BOLD).move_to([0, 2.7, 0])
        facts = [("12 of 12", "papers had at least one question from this chapter", TEAL,
                  "In the twelve main papers from twenty fifteen to twenty twenty-six that we checked, this chapter appeared every single year."),
                 ("6 of 12", "had a combined-solid question (2017, 2018, 2019, 2023, 2025, 2026)", AMBER,
                  "Six of the twelve had a combined-solid question, including two of the last three years."),
                 ("2026–27", "blueprint allocation: 2 × 1 mark and 1 × 5 marks", CORAL,
                  "The twenty twenty-six twenty-seven blueprint gives this chapter two one-mark questions and one five-mark question."),
                 ("Repeats", "2015 = 2016 = 2018 Q14;  2025 Q36 = textbook Ex 12.2 Q7", SKY,
                  "Questions repeat. The same one-marker came in twenty fifteen, sixteen and eighteen. And twenty twenty-five's four-marker is a textbook exercise, word for word.")]
        rows = VGroup()
        for a, b, c, _ in facts:
            ch = chip(a, c, 22)
            ch[0].stretch_to_fit_width(2.3)
            ch[1].move_to(ch[0])
            rows.add(VGroup(ch, tx(b, 25, INK, SEMIBOLD)).arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, 0.0, 0])
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        with self.say("Before the questions, a look at the record."):
            self.play(FadeIn(hd), run_time=0.4)
        for r, f in zip(rows, facts):
            with self.say(f[3]):
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
        w = tx("This is past evidence, not a prediction. Prepare the whole chapter.", 24, MUTED, SEMIBOLD).move_to([0, -2.2, 0])
        with self.say("That is what happened in the past. It is not a prediction, so prepare the whole chapter. But the textbook exercises clearly matter."):
            self.play(FadeIn(w), run_time=0.4)
        self.wait(0.8)
        self.close_part()


# =================================================================== P2 2019 milk vessel
class P2(AceScene):
    part = (2, "Board 2019: the milk vessel")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2019  ·  Q39  ·  4 marks", ["The bottom of a right cylindrical vessel made from metallic sheet is closed by a cone-shaped vessel. The radius of the cylinder and of the cone are each 7 cm. If the height of the cylinder is 20 cm and the height of the cone is 3 cm, calculate the cost of milk to fill this vessel completely at Rs. 20 per litre."], SKY, y=2.6, size=24)
        show_q(self, g, "Twenty nineteen, question thirty-nine, four marks. A cylinder, radius seven, height twenty. Its bottom is closed by a cone of height three, pushed up into the vessel. Find the cost of the milk to fill it, at twenty rupees a litre.", think=6)
        cy = cylinder(0.8, 2.3, base=(-5.0, -2.6), color=SKY, op=0.25)
        cn = cone(0.8, 0.45, base=cy.bot_c, color=AMBER, show_base=False, op=0.5)
        self.play(FadeIn(cy), FadeIn(cn), run_time=0.6)
        calc(self, ["Milk = cylinder − cone (the cone pokes into the vessel)",
                    "= πr²(20) − (1/3)πr²(3) = πr²(20 − 1)",
                    ["=", F("22", "7"), "× 49 × 19 = 154 × 19 = 2926 cm³"],
                    "= 2.926 litres   (1000 cm³ = 1 L)",
                    "Cost = 2.926 × 20 = Rs. 58.52"],
             ["The cone takes space inside the cylinder, so the milk is the cylinder minus the cone.",
              "One third of three is one, so it's pi r squared times nineteen.",
              "Pi r squared is one fifty-four. Times nineteen: two nine two six cubic centimetres.",
              "A thousand cubic centimetres is one litre: two point nine two six litres.",
              "Times twenty rupees: fifty-eight rupees fifty-two paise."],
             x=-3.4, y=0.55, size=25)
        self.sfx("correct", -12)
        note(self, "Typical step marking: volume set-up 1, volume 1, litres 1, cost 1. The official key may differ.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P3 2026 TSA
class P3(AceScene):
    part = (3, "Board 2026: the drilled block, surface area")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2026  ·  Q38  ·  5 marks", ["From a solid cuboidal metallic block of dimensions 15 cm × 10 cm × 8 cm, three cylindrical depressions each of diameter 4.2 cm and height 6 cm are drilled out. Find the total surface area and volume of the remaining metallic block."], CORAL, y=2.6, size=25)
        show_q(self, g, "The most recent paper. Twenty twenty-six, question thirty-eight, five marks. A metal block fifteen by ten by eight. Three cylindrical holes, diameter four point two, depth six, are drilled in from the top. Find the surface area and the volume left.", think=6)
        cb = cuboid(2.2, 1.0, 1.0, base=(-5.3, -2.4), color=CORAL)
        holes = VGroup(*[_ell(cb.top_c + RIGHT * dx, 0.22, INK, sw=2, fill=BG, op=0.9) for dx in (-0.65, 0, 0.65)])
        self.play(FadeIn(cb), FadeIn(holes), run_time=0.6)
        calc(self, ["Cuboid TSA = 2(150 + 80 + 120) = 700 cm²",
                    "Each hole: top circle out, floor circle in (cancel)",
                    ["Each wall: 2πrh = 2 ×", F("22", "7"), "× 2.1 × 6 = 79.2 cm²"],
                    "TSA = 700 + 3 × 79.2 = 937.6 cm²"],
             ["Start with the block: two times, bracket one fifty plus eighty plus one twenty. Seven hundred.",
              "Now each hole. It removes a circle from the top face. But the hole has a floor, a circle of the same size, so that cancels out.",
              "What's new is the hole's wall: two pi r h. Two times twenty-two over seven times two point one times six: seventy-nine point two.",
              "Three holes: seven hundred plus two thirty-seven point six. Nine thirty-seven point six square centimetres."],
             x=-3.0, y=0.75, size=27)
        self.sfx("correct", -12)
        note(self, "The holes are 6 cm deep in an 8 cm block: they don't go through, so each has a floor.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P4 2026 volume
class P4(AceScene):
    part = (4, "Board 2026: the drilled block, volume")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("SSLC 2026 Q38 (continued): volume of the remaining block", 30, INK, BOLD).move_to([0, 2.6, 0])
        cb = cuboid(2.2, 1.0, 1.0, base=(-5.3, -2.2), color=CORAL)
        self.play(FadeIn(hd), FadeIn(cb), run_time=0.5)
        calc(self, ["Cuboid = 15 × 10 × 8 = 1200 cm³",
                    ["One hole = πr²h =", F("22", "7"), "× 2.1 × 2.1 × 6 = 83.16 cm³"],
                    "Three holes = 249.48 cm³",
                    "Volume left = 1200 − 249.48 = 950.52 cm³"],
             ["The block: twelve hundred cubic centimetres.",
              "One hole: pi r squared h. Twenty-two over seven times four point four one times six: eighty-three point one six.",
              "Three holes: two forty-nine point four eight.",
              "Volume left: nine fifty point five two cubic centimetres."],
             x=-3.0, y=1.6, size=28)
        self.sfx("correct", -12)
        ans = VGroup(chip("FINAL ANSWER", GREEN, 22), tx("TSA = 937.6 cm²    ·    Volume = 950.52 cm³", 30, GREEN, BOLD)).arrange(RIGHT, buff=0.4)
        ans.move_to([0, -1.75, 0])
        with self.say("Write both answers clearly at the end, with units: nine thirty-seven point six square centimetres, and nine fifty point five two cubic centimetres."):
            self.play(FadeIn(ans), run_time=0.5)
        note(self, "Typical step marking: TSA set-up and value about 3, volume about 2. The official key may differ.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P5 2026 OR water rise
class P5(AceScene):
    part = (5, "Board 2026 (OR): water rising")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2026  ·  Q38 (OR)  ·  5 marks", ["A cylinder of height 24 cm and radius 10 cm has water up to 14.4 cm. A solid is a cone of slant height 10 cm and CSA 60π cm² on a hemisphere of the same radius. It is completely immersed. Find the rise in water level, and the water still needed to fill the cylinder to the brim. (π = 3.14)"], TEAL, y=2.65, size=23)
        show_q(self, g, "And its OR choice. A cylinder of radius ten and height twenty-four, with water up to fourteen point four. A cone on a hemisphere is dropped in. The cone's slant height is ten and its curved surface is sixty pi. Find the rise in the water, and how much more water fills it to the brim.", think=6)
        cy = cylinder(0.8, 2.3, base=(-5.3, -2.8), color=SKY, op=0.12)
        water = Rectangle(width=1.6, height=1.4, stroke_width=0, fill_color=SKY, fill_opacity=0.3).move_to(cy.bot_c + UP * 0.7)
        self.play(FadeIn(cy), FadeIn(water), run_time=0.5)
        calc(self, ["πrl = 60π  →  r × 10 = 60  →  r = 6;  cone h = √(100 − 36) = 8",
                    "V solid = (1/3)π(36)(8) + (2/3)π(216) = 96π + 144π = 240π",
                    "Rise: π(10²) × rise = 240π  →  rise = 2.4 cm",
                    "New level 16.8 cm;  gap = 24 − 16.8 = 7.2 cm",
                    "Water needed = π(100)(7.2) = 720π = 2260.8 cm³"],
             ["From the curved surface: r times ten is sixty, so r is six. Then the cone's height: root of a hundred minus thirty-six, eight.",
              "Volume of the solid: cone ninety-six pi plus hemisphere one forty-four pi. Two forty pi.",
              "The water that rises forms a cylinder of radius ten. Hundred pi times the rise equals two forty pi. The rise is two point four centimetres.",
              "Water is now at sixteen point eight. Seven point two centimetres to the brim.",
              "Hundred pi times seven point two: seven twenty pi, which with three point one four is twenty-two sixty point eight cubic centimetres."],
             x=-4.2, y=0.3, size=24)
        self.sfx("correct", -12)
        note(self, "Rise in level × base area of the container = volume of the solid immersed.")
        self.wait(1.0)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn: three board-style 5-markers")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "Cuboid 20 × 15 × 10 cm, 4 holes (d 2.8, depth 5 cm) drilled in its top. TSA and V left?", "like 2026: + 4 walls"),
              ("Model", "The 2017 toy (cone h 5 on hemisphere r 3.5 cm) sinks in a cylinder of r 7 cm. Rise?", "V toy = 154 cm³"),
              ("Model", "Cylinder (r 7, h 15 cm) with a cone (r 7, h 6 cm) pushed into its base. Milk at Rs. 30/L?", "like 2019: cylinder − cone")]
        practice_board(self, "ACE model questions in board style", qs,
                       "Three five-markers in the board's style. Give yourself fifteen minutes. Pause now. Answers next.", hold=14)
        self.clear_content(0.5)
        answer_rows(self, [("1", "TSA = 1300 + 4 × 44 = 1476 cm²;  V = 3000 − 4 × 30.8 = 2876.8 cm³"),
                           ("2", "154 ÷ (22/7 × 49) = 154 ÷ 154 = 1 cm"),
                           ("3", "154 × (15 − 2) = 2002 cm³ = 2.002 L  →  Rs. 60.06")],
                    "Answers. Fourteen seventy-six square centimetres and twenty-eight seventy-six point eight cubic centimetres. A rise of exactly one centimetre. And two point oh oh two litres, sixty rupees and six paise.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Chapter recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Formulas", "know all 5 solids cold (Video 1)", SKY),
                   ("Surface", "only what you can touch", TEAL),
                   ("Volume", "add joined parts, subtract hollows", LAV),
                   ("Water", "rise × base area = solid's volume", CORAL),
                   ("Answer", "units, litres and money at the end", AMBER)],
                  ["Chapter twelve, done. The recap.", "Know all five solids' formulas.", "For surface area, count only what you can touch.",
                   "For volume, add joined parts and subtract hollows.", "For water, the rise times the base area is the solid's volume.",
                   "And finish with units, litres or money, exactly as asked."],
                  "NEXT CHAPTER", "Ch 11 · Areas Related to Circles", "Sectors, segments and arcs",
                  "That's chapter twelve. Next, we step back to chapter eleven: areas related to circles. See you there!")
