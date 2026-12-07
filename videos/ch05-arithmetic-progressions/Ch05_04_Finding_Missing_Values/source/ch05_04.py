import sys
sys.path.insert(0, "/tmp/ace")
from ace import *


def solve_block(scene, lines, narr, x=-6.2, y=0.4, size=32, hl_last=True):
    g = steps_col(lines, x=x, y=y, size=size, hl={len(lines) - 1} if hl_last else set())
    for l, n in zip(g, narr):
        if n:
            with scene.say(n):
                scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
        else:
            scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
            scene.wait(0.4)
    return g


def slot(label, color, w=1.7, h=1.2, size=44):
    b = RoundedRectangle(corner_radius=0.2, width=w, height=h, stroke_color=color, stroke_width=4,
                         fill_color=PANEL, fill_opacity=1)
    t = tx(label, size, color, BOLD).move_to(b)
    return VGroup(b, t)


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 5  ·  VIDEO 4", "Working backwards:", "Finding Missing Values",
                  "Welcome back to ACE. In video two we used the nth term formula forwards: given {a|ay}, d and n, find the term. Today we run it backwards, and find whatever is missing.",
                  ["One formula, four unknowns", "Which term is it? Finding n", "Is this number in the AP at all?",
                   "Missing terms in the middle", "Two terms given: find a and d", "From the end, and Sₙ − Sₙ₋₁", "Practice with hints"],
                  [("First, the big idea: one formula hides four quantities. Then we find n, the position of a term.", 2),
                   ("Then, how to prove a number is not in an AP, and how to fill missing boxes.", 2),
                   ("After that, the classic two-terms-given question, terms from the end, and a neat board shortcut.", 2),
                   ("And finally, practice from your textbook, with hints.", 1)])


# =================================================================== P1 four unknowns
class P1(AceScene):
    part = (1, "One formula, four unknowns")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("aₙ  =  a  +  (n − 1) d", 64, INK, BOLD).move_to([0, 1.9, 0])
        with self.say("Here is the formula you already know: {a|ay} n equals {a|ay}, plus n minus one, times d."):
            self.play(Write(hd), run_time=1.4)
        names = [("aₙ", "the term", AMBER), ("a", "first term", TEAL), ("n", "position", SKY), ("d", "common diff.", LAV)]
        slots = VGroup(*[VGroup(slot(s, c), tx(l, 22, MUTED).shift(DOWN * 0.95)) for s, l, c in names]).arrange(RIGHT, buff=0.9).move_to([0, -0.2, 0])
        for s in slots:
            s[1].next_to(s[0], DOWN, buff=0.18)
        with self.say("Look closely. It connects four quantities: the term {a|ay} n, the first term {a|ay}, the position n, and the common difference d."):
            self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.3) for s in slots], lag_ratio=0.3), run_time=1.8)
            self.sfx("pop", -14)
        rule = tx("Know any 3  →  find the 4th", 40, GREEN, BOLD).move_to([0, -2.1, 0])
        with self.say("And here is the key idea of this whole video. If you know any three of them, you can always find the fourth."):
            self.play(FadeIn(rule, scale=0.8), run_time=0.7)
            self.sfx("chime", -12)
        # cycle the question mark
        for i in range(4):
            q = slot("?", CORAL)
            q.move_to(slots[i][0])
            self.play(FadeIn(q, scale=0.6), run_time=0.35)
            self.sfx("tick", -16)
            self.wait(0.45)
            self.play(FadeOut(q), run_time=0.3)
        self.clear_content(0.5)

        # Ex 5.2 Q1 table
        g = q_card("Textbook  Exercise 5.2  ·  Q1", ["Fill in the blanks in the table: a is the first term, d the common difference and aₙ the nth term."], AMBER, y=2.55, size=26)
        self.play(FadeIn(g, shift=DOWN * 0.2), run_time=0.6)
        rows = [("(i)", "7", "3", "8", "?"), ("(ii)", "−18", "?", "10", "0"), ("(iii)", "?", "−3", "18", "−5"),
                ("(iv)", "−18.9", "2.5", "?", "3.6"), ("(v)", "3.5", "0", "105", "?")]
        ans = ["28", "2", "46", "10", "3.5"]
        work = ["7 + 7×3 = 28", "0 = −18 + 9d  →  d = 2", "−5 = a + 17(−3)  →  a = 46", "3.6 = −18.9 + (n−1)2.5  →  n = 10", "d = 0: every term is 3.5"]
        xs = [-5.6, -4.3, -2.9, -1.6, -0.2]
        head = VGroup(*[tx(h, 26, MUTED, BOLD).move_to([x, 1.05, 0]) for h, x in zip(["", "a", "d", "n", "aₙ"], xs)])
        tab = VGroup()
        for r_i, r in enumerate(rows):
            y = 0.45 - r_i * 0.62
            row = VGroup(*[tx(v, 28, CORAL if v == "?" else INK, BOLD).move_to([x, y, 0]) for v, x in zip(r, xs)])
            tab.add(row)
        with self.say("Let's warm up with exercise five point two, question one. Each row hides one of the four. Spot which one is missing."):
            self.play(FadeIn(head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in tab], lag_ratio=0.2), run_time=1.6)
        self.pause_timer(6, pos=(5.8, -2.2, 0), label="Try it")
        lines = ["Row one: a eight is seven plus seven times three, twenty-eight.",
                 "Row two: zero equals minus eighteen plus nine d, so d is two.",
                 "Row three: minus five equals {a|ay} plus seventeen times minus three. So {a|ay} is forty-six.",
                 "Row four: three point six equals minus eighteen point nine, plus n minus one times two point five. That gives n minus one equals nine, so n is ten.",
                 "Row five: d is zero, so every term is three point five. Even the hundred and fifth!"]
        for i, l in enumerate(lines):
            qm = tab[i][rows[i].index("?")]
            new = tx(ans[i], 28, GREEN, BOLD).move_to(qm)
            w = tx(work[i], 24, MUTED, SEMIBOLD).move_to([0, tab[i].get_y(), 0]).align_to([1.2, 0, 0], LEFT)
            with self.say(l):
                self.play(FadeIn(w, shift=LEFT * 0.2), run_time=0.5)
                self.play(Transform(qm, new), run_time=0.5)
                self.sfx("correct", -16)
        self.close_part()


# =================================================================== P2 find n
class P2(AceScene):
    part = (2, "Which term is it? Finding n")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 4", ["Which term of the AP : 21, 18, 15, . . . is −81? Also, is any term 0? Give reason for your answer."], AMBER, y=2.55, size=27)
        show_q(self, g, "Textbook example four. Which term of the AP twenty-one, eighteen, fifteen, is minus eighty-one? And is any term zero?")
        # number line picture
        nl = NumberLine(x_range=[-90, 30, 10], length=12, include_numbers=False, color=DIM, stroke_width=3).move_to([0, 0.6, 0])
        labs = VGroup(*[tx(str(v), 18, MUTED).next_to(nl.n2p(v), DOWN, buff=0.15) for v in range(-60, 30, 20)])
        d21 = Dot(nl.n2p(21), color=TEAL, radius=0.11)
        d81 = Dot(nl.n2p(-81), color=CORAL, radius=0.11)
        l21 = tx("21", 22, TEAL, BOLD).next_to(d21, UP, buff=0.15)
        l81 = tx("−81", 22, CORAL, BOLD).next_to(d81, UP, buff=0.15)
        with self.say("Picture it. We start at twenty-one and keep stepping back by three. Somewhere far to the left is minus eighty-one. How many steps does it take?"):
            self.play(Create(nl), FadeIn(labs), run_time=0.8)
            self.play(FadeIn(d21, scale=0.5), FadeIn(l21), FadeIn(d81, scale=0.5), FadeIn(l81), run_time=0.6)
            hops = VGroup()
            for k in range(34):
                a_ = nl.n2p(21 - 3 * k); b_ = nl.n2p(21 - 3 * (k + 1))
                hops.add(ArcBetweenPoints(a_ + UP * 0.05, b_ + UP * 0.05, angle=PI / 1.6, color=AMBER, stroke_width=2.5))
            self.play(LaggedStart(*[Create(h) for h in hops], lag_ratio=0.25), run_time=3.2)
        cnt = tx("34 jumps  →  35th term", 30, AMBER, BOLD).move_to([0, -0.5, 0])
        with self.say("Thirty-four jumps of minus three. And thirty-four jumps means we land on the thirty-fifth term, because the first term needs no jump. Now let's get that with the formula, no counting."):
            self.play(FadeIn(cnt, shift=UP * 0.2), run_time=0.6)
        self.play(FadeOut(VGroup(nl, labs, d21, d81, l21, l81, hops, cnt)), run_time=0.5)
        lines = ["a = 21,   d = 18 − 21 = −3,   aₙ = −81", "aₙ = a + (n − 1)d", "−81 = 21 + (n − 1)(−3)", "−81 − 21 = −3(n − 1)   →   −102 = −3(n − 1)",
                 "n − 1 = 34   →   n = 35", "−81 is the 35th term"]
        narr = ["Write what we know: {a|ay} is twenty-one, d is minus three, and the term {a|ay} n is minus eighty-one. The unknown is n.",
                "Write the formula.", "Substitute.", "Move twenty-one across: minus one hundred two equals minus three, into n minus one.",
                "Divide by minus three: n minus one is thirty-four, so n is thirty-five.", "Minus eighty-one is the thirty-fifth term. It matches our picture."]
        solve_block(self, lines, narr, x=-5.8, y=1.2, size=30)
        self.clear_content(0.5)

        # is any term 0
        hd = tx("Is any term 0?", 38, INK, BOLD).move_to([0, 2.5, 0])
        lines = ["21 + (n − 1)(−3) = 0", "3(n − 1) = 21", "n − 1 = 7   →   n = 8", "Yes: the 8th term is 0   (n is a whole number ✓)"]
        narr = ["Second part: is any term zero? Set {a|ay} n equal to zero.", "So three times n minus one equals twenty-one.",
                "n minus one is seven, so n is eight.", "n came out as a whole number, so yes: the eighth term is zero. Check: twenty-one, eighteen, fifteen, twelve, nine, six, three, zero. Eighth!"]
        self.play(FadeIn(hd), run_time=0.4)
        solve_block(self, lines, narr, x=-5.0, y=1.6, size=32)
        self.clear_content(0.5)

        # 2026 Q19 OR
        g = q_card("SSLC 2026  ·  Q19 (OR)  ·  2 marks", ["Find the number of terms of the arithmetic progression 100, 96, 92, . . . 12 using formula."], LAV, y=2.5, size=28)
        show_q(self, g, "This exact type came in the twenty twenty-six board paper, question nineteen, the OR choice. Find the number of terms of the AP one hundred, ninety-six, ninety-two, up to twelve. Pause and try it.", think=8)
        lines = ["a = 100,   d = 96 − 100 = −4,   aₙ = 12", "12 = 100 + (n − 1)(−4)", "−88 = −4(n − 1)", "n − 1 = 22   →   n = 23", "There are 23 terms"]
        narr = ["{a|ay} is one hundred, d is minus four, and the last term is twelve.", "Substitute into the formula.",
                "Subtract one hundred: minus eighty-eight equals minus four into n minus one.", "So n minus one is twenty-two, and n is twenty-three.",
                "Twenty-three terms. Notice: 'number of terms' is the same as 'which term is the last one'."]
        sb = solve_block(self, lines, narr, x=-5.6, y=1.2, size=31)
        self.clear_content(0.5)

        # Example 7
        g = q_card("Textbook  Example 7", ["How many two-digit numbers are divisible by 3?"], SKY, y=2.5, size=30)
        show_q(self, g, "Example seven. How many two-digit numbers are divisible by three? This one hides the AP inside a sentence.")
        seq, cm = seq_row(["12", "15", "18", "…", "99"], SKY, y=0.9, buff=0.55, w=1.3, h=0.95, size=38)
        with self.say("First, build the AP. The smallest two-digit multiple of three is twelve. The largest is ninety-nine. In between, they go up by three."):
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in seq], lag_ratio=0.2), FadeIn(cm), run_time=1.4)
        lines = ["a = 12,   d = 3,   aₙ = 99", "99 = 12 + (n − 1) × 3", "87 = 3(n − 1)   →   n − 1 = 29", "n = 30 two-digit numbers"]
        narr = ["So {a|ay} is twelve, d is three, and the last term is ninety-nine.", "Substitute.", "Eighty-seven equals three into n minus one, so n minus one is twenty-nine.",
                "n is thirty. There are thirty two-digit numbers divisible by three."]
        solve_block(self, lines, narr, x=-4.2, y=-0.1, size=30)
        self.close_part()


# =================================================================== P3 is it a term?
class P3(AceScene):
    part = (3, "Is this number in the AP?")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 6", ["Check whether 301 is a term of the list of numbers 5, 11, 17, 23, . . ."], AMBER, y=2.5, size=28)
        show_q(self, g, "Example six. Is three hundred one a term of the list five, eleven, seventeen, twenty-three?")
        lines = ["11 − 5 = 17 − 11 = 23 − 17 = 6   →  AP,  a = 5,  d = 6", "301 = 5 + (n − 1) × 6", "296 = 6(n − 1)   →   n − 1 = 296/6", "n = 302/6 = 151/3 = 50⅓"]
        narr = ["First check it is an AP: the difference is six every time. So {a|ay} is five and d is six.",
                "Suppose three hundred one is the nth term.", "Then two hundred ninety-six equals six into n minus one.",
                "So n is one hundred fifty-one by three. Fifty and one third."]
        sb = solve_block(self, lines, narr, x=-5.8, y=1.25, size=30, hl_last=False)
        # visual: positions are whole numbers
        pos = VGroup()
        for k, v in enumerate([49, 50, 51]):
            pos.add(VGroup(tile(f"a{['₄₉','₅₀','₅₁'][k]}", TEAL, w=1.35, h=0.85, size=32), tx(str(5 + (v - 1) * 6), 26, INK, BOLD)))
        for p in pos:
            p[1].next_to(p[0], DOWN, buff=0.15)
        pos.arrange(RIGHT, buff=1.4).move_to([0, -0.35, 0])
        gap = tx("301?", 30, CORAL, BOLD).move_to((pos[1].get_center() + pos[2].get_center()) / 2 + DOWN * 0.3)
        with self.say("But n is a position: first, second, fiftieth. There is no fifty-and-a-third position! The fiftieth term is two ninety-nine, the fifty-first is three hundred five. Three hundred one falls in the gap."):
            self.play(FadeOut(sb[:3]), sb[3].animate.move_to([0, 1.15, 0]), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in pos], lag_ratio=0.3), run_time=1.2)
            self.play(FadeIn(gap, scale=1.4), run_time=0.5)
            self.sfx("wrong", -14)
        concl = tx("n is not a natural number  →  301 is NOT a term", 32, CORAL, BOLD).move_to([0, -1.9, 0])
        with self.say("So the rule is: if n comes out as a fraction, or zero, or negative, the number is not a term of the AP. Write that reason in the exam."):
            self.play(FadeIn(concl, shift=UP * 0.2), run_time=0.6)
        self.clear_content(0.5)

        rule = formula_box("Is x a term?   Solve for n:  natural number → yes,  otherwise → no", GREEN, 30, "TEST")
        rule.move_to([0, 0.6, 0])
        with self.say("Keep this test in your pocket. Solve for n. A natural number means yes. Anything else means no."):
            self.play(FadeIn(rule, scale=0.9), run_time=0.7)
            self.sfx("chime", -12)
        tryq = q_card("Textbook  Exercise 5.2  ·  Q6", ["Check whether −150 is a term of the AP : 11, 8, 5, 2 . . ."], LAV, y=-1.3, size=28)
        with self.say("Try exercise five point two, question six. Is minus one hundred fifty a term of eleven, eight, five, two? The answer is in the practice section."):
            self.play(FadeIn(tryq, shift=UP * 0.2), run_time=0.6)
        self.pause_timer(6, pos=(5.8, -2.4, 0), label="Try it")
        self.close_part()


# =================================================================== P4 missing terms in boxes
class P4(AceScene):
    part = (4, "Missing terms in the middle")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = mcq_card("SSLC 2024  ·  Q7  ·  1 mark", ["If 2, x, 26 are in Arithmetic progression, then the value of x is"], ["12", "14", "28", "24"], AMBER, y=1.4)
        show_mcq(self, g, "A one-mark warm-up from twenty twenty-four. If two, x, twenty-six are in AP, find x.", think=4)
        lines = ["x − 2 = 26 − x", "2x = 28   →   x = 14"]
        sb = steps_col(lines, x=-3.0, y=-0.6, size=32, hl={1})
        with self.say("Equal gaps: x minus two equals twenty-six minus x. So two x is twenty-eight, and x is fourteen. Option B."):
            self.play(FadeIn(sb[0], shift=UP * 0.15), run_time=0.5)
            self.play(FadeIn(sb[1], shift=UP * 0.15), run_time=0.5)
            mark_option(self, g, 1, True)
        tip = tx("Middle term = average of its neighbours:  x = (2 + 26)/2", 26, SKY, SEMIBOLD).move_to([0, -2.3, 0])
        with self.say("Shortcut: the middle one of three AP terms is the average of the other two. Two plus twenty-six, by two, fourteen. Twenty twenty-one asked the same with four, x, ten: the answer is seven."):
            self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.6)
        self.clear_content(0.5)

        # Ex 5.2 Q3 (ii)
        g = q_card("Textbook  Exercise 5.2  ·  Q3 (ii)", ["Find the missing terms in the boxes:   □ , 13, □ , 3"], SKY, y=2.5, size=30)
        show_q(self, g, "Now with more boxes. Exercise five point two, question three, part two: box, thirteen, box, three.")
        vals = ["?", "13", "?", "3"]
        row, cm = seq_row(vals, SKY, y=0.7, buff=0.6, w=1.4, h=1.05, size=44)
        for i in (0, 2):
            row[i][2].set_color(CORAL)
        with self.say("Label the positions: these are the first, second, third and fourth terms. So {a|ay} two is thirteen, and {a|ay} four is three."):
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in row], lag_ratio=0.2), FadeIn(cm), run_time=1.2)
            idx = VGroup(*[tx(f"a{s}", 22, MUTED, BOLD).next_to(row[i], UP, buff=0.15) for i, s in enumerate(["₁", "₂", "₃", "₄"])])
            self.play(FadeIn(idx), run_time=0.5)
        j1 = jump_arc(row[1], row[2], "+d", AMBER)
        j2 = jump_arc(row[2], row[3], "+d", AMBER)
        with self.say("From {a|ay} two to {a|ay} four there are two jumps of d. Two d equals three minus thirteen, minus ten. So d is minus five."):
            self.play(Create(j1), Create(j2), run_time=0.8)
            eq = tx("2d = 3 − 13 = −10   →   d = −5", 32, AMBER, BOLD).move_to([0, -1.3, 0])
            self.play(FadeIn(eq, shift=UP * 0.2), run_time=0.5)
        with self.say("Now fill in: thirteen plus five backwards gives eighteen. Thirteen minus five gives eight."):
            for i, v in [(0, "18"), (2, "8")]:
                n = tx(v, 44, GREEN, BOLD).move_to(row[i][2])
                self.play(Transform(row[i][2], n), run_time=0.5)
                self.sfx("correct", -16)
        ans = tx("18, 13, 8, 3", 36, GREEN, BOLD).move_to([0, -2.2, 0])
        self.play(FadeIn(ans), run_time=0.4)
        self.wait(0.8)
        self.clear_content(0.5)

        # Ex 5.2 Q3 (iv)
        g = q_card("Textbook  Exercise 5.2  ·  Q3 (iv)", ["Find the missing terms in the boxes:   −4, □ , □ , □ , □ , 6"], LAV, y=2.5, size=30)
        show_q(self, g, "Part four. Minus four, four boxes, then six. Pause and try it first.", think=6)
        vals = ["−4", "?", "?", "?", "?", "6"]
        row, cm = seq_row(vals, LAV, y=0.7, buff=0.35, w=1.3, h=1.0, size=40)
        for i in range(1, 5):
            row[i][2].set_color(CORAL)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in row], lag_ratio=0.15), FadeIn(cm), run_time=1.2)
        arcs = VGroup(*[jump_arc(row[i], row[i + 1], "d", AMBER, size=22) for i in range(5)])
        with self.say("Six is the sixth term, so there are five jumps from minus four to six. Five d equals six minus minus four, which is ten. d is two."):
            self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.2), run_time=1.2)
            eq = tx("5d = 6 − (−4) = 10   →   d = 2", 32, AMBER, BOLD).move_to([0, -1.5, 0])
            self.play(FadeIn(eq, shift=UP * 0.2), run_time=0.5)
        with self.say("So the boxes are minus two, zero, two and four."):
            for i, v in zip(range(1, 5), ["−2", "0", "2", "4"]):
                n = tx(v, 40, GREEN, BOLD).move_to(row[i][2])
                self.play(Transform(row[i][2], n), run_time=0.35)
                self.sfx("pop", -16)
        tip = tx("Jumps between two known terms = difference of their positions", 26, SKY, SEMIBOLD).move_to([0, -2.4, 0])
        with self.say("The lesson: count the jumps between the two terms you know. The number of jumps is the difference of their positions."):
            self.play(FadeIn(tip), run_time=0.5)
        self.close_part()


# =================================================================== P5 two terms given
class P5(AceScene):
    part = (5, "Two terms given: find a and d")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 5", ["Determine the AP whose 3rd term is 5 and the 7th term is 9."], AMBER, y=2.5, size=30)
        show_q(self, g, "Example five. Determine the AP whose third term is five and seventh term is nine.")
        # method 1: equations
        m1 = chip("Method 1: two equations", TEAL, 22).move_to([-3.4, 1.35, 0])
        e = steps_col(["a + 2d = 5   …(1)", "a + 6d = 9   …(2)", "(2) − (1):   4d = 4   →   d = 1", "a = 5 − 2(1) = 3"], x=-6.2, y=0.85, size=29, hl={3})
        with self.say("Method one, the textbook way. Write each term with the formula. {a|ay} three is {a|ay} plus two d, equals five. {a|ay} seven is {a|ay} plus six d, equals nine."):
            self.play(FadeIn(m1), run_time=0.4)
            self.play(FadeIn(e[0], shift=UP * 0.15), run_time=0.5)
            self.play(FadeIn(e[1], shift=UP * 0.15), run_time=0.5)
        with self.say("Subtract the first from the second: {a|ay} cancels, and four d equals four. So d is one. Then {a|ay} is five minus two, three."):
            self.play(FadeIn(e[2], shift=UP * 0.15), run_time=0.5)
            self.play(FadeIn(e[3], shift=UP * 0.15), run_time=0.5)
        # method 2: jumps
        m2 = chip("Method 2: count the jumps", LAV, 22).move_to([3.4, 1.35, 0])
        dots = VGroup(*[Dot([0.75 + i * 0.9, 0.25, 0], radius=0.11, color=MUTED) for i in range(7)])
        a3 = VGroup(Circle(radius=0.3, color=TEAL, stroke_width=4).move_to(dots[2]), tx("5", 32, TEAL, BOLD).next_to(dots[2], UP, buff=0.3))
        a7 = VGroup(Circle(radius=0.3, color=TEAL, stroke_width=4).move_to(dots[6]), tx("9", 32, TEAL, BOLD).next_to(dots[6], UP, buff=0.3))
        idx = VGroup(*[tx(f"a{s}", 24, MUTED, SEMIBOLD).next_to(dots[i], DOWN, buff=0.45) for i, s in enumerate("₁₂₃₄₅₆₇")])
        arcs = VGroup(*[ArcBetweenPoints(dots[i].get_center() + DOWN * 0.05, dots[i + 1].get_center() + DOWN * 0.05, angle=PI / 1.5, color=AMBER, stroke_width=4) for i in range(2, 6)])
        res = steps_col(["4 jumps cover 9 − 5 = 4", "d = 1,  a = 5 − 2d = 3"], x=0.75, y=-0.95, size=28, hl={1})
        with self.say("Method two, faster for a one or two marker. From the third term to the seventh term is four jumps. Those four jumps cover nine minus five, which is four. So each jump, d, is one."):
            self.play(FadeIn(m2), FadeIn(dots), FadeIn(idx), run_time=0.6)
            self.play(FadeIn(a3), FadeIn(a7), run_time=0.5)
            self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.3), run_time=1.2)
            self.play(FadeIn(res[0]), run_time=0.4)
        with self.say("And walking back two jumps from five gives {a|ay} equals three."):
            self.play(FadeIn(res[1]), run_time=0.4)
        ans = tx("AP:  3, 4, 5, 6, 7, …", 38, GREEN, BOLD).move_to([0, -2.4, 0])
        with self.say("Both methods agree. The AP is three, four, five, six, seven, and so on."):
            self.play(FadeIn(ans, scale=0.9), run_time=0.6)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        sc = formula_box("aₘ − aₖ = (m − k) d", LAV, 50, "JUMP RULE")
        sc.move_to([0, 0.5, 0])
        with self.say("Here's the jump rule as a formula: {a|ay} m minus {a|ay} k equals m minus k, times d. Any two terms give you d straight away."):
            self.play(FadeIn(sc, scale=0.9), run_time=0.7)
            self.sfx("chime", -12)
        ex = tx("Ex 5.2 Q10:  a₁₇ exceeds a₁₀ by 7   →   7d = 7   →   d = 1", 28, INK, SEMIBOLD).move_to([0, -1.5, 0])
        with self.say("For example, exercise five point two, question ten: the seventeenth term exceeds the tenth term by seven. That's seven jumps worth seven, so d is one. Done in one line!"):
            self.play(FadeIn(ex, shift=UP * 0.2), run_time=0.6)
        self.clear_content(0.5)

        # Ex 5.2 Q7
        g = q_card("Textbook  Exercise 5.2  ·  Q7", ["Find the 31st term of an AP whose 11th term is 38 and the 16th term is 73."], SKY, y=2.5, size=28)
        show_q(self, g, "Exercise five point two, question seven. Find the thirty-first term of an AP whose eleventh term is thirty-eight and sixteenth term is seventy-three. Try it with the jump rule.", think=8)
        lines = ["a₁₆ − a₁₁ = 5d   →   73 − 38 = 35 = 5d   →   d = 7", "a₁₁ = a + 10d   →   38 = a + 70   →   a = −32",
                 "a₃₁ = a + 30d = −32 + 30 × 7 = −32 + 210", "a₃₁ = 178"]
        narr = ["From the eleventh to the sixteenth term is five jumps. Five d is thirty-five, so d is seven.",
                "Now find {a|ay}: thirty-eight equals {a|ay} plus ten d, which is {a|ay} plus seventy. So {a|ay} is minus thirty-two.",
                "Then {a|ay} thirty-one is {a|ay} plus thirty d: minus thirty-two plus two hundred ten.", "One hundred seventy-eight."]
        solve_block(self, lines, narr, x=-5.9, y=1.2, size=29)
        alt = tx("Even faster:  a₃₁ = a₁₆ + 15d = 73 + 105 = 178", 26, SKY, SEMIBOLD).move_to([0, -1.9, 0])
        with self.say("Even faster: from the sixteenth term to the thirty-first is fifteen jumps. Seventy-three plus one hundred five, one seventy-eight. Same answer, no need for {a|ay}!"):
            self.play(FadeIn(alt, shift=UP * 0.2), run_time=0.6)
        self.close_part()


# =================================================================== P6 from the end, Sn - Sn-1
class P6(AceScene):
    part = (6, "From the end, and Sₙ − Sₙ₋₁")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 8", ["Find the 11th term from the last term (towards the first term) of the AP : 10, 7, 4, . . ., −62."], AMBER, y=2.5, size=27)
        show_q(self, g, "Example eight. Find the eleventh term from the last term of the AP ten, seven, four, up to minus sixty-two.")
        # reverse trick visual
        fwd, cmf = seq_row(["10", "7", "4", "…", "−62"], AMBER, y=0.9, buff=0.5, w=1.3, h=0.9, size=36)
        with self.say("The smart way: turn the AP around. Read it backwards, starting from minus sixty-two."):
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in fwd], lag_ratio=0.15), FadeIn(cmf), run_time=1.0)
            rev, cmr = seq_row(["−62", "−59", "−56", "…", "10"], TEAL, y=-0.4, buff=0.5, w=1.3, h=0.9, size=36)
            self.play(TransformFromCopy(fwd[4], rev[0]), TransformFromCopy(fwd[0], rev[4]), run_time=1.0)
            self.play(FadeIn(rev[1:4]), FadeIn(cmr), run_time=0.6)
        lines = ["Reversed:  a = −62,   d = +3", "11th term = −62 + (11 − 1) × 3 = −62 + 30", "= −32"]
        sb = steps_col(lines, x=-4.6, y=-1.15, size=29, hl={2})
        with self.say("Backwards, the first term is minus sixty-two and the common difference flips sign: plus three. Now the eleventh term from the end is just the eleventh term of this new AP."):
            self.play(FadeIn(sb[0], shift=UP * 0.15), run_time=0.5)
        with self.say("Minus sixty-two plus ten times three. Minus sixty-two plus thirty, minus thirty-two."):
            self.play(FadeIn(sb[1], shift=UP * 0.15), run_time=0.5)
            self.play(FadeIn(sb[2], shift=UP * 0.15), run_time=0.5)
            self.sfx("correct", -12)
        rule = tx("kth term from the end = l − (k − 1) d", 24, SKY, BOLD).move_to([2.2, -2.45, 0])
        with self.say("As a formula: the k-th term from the end is l, minus k minus one, times d, where l is the last term. The textbook also does it by first finding the number of terms: twenty-five terms, so the eleventh from the end is the fifteenth. Same answer."):
            self.play(FadeIn(rule), run_time=0.5)
        self.clear_content(0.5)

        # Sn - Sn-1
        hd = tx("A board favourite:  aₙ = Sₙ − Sₙ₋₁", 40, INK, BOLD).move_to([0, 2.6, 0])
        bars_n = VGroup(*[Rectangle(width=1.1, height=0.55, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.3) for _ in range(6)]).arrange(RIGHT, buff=0.08)
        bars_n.move_to([0, 1.2, 0])
        lab_n = tx("S₆ = first 6 terms", 24, TEAL, BOLD).next_to(bars_n, UP, buff=0.15)
        bars_m = VGroup(*[Rectangle(width=1.1, height=0.55, stroke_color=LAV, stroke_width=3, fill_color=LAV, fill_opacity=0.3) for _ in range(5)]).arrange(RIGHT, buff=0.08)
        bars_m.align_to(bars_n, LEFT).set_y(0.2)
        lab_m = tx("S₅ = first 5 terms", 24, LAV, BOLD).next_to(bars_m, DOWN, buff=0.15)
        with self.say("One more idea that the board loves. S six is the first six terms added. S five is the first five. What is left when you take one from the other?"):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(b) for b in bars_n], lag_ratio=0.1), FadeIn(lab_n), run_time=0.9)
            self.play(LaggedStart(*[FadeIn(b) for b in bars_m], lag_ratio=0.1), FadeIn(lab_m), run_time=0.9)
        with self.say("Just the sixth term! Everything else cancels."):
            self.play(bars_n[:5].animate.set_opacity(0.15), bars_m.animate.set_opacity(0.15), run_time=0.6)
            self.play(bars_n[5].animate.set_fill(AMBER, 0.8).set_stroke(AMBER), run_time=0.5)
            a6 = tx("a₆", 26, BG, BOLD).move_to(bars_n[5])
            self.play(FadeIn(a6), run_time=0.3)
            self.sfx("pop", -12)
        self.clear_content(0.5)

        g = q_card("SSLC 2024  ·  Exam-1  ·  Q13  ·  1 mark", ["In an Arithmetic progression, sum of the first six terms and sum of the first five terms are 78 and 55 respectively. Then find the sixth term of the progression."], LAV, y=2.4, size=27)
        show_q(self, g, "Exactly that came in twenty twenty-four, question thirteen. Sum of the first six terms is seventy-eight, of the first five is fifty-five. Find the sixth term.", think=4)
        sb = steps_col(["a₆ = S₆ − S₅ = 78 − 55", "a₆ = 23"], x=-4.0, y=0.4, size=36, hl={1})
        with self.say("{a|ay} six equals S six minus S five. Seventy-eight minus fifty-five, twenty-three. One mark, in one line."):
            self.play(FadeIn(sb[0], shift=UP * 0.15), run_time=0.5)
            self.play(FadeIn(sb[1], shift=UP * 0.15), run_time=0.5)
            self.sfx("correct", -12)
        self.clear_content(0.5)
        g = mcq_card("SSLC 2021  ·  Q9  ·  1 mark", ["The sum of the first 10 terms of an AP is 155 and the sum of", "the first 9 terms of the same progression is 126.", "Then the 10th term of the progression is"], ["27", "126", "29", "25"], SKY, y=1.0)
        show_mcq(self, g, "And twenty twenty-one, question nine, as a multiple choice: S ten is one fifty-five, S nine is one twenty-six. Find the tenth term.", think=4)
        with self.say("One fifty-five minus one twenty-six is twenty-nine. Option C."):
            mark_option(self, g, 2, True)
        note = tx("Same idea returns as a 4-mark question (2024 Q35) in Video 6.", 24, MUTED).move_to([0, -1.9, 0])
        with self.say("And in twenty twenty-four, this same idea was the start of a four-mark question. We'll solve that one fully in video six."):
            self.play(FadeIn(note), run_time=0.5)
        self.close_part()


# =================================================================== P7 practice
class P7(AceScene):
    part = (7, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 5.2 Q4", "Which term of the AP : 3, 8, 13, 18, … is 78?", "78 = 3 + (n − 1)5"),
              ("Ex 5.2 Q5(i)", "Number of terms of 7, 13, 19, …, 205", "205 = 7 + (n − 1)6"),
              ("Ex 5.2 Q6", "Is −150 a term of 11, 8, 5, 2, …?", "solve for n; is it a natural number?"),
              ("Ex 5.2 Q9", "a₃ = 4 and a₉ = −8. Which term is zero?", "6d = −12; then a = 4 − 2d"),
              ("Ex 5.2 Q13", "How many three-digit numbers are divisible by 7?", "AP 105, 112, …, 994"),
              ("Ex 5.2 Q17", "20th term from the last term of 3, 8, 13, …, 253", "reverse it: a = 253, d = −5")]
        practice_board(self, "textbook exercise 5.2: one of each type from this video", qs,
                       "Six practice questions from exercise five point two, one of each type we did today. Pause the video and solve them all. The answers come next.", hold=10)
        self.clear_content(0.5)
        hd = tx("Answers", 40, GREEN, BOLD).move_to([0, 2.6, 0])
        ans = [("Q4", "n = 16  (16th term)"), ("Q5(i)", "n = 34 terms"), ("Q6", "n − 1 = 161/3 → not a natural number → NOT a term"),
               ("Q9", "d = −2, a = 8 → 5th term is 0"), ("Q13", "994 = 105 + 7(n − 1) → n = 128"), ("Q17", "253 − 19 × 5 = 158")]
        rows = VGroup(*[VGroup(chip(r, PANEL2, 18, AMBER, h=0.5), tx(a, 27, INK, SEMIBOLD)).arrange(RIGHT, buff=0.35) for r, a in ans])
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, -0.2, 0])
        with self.say("Answers. Question four: the sixteenth term. Question five: thirty-four terms. Question six: n is not a natural number, so minus one fifty is not a term. Question nine: the fifth term is zero. Question thirteen: one hundred twenty-eight numbers. And question seventeen: one hundred fifty-eight."):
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
                  [("Big idea", "aₙ = a + (n − 1)d links 4 values: know 3, find the 4th", TEAL),
                   ("Find n", "substitute, solve; n must be a natural number", SKY),
                   ("Not a term", "n is a fraction, zero or negative → not in the AP", CORAL),
                   ("Two terms", "aₘ − aₖ = (m − k)d gives d at once", LAV),
                   ("Shortcuts", "kth from end = l − (k − 1)d;   aₙ = Sₙ − Sₙ₋₁", AMBER)],
                  ["Quick recap.", "One formula, four values. Know three, find the fourth.",
                   "To find the position, substitute and solve for n. It must be a natural number.",
                   "If n comes out as a fraction, zero or negative, the number is not a term.",
                   "Given two terms, count the jumps: that gives d immediately.",
                   "And two shortcuts: terms from the end, and S n minus S n minus one."],
                  "NEXT VIDEO", "Ch 5 · Video 5:  AP Word Problems", "Salaries, savings, rows of logs, angles of a pentagon",
                  "Next time: real-life word problems, and how to turn a story into an AP. See you there!")
