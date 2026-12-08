import sys
from fractions import Fraction as Fr
sys.path.insert(0, "/tmp/ace/c13")
from p13 import *
from p13 import _QB

# ------------------------------------------------------------------ number words for narration
_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def _iw(n):
    n = int(n)
    if n < 0:
        return "minus " + _iw(-n)
    if n < 20:
        return _ONES[n]
    if n < 100:
        return _TENS[n // 10] + ("" if n % 10 == 0 else "-" + _ONES[n % 10])
    if n < 1000:
        return _ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + _iw(n % 100))
    return _iw(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + _iw(n % 1000))


def w(v):
    """number (int, float, Fraction or str) to words"""
    s = num(v) if not isinstance(v, str) else v
    if "." in s:
        a, b = s.split(".")
        return _iw(int(a)) + " point " + " ".join(_ONES[int(c)] for c in b)
    return _iw(int(s))


def num(v, dp=2):
    """pretty number: 27.6, 8.05, 13"""
    if isinstance(v, Fr) and v.denominator == 1:
        return str(v.numerator)
    x = round(float(v), dp)
    if x == int(x):
        return str(int(x))
    return f"{x:.{dp}f}".rstrip("0")


def parse(c):
    a, b = c.replace("−", "-").split("–")
    return Fr(a), Fr(b)


def rng(c):
    a, b = c.split("–")
    return f"{w(a)} to {w(b)}"


# ------------------------------------------------------------------ solvers
def mean_solve(scene, classes, fs, x=-4.2, ytop=0.85):
    fs = [int(f) for f in fs]
    xs = [(parse(c)[0] + parse(c)[1]) / 2 for c in classes]
    fx = [f * xx for f, xx in zip(fs, xs)]
    sf, sfx = sum(fs), sum(fx)
    mean = sfx / sf
    rows = [[c, str(f), num(xx), num(p)] for c, f, xx, p in zip(classes, fs, xs, fx)]
    T = ftable(["class", "f", "x", "fx"], rows, cw=[1.4, 0.8, 0.9, 1.1], rh=0.42, size=22, total=["Total", str(sf), "", num(sfx)])
    T.move_to([x, 0, 0]).shift(UP * (ytop - T.get_top()[1]))
    n = len(fs)
    for r in range(n):
        for c in (2, 3):
            T.cells[r][c][1].set_opacity(0)
    T.cells[n][3][1].set_opacity(0)
    with scene.say("Class marks: " + ", ".join(w(xx) for xx in xs) + "."):
        show_table(scene, T, 0.6)
        scene.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(n)], lag_ratio=0.15), run_time=1.0)
    with scene.say("Times f: " + ", ".join(w(p) for p in fx) + ". Sigma f x is " + w(sfx) + "."):
        scene.play(LaggedStart(*[T.cells[r][3][1].animate.set_opacity(1) for r in range(n)], lag_ratio=0.15), run_time=1.0)
        scene.play(T.cells[n][3][1].animate.set_opacity(1), run_time=0.3)
    s = 30
    r1 = eq_row(["Mean =", frac("Σfx", "Σf", s, INK), "=", frac(num(sfx), str(sf), s, INK), "=", tx(num(mean), s + 6, AMBER, HEAVY)], s)
    r1.align_to([T.get_right()[0] + 0.6, 0, 0], LEFT).set_y(ytop - 1.0)
    with scene.say("Mean equals " + w(sfx) + " over " + w(sf) + ": " + w(num(mean)) + "."):
        scene.play(FadeIn(r1, shift=UP * 0.15), run_time=0.5)
        scene.sfx("correct", -12)
    return mean


def mode_solve(scene, classes, fs, y=0.35, cw=1.4):
    fs = [int(f) for f in fs]
    k = max(range(len(fs)), key=lambda i: fs[i])
    T = ftable(["class"] + classes, [["f"] + [str(f) for f in fs]], cw=[1.3] + [cw] * len(classes), rh=0.55, size=22)
    T.move_to([0, y, 0])
    l, u = parse(classes[k])
    h = u - l
    f1, f0 = fs[k], fs[k - 1] if k > 0 else 0
    f2 = fs[k + 1] if k + 1 < len(fs) else 0
    mode = l + Fr(f1 - f0, 2 * f1 - f0 - f2) * h
    with scene.say("Highest frequency " + w(f1) + ": the modal class is " + rng(classes[k]) + "."):
        show_table(scene, T, 0.5)
        box = SurroundingRectangle(VGroup(T.heads[k + 1], T.cells[0][k + 1]), color=AMBER, buff=0.03, stroke_width=5)
        scene.play(Create(box), run_time=0.4)
        labs = VGroup()
        for j, (name, col) in enumerate([("f₀", CORAL), ("f₁", AMBER), ("f₂", SKY)]):
            c = k + j - 1
            if 0 <= c < len(fs):
                labs.add(tx(name, 24, col, BOLD).next_to(T.cells[0][c + 1], DOWN, buff=0.12))
        scene.play(LaggedStart(*[FadeIn(lb, shift=UP * 0.1) for lb in labs], lag_ratio=0.3), run_time=0.6)
    s = 28
    vals = tx(f"l = {num(l)},   h = {num(h)},   f₁ = {f1},   f₀ = {f0},   f₂ = {f2}", s, INK, SEMIBOLD)
    sub = eq_row([f"Mode = {num(l)} +", frac(f"{f1} − {f0}", f"{2 * f1} − {f0} − {f2}", s, INK), f"× {num(h)}"], s)
    res = eq_row([f"= {num(l)} +", frac(str(f1 - f0), str(2 * f1 - f0 - f2), s, INK), f"× {num(h)}  =", tx(num(mode), s + 6, AMBER, HEAVY)], s)
    col = VGroup(vals, sub, res).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    col.align_to([-5.6, 0, 0], LEFT).shift(UP * (-0.95 - col.get_top()[1]))
    narr = [f"l {w(num(l))}, h {w(num(h))}, f one {w(f1)}, f zero {w(f0)}, f two {w(f2)}.",
            f"Mode equals {w(num(l))} plus {w(f1)} minus {w(f0)}, over {w(2 * f1)} minus {w(f0)} minus {w(f2)}, times {w(num(h))}.",
            f"That's {w(num(l))} plus {w(f1 - f0)} over {w(2 * f1 - f0 - f2)} times {w(num(h))}. Mode: {w(num(mode))}."]
    for m, nn in zip(col, narr):
        with scene.say(nn):
            scene.play(FadeIn(m, shift=UP * 0.15), run_time=0.45)
    scene.sfx("correct", -12)
    return mode


def median_solve(scene, classes, fs, x=-4.3, ytop=0.85):
    fs = [int(f) for f in fs]
    cfs, t = [], 0
    for f in fs:
        t += f
        cfs.append(t)
    n = t
    n2 = Fr(n, 2)
    k = next(i for i, c in enumerate(cfs) if c >= n2)
    l, u = parse(classes[k])
    h = u - l
    cf = cfs[k - 1] if k > 0 else 0
    f = fs[k]
    med = l + (n2 - cf) / f * h
    T = ftable(["class", "f", "cf"], [[c, str(a), str(b)] for c, a, b in zip(classes, fs, cfs)], cw=[1.4, 0.8, 0.9], rh=0.42, size=22)
    T.move_to([x, 0, 0]).shift(UP * (ytop - T.get_top()[1]))
    for r in range(len(fs)):
        T.cells[r][2][1].set_opacity(0)
    with scene.say("cf: " + ", ".join(w(c) for c in cfs) + ". n is " + w(n) + ", so n by two is " + w(num(n2)) + ". Median class: " + rng(classes[k]) + "."):
        show_table(scene, T, 0.5)
        scene.play(LaggedStart(*[T.cells[r][2][1].animate.set_opacity(1) for r in range(len(fs))], lag_ratio=0.2), run_time=1.2)
        hl_row(scene, T, k)
    s = 28
    vals = tx(f"l = {num(l)},  n/2 = {num(n2)},  cf = {cf},  f = {f},  h = {num(h)}", s - 2, INK, SEMIBOLD)
    sub = eq_row([f"Median = {num(l)} +", frac(f"{num(n2)} − {cf}", f"{f}", s, INK), f"× {num(h)}"], s)
    res = eq_row(["=", tx(num(med), s + 6, AMBER, HEAVY)], s)
    col = VGroup(vals, sub, res).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
    col.align_to([T.get_right()[0] + 0.5, 0, 0], LEFT).shift(UP * (ytop - 0.2 - col.get_top()[1]))
    narr = [f"l {w(num(l))}, n by two {w(num(n2))}, c f {w(cf)} from the class before, f {w(f)}, h {w(num(h))}.",
            f"Median equals {w(num(l))} plus {w(num(n2))} minus {w(cf)}, over {w(f)}, times {w(num(h))}.",
            f"Median: {w(num(med))}."]
    for m, nn in zip(col, narr):
        with scene.say(nn):
            scene.play(FadeIn(m, shift=UP * 0.15), run_time=0.45)
    scene.sfx("correct", -12)
    return med


def board_q(scene, label, color, text, intro, think=6, size=26):
    g = q_card(label, [text], color, y=2.55, size=size)
    show_q(scene, g, intro, think=think)
    return g


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 13  ·  VIDEO 6", "Every past paper:", "Board Questions Solved",
                  "Welcome back to ACE. This is the Statistics revision video. We'll solve every Statistics question from the board papers we checked, twenty nineteen to twenty twenty-six, in exam style.",
                  ["What the board has asked", "Seven one-mark questions", "2026 and 2025: question and OR",
                   "2024 and 2023: question and OR", "2022, 2020 and 2019", "An ACE model paper to try"],
                  [("First, what the past papers show, and a quick-fire round of one-markers.", 2),
                   ("Then every three-mark question, newest first, including the OR choices.", 3),
                   ("And finally, a model paper for you.", 1)])


# =================================================================== P1 evidence + one-markers
class P1(AceScene):
    part = (1, "What the board asks, and seven 1-markers")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Statistics in 12 board papers, 2015–2026", 32, INK, BOLD).move_to([0, 2.65, 0])
        data = [("Mode", 8, LAV), ("Mean", 6, TEAL), ("Median", 5, AMBER), ("Relation", 1, CORAL)]
        bars = VGroup()
        for name, v, col in data:
            lab = tx(name, 24, INK, SEMIBOLD)
            bar = Rectangle(width=0.55 * v, height=0.45, fill_color=col, fill_opacity=0.85, stroke_width=0)
            val = tx(f"{v} of 12 papers", 22, col, BOLD)
            bars.add(VGroup(lab, bar, val))
        for b in bars:
            b[0].move_to([-2.9, 0, 0], aligned_edge=RIGHT)
            b[1].next_to(b[0], RIGHT, buff=0.3)
            b[2].next_to(b[1], RIGHT, buff=0.2)
        for i, b in enumerate(bars):
            b.shift(UP * (1.75 - 0.62 * i))
        with self.say("Here's what the past papers show. We checked twelve main papers, twenty fifteen to twenty twenty-six. Statistics appeared in eight of them, every year from twenty nineteen."):
            self.play(FadeIn(hd), run_time=0.4)
        with self.say("The mode came in eight papers, the mean in six, the median in five, and the relation between them once."):
            for b in bars:
                self.play(FadeIn(b[0]), GrowFromEdge(b[1], LEFT), FadeIn(b[2]), run_time=0.5)
        facts = VGroup(tx("2026–27 blueprint: one 1-mark + one 3-mark question (4 marks).", 23, INK, SEMIBOLD),
                       tx("2024, 2025, 2026: the 3-marker was the mean, with mode or median as the OR.", 23, INK, SEMIBOLD),
                       tx("This is past evidence, not a prediction of the next paper.", 21, MUTED, SEMIBOLD)).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([0, -1.75, 0])
        if facts.width > 12.6:
            facts.scale_to_fit_width(12.6)
        with self.say("The twenty twenty-six to twenty-seven blueprint gives the chapter one one-mark and one three-mark question. In the last three papers, the three-marker was the mean, with the mode or the median as the OR choice. Remember, this is what happened before, not a promise about your paper."):
            self.play(LaggedStart(*[FadeIn(f) for f in facts], lag_ratio=0.5), run_time=1.5)
        self.wait(0.8)
        self.clear_content(0.5)

        hd = tx("Quick-fire: every 1-mark question", 32, INK, BOLD).move_to([0, 2.65, 0])
        qa = [("2021 Q23", "The value with the most repeated scores is the …", "mode", "Twenty twenty-one: the value with the most repeated scores is the mode."),
              ("2021 Q24", "Mean of the scores 1, 3, 5, 7", "16 ÷ 4 = 4", "The mean of one, three, five, seven: sixteen by four, four."),
              ("2021 Q25", "Relation among mean, mode and median", "3 Median = 2 Mean + Mode", "The relation: three median equals two mean plus mode."),
              ("2021 Q27", "Formula for the mid-point of a class", "(upper + lower) ÷ 2", "The mid-point of a class: upper limit plus lower limit, over two."),
              ("2022 Q14", "Median of 6, 4, 2, 10, 7", "sort: 2, 4, 6, 7, 10 → 6", "Twenty twenty-two: the median of six, four, two, ten, seven. Sort first: the middle is six."),
              ("2025 Q11", "Modal class: 1–3, 3–5, 5–7, 7–9; f 4, 8, 2, 2", "3–5", "Twenty twenty-five: the modal class is three to five, where the frequency is highest."),
              ("2026 Q15", "Median class: cf 3, 7, 14, 20 for 0–10 … 30–40", "n/2 = 10 → 20–30", "Twenty twenty-six: n by two is ten, the first cf to reach it is fourteen, so the median class is twenty to thirty.")]
        rows = VGroup()
        for tag, q, a, _ in qa:
            c = chip(tag, SKY, 18)
            qt = tx(q, 22, INK, SEMIBOLD)
            at = tx(a, 22, AMBER, BOLD)
            rows.add(VGroup(c, qt, at))
        for i, r in enumerate(rows):
            r[0].move_to([-6.0, 1.75 - 0.6 * i, 0], aligned_edge=LEFT)
            r[1].next_to(r[0], RIGHT, buff=0.25)
            r[2].move_to([6.9, r[0].get_y(), 0], aligned_edge=RIGHT)
            if r[1].get_right()[0] > r[2].get_left()[0] - 0.3:
                r[1].scale_to_fit_width(r[2].get_left()[0] - 0.3 - r[1].get_left()[0]).align_to(r[0], LEFT).shift(RIGHT * (r[0].width + 0.25))
        with self.say("Now a quick-fire round. Every one-mark Statistics question from these papers. Try to answer each before it appears."):
            self.play(FadeIn(hd), run_time=0.4)
        for r, (_, _, _, n) in zip(rows, qa):
            self.play(FadeIn(r[0]), FadeIn(r[1]), run_time=0.4)
            self.wait(1.5)
            with self.say(n):
                self.play(FadeIn(r[2], shift=LEFT * 0.2), run_time=0.4)
        self.close_part()


# =================================================================== P2 2026 and 2025
class P2(AceScene):
    part = (2, "2026 and 2025: question and OR")

    def construct(self):
        self.backdrop()
        self.open_part()
        board_q(self, "SSLC 2026  ·  Exam-1  ·  Q28  ·  3 marks", CORAL, "Find the mean for the following data:  Class-interval 0–10, 10–20, 20–30, 30–40, 40–50;  Frequency 4, 9, 15, 14, 8.",
                "Twenty twenty-six, question twenty-eight. Find the mean. We'll use the direct method.")
        mean_solve(self, ["0–10", "10–20", "20–30", "30–40", "40–50"], [4, 9, 15, 14, 8])
        self.wait(0.6)
        self.clear_content(0.5)
        board_q(self, "SSLC 2026  ·  Exam-1  ·  Q28 (OR)  ·  3 marks", LAV, "Find the mode for the following data:  Class-interval 5–15, 15–25, 25–35, 35–45, 45–55;  Frequency 3, 4, 8, 7, 3.",
                "The OR choice: find the mode. Twenty twenty-two's OR question had the same classes and the same frequencies three, four, eight, seven.")
        mode_solve(self, ["5–15", "15–25", "25–35", "35–45", "45–55"], [3, 4, 8, 7, 3])
        self.wait(0.6)
        self.clear_content(0.5)
        board_q(self, "SSLC 2025  ·  Exam-1  ·  Q30  ·  3 marks", AMBER, "Find the mean for the following data:  Class-interval 10–20, 20–30, 30–40, 40–50, 50–60;  Frequency 2, 3, 6, 5, 4.",
                "Twenty twenty-five, question thirty. The mean again.")
        mean_solve(self, ["10–20", "20–30", "30–40", "40–50", "50–60"], [2, 3, 6, 5, 4])
        self.wait(0.6)
        self.clear_content(0.5)
        board_q(self, "SSLC 2025  ·  Exam-1  ·  Q30 (OR)  ·  3 marks", SKY, "Find the median for the following data:  Class-interval 15–20, 20–25, 25–30, 30–35, 35–40;  Frequency 4, 5, 10, 5, 6.",
                "And its OR choice: the median.")
        median_solve(self, ["15–20", "20–25", "25–30", "30–35", "35–40"], [4, 5, 10, 5, 6])
        self.close_part()


# =================================================================== P3 2024 and 2023
class P3(AceScene):
    part = (3, "2024 and 2023: question and OR")

    def construct(self):
        self.backdrop()
        self.open_part()
        board_q(self, "SSLC 2024  ·  Exam-1  ·  Q26  ·  3 marks", LAV, "Find the mean for the following data:  Class-interval 2–6, 7–11, 12–16, 17–21, 22–26;  Frequency 2, 4, 5, 3, 1.",
                "Twenty twenty-four, question twenty-six. The mean, and notice the gaps between the classes. For the mean, gaps don't matter.")
        mean_solve(self, ["2–6", "7–11", "12–16", "17–21", "22–26"], [2, 4, 5, 3, 1])
        self.wait(0.6)
        self.clear_content(0.5)
        board_q(self, "SSLC 2024  ·  Exam-1  ·  Q26 (OR)  ·  3 marks", CORAL, "Find the mode for the following data:  Class-interval 1–5, 5–9, 9–13, 13–17, 17–21;  Frequency 1, 3, 7, 10, 9.",
                "The OR choice: the mode.")
        mode_solve(self, ["1–5", "5–9", "9–13", "13–17", "17–21"], [1, 3, 7, 10, 9])
        self.wait(0.6)
        self.clear_content(0.5)
        board_q(self, "SSLC 2023  ·  Q27  ·  3 marks", TEAL, "Find the mean for the following data:  Class-interval 1–5, 6–10, 11–15, 16–20, 21–25;  Frequency 4, 3, 2, 1, 5.",
                "Twenty twenty-three, question twenty-seven. The mean, with gaps again.")
        mean_solve(self, ["1–5", "6–10", "11–15", "16–20", "21–25"], [4, 3, 2, 1, 5])
        self.wait(0.6)
        self.clear_content(0.5)
        board_q(self, "SSLC 2023  ·  Q27 (OR)  =  SSLC 2020  ·  Q28 (OR)", AMBER, "Find the mode of the following data:  Class-interval 1–3, 3–5, 5–7, 7–9, 9–11;  Frequency 6, 9, 15, 9, 1.",
                "Its OR choice is an exact repeat: the same question was the OR in twenty twenty. Find the mode.")
        mode_solve(self, ["1–3", "3–5", "5–7", "7–9", "9–11"], [6, 9, 15, 9, 1])
        self.close_part()


# =================================================================== P4 2022 and 2020
class P4(AceScene):
    part = (4, "2022 and 2020")

    def construct(self):
        self.backdrop()
        self.open_part()
        board_q(self, "SSLC 2022  ·  Q29  ·  3 marks", SKY, "Find the mean for the following grouped data by Direct method:  Class-interval 10–20, 20–30, 30–40, 40–50, 50–60;  Frequency 2, 3, 5, 7, 3.",
                "Twenty twenty-two, question twenty-nine. The mean, by the direct method.")
        mean_solve(self, ["10–20", "20–30", "30–40", "40–50", "50–60"], [2, 3, 5, 7, 3])
        note = VGroup(tx("2022 Q29 (OR): mode of 5–15 … 45–55,", 22, MUTED, SEMIBOLD), tx("f 3, 4, 8, 7, …  Answer 33, as in 2026.", 22, MUTED, SEMIBOLD)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        note.align_to([-3.0, 0, 0], LEFT).set_y(-1.0)
        with self.say("Its OR choice was the mode table we just solved from twenty twenty-six. The formula only uses f zero, f one and f two, so the answer is thirty-three again."):
            self.play(FadeIn(note), run_time=0.4)
        self.wait(0.6)
        self.clear_content(0.5)
        board_q(self, "SSLC 2020  ·  Q28  ·  3 marks", CORAL, "Find the median of the following data:  Class-interval 20–40, 40–60, 60–80, 80–100;  Frequency 7, 15, 20, 8.",
                "Twenty twenty, question twenty-eight. The median. Its OR, the mode, was the repeat we just did.")
        median_solve(self, ["20–40", "40–60", "60–80", "80–100"], [7, 15, 20, 8])
        self.close_part()


# =================================================================== P5 2019 + the template
class P5(AceScene):
    part = (5, "2019, and the 3-mark template")

    def construct(self):
        self.backdrop()
        self.open_part()
        board_q(self, "SSLC 2019  ·  Q32  ·  3 marks", AMBER, "Calculate the median of the following frequency distribution table:  Class-interval 1–4, 4–7, 7–10, 10–13, 13–16, 16–19;  Frequency 6, 30, 40, 16, 4, 4;  Σf = 100.",
                "Twenty nineteen, question thirty-two. The median. This one is straight from textbook Exercise thirteen point three.", size=25)
        median_solve(self, ["1–4", "4–7", "7–10", "10–13", "13–16", "16–19"], [6, 30, 40, 16, 4, 4], ytop=0.7)
        self.wait(0.6)
        self.clear_content(0.5)
        board_q(self, "SSLC 2019  ·  Q32 (OR)  ·  3 marks", LAV, "Calculate the mode for the following frequency distribution table:  Class-interval 10–25, 25–40, 40–55, 55–70, 70–85, 85–100;  Frequency 2, 3, 7, 6, 6, 6.",
                "And its OR: the mode. This is textbook Example six.", size=25)
        mode_solve(self, ["10–25", "25–40", "40–55", "55–70", "70–85", "85–100"], [2, 3, 7, 6, 6, 6], cw=1.3)
        self.wait(0.6)
        self.clear_content(0.5)

        hd = tx("The 3-mark template", 34, INK, BOLD).move_to([0, 2.65, 0])
        cols = [("Mean", TEAL, ["Table: class, f, x, fx", "Totals Σf and Σfx", "Mean = Σfx ÷ Σf"]),
                ("Mode", LAV, ["Modal class: highest f", "Write l, h, f₁, f₀, f₂", "Mode formula"]),
                ("Median", AMBER, ["Table: class, f, cf", "n/2 → median class", "Median formula"])]
        grp = VGroup()
        for name, col, steps in cols:
            box = RoundedRectangle(width=4.1, height=3.6, corner_radius=0.2, stroke_color=col, stroke_width=3, fill_color=PANEL, fill_opacity=0.9)
            ttl = chip(name, col, 26).move_to(box.get_top() + DOWN * 0.45)
            st = VGroup(*[tx(f"{i + 1}.  {s}", 24, INK, SEMIBOLD) for i, s in enumerate(steps)]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            if st.width > 3.7:
                st.scale_to_fit_width(3.7)
            st.next_to(ttl, DOWN, buff=0.4)
            grp.add(VGroup(box, ttl, st))
        grp.arrange(RIGHT, buff=0.25).move_to([0, 0.2, 0])
        with self.say("So every three-marker follows one of three templates. Each is worth one mark for the table, one for the substitution, one for the answer, as typically marked."):
            self.play(FadeIn(hd), run_time=0.4)
        narr = ["Mean: class marks, f x, totals, then sigma f x over sigma f.",
                "Mode: the modal class, write l, h, f one, f zero, f two, then the formula.",
                "Median: the cf column, n by two to find the median class, then the formula with the cf of the class before."]
        for gg, nn in zip(grp, narr):
            with self.say(nn):
                self.play(FadeIn(gg, shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(self.note("Typical step marking: table 1, substitution 1, answer 1. The official key may differ.", MUTED, y=-2.55, size=18)), run_time=0.4)
        self.wait(1.0)
        self.close_part()


# =================================================================== P6 model paper
class P6(AceScene):
    part = (6, "Your turn: an ACE model paper")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Model 1 mark", "Modal class? 0–10 … 30–40; f 5, 12, 9, 4", "highest f"),
              ("Model 1 mark", "Median class? 0–5 … 15–20; cf 4, 11, 19, 25", "n/2 = 12.5"),
              ("Model 3 marks", "10–20 … 50–60; f 6, 10, 14, 12, 8. Find the mean.", "x = 15, 25, …"),
              ("Model OR", "Same table: find the mode.", "modal class 30–40"),
              ("Model 3 marks", "Same table: find the median.", "n/2 = 25")]
        practice_board(self, "ACE model questions in board style", qs,
                       "Your turn: an ACE model paper in board style. Two one-markers, then one table for the mean, the mode and the median. Pause and solve. Answers next.", hold=14)
        self.clear_content(0.5)
        answer_rows(self, [("1 mark", "10–20"), ("1 mark", "10–15"), ("Mean", "1810 ÷ 50 = 36.2"),
                           ("Mode", "30 + 4 ÷ 6 × 10 = 36.67"), ("Median", "30 + (25 − 16) ÷ 14 × 10 = 36.43")],
                    "Answers. Ten to twenty. Ten to fifteen. Mean thirty-six point two. Mode thirty-six point six seven. Median thirty-six point four three. All three close together, so the data is fairly balanced.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Past papers", "Statistics in 8 of 12, every year since 2019", SKY),
                   ("3-marker", "recently the mean, with mode or median as OR", TEAL),
                   ("Repeat", "2020 OR = 2023 OR (mode 6)", CORAL),
                   ("1-markers", "modal class, median class, formulas", LAV),
                   ("Template", "table, substitution, answer", AMBER)],
                  ["Quick recap of the chapter.", "Statistics came in eight of twelve papers, every year since twenty nineteen.",
                   "Recently the three-marker was the mean, with the mode or median as the OR.", "One question was repeated exactly.",
                   "One-markers ask for the modal class, the median class or a formula.", "And every three-marker is table, substitution, answer."],
                  "NEXT", "Chapter 13 complete", "Six videos, from the mean to board questions",
                  "That's Statistics done. Keep practising these tables, and the marks are yours. See you in the next chapter!")
