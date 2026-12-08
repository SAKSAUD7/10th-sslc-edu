import sys
sys.path.insert(0, "/tmp/ace/c13")
from p13 import *
from p13 import _QB


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 13  ·  VIDEO 1", "One number for a whole table:", "Mean of Grouped Data",
                  "Welcome to ACE. A table of marks for thirty students is hard to read. The mean squeezes all of it into one number. Today we find the mean of grouped data with the direct method, the method the board asks for most.",
                  ["Mean of a frequency table", "Grouped data and the class mark", "The direct method: Σfx ÷ Σf",
                   "Board 2022 and 2025 three-markers", "Gaps between classes: board 2023", "Practice with answers"],
                  [("First, the mean of a simple frequency table, then grouped data and the class mark.", 2),
                   ("Then the direct method, and three real three-mark board questions.", 2),
                   ("And finally, how to lay out your answer, and practice.", 2)])


# =================================================================== P1 ungrouped
class P1(AceScene):
    part = (1, "Mean of a frequency table")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 1", ["The marks obtained by 30 students of Class X in a Mathematics paper of 100 marks are given below. Find the mean of the marks obtained by the students."], AMBER, y=2.5, size=27)
        show_q(self, g, "Example one. The marks of thirty students in a maths paper are given in a table. Find the mean mark.")
        xs = ["10", "20", "36", "40", "50", "56", "60", "70", "72", "80", "88", "92", "95"]
        fs = ["1", "1", "3", "4", "3", "2", "4", "4", "1", "1", "2", "3", "1"]
        fx = ["10", "20", "108", "160", "150", "112", "240", "280", "72", "80", "176", "276", "95"]
        T = ftable(["marks x"] + xs, [["students f"] + fs, [""] * 14], cw=[1.75] + [0.8] * 13, rh=0.55, size=20)
        T.move_to([0, -0.05, 0])
        with self.say("Each mark x appears f times. Ten marks was scored by one student, thirty-six by three students, and so on."):
            show_table(self, T, 1.0)
        with self.say("Adding thirty-six three times is the same as thirty-six times three. So for each column we multiply: f times x."):
            self.play(FadeIn(cell_text(T, 1, 0, "f × x", AMBER)), run_time=0.3)
            fill_col_h = [cell_text(T, 1, i + 1, v, AMBER, 19) for i, v in enumerate(fx)]
            self.play(LaggedStart(*[FadeIn(t, scale=0.8) for t in fill_col_h], lag_ratio=0.12), run_time=2.2)
        s1 = VGroup(tx("Σf = 30", 32, INK, BOLD), tx("Σfx = 1779", 32, INK, BOLD)).arrange(RIGHT, buff=1.2).move_to([0, -1.4, 0])
        r = eq_row(["Mean  =", frac("Σfx", "Σf", 34, INK), "=", frac("1779", "30", 34, INK), "=", tx("59.3", 38, AMBER, HEAVY)], 34).move_to([0, -2.4, 0])
        with self.say("Add the frequencies: thirty students. Add the products: seventeen seventy-nine. The mean is the total of all marks divided by the number of students: seventeen seventy-nine by thirty, fifty-nine point three."):
            self.play(FadeIn(s1), run_time=0.5)
            self.play(FadeIn(r, shift=UP * 0.2), run_time=0.6)
            self.sfx("correct", -12)
        self.close_part()


# =================================================================== P2 grouped, class mark
class P2(AceScene):
    part = (2, "Grouped data and the class mark")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("The same 30 students, grouped into classes of width 15", 30, INK, BOLD).move_to([0, 2.6, 0])
        T = ftable(["class", "10–25", "25–40", "40–55", "55–70", "70–85", "85–100"], [["students f", "2", "3", "7", "6", "6", "6"]], cw=[2.0] + [1.45] * 6, rh=0.6, size=24)
        T.move_to([0, 1.45, 0])
        with self.say("Real data is usually large, so we group it into classes. Here are the same thirty students, grouped in classes of width fifteen."):
            self.play(FadeIn(hd), run_time=0.4)
            show_table(self, T, 0.8)
        note = tx("A score of 40 goes into 40–55, not 25–40 (an upper limit belongs to the next class).", 22, MUTED).move_to([0, 0.35, 0])
        with self.say("One rule: a student who scored exactly forty goes into the class forty to fifty-five, not twenty-five to forty. The upper limit belongs to the next class."):
            self.play(FadeIn(note), run_time=0.4)
        cm = class_mark(32).move_to([0, -0.75, 0])
        ex = tx("10–25:  (10 + 25) ÷ 2 = 17.5", 30, AMBER, BOLD).move_to([0, -1.9, 0])
        with self.say("Now we don't know each student's exact mark. So we assume the marks in each class are centred at its mid-point, called the class mark. Class mark equals upper limit plus lower limit, divided by two."):
            self.play(FadeIn(cm, scale=0.95), run_time=0.6)
        with self.say("For ten to twenty-five: ten plus twenty-five is thirty-five, divided by two, seventeen point five."):
            self.play(FadeIn(ex), run_time=0.5)
        self.clear_content(0.5)

        g1 = mcq_card("SSLC 2021  ·  Q27  ·  1 mark", ["The formula to find the mid-point of the class interval is"],
                      ["(U − L) ÷ 2", "(U × L) ÷ 3", "(U + L) ÷ 2", "(U + L) ÷ 3"], SKY, y=1.4)
        lab = tx("U = upper limit,  L = lower limit", 22, MUTED).move_to([0, -0.4, 0])
        show_mcq(self, g1, "The board asked this exact idea as a one-marker in twenty twenty-one. The formula for the mid-point of a class interval is?", think=3)
        self.play(FadeIn(lab), run_time=0.3)
        with self.say("Upper limit plus lower limit, divided by two. Option C."):
            mark_option(self, g1, 2, True)
        self.wait(0.6)
        self.clear_content(0.5)

        T = ftable(["class", "f", "class mark x", "f × x"],
                   [["10–25", "2", "17.5", "35"], ["25–40", "3", "32.5", "97.5"], ["40–55", "7", "47.5", "332.5"],
                    ["55–70", "6", "62.5", "375"], ["70–85", "6", "77.5", "465"], ["85–100", "6", "92.5", "555"]],
                   cw=[1.6, 0.9, 1.9, 1.5], rh=0.46, size=22, total=["Total", "30", "", "1860"])
        T.move_to([-2.6, -0.05, 0])
        for r in range(6):
            for c in (2, 3):
                T.cells[r][c][1].set_opacity(0)
        T.cells[6][1][1].set_opacity(0)
        T.cells[6][3][1].set_opacity(0)
        with self.say("Now build the table. Class, frequency, class mark, and f times x."):
            show_table(self, T, 0.8)
        with self.say("Class marks: seventeen point five, thirty-two point five, and so on, going up by fifteen each time."):
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(6)], lag_ratio=0.2), run_time=1.6)
        with self.say("Multiply each frequency by its class mark."):
            self.play(LaggedStart(*[T.cells[r][3][1].animate.set_opacity(1) for r in range(6)], lag_ratio=0.2), run_time=1.6)
        with self.say("Totals: thirty students, and eighteen sixty."):
            self.play(T.cells[6][1][1].animate.set_opacity(1), T.cells[6][3][1].animate.set_opacity(1), run_time=0.5)
        f = mean_direct(32).move_to([3.7, 1.0, 0])
        r = eq_row(["=", frac("1860", "30", 34, INK), "=", tx("62", 40, AMBER, HEAVY)], 34).move_to([3.7, -0.3, 0])
        nm = tx("Direct Method", 26, TEAL, BOLD).move_to([3.7, 2.0, 0])
        with self.say("The mean is sigma f x over sigma f: eighteen sixty by thirty, sixty-two. This is called the direct method."):
            self.play(FadeIn(nm), FadeIn(f), run_time=0.5)
            self.play(FadeIn(r), run_time=0.5)
            self.sfx("chime", -12)
        why = VGroup(tx("Ungrouped: 59.3 (exact)", 24, MUTED, SEMIBOLD), tx("Grouped: 62 (approximate)", 24, MUTED, SEMIBOLD)).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([3.7, -1.6, 0])
        with self.say("Why sixty-two and not fifty-nine point three? Because we assumed every mark sits at its class mark. Fifty-nine point three is exact; sixty-two is an approximation, and that's fine for grouped data."):
            self.play(FadeIn(why), run_time=0.5)
        self.close_part()


# =================================================================== P3 board 2021 Q24, 2022 Q29
class P3(AceScene):
    part = (3, "Board: the direct method")

    def construct(self):
        self.backdrop()
        self.open_part()
        g1 = mcq_card("SSLC 2021  ·  Q24  ·  1 mark", ["The mean of the following scores is:  1, 3, 5, 7"], ["16", "5", "1.6", "4"], AMBER, y=1.2)
        show_mcq(self, g1, "A quick warm-up from twenty twenty-one. The mean of one, three, five and seven is?", think=4)
        s = tx("(1 + 3 + 5 + 7) ÷ 4 = 16 ÷ 4 = 4", 32, INK, BOLD).move_to([0, -0.7, 0])
        with self.say("Add them: sixteen. Four scores, so divide by four: four. Option D. Sixteen is the trap: that's the total, not the mean."):
            self.play(FadeIn(s), run_time=0.5)
            mark_option(self, g1, 3, True)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("SSLC 2022  ·  Q29  ·  3 marks", ["Find the mean for the following grouped data by Direct method:  Class-interval 10–20, 20–30, 30–40, 40–50, 50–60;  Frequency 2, 3, 5, 7, 3."], CORAL, y=2.5, size=27)
        show_q(self, g, "Now a full three-marker. Twenty twenty-two, question twenty-nine. Find the mean by the direct method. Classes ten to twenty up to fifty to sixty, with frequencies two, three, five, seven, three.", think=8)
        T = ftable(["class", "f", "x", "f × x"],
                   [["10–20", "2", "15", "30"], ["20–30", "3", "25", "75"], ["30–40", "5", "35", "175"], ["40–50", "7", "45", "315"], ["50–60", "3", "55", "165"]],
                   cw=[1.6, 0.9, 1.1, 1.4], rh=0.46, size=23, total=["Total", "20", "", "760"])
        T.move_to([-3.2, -0.9, 0])
        for r in range(5):
            for c in (2, 3):
                T.cells[r][c][1].set_opacity(0)
        for c in (1, 3):
            T.cells[5][c][1].set_opacity(0)
        with self.say("Draw the table with four columns."):
            show_table(self, T, 0.7)
        with self.say("Class marks: fifteen, twenty-five, thirty-five, forty-five, fifty-five."):
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(5)], lag_ratio=0.2), run_time=1.3)
        with self.say("Products: thirty, seventy-five, one seventy-five, three fifteen, one sixty-five."):
            self.play(LaggedStart(*[T.cells[r][3][1].animate.set_opacity(1) for r in range(5)], lag_ratio=0.25), run_time=1.6)
        with self.say("Sigma f is twenty. Sigma f x is seven sixty."):
            self.play(T.cells[5][1][1].animate.set_opacity(1), T.cells[5][3][1].animate.set_opacity(1), run_time=0.5)
        f = mean_direct(30).move_to([3.2, 0.2, 0])
        r = eq_row(["=", frac("760", "20", 32, INK), "=", tx("38", 40, AMBER, HEAVY)], 32).move_to([3.2, -1.0, 0])
        with self.say("Mean equals seven sixty by twenty: thirty-eight."):
            self.play(FadeIn(f), run_time=0.4)
            self.play(FadeIn(r), run_time=0.5)
            self.sfx("correct", -12)
        self.play(FadeIn(self.note("Typical step marking: x column 1, fx column and totals 1, answer 1. The official key may differ.", MUTED, y=-3.0, size=18)), run_time=0.4)
        self.wait(1.5)
        self.close_part()


# =================================================================== P4 2025 Q30, 2023 Q27
class P4(AceScene):
    part = (4, "Board 2025, and gaps between classes")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2025  ·  Exam-1  ·  Q30  ·  3 marks", ["Find the mean for the following data:  Class-interval 10–20, 20–30, 30–40, 40–50, 50–60;  Frequency 2, 3, 6, 5, 4."], AMBER, y=2.5, size=27)
        show_q(self, g, "Twenty twenty-five, question thirty. The same classes as twenty twenty-two, but different frequencies: two, three, six, five, four. Pause and try it yourself first.", think=10)
        T = ftable(["class", "f", "x", "f × x"],
                   [["10–20", "2", "15", "30"], ["20–30", "3", "25", "75"], ["30–40", "6", "35", "210"], ["40–50", "5", "45", "225"], ["50–60", "4", "55", "220"]],
                   cw=[1.6, 0.9, 1.1, 1.4], rh=0.46, size=23, total=["Total", "20", "", "760"])
        T.move_to([-3.2, -0.9, 0])
        with self.say("Same class marks. Products: thirty, seventy-five, two ten, two twenty-five, two twenty. Totals: twenty and seven sixty."):
            show_table(self, T, 1.5)
        r = eq_row(["Mean  =", frac("760", "20", 32, INK), "=", tx("38", 40, AMBER, HEAVY)], 32).move_to([3.2, -0.4, 0])
        with self.say("Seven sixty by twenty: thirty-eight again! Different frequencies, same total by coincidence. But don't count on that: always do the full table."):
            self.play(FadeIn(r), run_time=0.5)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        g = q_card("SSLC 2023  ·  Q27  ·  3 marks", ["Find the mean for the following data:  Class-interval 1–5, 6–10, 11–15, 16–20, 21–25;  Frequency 4, 3, 2, 1, 5."], LAV, y=2.5, size=27)
        show_q(self, g, "Twenty twenty-three, question twenty-seven. Look closely at the classes: one to five, six to ten, eleven to fifteen. There are gaps between them.", think=5)
        T = ftable(["class", "f", "x", "f × x"],
                   [["1–5", "4", "3", "12"], ["6–10", "3", "8", "24"], ["11–15", "2", "13", "26"], ["16–20", "1", "18", "18"], ["21–25", "5", "23", "115"]],
                   cw=[1.6, 0.9, 1.1, 1.4], rh=0.46, size=23, total=["Total", "15", "", "195"])
        T.move_to([-3.2, -0.9, 0])
        for r in range(5):
            for c in (2, 3):
                T.cells[r][c][1].set_opacity(0)
        with self.say("For the mean, gaps don't matter. Just use the class mark of each class as given. One plus five over two is three. Six plus ten over two is eight. Then thirteen, eighteen, twenty-three."):
            show_table(self, T, 0.7)
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(5)], lag_ratio=0.2), run_time=1.3)
        with self.say("Products: twelve, twenty-four, twenty-six, eighteen, one fifteen. Total one ninety-five, and sigma f is fifteen."):
            self.play(LaggedStart(*[T.cells[r][3][1].animate.set_opacity(1) for r in range(5)], lag_ratio=0.2), run_time=1.3)
        r = eq_row(["Mean  =", frac("195", "15", 32, INK), "=", tx("13", 40, AMBER, HEAVY)], 32).move_to([3.2, -0.4, 0])
        n = VGroup(tx("(Mode and median need continuous", 20, MUTED), tx("classes; the mean doesn't.)", 20, MUTED)).arrange(DOWN, buff=0.08).move_to([3.4, -1.5, 0])
        with self.say("One ninety-five by fifteen: thirteen. Remember: for the mode and median we'll need to close the gaps, but for the mean we don't."):
            self.play(FadeIn(r), run_time=0.5)
            self.play(FadeIn(n), run_time=0.4)
            self.sfx("correct", -12)
        self.close_part()


# =================================================================== P5 layout + Ex 13.1 Q1
class P5(AceScene):
    part = (5, "Lay out your answer")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 13.1  ·  Q1", ["Number of plants in 20 houses:  0–2, 2–4, 4–6, 6–8, 8–10, 10–12, 12–14;  Number of houses 1, 2, 1, 5, 6, 2, 3. Find the mean number of plants per house. Which method did you use, and why?"], SKY, y=2.5, size=26)
        show_q(self, g, "Exercise thirteen point one, question one. Plants in twenty houses. Find the mean, and say which method you used and why.", think=6)
        T = ftable(["class", "f", "x", "f × x"],
                   [["0–2", "1", "1", "1"], ["2–4", "2", "3", "6"], ["4–6", "1", "5", "5"], ["6–8", "5", "7", "35"], ["8–10", "6", "9", "54"], ["10–12", "2", "11", "22"], ["12–14", "3", "13", "39"]],
                   cw=[1.5, 0.8, 0.9, 1.2], rh=0.37, size=20, total=["Total", "20", "", "162"])
        T.move_to([-3.6, -0.95, 0])
        with self.say("Class marks one, three, five and so on. Products, and totals: twenty houses, one sixty-two plants."):
            show_table(self, T, 1.5)
        r = eq_row(["Mean  =", frac("162", "20", 30, INK), "=", tx("8.1", 38, AMBER, HEAVY)], 30).move_to([2.8, 0.0, 0])
        why = tx("Direct method: the numbers are small,\nso the products are easy.", 24, SKY, SEMIBOLD).move_to([2.8, -1.3, 0])
        with self.say("One sixty-two by twenty: eight point one plants per house. Which method? The direct method, because the class marks and frequencies are small, so the products are easy."):
            self.play(FadeIn(r), run_time=0.5)
            self.play(FadeIn(why), run_time=0.5)
        self.clear_content(0.5)

        hd = tx("How to write it in the exam", 38, INK, BOLD).move_to([0, 2.5, 0])
        steps = [("1", "Draw 4 columns:  class  ·  f  ·  x  ·  fx", TEAL),
                 ("2", "x = (upper + lower) ÷ 2  for each class", SKY),
                 ("3", "Multiply, then write Σf and Σfx in a total row", LAV),
                 ("4", "Write the formula:  Mean = Σfx ÷ Σf", AMBER),
                 ("5", "Substitute, divide, and box the answer", GREEN)]
        rows = VGroup(*[VGroup(chip(n, c, 22), tx(t, 28, INK, SEMIBOLD)).arrange(RIGHT, buff=0.3) for n, t, c in steps]).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -0.2, 0])
        lines = ["Here's how to write it in the exam.", "Draw four columns: class, f, x and f x.", "Work out each class mark.",
                 "Multiply, and write the totals in a total row.", "Write the formula before you substitute.", "Then divide, and box your answer."]
        with self.say(lines[0]):
            self.play(FadeIn(hd), run_time=0.4)
        for rw, l in zip(rows, lines[1:]):
            with self.say(l):
                self.play(FadeIn(rw, shift=RIGHT * 0.2), run_time=0.4)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 13.1 Q9", "Literacy rate 45–55 … 85–95 (width 10); cities 3, 10, 11, 8, 3. Mean?", "x = 50, 60, …, 90"),
              ("Ex 13.1 Q6", "Expenditure 100–150 … 300–350; households 4, 5, 12, 2, 2. Mean?", "Σf = 25"),
              ("Ex 13.1 Q8", "Days 0–6, 6–10, 10–14, 14–20, 20–28, 28–38, 38–40; students 11, 10, 7, 4, 4, 3, 1", "unequal classes: x = 3, 8, 12, …"),
              ("SSLC 2024 Q26", "Classes 2–6, 7–11, 12–16, 17–21, 22–26; f 2, 4, 5, 3, 1. Mean?", "x = 4, 9, 14, …"),
              ("Model", "Classes 0–20, 20–40, 40–60, 60–80, 80–100; f 5, 8, 12, 10, 5. Mean?", "Σf = 40")]
        practice_board(self, "textbook + board + ACE model", qs,
                       "Five practice questions: three from your textbook, one from the twenty twenty-four board paper, and one ACE model question. Pause and solve with the direct method. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("Q9", "2430 ÷ 35 = 69.43 %"), ("Q6", "5275 ÷ 25 = 211"), ("Q8", "499 ÷ 40 = 12.48 days"),
                           ("2024", "195 ÷ 15 = 13"), ("Model", "2040 ÷ 40 = 51")],
                    "Answers. Sixty-nine point four three percent. Two hundred eleven rupees. Twelve point four eight days. Thirteen. And fifty-one.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Class mark", "x = (upper limit + lower limit) ÷ 2", SKY),
                   ("Direct method", "Mean = Σfx ÷ Σf", TEAL),
                   ("Table", "class · f · x · fx, with a total row", LAV),
                   ("Gaps", "for the mean, use classes as given", AMBER),
                   ("Approximate", "grouped mean assumes values sit at class marks", MUTED)],
                  ["Quick recap.", "The class mark is upper plus lower, over two.", "The direct method: sigma f x over sigma f.",
                   "Build the table with a total row.", "For the mean, use the classes as given, even with gaps.",
                   "And the grouped mean is an approximation."],
                  "NEXT VIDEO", "Ch 13 · Video 2:  Assumed Mean and Step-Deviation", "Shortcuts when the numbers get big",
                  "Next time: two shortcuts for when the numbers get big. The assumed mean and the step-deviation methods. See you there!")
