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


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 5  ·  VIDEO 5", "From story to AP:", "AP Word Problems",
                  "Welcome back to ACE. You know the formulas. Today we use them on real stories: money, gardens, logs, factories and even the angles of a pentagon.",
                  ["A 4-step method for any word problem", "Money: interest, salary, savings", "Counting rows: roses and logs",
                   "Two facts given: the TV factory", "Board word problems, solved", "Practice with hints"],
                  [("First, a simple four-step method that turns any story into an AP.", 1),
                   ("Then we use it on money problems, and on counting rows.", 2),
                   ("Next, a factory problem where two facts are given, and word problems from the board papers.", 2),
                   ("And finally, practice from your textbook, with hints.", 1)])


# =================================================================== P1 method
class P1(AceScene):
    part = (1, "The 4-step method")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Story  →  AP  →  answer", 44, INK, BOLD).move_to([0, 2.55, 0])
        steps = [("1", "List the first few values", "write 3 terms from the story", TEAL),
                 ("2", "Check: same difference?", "then it's an AP: find a and d", SKY),
                 ("3", "What is asked?", "a term, a position, or a total", LAV),
                 ("4", "Answer in words, with units", "₹, rows, years, cm …", AMBER)]
        rows = VGroup()
        for n, t, s, c in steps:
            dot = Circle(radius=0.32, stroke_width=0, fill_color=c, fill_opacity=1)
            nt = tx(n, 26, BG, BOLD).move_to(dot)
            txt = VGroup(tx(t, 30, INK, BOLD), tx(s, 22, MUTED)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            rows.add(VGroup(VGroup(dot, nt), txt).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to([0, -0.25, 0])
        lines = ["Every AP word problem can be cracked with four steps. Step one: from the story, write down the first few values.",
                 "Step two: check the difference is the same each time. If it is, you have an AP. Find {a|ay} and d.",
                 "Step three, the most important: what is the question asking for? A single term, a position, or a total?",
                 "Step four: answer in words, with the right units. Rupees, rows, years, centimetres."]
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
        for r, l in zip(rows, lines):
            with self.say(l):
                self.sfx("pop", -16)
                self.play(FadeIn(r, shift=RIGHT * 0.4), run_time=0.6)
        self.clear_content(0.5)

        # translator
        hd = tx("Step 3: decode the question", 40, INK, BOLD).move_to([0, 2.55, 0])
        cols = [("aₙ", "one term", ["“in the 10th year”", "“the 30th day”", "“in the top row”"], AMBER),
                ("n", "a position / count", ["“how many rows?”", "“in which year?”", "“which week?”"], SKY),
                ("Sₙ", "a total", ["“altogether”", "“total production”", "“in all”"], GREEN)]
        boxes = VGroup()
        for sym, name, phr, c in cols:
            b = card(4.0, 4.0, c)
            s = tx(sym, 56, c, HEAVY)
            nm = tx(name, 24, MUTED, SEMIBOLD)
            ph = VGroup(*[tx(p, 22, INK, MEDIUM) for p in phr]).arrange(DOWN, buff=0.18)
            inner = VGroup(s, nm, ph).arrange(DOWN, buff=0.28).move_to(b)
            boxes.add(VGroup(b, inner))
        boxes.arrange(RIGHT, buff=0.3).move_to([0, -0.35, 0])
        lines = ["Here's how to decode the question. Words like 'in the tenth year', 'on the thirtieth day', or 'in the top row' ask for one term: {a|ay} n.",
                 "'How many rows', 'in which year', 'which week': these ask for the position, n.",
                 "And 'altogether', 'total', 'in all': that's a sum, S n."]
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
        for b, l in zip(boxes, lines):
            with self.say(l):
                self.play(FadeIn(b, shift=UP * 0.3), run_time=0.7)
        with self.say("Get this step right, and the rest is just the formulas you already know."):
            self.play(Circumscribe(boxes, color=AMBER, run_time=1.5))
        self.close_part()


# =================================================================== P2 money
class P2(AceScene):
    part = (2, "Money: interest, salary, savings")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 9", ["A sum of ₹1000 is invested at 8% simple interest per year. Calculate the interest at the end of each year. Do these interests form an AP? If so, find the interest at the end of 30 years."], AMBER, y=2.45, size=26)
        show_q(self, g, "Textbook example nine. One thousand rupees is invested at eight percent simple interest. Find the interest at the end of each year. Is it an AP? If so, find the interest at the end of thirty years.")
        # bars
        base = -1.9
        bars = VGroup()
        labs = VGroup()
        for i, v in enumerate([80, 160, 240, 320]):
            h = v / 320 * 2.0
            b = Rectangle(width=0.9, height=h, stroke_width=0, fill_color=AMBER, fill_opacity=0.85)
            b.move_to([-5.2 + i * 1.3, base + h / 2, 0])
            bars.add(b)
            labs.add(VGroup(tx(f"₹{v}", 22, INK, BOLD).next_to(b, UP, buff=0.1), tx(f"Yr {i + 1}", 18, MUTED).next_to(b, DOWN, buff=0.12)))
        with self.say("Step one: list the values. Interest for one year is one thousand times eight times one, by a hundred: eighty rupees. Two years: one sixty. Three years: two forty. Four years: three twenty."):
            for b, l in zip(bars, labs):
                self.play(GrowFromEdge(b, DOWN), FadeIn(l), run_time=0.6)
                self.sfx("tick", -16)
        st = steps_col(["80, 160, 240, …   d = 80  ✓ AP", "a = 80,  d = 80,  asked: a₃₀", "a₃₀ = 80 + 29 × 80 = 80 × 30", "a₃₀ = ₹2400"], x=0.0, y=0.6, size=29)
        narr = ["Step two: the difference is eighty every time, so yes, it's an AP.",
                "Step three: 'interest at the end of thirty years' is one term: {a|ay} thirty.",
                "{a|ay} thirty is eighty plus twenty-nine times eighty, which is eighty times thirty.",
                "Step four: the interest at the end of thirty years is two thousand four hundred rupees."]
        for l, n in zip(st, narr):
            with self.say(n):
                self.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
        st[-1].set_color(AMBER)
        self.sfx("correct", -12)
        self.clear_content(0.5)

        # Subba Rao
        g = q_card("Textbook  Exercise 5.2  ·  Q19", ["Subba Rao started work in 1995 at an annual salary of ₹5000 and received an increment of ₹200 each year. In which year did his income reach ₹7000?"], SKY, y=2.45, size=26)
        show_q(self, g, "Exercise five point two, question nineteen. Subba Rao started work in nineteen ninety-five at a salary of five thousand rupees, with an increment of two hundred every year. In which year did his income reach seven thousand? Try it.", think=8)
        lines = ["5000, 5200, 5400, …   a = 5000,  d = 200", "asked: which year?  →  find n when aₙ = 7000", "7000 = 5000 + (n − 1) × 200",
                 "2000 = 200(n − 1)   →   n − 1 = 10   →   n = 11", "11th year = 1995 + 10 = 2005"]
        narr = ["The salaries are five thousand, fifty-two hundred, fifty-four hundred. An AP with {a|ay} five thousand and d two hundred.",
                "'In which year' asks for a position: find n when the salary is seven thousand.", "Substitute.",
                "Two thousand equals two hundred into n minus one. So n minus one is ten, and n is eleven.",
                "Careful with the last step! The eleventh year is not twenty-oh-six. Year one is nineteen ninety-five, so year eleven is nineteen ninety-five plus ten: two thousand five."]
        solve_block(self, lines, narr, x=-5.9, y=1.15, size=29)
        trap = tx("Trap: year 1 = 1995, so add (n − 1), not n", 24, CORAL, SEMIBOLD).move_to([0, -2.3, 0])
        self.play(FadeIn(trap), run_time=0.4)
        self.wait(1.0)
        self.close_part()


# =================================================================== P3 rows
class P3(AceScene):
    part = (3, "Counting rows: roses and logs")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 10", ["In a flower bed, there are 23 rose plants in the first row, 21 in the second, 19 in the third, and so on. There are 5 rose plants in the last row. How many rows are there in the flower bed?"], AMBER, y=2.45, size=26)
        show_q(self, g, "Example ten. A flower bed has twenty-three rose plants in the first row, twenty-one in the second, nineteen in the third, and so on, down to five in the last row. How many rows are there?")
        # rose rows
        rose_rows = VGroup()
        for k in range(10):
            n = 23 - 2 * k
            r = VGroup(*[Dot(radius=0.07, color=CORAL if (i + k) % 2 else "#FF8FA3") for i in range(n)]).arrange(RIGHT, buff=0.08)
            rose_rows.add(r)
        rose_rows.arrange(DOWN, buff=0.12).move_to([3.4, -0.75, 0])
        nums = VGroup(*[tx(str(23 - 2 * k), 16, MUTED).next_to(rose_rows[k], LEFT, buff=0.15) for k in range(10)])
        with self.say("Here's the flower bed. Each row has two plants fewer than the row before it."):
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.1) for r in rose_rows], lag_ratio=0.12), FadeIn(nums), run_time=2.4)
        lines = ["23, 21, 19, …, 5", "a = 23,  d = −2,  aₙ = 5", "5 = 23 + (n − 1)(−2)", "−18 = −2(n − 1)  →  n − 1 = 9", "n = 10 rows"]
        narr = ["The numbers are twenty-three, twenty-one, nineteen, down to five.", "{a|ay} is twenty-three, d is minus two, and the last term is five.",
                "'How many rows' asks for n. Substitute.", "Minus eighteen equals minus two into n minus one, so n minus one is nine.", "There are ten rows. Count them in the picture: ten!"]
        solve_block(self, lines, narr, x=-6.2, y=1.0, size=29)
        self.sfx("correct", -12)
        self.clear_content(0.5)

        # logs
        g = q_card("Textbook  Exercise 5.3  ·  Q19", ["200 logs are stacked in the following manner: 20 logs in the bottom row, 19 in the next row, 18 in the row next to it and so on. In how many rows are the 200 logs placed and how many logs are in the top row?"], SKY, y=2.45, size=26)
        show_q(self, g, "Exercise five point three, question nineteen. Two hundred logs are stacked: twenty in the bottom row, nineteen in the next, eighteen in the next, and so on. How many rows, and how many logs in the top row?")
        lines = ["a = 20,  d = −1,  Sₙ = 200,  find n", "200 = n/2 [40 + (n − 1)(−1)]", "400 = n(41 − n)", "n² − 41n + 400 = 0", "(n − 16)(n − 25) = 0  →  n = 16 or 25"]
        narr = ["The rows give twenty, nineteen, eighteen: {a|ay} is twenty and d is minus one. The total, two hundred, is a sum: S n equals two hundred.",
                "Use the sum formula.", "Multiply both sides by two: four hundred equals n into forty-one minus n.",
                "That's a quadratic: n squared minus forty-one n plus four hundred equals zero.",
                "It factorises: n minus sixteen, into n minus twenty-five. So n is sixteen or twenty-five."]
        sb = solve_block(self, lines, narr, x=-6.2, y=1.05, size=28, hl_last=False)
        chk = VGroup(tx("n = 25:  a₂₅ = 20 − 24 = −4 logs  ✗", 26, CORAL, BOLD), tx("n = 16:  a₁₆ = 20 − 15 = 5 logs  ✓", 26, GREEN, BOLD)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        chk.move_to([0, 0, 0]).align_to([0.6, 0, 0], LEFT).set_y(0.2)
        with self.say("Now check both in the story. Twenty-five rows would make the top row twenty minus twenty-four, minus four logs. Impossible!"):
            self.play(FadeIn(chk[0], shift=LEFT * 0.2), run_time=0.5)
            self.sfx("wrong", -14)
        with self.say("Sixteen rows gives a top row of five logs. That works."):
            self.play(FadeIn(chk[1], shift=LEFT * 0.2), run_time=0.5)
            self.sfx("correct", -12)
        self.clear_content(0.5)
        # stack picture
        logs = VGroup()
        r = 0.115
        for k in range(16):
            n = 20 - k
            row = VGroup(*[Circle(radius=r, stroke_color="#8B5A2B", stroke_width=2, fill_color="#C8935A", fill_opacity=1) for _ in range(n)]).arrange(RIGHT, buff=0.02)
            row.move_to([0, -2.1 + k * 0.215, 0])
            logs.add(row)
        logs.shift(LEFT * 2.2)
        cap = VGroup(tx("16 rows", 34, AMBER, BOLD), tx("top row: 5 logs", 30, INK, BOLD), tx("20 + 19 + … + 5 = 200 ✓", 28, GREEN, BOLD)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([4.0, 0.2, 0])
        with self.say("So the answer: sixteen rows, with five logs in the top row. And twenty plus nineteen, all the way to five, really is two hundred. Lesson: when the quadratic gives two answers, check each one in the story."):
            self.play(LaggedStart(*[FadeIn(rw, shift=DOWN * 0.15) for rw in logs], lag_ratio=0.1), run_time=2.5)
            self.play(FadeIn(cap, shift=LEFT * 0.2), run_time=0.6)
        self.close_part()


# =================================================================== P4 TV factory
class P4(AceScene):
    part = (4, "Two facts given: the TV factory")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 16", ["A manufacturer of TV sets produced 600 sets in the third year and 700 sets in the seventh year. Assuming that the production increases uniformly by a fixed number every year, find: (i) the production in the 1st year (ii) the production in the 10th year (iii) the total production in first 7 years."], AMBER, y=2.35, size=24)
        show_q(self, g, "Example sixteen. A TV factory made six hundred sets in the third year and seven hundred in the seventh year. Production rises by a fixed number every year. Find the production in the first year, in the tenth year, and the total in the first seven years.")
        summ = tx("a₃ = 600,  a₇ = 700   ·   find  a₁,  a₁₀,  S₇", 30, AMBER, BOLD).move_to([0, 1.95, 0])
        self.play(FadeOut(g[1]), FadeIn(summ), run_time=0.5)
        # bar chart
        base = -2.2
        bars = VGroup()
        tags = VGroup()
        for i in range(10):
            b = Rectangle(width=0.5, height=0.2, stroke_width=0, fill_color=DIM, fill_opacity=0.6)
            b.move_to([-6.0 + i * 0.62, base + 0.1, 0])
            bars.add(b)
            tags.add(tx(str(i + 1), 16, MUTED).next_to(b, DOWN, buff=0.1))
        def h(v):
            return (v - 450) / 350 * 3.0
        with self.say("Fixed increase every year: so the yearly production is an AP. We know two terms: {a|ay} three is six hundred and {a|ay} seven is seven hundred."):
            self.play(FadeIn(bars), FadeIn(tags), run_time=0.6)
            for i, v in [(2, 600), (6, 700)]:
                self.play(bars[i].animate.stretch_to_fit_height(h(v)).move_to([bars[i].get_x(), base + h(v) / 2, 0]).set_fill(TEAL, 0.9), run_time=0.6)
                self.play(FadeIn(tx(str(v), 18, TEAL, BOLD).next_to(bars[i], UP, buff=0.08)), run_time=0.3)
        lines = ["a + 2d = 600,   a + 6d = 700", "4d = 100  →  d = 25,   a = 550", "(i)  1st year: 550 sets", "(ii)  a₁₀ = 550 + 9 × 25 = 775 sets",
                 "(iii)  S₇ = 7/2 [1100 + 6 × 25]", "        = 7/2 × 1250 = 4375 sets"]
        st = steps_col(lines, x=0.3, y=1.3, size=27, hl={2, 3, 5})
        with self.say("Two terms given: the jump rule from video four! From year three to year seven is four jumps, worth one hundred sets. So d is twenty-five, and {a|ay} is six hundred minus fifty: five hundred fifty."):
            self.play(FadeIn(st[0]), run_time=0.4)
            self.play(FadeIn(st[1]), run_time=0.4)
            vals = [550 + 25 * k for k in range(10)]
            self.play(*[bars[i].animate.stretch_to_fit_height(h(v)).move_to([bars[i].get_x(), base + h(v) / 2, 0]).set_fill(AMBER if i in (0, 9) else TEAL, 0.9)
                        for i, v in enumerate(vals) if i not in (2, 6)], run_time=1.0)
        with self.say("Part one asks for one term, the first year: five hundred fifty sets."):
            self.play(FadeIn(st[2]), run_time=0.4)
        with self.say("Part two, the tenth year, is also one term: {a|ay} ten is five fifty plus nine times twenty-five, seven hundred seventy-five."):
            self.play(FadeIn(st[3]), run_time=0.4)
        with self.say("Part three says 'total production'. That's a sum! S seven is seven by two, into eleven hundred plus one fifty. That's seven by two times twelve fifty: four thousand three hundred seventy-five sets."):
            self.play(*[bars[i].animate.set_fill(GREEN, 0.9) for i in range(7)], run_time=0.6)
            self.play(FadeIn(st[4]), run_time=0.4)
            self.play(FadeIn(st[5]), run_time=0.4)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        # penalty
        g = q_card("Textbook  Exercise 5.3  ·  Q15", ["A contract specifies a penalty for delay: ₹200 for the first day, ₹250 for the second day, ₹300 for the third day, etc., each day ₹50 more than the preceding day. How much penalty does the contractor pay if the work is delayed by 30 days?"], LAV, y=2.4, size=25)
        show_q(self, g, "Your turn: exercise five point three, question fifteen. Penalty: two hundred rupees on day one, two fifty on day two, three hundred on day three, rising by fifty each day. How much in total for thirty days of delay? Is it a term or a sum?", think=10)
        lines = ["“how much … pay” for 30 days = total  →  S₃₀", "a = 200,  d = 50,  n = 30", "S₃₀ = 15 [400 + 29 × 50] = 15 × 1850", "S₃₀ = ₹27750"]
        narr = ["The contractor pays for all thirty days, so it's a total: S thirty.", "{a|ay} is two hundred, d is fifty, n is thirty.",
                "Fifteen, into four hundred plus fourteen fifty. Fifteen times eighteen fifty.", "Twenty-seven thousand, seven hundred fifty rupees. Expensive delay!"]
        solve_block(self, lines, narr, x=-5.6, y=1.0, size=30)
        self.close_part()


# =================================================================== P5 board word problems
class P5(AceScene):
    part = (5, "Board word problems")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2024  ·  Exam-1  ·  Q35 (OR)  ·  4 marks", ["The sum of interior angles of a polygon of 'n' sides is (n – 2) 180°. If the interior angles of a pentagon are in Arithmetic progression and its least angle is 72°, then find all the interior angles of the pentagon."], AMBER, y=2.4, size=25)
        show_q(self, g, "A four-mark board question from twenty twenty-four, the OR choice. The angles of a pentagon are in AP, and the smallest is seventy-two degrees. Find all the angles. The question gives you the angle-sum rule: n minus two, times one eighty.", think=6)
        pent = RegularPolygon(5, color=TEAL, stroke_width=4).scale(1.6).move_to([-4.3, -0.9, 0])
        verts = pent.get_vertices()
        angs = ["72°", "a + d", "a + 2d", "a + 3d", "a + 4d"]
        lbls = VGroup()
        c = pent.get_center()
        for v, a in zip(verts, angs):
            lbls.add(tx(a, 20, AMBER if a == "72°" else INK, BOLD).move_to(v + (c - v) * 0.36))
        with self.say("Draw it, and label the five angles: seventy-two, then {a|ay} plus d, {a|ay} plus two d, up to {a|ay} plus four d."):
            self.play(Create(pent), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(l, scale=0.6) for l in lbls], lag_ratio=0.2), run_time=1.0)
        lines = ["Angle sum = (5 − 2) × 180° = 540°", "S₅ = 5/2 [2(72) + 4d] = 540", "144 + 4d = 216", "4d = 72   →   d = 18°", "72°, 90°, 108°, 126°, 144°"]
        narr = ["A pentagon has five sides, so the angles add up to three times one eighty: five hundred forty degrees.",
                "The five angles are an AP with {a|ay} equal to seventy-two, and their sum is five forty. So S five equals five forty.",
                "Multiply by two and divide by five: one forty-four plus four d equals two sixteen.",
                "Four d is seventy-two, so d is eighteen degrees.",
                "The angles are seventy-two, ninety, one hundred eight, one twenty-six and one forty-four degrees."]
        solve_block(self, lines, narr, x=-1.2, y=0.95, size=29)
        new = ["72°", "90°", "108°", "126°", "144°"]
        with self.say("Check: they add up to five hundred forty. Perfect."):
            self.play(*[Transform(lbls[i], tx(new[i], 22, GREEN, BOLD).move_to(lbls[i])) for i in range(5)], run_time=0.8)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        g = q_card("SSLC 2019  ·  Q34 (OR)  ·  3 marks", ["A line segment is divided into four parts forming an Arithmetic progression. The sum of the lengths of 3rd and 4th parts is three times the sum of the lengths of first two parts. If the length of fourth part is 14 cm, find the total length of the line segment."], LAV, y=2.4, size=23)
        show_q(self, g, "Twenty nineteen, question thirty-four, OR choice. A line segment is cut into four parts that form an AP. Parts three and four together are three times parts one and two together. The fourth part is fourteen centimetres. Find the total length.", think=6)
        lines = ["Parts: a, a + d, a + 2d, a + 3d", "(a + 2d) + (a + 3d) = 3[a + (a + d)]", "2a + 5d = 6a + 3d   →   d = 2a", "a + 3d = 14  →  7a = 14  →  a = 2, d = 4",
                 "Parts 2, 6, 10, 14   →   total 32 cm"]
        narr = ["Name the four parts: {a|ay}, {a|ay} plus d, {a|ay} plus two d, {a|ay} plus three d.",
                "Write the condition in symbols: part three plus part four equals three times, part one plus part two.",
                "Simplify: two {a|ay} plus five d equals six {a|ay} plus three d. So two d equals four {a|ay}, and d equals two {a|ay}.",
                "The fourth part is fourteen: {a|ay} plus three d. Put d equals two {a|ay}: seven {a|ay} is fourteen, so {a|ay} is two and d is four.",
                "The parts are two, six, ten and fourteen centimetres. Total: thirty-two centimetres."]
        solve_block(self, lines, narr, x=-5.9, y=0.95, size=25)
        seg = VGroup()
        x0 = 0.4
        cols = [TEAL, SKY, LAV, AMBER]
        for L, cc in zip([2, 6, 10, 14], cols):
            w = L * 0.18
            r = Rectangle(width=w, height=0.32, stroke_width=0, fill_color=cc, fill_opacity=0.9).move_to([x0 + w / 2, -1.2, 0])
            seg.add(VGroup(r, tx(f"{L}", 18, BG, BOLD).move_to(r)))
            x0 += w
        with self.say("Here they are, drawn to scale. Each part is four centimetres longer than the one before."):
            self.play(LaggedStart(*[GrowFromEdge(s, LEFT) for s in seg], lag_ratio=0.4), run_time=1.6)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 5.2 Q20", "Ramkali saves ₹5 in week 1, then ₹1.75 more each week. When does she save ₹20.75?", "find n: 20.75 = 5 + (n − 1)1.75"),
              ("Ex 5.3 Q14", "Find the sum of the odd numbers between 0 and 50.", "1, 3, …, 49 has 25 terms"),
              ("Ex 5.3 Q16", "₹700 is given as 7 prizes, each ₹20 less than the one before. Find each prize.", "S₇ = 700 with d = −20; find a"),
              ("Ex 5.3 Q17", "Classes I–XII, 3 sections each; each section plants trees = its class number. Total trees?", "3 × (1 + 2 + … + 12)"),
              ("Ex 5.3 Q20", "Potato race: bucket 5 m from the first potato, 10 potatoes 3 m apart. Total distance run?", "2 × (5 + 8 + … + 32)"),
              ("Ex 5.3 Q18", "Spiral of 13 semicircles, radii 0.5, 1.0, 1.5, … cm. Total length? (π = 22/7)", "length = π × (sum of radii)")]
        practice_board(self, "textbook exercises 5.2 and 5.3: word problems", qs,
                       "Six word problems from your textbook. For each one, first decide: is it a term, a position, or a total? Then solve. The answers come next.", hold=12)
        self.clear_content(0.5)
        hd = tx("Answers", 40, GREEN, BOLD).move_to([0, 2.6, 0])
        ans = [("Q20 (5.2)", "n = 10: the 10th week"), ("Q14", "S₂₅ = 25/2 × (1 + 49) = 625"), ("Q16", "a = 160: ₹160, 140, 120, 100, 80, 60, 40"),
               ("Q17", "3 × 78 = 234 trees"), ("Q20 (5.3)", "2 × 10/2 × (5 + 32) = 370 m"), ("Q18", "22/7 × 45.5 = 143 cm")]
        rows = VGroup(*[VGroup(chip(r, PANEL2, 18, AMBER, h=0.5), tx(a, 27, INK, SEMIBOLD)).arrange(RIGHT, buff=0.35) for r, a in ans])
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, -0.2, 0])
        with self.say("Answers. Ramkali: the tenth week. Odd numbers: six hundred twenty-five. Prizes: one sixty, one forty, one twenty, one hundred, eighty, sixty and forty rupees. Trees: two hundred thirty-four. Potato race: three hundred seventy metres. Spiral: one hundred forty-three centimetres."):
            self.play(FadeIn(hd), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.5), run_time=6)
        self.wait(2)
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("4 steps", "list values → check d → what is asked? → answer with units", TEAL),
                   ("Decode", "one term → aₙ;   how many / which → n;   total → Sₙ", SKY),
                   ("Years", "year n = start year + (n − 1)", CORAL),
                   ("Two answers?", "check each in the story (logs: 16 rows, not 25)", LAV),
                   ("Geometry", "angle sum (n − 2)180° = Sₙ of the angles", AMBER)],
                  ["Quick recap.", "Four steps: list values, check the difference, decide what's asked, and answer with units.",
                   "Decode the question: one term, a position, or a total.",
                   "With years, the first year is year one, so add n minus one.",
                   "If a quadratic gives two answers, check each one in the story.",
                   "And for polygons, the angle sum is the sum of the AP."],
                  "NEXT VIDEO", "Ch 5 · Video 6:  Board Questions, Solved", "The 3- and 4-mark AP questions from past SSLC papers",
                  "Next time: the big three and four-mark board questions, solved step by step. See you there!")
