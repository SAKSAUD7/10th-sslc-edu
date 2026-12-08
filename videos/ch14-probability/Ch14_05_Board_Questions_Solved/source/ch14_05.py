import sys
sys.path.insert(0, "/tmp/ace/c14")
from p14 import *
from p14 import _QB


def quick(scene, tag, q, color, line, ans_lines, ans_line, think=8, size=27):
    g = q_card(tag, [q], color, y=2.4, size=size)
    show_q(scene, g, line, think=think)
    y = min(0.7, g.get_bottom()[1] - 0.35)
    sb = steps_col(ans_lines, x=-6.0, y=y, size=28, hl={len(ans_lines) - 1})
    with scene.say(ans_line):
        scene.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in sb], lag_ratio=0.5), run_time=0.6 * len(sb) + 0.4)
        scene.sfx("correct", -14)
    scene.wait(1.0)
    scene.clear_content(0.4)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 14  ·  VIDEO 5", "Exam mode:", "Board Questions Solved",
                  "Welcome back to ACE. This is exam mode. We take every probability question from the twelve board papers we checked, put a timer on each one, and write the answer the way the examiner wants to see it.",
                  ["What the board has asked", "Lightning round: 1-markers", "How to write a full-marks answer",
                   "Speed round: 2-markers", "The six common mistakes", "Final practice set"],
                  [("First, a map of what the board has asked, and the new blueprint.", 1),
                   ("Then a lightning round of one-markers, and how to write a full-marks answer.", 2),
                   ("Then a speed round of two-markers, the common mistakes, and a final practice set.", 3)])


# =================================================================== P1 map
class P1(AceScene):
    part = (1, "What the board has asked")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Probability in 12 board papers (2015–2026)", 36, INK, BOLD).move_to([0, 2.6, 0])
        sub = tx("Evidence from past papers, not a prediction of the next one", 22, MUTED).move_to([0, 2.05, 0])
        with self.say("Here's what the twelve board papers we checked, from twenty fifteen to twenty twenty-six, asked on probability. This is past evidence, not a prediction."):
            self.play(FadeIn(hd), FadeIn(sub), run_time=0.6)
        rows = [("1 − P(E) one-markers", "2016, 2019, 2023", TEAL),
                ("Impossible / sure / coin (1 mark)", "2017, 2024, 2025, 2026", SKY),
                ("One die: squares, even or ×3", "2015, 2018", AMBER),
                ("Balls, items, mangoes", "2016, 2020, 2024", CORAL),
                ("Number cards", "2023, 2025", LAV),
                ("Two dice / die twice", "2019, 2026", GREEN),
                ("Ratio P(A) : P(Ā)", "2017", MUTED)]
        tbl = VGroup()
        for t, yrs, c in rows:
            tbl.add(VGroup(chip(t, c, 20), tx(yrs, 24, INK, SEMIBOLD)))
        for i, r in enumerate(tbl):
            r[0].move_to([0, 0, 0]).align_to([-5.6, 0, 0], LEFT)
            r[1].move_to([0, 0, 0]).align_to([1.6, 0, 0], LEFT)
            r.shift(UP * (1.35 - i * 0.55))
        with self.say("Seven kinds of question. The complement one-marker. Impossible, sure and coin one-markers. One die. Bags of balls and defective items. Number cards. Two dice. And one ratio question."):
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in tbl], lag_ratio=0.25), run_time=2.6)
        bp = tx("2026–27 blueprint (KSEAB):  1 one-mark  +  1 three-mark question  =  4 marks", 26, AMBER, BOLD).move_to([0, -2.6, 0])
        with self.say("The chapter appeared in ten of the twelve papers. And the twenty twenty-six to twenty-seven blueprint gives it one one-mark and one three-mark question: four marks. So practise both kinds."):
            self.play(FadeIn(bp, shift=UP * 0.2), run_time=0.6)
            self.sfx("chime", -14)
        self.close_part()


# =================================================================== P2 lightning 1-markers
class P2(AceScene):
    part = (2, "Lightning round: 1-markers")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Five seconds each. Ready?", 40, AMBER, BOLD).move_to([0, 0.3, 0])
        with self.say("Lightning round. Six one-mark questions from real papers. Five seconds each. Answer before the timer ends."):
            self.play(FadeIn(hd, scale=0.9), run_time=0.6)
        self.wait(0.5)
        self.play(FadeOut(hd), run_time=0.3)
        items = [("SSLC 2016  ·  Q3", ["If the probability of winning a game is 0.3, then what is the probability of losing it?"], ["0.1", "0.3", "0.7", "1.3"], 2, "Twenty sixteen.", "Zero point seven. One minus zero point three."),
                 ("SSLC 2019  ·  Q8", ["If P(A) = 0.05 then P(Ā) is"], ["0.59", "0.95", "1", "1.05"], 1, "Twenty nineteen.", "Zero point nine five."),
                 ("SSLC 2023  ·  Q2", ["For an event ‘E’, if P(E) = 0.75, then P(Ē) is"], ["2.5", "0.25", "0.025", "1.25"], 1, "Twenty twenty-three.", "Zero point two five."),
                 ("SSLC 2024  ·  Exam-1  ·  Q4", ["The probability of a sure event is"], ["1", "0", "−1", "1.5"], 0, "Twenty twenty-four.", "One. A sure event always happens."),
                 ("SSLC 2026  ·  Exam-1  ·  Q1", ["The probability of an impossible event is"], ["1", "0", "1.5", "−1"], 1, "Twenty twenty-six. The same idea was asked in twenty twenty-five, question twelve.", "Zero.")]
        for tag, ql, opts, k, line, ans in items:
            g = mcq_card(tag, ql, opts, SKY, y=1.0)
            show_mcq(self, g, line, think=5)
            with self.say(ans):
                mark_option(self, g, k, True)
            self.wait(0.4)
            self.clear_content(0.35)
        g = q_card("SSLC 2017  ·  Q12  ·  1 mark", ["A fair coin is tossed once. Find the probability that head occurs."], SKY, y=1.6, size=30)
        show_q(self, g, "And twenty seventeen, question twelve. A fair coin is tossed once. Probability of a head?", think=5)
        r = tx("P(head) = 1/2", 40, GREEN, BOLD).move_to([0, -0.6, 0])
        with self.say("One half."):
            self.play(FadeIn(r, scale=0.9), run_time=0.4)
            self.sfx("correct", -14)
        self.wait(0.6)
        self.clear_content(0.4)
        score = tx("How many did you get?  6 / 6 means your one-mark is safe.", 32, AMBER, BOLD).move_to([0, 0.2, 0])
        with self.say("Count your score. Six out of six means your one mark is safe. Notice the trap options: anything above one or below zero is never a probability."):
            self.play(FadeIn(score), run_time=0.5)
        self.close_part()


# =================================================================== P3 full-marks answer
class P3(AceScene):
    part = (3, "How to write a full-marks answer")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2025  ·  Exam-1  ·  Q31  ·  3 marks", ["A box contains 20 cards numbered from 1 to 20. One card is drawn randomly from the box. Find the probability of getting a card bearing (i) a perfect square number (ii) a number which is divisible by both 2 and 3."], AMBER, y=2.45, size=26)
        show_q(self, g, "Let's write a three-mark answer the way an examiner likes it. Twenty twenty-five, question thirty-one. Twenty cards numbered one to twenty. Probability of a perfect square, and of a number divisible by both two and three.", think=4)
        sheet = RoundedRectangle(corner_radius=0.15, width=8.6, height=3.2, stroke_color=MUTED, stroke_width=2, fill_color="#F8FAFC", fill_opacity=0.97).move_to([-1.75, -1.0, 0])
        ruled = VGroup(*[Line([sheet.get_left()[0] + 0.2, y, 0], [sheet.get_right()[0] - 0.2, y, 0], stroke_color="#CBD5E1", stroke_width=1) for y in np.arange(0.25, -2.5, -0.42)])
        self.play(FadeIn(sheet), FadeIn(ruled), run_time=0.5)
        ink = "#0F172A"
        lines = ["Total outcomes  n(S) = 20", "(i)  A: perfect square = {1, 4, 9, 16},  n(A) = 4",
                 "P(A) = n(A) / n(S) = 4/20 = 1/5", "(ii)  B: divisible by 2 and 3 = {6, 12, 18},  n(B) = 3", "P(B) = n(B) / n(S) = 3/20"]
        tips = ["Step 1: write the total.", "Step 2: name the event and LIST the favourable outcomes.", "Step 3: write the formula, then the fraction, then simplify.",
                "Same for part two: list them.", "And finish with the simplified answer."]
        col = VGroup(*[tx(l, 22, "#1D4ED8" if i in (2, 4) else ink, BOLD if i in (2, 4) else SEMIBOLD) for i, l in enumerate(lines)]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        col.move_to(sheet).align_to(sheet, LEFT).shift(RIGHT * 0.3)
        side = VGroup(chip("list outcomes", TEAL, 18), chip("formula first", SKY, 18), chip("simplify", AMBER, 18)).arrange(DOWN, buff=0.3).move_to([4.8, -0.9, 0])
        narr = ["Line one: the total number of outcomes, twenty.", "Then name the event, and list the favourable outcomes: one, four, nine, sixteen. Listing them earns marks even if you slip later.",
                "Write the formula, the fraction, and simplify: four by twenty, one fifth.", "Part two: divisible by both two and three. Six, twelve, eighteen. Three outcomes.", "Three by twenty. It can't be simplified, so that's the answer."]
        for i, (l, n) in enumerate(zip(col, narr)):
            with self.say(n):
                self.play(Write(l), run_time=0.9)
                if i < 3:
                    self.play(FadeIn(side[i], shift=LEFT * 0.2), run_time=0.3)
        self.play(FadeIn(self.note("Typical step marking: listing/total 1, part (i) 1, part (ii) 1. The official key may differ.", MUTED, y=-2.95, size=17)), run_time=0.4)
        self.wait(1.5)
        self.clear_content(0.5)

        g = q_card("SSLC 2020  ·  Q30  ·  3 marks", ["A bag contains 3 red balls, 5 white balls and 8 blue balls. One ball is taken out of the bag at random. Find the probability that the ball taken out is (a) a red ball, (b) not a white ball."], CORAL, y=2.45, size=26)
        show_q(self, g, "Your turn to write one. Twenty twenty, question thirty. Three red, five white, eight blue. Probability of red, and of not white. Write it in the same format. Pause the video if you need more time.", think=10)
        lines = ["n(S) = 3 + 5 + 8 = 16", "(a)  n(R) = 3,   P(R) = 3/16", "(b)  n(W) = 5,   P(W) = 5/16", "P(not white) = 1 − 5/16 = 11/16"]
        narr = ["Total sixteen.", "Red: three. Three sixteenths.", "White: five, so five sixteenths.", "Not white: one minus five sixteenths, eleven sixteenths."]
        solve_block(self, lines, narr, x=-5.0, y=0.8, size=29)
        self.close_part()


# =================================================================== P4 speed round 2-markers
class P4(AceScene):
    part = (4, "Speed round: 2-markers")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Eight seconds each to set it up", 38, AMBER, BOLD).move_to([0, 0.3, 0])
        with self.say("Speed round. Seven two-mark questions from real papers. For each one, take eight seconds to find the total and the favourable count."):
            self.play(FadeIn(hd), run_time=0.5)
        self.play(FadeOut(hd), run_time=0.3)
        quick(self, "SSLC 2015  ·  Q19", "An unbiased cubical die whose faces are numbered 1 to 6 is rolled once. Find the probability of getting a square number on the top face.", AMBER,
              "Twenty fifteen. A die is rolled. Probability of a square number?", ["total 6;  squares 1, 4  →  2", "P = 2/6 = 1/3"], "Squares one and four. Two by six, one third.")
        quick(self, "SSLC 2016  ·  Q17", "There are 500 wrist watches in a box. 50 are defective. One watch is drawn randomly. Find the probability that it is defective.", SKY,
              "Twenty sixteen. Five hundred watches, fifty defective. Probability of defective?", ["total 500;  defective 50", "P = 50/500 = 1/10"], "Fifty by five hundred, one tenth.")
        quick(self, "SSLC 2017  ·  Q19", "If A is an event in a random experiment such that P(A) : P(Ā) = 5 : 11, then find P(A) and P(Ā).", LAV,
              "Twenty seventeen. P of A to P of A bar is five to eleven. Find both.", ["5k + 11k = 1  →  k = 1/16", "P(A) = 5/16,   P(Ā) = 11/16"], "Five k plus eleven k is one. Five sixteenths and eleven sixteenths.")
        quick(self, "SSLC 2018  ·  Q20", "A dice numbered 1 to 6 on its faces is rolled once. Find the probability of getting either an even number or multiple of ‘3’ on its top face.", TEAL,
              "Twenty eighteen. Even or a multiple of three?", ["{2, 4, 6} ∪ {3, 6} = {2, 3, 4, 6}  →  4", "P = 4/6 = 2/3"], "Two, three, four, six. Count six once. Four by six, two thirds.")
        quick(self, "SSLC 2019  ·  Q29", "A cubical die numbered from 1 to 6 is rolled twice. Find the probability of getting the sum of numbers on its faces is 10.", CORAL,
              "Twenty nineteen. A die rolled twice. Sum ten?", ["total 36;  (4, 6), (5, 5), (6, 4)  →  3", "P = 3/36 = 1/12"], "Thirty-six outcomes, three favourable. One twelfth.")
        quick(self, "SSLC 2023  ·  Q22", "A box contains cards which are numbered from 9 to 19. If one card is drawn at random from the box, find the probability that it bears a prime number.", GREEN,
              "Twenty twenty-three. Cards nine to nineteen. A prime?", ["total 19 − 9 + 1 = 11;  primes 11, 13, 17, 19", "P = 4/11"], "Eleven cards, four primes. Four elevenths.")
        quick(self, "SSLC 2024  ·  Exam-1  ·  Q23", "A basket contains 36 mangoes. 1/4th of them are rotten and others are good. If one mango is drawn at random, find the probability of getting a good mango.", AMBER,
              "Twenty twenty-four. Thirty-six mangoes, a quarter rotten. A good mango?", ["rotten 9,  good 27", "P(good) = 27/36 = 3/4"], "Twenty-seven good out of thirty-six. Three quarters.")
        self.close_part()


# =================================================================== P5 mistakes + 2026 Q33
class P5(AceScene):
    part = (5, "The six common mistakes")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Six mistakes that cost marks", 38, CORAL, BOLD).move_to([0, 2.6, 0])
        ms = [("1", "Forgetting that 1 is a perfect square", "2015, 2025"),
              ("2", "Counting 9 to 19 as 10 numbers (it's 11)", "2023"),
              ("3", "Counting a shared outcome twice in “or”", "2018"),
              ("4", "Treating (1, 4) and (4, 1) as the same", "2019, 2026"),
              ("5", "Choosing an option above 1 or below 0", "2016, 2019, 2023"),
              ("6", "Not simplifying the final fraction", "every paper")]
        rows = VGroup()
        for n, t, y in ms:
            rows.add(VGroup(chip(n, CORAL, 22), tx(t, 26, INK, SEMIBOLD), tx(y, 20, MUTED)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, -0.15, 0])
        lines = ["Six mistakes that cost marks.", "One: forgetting that one is a perfect square.", "Two: counting nine to nineteen as ten numbers. It's eleven.",
                 "Three: counting a shared outcome twice when the question says 'or'.", "Four: treating one-four and four-one as the same outcome.",
                 "Five: picking an option above one or below zero.", "And six: leaving the fraction unsimplified."]
        with self.say(lines[0]):
            self.play(FadeIn(hd), run_time=0.4)
        for r, l in zip(rows, lines[1:]):
            with self.say(l):
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.4)
        self.clear_content(0.5)

        g = q_card("SSLC 2026  ·  Exam-1  ·  Q33  ·  3 marks", ["Two fair dice whose faces are numbered from 1 to 6 are rolled once. Find the probability a) that the sum of the numbers on the top faces is 6 b) of getting a square number on one of the faces only."], AMBER, y=2.45, size=26)
        show_q(self, g, "The last board question: twenty twenty-six, question thirty-three, the newest three-marker. Two dice. Sum six, and a square number on one face only. Write the full answer before the timer ends.", think=12)
        lines = ["n(S) = 6 × 6 = 36", "(a)  sum 6: (1,5), (2,4), (3,3), (4,2), (5,1)  →  5,   P = 5/36",
                 "(b)  squares on a die: 1, 4.  Exactly one face square:", "first square & second not: 2 × 4 = 8;  reverse: 8  →  16", "P = 16/36 = 4/9"]
        narr = ["Thirty-six outcomes.", "Sum six: five outcomes. Five by thirty-six.", "Squares on a die: one and four. We want exactly one face to be a square.",
                "First die square, second not: two times four, eight. And the other way round: eight more. Sixteen.", "Sixteen by thirty-six, four ninths. Did you get both?"]
        solve_block(self, lines, narr, x=-6.3, y=0.6, size=25)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Final practice set")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "Cards 1 to 50: P(multiple of 7)?  P(perfect square)?", "7, 14, …;  1, 4, 9, …"),
              ("Model", "Bag: 5 red, 7 green, 8 blue. P(not green)?  P(red)?", "total 20"),
              ("Model", "Two dice: P(sum less than 5)?  P(a doublet)?", "sums 2, 3, 4"),
              ("Model", "52 cards: P(red ace)?  P(neither a king nor a queen)?", "8 kings and queens"),
              ("Model", "P(A) : P(Ā) = 3 : 5.  Find P(A) and P(Ā).", "3k + 5k = 1"),
              ("Model", "Three coins: P(exactly two heads)?", "HHT, HTH, THH")]
        practice_board(self, "ACE model questions in board style", qs,
                       "Your final practice set: six ACE model questions in board style, mixing everything from this chapter. Pause and solve. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("1", "7/50,   7/50  (1, 4, 9, 16, 25, 36, 49)"), ("2", "13/20,   5/20 = 1/4"), ("3", "6/36 = 1/6,   6/36 = 1/6"),
                           ("4", "2/52 = 1/26,   44/52 = 11/13"), ("5", "3/8,   5/8"), ("6", "3/8")],
                    "Answers. Seven fiftieths, and seven fiftieths. Thirteen twentieths and one quarter. One sixth and one sixth. One by twenty-six, and eleven thirteenths. Three eighths and five eighths. And three eighths.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Chapter recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Formula", "P(E) = favourable ÷ all possible (equally likely)", TEAL),
                   ("Range", "0 ≤ P(E) ≤ 1;  impossible 0, sure 1", SKY),
                   ("Complement", "P(Ē) = 1 − P(E)", AMBER),
                   ("Count", "deck 52 · two dice 36 · three coins 8 · a to b: b − a + 1", LAV),
                   ("Write", "total → list favourable → formula → simplify", GREEN)],
                  ["That's Chapter fourteen. Quick recap.", "Probability is favourable over all possible, for equally likely outcomes.",
                   "It lies between zero and one.", "P of not E is one minus P of E.", "Know your counts: fifty-two cards, thirty-six for two dice, eight for three coins.",
                   "And write it in order: total, list, formula, simplify."],
                  "NEXT CHAPTER", "Chapter 13:  Statistics", "Mean, mode and median of grouped data",
                  "That completes probability. Next, Chapter thirteen: statistics. See you there!")
