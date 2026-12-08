import sys
import textwrap
sys.path.insert(0, "/tmp/ace/c13")
from p13 import *
from p13 import _QB


def lines_col(scene, items, x=-1.6, y=0.9, buff=0.28):
    """items: list of (mobject, narration). Left-aligned column, revealed one by one."""
    col = VGroup(*[m for m, _ in items]).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    col.align_to([x, 0, 0], LEFT).shift(UP * (y - col.get_top()[1]))
    for (m, n) in items:
        with scene.say(n):
            scene.play(FadeIn(m, shift=UP * 0.15), run_time=0.5)
    return col


def cft(headers, rows, cw, rh, size, x, ytop):
    T = ftable(headers, rows, cw=cw, rh=rh, size=size)
    T.move_to([x, 0, 0]).shift(UP * (ytop - T.get_top()[1]))
    return T


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 13  ·  VIDEO 5", "Put it all together:", "Missing Values and Choosing a Measure",
                  "Welcome back to ACE. You know the mean, the mode and the median. Today we use the median formula backwards to find missing frequencies, handle classes with gaps, and learn when to use which measure.",
                  ["Example 8: find x and y from the median", "Exercise 13.3 Q2: another x and y", "Gaps between classes: Exercise 13.3 Q4",
                   "Which measure, when?", "3 Median = Mode + 2 Mean: board 2021", "Mean, median and mode of one table"],
                  [("First, two questions where the median is given and frequencies are missing, then classes with gaps.", 3),
                   ("Then when to use each measure, the link between them, and one table with all three.", 3)])


# =================================================================== P1 Example 8
class P1(AceScene):
    part = (1, "Example 8: find x and y")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 8", ["Median 525, total frequency 100.  Classes 0–100, 100–200, …, 900–1000;  f 2, 5, x, 12, 17, 20, y, 9, 7, 4.  Find x, y."], AMBER, y=2.6, size=24)
        show_q(self, g, "Example eight. The median is five hundred twenty-five, the total frequency is one hundred, and two frequencies, x and y, are missing. Find them.", think=4)
        rows = [["0–100", "2", "2"], ["100–200", "5", "7"], ["200–300", "x", "7 + x"], ["300–400", "12", "19 + x"], ["400–500", "17", "36 + x"],
                ["500–600", "20", "56 + x"], ["600–700", "y", "56 + x + y"], ["700–800", "9", "65 + x + y"], ["800–900", "7", "72 + x + y"], ["900–1000", "4", "76 + x + y"]]
        T = cft(["class", "f", "cf"], rows, [1.5, 0.7, 1.8], 0.32, 20, -4.6, 0.95)
        for r in range(10):
            T.cells[r][2][1].set_opacity(0)
        with self.say("Start the usual way: a cumulative frequency column. The unknowns just ride along."):
            show_table(self, T, 0.7)
        with self.say("Two, seven, seven plus x, nineteen plus x, thirty-six plus x, fifty-six plus x, and so on, down to seventy-six plus x plus y."):
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(10)], lag_ratio=0.2), run_time=2.4)
        s = 26
        items = [
            (eq_row(["n = 100:   76 + x + y = 100   →", tx("x + y = 24", s, SKY, HEAVY)], s), "The last cf is n, one hundred. So seventy-six plus x plus y is one hundred: x plus y equals twenty-four. That's our first equation."),
            (tx("Median 525 lies in 500–600, so that is the median class.", s - 2, INK, SEMIBOLD), "Now the median, five twenty-five, lies in the class five hundred to six hundred. That's the median class."),
            (tx("l = 500,  n/2 = 50,  cf = 36 + x,  f = 20,  h = 100", s - 2, INK, SEMIBOLD), "So l is five hundred, n by two is fifty, f is twenty, h is one hundred. And c f, from the class before, is thirty-six plus x."),
            (eq_row(["525 = 500 +", frac("50 − (36 + x)", "20", s, INK), "× 100"], s), "Put them in the formula. Five twenty-five equals five hundred plus fifty minus thirty-six plus x, over twenty, times one hundred."),
            (eq_row(["25 = (14 − x) × 5   →   25 = 70 − 5x   →", tx("x = 9", s + 4, AMBER, HEAVY)], s), "Twenty-five equals fourteen minus x, times five. Twenty-five equals seventy minus five x. So five x is forty-five, and x is nine."),
            (eq_row(["y = 24 − 9 =", tx("15", s + 4, AMBER, HEAVY)], s), "Back in the first equation: y is twenty-four minus nine, fifteen."),
        ]
        col = lines_col(self, items, x=-2.4, y=0.95, buff=0.2)
        if col.get_right()[0] > 6.9:
            col.scale_to_fit_width(6.9 - col.get_left()[0]).align_to([-2.4, 0, 0], LEFT)
        hl_row(self, T, 5)
        self.sfx("correct", -12)
        with self.say("Two unknowns, two equations: one from the total, one from the median formula. That's the whole trick."):
            self.wait(0.5)
        self.close_part()


# =================================================================== P2 Ex 13.3 Q2
class P2(AceScene):
    part = (2, "Exercise 13.3 Q2: your turn first")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 13.3  ·  Q2", ["Median 28.5, total 60.  Classes 0–10, 10–20, …, 50–60;  frequency 5, x, 20, 15, y, 5.  Find x and y."], SKY, y=2.6, size=26)
        show_q(self, g, "Exercise thirteen point three, question two. Same idea. The median is twenty-eight point five, the total is sixty. Pause and try it before I solve it.", think=10)
        rows = [["0–10", "5", "5"], ["10–20", "x", "5 + x"], ["20–30", "20", "25 + x"], ["30–40", "15", "40 + x"], ["40–50", "y", "40 + x + y"], ["50–60", "5", "45 + x + y"]]
        T = cft(["class", "f", "cf"], rows, [1.4, 0.7, 1.8], 0.42, 22, -4.6, 0.95)
        for r in range(6):
            T.cells[r][2][1].set_opacity(0)
        with self.say("cf column: five, five plus x, twenty-five plus x, forty plus x, forty plus x plus y, and forty-five plus x plus y."):
            show_table(self, T, 0.6)
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(6)], lag_ratio=0.2), run_time=1.6)
        s = 26
        items = [
            (eq_row(["45 + x + y = 60   →", tx("x + y = 15", s, SKY, HEAVY)], s), "The last cf is sixty, so x plus y is fifteen."),
            (tx("28.5 lies in 20–30:  l = 20,  n/2 = 30,  cf = 5 + x,  f = 20,  h = 10", s - 3, INK, SEMIBOLD), "Twenty-eight point five lies in twenty to thirty. l is twenty, n by two thirty, c f five plus x, f twenty, h ten."),
            (eq_row(["28.5 = 20 +", frac("30 − (5 + x)", "20", s, INK), "× 10"], s), "Twenty-eight point five equals twenty plus thirty minus five plus x, over twenty, times ten."),
            (eq_row(["8.5 = (25 − x) ÷ 2   →   17 = 25 − x   →", tx("x = 8", s + 4, AMBER, HEAVY)], s), "Eight point five equals twenty-five minus x, over two. Seventeen equals twenty-five minus x. So x is eight."),
            (eq_row(["y = 15 − 8 =", tx("7", s + 4, AMBER, HEAVY)], s), "And y is fifteen minus eight: seven."),
        ]
        col = lines_col(self, items, x=-2.5, y=0.95, buff=0.26)
        if col.get_right()[0] > 6.9:
            col.scale_to_fit_width(6.9 - col.get_left()[0]).align_to([-2.5, 0, 0], LEFT)
        hl_row(self, T, 2)
        self.sfx("correct", -12)
        chk = tx("Check: cf 13 before 20–30, 33 after it; 30 lies between.", 22, MUTED, SEMIBOLD)
        chk.align_to([-2.5, 0, 0], LEFT).set_y(-2.45)
        with self.say("Quick check: the cf goes from thirteen to thirty-three across twenty to thirty, so it really is the median class."):
            self.play(FadeIn(chk), run_time=0.4)
        self.close_part()


# =================================================================== P3 gaps between classes
class P3(AceScene):
    part = (3, "Gaps between classes")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 13.3  ·  Q4", ["Lengths of 40 leaves (nearest mm):  118–126, 127–135, …, 172–180;  leaves 3, 5, 9, 12, 5, 4, 2.  Find the median length."], LAV, y=2.6, size=26)
        show_q(self, g, "Exercise thirteen point three, question four. Look at the classes: one eighteen to one twenty-six, then one twenty-seven. There's a gap between one twenty-six and one twenty-seven.", think=4)
        rows = [["118–126", "117.5–126.5", "3", "3"], ["127–135", "126.5–135.5", "5", "8"], ["136–144", "135.5–144.5", "9", "17"], ["145–153", "144.5–153.5", "12", "29"],
                ["154–162", "153.5–162.5", "5", "34"], ["163–171", "162.5–171.5", "4", "38"], ["172–180", "171.5–180.5", "2", "40"]]
        T = cft(["given", "continuous", "f", "cf"], rows, [1.4, 2.0, 0.6, 0.7], 0.4, 21, -4.35, 0.95)
        for r in range(7):
            T.cells[r][1][1].set_opacity(0)
            T.cells[r][3][1].set_opacity(0)
        with self.say("The median formula needs continuous classes. The gap is one, so take half of it, point five."):
            show_table(self, T, 0.7)
        with self.say("Subtract point five from every lower limit and add point five to every upper limit. One seventeen point five to one twenty-six point five, one twenty-six point five to one thirty-five point five, and so on."):
            self.play(LaggedStart(*[T.cells[r][1][1].animate.set_opacity(1) for r in range(7)], lag_ratio=0.2), run_time=2.0)
        with self.say("cf: three, eight, seventeen, twenty-nine, thirty-four, thirty-eight, forty. n by two is twenty. The median class is one forty-four point five to one fifty-three point five."):
            self.play(LaggedStart(*[T.cells[r][3][1].animate.set_opacity(1) for r in range(7)], lag_ratio=0.2), run_time=1.6)
            hl_row(self, T, 3)
        s = 26
        items = [
            (tx("l = 144.5,  n/2 = 20,  cf = 17,  f = 12,  h = 9", s - 2, INK, SEMIBOLD), "l is one forty-four point five, not one forty-five. n by two twenty, c f seventeen, f twelve, and h is nine."),
            (eq_row(["Median = 144.5 +", frac("20 − 17", "12", s, INK), "× 9"], s), "Median equals one forty-four point five plus twenty minus seventeen, over twelve, times nine."),
            (eq_row(["= 144.5 + 2.25 =", tx("146.75 mm", s + 4, AMBER, HEAVY)], s), "That's one forty-four point five plus two point two five: one forty-six point seven five millimetres."),
        ]
        lines_col(self, items, x=-1.75, y=0.85, buff=0.35)
        self.sfx("correct", -12)
        notes = VGroup(tx("Mode and median: make the classes continuous first.", 21, CORAL, SEMIBOLD),
                       tx("Mean: not needed. The class marks don't change.", 21, SKY, SEMIBOLD)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        notes.align_to([-1.75, 0, 0], LEFT).shift(UP * (-1.25 - notes.get_top()[1]))
        with self.say("Remember: for the mode and the median, close the gaps first. For the mean it doesn't matter, because one eighteen plus one twenty-six over two is the same as one seventeen point five plus one twenty-six point five over two."):
            self.play(FadeIn(notes), run_time=0.5)
        self.close_part()


# =================================================================== P4 which measure + empirical relation
class P4(AceScene):
    part = (4, "Which measure, when?")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Which measure, when?  (textbook, Section 13.4)", 32, INK, BOLD).move_to([0, 2.65, 0])
        cards = [("Mean", "Uses every value. Good for comparing, like two schools' average results. But extreme values pull it.", TEAL,
                  "The mean uses every observation, so it's best for comparing, like the average results of two schools. But a few extreme values can pull it away."),
                 ("Median", "The 'typical' value when there are extremes: typical wages in a country, typical productivity of workers.", AMBER,
                  "The median gives a typical value when there are extremes, like the typical wage in a country. A few very rich people don't move it."),
                 ("Mode", "The most popular item: the most-watched TV programme, the item in greatest demand, the most common vehicle colour.", LAV,
                  "The mode is for the most popular item: the most-watched TV programme, or the product in greatest demand.")]
        grp = VGroup()
        for name, txt, col, _ in cards:
            box = RoundedRectangle(width=12.6, height=1.3, corner_radius=0.15, stroke_color=col, stroke_width=3, fill_color=PANEL, fill_opacity=0.9)
            c = chip(name, col, 26)
            t = VGroup(*[tx(l, 24, INK, SEMIBOLD) for l in textwrap.wrap(txt, 58)]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            if t.width > 10.2:
                t.scale_to_fit_width(10.2)
            row = VGroup(c, t).arrange(RIGHT, buff=0.35)
            row.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.3)
            grp.add(VGroup(box, row))
        grp.arrange(DOWN, buff=0.25).move_to([0, 0.15, 0])
        with self.say("Now you know three averages. Which one should you use? Your textbook answers this."):
            self.play(FadeIn(hd), run_time=0.4)
        for gg, (_, _, _, n) in zip(grp, cards):
            with self.say(n):
                self.play(FadeIn(gg, shift=UP * 0.15), run_time=0.5)
        self.wait(0.8)
        self.clear_content(0.5)

        g1 = mcq_card("SSLC 2021  ·  Q25  ·  1 mark", ["The relation among the Mean, Mode and Median is"],
                      ["3 Median = 2 Mean + Mode", "3 Mean = 2 Median + Mode", "Mean = 3 Median + Mode", "Mode = 3 Mean + 2 Median"], CORAL, y=1.6)
        for o in g1[2]:
            o[0].stretch_to_fit_width(VGroup(o[1], o[2]).width + 0.6)
            VGroup(o[1], o[2]).move_to(o[0])
        g1[2].arrange_in_grid(2, 2, buff=(0.4, 0.3), col_alignments="ll")
        g1[2].align_to(g1[1], LEFT).next_to(g1[1], DOWN, buff=0.35, aligned_edge=LEFT)
        g1.scale_to_fit_width(10.5).move_to([0, 1.1, 0])
        show_mcq(self, g1, "Twenty twenty-one, question twenty-five, one mark. The relation among the mean, mode and median. Which one?", think=5)
        with self.say("Option A. Three median equals two mean plus mode. Your textbook writes it as three median equals mode plus two mean. Same thing."):
            mark_option(self, g1, 0, True)
        self.wait(0.6)
        self.clear_content(0.5)

        f = tx("3 Median = Mode + 2 Mean", 44, AMBER, HEAVY).move_to([0, 2.2, 0])
        sub = tx("An empirical relation: it comes from experience, so it holds roughly, not exactly.", 24, MUTED, SEMIBOLD).move_to([0, 1.35, 0])
        with self.say("Learn it in this form. Three median equals mode plus two mean. The textbook calls it empirical: it comes from experience with real data, so it holds roughly, not exactly."):
            self.play(FadeIn(f, scale=0.95), run_time=0.6)
            self.play(FadeIn(sub), run_time=0.4)
        q = tx("Model:  mean = 20,  median = 21.  Find the mode.", 30, INK, BOLD).move_to([0, 0.2, 0])
        with self.say("Use it. An ACE model question: the mean is twenty and the median is twenty-one. Find the mode."):
            self.play(FadeIn(q), run_time=0.4)
            self.wait(3)
        s = 30
        items = [(tx("3 × 21 = Mode + 2 × 20", s, INK, SEMIBOLD), "Three times twenty-one equals mode plus two times twenty."),
                 (eq_row(["63 = Mode + 40   →   Mode =", tx("23", s + 6, AMBER, HEAVY)], s), "Sixty-three equals mode plus forty. So the mode is twenty-three.")]
        lines_col(self, items, x=-3.4, y=-0.6, buff=0.35)
        self.sfx("correct", -12)
        self.close_part()


# =================================================================== P5 all three on one table
class P5(AceScene):
    part = (5, "Mean, median and mode of one table")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 13.3  ·  Q1", ["Electricity use of 68 consumers:  65–85, 85–105, …, 185–205 units;  consumers 4, 5, 13, 20, 14, 8, 4.  Find the median, mean and mode; compare them."], TEAL, y=2.6, size=25)
        show_q(self, g, "Exercise thirteen point three, question one. Sixty-eight consumers. Find the median, the mean and the mode, and compare them. One table does all three.", think=4)
        rows = [["65–85", "4", "4", "75", "300"], ["85–105", "5", "9", "95", "475"], ["105–125", "13", "22", "115", "1495"], ["125–145", "20", "42", "135", "2700"],
                ["145–165", "14", "56", "155", "2170"], ["165–185", "8", "64", "175", "1400"], ["185–205", "4", "68", "195", "780"]]
        T = ftable(["class", "f", "cf", "x", "fx"], rows, cw=[1.35, 0.65, 0.7, 0.7, 0.95], rh=0.38, size=20, total=["Total", "68", "", "", "9320"])
        T.move_to([-4.45, 0, 0]).shift(UP * (0.95 - T.get_top()[1]))
        for r in range(7):
            for c in (2, 3, 4):
                T.cells[r][c][1].set_opacity(0)
        T.cells[7][4][1].set_opacity(0)
        with self.say("Columns: class, f, cf for the median, x and f x for the mean. The mode needs only f."):
            show_table(self, T, 0.7)
        with self.say("cf: four, nine, twenty-two, forty-two, and on to sixty-eight. Class marks seventy-five, ninety-five, up to one ninety-five. Then f times x."):
            self.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(7)], lag_ratio=0.15), run_time=1.2)
            self.play(LaggedStart(*[T.cells[r][3][1].animate.set_opacity(1) for r in range(7)], lag_ratio=0.15), run_time=1.0)
            self.play(LaggedStart(*[T.cells[r][4][1].animate.set_opacity(1) for r in range(7)], lag_ratio=0.15), run_time=1.0)
            self.play(T.cells[7][4][1].animate.set_opacity(1), run_time=0.3)
        hl_row(self, T, 3)
        s = 26
        items = [
            (VGroup(chip("Median", AMBER, 22), eq_row(["125 +", frac("34 − 22", "20", s, INK), "× 20 =", tx("137", s + 4, AMBER, HEAVY)], s)).arrange(RIGHT, buff=0.3),
             "Median. n by two is thirty-four, so the median class is one twenty-five to one forty-five. One twenty-five plus thirty-four minus twenty-two, over twenty, times twenty. One thirty-seven units."),
            (VGroup(chip("Mode", LAV, 22), eq_row(["125 +", frac("20 − 13", "40 − 13 − 14", s, INK), "× 20 =", tx("135.77", s + 4, LAV, HEAVY)], s)).arrange(RIGHT, buff=0.3),
             "Mode. The modal class is the same, one twenty-five to one forty-five. f one twenty, f zero thirteen, f two fourteen. One twenty-five plus seven over thirteen, times twenty. One thirty-five point seven seven."),
            (VGroup(chip("Mean", TEAL, 22), eq_row(["9320 ÷ 68 =", tx("137.06", s + 4, TEAL, HEAVY)], s)).arrange(RIGHT, buff=0.3),
             "Mean. Ninety-three twenty by sixty-eight: one thirty-seven point zero six."),
        ]
        lines_col(self, items, x=-1.6, y=0.85, buff=0.45)
        self.sfx("correct", -12)
        self.wait(0.8)
        self.clear_content(0.5)
        top = VGroup(tx("Median 137", 34, AMBER, HEAVY), tx("Mode 135.77", 34, LAV, HEAVY), tx("Mean 137.06", 34, TEAL, HEAVY)).arrange(RIGHT, buff=0.8).move_to([0, 1.6, 0])
        cmp = VGroup(tx("All three are close to 136–137 units,", 28, INK, SEMIBOLD),
                     tx("so the data is fairly balanced around the middle.", 28, INK, SEMIBOLD),
                     tx("Check:  3 × 137 = 411;   135.77 + 2 × 137.06 = 409.89", 26, SKY, SEMIBOLD),
                     tx("Close, as the empirical relation predicts.", 26, MUTED, SEMIBOLD)).arrange(DOWN, buff=0.32).move_to([0, -0.6, 0])
        with self.say("Compare them: all three are close, around one thirty-six to one thirty-seven units, so the data is fairly balanced around the middle."):
            self.play(FadeIn(top), run_time=0.5)
            self.play(FadeIn(cmp[0]), FadeIn(cmp[1]), run_time=0.5)
        with self.say("And check the relation: three times one thirty-seven is four eleven; mode plus two means is four oh nine point eight nine. Close, just as an empirical rule should be."):
            self.play(FadeIn(cmp[2]), run_time=0.4)
            self.play(FadeIn(cmp[3]), run_time=0.4)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 13.2 Q3", "Expenditure 1000–1500 … 4500–5000; families 24, 40, 33, 28, 30, 22, 16, 7. Mode and mean?", "modal class 1500–2000"),
              ("Ex 13.2 Q4", "Students per teacher 15–20 … 50–55; states 3, 8, 9, 10, 3, 0, 0, 2. Mode and mean?", "modal class 30–35"),
              ("Model", "Classes 0–10 … 40–50; f 4, x, 10, y, 6; n = 40; median 27. Find x and y.", "x + y = 20; median class 20–30"),
              ("Model", "Mode 45, mean 42. Find the median.", "3 Median = Mode + 2 Mean")]
        practice_board(self, "textbook exercise 13.2 + ACE model", qs,
                       "Four practice questions: two from your textbook, two ACE model questions. Pause and solve. Answers next.", hold=12)
        self.clear_content(0.5)
        answer_rows(self, [("13.2 Q3", "mode ₹1847.83,  mean ₹2662.50"), ("13.2 Q4", "mode 30.6,  mean 29.2"),
                           ("Model", "20 + (20 − 4 − x) ÷ 10 × 10 = 27  →  x = 9,  y = 11"), ("Model", "3 × Median = 45 + 84  →  Median = 43")],
                    "Answers. Mode eighteen forty-seven point eight three rupees, mean twenty-six sixty-two fifty. Mode thirty point six, mean twenty-nine point two. x nine and y eleven. And the median is forty-three.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Missing f", "one equation from n, one from the formula", SKY),
                   ("cf before", "carries the unknown, like 36 + x", CORAL),
                   ("Gaps", "± half the gap for mode and median", LAV),
                   ("Which one", "mean: compare · median: extremes · mode: most popular", TEAL),
                   ("Relation", "3 Median = Mode + 2 Mean", AMBER)],
                  ["Quick recap.", "For missing frequencies, get one equation from the total and one from the formula.", "The cf before the median class carries the unknown.",
                   "For classes with gaps, adjust by half the gap before finding the mode or median.", "Mean to compare, median when there are extremes, mode for the most popular.",
                   "And three median equals mode plus two mean."],
                  "NEXT VIDEO", "Ch 13 · Video 6:  Board Questions Solved", "Every Statistics question from the last eight board papers",
                  "Next time: we solve the Statistics questions from past board papers, one after another. See you there!")
