import sys
sys.path.insert(0, "/tmp/ace")
from ace import *


_QB = [9.0]
_show_q = show_q


def show_q(scene, g, line, think=0):
    _QB[0] = g.get_bottom()[1]
    return _show_q(scene, g, line, think)


def solve_block(scene, lines, narr, x=-6.2, y=0.4, size=32, hl_last=True):
    y = min(y, _QB[0] - 0.3)
    _QB[0] = 9.0
    g = steps_col(lines, x=x, y=y, size=size, hl={len(lines) - 1} if hl_last else set())
    for l, n in zip(g, narr):
        if n:
            with scene.say(n):
                scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
        else:
            scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
            scene.wait(0.4)
    return g


def board_q(scene, tag, text, color, line, think=8, size=25):
    g = q_card(tag, [text], color, y=2.4, size=size)
    show_q(scene, g, line, think=think)
    return g


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 5  ·  VIDEO 6", "The big questions:", "Board Questions, Solved",
                  "Welcome to the last video of the Arithmetic Progressions chapter. Today we solve the long, three and four-mark AP questions from past SSLC board papers, one by one.",
                  ["The 4-mark playbook", "Type A: conditions on terms", "Type B: conditions on sums", "Type C: Sₙ and Sₙ₋₁ together",
                   "Type D: terms around the middle", "Type E: the last terms", "Exam tips and practice"],
                  [("First, a playbook that works for every long AP question.", 1),
                   ("Then five types of question, each with real board questions solved in full.", 5),
                   ("And finally, exam-writing tips and practice.", 1)])


# =================================================================== P1 playbook
class P1(AceScene):
    part = (1, "The 4-mark playbook")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("A long AP question in 10 of 12 papers", 38, INK, BOLD).move_to([0, 2.55, 0])
        years = [("2015", "4"), ("2016", "4"), ("2017", "4"), ("2018", ""), ("2019", "3"), ("2020", "4"),
                 ("2021", ""), ("2022", "3"), ("2023", "4"), ("2024", "4"), ("2025", "4"), ("2026", "4")]
        line = Line([-6.0, 0.9, 0], [6.0, 0.9, 0], color=DIM, stroke_width=3)
        dots = VGroup()
        for i, (y, m) in enumerate(years):
            x = -6.0 + i * (12 / 11)
            col = AMBER if m == "4" else (SKY if m == "3" else DIM)
            d = Dot([x, 0.9, 0], radius=0.17 if m else 0.08, color=col)
            g = VGroup(d, tx(y, 18, INK if m else DIM, SEMIBOLD).next_to(d, DOWN, buff=0.18))
            if m:
                g.add(tx(m + " marks", 14, col).next_to(g[1], DOWN, buff=0.06))
            dots.add(g)
        note = tx("12 board papers checked, one per year (2015–2026). 2021 was a 1-mark OMR exam. Past evidence, not a prediction.", 19, MUTED)
        note.scale_to_fit_width(12.4).move_to([0, -0.6, 0])
        with self.say("Here's why this video matters. In the twelve board papers we checked, ten had a long AP question worth three or four marks. Only twenty eighteen, and the special twenty twenty-one OMR exam, did not."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), Create(line), run_time=0.8)
            for d in dots:
                self.play(FadeIn(d, scale=0.5), run_time=0.2)
            self.play(FadeIn(note), run_time=0.4)
        self.clear_content(0.5)

        hd = tx("The playbook", 42, INK, BOLD).move_to([0, 2.55, 0])
        steps = [("1", "Translate each sentence into an equation", "use aₙ = a + (n − 1)d  or  Sₙ = n/2 [2a + (n − 1)d]", TEAL),
                 ("2", "Simplify each to the form  pa + qd = r", "two clean equations in a and d", SKY),
                 ("3", "Solve the pair (subtract, or substitute)", "get a and d", LAV),
                 ("4", "Answer exactly what is asked", "write the AP as  a, a + d, a + 2d, …  or the term or sum asked", AMBER)]
        rows = VGroup()
        for n, t, s, c in steps:
            dot = Circle(radius=0.32, stroke_width=0, fill_color=c, fill_opacity=1)
            nt = tx(n, 26, BG, BOLD).move_to(dot)
            txt = VGroup(tx(t, 29, INK, BOLD), tx(s, 22, MUTED)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            rows.add(VGroup(VGroup(dot, nt), txt).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, -0.25, 0])
        lines = ["Almost every one of these questions follows the same playbook. Step one: translate each sentence into an equation, using the term formula or the sum formula.",
                 "Step two: simplify each equation, so it only has {a|ay} and d.",
                 "Step three: solve the pair of equations. Usually, just subtract one from the other.",
                 "Step four: answer exactly what is asked. The AP, a term, or a sum."]
        self.play(FadeIn(hd), run_time=0.4)
        for r, l in zip(rows, lines):
            with self.say(l):
                self.sfx("pop", -16)
                self.play(FadeIn(r, shift=RIGHT * 0.4), run_time=0.6)
        self.clear_content(0.5)

        # translation practice
        hd = tx("Translating English into algebra", 38, INK, BOLD).move_to([0, 2.55, 0])
        pairs = [("“the 7th term is four times its 2nd term”", "a + 6d = 4(a + d)"),
                 ("“the 12th term is 2 more than thrice its 4th term”", "a + 11d = 3(a + 3d) + 2"),
                 ("“the sum of the 2nd and 4th terms is 54”", "(a + d) + (a + 3d) = 54"),
                 ("“the sum of its first 11 terms is 693”", "11/2 [2a + 10d] = 693")]
        rows = VGroup()
        for e, a in pairs:
            rows.add(VGroup(tx(e, 22, INK, MEDIUM), tx("→", 28, AMBER, BOLD), tx(a, 27, GREEN, BOLD)))
        for i, r in enumerate(rows):
            r[0].move_to([0, 0, 0]).align_to([-6.4, 0, 0], LEFT)
            r[1].move_to([1.0, 0, 0])
            r[2].move_to([0, 0, 0]).align_to([1.45, 0, 0], LEFT)
            r.shift(UP * (1.4 - i * 0.95))
        self.play(FadeIn(hd), run_time=0.4)
        lines = ["'The seventh term is four times its second term' becomes {a|ay} plus six d equals four times, {a|ay} plus d.",
                 "'The twelfth term is two more than thrice its fourth term' becomes {a|ay} plus eleven d equals three times {a|ay} plus three d, plus two.",
                 "'The sum of the second and fourth terms is fifty-four' becomes {a|ay} plus d, plus {a|ay} plus three d, equals fifty-four.",
                 "And 'the sum of the first eleven terms is six ninety-three' uses the sum formula."]
        for r, l in zip(rows, lines):
            with self.say(l):
                self.play(FadeIn(r[0], shift=RIGHT * 0.2), run_time=0.5)
                self.play(FadeIn(r[1]), FadeIn(r[2], shift=LEFT * 0.2), run_time=0.5)
        self.close_part()


# =================================================================== P2 Type A
class P2(AceScene):
    part = (2, "Type A: conditions on terms")

    def construct(self):
        self.backdrop()
        self.open_part()
        board_q(self, "SSLC 2026  ·  Q35  ·  4 marks   (same as 2019 Q34)",
                "The 7th term of an arithmetic progression is four times its 2nd term and the 12th term is 2 more than thrice its 4th term. Find the progression.",
                AMBER, "The latest four-marker: twenty twenty-six, question thirty-five. The seventh term is four times the second term, and the twelfth term is two more than thrice the fourth term. Find the progression. Fun fact: this exact question was also asked in twenty nineteen! Pause and try it.", think=10)
        lines = ["a₇ = 4a₂:   a + 6d = 4(a + d)   →   2d = 3a   …(1)", "a₁₂ = 3a₄ + 2:   a + 11d = 3a + 9d + 2   →   2d = 2a + 2   …(2)",
                 "(1) and (2):   3a = 2a + 2   →   a = 2", "2d = 3 × 2 = 6   →   d = 3", "AP:  2, 5, 8, 11, …"]
        narr = ["Translate the first sentence: {a|ay} plus six d equals four {a|ay} plus four d. Tidy it: two d equals three {a|ay}. Call it equation one.",
                "Translate the second: {a|ay} plus eleven d equals three {a|ay} plus nine d plus two. Tidy it: two d equals two {a|ay} plus two. Equation two.",
                "Both say what two d is, so set them equal: three {a|ay} equals two {a|ay} plus two. So {a|ay} is two.",
                "Then two d is six, and d is three.",
                "The progression is two, five, eight, eleven, and so on. Check: the seventh term is twenty, the second is five. Four times five is twenty. Correct!"]
        solve_block(self, lines, narr, x=-6.2, y=1.05, size=27)
        self.sfx("correct", -12)
        self.clear_content(0.5)

        board_q(self, "SSLC 2016  ·  Q39  ·  4 marks",
                "In an arithmetic progression, the sum of first term, third term and the fifth term is 39 and the sum of second term, fourth term and the sixth term is 51. Find the tenth term of the sequence.",
                LAV, "Twenty sixteen, question thirty-nine. The first, third and fifth terms add up to thirty-nine. The second, fourth and sixth add up to fifty-one. Find the tenth term.", think=8)
        lines = ["a + (a + 2d) + (a + 4d) = 39   →   a + 2d = 13", "(a + d) + (a + 3d) + (a + 5d) = 51   →   a + 3d = 17", "subtract:  d = 4,   a = 13 − 8 = 5",
                 "a₁₀ = a + 9d = 5 + 36 = 41"]
        narr = ["First sentence: three {a|ay} plus six d is thirty-nine. Divide by three: {a|ay} plus two d is thirteen.",
                "Second sentence: three {a|ay} plus nine d is fifty-one. Divide by three: {a|ay} plus three d is seventeen.",
                "Subtract: d is four. Then {a|ay} is thirteen minus eight, five.",
                "The tenth term: five plus nine times four, forty-one."]
        solve_block(self, lines, narr, x=-6.2, y=1.05, size=28)
        tip = tx("Shortcut: each of a₂, a₄, a₆ is d more than a₁, a₃, a₅  →  3d = 51 − 39 = 12", 23, SKY, SEMIBOLD).move_to([0, -2.2, 0])
        with self.say("A neat shortcut: each of the second, fourth and sixth terms is one d bigger than the first, third and fifth. So three d is fifty-one minus thirty-nine, twelve, and d is four straight away."):
            self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.6)
        self.clear_content(0.5)

        board_q(self, "SSLC 2020  ·  Q35 (OR)  ·  4 marks",
                "In an Arithmetic Progression sixth term is one more than twice the third term. The sum of the fourth and fifth terms is five times the second term. Find the tenth term of the Arithmetic Progression.",
                SKY, "Twenty twenty, question thirty-five, OR choice. The sixth term is one more than twice the third. The fourth and fifth terms add up to five times the second. Find the tenth term. Your turn first.", think=10)
        lines = ["a + 5d = 2(a + 2d) + 1   →   d = a + 1   …(1)", "(a + 3d) + (a + 4d) = 5(a + d)   →   2d = 3a   …(2)", "2(a + 1) = 3a   →   a = 2,   d = 3",
                 "a₁₀ = 2 + 9 × 3 = 29"]
        narr = ["First: {a|ay} plus five d equals two {a|ay} plus four d plus one. So d equals {a|ay} plus one.",
                "Second: two {a|ay} plus seven d equals five {a|ay} plus five d. So two d equals three {a|ay}.",
                "Put d equals {a|ay} plus one into the second: two {a|ay} plus two equals three {a|ay}. So {a|ay} is two, and d is three.",
                "The tenth term is two plus twenty-seven: twenty-nine."]
        solve_block(self, lines, narr, x=-6.2, y=1.05, size=28)
        self.clear_content(0.5)

        board_q(self, "SSLC 2017  ·  Q39 (OR)  ·  4 marks",
                "The fourth term of an Arithmetic progression is 10 and the eleventh term of it exceeds three times the fourth term by 1. Find the sum of the first 20 terms of the progression.",
                TEAL, "And twenty seventeen: the fourth term is ten, and the eleventh term is one more than three times the fourth. Find the sum of the first twenty terms.", think=6)
        lines = ["a₄ = 10,   a₁₁ = 3 × 10 + 1 = 31", "7d = 31 − 10 = 21   →   d = 3,   a = 10 − 9 = 1", "S₂₀ = 10 [2 + 19 × 3] = 10 × 59", "S₂₀ = 590"]
        narr = ["The fourth term is ten, so the eleventh is three times ten plus one: thirty-one.",
                "From the fourth to the eleventh term is seven jumps, worth twenty-one. So d is three, and {a|ay} is ten minus nine, one.",
                "Now the sum: ten, into two plus nineteen times three.", "Five hundred ninety."]
        solve_block(self, lines, narr, x=-6.2, y=1.05, size=29)
        self.close_part()


# =================================================================== P3 Type B
class P3(AceScene):
    part = (3, "Type B: conditions on sums")

    def construct(self):
        self.backdrop()
        self.open_part()
        board_q(self, "SSLC 2023  ·  Q34  ·  4 marks",
                "The sum of 2nd and 4th terms of an arithmetic progression is 54 and the sum of its first 11 terms is 693. Find the arithmetic progression. Which term of this progression is 132 more than its 54th term?",
                AMBER, "Twenty twenty-three, question thirty-four. The second and fourth terms add up to fifty-four, and the first eleven terms add up to six ninety-three. Find the AP. Then, which term is one thirty-two more than the fifty-fourth term?", think=10)
        lines = ["(a + d) + (a + 3d) = 54   →   a + 2d = 27   …(1)", "11/2 [2a + 10d] = 693   →   11(a + 5d) = 693   →   a + 5d = 63   …(2)",
                 "(2) − (1):   3d = 36   →   d = 12,   a = 27 − 24 = 3", "AP:  3, 15, 27, 39, …", "132 more = 132/12 = 11 jumps after a₅₄   →   a₆₅"]
        narr = ["First sentence: two {a|ay} plus four d is fifty-four, so {a|ay} plus two d is twenty-seven.",
                "Second: eleven by two, into two {a|ay} plus ten d. That's eleven into {a|ay} plus five d, equals six ninety-three. So {a|ay} plus five d is sixty-three.",
                "Subtract: three d is thirty-six, so d is twelve, and {a|ay} is three.",
                "The AP is three, fifteen, twenty-seven, thirty-nine.",
                "Second part: one thirty-two more means one thirty-two by twelve, eleven jumps beyond the fifty-fourth term. So it is the sixty-fifth term."]
        solve_block(self, lines, narr, x=-6.2, y=1.0, size=26)
        tip = tx("Same as Textbook Exercise 5.2 Q11  (3, 15, 27, 39, … : 132 more than a₅₄)", 22, SKY, SEMIBOLD).move_to([0, -2.3, 0])
        with self.say("Interesting: the second part is exactly exercise five point two, question eleven, from your textbook, with the same AP!"):
            self.play(FadeIn(tip), run_time=0.5)
        self.clear_content(0.5)

        board_q(self, "SSLC 2022  ·  Q25  ·  3 marks",
                "The sum of first 9 terms of an Arithmetic progression is 144 and its 9th term is 28. Then find the first term and common difference of the Arithmetic progression.",
                LAV, "Twenty twenty-two, question twenty-five. The sum of the first nine terms is one forty-four, and the ninth term is twenty-eight. Find the first term and the common difference.", think=8)
        lines = ["S₉ = 9/2 (a + a₉) = 144", "a + 28 = 144 × 2/9 = 32   →   a = 4", "a₉ = a + 8d:   28 = 4 + 8d   →   d = 3"]
        narr = ["We know the last term, the ninth, so the quickest formula is S n equals n by two, into {a|ay} plus l.",
                "So {a|ay} plus twenty-eight is thirty-two, and {a|ay} is four.", "Then twenty-eight equals four plus eight d, so d is three."]
        solve_block(self, lines, narr, x=-5.6, y=0.95, size=31)
        self.clear_content(0.5)

        board_q(self, "SSLC 2025  ·  Exam-1  ·  Q37  ·  4 marks",
                "An arithmetic progression consists of 16 terms. The sum of all its terms is 768. If the last term of the progression is 93, then find the arithmetic progression. Also show that the sum of all the terms of this progression is equal to 3 times the sum of first 16 odd natural numbers using formula.",
                SKY, "Twenty twenty-five, question thirty-seven. An AP has sixteen terms, summing to seven sixty-eight, with last term ninety-three. Find the AP, and show the sum equals three times the sum of the first sixteen odd numbers.", think=8, size=24)
        lines = ["768 = 16/2 (a + 93)   →   a + 93 = 96   →   a = 3", "93 = 3 + 15d   →   d = 6", "AP:  3, 9, 15, 21, …",
                 "Odd numbers 1, 3, 5, …:  S₁₆ = 16/2 [2 + 15 × 2] = 8 × 32 = 256", "3 × 256 = 768  ✓"]
        narr = ["Again we know the last term: seven sixty-eight equals eight into {a|ay} plus ninety-three. So {a|ay} is three.",
                "Then ninety-three equals three plus fifteen d, so d is six.", "The AP is three, nine, fifteen, twenty-one.",
                "Now the first sixteen odd numbers: {a|ay} is one, d is two. S sixteen is eight into two plus thirty, which is two fifty-six.",
                "And three times two fifty-six is seven sixty-eight. Shown!"]
        solve_block(self, lines, narr, x=-6.2, y=0.85, size=27)
        self.close_part()


# =================================================================== P4 Type C
class P4(AceScene):
    part = (4, "Type C: Sₙ and Sₙ₋₁ together")

    def construct(self):
        self.backdrop()
        self.open_part()
        board_q(self, "SSLC 2024  ·  Exam-1  ·  Q35  ·  4 marks",
                "In an Arithmetic progression the sum of first n terms is 210 and the sum of first (n – 1) terms is 171. If the first term of the Arithmetic progression is 3, then find the Arithmetic progression and find its 20th term.",
                AMBER, "Twenty twenty-four, question thirty-five. The sum of the first n terms is two ten, the sum of the first n minus one terms is one seventy-one, and the first term is three. Find the AP and its twentieth term. Remember the trick from video four?", think=10)
        lines = ["aₙ = Sₙ − Sₙ₋₁ = 210 − 171 = 39   (the last term)", "Sₙ = n/2 (a + aₙ):   210 = n/2 (3 + 39) = 21n   →   n = 10",
                 "a₁₀ = 39:   3 + 9d = 39   →   d = 4", "AP:  3, 7, 11, 15, …", "a₂₀ = 3 + 19 × 4 = 79"]
        narr = ["S n minus S n minus one is the nth term: two ten minus one seventy-one, thirty-nine. That's the last term.",
                "Now we know the first and last terms, so use S n equals n by two into {a|ay} plus l: two ten equals n by two into forty-two, which is twenty-one n. So n is ten.",
                "The tenth term is thirty-nine: three plus nine d equals thirty-nine, so d is four.",
                "The AP is three, seven, eleven, fifteen.", "And the twentieth term: three plus nineteen times four, seventy-nine."]
        solve_block(self, lines, narr, x=-6.2, y=0.95, size=27)
        self.sfx("correct", -12)
        chain = tx("Sₙ − Sₙ₋₁  →  last term  →  n  →  d  →  answer", 26, SKY, BOLD).move_to([0, -2.3, 0])
        with self.say("See the chain: the difference of sums gives the last term, that gives n, then d, then the answer."):
            self.play(FadeIn(chain, shift=UP * 0.2), run_time=0.6)
        self.close_part()


# =================================================================== P5 Type D
class P5(AceScene):
    part = (5, "Type D: terms around the middle")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("When the SUM of a few terms is given…", 36, INK, BOLD).move_to([0, 2.5, 0])
        three = seq_row(["a − d", "a", "a + d"], TEAL, y=1.1, buff=0.5, w=2.0, h=0.9, size=32)
        five = seq_row(["a − 2d", "a − d", "a", "a + d", "a + 2d"], LAV, y=-0.6, buff=0.3, w=1.9, h=0.9, size=30)
        with self.say("Here's a clever trick. When the sum of three or five terms is given, name them around the middle term. Three terms: {a|ay} minus d, {a|ay}, {a|ay} plus d."):
            self.play(FadeIn(hd), run_time=0.4)
            self.play(FadeIn(three[0]), FadeIn(three[1]), run_time=0.8)
        with self.say("Five terms: {a|ay} minus two d, up to {a|ay} plus two d. Why? Because when you add them, the d's cancel!"):
            self.play(FadeIn(five[0]), FadeIn(five[1]), run_time=0.8)
            s3 = tx("sum = 3a", 30, GREEN, BOLD).next_to(three[0], RIGHT, buff=0.4)
            s5 = tx("sum = 5a", 30, GREEN, BOLD).next_to(five[0], DOWN, buff=0.35)
            self.play(FadeIn(s3), FadeIn(s5), run_time=0.6)
            self.sfx("chime", -12)
        warn = tx("Here 'a' is the MIDDLE term, not the first term!", 26, CORAL, SEMIBOLD).move_to([0, -2.3, 0])
        with self.say("Careful: in this naming, {a|ay} is the middle term, not the first term."):
            self.play(FadeIn(warn), run_time=0.5)
        self.clear_content(0.5)

        board_q(self, "SSLC 2020  ·  Q35  ·  4 marks",
                "There are five terms in an Arithmetic Progression. The sum of these terms is 55, and the fourth term is five more than the sum of the first two terms. Find the terms of the Arithmetic progression.",
                AMBER, "Twenty twenty, question thirty-five. Five terms of an AP add up to fifty-five. The fourth term is five more than the sum of the first two. Find the terms.", think=8)
        lines = ["Terms: a − 2d, a − d, a, a + d, a + 2d", "Sum: 5a = 55   →   a = 11", "a + d = (a − 2d) + (a − d) + 5", "11 + d = 22 − 3d + 5   →   4d = 16   →   d = 4",
                 "Terms:  3, 7, 11, 15, 19"]
        narr = ["Name the five terms around the middle.", "Their sum is five {a|ay}, which is fifty-five. So the middle term is eleven.",
                "The fourth term, {a|ay} plus d, equals the first two added, plus five.", "Eleven plus d equals twenty-two minus three d plus five. Four d is sixteen, d is four.",
                "The terms are three, seven, eleven, fifteen, nineteen. Check: they add to fifty-five, and fifteen is three plus seven plus five. Yes!"]
        solve_block(self, lines, narr, x=-6.0, y=1.0, size=28)
        self.clear_content(0.5)

        board_q(self, "SSLC 2015  ·  Q37 (OR)  ·  4 marks",
                "Find three consecutive terms in an Arithmetic progression whose sum is 18 and sum of their squares is 140.",
                LAV, "Twenty fifteen, question thirty-seven, OR choice. Three terms of an AP add up to eighteen, and the sum of their squares is one forty. Find them.", think=8, size=27)
        lines = ["Terms: a − d, a, a + d   →   3a = 18   →   a = 6", "(6 − d)² + 6² + (6 + d)² = 140", "36 − 12d + d² + 36 + 36 + 12d + d² = 140",
                 "108 + 2d² = 140   →   d² = 16   →   d = ±4", "Terms:  2, 6, 10   (or 10, 6, 2)"]
        narr = ["Name them {a|ay} minus d, {a|ay}, {a|ay} plus d. The sum is three {a|ay}, eighteen, so {a|ay} is six.",
                "Now the squares: six minus d, squared, plus thirty-six, plus six plus d, squared, equals one forty.",
                "Expand. Notice the minus twelve d and plus twelve d cancel.",
                "One hundred eight plus two d squared is one forty. So d squared is sixteen, and d is plus or minus four.",
                "The terms are two, six, ten. Or the same numbers in reverse. Both are correct."]
        solve_block(self, lines, narr, x=-6.0, y=1.25, size=28)
        self.close_part()


# =================================================================== P6 Type E
class P6(AceScene):
    part = (6, "Type E: the last terms")

    def construct(self):
        self.backdrop()
        self.open_part()
        board_q(self, "SSLC 2023  ·  Q34 (OR)  ·  4 marks",
                "The first and the last terms of an arithmetic progression are 3 and 253 respectively. If the 20th term of the progression is 98, then find the arithmetic progression. Also find the sum of the last 10 terms of this progression.",
                AMBER, "Twenty twenty-three, question thirty-four, OR choice. The first and last terms are three and two fifty-three. The twentieth term is ninety-eight. Find the AP, and the sum of the last ten terms.", think=10)
        lines = ["a₂₀ = 3 + 19d = 98   →   d = 5   →   AP: 3, 8, 13, …", "Reverse it:  first term 253,  d = −5", "Last 10 terms:  S = 10/2 [2(253) + 9(−5)]",
                 "= 5 [506 − 45] = 5 × 461", "Sum of the last 10 terms = 2305"]
        narr = ["The twentieth term: three plus nineteen d is ninety-eight. So d is five. The AP is three, eight, thirteen.",
                "For the last ten terms, use the reverse trick from video four. Backwards, the AP starts at two fifty-three with d equal to minus five.",
                "The last ten terms are now the first ten of this reversed AP. Use the sum formula.",
                "Five, into five hundred six minus forty-five. Five times four sixty-one.", "Two thousand three hundred five."]
        sb = solve_block(self, lines, narr, x=-6.2, y=1.0, size=28)
        self.play(FadeOut(sb[1:4]), sb[4].animate.next_to(sb[0], DOWN, buff=0.25, aligned_edge=LEFT), run_time=0.6)
        alt = tx("Check another way: n = 51 terms, so last 10 = S₅₁ − S₄₁ = 6528 − 4223 = 2305 ✓", 24, SKY, SEMIBOLD)
        alt.next_to(sb[4], DOWN, buff=0.45).align_to(sb[0], LEFT)
        with self.say("You can check it another way too. There are fifty-one terms, so the last ten are S fifty-one minus S forty-one. Sixty-five twenty-eight minus forty-two twenty-three, again two thousand three hundred five."):
            self.play(FadeIn(alt), run_time=0.5)
        self.close_part()


# =================================================================== P7 tips & practice
class P7(AceScene):
    part = (7, "Exam tips and practice")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Writing it for full marks", 40, INK, BOLD).move_to([0, 2.55, 0])
        tips = [("Write the formula first", "before substituting: it shows your method", TEAL),
                ("Number your equations", "(1), (2): then say “(2) − (1)”", SKY),
                ("Box the final answer", "and answer every part of the question", LAV),
                ("Check in 10 seconds", "put a and d back into one condition", AMBER)]
        rows = VGroup()
        for t, s, c in tips:
            b = card(10.5, 0.95, c)
            txt = VGroup(tx(t, 28, c, BOLD), tx(s, 24, INK)).arrange(RIGHT, buff=0.4).move_to(b)
            if txt.width > 10.0:
                txt.scale_to_fit_width(10.0)
            rows.add(VGroup(b, txt))
        rows.arrange(DOWN, buff=0.22).move_to([0, -0.25, 0])
        lines = ["Some tips for writing these answers. Always write the formula before you substitute. It shows the examiner your method.",
                 "Number your equations, so you can say 'equation two minus equation one'.",
                 "Box your final answer, and make sure you've answered every part.",
                 "And spend ten seconds checking: put {a|ay} and d back into one of the conditions."]
        self.play(FadeIn(hd), run_time=0.4)
        for r, l in zip(rows, lines):
            with self.say(l):
                self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.6)
        self.clear_content(0.5)

        qs = [("Ex 5.2 Q16", "Determine the AP whose 3rd term is 16 and the 7th term exceeds the 5th term by 12.", "a₇ − a₅ = 2d = 12"),
              ("Ex 5.2 Q18", "a₄ + a₈ = 24 and a₆ + a₁₀ = 44. Find the first three terms.", "a + 5d = 12,  a + 7d = 22"),
              ("Ex 5.3 Q3(iv)", "Given a₃ = 15, S₁₀ = 125, find d and a₁₀.", "a + 2d = 15,  2a + 9d = 25"),
              ("Ex 5.3 Q5", "First term 5, last term 45, sum 400. Find n and d.", "400 = n/2 (5 + 45)"),
              ("Ex 5.3 Q8", "Sum of first 51 terms of an AP whose 2nd and 3rd terms are 14 and 18.", "d = 4, a = 10"),
              ("Ex 5.3 Q9", "S₇ = 49 and S₁₇ = 289. Find the sum of the first n terms.", "a + 3d = 7,  a + 8d = 17")]
        practice_board(self, "textbook exercises 5.2 and 5.3: board-style long questions", qs,
                       "Six board-style practice questions from your textbook. Use the playbook. Pause and solve them; the answers come next.", hold=12)
        self.clear_content(0.5)
        hd = tx("Answers", 40, GREEN, BOLD).move_to([0, 2.6, 0])
        ans = [("Q16", "d = 6, a = 4:  4, 10, 16, 22, …"), ("Q18", "d = 5, a = −13:  −13, −8, −3"), ("Q3(iv)", "a = 17, d = −1, a₁₀ = 8"),
               ("Q5", "n = 16,  d = 8/3"), ("Q8", "S₅₁ = 51/2 [20 + 50 × 4] = 5610"), ("Q9", "a = 1, d = 2:  Sₙ = n²")]
        rows = VGroup(*[VGroup(chip(r, PANEL2, 18, AMBER, h=0.5), tx(a, 27, INK, SEMIBOLD)).arrange(RIGHT, buff=0.35) for r, a in ans])
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, -0.2, 0])
        with self.say("Answers. Sixteen: four, ten, sixteen, twenty-two. Eighteen: minus thirteen, minus eight, minus three. Three four: {a|ay} seventeen, d minus one, tenth term eight. Five: sixteen terms, d eight by three. Eight: fifty-six ten. And nine: the sum of the first n terms is n squared."):
            self.play(FadeIn(hd), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.5), run_time=6)
        self.wait(2)
        self.close_part()


# =================================================================== P8 recap
class P8(AceScene):
    part = (8, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Playbook", "translate → simplify → solve for a, d → answer what's asked", TEAL),
                   ("Type A", "conditions on terms: write each with a + (n − 1)d", SKY),
                   ("Type B", "sums: if the last term is known use n/2 (a + l)", LAV),
                   ("Type C/D", "aₙ = Sₙ − Sₙ₋₁;   name terms a − d, a, a + d", AMBER),
                   ("Type E", "last terms: reverse the AP (first = l, d → −d)", CORAL)],
                  ["Recap of the whole chapter's toughest questions.", "The playbook: translate, simplify, solve, and answer what's asked.",
                   "Type A: conditions on terms.", "Type B: conditions on sums. If you know the last term, use n by two into {a|ay} plus l.",
                   "Type C and D: the difference of sums, and naming terms around the middle.",
                   "Type E: for the last terms, reverse the AP."],
                  "CHAPTER 5 COMPLETE", "Arithmetic Progressions: all 6 videos done", "Rewatch any video, then try every practice list",
                  "That completes Arithmetic Progressions. Rewatch any part you found tricky, and work through every practice list. See you in the next chapter!")
