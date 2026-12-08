import sys
sys.path.insert(0, "/tmp/ace/c13")
from p13 import *
from p13 import _QB


def cf_table(classes, fs, x=-3.6, y=-0.9, rh=0.42, size=22, show_cf=False):
    cfs, s = [], 0
    for f in fs:
        s += int(f)
        cfs.append(str(s))
    T = ftable(["class", "f", "cf"], [[c, f, k] for c, f, k in zip(classes, fs, cfs)], cw=[1.7, 0.9, 1.1], rh=rh, size=size)
    T.move_to([x, 0, 0]).shift(UP * (y - T.get_top()[1]))
    if not show_cf:
        for r in range(len(fs)):
            T.cells[r][2][1].set_opacity(0)
    return T, cfs


def reveal_cf(scene, T, n, line):
    with scene.say(line):
        scene.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(n)], lag_ratio=0.25), run_time=0.4 * n)


def median_lines(scene, l, n2, cf, f, h, ans, narr, x=0.3, y=0.9, size=28, mid=None):
    vals = tx(f"l = {l},  n/2 = {n2},  cf = {cf},  f = {f},  h = {h}", size - 2, INK, SEMIBOLD)
    sub = eq_row([f"Median = {l} +", frac(f"{n2} − {cf}", f"{f}", size, INK), f"× {h}"], size)
    res = eq_row(["=", tx(mid, size, INK, BOLD) if mid else tx("", 4), "=", tx(ans, size + 6, AMBER, HEAVY)] if mid else ["=", tx(ans, size + 6, AMBER, HEAVY)], size)
    col = VGroup(vals, sub, res).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
    col.align_to([x, 0, 0], LEFT).shift(UP * (y - col.get_top()[1]))
    for m, nn in zip(col, narr):
        with scene.say(nn):
            scene.play(FadeIn(m, shift=UP * 0.15), run_time=0.5)
    scene.sfx("correct", -12)
    return col


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 13  ·  VIDEO 4", "The middle value:", "Median of Grouped Data",
                  "Welcome back to ACE. The median splits the data into two halves: half below, half above. For grouped data we need one new tool, cumulative frequency, and one formula.",
                  ["Median of plain data", "Cumulative frequency, less than and more than", "The median class",
                   "The median formula", "Example 7: a less-than table", "Board 2020, 2025 and 2019"],
                  [("First, the median of simple data, then cumulative frequency and the median class.", 3),
                   ("Then the formula, the textbook's example, and three board three-markers.", 3)])


# =================================================================== P1 plain median
class P1(AceScene):
    part = (1, "Median of plain data")

    def construct(self):
        self.backdrop()
        self.open_part()
        g1 = mcq_card("SSLC 2022  ·  Q14  ·  1 mark", ["Find the median of the scores 6, 4, 2, 10 and 7."], ["4", "6", "7", "5.8"], AMBER, y=1.5)
        show_mcq(self, g1, "Twenty twenty-two, question fourteen. Find the median of six, four, two, ten and seven. It was a one-mark question; we've added options to help you think.", think=4)
        row = VGroup(*[tile(v, SKY, 0.9, 0.8, 34) for v in ["2", "4", "6", "7", "10"]]).arrange(RIGHT, buff=0.25).move_to([0, -0.6, 0])
        with self.say("First, arrange them in order: two, four, six, seven, ten."):
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in row], lag_ratio=0.15), run_time=1.0)
        with self.say("Five scores, so the middle one is the third: six. The median is six. Did you pick seven? That's the middle of the unsorted list. Always sort first."):
            self.play(row[2][0].animate.set_fill(AMBER, 0.6), run_time=0.5)
            mark_option(self, g1, 1, True)
        rule = VGroup(tx("n odd: the ((n + 1) ÷ 2)th value", 24, MUTED, SEMIBOLD), tx("n even: average of the (n ÷ 2)th and (n ÷ 2 + 1)th values", 24, MUTED, SEMIBOLD)).arrange(DOWN, buff=0.15).move_to([0, -1.9, 0])
        with self.say("For an odd number of values, the median is the n plus one over two-th value. For an even number, it's the average of the two middle values."):
            self.play(FadeIn(rule), run_time=0.5)
        self.close_part()


# =================================================================== P2 cumulative frequency
class P2(AceScene):
    part = (2, "Cumulative frequency")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Marks of 53 students (textbook Table 13.12)", 30, INK, BOLD).move_to([0, 2.6, 0])
        cls = ["0–10", "10–20", "20–30", "30–40", "40–50", "50–60", "60–70", "70–80", "80–90", "90–100"]
        fs = ["5", "3", "4", "3", "3", "4", "7", "9", "7", "8"]
        T, cfs = cf_table(cls, fs, x=-3.6, y=2.1, rh=0.4, size=21)
        with self.say("Here are the marks of fifty-three students. How many scored less than ten? Five. Less than twenty? Five plus three, eight."):
            self.play(FadeIn(hd), run_time=0.3)
            show_table(self, T, 0.8)
        reveal_cf(self, T, 10, "Keep adding: twelve, fifteen, eighteen, twenty-two, twenty-nine, thirty-eight, forty-five, fifty-three. This running total is the cumulative frequency, cf.")
        info = VGroup(tx("“Less than” type:  < 10: 5,  < 20: 8,  < 30: 12, …", 22, SKY, SEMIBOLD),
                      tx("“More than” type:  ≥ 0: 53,  ≥ 10: 48,  ≥ 20: 45, …", 22, LAV, SEMIBOLD),
                      tx("The last cf always equals n.", 22, AMBER, SEMIBOLD)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([2.9, 0.4, 0])
        with self.say("This is the 'less than' cumulative frequency. You can also count the other way, 'more than or equal to': all fifty-three scored at least zero, forty-eight scored at least ten, and so on. And notice the last cf is always n, the total."):
            self.play(LaggedStart(*[FadeIn(i, shift=LEFT * 0.2) for i in info], lag_ratio=0.5), run_time=1.6)
        n2 = tx("n = 53,   n/2 = 26.5", 28, INK, BOLD).move_to([2.9, -1.3, 0])
        with self.say("Now, the median is the middle value: n by two is twenty-six point five, so we look for the twenty-six point fifth position."):
            self.play(FadeIn(n2), run_time=0.4)
        mc = tx("Median class: first cf ≥ 26.5  →  60–70 (cf 29)", 26, AMBER, BOLD).move_to([2.9, -2.1, 0])
        if mc.width > 6.5:
            mc.scale_to_fit_width(6.5)
        with self.say("Go down the cf column until you first reach or pass twenty-six point five. Twenty-two is not enough; twenty-nine is. So the middle student is in the class sixty to seventy. That's the median class."):
            hl_row(self, T, 6)
            self.play(FadeIn(mc), run_time=0.4)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("SSLC 2026  ·  Exam-1  ·  Q15  ·  1 mark", ["In the given cumulative frequency distribution table, write the median class:  Marks 0–10, 10–20, 20–30, 30–40;  Number of students 3, 4, 7, 6;  Cumulative frequency 3, 7, 14, 20;  n = 20."], SKY, y=2.5, size=26)
        show_q(self, g, "Twenty twenty-six, question fifteen, one mark. Write the median class. The cumulative frequencies are given: three, seven, fourteen, twenty.", think=5)
        T, _ = cf_table(["0–10", "10–20", "20–30", "30–40"], ["3", "4", "7", "6"], x=-2.5, y=0.6, rh=0.48, size=24, show_cf=True)
        with self.say("n is twenty, so n by two is ten. The first cf that reaches ten is fourteen, in twenty to thirty. Median class: twenty to thirty."):
            show_table(self, T, 0.6)
            hl_row(self, T, 2)
            ans = tx("n/2 = 10  →  median class 20–30", 30, AMBER, HEAVY).move_to([2.8, -0.5, 0])
            self.play(FadeIn(ans), run_time=0.4)
            self.sfx("correct", -12)
        self.close_part()


# =================================================================== P3 formula, 66.4
class P3(AceScene):
    part = (3, "The median formula")

    def construct(self):
        self.backdrop()
        self.open_part()
        f = median_f(44).move_to([0, 1.9, 0])
        with self.say("Inside the median class, we use this formula. Median equals l, plus n by two minus c f, over f, times h."):
            self.play(FadeIn(f, scale=0.95), run_time=0.8)
        keys = [("l", "lower limit of the median class", TEAL), ("n", "total frequency (last cf)", SKY),
                ("cf", "cf of the class BEFORE the median class", CORAL), ("f", "frequency of the median class", AMBER), ("h", "class size", LAV)]
        rows = VGroup(*[VGroup(chip(k, c, 24), tx(t, 28, INK, SEMIBOLD)).arrange(RIGHT, buff=0.3) for k, t, c in keys]).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, -0.9, 0])
        lines = ["l is the lower limit of the median class.", "n is the total frequency.", "c f is the cumulative frequency of the class BEFORE the median class. Not the median class itself!",
                 "f is the frequency of the median class.", "And h is the class size."]
        for rw, l in zip(rows, lines):
            with self.say(l):
                self.play(FadeIn(rw, shift=RIGHT * 0.2), run_time=0.4)
        self.wait(0.5)
        self.clear_content(0.5)

        hd = tx("Back to the 53 students:  median class 60–70", 30, INK, BOLD).move_to([0, 2.6, 0])
        cls = ["40–50", "50–60", "60–70", "70–80"]
        T, _ = cf_table(cls, ["3", "4", "7", "9"], x=-3.6, y=1.9, rh=0.5, size=24, show_cf=False)
        for r, v in enumerate(["18", "22", "29", "38"]):
            T.cells[r][2][1].become(cell_text(T, r, 2, v))
        dots = tx("⋮", 30, MUTED).next_to(T, DOWN, buff=0.1)
        with self.say("Here's the part of the table we need. The median class is sixty to seventy."):
            self.play(FadeIn(hd), run_time=0.3)
            show_table(self, T, 0.6)
            self.play(FadeIn(dots), run_time=0.2)
            hl_row(self, T, 2)
        cfbox = SurroundingRectangle(T.cells[1][2], color=CORAL, buff=0.03, stroke_width=5)
        with self.say("The cf of the class before it is twenty-two."):
            self.play(Create(cfbox), run_time=0.4)
        median_lines(self, 60, "26.5", 22, 7, 10, "66.4",
                     ["So l is sixty, n by two is twenty-six point five, c f twenty-two, f seven, h ten.",
                      "Median equals sixty plus twenty-six point five minus twenty-two, over seven, times ten.",
                      "That's sixty plus forty-five over seven: sixty-six point four. About half the students scored less than sixty-six point four."],
                     x=-0.6, y=1.6, size=28, mid="60 + 45 ÷ 7")
        self.close_part()


# =================================================================== P4 Example 7
class P4(AceScene):
    part = (4, "Example 7: a less-than table")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 7", ["Heights (cm) of 51 girls:  less than 140: 4,  less than 145: 11,  less than 150: 29,  less than 155: 40,  less than 160: 46,  less than 165: 51.  Find the median height."], AMBER, y=2.5, size=26)
        show_q(self, g, "Example seven. The heights of fifty-one girls are given as a 'less than' table. These numbers are already cumulative frequencies. Find the median height.", think=4)
        T = ftable(["class", "cf", "f"], [["below 140", "4", "4"], ["140–145", "11", "11 − 4 = 7"], ["145–150", "29", "29 − 11 = 18"], ["150–155", "40", "11"], ["155–160", "46", "6"], ["160–165", "51", "5"]],
                   cw=[1.8, 0.9, 2.0], rh=0.42, size=22)
        T.move_to([-3.6, 0, 0]).shift(UP * (0.6 - T.get_top()[1]))
        for r in range(6):
            T.cells[r][2][1].set_opacity(0)
        with self.say("'Less than one forty-five' gives the upper limit, so the classes are below one forty, one forty to one forty-five, and so on. The given numbers are the cf column."):
            show_table(self, T, 0.7)
        with self.say("To get the frequency of each class, subtract the previous cf. Eleven minus four is seven. Twenty-nine minus eleven is eighteen. And so on."):
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(6)], lag_ratio=0.25), run_time=2.0)
        with self.say("n is fifty-one, so n by two is twenty-five point five. The first cf to pass it is twenty-nine: the median class is one forty-five to one fifty."):
            hl_row(self, T, 2)
        median_lines(self, 145, "25.5", 11, 18, 5, "149.03 cm",
                     ["l one forty-five, n by two twenty-five point five, c f eleven, f eighteen, h five.",
                      "Median equals one forty-five plus twenty-five point five minus eleven, over eighteen, times five.",
                      "One forty-five plus seventy-two point five over eighteen: one forty-nine point zero three centimetres."],
                     x=-1.0, y=0.6, size=26, mid="145 + 72.5 ÷ 18")
        self.close_part()


# =================================================================== P5 board
class P5(AceScene):
    part = (5, "Board 2020, 2025 and 2019")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2020  ·  Q28  ·  3 marks", ["Find the median of the following data:  Class-interval 20–40, 40–60, 60–80, 80–100;  Frequency 7, 15, 20, 8."], CORAL, y=2.5, size=27)
        show_q(self, g, "Twenty twenty, question twenty-eight. Classes of width twenty. Frequencies seven, fifteen, twenty, eight. Try it.", think=8)
        T, _ = cf_table(["20–40", "40–60", "60–80", "80–100"], ["7", "15", "20", "8"], x=-4.0, y=0.9, rh=0.48, size=24)
        with self.say("Table with cf."):
            show_table(self, T, 0.5)
        reveal_cf(self, T, 4, "Seven, twenty-two, forty-two, fifty. n is fifty, so n by two is twenty-five. Median class: sixty to eighty.")
        hl_row(self, T, 2)
        median_lines(self, 60, 25, 22, 20, 20, "63",
                     ["l sixty, n by two twenty-five, c f twenty-two, f twenty, h twenty.",
                      "Sixty plus twenty-five minus twenty-two, over twenty, times twenty.",
                      "Sixty plus three. Median: sixty-three."], x=-1.3, y=0.9, size=27, mid="60 + 3")
        self.play(FadeIn(self.note("Typical step marking: cf column + median class 1, substitution 1, answer 1. The official key may differ.", MUTED, y=-2.75, size=18)), run_time=0.4)
        self.wait(1.2)
        self.clear_content(0.5)

        g = q_card("SSLC 2025  ·  Exam-1  ·  Q30 (OR)  ·  3 marks", ["Find the median for the following data:  Class-interval 15–20, 20–25, 25–30, 30–35, 35–40;  Frequency 4, 5, 10, 5, 6."], LAV, y=2.5, size=27)
        show_q(self, g, "Twenty twenty-five. Classes of width five. Frequencies four, five, ten, five, six.", think=8)
        T, _ = cf_table(["15–20", "20–25", "25–30", "30–35", "35–40"], ["4", "5", "10", "5", "6"], x=-4.0, y=0.9, rh=0.46, size=24)
        with self.say("cf: four, nine, nineteen, twenty-four, thirty. n by two is fifteen. Median class twenty-five to thirty."):
            show_table(self, T, 0.5)
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(5)], lag_ratio=0.25), run_time=1.5)
            hl_row(self, T, 2)
        median_lines(self, 25, 15, 9, 10, 5, "28",
                     ["l twenty-five, n by two fifteen, c f nine, f ten, h five.",
                      "Twenty-five plus fifteen minus nine, over ten, times five.",
                      "Twenty-five plus three: twenty-eight."], x=-1.3, y=0.9, size=27, mid="25 + 3")
        self.clear_content(0.5)

        g = q_card("SSLC 2019  ·  Q32  ·  3 marks", ["Calculate the median of the following frequency distribution table:  Class-interval 1–4, 4–7, 7–10, 10–13, 13–16, 16–19;  Frequency 6, 30, 40, 16, 4, 4;  Σf = 100."], AMBER, y=2.5, size=26)
        show_q(self, g, "Twenty nineteen, question thirty-two. This is textbook Exercise thirteen point three, question six: the surnames table. Another one lifted from the book.", think=8)
        T, _ = cf_table(["1–4", "4–7", "7–10", "10–13", "13–16", "16–19"], ["6", "30", "40", "16", "4", "4"], x=-4.0, y=0.75, rh=0.42, size=23)
        with self.say("cf: six, thirty-six, seventy-six, ninety-two, ninety-six, one hundred. n by two is fifty, so the median class is seven to ten."):
            show_table(self, T, 0.5)
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(6)], lag_ratio=0.2), run_time=1.5)
            hl_row(self, T, 2)
        median_lines(self, 7, 50, 36, 40, 3, "8.05",
                     ["l seven, n by two fifty, c f thirty-six, f forty, h three.",
                      "Seven plus fifty minus thirty-six, over forty, times three.",
                      "Seven plus forty-two over forty, which is one point zero five. Median: eight point zero five."], x=-1.3, y=0.75, size=27, mid="7 + 42 ÷ 40")
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 13.3 Q3", "Ages, less than 20 … 60: cf 2, 6, 24, 45, 78, 89, 92, 98, 100. Median age?", "less-than table: subtract"),
              ("Ex 13.3 Q5", "Lamp life 1500–2000 … 4500–5000; lamps 14, 56, 60, 86, 74, 62, 48. Median?", "n/2 = 200"),
              ("Ex 13.3 Q7", "Weights 40–45 … 70–75; students 2, 3, 8, 6, 6, 3, 2. Median?", "n/2 = 15"),
              ("Model", "Classes 0–10, 10–20, 20–30, 30–40, 40–50; f 8, 12, 15, 10, 5. Median?", "n/2 = 25")]
        practice_board(self, "textbook exercise 13.3 + ACE model", qs,
                       "Four practice questions. Build the cf column first. Pause and solve. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("Q3", "35 + (50 − 45) ÷ 33 × 5 = 35.76 years"), ("Q5", "3000 + (200 − 130) ÷ 86 × 500 = 3406.98 h"),
                           ("Q7", "55 + (15 − 13) ÷ 6 × 5 = 56.67 kg"), ("Model", "20 + (25 − 20) ÷ 15 × 10 = 23.33")],
                    "Answers. Thirty-five point seven six years. Three thousand four hundred six point nine eight hours. Fifty-six point six seven kilograms. And twenty-three point three three.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("cf", "running total of frequencies; last cf = n", SKY),
                   ("Median class", "first class whose cf ≥ n/2", AMBER),
                   ("Formula", "l + (n/2 − cf) ÷ f × h", TEAL),
                   ("cf in formula", "the class BEFORE the median class", CORAL),
                   ("Less-than table", "subtract to get each f", LAV)],
                  ["Quick recap.", "Cumulative frequency is a running total; the last one is n.", "The median class is the first with cf at least n by two.",
                   "Then use the formula.", "The cf in the formula belongs to the class before.", "And for a less-than table, subtract to get the frequencies."],
                  "NEXT VIDEO", "Ch 13 · Video 5:  Missing Values and Choosing a Measure", "Find x and y, continuous classes, 3 Median = Mode + 2 Mean",
                  "Next time: finding missing frequencies from the median, gaps between classes, and the link between mean, median and mode. See you there!")
