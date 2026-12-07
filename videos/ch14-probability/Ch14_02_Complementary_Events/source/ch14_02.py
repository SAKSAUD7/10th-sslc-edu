import sys
sys.path.insert(0, "/tmp/ace/c14")
from p14 import *


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 14  ·  VIDEO 2", "The shortcut:", "Complementary Events",
                  "Welcome back to ACE. Sometimes it's much easier to count what does NOT happen. Today we learn the rule P of E plus P of not E equals one, and why the board loves it.",
                  ["E and “not E”: a picture", "P(Ē) = 1 − P(E)", "Textbook Examples 5 and 6",
                   "Board MCQs: 1 − P(E)", "Board 2-markers: ratio, mangoes, watches", "Defective items, and practice"],
                  [("First, a picture of an event and its opposite, and the rule that links them.", 2),
                   ("Then your textbook examples, and the board questions that use this rule, from one-markers to two-markers.", 3),
                   ("And finally, defective-item problems and practice.", 1)])


# =================================================================== P1 idea
class P1(AceScene):
    part = (1, "E and not E")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Throw a die:  E = “number greater than 4”", 34, INK, BOLD).move_to([0, 2.5, 0])
        dice = VGroup(*[die(i, 1.0) for i in range(1, 7)]).arrange(RIGHT, buff=0.3).move_to([0, 1.1, 0])
        with self.say("Remember example three? A die is thrown, and E is the event: a number greater than four."):
            self.play(FadeIn(hd), LaggedStart(*[FadeIn(d) for d in dice], lag_ratio=0.1), run_time=1.0)
        e_box = SurroundingRectangle(VGroup(dice[4], dice[5]), color=GREEN, buff=0.12, corner_radius=0.15, stroke_width=5)
        ne_box = SurroundingRectangle(VGroup(*dice[:4]), color=CORAL, buff=0.12, corner_radius=0.15, stroke_width=5)
        el = tx("E:  2/6", 30, GREEN, BOLD).next_to(e_box, DOWN, buff=0.25)
        nel = tx("not E:  4/6", 30, CORAL, BOLD).next_to(ne_box, DOWN, buff=0.25)
        with self.say("E happens for five and six: probability two sixths."):
            self.play(Create(e_box), FadeIn(el), run_time=0.6)
        with self.say("Everything else, one to four, is the event 'not E'. Probability four sixths. Together they cover every outcome, with no overlap."):
            self.play(Create(ne_box), FadeIn(nel), run_time=0.6)
        bar = VGroup(Rectangle(width=4.0, height=0.6, stroke_width=0, fill_color=GREEN, fill_opacity=0.85),
                     Rectangle(width=8.0, height=0.6, stroke_width=0, fill_color=CORAL, fill_opacity=0.85)).arrange(RIGHT, buff=0).move_to([0, -1.1, 0])
        bl = VGroup(tx("2/6", 24, BG, BOLD).move_to(bar[0]), tx("4/6", 24, BG, BOLD).move_to(bar[1]))
        tot = tx("2/6 + 4/6 = 1", 36, AMBER, BOLD).move_to([0, -2.0, 0])
        with self.say("Put them side by side, and they fill the whole bar. Two sixths plus four sixths is one whole."):
            self.play(GrowFromEdge(bar[0], LEFT), FadeIn(bl[0]), run_time=0.5)
            self.play(GrowFromEdge(bar[1], LEFT), FadeIn(bl[1]), run_time=0.6)
            self.play(FadeIn(tot, scale=0.9), run_time=0.5)
            self.sfx("chime", -12)
        self.clear_content(0.5)

        fb = formula_box("P(E) + P(Ē) = 1", TEAL, 56, "COMPLEMENTARY EVENTS").move_to([0, 1.2, 0])
        f2 = tx("P(Ē) = 1 − P(E)", 48, AMBER, HEAVY).move_to([0, -0.4, 0])
        note = tx("Ē  (read “E bar”) means “not E”: the complement of E", 26, MUTED).move_to([0, -1.6, 0])
        with self.say("This is true for every event. P of E plus P of E bar equals one. E bar means 'not E'. We call E and E bar complementary events."):
            self.play(FadeIn(fb, scale=0.9), run_time=0.7)
            self.play(FadeIn(note), run_time=0.4)
        with self.say("Rearranged, it gives the shortcut: P of not E equals one minus P of E."):
            self.play(FadeIn(f2, shift=UP * 0.2), run_time=0.6)
            self.sfx("chime", -12)
        self.close_part()


# =================================================================== P2 textbook
class P2(AceScene):
    part = (2, "Textbook Examples 5 and 6")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 5", ["Two players, Sangeeta and Reshma, play a tennis match. It is known that the probability of Sangeeta winning the match is 0.62. What is the probability of Reshma winning the match?"], AMBER, y=2.45, size=27)
        show_q(self, g, "Example five. Sangeeta and Reshma play a tennis match. The probability that Sangeeta wins is zero point six two. What is the probability that Reshma wins?", think=4)
        lines = ["S = Sangeeta wins,  R = Reshma wins", "R = “not S”  (one of them must win)", "P(R) = 1 − P(S) = 1 − 0.62", "P(R) = 0.38"]
        narr = ["Let S be Sangeeta wins, and R be Reshma wins.", "In a match one of them must win. So Reshma winning is exactly 'Sangeeta does not win'. They're complementary.",
                "So P of R is one minus zero point six two.", "Zero point three eight."]
        solve_block(self, lines, narr, x=-5.6, y=0.95, size=31)
        bar = VGroup(Rectangle(width=7.44, height=0.5, stroke_width=0, fill_color=SKY, fill_opacity=0.85),
                     Rectangle(width=4.56, height=0.5, stroke_width=0, fill_color=AMBER, fill_opacity=0.85)).arrange(RIGHT, buff=0).move_to([0, -2.2, 0])
        bl = VGroup(tx("Sangeeta 0.62", 20, BG, BOLD).move_to(bar[0]), tx("Reshma 0.38", 20, BG, BOLD).move_to(bar[1]))
        self.play(GrowFromEdge(bar, LEFT), FadeIn(bl), run_time=0.8)
        self.wait(0.8)
        self.clear_content(0.5)

        g = q_card("Textbook  Example 6", ["Savita and Hamida are friends. What is the probability that both will have (i) different birthdays? (ii) the same birthday? (ignoring a leap year)."], LAV, y=2.45, size=27)
        show_q(self, g, "Example six. Savita and Hamida are friends. What is the probability that they have different birthdays? And the same birthday? Ignore leap years.")
        cal = VGroup(*[Square(0.22, stroke_color=DIM, stroke_width=1, fill_color=PANEL2, fill_opacity=1) for _ in range(365)]).arrange_in_grid(13, 29, buff=0.03)
        cal.scale_to_fit_width(4.4).move_to([4.2, -1.0, 0])
        s_day = cal[100]
        with self.say("Savita's birthday can be any day. Say it's this one. Hamida's birthday can be any of the three hundred sixty-five days, all equally likely."):
            self.play(FadeIn(cal), run_time=0.8)
            self.play(s_day.animate.set_fill(AMBER, 1), run_time=0.4)
        lines = ["Possible days for Hamida: 365", "(i) different day: 365 − 1 = 364 favourable", "P(different) = 364/365", "(ii) P(same) = 1 − 364/365 = 1/365"]
        narr = ["Three hundred sixty-five possible outcomes for Hamida.",
                "For a different birthday, every day except Savita's works: three hundred sixty-four.",
                "So the probability of different birthdays is three sixty-four by three sixty-five.",
                "And 'same birthday' is the complement. One minus three sixty-four by three sixty-five, which is one by three sixty-five."]
        sb = steps_col(lines, x=-6.3, y=0.35, size=26, hl={2, 3})
        for i, (l, n) in enumerate(zip(sb, narr)):
            with self.say(n):
                self.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
                if i == 1:
                    self.play(*[c.animate.set_fill(GREEN, 0.7) for k, c in enumerate(cal) if k != 100], run_time=0.8)
        self.clear_content(0.5)

        g1 = mcq_card("Textbook  Exercise 14.1  ·  Q5", ["If P(E) = 0.05, what is the probability of ‘not E’?"], ["0.5", "0.95", "1.05", "0.05"], SKY, y=1.4)
        show_mcq(self, g1, "Quick ones. Exercise fourteen point one, question five. If P of E is zero point zero five, what is P of not E?", think=3)
        with self.say("One minus zero point zero five: zero point nine five."):
            mark_option(self, g1, 1, True)
        n = tx("Ex 14.1 Q7:  P(not same birthday) = 0.992  →  P(same) = 1 − 0.992 = 0.008", 26, AMBER, SEMIBOLD).move_to([0, -1.4, 0])
        with self.say("And question seven: if the probability of two students not having the same birthday is zero point nine nine two, then the probability they share a birthday is zero point zero zero eight."):
            self.play(FadeIn(n), run_time=0.5)
        self.close_part()


# =================================================================== P3 board MCQ
class P3(AceScene):
    part = (3, "Board MCQs: 1 − P(E)")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("The board's favourite one-marker", 38, INK, BOLD).move_to([0, 2.55, 0])
        rows = VGroup()
        data = [("2016 Q3", "P(winning) = 0.3  →  P(losing)?", "0.7"), ("2019 Q8", "P(A) = 0.05  →  P(Ā)?", "0.95"),
                ("2023 Q2", "P(E) = 0.75  →  P(Ē)?", "0.25")]
        for y_, q_, a_ in data:
            rows.add(VGroup(chip(y_, PANEL2, 22, AMBER), tx(q_, 32, INK, SEMIBOLD), tx(a_, 36, GREEN, BOLD)))
        for i, r in enumerate(rows):
            r[0].move_to([-5.0, 0, 0]); r[1].move_to([0, 0, 0]).align_to([-3.8, 0, 0], LEFT); r[2].move_to([4.9, 0, 0])
            r.shift(UP * (1.2 - i * 1.1))
        with self.say("This one-mark question has come three times in the papers we checked. Twenty sixteen: the probability of winning a game is zero point three. What is the probability of losing? Twenty nineteen and twenty twenty-three asked the same thing with different numbers. Pause and answer all three."):
            self.play(FadeIn(hd), run_time=0.4)
            for r in rows:
                self.play(FadeIn(r[0]), FadeIn(r[1], shift=RIGHT * 0.2), run_time=0.5)
        self.pause_timer(6, pos=(5.6, -1.9, 0), label="Solve")
        with self.say("One minus each one. Zero point seven, zero point nine five, and zero point two five."):
            for r in rows:
                self.play(FadeIn(r[2], scale=0.7), run_time=0.4)
                self.sfx("correct", -16)
        trap = tx("Trap options like 1.05 or 1.3 are more than 1: impossible for a probability!", 26, CORAL, SEMIBOLD).move_to([0, -2.1, 0])
        with self.say("Watch the trap options. The 2019 paper offered one point zero five, and 2016 offered one point three. Both are bigger than one, so they can never be probabilities."):
            self.play(FadeIn(trap), run_time=0.5)
        self.close_part()


# =================================================================== P4 2-markers
class P4(AceScene):
    part = (4, "Board 2-markers")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2017  ·  Q19  ·  2 marks", ["If A is an event in a random experiment such that P(A) : P(Ā) = 5 : 11, then find P(A) and P(Ā)."], AMBER, y=2.4, size=29)
        show_q(self, g, "Twenty seventeen, question nineteen. P of A to P of A bar is in the ratio five to eleven. Find both.", think=6)
        bar = VGroup(*[Rectangle(width=0.6, height=0.55, stroke_color=BG, stroke_width=2, fill_color=GREEN if i < 5 else CORAL, fill_opacity=0.85) for i in range(16)]).arrange(RIGHT, buff=0).move_to([0, 0.45, 0])
        with self.say("Picture the ratio as sixteen equal parts: five parts for A, eleven parts for A bar. Together they make one whole."):
            self.play(LaggedStart(*[FadeIn(b) for b in bar], lag_ratio=0.05), run_time=1.2)
        lines = ["P(A) = 5k,  P(Ā) = 11k", "5k + 11k = 1   →   16k = 1   →   k = 1/16", "P(A) = 5/16,   P(Ā) = 11/16"]
        narr = ["Let P of A be five k and P of A bar be eleven k.", "They add up to one, so sixteen k is one, and k is one sixteenth.", "So P of A is five sixteenths, and P of A bar is eleven sixteenths."]
        solve_block(self, lines, narr, x=-5.0, y=-0.25, size=31)
        self.clear_content(0.5)

        g = q_card("SSLC 2024  ·  Exam-1  ·  Q23  ·  2 marks", ["A basket contains 36 mangoes. 1/4th of them are rotten and others are good. If one mango is drawn at random from the basket, then find the probability of getting a good mango."], LAV, y=2.4, size=27)
        show_q(self, g, "Twenty twenty-four, question twenty-three. A basket has thirty-six mangoes. One quarter are rotten. One is drawn at random. Find the probability of a good mango.", think=6)
        mangoes = VGroup(*[Circle(radius=0.17, stroke_width=0, fill_color=("#8B6B2B" if i < 9 else AMBER), fill_opacity=1) for i in range(36)]).arrange_in_grid(4, 9, buff=0.1).move_to([3.6, -0.6, 0])
        self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in mangoes], lag_ratio=0.02), run_time=1.0)
        lines = ["Rotten = 1/4 × 36 = 9", "Good = 36 − 9 = 27", "P(good) = 27/36 = 3/4"]
        narr = ["Rotten mangoes: one quarter of thirty-six, which is nine.", "Good mangoes: thirty-six minus nine, twenty-seven.", "So P of good is twenty-seven by thirty-six, three quarters."]
        solve_block(self, lines, narr, x=-6.0, y=0.6, size=31)
        alt = tx("Faster: P(good) = 1 − P(rotten) = 1 − 1/4 = 3/4", 26, SKY, SEMIBOLD).move_to([0, -2.2, 0])
        with self.say("Or, faster, with the complement: one minus one quarter, three quarters."):
            self.play(FadeIn(alt), run_time=0.5)
        self.clear_content(0.5)

        g = q_card("SSLC 2016  ·  Q17  ·  2 marks", ["There are 500 wrist watches in a box. Out of these 50 wrist watches are found defective. One watch is drawn randomly from the box. Find the probability that wrist watch chosen is a defective watch."], SKY, y=2.4, size=27)
        show_q(self, g, "Twenty sixteen, question seventeen. Five hundred watches, fifty defective. Find the probability that a watch drawn at random is defective.", think=4)
        lines = ["All possible outcomes = 500", "Favourable (defective) = 50", "P(defective) = 50/500 = 1/10"]
        narr = ["Five hundred possible outcomes.", "Fifty favourable.", "Fifty by five hundred, one tenth. And so the probability of a good watch would be nine tenths."]
        solve_block(self, lines, narr, x=-5.0, y=0.9, size=32)
        self.close_part()


# =================================================================== P5 defective items
class P5(AceScene):
    part = (5, "Defective items")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 14.1  ·  Q17", ["(i) A lot of 20 bulbs contain 4 defective ones. One bulb is drawn at random. What is the probability that this bulb is defective? (ii) Suppose the bulb drawn in (i) is not defective and is not replaced. Now one bulb is drawn at random from the rest. What is the probability that this bulb is not defective?"], AMBER, y=2.35, size=24)
        show_q(self, g, "Exercise fourteen point one, question seventeen. Twenty bulbs, four defective. Part one: the probability that a bulb drawn is defective. Part two: the first bulb was good and is not put back. What is the probability that the next bulb is also good? Watch this one carefully.", think=6)
        bulbs = VGroup(*[Circle(radius=0.2, stroke_width=0, fill_color=(CORAL if i < 4 else AMBER), fill_opacity=1) for i in range(20)]).arrange_in_grid(2, 10, buff=0.15).scale(0.85).move_to([3.6, -1.0, 0])
        self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in bulbs], lag_ratio=0.03), run_time=0.8)
        with self.say("Part one: four defective out of twenty. Four by twenty, one fifth."):
            l1 = steps_col(["(i)  P(defective) = 4/20 = 1/5"], x=-6.2, y=0.0, size=29, hl={0})
            self.play(FadeIn(l1), run_time=0.5)
        with self.say("Part two: one good bulb is taken out and not replaced. Now there are nineteen bulbs left, and still four defective, so fifteen good."):
            self.play(FadeOut(bulbs[19], shift=UP * 0.5), run_time=0.6)
            l2 = steps_col(["(ii)  left: 19 bulbs,  4 defective,  15 good"], x=-6.2, y=-0.7, size=29)
            self.play(FadeIn(l2), run_time=0.5)
        with self.say("So the probability that the next bulb is not defective is fifteen by nineteen. The total changed from twenty to nineteen. Always update the total when an item is not replaced!"):
            l3 = steps_col(["P(not defective) = 15/19"], x=-6.2, y=-1.4, size=31, hl={0})
            self.play(FadeIn(l3), run_time=0.5)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        g = q_card("Textbook  Exercise 14.1  ·  Q21", ["A lot consists of 144 ball pens of which 20 are defective and the others are good. Nuri will buy a pen if it is good, but will not buy if it is defective. The shopkeeper draws one pen at random and gives it to her. What is the probability that (i) she will buy it? (ii) she will not buy it?"], LAV, y=2.35, size=24)
        show_q(self, g, "Question twenty-one. A hundred forty-four pens, twenty defective. Nuri buys only a good pen. What is the probability that she will buy it, and that she won't?", think=6)
        lines = ["Good pens = 144 − 20 = 124", "(i)  P(buy) = 124/144 = 31/36", "(ii)  P(not buy) = 1 − 31/36 = 5/36"]
        narr = ["Good pens: a hundred forty-four minus twenty, a hundred twenty-four.", "She buys if it's good: a hundred twenty-four by a hundred forty-four, which simplifies to thirty-one by thirty-six.",
                "Not buying is the complement: one minus thirty-one by thirty-six, five by thirty-six. Check: twenty by a hundred forty-four is also five by thirty-six."]
        solve_block(self, lines, narr, x=-5.6, y=0.5, size=31)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 14.1 Q8", "3 red and 5 black balls. P(red)?  P(not red)?", "total 8"),
              ("Ex 14.1 Q9", "5 red, 8 white, 4 green marbles. P(red)? P(white)? P(not green)?", "total 17"),
              ("Ex 14.1 Q10", "100 coins of 50p, 50 of ₹1, 20 of ₹2, 10 of ₹5. P(50p)? P(not ₹5)?", "total 180"),
              ("Ex 14.1 Q11", "A tank has 5 male and 8 female fish. P(male fish)?", "total 13"),
              ("Ex 14.1 Q16", "12 defective pens mixed with 132 good ones. P(good)?", "total 144"),
              ("Model", "If P(E) = 2/7, find P(Ē).", "1 − P(E)")]
        practice_board(self, "textbook exercise 14.1", qs,
                       "Six practice questions. Some are quickest with the complement rule. Pause and solve. Answers next.", hold=10)
        self.clear_content(0.5)
        answer_rows(self, [("Q8", "3/8,   5/8"), ("Q9", "5/17,   8/17,   13/17"), ("Q10", "100/180 = 5/9,   170/180 = 17/18"),
                           ("Q11", "5/13"), ("Q16", "132/144 = 11/12"), ("Model", "1 − 2/7 = 5/7")],
                    "Answers. Three eighths and five eighths. Five, eight and thirteen seventeenths. Five ninths and seventeen eighteenths. Five thirteenths. Eleven twelfths. And five sevenths.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Rule", "P(E) + P(Ē) = 1", TEAL),
                   ("Shortcut", "P(Ē) = 1 − P(E);  use it when “not” is easier to count", SKY),
                   ("Ratio", "P(A) : P(Ā) = p : q   →   P(A) = p/(p + q)", LAV),
                   ("Traps", "answers above 1 or below 0 are never probabilities", CORAL),
                   ("No replacement", "update the total (20 bulbs → 19)", AMBER)],
                  ["Quick recap.", "P of E plus P of not E is always one.", "So P of not E is one minus P of E. Use it whenever 'not' is easier.",
                   "For a ratio, split one whole into the ratio's parts.", "Reject any option above one or below zero.",
                   "And if an item is not replaced, update the total."],
                  "NEXT VIDEO", "Ch 14 · Video 3:  Balls, Cards and Number Cards", "Bags of balls, a deck of 52 cards, numbered cards",
                  "Next time: bags of balls, a full deck of cards, and numbered cards. See you there!")
