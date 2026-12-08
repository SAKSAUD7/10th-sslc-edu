import sys
sys.path.insert(0, "/tmp/ace/c13")
from p13 import *
from p13 import _QB


def reveal_cols(scene, T, cols, nrows, line, rt=1.4):
    with scene.say(line):
        scene.play(LaggedStart(*[T.cells[r][c][1].animate.set_opacity(1) for c in cols for r in range(nrows)], lag_ratio=0.08), run_time=rt)


def hide(T, cols, rows):
    for r in rows:
        for c in cols:
            T.cells[r][c][1].set_opacity(0)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 13  ·  VIDEO 2", "Shortcuts for big numbers:", "Assumed Mean and Step-Deviation",
                  "Welcome back to ACE. When class marks are big, multiplying f times x gets slow and error-prone. Today we learn two shortcuts that give exactly the same mean with much smaller numbers.",
                  ["Assumed mean: shift the numbers", "Step-deviation: shrink them too", "Textbook Example 2: all three methods",
                   "Board 2026 and 2024 three-markers", "Unequal classes, and a missing frequency", "Practice with answers"],
                  [("First, the assumed mean method, then the step-deviation method.", 2),
                   ("Then the textbook's example solved all three ways, and two board questions.", 2),
                   ("And finally, unequal classes, a missing frequency, and practice.", 2)])


# =================================================================== P1 assumed mean
class P1(AceScene):
    part = (1, "Assumed mean method")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Same 30 students as Video 1:  direct method gave 62", 28, MUTED, SEMIBOLD).move_to([0, 2.65, 0])
        T = ftable(["class", "f", "x", "d = x − 47.5", "f × d"],
                   [["10–25", "2", "17.5", "−30", "−60"], ["25–40", "3", "32.5", "−15", "−45"], ["40–55", "7", "47.5", "0", "0"],
                    ["55–70", "6", "62.5", "15", "90"], ["70–85", "6", "77.5", "30", "180"], ["85–100", "6", "92.5", "45", "270"]],
                   cw=[1.4, 0.8, 1.1, 2.0, 1.2], rh=0.44, size=22, total=["Total", "30", "", "", "435"])
        T.move_to([-2.4, -0.25, 0])
        hide(T, (3, 4), range(6))
        hide(T, (4,), [6])
        with self.say("Remember the thirty students from video one? The direct method gave sixty-two. Products like seven times forty-seven point five are slow. Let's make the numbers smaller."):
            self.play(FadeIn(hd), run_time=0.4)
            show_table(self, T, 0.8)
        a_box = SurroundingRectangle(T.cells[2][2], color=AMBER, buff=0.04, stroke_width=4)
        with self.say("Step one: choose an assumed mean, a. Pick a class mark near the middle. Let's take a equals forty-seven point five."):
            self.play(Create(a_box), run_time=0.5)
        reveal_cols(self, T, [3], 6, "Step two: subtract a from every class mark. These are the deviations, d. Minus thirty, minus fifteen, zero, fifteen, thirty, forty-five. Much smaller!")
        reveal_cols(self, T, [4], 6, "Step three: multiply each d by its frequency. Minus sixty, minus forty-five, zero, ninety, one eighty, two seventy.")
        with self.say("Add them: four thirty-five."):
            self.play(T.cells[6][4][1].animate.set_opacity(1), run_time=0.4)
        f = mean_assumed(28).move_to([3.9, 1.0, 0])
        r = eq_row(["= 47.5 +", frac("435", "30", 28, INK)], 28).move_to([3.9, -0.15, 0])
        r2 = eq_row(["= 47.5 + 14.5 =", tx("62", 36, AMBER, HEAVY)], 28).move_to([3.9, -1.15, 0])
        with self.say("Then the mean is a plus sigma f d over sigma f. Forty-seven point five, plus four thirty-five by thirty, which is fourteen point five. Sixty-two. Exactly the same answer."):
            self.play(FadeIn(f), run_time=0.5)
            self.play(FadeIn(r), run_time=0.4)
            self.play(FadeIn(r2), run_time=0.4)
            self.sfx("correct", -12)
        why = tx("Why it works: shifting every x by a shifts the mean by a.", 22, SKY, SEMIBOLD).move_to([0, -2.7, 0])
        with self.say("Why does it work? If you subtract a from every value, the mean also drops by a. So we add a back at the end."):
            self.play(FadeIn(why), run_time=0.4)
        self.close_part()


# =================================================================== P2 step deviation
class P2(AceScene):
    part = (2, "Step-deviation method")

    def construct(self):
        self.backdrop()
        self.open_part()
        T = ftable(["class", "f", "d", "u = d ÷ 15", "f × u"],
                   [["10–25", "2", "−30", "−2", "−4"], ["25–40", "3", "−15", "−1", "−3"], ["40–55", "7", "0", "0", "0"],
                    ["55–70", "6", "15", "1", "6"], ["70–85", "6", "30", "2", "12"], ["85–100", "6", "45", "3", "18"]],
                   cw=[1.4, 0.8, 1.0, 1.9, 1.2], rh=0.44, size=22, total=["Total", "30", "", "", "29"])
        T.move_to([-2.5, 0.15, 0])
        hide(T, (3, 4), range(6))
        hide(T, (4,), [6])
        with self.say("Look at the deviations again: minus thirty, minus fifteen, zero, fifteen, thirty, forty-five. They're all multiples of fifteen, the class size."):
            show_table(self, T, 0.8)
        reveal_cols(self, T, [3], 6, "So divide each one by the class size h, fifteen. We call these u: minus two, minus one, zero, one, two, three. Tiny numbers!")
        reveal_cols(self, T, [4], 6, "Multiply by f: minus four, minus three, zero, six, twelve, eighteen.")
        with self.say("Sigma f u is twenty-nine."):
            self.play(T.cells[6][4][1].animate.set_opacity(1), run_time=0.4)
        f = mean_step(26).move_to([3.9, 1.3, 0])
        r = eq_row(["= 47.5 +", frac("29", "30", 26, INK), "× 15"], 26).move_to([3.9, 0.2, 0])
        r2 = eq_row(["= 47.5 + 14.5 =", tx("62", 36, AMBER, HEAVY)], 26).move_to([3.9, -0.8, 0])
        with self.say("Since we divided by h, we multiply by h at the end. Mean equals a plus sigma f u over sigma f, times h. Forty-seven point five, plus twenty-nine thirtieths times fifteen. Again, sixty-two!"):
            self.play(FadeIn(f), run_time=0.5)
            self.play(FadeIn(r), run_time=0.4)
            self.play(FadeIn(r2), run_time=0.4)
            self.sfx("chime", -12)
        pts = VGroup(tx("• Same mean by all three methods", 22, INK, SEMIBOLD),
                     tx("• Any class mark can be a", 22, INK, SEMIBOLD),
                     tx("• Step-deviation: when all d share a factor", 22, INK, SEMIBOLD)).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        if pts.width > 5.9:
            pts.scale_to_fit_width(5.9)
        pts.move_to([3.95, -2.05, 0])
        with self.say("Three facts. All three methods give the same mean. You can choose any class mark as a. And step-deviation works best when all the deviations share a common factor."):
            self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.4), run_time=1.5)
        self.close_part()


# =================================================================== P3 Example 2
class P3(AceScene):
    part = (3, "Example 2: all three methods")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 2", ["Female teachers (%) in rural primary schools:  15–25, 25–35, …, 75–85;  number of States/U.T. 6, 11, 7, 4, 4, 2, 1.  Find the mean by all three methods."], AMBER, y=2.6, size=24)
        show_q(self, g, "Example two. The percentage of female teachers in rural primary schools, across states and union territories. Find the mean by all three methods.", think=3)
        T = ftable(["class", "f", "x", "d = x − 50", "u = d ÷ 10", "fx", "fd", "fu"],
                   [["15–25", "6", "20", "−30", "−3", "120", "−180", "−18"], ["25–35", "11", "30", "−20", "−2", "330", "−220", "−22"],
                    ["35–45", "7", "40", "−10", "−1", "280", "−70", "−7"], ["45–55", "4", "50", "0", "0", "200", "0", "0"],
                    ["55–65", "4", "60", "10", "1", "240", "40", "4"], ["65–75", "2", "70", "20", "2", "140", "40", "4"], ["75–85", "1", "80", "30", "3", "80", "30", "3"]],
                   cw=[1.2, 0.7, 0.7, 1.55, 1.55, 0.9, 0.9, 0.8], rh=0.34, size=19, total=["Total", "35", "", "", "", "1390", "−360", "−36"])
        T.move_to([-2.45, -1.15, 0])
        hide(T, (2, 3, 4, 5, 6, 7), range(7))
        hide(T, (5, 6, 7), [7])
        with self.say("Here's the full table. Class marks twenty, thirty, up to eighty. We take a equals fifty and h equals ten."):
            show_table(self, T, 0.8)
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(7)], lag_ratio=0.1), run_time=0.8)
        reveal_cols(self, T, [3, 4], 7, "Deviations from fifty: minus thirty up to thirty. Divide by ten for u: minus three up to three.", 1.8)
        reveal_cols(self, T, [5, 6, 7], 7, "Then the three product columns, f x, f d and f u.", 2.0)
        with self.say("Totals: thirteen ninety, minus three sixty, and minus thirty-six."):
            self.play(*[T.cells[7][c][1].animate.set_opacity(1) for c in (5, 6, 7)], run_time=0.5)
        def blk(a, b):
            return VGroup(tx(a, 20, SKY, SEMIBOLD), tx(b, 24, INK, BOLD)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        res = VGroup(blk("Direct", "1390 ÷ 35 = 39.71"), blk("Assumed mean", "50 + (−360 ÷ 35) = 39.71"),
                     blk("Step-deviation", "50 + (−36 ÷ 35) × 10 = 39.71")).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        if res.width > 4.6:
            res.scale_to_fit_width(4.6)
        res.move_to([4.55, -1.15, 0])
        with self.say("Direct method: thirteen ninety by thirty-five, thirty-nine point seven one. Assumed mean: fifty plus minus three sixty by thirty-five, thirty-nine point seven one. Step-deviation: fifty plus minus thirty-six by thirty-five, times ten. Thirty-nine point seven one. All three agree."):
            for rr in res:
                self.play(FadeIn(rr, shift=LEFT * 0.2), run_time=0.5)
            self.sfx("correct", -12)
        self.close_part()


# =================================================================== P4 board 2026, 2024
class P4(AceScene):
    part = (4, "Board 2026 and 2024")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2026  ·  Exam-1  ·  Q28  ·  3 marks", ["Find the mean for the following data:  Class-interval 0–10, 10–20, 20–30, 30–40, 40–50;  Frequency 4, 9, 15, 14, 8."], CORAL, y=2.5, size=27)
        show_q(self, g, "The newest board question. Twenty twenty-six, question twenty-eight. Frequencies four, nine, fifteen, fourteen, eight. The board says 'find the mean', so any method is fine. Let's use step-deviation.", think=8)
        T = ftable(["class", "f", "x", "u = (x − 25) ÷ 10", "f × u"],
                   [["0–10", "4", "5", "−2", "−8"], ["10–20", "9", "15", "−1", "−9"], ["20–30", "15", "25", "0", "0"], ["30–40", "14", "35", "1", "14"], ["40–50", "8", "45", "2", "16"]],
                   cw=[1.3, 0.8, 0.8, 2.6, 1.1], rh=0.44, size=22, total=["Total", "50", "", "", "13"])
        T.move_to([-2.85, -0.75, 0])
        hide(T, (3, 4), range(5))
        hide(T, (4,), [5])
        with self.say("Class marks five to forty-five. Take a equals twenty-five, h equals ten."):
            show_table(self, T, 0.7)
        reveal_cols(self, T, [3, 4], 5, "u goes minus two, minus one, zero, one, two. Times f: minus eight, minus nine, zero, fourteen, sixteen.", 1.8)
        with self.say("Sigma f u: thirteen. Sigma f: fifty."):
            self.play(T.cells[5][4][1].animate.set_opacity(1), run_time=0.4)
        r = eq_row(["Mean = 25 +", frac("13", "50", 28, INK), "× 10"], 28).move_to([3.7, 0.2, 0])
        r2 = eq_row(["= 25 + 2.6 =", tx("27.6", 36, AMBER, HEAVY)], 28).move_to([3.7, -0.9, 0])
        chk = tx("Check (direct): 1380 ÷ 50 = 27.6", 22, SKY, SEMIBOLD).move_to([3.7, -1.9, 0])
        with self.say("Mean equals twenty-five plus thirteen fiftieths times ten. Twenty-five plus two point six: twenty-seven point six. And the direct method gives thirteen eighty by fifty, the same."):
            self.play(FadeIn(r), run_time=0.4)
            self.play(FadeIn(r2), run_time=0.4)
            self.play(FadeIn(chk), run_time=0.4)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        g = q_card("SSLC 2024  ·  Exam-1  ·  Q26  ·  3 marks", ["Find the mean for the following data:  Class-interval 2–6, 7–11, 12–16, 17–21, 22–26;  Frequency 2, 4, 5, 3, 1."], LAV, y=2.5, size=27)
        show_q(self, g, "Twenty twenty-four, question twenty-six. Classes with gaps again: two to six, seven to eleven. You had this one as practice in video one. Let's check it with the assumed mean.", think=4)
        T = ftable(["class", "f", "x", "d = x − 14", "f × d"],
                   [["2–6", "2", "4", "−10", "−20"], ["7–11", "4", "9", "−5", "−20"], ["12–16", "5", "14", "0", "0"], ["17–21", "3", "19", "5", "15"], ["22–26", "1", "24", "10", "10"]],
                   cw=[1.3, 0.8, 0.8, 1.9, 1.1], rh=0.44, size=22, total=["Total", "15", "", "", "−15"])
        T.move_to([-3.2, -0.75, 0])
        with self.say("Class marks four, nine, fourteen, nineteen, twenty-four. Take a equals fourteen. Deviations minus ten to ten, and f d adds to minus fifteen."):
            show_table(self, T, 1.5)
        r = eq_row(["Mean = 14 +", frac("−15", "15", 28, INK), "= 14 − 1 =", tx("13", 36, AMBER, HEAVY)], 28).move_to([3.0, -0.3, 0])
        with self.say("Mean equals fourteen plus minus fifteen over fifteen. Fourteen minus one: thirteen."):
            self.play(FadeIn(r), run_time=0.5)
            self.sfx("correct", -12)
        self.play(FadeIn(self.note("Typical step marking: table 1, totals 1, formula + answer 1. The official key may differ.", MUTED, y=-2.75, size=18)), run_time=0.4)
        self.wait(1.5)
        self.close_part()


# =================================================================== P5 Example 3, missing f
class P5(AceScene):
    part = (5, "Unequal classes and a missing frequency")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 3", ["Wickets taken by bowlers in one-day cricket: 20–60, 60–100, 100–150, 150–250, 250–350, 350–450;  Number of bowlers 7, 5, 16, 12, 2, 3. Find the mean number of wickets."], AMBER, y=2.5, size=26)
        show_q(self, g, "Example three. Wickets taken by bowlers. Notice the classes have different widths: forty, fifty, a hundred.", think=3)
        T = ftable(["class", "f", "x", "u = (x − 200) ÷ 20", "f × u"],
                   [["20–60", "7", "40", "−8", "−56"], ["60–100", "5", "80", "−6", "−30"], ["100–150", "16", "125", "−3.75", "−60"],
                    ["150–250", "12", "200", "0", "0"], ["250–350", "2", "300", "5", "10"], ["350–450", "3", "400", "10", "30"]],
                   cw=[1.5, 0.7, 0.8, 2.7, 1.0], rh=0.4, size=21, total=["Total", "45", "", "", "−106"])
        T.move_to([-2.6, -0.85, 0])
        with self.say("With unequal classes there's no single class size. But we can still use step-deviation: the textbook takes a equals two hundred and h equals twenty, a number that divides the deviations."):
            show_table(self, T, 1.5)
        r = eq_row(["Mean = 200 +", frac("−106", "45", 26, INK), "× 20"], 26).move_to([4.1, -0.2, 0])
        r2 = tx("= 200 − 47.11 = 152.89", 26, AMBER, BOLD).move_to([4.1, -1.2, 0])
        with self.say("Sigma f u is minus one hundred six. Mean equals two hundred plus minus one-oh-six by forty-five, times twenty. That's one fifty-two point eight nine wickets."):
            self.play(FadeIn(r), run_time=0.4)
            self.play(FadeIn(r2), run_time=0.4)
        self.clear_content(0.5)

        g = q_card("Textbook  Exercise 13.1  ·  Q3", ["Daily pocket allowance (₹): 11–13, 13–15, 15–17, 17–19, 19–21, 21–23, 23–25;  Number of children 7, 6, 9, 13, f, 5, 4. The mean pocket allowance is ₹18. Find the missing frequency f."], SKY, y=2.5, size=26)
        show_q(self, g, "Exercise thirteen point one, question three. The mean pocket allowance is eighteen rupees, but one frequency is missing. Find f.", think=6)
        lines = ["x = 12, 14, 16, 18, 20, 22, 24", "Σf = 44 + f,    Σfx = 752 + 20f", "Mean = Σfx ÷ Σf:   18 = (752 + 20f) ÷ (44 + f)",
                 "792 + 18f = 752 + 20f   →   2f = 40", "f = 20"]
        narr = ["Class marks: twelve, fourteen, up to twenty-four.", "Sigma f is forty-four plus f. Sigma f x is seven fifty-two plus twenty f.",
                "Use the formula with the mean equal to eighteen.", "Cross-multiply: seven ninety-two plus eighteen f equals seven fifty-two plus twenty f. So two f is forty.",
                "f equals twenty. Missing-value questions are just the formula, worked backwards."]
        solve_block(self, lines, narr, x=-6.0, y=0.6, size=28)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 13.1 Q2", "Daily wages 500–520 … 580–600; workers 12, 14, 8, 6, 10. Mean?", "a = 550, h = 20"),
              ("Ex 13.1 Q4", "Heartbeats 65–68 … 83–86; women 2, 4, 3, 8, 7, 4, 2. Mean?", "a = 75.5, h = 3"),
              ("Ex 13.1 Q5", "Mangoes 50–52, 53–55, 56–58, 59–61, 62–64; boxes 15, 110, 135, 115, 25. Mean?", "a = 57, h = 3"),
              ("Ex 13.1 Q7", "SO₂ 0.00–0.04 … 0.20–0.24; frequency 4, 9, 9, 2, 4, 2. Mean?", "x = 0.02, 0.06, …"),
              ("Model", "Classes 100–120 … 180–200; f 3, 7, 12, 5, 3. Mean (step-deviation)?", "a = 150, h = 20")]
        practice_board(self, "textbook exercise 13.1 + ACE model", qs,
                       "Five practice questions. Use step-deviation where the numbers are big. Pause and solve. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("Q2", "550 + 20 × (−12 ÷ 50) = ₹545.20"), ("Q4", "75.5 + 3 × (4 ÷ 30) = 75.9"), ("Q5", "57 + 3 × (25 ÷ 400) = 57.19"),
                           ("Q7", "2.96 ÷ 30 = 0.099 ppm"), ("Model", "150 + 20 × (−2 ÷ 30) = 148.67")],
                    "Answers. Five hundred forty-five rupees twenty. Seventy-five point nine. Fifty-seven point one nine mangoes. Zero point zero nine nine ppm. And one forty-eight point six seven.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Assumed mean", "Mean = a + Σfd ÷ Σf,   d = x − a", TEAL),
                   ("Step-deviation", "Mean = a + (Σfu ÷ Σf) × h,   u = (x − a) ÷ h", SKY),
                   ("Same answer", "all three methods agree; any a works", LAV),
                   ("Unequal classes", "pick h that divides every d", AMBER),
                   ("Missing f", "write the formula, then solve for f", GREEN)],
                  ["Quick recap.", "Assumed mean: a plus sigma f d over sigma f.", "Step-deviation: a plus sigma f u over sigma f, times h.",
                   "All three methods give the same mean.", "For unequal classes, choose an h that divides every deviation.",
                   "And for a missing frequency, write the formula and solve."],
                  "NEXT VIDEO", "Ch 13 · Video 3:  Mode of Grouped Data", "The most common value, and the board's favourite 3-marker",
                  "Next time: the mode of grouped data, the topic that has come in every paper since twenty nineteen. See you there!")
