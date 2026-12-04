import sys
sys.path.insert(0, "/tmp/ace")
from ace import *


def solve_block(scene, lines, narr, x=-6.2, y=0.4, size=32, hl_last=True):
    g = steps_col(lines, x=x, y=y, size=size, hl={len(lines) - 1} if hl_last else set())
    for l, n in zip(g, narr):
        if n:
            with scene.say(n):
                scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
        else:
            scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
            scene.wait(0.4)
    return g


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 5  ·  VIDEO 3", "Adding an AP fast:", "Sum of the First n Terms",
                  "Welcome back to ACE. We can now find any term of an AP. Today we learn to add up the terms of an AP, quickly, without adding them one by one.",
                  ["A 10-year-old's clever trick", "The formula, seen with bars", "Which formula to use, and when",
                   "Textbook examples", "The most repeated board question, solved", "Mistakes and practice"],
                  [("First, a famous story, and the clever trick behind it. Then we see the formula with a picture, so it makes sense.", 2),
                   ("Next, which of the two formulas to use, and when, with your textbook examples.", 2),
                   ("Then the sum question that came in eight of the twelve board papers we checked. And finally, mistakes to avoid, and practice.", 2)])


# =================================================================== P1 Gauss
class P1(AceScene):
    part = (1, "A 10-year-old's trick")

    def construct(self):
        self.backdrop()
        self.open_part()
        src = chip("Textbook §5.4", PANEL2, 18, INK).move_to([0, 2.7, 0])
        q = VGroup(tx("Shakila puts ₹100 in her daughter's money box on her 1st birthday,", 27, INK, SEMIBOLD),
                   tx("₹150 on the 2nd, ₹200 on the 3rd, and so on.", 27, INK, SEMIBOLD),
                   tx("How much is in the box by her 21st birthday?", 30, AMBER, BOLD)).arrange(DOWN, buff=0.18).move_to([0, 1.5, 0])
        coins = VGroup(*[Circle(radius=0.22, stroke_color="#B8860B", stroke_width=3, fill_color=AMBER, fill_opacity=1) for _ in range(12)])
        coins.arrange(RIGHT, buff=0.12).move_to([0, -0.6, 0])
        box = RoundedRectangle(corner_radius=0.2, width=2.2, height=1.4, stroke_color=LAV, stroke_width=4, fill_color=PANEL, fill_opacity=1).move_to([0, -1.8, 0])
        slot = Line([-0.5, -1.1, 0], [0.5, -1.1, 0], stroke_width=8, color=BG)
        with self.say("Your textbook starts with this. Shakila puts one hundred rupees in her daughter's money box on her first birthday, one hundred fifty on the second, two hundred on the third, and so on. How much money will be in the box by her twenty-first birthday?"):
            self.play(FadeIn(src), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.2) for l in q], lag_ratio=0.6), run_time=3.0)
            self.play(FadeIn(box), FadeIn(slot), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in coins], lag_ratio=0.1), run_time=1.5)
            self.play(LaggedStart(*[c.animate.move_to(slot.get_center()).set_opacity(0) for c in coins], lag_ratio=0.08), run_time=2.0)
        with self.say("We could add twenty-one numbers one by one. But there's a much smarter way, discovered by a ten-year-old boy named Gauss."):
            pass
        self.clear_content(0.5)

        # Gauss
        hd = tx("Find  1 + 2 + 3 + … + 99 + 100", 40, INK, BOLD).move_to([0, 2.6, 0])
        gauss = chip("Gauss, age 10", LAV, 24).next_to(hd, DOWN, buff=0.2)
        with self.say("Gauss's teacher asked the class to add all the numbers from one to one hundred. Gauss answered in seconds: five thousand and fifty. How?"):
            self.play(FadeIn(hd, shift=DOWN * 0.2), FadeIn(gauss), run_time=0.8)
        top_vals = ["1", "2", "3", "4", "…", "97", "98", "99", "100"]
        bot_vals = ["100", "99", "98", "97", "…", "4", "3", "2", "1"]

        def rowt(vals, y, col):
            g = VGroup(*[tile(v, col, w=1.05, h=0.75, size=28) if v != "…" else tx("…", 36, MUTED, BOLD) for v in vals]).arrange(RIGHT, buff=0.22)
            lab = tx("S =", 30, col, BOLD).next_to(g, LEFT, buff=0.3)
            return VGroup(lab, g).move_to([0, y, 0])

        R1 = rowt(top_vals, 0.85, TEAL)
        R2 = rowt(bot_vals, -0.35, LAV)
        with self.say("He wrote the sum forwards: one, plus two, plus three, all the way to one hundred."):
            self.play(FadeIn(R1[0]), LaggedStart(*[FadeIn(t, shift=RIGHT * 0.2) for t in R1[1]], lag_ratio=0.1), run_time=1.6)
        with self.say("Then he wrote the same sum backwards underneath: one hundred, plus ninety-nine, plus ninety-eight, down to one."):
            self.play(FadeIn(R2[0]), LaggedStart(*[FadeIn(t, shift=LEFT * 0.2) for t in R2[1]], lag_ratio=0.1), run_time=1.6)
        sums = VGroup()
        for i, v in enumerate(top_vals):
            if v == "…":
                sums.add(tx("…", 32, MUTED, BOLD).move_to([R1[1][i].get_x(), -1.45, 0]))
            else:
                sums.add(tile("101", AMBER, w=1.05, h=0.75, size=26).move_to([R1[1][i].get_x(), -1.45, 0]))
        with self.say("Now add each pair going down. One plus one hundred is one hundred and one. Two plus ninety-nine, one hundred and one. Three plus ninety-eight, one hundred and one. Every pair gives one hundred and one!"):
            for i in [0, 1, 2, 3, 5, 6, 7, 8]:
                self.play(Indicate(R1[1][i], color=AMBER, scale_factor=1.1), Indicate(R2[1][i], color=AMBER, scale_factor=1.1),
                          FadeIn(sums[i], shift=DOWN * 0.2), run_time=0.5)
            self.play(FadeIn(sums[4]), run_time=0.2)
        res = VGroup(tx("2S = 100 × 101 = 10100", 38, INK, BOLD), tx("S = 10100 ÷ 2 = 5050", 42, AMBER, BOLD)).arrange(RIGHT, buff=0.8).move_to([0, -2.45, 0])
        with self.say("There are one hundred pairs. So two S equals one hundred times one hundred and one, which is ten thousand one hundred. We added the sum twice, so divide by two. S equals five thousand and fifty!"):
            self.play(FadeIn(res[0], shift=UP * 0.2), run_time=0.6)
            self.wait(2.5)
            self.play(FadeIn(res[1], shift=UP * 0.2), run_time=0.6)
            self.sfx("chime", -10)
            self.play(Circumscribe(res[1], color=AMBER), run_time=1.0)
        with self.say("The idea: write the sum twice, once backwards, so every pair adds to the same number. Let's use this same trick for any AP."):
            pass
        self.close_part()


# =================================================================== P2 formula with bars
class P2(AceScene):
    part = (2, "The formula, seen with bars")

    def construct(self):
        self.backdrop()
        self.open_part()
        vals = [2, 5, 8, 11, 14]
        U = 0.28
        W = 1.0
        x0 = -4.8
        base_y = -2.3
        bars = VGroup()
        for i, v in enumerate(vals):
            b = Rectangle(width=W, height=v * U, stroke_color=BG, stroke_width=2, fill_color=TEAL, fill_opacity=0.95)
            b.move_to([x0 + i * W, base_y + v * U / 2, 0])
            t = tx(str(v), 24, BG, BOLD).move_to(b.get_bottom() + UP * 0.25)
            bars.add(VGroup(b, t))
        hd = tx("S = 2 + 5 + 8 + 11 + 14", 38, INK, BOLD).move_to([2.6, 2.55, 0])
        with self.say("Take a small AP: two, five, eight, eleven, fourteen. Here {a|ay} is two, the last term l is fourteen, and there are five terms. Let's draw each term as a bar."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.25), run_time=2.2)
        copy_ = VGroup()
        for i, v in enumerate(vals[::-1]):
            b = Rectangle(width=W, height=v * U, stroke_color=BG, stroke_width=2, fill_color=AMBER, fill_opacity=0.95)
            b.move_to([x0 + i * W, base_y + vals[i] * U + v * U / 2, 0])
            t = tx(str(v), 24, BG, BOLD).move_to(b.get_top() + DOWN * 0.25)
            copy_.add(VGroup(b, t))
        start = copy_.copy().rotate(PI).move_to([4.0, -0.4, 0])
        with self.say("Now make a copy, and turn it upside down. That's the same sum, written backwards: fourteen, eleven, eight, five, two."):
            self.play(FadeIn(start, shift=LEFT * 0.4), run_time=0.9)
            self.wait(0.6)
        with self.say("Slide it on top of the first staircase. Look! The two staircases fit together perfectly, into a rectangle."):
            self.play(Transform(start, copy_), run_time=1.6, rate_func=smooth)
            rect = Rectangle(width=W * 5, height=16 * U, stroke_color=INK, stroke_width=4).move_to([x0 + 2 * W, base_y + 8 * U, 0])
            self.play(Create(rect), run_time=0.8)
        w_lab = tx("n = 5 terms", 26, LAV, BOLD).next_to(rect, DOWN, buff=0.2)
        h_br = Brace(rect, RIGHT, color=AMBER)
        h_lab = tx("a + l = 2 + 14 = 16", 26, AMBER, BOLD).next_to(h_br, RIGHT, buff=0.15)
        with self.say("Every column has height two plus fourteen, which is sixteen: the first term plus the last term. And there are five columns, one for each term."):
            self.play(GrowFromCenter(h_br), FadeIn(h_lab), run_time=0.8)
            self.play(FadeIn(w_lab, shift=UP * 0.15), run_time=0.6)
        eq = VGroup(tx("2S = 5 × 16 = 80", 36, INK, BOLD), tx("S = 80 ÷ 2 = 40", 38, AMBER, BOLD)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.6, 0.9, 0])
        with self.say("The rectangle is two copies of our sum. Its total is five times sixteen, eighty. So one sum is half of that: forty. Check: two plus five plus eight plus eleven plus fourteen. Yes, forty!"):
            self.play(FadeIn(eq[0], shift=UP * 0.2), run_time=0.6)
            self.wait(1.2)
            self.play(FadeIn(eq[1], shift=UP * 0.2), run_time=0.6)
            self.sfx("correct", -12)
        self.clear_content(0.6)

        F1 = formula_box("S  =  n/2 × (a + l)", AMBER, 54, "FORM 2: first + last")
        F1.move_to([0, 1.3, 0])
        with self.say("For any AP, the rectangle has n columns, each of height {a|ay} plus l. So S equals n by two, into, {a|ay} plus l. Here l is the last term."):
            self.play(FadeIn(F1[0]), FadeIn(F1[1]), Write(F1[2]), FadeIn(F1[3]), run_time=1.4)
        sub = tx("but  l = aₙ = a + (n − 1)d", 30, MUTED, SEMIBOLD).move_to([0, -0.15, 0])
        F2 = formula_box("S  =  n/2 × [ 2a + (n − 1)d ]", TEAL, 54, "FORM 1: a, d, n")
        F2.move_to([0, -1.65, 0])
        with self.say("And since the last term is {a|ay} plus n minus one d, we can replace l. {a|ay} plus {a|ay} plus n minus one d, is two {a|ay} plus n minus one d. So S equals n by two, into, two {a|ay} plus n minus one d."):
            self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.6)
            self.wait(2.0)
            self.sfx("chime", -10)
            self.play(FadeIn(F2[0]), FadeIn(F2[1]), Write(F2[2]), FadeIn(F2[3]), run_time=1.6)
        with self.say("These are the two formulas in your textbook, section five point four. Both give the same answer. You just choose based on what the question tells you."):
            ch = chip("Textbook §5.4", PANEL2, 18, INK).move_to([0, 2.7, 0])
            self.play(FadeIn(ch), run_time=0.4)
        self.close_part()


# =================================================================== P3 which formula + textbook examples
class P3(AceScene):
    part = (3, "Which formula, and when")

    def construct(self):
        self.backdrop()
        self.open_part()
        c1 = card(6.0, 2.6, TEAL).move_to([-3.2, 0.9, 0])
        c2 = card(6.0, 2.6, AMBER).move_to([3.2, 0.9, 0])
        t1 = VGroup(tx("You know  a,  d  and  n", 28, TEAL, BOLD), tx("S = n/2 [2a + (n − 1)d]", 32, INK, BOLD)).arrange(DOWN, buff=0.35).move_to(c1)
        t2 = VGroup(tx("You know  a,  l  and  n", 28, AMBER, BOLD), tx("S = n/2 (a + l)", 34, INK, BOLD), tx("(d not needed)", 22, MUTED)).arrange(DOWN, buff=0.25).move_to(c2)
        with self.say("So how do you choose? If you know {a|ay}, d and n, use the first form: n by two, into two {a|ay} plus n minus one d."):
            self.play(FadeIn(c1), FadeIn(t1, shift=UP * 0.2), run_time=0.8)
        with self.say("If you know the first term and the last term, use the second form: n by two into {a|ay} plus l. Your textbook says this is useful when the common difference is not given."):
            self.play(FadeIn(c2), FadeIn(t2, shift=UP * 0.2), run_time=0.8)
        bq = q_card("SSLC 2026 · Q10 · 1 mark", ["If the first term of an AP is 'a' and the last term is 'aₙ', write the formula to find the sum of the first 'n' terms."], LAV, y=-1.25, size=28)
        ans = tx("Sₙ = n/2 (a + aₙ)", 34, GREEN, BOLD).next_to(bq, DOWN, buff=0.2)
        with self.say("And yes, this was a one-mark board question in twenty twenty-six: given the first term {a|ay} and the last term {a|ay} n, write the sum formula. The answer: S n equals n by two, into {a|ay} plus {a|ay} n."):
            self.play(FadeIn(bq, shift=UP * 0.2), run_time=0.7)
            self.wait(2.5)
            self.play(FadeIn(ans, shift=UP * 0.2), run_time=0.5)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        # Example 11
        g = q_card("Textbook  Example 11", ["Find the sum of the first 22 terms of the AP : 8, 3, –2, . . ."], AMBER, y=2.4, size=30)
        show_q(self, g, "Textbook example eleven. Find the sum of the first twenty-two terms of the AP: eight, three, minus two.", think=4)
        lines = ["a = 8,   d = 3 − 8 = −5,   n = 22", "S = n/2 [2a + (n − 1)d]", "S = 22/2 [2(8) + (22 − 1)(−5)]", "   = 11 [16 + 21 × (−5)]  =  11 [16 − 105]", "   = 11 × (−89)", "S = −979"]
        narr = ["We know {a|ay}, d and n. {a|ay} is eight, d is three minus eight, minus five, and n is twenty-two.",
                "So we use the first form.", "Substitute: twenty-two by two, into two times eight, plus twenty-one times minus five.",
                "That's eleven, into sixteen minus one hundred five.", "Sixteen minus one hundred five is minus eighty-nine. Eleven times minus eighty-nine.",
                "The sum is minus nine hundred seventy-nine. Yes, a sum can be negative, when d is negative!"]
        solve_block(self, lines, narr, x=-5.8, y=1.25, size=31)
        self.clear_content(0.5)

        # Example 14
        g = q_card("Textbook  Example 14", ["Find the sum of:  (i) the first 1000 positive integers   (ii) the first n positive integers"], SKY, y=2.4, size=28)
        show_q(self, g, "Example fourteen. Find the sum of the first one thousand positive integers, and the sum of the first n positive integers.")
        lines = ["(i)  1 + 2 + … + 1000:   a = 1,  l = 1000,  n = 1000", "S = 1000/2 × (1 + 1000) = 500 × 1001 = 500500",
                 "(ii)  1 + 2 + … + n:   a = 1,  l = n", "S = n(n + 1)/2"]
        narr = ["Part one. The first term is one, the last term is one thousand, and there are one thousand terms. We know the last term, so use the second form.",
                "One thousand by two, into one plus one thousand. Five hundred times one thousand and one. Five lakh, five hundred.",
                "Part two. First term one, last term n.", "So S equals n by two into one plus n. That's n into n plus one, by two. A very useful result!"]
        solve_block(self, lines, narr, x=-6.0, y=1.25, size=29)
        with self.say("This came in the twenty twenty-two board paper: find the sum of the first twenty positive integers. Twenty into twenty-one, by two: two hundred and ten."):
            n = self.note("SSLC 2022 Q19 (OR) · 2 marks:  1 + 2 + … + 20 = 20 × 21 / 2 = 210", GREEN, -2.35, 24)
            self.play(FadeIn(n, shift=UP * 0.2), run_time=0.5)
        self.clear_content(0.5)

        # Shakila answer
        g = q_card("Back to Shakila", ["₹100, ₹150, ₹200, …  for 21 birthdays. Total?"], LAV, y=2.4, size=30)
        show_q(self, g, "And now, Shakila's money box. One hundred, one fifty, two hundred, for twenty-one birthdays.")
        lines = ["a = 100,   d = 50,   n = 21", "S = 21/2 [2(100) + 20 × 50]", "   = 21/2 [200 + 1000] = 21/2 × 1200", "S = 21 × 600 = ₹12600"]
        narr = ["{a|ay} is one hundred, d is fifty, n is twenty-one.", "S equals twenty-one by two, into two hundred plus twenty times fifty.",
                "That's twenty-one by two, times one thousand two hundred.", "Twenty-one times six hundred. Twelve thousand six hundred rupees. No long addition needed!"]
        solve_block(self, lines, narr, x=-5.8, y=1.3, size=32)
        self.sfx("chime", -12)
        self.close_part()


# =================================================================== P4 board corner
class P4(AceScene):
    part = (4, "Board exam corner")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("The most repeated AP question", 38, INK, BOLD).move_to([0, 2.55, 0])
        sub = tx("“Find the sum of the first 20 terms … using formula”  (2 marks)", 28, AMBER, SEMIBOLD).move_to([0, 1.85, 0])
        years = [("2015", False), ("2016", True), ("2017", False), ("2018", "10"), ("2019", True), ("2020", "10"),
                 ("2021", False), ("2022", True), ("2023", False), ("2024", True), ("2025", True), ("2026", True)]
        line = Line([-6.0, 0.4, 0], [6.0, 0.4, 0], color=DIM, stroke_width=3)
        dots = VGroup()
        for i, (y, on) in enumerate(years):
            x = -6.0 + i * (12 / 11)
            col = AMBER if on is True else (SKY if on == "10" else DIM)
            d = Dot([x, 0.4, 0], radius=0.16 if on else 0.08, color=col)
            lab = tx(y, 18, INK if on else DIM, SEMIBOLD).next_to(d, DOWN, buff=0.18)
            g = VGroup(d, lab)
            if on == "10":
                g.add(tx("10 terms", 14, SKY).next_to(lab, DOWN, buff=0.06))
            dots.add(g)
        leg = VGroup(VGroup(Dot(radius=0.12, color=AMBER), tx("20 terms: 6 of 12 papers", 24, INK)).arrange(RIGHT, buff=0.2),
                     VGroup(Dot(radius=0.12, color=SKY), tx("10 terms: 2 more papers", 24, INK)).arrange(RIGHT, buff=0.2)).arrange(RIGHT, buff=1.0).move_to([0, -1.3, 0])
        note = tx("12 board papers checked, one per year (2015–2026). Past evidence, not a prediction.", 20, MUTED).move_to([0, -2.1, 0])
        with self.say("Here's why this video matters so much. In the twelve board papers we checked, one per year from twenty fifteen to twenty twenty-six, a two-mark question 'find the sum of the first twenty terms, using formula' came six times. Two more papers asked the same thing for ten terms. That's eight out of twelve!"):
            self.play(FadeIn(hd, shift=DOWN * 0.2), FadeIn(sub), run_time=0.8)
            self.play(Create(line), run_time=0.6)
            for d in dots:
                self.play(FadeIn(d, scale=0.5), run_time=0.22)
            self.play(FadeIn(leg), FadeIn(note), run_time=0.6)
        self.clear_content(0.5)

        # 2026 Q19
        g = q_card("SSLC 2026  ·  Q19  ·  2 marks", ["Find the sum of the first 20 terms of the arithmetic progression 5, 8, 11, . . . using formula."], AMBER, y=2.4, size=28)
        show_q(self, g, "Let's start with the latest: twenty twenty-six, question nineteen. Find the sum of the first twenty terms of the AP five, eight, eleven, using formula.", think=5)
        lines = ["a = 5,   d = 8 − 5 = 3,   n = 20", "Sₙ = n/2 [2a + (n − 1)d]", "S₂₀ = 20/2 [2(5) + (20 − 1) × 3]", "     = 10 [10 + 57]  =  10 × 67", "S₂₀ = 670"]
        narr = ["Write the given values: {a|ay} equals five, d equals three, n equals twenty.", "We know {a|ay}, d and n, so write form one.",
                "Substitute. Twenty by two, into two times five, plus nineteen times three.", "That's ten, into ten plus fifty-seven, which is ten times sixty-seven.",
                "The sum is six hundred seventy."]
        sb = solve_block(self, lines, narr, x=-5.6, y=1.15, size=32)
        marks = VGroup(chip("½", PANEL2, 18, AMBER).next_to(sb[1], RIGHT, buff=0.5), chip("1", PANEL2, 18, AMBER).next_to(sb[2], RIGHT, buff=0.5),
                       chip("½", PANEL2, 18, AMBER).next_to(sb[4], RIGHT, buff=0.5))
        with self.say("Formula, substitution, answer. Write all three lines, every time."):
            self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in marks], lag_ratio=0.4), run_time=1.2)
            mk = tx("(typical step marking; the official key may differ)", 18, MUTED).move_to([2.8, -2.55, 0])
            self.play(FadeIn(mk), run_time=0.3)
        self.clear_content(0.5)

        # 2025 Q21
        g = q_card("SSLC 2025  ·  Exam-1  ·  Q21  ·  2 marks", ["Find the sum of first 20 terms of the arithmetic progression 5, 9, 13, . . . using formula."], LAV, y=2.4, size=28)
        show_q(self, g, "Twenty twenty-five, exam one, question twenty-one. Sum of the first twenty terms of five, nine, thirteen. Pause and try it.", think=8)
        lines = ["a = 5,   d = 4,   n = 20", "S₂₀ = 20/2 [2(5) + 19 × 4]", "     = 10 [10 + 76]  =  10 × 86", "S₂₀ = 860"]
        narr = ["{a|ay} is five, d is four, n is twenty.", "Twenty by two into ten plus nineteen times four.", "Ten into eighty-six.", "Eight hundred sixty. Did you get it?"]
        solve_block(self, lines, narr, x=-5.6, y=1.15, size=32)
        self.sfx("correct", -12)
        self.clear_content(0.5)

        # 2024 Q19
        g = q_card("SSLC 2024  ·  Exam-1  ·  Q19  ·  2 marks", ["Find the sum of first 20 terms of the Arithmetic progression 1, 5, 9, . . . using formula."], SKY, y=2.4, size=28)
        show_q(self, g, "Twenty twenty-four, question nineteen. One, five, nine. Your turn again.", think=8)
        lines = ["a = 1,   d = 4,   n = 20", "S₂₀ = 10 [2(1) + 19 × 4]  =  10 [2 + 76]", "S₂₀ = 780"]
        narr = ["{a|ay} is one, d is four, n is twenty.", "Ten into two plus seventy-six.", "Seven hundred eighty."]
        solve_block(self, lines, narr, x=-5.6, y=1.15, size=32)
        self.sfx("correct", -12)
        self.clear_content(0.5)

        # rapid fire table
        hd = tx("Rapid fire: same question, other years", 34, INK, BOLD).move_to([0, 2.6, 0])
        rows_d = [("2022 Q19", "10, 15, 20, …   20 terms", "10[20 + 95]", "1150"), ("2019 Q15", "2 + 7 + 12 + …   20 terms", "10[4 + 95]", "990"),
                  ("2016 Q30", "4 + 7 + 10 + …   20 terms", "10[8 + 57]", "650"), ("2018 Q16", "3 + 7 + 11 + …   10 terms", "5[6 + 36]", "210"),
                  ("2020 Q18", "5 + 8 + 11 + …   10 terms", "5[10 + 27]", "185")]
        rows = VGroup()
        for y_, q_, w_, a_ in rows_d:
            r = VGroup(chip(y_, PANEL2, 20, AMBER), tx(q_, 26, INK, SEMIBOLD), tx(w_, 26, MUTED, SEMIBOLD), tx("= " + a_, 30, GREEN, BOLD))
            rows.add(r)
        for r in rows:
            r[0].move_to([-5.2, 0, 0]); r[1].move_to([-1.6, 0, 0]); r[2].move_to([2.6, 0, 0]); r[3].move_to([4.9, 0, 0])
        for i, r in enumerate(rows):
            r.shift(UP * (1.5 - i * 0.85))
        with self.say("The same question came in other years too. Here they are. For each one, pause, solve, then check the answer."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
            for r in rows:
                self.play(FadeIn(r[0]), FadeIn(r[1]), run_time=0.4)
        self.pause_timer(8, pos=(5.9, -2.6, 0), label="Solve")
        with self.say("Here are the working and the answers: eleven fifty, nine ninety, six fifty, two ten, and one eighty-five."):
            for r in rows:
                self.play(FadeIn(r[2], shift=LEFT * 0.2), FadeIn(r[3], shift=LEFT * 0.2), run_time=0.5)
                self.wait(0.5)
        self.close_part()


# =================================================================== P5 mistakes
class P5(AceScene):
    part = (5, "Common mistakes")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Avoid these", 38, INK, BOLD).move_to([0, 2.55, 0])
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
        items = [
            ("Forgetting the  n/2", "20 [10 + 57] = 1340", "20/2 [10 + 57] = 670",
             "Mistake one: forgetting to divide by two. Remember, the rectangle was two copies of the sum."),
            ("Using n instead of (n − 1)", "10 [10 + 20 × 3] = 700", "10 [10 + 19 × 3] = 670",
             "Mistake two: writing n times d, instead of n minus one, times d."),
            ("Using (a + l) when l is unknown", "S = 20/2 (5 + 20)", "l = a₂₀ = 5 + 19×3 = 62 first",
             "Mistake three: putting n in place of the last term. If you want to use {a|ay} plus l, find l first. Or just use form one."),
        ]
        rows = VGroup()
        for t, wrong, right, _ in items:
            name = tx(t, 28, AMBER, BOLD)
            w = VGroup(cross_mark(CORAL, 0.25), tx(wrong, 26, CORAL, SEMIBOLD)).arrange(RIGHT, buff=0.25)
            r = VGroup(tick_mark(GREEN, 0.32), tx(right, 26, GREEN, SEMIBOLD)).arrange(RIGHT, buff=0.25)
            wr = VGroup(w, r).arrange(RIGHT, buff=1.0)
            rows.add(VGroup(name, wr).arrange(DOWN, buff=0.15, aligned_edge=LEFT))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, -0.2, 0])
        for r, it in zip(rows, items):
            with self.say(it[3]):
                self.play(FadeIn(r[0], shift=RIGHT * 0.3), run_time=0.5)
                self.play(FadeIn(r[1][0]), run_time=0.5)
                self.sfx("wrong", -16)
                self.wait(1.0)
                self.play(FadeIn(r[1][1]), run_time=0.5)
                self.sfx("correct", -16)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [
            ("Ex 5.3 Q1(i)", "Sum of  2, 7, 12, …  to 10 terms", "a = 2, d = 5, n = 10"),
            ("Ex 5.3 Q1(ii)", "Sum of  −37, −33, −29, …  to 12 terms", "d = +4; the answer is negative"),
            ("Ex 5.3 Q2(ii)", "34 + 32 + 30 + … + 10", "Find n first: 10 = 34 + (n − 1)(−2)"),
            ("Ex 5.3 Q12", "Sum of the first 40 positive integers divisible by 6", "6, 12, 18, … ; a = 6, d = 6"),
            ("Ex 5.3 Q13", "Sum of the first 15 multiples of 8", "l = 8 × 15 = 120"),
            ("Model 2020-21 Q18", "Sum of the first 20 terms of  3, 8, 13, …", "10 [6 + 19 × 5]"),
        ]
        practice_board(self, "textbook exercise 5.3 and an official model paper", qs,
                       "Your turn. Six practice questions from exercise five point three and an official model paper, with hints. Pause, solve, and check the answers in the description.",
                       hold=7)
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Trick", "write the sum twice (once reversed): every pair = a + l", LAV),
                   ("Form 1", "S = n/2 [2a + (n − 1)d]   when you know a, d, n", TEAL),
                   ("Form 2", "S = n/2 (a + l)   when you know a, l, n", AMBER),
                   ("1 to n", "1 + 2 + … + n = n(n + 1)/2", SKY),
                   ("Exam", "“sum of first 10 or 20 terms”: 8 of 12 papers", CORAL)],
                  ["Let's recap.", "The trick: write the sum twice, once backwards. Every pair adds up to {a|ay} plus l.",
                   "Form one: S equals n by two, into two {a|ay} plus n minus one d. Use it when you know {a|ay}, d and n.",
                   "Form two: S equals n by two, into {a|ay} plus l. Use it when you know the first and last terms.",
                   "The sum of the first n positive integers is n into n plus one, by two.",
                   "And a 'sum of the first ten or twenty terms' question appeared in eight of the twelve board papers we checked. Practise it until it's automatic!"],
                  "NEXT VIDEO", "Ch 5 · Video 4:  Finding missing values",
                  "Which term is −81?  How many terms?  Is 301 a term?",
                  "Next time: finding missing values. Which term is a given number? How many terms are there? Is a number even in the AP? See you there!")
