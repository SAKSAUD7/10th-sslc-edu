import sys
sys.path.insert(0, "/tmp/ace")
from ace import *


def solve_block(scene, lines, narr, x=-6.2, y=0.4, size=32, hl_last=True, per=None):
    """Write solution lines one by one, each with its own narration line (narr list same length) or grouped."""
    g = steps_col(lines, x=x, y=y, size=size, hl={len(lines) - 1} if hl_last else set())
    for i, (l, n) in enumerate(zip(g, narr)):
        if n:
            with scene.say(n):
                scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
        else:
            scene.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
            scene.wait(per or 0.4)
    return g


# =================================================================== P0
class P0(AceScene):
    part = (0, "")

    def construct(self):
        ace_intro(self, "CHAPTER 5  ·  VIDEO 2", "Finding any term:", "The nth Term of an AP",
                  "Welcome back to ACE. In the last video, we learned what an AP is, and how to find {a|ay} and d. Today, we find any term of an AP, directly, without writing the whole list.",
                  ["The problem: Reena's salary in year 25", "Building the formula  aₙ = a + (n − 1)d",
                   "A 3-step method, with textbook examples", "Board exam questions, fully solved",
                   "Common mistakes to avoid", "Practice questions with hints"],
                  [("Here's the plan. First, a real problem from your textbook. Then we build the formula ourselves, so you understand it, not just memorise it.", 2),
                   ("Next, a simple three-step method, and textbook examples. Then real board exam questions, solved fully.", 2),
                   ("And finally, the common mistakes, and practice questions for you.", 2)])


# =================================================================== P1 the problem
class P1(AceScene):
    part = (1, "The problem")

    def construct(self):
        self.backdrop()
        self.open_part()
        src = chip("Textbook §5.3", PANEL2, 18, INK).move_to([0, 2.7, 0])
        q = VGroup(tx("Reena's starting salary: ₹8000 per month", 32, INK, SEMIBOLD),
                   tx("Annual increment: ₹500", 32, INK, SEMIBOLD),
                   tx("What will her salary be in the 25th year?", 34, AMBER, BOLD)).arrange(DOWN, buff=0.22).move_to([0, 1.5, 0])
        with self.say("Remember Reena from the last video? She started a job at eight thousand rupees a month, with an increment of five hundred rupees every year. Your textbook asks: what will her monthly salary be in the twenty-fifth year?"):
            self.play(FadeIn(src), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.2) for l in q], lag_ratio=0.6), run_time=3.0)
        # long list animation
        rows = VGroup()
        for i in range(8):
            r = VGroup(tx(f"Year {i + 1}", 22, MUTED), tx(f"₹{8000 + 500 * i}", 24, INK, BOLD)).arrange(RIGHT, buff=0.3)
            rows.add(r)
        rows.arrange(DOWN, buff=0.1, aligned_edge=LEFT).scale(0.95).move_to([-4.6, -1.1, 0])
        dots = tx("⋮", 40, MUTED).next_to(rows, DOWN, buff=0.05)
        with self.say("One way is to keep adding five hundred: eight thousand, eight thousand five hundred, nine thousand, and so on. But twenty-five times? That's slow, and easy to make a mistake. What about the hundredth year?"):
            self.play(q.animate.scale(0.75).move_to([2.2, 1.9, 0]), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.15) for r in rows], lag_ratio=0.25), run_time=3.0)
            self.play(FadeIn(dots), run_time=0.3)
            slow = chip("Too slow!", CORAL, 26).move_to([2.2, -0.6, 0])
            self.sfx("wrong", -16)
            self.play(FadeIn(slow, scale=0.6), run_time=0.5)
        with self.say("Let's find a smarter way. Look carefully at how each salary is built."):
            self.play(FadeOut(slow), run_time=0.3)

        # pattern table
        self.clear_content(0.5)
        hd = tx("Look at how each salary is built", 32, INK, BOLD).move_to([0, 2.6, 0])
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
        table = [
            ("Year 1", "8000", "8000 + 0 × 500", "0"),
            ("Year 2", "8500", "8000 + 1 × 500", "1"),
            ("Year 3", "9000", "8000 + 2 × 500", "2"),
            ("Year 4", "9500", "8000 + 3 × 500", "3"),
            ("Year 5", "10000", "8000 + 4 × 500", "4"),
        ]
        rws = VGroup()
        for y_, s_, f_, k_ in table:
            r = VGroup(tx(y_, 26, MUTED, SEMIBOLD), tx("₹" + s_, 28, INK, BOLD), tx("=", 28, MUTED),
                       Text(f_, font=FONT, font_size=30, color=INK, weight=SEMIBOLD, t2c={f" {k_} ": AMBER, "500": TEAL}))
            rws.add(r)
        for r in rws:
            r[0].move_to([-5.2, 0, 0])
            r[1].move_to([-3.2, 0, 0])
            r[2].move_to([-1.8, 0, 0])
            r[3].move_to([1.4, 0, 0])
        rws.arrange(DOWN, buff=0.28).move_to([-0.6, 0.0, 0])
        for r in rws:
            r[0].set_x(-5.2); r[1].set_x(-3.2); r[2].set_x(-1.8); r[3].move_to([1.4, r[3].get_y(), 0])
        say_ = ["Year one: just eight thousand. We add five hundred, zero times.",
                "Year two: eight thousand plus one five hundred.",
                "Year three: eight thousand plus two five hundreds.",
                "Year four: eight thousand plus three five hundreds.",
                "Year five: eight thousand plus four five hundreds."]
        for r, s_ in zip(rws, say_):
            with self.say(s_):
                self.sfx("pop", -16)
                self.play(FadeIn(r, shift=RIGHT * 0.3), run_time=0.6)
        with self.say("Do you see it? The number of five hundreds is always one less than the year. Year five has four. So year twenty-five will have twenty-four."):
            boxes = VGroup(*[SurroundingRectangle(r[3][5:6], color=AMBER, buff=0.06) for r in rws])
            self.play(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.2), run_time=1.5)
            rule = self.note("number of 500s  =  year − 1", AMBER, -2.4, 28)
            self.play(FadeIn(rule, shift=UP * 0.2), run_time=0.6)
        self.clear_content(0.5)
        big = VGroup(tx("Year 25:", 40, MUTED, BOLD), tx("8000 + (25 − 1) × 500", 50, INK, BOLD),
                     tx("= 8000 + 24 × 500", 46, INK, SEMIBOLD), tx("= 8000 + 12000  =  ₹20000", 50, AMBER, BOLD)).arrange(DOWN, buff=0.3)
        with self.say("So in year twenty-five: eight thousand, plus twenty-five minus one, times five hundred. That's eight thousand plus twenty-four times five hundred, which is eight thousand plus twelve thousand. Twenty thousand rupees!"):
            for k, l in enumerate(big):
                self.play(FadeIn(l, shift=UP * 0.2), run_time=0.5)
                self.wait(1.4 if k else 0.3)
            self.sfx("chime", -12)
            self.play(Circumscribe(big[3], color=AMBER), run_time=1.0)
        with self.say("No long list needed. Now let's turn this idea into a formula that works for every AP."):
            pass
        self.close_part()


# =================================================================== P2 building the formula
class P2(AceScene):
    part = (2, "Building the formula")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Any AP:  first term a,  common difference d", 32, INK, BOLD).move_to([0, 2.65, 0])
        with self.say("Take any AP, with first term {a|ay} and common difference d. Let's build each term with blocks: one teal block for {a|ay}, and amber blocks for each d we add."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
        A_W, D_W, H = 1.5, 0.75, 0.55

        def term_row(k, y):
            a = Rectangle(width=A_W, height=H, stroke_color=BG, stroke_width=2, fill_color=TEAL, fill_opacity=1)
            at = tx("a", 26, BG, BOLD).move_to(a)
            blocks = VGroup(VGroup(a, at))
            for j in range(k):
                d = Rectangle(width=D_W, height=H, stroke_color=BG, stroke_width=2, fill_color=AMBER, fill_opacity=1)
                dt = tx("d", 24, BG, BOLD).move_to(d)
                blocks.add(VGroup(d, dt))
            blocks.arrange(RIGHT, buff=0)
            blocks.move_to([0, y, 0]).align_to([-3.6, 0, 0], LEFT)
            name = VGroup(tx("a", 30, TEAL, BOLD), tx(str(k + 1), 18, TEAL, BOLD))
            name[1].next_to(name[0], DR, buff=0.02).shift(UP * 0.1)
            name.move_to([-5.4, y, 0])
            eq = tx("=", 30, MUTED).move_to([-4.4, y, 0])
            expr = tx("a" if k == 0 else (f"a + d" if k == 1 else f"a + {k}d"), 28, INK, BOLD)
            expr.next_to(blocks, RIGHT, buff=0.4)
            form = tx(f"= a + ({k + 1} − 1)d", 26, MUTED, SEMIBOLD).move_to([4.6, y, 0])
            return name, eq, blocks, expr, form

        rows = [term_row(k, 1.6 - k * 0.85) for k in range(4)]
        speak = ["The first term: just {a|ay}. Zero d's.",
                 "The second term: {a|ay} plus d. One d.",
                 "The third term: {a|ay} plus two d.",
                 "The fourth term: {a|ay} plus three d."]
        for (name, eq, blocks, expr, form), s in zip(rows, speak):
            with self.say(s):
                self.play(FadeIn(name), FadeIn(eq), run_time=0.3)
                self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.4) for b in blocks], lag_ratio=0.2), run_time=0.4 + 0.2 * len(blocks))
                self.play(FadeIn(expr), run_time=0.3)
        with self.say("Count the amber blocks. The second term has one d, the third has two, the fourth has three. Always one less than the position."):
            for r in rows:
                self.play(FadeIn(r[4], shift=LEFT * 0.2), run_time=0.45)
                self.wait(0.6)
        self.wait(0.3)
        self.clear_content(0.5)
        nth = VGroup(tx("n-th term:", 36, MUTED, BOLD),
                     tx("a  +  (n − 1) amber blocks of d", 36, INK, SEMIBOLD)).arrange(RIGHT, buff=0.4).move_to([0, 1.6, 0])
        with self.say("So the n-th term is {a|ay}, plus n minus one blocks of d."):
            self.play(FadeIn(nth, shift=UP * 0.2), run_time=0.6)
        F = formula_box("aₙ  =  a  +  (n − 1) d", TEAL, 60, "THE nth TERM")
        F.move_to([0, -0.3, 0])
        with self.say("This is the formula for the n-th term of an AP. {a|ay} n equals {a|ay}, plus, n minus one, into d."):
            self.sfx("chime", -10)
            self.play(FadeIn(F[1]), FadeIn(F[0]), Write(F[2]), FadeIn(F[3]), run_time=1.4)
        legend = VGroup(tx("aₙ = the nth term", 24, INK), tx("a = first term", 24, TEAL), tx("d = common difference", 24, AMBER),
                        tx("n = position of the term", 24, LAV)).arrange(RIGHT, buff=0.55).move_to([0, -2.1, 0])
        with self.say("{a|ay} n is the term we want. {a|ay} is the first term. d is the common difference. And n is the position of the term."):
            self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in legend], lag_ratio=0.5), run_time=3.0)
        with self.say("Your textbook also calls {a|ay} n the general term. And if an AP has m terms, the last term is {a|ay} m, sometimes written as l."):
            n2 = self.note("aₙ is also called the general term.   Last term:  l = aₘ  (AP with m terms)", LAV, 2.65, 22)
            self.play(FadeOut(nth), FadeIn(n2), run_time=0.6)
        with self.say("This exact formula was asked as a one-mark question in the twenty twenty-two board exam: write the n-th term of an AP. So learn it well!"):
            b = chip("SSLC 2022 · Q10 · 1 mark:  “write its nth term”", AMBER, 22).move_to([0, 1.55, 0])
            self.play(FadeIn(b, scale=0.8), run_time=0.6)
            self.play(Circumscribe(F, color=AMBER), run_time=1.2)
        self.close_part()


# =================================================================== P3 method + textbook examples
class P3(AceScene):
    part = (3, "The 3-step method")

    def construct(self):
        self.backdrop()
        self.open_part()
        steps = [("1", "Write a, d and n from the question", TEAL), ("2", "Substitute into  aₙ = a + (n − 1)d", AMBER),
                 ("3", "Simplify carefully (brackets first, then ×, then +)", GREEN)]
        rows = VGroup()
        for n, s, c in steps:
            d = Circle(radius=0.32, stroke_width=0, fill_color=c, fill_opacity=1)
            t = tx(n, 26, BG, BOLD).move_to(d)
            rows.add(VGroup(VGroup(d, t), tx(s, 32, INK, MEDIUM)).arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, 0.3, 0])
        with self.say("Every n-th term question can be solved in three steps. Step one: write down {a|ay}, d, and n. Step two: substitute into the formula. Step three: simplify carefully."):
            for r in rows:
                self.sfx("pop", -16)
                self.play(FadeIn(r, shift=RIGHT * 0.4), run_time=0.6)
                self.wait(1.4)
        self.clear_content(0.5)

        # Textbook Example 3
        g = q_card("Textbook  Example 3", ["Find the 10th term of the AP :  2, 7, 12, . . ."], AMBER, y=2.35, size=32)
        show_q(self, g, "Textbook example three. Find the tenth term of the AP: two, seven, twelve, and so on.", think=4)
        lines = ["a = 2,    d = 7 − 2 = 5,    n = 10", "aₙ = a + (n − 1)d", "a₁₀ = 2 + (10 − 1) × 5", "     = 2 + 9 × 5  =  2 + 45", "a₁₀ = 47"]
        narr = ["Step one. {a|ay} equals two. d equals seven minus two, which is five. And n is ten.",
                "Step two. Write the formula.", "Substitute: {a|ay} ten equals two, plus ten minus one, times five.",
                "Simplify: two plus nine times five, that's two plus forty-five.", "So the tenth term is forty-seven."]
        sb = solve_block(self, lines, narr, x=-5.6, y=1.0, size=34)
        self.sfx("correct", -12)
        chk = self.note("Check by listing: 2, 7, 12, 17, 22, 27, 32, 37, 42, 47  ✓", GREEN, -2.45, 24)
        with self.say("Quick check: two, seven, twelve, seventeen, twenty-two, twenty-seven, thirty-two, thirty-seven, forty-two, forty-seven. Yes! The tenth term is forty-seven."):
            self.play(FadeIn(chk), run_time=0.5)
        self.clear_content(0.5)

        # Textbook Exercise style: 30th term of 10, 7, 4 (negative d)  -- Ex 5.2 Q2(i)
        g = mcq_card("Textbook  Exercise 5.2  Q2(i)", ["30th term of the AP:  10, 7, 4, . . .  is"], ["97", "77", "−77", "−87"], LAV, y=1.7)
        show_mcq(self, g, "Now one with a negative d, from exercise five point two. The thirtieth term of the AP ten, seven, four, is: A, ninety-seven. B, seventy-seven. C, minus seventy-seven. D, minus eighty-seven.")
        lines = ["a = 10,   d = 7 − 10 = −3,   n = 30", "a₃₀ = 10 + (30 − 1)(−3)", "     = 10 + 29 × (−3)  =  10 − 87", "a₃₀ = −77"]
        narr = ["{a|ay} is ten. d is seven minus ten, which is minus three. n is thirty.",
                "{a|ay} thirty equals ten, plus twenty-nine times minus three.", "Twenty-nine times minus three is minus eighty-seven. So ten minus eighty-seven.",
                "That's minus seventy-seven. The answer is C."]
        solve_block(self, lines, narr, x=-5.6, y=-0.15, size=30)
        mark_option(self, g, 2)
        with self.say("Notice the trap: option B, seventy-seven, is what you get if you forget the minus sign of d. Always carry the sign!"):
            self.play(g[2][1][0].animate.set_stroke(CORAL, 3), run_time=0.5)
        self.close_part()


# =================================================================== P4 board exam corner
class P4(AceScene):
    part = (4, "Board exam corner")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("“Find a term” in SSLC board papers", 36, INK, BOLD).move_to([0, 2.4, 0])
        ev = VGroup(
            VGroup(chip("2 marks", AMBER, 22), tx("Find the 30th / 20th term using formula:  2022 Q18,  2023 Q19", 26, INK)).arrange(RIGHT, buff=0.3),
            VGroup(chip("1 mark", TEAL, 22), tx("MCQ term from aₙ or from a list:  2019 Q1,  2021 Q1,  2021 Q8", 26, INK)).arrange(RIGHT, buff=0.3),
            VGroup(chip("1 mark", TEAL, 22), tx("Write the nth-term formula:  2022 Q10", 26, INK)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, 0.6, 0])
        note = tx("From 12 board papers checked (one per year, 2015–2026)", 22, MUTED).move_to([0, -1.6, 0])
        with self.say("How does this come in the board exam? In the twelve board papers we checked, from twenty fifteen to twenty twenty-six, the n-th term formula was tested directly in twenty nineteen, twenty twenty-one, twenty twenty-two, and twenty twenty-three. As two-mark questions, one-mark MCQs, and even 'write the formula'. Let's solve them."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(e, shift=RIGHT * 0.3) for e in ev], lag_ratio=0.6), run_time=3.0)
            self.play(FadeIn(note), run_time=0.4)
        self.clear_content(0.5)

        # 2022 Q18 - 2 marks
        g = q_card("SSLC 2022  ·  Q18  ·  2 marks", ["Find the 30th term of the arithmetic progression  5, 8, 11, . . .  by using formula."], AMBER, y=2.4, size=28)
        show_q(self, g, "Twenty twenty-two, question eighteen, for two marks. Find the thirtieth term of the arithmetic progression five, eight, eleven, by using formula.", think=5)
        lines = ["a = 5,   d = 8 − 5 = 3,   n = 30", "aₙ = a + (n − 1)d", "a₃₀ = 5 + (30 − 1) × 3", "     = 5 + 29 × 3  =  5 + 87", "a₃₀ = 92"]
        narr = ["Write the given values. {a|ay} equals five, d equals eight minus five, three, and n equals thirty.",
                "Write the formula. In a two-mark question, writing the formula earns marks too.",
                "Substitute: five, plus thirty minus one, times three.", "Twenty-nine times three is eighty-seven. Five plus eighty-seven.",
                "The thirtieth term is ninety-two."]
        sb = solve_block(self, lines, narr, x=-5.6, y=1.05, size=32)
        marks = VGroup(chip("½", PANEL2, 18, AMBER).next_to(sb[1], RIGHT, buff=0.5), chip("1", PANEL2, 18, AMBER).next_to(sb[2], RIGHT, buff=0.5),
                       chip("½", PANEL2, 18, AMBER).next_to(sb[4], RIGHT, buff=0.5))
        with self.say("Show every line like this: the formula, the substitution, and the answer. That's how you get full marks."):
            self.play(LaggedStart(*[FadeIn(m, scale=0.5) for m in marks], lag_ratio=0.4), run_time=1.2)
            mk = tx("(typical step marking; your evaluator's key may differ)", 18, MUTED).move_to([2.6, -2.5, 0])
            self.play(FadeIn(mk), run_time=0.4)
        self.clear_content(0.5)

        # 2023 Q19 - 2 marks
        g = q_card("SSLC 2023  ·  Q19  ·  2 marks", ["Find the 20th term of the Arithmetic progression  4, 7, 10, . . .  by using formula."], SKY, y=2.4, size=28)
        show_q(self, g, "The very next year, twenty twenty-three, question nineteen. Almost the same question! Find the twentieth term of four, seven, ten. Try it yourself first.", think=6)
        lines = ["a = 4,   d = 7 − 4 = 3,   n = 20", "a₂₀ = 4 + (20 − 1) × 3", "     = 4 + 19 × 3  =  4 + 57", "a₂₀ = 61"]
        narr = ["{a|ay} is four, d is three, n is twenty.", "{a|ay} twenty equals four plus nineteen times three.",
                "Nineteen times three is fifty-seven. Four plus fifty-seven.", "Sixty-one. Did you get it?"]
        solve_block(self, lines, narr, x=-5.6, y=1.05, size=32)
        self.sfx("correct", -12)
        self.clear_content(0.5)

        # 2021 Q8 MCQ
        g = mcq_card("SSLC 2021  ·  Q8  ·  1 mark", ["The 11th term of the Arithmetic Progression  −3, −1, 1, 3, . . .  is"], ["23", "−23", "−17", "17"], LAV, y=1.6)
        show_mcq(self, g, "Twenty twenty-one, question eight. The eleventh term of the AP minus three, minus one, one, three, is: A, twenty-three. B, minus twenty-three. C, minus seventeen. D, seventeen.")
        lines = ["a = −3,   d = −1 − (−3) = 2,   n = 11", "a₁₁ = −3 + 10 × 2  =  −3 + 20  =  17"]
        narr = ["{a|ay} is minus three. d is minus one minus minus three, which is plus two. n is eleven.",
                "{a|ay} eleven equals minus three plus ten times two. Minus three plus twenty is seventeen. Answer D."]
        solve_block(self, lines, narr, x=-5.6, y=-0.2, size=30)
        mark_option(self, g, 3)
        self.clear_content(0.5)

        # 2019 Q1 and 2021 Q1: a_n given as expression
        g = mcq_card("SSLC 2019  ·  Q1  ·  1 mark", ["If the nth term of an arithmetic progression  aₙ = 24 − 3n,", "then its 2nd term is"], ["18", "15", "0", "2"], TEAL, y=1.5)
        show_mcq(self, g, "Sometimes the question gives you {a|ay} n directly. Twenty nineteen, question one. If {a|ay} n equals twenty-four minus three n, then its second term is: A, eighteen. B, fifteen. C, zero. D, two.")
        lines = ["Put n = 2:   a₂ = 24 − 3(2)  =  24 − 6  =  18"]
        with self.say("Easy. Just put n equals two. Twenty-four minus three times two, is twenty-four minus six, which is eighteen. Answer A."):
            sb = steps_col(lines, x=-5.6, y=-0.6, size=32, hl={0})
            self.play(FadeIn(sb, shift=UP * 0.2), run_time=0.6)
            mark_option(self, g, 0)
        with self.say("Twenty twenty-one, question one, was the same type: {a|ay} n equals four n plus five, find the fifth term. Put n equals five: twenty plus five, twenty-five."):
            sim = self.note("Similar: 2021 Q1   aₙ = 4n + 5,  5th term = 4(5) + 5 = 25", GREEN, -2.2, 24)
            self.play(FadeIn(sim, shift=UP * 0.2), run_time=0.5)
        self.close_part()


# =================================================================== P5 mistakes
class P5(AceScene):
    part = (5, "Common mistakes")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("3 mistakes that cost marks", 38, INK, BOLD).move_to([0, 2.55, 0])
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
        items = [
            ("Using n instead of (n − 1)", "a₁₀ = 2 + 10 × 5 = 52", "a₁₀ = 2 + 9 × 5 = 47",
             "Mistake one: multiplying d by n, instead of n minus one. For the tenth term of two, seven, twelve, that gives fifty-two, which is wrong. The correct answer is forty-seven."),
            ("Losing the sign of d", "10 + 29 × 3 = 97", "10 + 29 × (−3) = −77",
             "Mistake two: forgetting that d is negative. For ten, seven, four, d is minus three, not three."),
            ("Subtracting the wrong way", "d = 5 − 8 = −3  for 5, 8, 11", "d = 8 − 5 = 3",
             "Mistake three: subtracting in the wrong order. d is always the next term minus the term before it."),
        ]
        rows = VGroup()
        for t, wrong, right, _ in items:
            name = tx(t, 28, AMBER, BOLD)
            w = VGroup(cross_mark(CORAL, 0.25), tx(wrong, 26, CORAL, SEMIBOLD)).arrange(RIGHT, buff=0.25)
            r = VGroup(tick_mark(GREEN, 0.32), tx(right, 26, GREEN, SEMIBOLD)).arrange(RIGHT, buff=0.25)
            wr = VGroup(w, r).arrange(RIGHT, buff=1.0)
            rows.add(VGroup(name, wr).arrange(DOWN, buff=0.15, aligned_edge=LEFT))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, -0.2, 0])
        for r, it in zip(rows, items):
            with self.say(it[3]):
                self.play(FadeIn(r[0], shift=RIGHT * 0.3), run_time=0.5)
                self.play(FadeIn(r[1][0]), run_time=0.5)
                self.sfx("wrong", -16)
                self.wait(1.2)
                self.play(FadeIn(r[1][1]), run_time=0.5)
                self.sfx("correct", -16)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [
            ("Ex 5.2 Q1(i)", "a = 7,  d = 3,  n = 8.  Find aₙ.", "aₙ = 7 + 7 × 3"),
            ("Ex 5.2 Q2(ii)", "11th term of the AP  −3, −1/2, 2, . . .", "d = −1/2 − (−3) = 5/2"),
            ("Model 2020-21 Q17", "Find the 25th term of the AP  2, 6, 10, 14, . . .", "a = 2, d = 4, n = 25"),
            ("Model 2022-23 Q18", "Find the 30th term of the AP  7, 11, 15, . . .", "29 × 4 = 116"),
            ("Model 2022-23 Q1", "If aₙ = 3n + 1, find the 4th term.", "Put n = 4"),
            ("Textbook §5.3", "Reena's salary in her 15th year?", "8000 + 14 × 500"),
        ]
        practice_board(self, "textbook exercise 5.2 and official model papers", qs,
                       "Your turn. Here are six questions from exercise five point two and official KSEAB model papers, each with a hint. Pause the video and solve them in your notebook. Answers are in the description.",
                       hold=7)
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Formula", "aₙ = a + (n − 1)d", TEAL), ("Why n − 1", "the 1st term has no d added; the nth term has (n − 1) d's", SKY),
                   ("Method", "write a, d, n  →  substitute  →  simplify", AMBER), ("Watch", "keep the sign of d; use (n − 1), not n", CORAL),
                   ("aₙ given?", "just substitute the value of n", LAV)],
                  ["Let's recap.", "The n-th term of an AP is {a|ay} plus n minus one, into d.",
                   "We use n minus one, because the first term has no d added.",
                   "The method: write {a|ay}, d and n. Substitute. Simplify.",
                   "Keep the sign of d, and use n minus one, not n.",
                   "And if {a|ay} n is given as an expression, just substitute the value of n."],
                  "NEXT VIDEO", "Ch 5 · Video 3:  Sum of the first n terms",
                  "How did a 10-year-old add 1 + 2 + 3 + ... + 100 in seconds?",
                  "Next time: the sum of the first n terms. And the story of how a ten-year-old boy added all the numbers from one to a hundred in seconds. See you there!")
