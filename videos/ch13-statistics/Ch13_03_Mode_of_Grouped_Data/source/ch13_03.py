import sys
sys.path.insert(0, "/tmp/ace/c13")
from p13 import *
from p13 import _QB


def htable(classes, fs, y=0.9, cw=1.35, size=22, lab=("class", "f")):
    T = ftable([lab[0]] + classes, [[lab[1]] + fs], cw=[1.4] + [cw] * len(classes), rh=0.55, size=size)
    T.move_to([0, y, 0])
    return T


def tag_cells(scene, T, k, rt=0.6):
    """Highlight modal column k (0-based among classes) and label f0 f1 f2 under the table."""
    cols = [k + 1]
    box = SurroundingRectangle(VGroup(T.heads[k + 1], T.cells[0][k + 1]), color=AMBER, buff=0.03, stroke_width=5)
    labs = VGroup()
    for j, (name, col) in enumerate([("f₀", CORAL), ("f₁", AMBER), ("f₂", SKY)]):
        c = k + j - 1
        if 0 <= c < len(T.cells[0]) - 1:
            labs.add(tx(name, 24, col, BOLD).next_to(T.cells[0][c + 1], DOWN, buff=0.12))
    scene.play(Create(box), run_time=rt)
    scene.play(LaggedStart(*[FadeIn(l, shift=UP * 0.1) for l in labs], lag_ratio=0.3), run_time=0.8)
    return VGroup(box, labs)


def mode_lines(scene, l, h, f1, f0, f2, ans, narr, y=-0.9, x=-6.2, size=28, extra=None):
    num, den = f1 - f0, 2 * f1 - f0 - f2
    vals = tx(f"l = {l},   h = {h},   f₁ = {f1},   f₀ = {f0},   f₂ = {f2}", size, INK, SEMIBOLD)
    sub = eq_row([f"Mode = {l} +", frac(f"{f1} − {f0}", f"{2 * f1} − {f0} − {f2}", size, INK), f"× {h}"], size)
    res = eq_row([f"= {l} +", frac(f"{num}", f"{den}", size, INK), f"× {h}  =", tx(ans, size + 6, AMBER, HEAVY)], size)
    col = VGroup(vals, sub, res).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    col.align_to([x, 0, 0], LEFT).shift(UP * (y - col.get_top()[1]))
    for m, n in zip(col, narr):
        with scene.say(n):
            scene.play(FadeIn(m, shift=UP * 0.15), run_time=0.5)
    scene.sfx("correct", -12)
    return col


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 13  ·  VIDEO 3", "The most common value:", "Mode of Grouped Data",
                  "Welcome back to ACE. The mode of grouped data has appeared in every board paper we checked from twenty nineteen to twenty twenty-six. Learn one formula well, and these marks are yours.",
                  ["Mode and the modal class", "The formula: l, h, f₁, f₀, f₂", "Textbook Examples 5 and 6",
                   "Board: the same table in 2020 and 2023", "Board 2024 and 2026", "Practice with answers"],
                  [("First, the mode and the modal class.", 1),
                   ("Then the formula, and the textbook examples.", 2),
                   ("Then five board questions, including two repeats, and practice.", 3)])


# =================================================================== P1 mode, modal class
class P1(AceScene):
    part = (1, "Mode and the modal class")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 4", ["The wickets taken by a bowler in 10 cricket matches are:  2, 6, 4, 5, 0, 2, 1, 3, 2, 3.  Find the mode of the data."], AMBER, y=2.5, size=27)
        show_q(self, g, "Example four. Wickets taken by a bowler in ten matches. Find the mode.", think=3)
        T = htable(["0", "1", "2", "3", "4", "5", "6"], ["1", "1", "3", "2", "1", "1", "1"], y=0.55, cw=1.2, lab=("wickets", "matches"))
        with self.say("Count how often each value occurs. Two wickets happened three times, more than anything else."):
            show_table(self, T, 0.8)
            self.play(T.cells[0][3][0].animate.set_fill(AMBER, 0.5), T.heads[3][0].animate.set_fill(AMBER, 0.5), run_time=0.5)
        r = tx("Mode = 2  (the value with the highest frequency)", 30, AMBER, BOLD).move_to([0, -0.9, 0])
        with self.say("So the mode is two: the value that occurs most often."):
            self.play(FadeIn(r), run_time=0.5)
        self.clear_content(0.5)

        g1 = mcq_card("SSLC 2021  ·  Q23  ·  1 mark", ["The value among the observations of most repeated scores of the data is"], ["the mean", "the mode", "the median", "the range"], SKY, y=1.4)
        show_mcq(self, g1, "The board asked exactly that as a one-marker in twenty twenty-one. The most repeated value is?", think=3)
        with self.say("The mode. Option B."):
            mark_option(self, g1, 1, True)
        self.wait(0.5)
        self.clear_content(0.5)

        hd = tx("Grouped data: we can only find the MODAL CLASS by looking", 30, INK, BOLD).move_to([0, 2.5, 0])
        g = q_card("SSLC 2025  ·  Exam-1  ·  Q11  ·  1 mark", ["In the given frequency distribution table, write the modal class:  Class-interval 1–3, 3–5, 5–7, 7–9;  Frequency 4, 8, 2, 2."], AMBER, y=1.3, size=27)
        with self.say("With grouped data, we can't see the exact mode. We can only spot the class with the highest frequency. That's called the modal class. Twenty twenty-five, question eleven, asks just for that."):
            self.play(FadeIn(hd), run_time=0.4)
        show_q(self, g, "Write the modal class. Classes one to three, three to five, five to seven, seven to nine. Frequencies four, eight, two, two.", think=4)
        T = htable(["1–3", "3–5", "5–7", "7–9"], ["4", "8", "2", "2"], y=-0.85, cw=1.5)
        with self.say("The highest frequency is eight, in the class three to five. So the modal class is three to five. Not eight! Eight is the frequency, not the class."):
            show_table(self, T, 0.6)
            self.play(T.cells[0][2][0].animate.set_fill(AMBER, 0.5), T.heads[2][0].animate.set_fill(AMBER, 0.5), run_time=0.5)
            ans = tx("Modal class = 3–5", 34, AMBER, HEAVY).move_to([0, -2.3, 0])
            self.play(FadeIn(ans), run_time=0.4)
            self.sfx("correct", -12)
        self.close_part()


# =================================================================== P2 formula, Ex 5
class P2(AceScene):
    part = (2, "The mode formula")

    def construct(self):
        self.backdrop()
        self.open_part()
        f = mode_f(44).move_to([0, 1.9, 0])
        with self.say("Inside the modal class, the mode is found with this formula. Mode equals l, plus f one minus f zero, over two f one minus f zero minus f two, times h."):
            self.play(FadeIn(f, scale=0.95), run_time=0.8)
        keys = [("l", "lower limit of the modal class", TEAL), ("h", "class size", SKY), ("f₁", "frequency of the modal class", AMBER),
                ("f₀", "frequency of the class BEFORE it", CORAL), ("f₂", "frequency of the class AFTER it", LAV)]
        rows = VGroup(*[VGroup(chip(k, c, 24), tx(t, 28, INK, SEMIBOLD)).arrange(RIGHT, buff=0.3) for k, t, c in keys]).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, -0.9, 0])
        lines = ["l is the lower limit of the modal class.", "h is the class size.", "f one is the frequency of the modal class.",
                 "f zero is the frequency of the class just before it.", "And f two is the frequency of the class just after it."]
        for rw, l in zip(rows, lines):
            with self.say(l):
                self.play(FadeIn(rw, shift=RIGHT * 0.2), run_time=0.4)
        self.wait(0.5)
        self.clear_content(0.5)

        g = q_card("Textbook  Example 5", ["A survey of 20 households gave the family sizes:  1–3, 3–5, 5–7, 7–9, 9–11;  Number of families 7, 8, 2, 2, 1.  Find the mode of this data."], AMBER, y=2.5, size=27)
        show_q(self, g, "Example five. Family sizes of twenty households. Find the mode.", think=4)
        T = htable(["1–3", "3–5", "5–7", "7–9", "9–11"], ["7", "8", "2", "2", "1"], y=0.35, cw=1.4)
        with self.say("The highest frequency is eight, so the modal class is three to five. The class before has seven. The class after has two."):
            show_table(self, T, 0.6)
            tags = tag_cells(self, T, 1)
        mode_lines(self, 3, 2, 8, 7, 2, "3.286",
                   ["So l is three, h is two, f one is eight, f zero is seven, f two is two.",
                    "Substitute: three plus eight minus seven, over sixteen minus seven minus two, times two.",
                    "Three plus one seventh times two. Three point two eight six."], y=-0.95, x=-5.0)
        self.close_part()


# =================================================================== P3 Ex 6 = 2019 OR
class P3(AceScene):
    part = (3, "Example 6 = board 2019")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2019  ·  Q32 (OR)  ·  3 marks", ["Calculate the mode for the following frequency distribution table:  Class-interval 10–25, 25–40, 40–55, 55–70, 70–85, 85–100;  Frequency 2, 3, 7, 6, 6, 6."], CORAL, y=2.5, size=26)
        show_q(self, g, "Twenty nineteen, question thirty-two. Look carefully: this is the same table as textbook Example six, the thirty students from the last two videos. The board lifted it straight from the book.", think=6)
        T = htable(["10–25", "25–40", "40–55", "55–70", "70–85", "85–100"], ["2", "3", "7", "6", "6", "6"], y=0.35, cw=1.35)
        with self.say("Highest frequency seven: modal class forty to fifty-five. Before it, three. After it, six."):
            show_table(self, T, 0.6)
            tag_cells(self, T, 2)
        mode_lines(self, 40, 15, 7, 3, 6, "52",
                   ["l is forty, h is fifteen, f one seven, f zero three, f two six.",
                    "Mode equals forty plus seven minus three, over fourteen minus three minus six, times fifteen.",
                    "Forty plus four fifths of fifteen, which is twelve. Mode: fifty-two."], y=-0.95, x=-5.6)
        cmp = VGroup(tx("Mean = 62,  Mode = 52", 26, SKY, BOLD), tx("Most students scored about 52;", 22, INK, SEMIBOLD), tx("the average is 62.", 22, INK, SEMIBOLD)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([3.9, -1.7, 0])
        with self.say("Compare: the mean was sixty-two, the mode is fifty-two. Most students scored around fifty-two, but on average a student scored sixty-two."):
            self.play(FadeIn(cmp), run_time=0.4)
        self.close_part()


# =================================================================== P4 2020=2023, 2024
class P4(AceScene):
    part = (4, "Board 2020, 2023 and 2024")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2020 Q28 (OR)  =  SSLC 2023 Q27 (OR)  ·  3 marks", ["Find the mode of the following data:  Class-interval 1–3, 3–5, 5–7, 7–9, 9–11;  Frequency 6, 9, 15, 9, 1."], AMBER, y=2.5, size=27)
        show_q(self, g, "This exact question appeared twice: twenty twenty and again in twenty twenty-three. Classes one to three up to nine to eleven, frequencies six, nine, fifteen, nine, one. Try it.", think=8)
        T = htable(["1–3", "3–5", "5–7", "7–9", "9–11"], ["6", "9", "15", "9", "1"], y=0.35, cw=1.4)
        with self.say("Modal class five to seven, with fifteen. Nine before, nine after."):
            show_table(self, T, 0.6)
            tag_cells(self, T, 2)
        mode_lines(self, 5, 2, 15, 9, 9, "6",
                   ["l five, h two, f one fifteen, f zero nine, f two nine.",
                    "Five plus fifteen minus nine, over thirty minus nine minus nine, times two.",
                    "Five plus six twelfths times two: five plus one. Mode: six."], y=-0.95, x=-5.6)
        self.clear_content(0.5)

        g = q_card("SSLC 2024  ·  Exam-1  ·  Q26 (OR)  ·  3 marks", ["Find the mode for the following data:  Class-interval 1–5, 5–9, 9–13, 13–17, 17–21;  Frequency 1, 3, 7, 10, 9."], LAV, y=2.5, size=27)
        show_q(self, g, "Twenty twenty-four. Classes of width four. Frequencies one, three, seven, ten, nine.", think=8)
        T = htable(["1–5", "5–9", "9–13", "13–17", "17–21"], ["1", "3", "7", "10", "9"], y=0.35, cw=1.4)
        with self.say("The modal class is thirteen to seventeen, with ten. Before it seven, after it nine."):
            show_table(self, T, 0.6)
            tag_cells(self, T, 3)
        mode_lines(self, 13, 4, 10, 7, 9, "16",
                   ["l thirteen, h four. Not five! The class size is seventeen minus thirteen, four.",
                    "Thirteen plus ten minus seven, over twenty minus seven minus nine, times four.",
                    "Thirteen plus three quarters of four, which is three. Mode: sixteen."], y=-0.95, x=-5.6)
        self.close_part()


# =================================================================== P5 2026 (=2022), mistakes
class P5(AceScene):
    part = (5, "Board 2026, and the traps")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2026  ·  Exam-1  ·  Q28 (OR)  ·  3 marks", ["Find the mode for the following data:  Class-interval 5–15, 15–25, 25–35, 35–45, 45–55;  Frequency 3, 4, 8, 7, 3."], CORAL, y=2.5, size=27)
        show_q(self, g, "And the newest one: twenty twenty-six. The twenty twenty-two paper used the same classes, with the same first four frequencies. Here: three, four, eight, seven, three.", think=8)
        T = htable(["5–15", "15–25", "25–35", "35–45", "45–55"], ["3", "4", "8", "7", "3"], y=0.35, cw=1.4)
        with self.say("Modal class twenty-five to thirty-five. Before it four, after it seven."):
            show_table(self, T, 0.6)
            tag_cells(self, T, 2)
        mode_lines(self, 25, 10, 8, 4, 7, "33",
                   ["l twenty-five, h ten, f one eight, f zero four, f two seven.",
                    "Twenty-five plus eight minus four, over sixteen minus four minus seven, times ten.",
                    "Twenty-five plus four fifths of ten, which is eight. Mode: thirty-three."], y=-0.95, x=-5.6)
        self.play(FadeIn(self.note("Typical step marking: modal class + values 1, substitution 1, answer 1. The official key may differ.", MUTED, y=-3.05, size=18)), run_time=0.4)
        self.wait(1.5)
        self.clear_content(0.5)

        hd = tx("Four traps in mode questions", 38, CORAL, BOLD).move_to([0, 2.5, 0])
        ms = [("1", "Writing the frequency (8) instead of the modal class (3–5)"),
              ("2", "Swapping f₀ and f₂: f₀ is BEFORE, f₂ is AFTER"),
              ("3", "Wrong h: it's the class width (17 − 13 = 4), not a limit"),
              ("4", "Forgetting the 2 in 2f₁ − f₀ − f₂")]
        rows = VGroup(*[VGroup(chip(n, CORAL, 22), tx(t, 27, INK, SEMIBOLD)).arrange(RIGHT, buff=0.3) for n, t in ms]).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, 0, 0])
        lines = ["Four traps.", "Writing the frequency instead of the modal class.", "Swapping f zero and f two. f zero is before, f two is after.",
                 "Using the wrong h. It's the class width.", "And forgetting the two in two f one."]
        with self.say(lines[0]):
            self.play(FadeIn(hd), run_time=0.4)
        for r, l in zip(rows, lines[1:]):
            with self.say(l):
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.4)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 13.2 Q1", "Ages 5–15 … 55–65; patients 6, 11, 21, 23, 14, 5. Mode and mean?", "modal class 35–45"),
              ("Ex 13.2 Q2", "Lifetimes 0–20 … 100–120; f 10, 35, 52, 61, 38, 29. Modal lifetime?", "h = 20"),
              ("Ex 13.2 Q5", "Runs 3000–4000 … 10000–11000; batsmen 4, 18, 9, 7, 6, 3, 1, 1. Mode?", "h = 1000"),
              ("Ex 13.2 Q6", "Cars 0–10 … 70–80; f 7, 14, 13, 12, 20, 11, 15, 8. Mode?", "modal class 40–50"),
              ("Model", "Classes 0–10, 10–20, 20–30, 30–40, 40–50; f 5, 12, 20, 14, 9. Mode?", "f₀ = 12, f₂ = 14")]
        practice_board(self, "textbook exercise 13.2 + ACE model", qs,
                       "Five practice questions. Pause and solve. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("Q1", "mode 36.82 yr,  mean 35.38 yr"), ("Q2", "65.625 hours"), ("Q5", "4608.7 runs"),
                           ("Q6", "44.7 cars"), ("Model", "20 + 8/14 × 10 = 25.71")],
                    "Answers. Mode thirty-six point eight two, mean thirty-five point three eight. Sixty-five point six two five hours. Four thousand six hundred eight point seven runs. Forty-four point seven cars. And twenty-five point seven one.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Mode", "the most frequent value", TEAL),
                   ("Modal class", "the class with the highest frequency", AMBER),
                   ("Formula", "l + (f₁ − f₀) ÷ (2f₁ − f₀ − f₂) × h", SKY),
                   ("f₀ / f₂", "the class before / after the modal class", LAV),
                   ("Repeats", "2019 = Example 6;  2020 OR = 2023 OR", GREEN)],
                  ["Quick recap.", "The mode is the most frequent value.", "The modal class has the highest frequency.",
                   "Then use the formula.", "f zero is the class before, f two the class after.",
                   "And the board has repeated tables, including one straight from your textbook."],
                  "NEXT VIDEO", "Ch 13 · Video 4:  Median of Grouped Data", "Cumulative frequency and the median class",
                  "Next time: the median, with cumulative frequency. See you there!")
