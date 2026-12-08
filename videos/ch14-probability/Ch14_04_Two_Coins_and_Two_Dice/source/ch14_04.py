import sys
sys.path.insert(0, "/tmp/ace/c14")
from p14 import *
from p14 import _QB


def grid36(cw=0.8, ch=0.48, size=15, mode="pair"):
    """6x6 outcome grid with headers. Returns (group, cells dict[(a,b)] -> cell)."""
    cells = {}
    g = VGroup()
    for a in range(1, 7):
        for b in range(1, 7):
            r = Rectangle(width=cw, height=ch, stroke_color=DIM, stroke_width=1.5, fill_color=PANEL2, fill_opacity=1)
            s = f"({a}, {b})" if mode == "pair" else str(a + b)
            t = tx(s, size, INK, SEMIBOLD).move_to(r)
            c = VGroup(r, t).move_to([(b - 1) * cw, -(a - 1) * ch, 0])
            cells[(a, b)] = c
            g.add(c)
    hx = VGroup(*[tx(str(b), size + 3, SKY, BOLD).move_to([(b - 1) * cw, ch * 0.95, 0]) for b in range(1, 7)])
    hy = VGroup(*[tx(str(a), size + 3, AMBER, BOLD).move_to([-cw * 0.95, -(a - 1) * ch, 0]) for a in range(1, 7)])
    return VGroup(g, hx, hy), cells


def lit(scene, cells, keys, color=GREEN, rt=0.6):
    scene.play(*[cells[k][0].animate.set_fill(color, 0.75) for k in keys], run_time=rt)


def unlit(scene, cells, keys, rt=0.4):
    scene.play(*[cells[k][0].animate.set_fill(PANEL2, 1) for k in keys], run_time=rt)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 14  ·  VIDEO 4", "List every outcome:", "Two Coins and Two Dice",
                  "Welcome back to ACE. When two coins or two dice are thrown together, the hard part is not the formula. It's listing every outcome correctly. Today we learn to do that with no mistakes.",
                  ["Two coins: the 4 outcomes", "Three coins: Hanif's game", "Two dice: the 36-outcome grid",
                   "Sums on two dice, and board 2019 Q29", "“At least once” and board 2026 Q33", "Practice with answers"],
                  [("We start with coins: two of them, then three.", 2),
                   ("Then two dice and the famous thirty-six outcome grid, with sums and a board question.", 2),
                   ("Then 'at least once', a three-mark board question, and practice.", 2)])


# =================================================================== P1 two coins
class P1(AceScene):
    part = (1, "Two coins")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 9", ["Harpreet tosses two different coins simultaneously (say, one is of ₹1 and other of ₹2). What is the probability that she gets at least one head?"], AMBER, y=2.45, size=28)
        show_q(self, g, "Example nine. Harpreet tosses two different coins together, a one rupee and a two rupee coin. What is the probability that she gets at least one head?", think=4)
        outs = [("H", "H"), ("H", "T"), ("T", "H"), ("T", "T")]
        pairs = VGroup()
        for a, b in outs:
            pairs.add(VGroup(coin(a, 0.36), coin(b, 0.36, SKY)).arrange(RIGHT, buff=0.12))
        pairs.arrange(RIGHT, buff=0.7).move_to([0, 0.1, 0])
        lab = VGroup(*[tx(f"({a}, {b})", 24, MUTED, SEMIBOLD).next_to(p, DOWN, buff=0.15) for p, (a, b) in zip(pairs, outs)])
        key = tx("amber = ₹1 coin,  blue = ₹2 coin", 20, MUTED).move_to([0, -1.1, 0])
        with self.say("List the outcomes. First coin head, second head. Head, tail. Tail, head. Tail, tail. Four equally likely outcomes."):
            for p, l in zip(pairs, lab):
                self.play(FadeIn(p, shift=DOWN * 0.2), FadeIn(l), run_time=0.45)
            self.play(FadeIn(key), run_time=0.3)
        with self.say("Notice: head-tail and tail-head are different outcomes, because the coins are different. That's why there are four, not three."):
            self.play(Indicate(pairs[1]), Indicate(pairs[2]), run_time=1.0)
        boxes = VGroup(*[SurroundingRectangle(VGroup(pairs[i], lab[i]), color=GREEN, buff=0.1, stroke_width=4) for i in range(3)])
        with self.say("'At least one head' means one head or two heads. That's head-head, head-tail and tail-head. Three outcomes."):
            self.play(Create(boxes), run_time=0.7)
        r1 = frac_eq("P(at least one head)", "3", "4", 34, INK).move_to([0, -1.85, 0])
        r2 = tx("or:  1 − P(no head) = 1 − 1/4 = 3/4", 26, SKY, SEMIBOLD).move_to([0, -2.6, 0])
        with self.say("So the probability is three quarters. Or, with the complement: 'no head' is only tail-tail, one quarter. One minus one quarter is three quarters."):
            self.play(FadeIn(r1), run_time=0.5)
            self.play(FadeIn(r2), run_time=0.5)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        g = q_card("Textbook  Exercise 14.1  ·  Q25", ["Which of the following arguments are correct and which are not correct? Give reasons. (i) If two coins are tossed simultaneously there are three possible outcomes: two heads, two tails or one of each. Therefore, for each of these outcomes, the probability is 1/3. (ii) If a die is thrown, there are two possible outcomes: an odd number or an even number. Therefore, the probability of getting an odd number is 1/2."], LAV, y=2.45, size=24)
        show_q(self, g, "Exercise question twenty-five. Two arguments. Which are correct? Part one says two coins give three outcomes: two heads, two tails, or one of each, so each has probability one third. Part two says a die gives odd or even, so odd has probability one half.", think=6)
        lines = ["(i)  NOT correct: “one of each” = (H, T) and (T, H)", "P(2 heads) = 1/4,  P(2 tails) = 1/4,  P(one of each) = 2/4 = 1/2", "(ii)  correct: odd {1, 3, 5}, even {2, 4, 6}  →  3/6 = 1/2"]
        narr = ["Part one is not correct. 'One of each' covers two outcomes: head-tail and tail-head. The three outcomes are not equally likely.",
                "Two heads is one quarter, two tails one quarter, one of each is one half.",
                "Part two is correct. Odd has three faces, even has three faces, so they really are equally likely. Odd is three sixths, one half."]
        solve_block(self, lines, narr, x=-6.3, y=-0.3, size=25)
        self.close_part()


# =================================================================== P2 three coins
class P2(AceScene):
    part = (2, "Three coins: Hanif's game")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 14.1  ·  Q23", ["A game consists of tossing a one rupee coin 3 times and noting its outcome each time. Hanif wins if all the tosses give the same result i.e., three heads or three tails, and loses otherwise. Calculate the probability that Hanif will lose the game."], AMBER, y=2.45, size=26)
        show_q(self, g, "Question twenty-three. A coin is tossed three times. Hanif wins if all three tosses are the same: three heads or three tails. Otherwise he loses. Find the probability that he loses.", think=5)
        outs = ["HHH", "HHT", "HTH", "HTT", "THH", "THT", "TTH", "TTT"]
        row = VGroup(*[VGroup(*[coin(ch, 0.22, AMBER if ch == "H" else SKY) for ch in o]).arrange(RIGHT, buff=0.05) for o in outs])
        row.arrange_in_grid(2, 4, buff=(0.55, 0.35)).move_to([0, -0.3, 0])
        with self.say("Each toss has two results, so three tosses give two times two times two, eight outcomes. Here they are."):
            self.play(LaggedStart(*[FadeIn(o, shift=DOWN * 0.15) for o in row], lag_ratio=0.12), run_time=1.4)
        win = VGroup(SurroundingRectangle(row[0], color=GREEN, buff=0.08), SurroundingRectangle(row[7], color=GREEN, buff=0.08))
        with self.say("Hanif wins only with three heads or three tails. Two outcomes."):
            self.play(Create(win), run_time=0.5)
        lines = ["All outcomes = 2 × 2 × 2 = 8", "P(win) = 2/8 = 1/4", "P(lose) = 1 − 1/4 = 3/4"]
        narr = ["Eight outcomes in all.", "So he wins with probability two eighths, one quarter.", "Losing is the complement. One minus one quarter: three quarters. Or count directly: six losing outcomes out of eight."]
        solve_block(self, lines, narr, x=-3.0, y=-1.25, size=28)
        self.close_part()


# =================================================================== P3 two dice grid
class P3(AceScene):
    part = (3, "Two dice: the 36 grid")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 13", ["Two dice, one blue and one grey, are thrown at the same time. Write down all the possible outcomes. What is the probability that the sum of the two numbers appearing on the top of the dice is (i) 8? (ii) 13? (iii) less than or equal to 12?"], SKY, y=2.45, size=25)
        show_q(self, g, "Example thirteen. Two dice, one blue and one grey, are thrown together. List all outcomes. Then find the probability that the sum is eight, thirteen, and less than or equal to twelve.", think=4)
        G, cells = grid36(0.78, 0.42, 14)
        G.move_to([3.0, -1.1, 0])
        with self.say("For each number on the blue die, the grey die can show one to six. So we get a grid of six rows and six columns: thirty-six outcomes."):
            self.play(FadeIn(G[1]), FadeIn(G[2]), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(c) for c in G[0]], lag_ratio=0.015), run_time=1.4)
        n36 = tx("6 × 6 = 36", 30, AMBER, BOLD).move_to([-4.3, 0.3, 0])
        with self.say("Six times six, thirty-six. And one-four is different from four-one: blue one, grey four, versus blue four, grey one."):
            self.play(FadeIn(n36), run_time=0.4)
            lit(self, cells, [(1, 4), (4, 1)], LAV)
        unlit(self, cells, [(1, 4), (4, 1)])
        s8 = [(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)]
        with self.say("Sum eight: two-six, three-five, four-four, five-three, six-two. They lie on a diagonal. Five outcomes."):
            lit(self, cells, s8, GREEN)
            l1 = steps_col(["(i)  sum 8:  5 outcomes  →  5/36"], x=-6.4, y=-0.5, size=24, hl={0})
            self.play(FadeIn(l1), run_time=0.4)
        with self.say("Sum thirteen: the biggest possible sum is six plus six, twelve. So no outcome works. Impossible: zero."):
            l2 = steps_col(["(ii)  sum 13:  none  →  0/36 = 0"], x=-6.4, y=-1.25, size=24, hl={0})
            self.play(FadeIn(l2), run_time=0.4)
        with self.say("Sum less than or equal to twelve: every single outcome. A sure event: thirty-six by thirty-six, one."):
            lit(self, cells, list(cells.keys()), AMBER, 0.8)
            l3 = steps_col(["(iii)  sum ≤ 12:  all 36  →  1"], x=-6.4, y=-2.0, size=24, hl={0})
            self.play(FadeIn(l3), run_time=0.4)
            self.sfx("chime", -12)
        self.close_part()


# =================================================================== P4 sums
class P4(AceScene):
    part = (4, "Sums on two dice")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 14.1  ·  Q22", ["Refer to Example 13. (i) Complete the table of probabilities for ‘Sum on 2 dice’ = 2, 3, …, 12. (ii) A student argues that there are 11 possible outcomes 2, 3, …, 12, so each has probability 1/11. Do you agree? Justify your answer."], LAV, y=2.45, size=26)
        show_q(self, g, "Question twenty-two. Complete the table of probabilities for each sum from two to twelve. Then: a student says there are eleven sums, so each has probability one eleventh. Do you agree?", think=4)
        G, cells = grid36(0.6, 0.36, 15, mode="sum")
        G.move_to([4.3, -1.0, 0])
        with self.say("Let's write the sum in every cell of the grid. Look: equal sums run along the diagonals."):
            self.play(FadeIn(G), run_time=0.8)
        counts = [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
        cols = VGroup()
        for s, c in zip(range(2, 13), counts):
            cols.add(VGroup(tx(str(s), 20, SKY, BOLD), tx(f"{c}/36", 18, INK, SEMIBOLD)).arrange(DOWN, buff=0.15))
        cols.arrange(RIGHT, buff=0.22).move_to([-3.0, 0.0, 0])
        lab = VGroup(tx("sum", 18, MUTED), tx("P", 18, MUTED)).arrange(DOWN, buff=0.2).next_to(cols, LEFT, buff=0.2)
        with self.say("Count each diagonal. Sum two: one way. Three: two ways. Four: three. And so on, up to seven: six ways. Then back down to twelve: one way."):
            self.play(FadeIn(lab), run_time=0.3)
            for i, s in enumerate(range(2, 13)):
                keys = [(a, s - a) for a in range(1, 7) if 1 <= s - a <= 6]
                self.play(FadeIn(cols[i], shift=UP * 0.1), *[cells[k][0].animate.set_fill(GREEN if s == 7 else TEAL, 0.6) for k in keys], run_time=0.3)
        lines = ["(ii)  Disagree.  The 11 sums are NOT equally likely:", "sum 7 has 6 ways (6/36),  sum 2 has only 1 way (1/36)"]
        narr = ["So, do we agree with the student? No. The eleven sums are not equally likely.", "Seven happens six ways, two happens only one way. The formula works only for equally likely outcomes."]
        solve_block(self, lines, narr, x=-6.4, y=-0.95, size=23, hl_last=True)
        self.clear_content(0.5)

        g = q_card("SSLC 2019  ·  Q29  ·  2 marks", ["A cubical die numbered from 1 to 6 is rolled twice. Find the probability of getting the sum of numbers on its faces is 10."], AMBER, y=2.45, size=28)
        show_q(self, g, "Now the board. Twenty nineteen, question twenty-nine. A die is rolled twice. Find the probability that the sum is ten.", think=5)
        G, cells = grid36(0.7, 0.4, 15, mode="sum")
        G.move_to([3.6, -0.75, 0])
        self.play(FadeIn(G), run_time=0.5)
        lines = ["Rolling twice = two dice:  36 outcomes", "Sum 10:  (4, 6), (5, 5), (6, 4)  →  3", "P(sum 10) = 3/36 = 1/12"]
        narr = ["Rolling one die twice is the same as rolling two dice. Thirty-six outcomes.", "Sum ten: four-six, five-five, six-four. Three outcomes.", "Three by thirty-six, one twelfth."]
        y = min(0.5, _QB[0] - 0.3)
        _QB[0] = 9.0
        sb = steps_col(lines, x=-6.4, y=y, size=24, hl={2})
        for i, (l, n) in enumerate(zip(sb, narr)):
            with self.say(n):
                self.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
                if i == 1:
                    lit(self, cells, [(4, 6), (5, 5), (6, 4)])
        self.play(FadeIn(self.note("Typical step marking: 36 outcomes 1 mark, favourable + answer 1 mark. The official key may differ.", MUTED, y=-2.6, size=19)), run_time=0.4)
        self.wait(1.5)
        self.close_part()


# =================================================================== P5 at least once, 2026 Q33
class P5(AceScene):
    part = (5, "“At least once” and 2026 Q33")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 14.1  ·  Q24", ["A die is thrown twice. What is the probability that (i) 5 will not come up either time? (ii) 5 will come up at least once?"], SKY, y=2.45, size=28)
        show_q(self, g, "Question twenty-four. A die is thrown twice. Find the probability that five does not come up either time, and that five comes up at least once.", think=5)
        G, cells = grid36(0.7, 0.42, 14)
        G.move_to([3.5, -0.7, 0])
        self.play(FadeIn(G), run_time=0.5)
        five = [k for k in cells if 5 in k]
        with self.say("Mark every outcome with a five: the whole fifth row and the whole fifth column. Six plus six, minus five-five counted twice: eleven outcomes."):
            lit(self, cells, five, CORAL)
        lines = ["5 at least once:  6 + 6 − 1 = 11", "(ii)  P(5 at least once) = 11/36", "(i)  P(no 5) = 1 − 11/36 = 25/36", "check: no 5 = 5 × 5 = 25 cells"]
        narr = ["Eleven outcomes with at least one five.", "So five at least once is eleven by thirty-six.", "And five on neither throw is the complement: twenty-five by thirty-six.", "Check: five choices for each die, five times five, twenty-five. It matches."]
        solve_block(self, lines, narr, x=-6.4, y=0.4, size=24)
        self.clear_content(0.5)

        g = q_card("SSLC 2026  ·  Exam-1  ·  Q33  ·  3 marks", ["Two fair dice whose faces are numbered from 1 to 6 are rolled once. Find the probability a) that the sum of the numbers on the top faces is 6 b) of getting a square number on one of the faces only."], CORAL, y=2.45, size=27)
        show_q(self, g, "And the latest board paper. Twenty twenty-six, question thirty-three, three marks. Two dice are rolled. Find the probability that the sum is six. And the probability of getting a square number on one of the faces only.", think=6)
        G, cells = grid36(0.7, 0.42, 14)
        G.move_to([3.5, -1.0, 0])
        self.play(FadeIn(G), run_time=0.5)
        s6 = [(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)]
        with self.say("Part a. Sum six: one-five, two-four, three-three, four-two, five-one. Five outcomes. Five by thirty-six."):
            lit(self, cells, s6, GREEN)
            l1 = steps_col(["(a)  sum 6:  5 outcomes  →  5/36"], x=-6.4, y=0.2, size=24, hl={0})
            self.play(FadeIn(l1), run_time=0.4)
        unlit(self, cells, s6)
        sq = {1, 4}
        only = [k for k in cells if (k[0] in sq) != (k[1] in sq)]
        with self.say("Part b. Square numbers on a die: one and four. 'On one of the faces only' means exactly one die shows a square, and the other doesn't."):
            l2 = steps_col(["(b)  squares on a die: 1, 4"], x=-6.4, y=-0.45, size=24)
            self.play(FadeIn(l2), run_time=0.4)
        with self.say("Blue square, grey not: two times four, eight. Grey square, blue not: another eight. Sixteen outcomes."):
            lit(self, cells, only, AMBER, 0.8)
            l3 = steps_col(["exactly one: 2 × 4 + 4 × 2 = 16", "P = 16/36 = 4/9"], x=-6.4, y=-1.1, size=24, hl={1})
            self.play(FadeIn(l3[0]), run_time=0.4)
        with self.say("Sixteen by thirty-six, four ninths. Notice we left out one-one, one-four, four-one and four-four, where both faces are squares."):
            self.play(FadeIn(l3[1]), run_time=0.4)
            self.sfx("correct", -12)
        self.play(FadeIn(self.note("Typical step marking: 36 outcomes, part (a), part (b). The official key may differ.", MUTED, y=-2.6, size=19)), run_time=0.4)
        self.wait(1.5)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model", "Two coins: P(exactly one head)?  P(no head)?", "4 outcomes"),
              ("Model", "Three coins: P(at least two heads)?", "8 outcomes"),
              ("Model", "Two dice: P(same number on both, a doublet)?", "the diagonal"),
              ("Model", "Two dice: P(sum is 7)?", "6 ways"),
              ("Model", "Two dice: P(product is 6)?", "(1,6), (2,3), …"),
              ("Model", "Two dice: P(sum is a prime number)?", "sums 2, 3, 5, 7, 11")]
        practice_board(self, "ACE model questions in board style", qs,
                       "Six ACE practice questions in board style. Draw the grid if it helps. Pause and solve. Answers next.", hold=10)
        self.clear_content(0.5)
        answer_rows(self, [("1", "2/4 = 1/2,   1/4"), ("2", "HHH, HHT, HTH, THH:  4/8 = 1/2"), ("3", "6/36 = 1/6"),
                           ("4", "6/36 = 1/6"), ("5", "(1,6), (6,1), (2,3), (3,2):  4/36 = 1/9"), ("6", "1 + 2 + 4 + 6 + 2 = 15:  15/36 = 5/12")],
                    "Answers. One half and one quarter. One half. One sixth. One sixth again. One ninth. And fifteen outcomes give a prime sum: five twelfths.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Coins", "2 coins → 4 outcomes · 3 coins → 8", AMBER),
                   ("Order matters", "(H, T) ≠ (T, H)  ·  (1, 4) ≠ (4, 1)", LAV),
                   ("Two dice", "6 × 6 = 36; equal sums lie on diagonals", SKY),
                   ("At least one", "1 − P(none)", TEAL),
                   ("Rolled twice", "= two dice thrown together", GREEN)],
                  ["Quick recap.", "Two coins give four outcomes, three coins give eight.", "Order matters: head-tail is not tail-head.",
                   "Two dice give thirty-six outcomes, and equal sums lie on the diagonals.", "For 'at least one', use one minus P of none.",
                   "And a die rolled twice is the same as two dice."],
                  "NEXT VIDEO", "Ch 14 · Video 5:  Board Questions Solved", "Every past board question, timed, with exam tips",
                  "Next time: every board question on probability from the papers we checked, solved against the clock. See you there!")
