import sys
sys.path.insert(0, "/tmp/ace")
from ace import *


def frac(n, d, size=40, color=INK, sign=""):
    num = tx(str(n), size, color, BOLD)
    den = tx(str(d), size, color, BOLD)
    w = max(num.width, den.width) + 0.12
    line = Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=3.5, color=color)
    g = VGroup(num, line, den).arrange(DOWN, buff=0.08)
    if sign:
        s = tx(sign, size, color, BOLD).next_to(line, LEFT, buff=0.1)
        g = VGroup(s, g)
    return g


def ftile(n, d, sign="", color=TEAL, w=1.3, h=1.5):
    box = RoundedRectangle(corner_radius=0.18, width=w, height=h, stroke_color=color, stroke_width=3,
                           fill_color=PANEL, fill_opacity=1)
    f = frac(n, d, 34, INK, sign).move_to(box)
    return VGroup(box, f)


# =================================================================== P0 intro
class P0(AceScene):
    part = (0, "")

    def construct(self):
        # logo sting on clean background
        letters = VGroup(*[tx(c, 150, INK, HEAVY) for c in "ACE"]).arrange(RIGHT, buff=0.12)
        letters.set_color_by_gradient(TEAL, SKY, LAV)
        bar = RoundedRectangle(corner_radius=0.05, width=letters.width, height=0.14, stroke_width=0,
                               fill_color=AMBER, fill_opacity=1).next_to(letters, DOWN, buff=0.22)
        tag = tx("Understand it.  Practise it.  ACE it.", 30, MUTED, MEDIUM).next_to(bar, DOWN, buff=0.45)
        glow = VGroup(*[Circle(radius=0.6 + 0.35 * k, stroke_width=0, fill_color=TEAL, fill_opacity=0.05)
                        for k in range(8)]).move_to(letters)
        self.sfx("rise", -10)
        self.play(FadeIn(glow, scale=0.3), run_time=0.9)
        self.sfx("boom", -6)
        self.play(LaggedStart(*[FadeIn(l, shift=DOWN * 0.8, scale=1.4) for l in letters], lag_ratio=0.18),
                  run_time=0.9, rate_func=rate_functions.ease_out_back)
        self.play(GrowFromEdge(bar, LEFT), run_time=0.5)
        shine = Rectangle(width=0.5, height=2.6, stroke_width=0, fill_color=WHITE, fill_opacity=0.25).rotate(0.3)
        shine.move_to(letters.get_left() + LEFT * 0.6)
        self.add(shine)
        self.play(shine.animate.move_to(letters.get_right() + RIGHT * 0.6), FadeIn(tag, shift=UP * 0.2), run_time=0.8)
        self.remove(shine)
        self.wait(0.6)
        self.play(FadeOut(VGroup(letters, bar, tag, glow), scale=0.9), run_time=0.6)

        self.backdrop(label=False)
        c = chip("CHAPTER 5  ·  VIDEO 1", AMBER, 24)
        t1 = tx("What is an", 56, INK, BOLD)
        t2 = tx("Arithmetic Progression?", 76, INK, HEAVY)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = tx("Karnataka SSLC Class 10 Mathematics", 28, MUTED)
        g = VGroup(c, t1, t2, sub).arrange(DOWN, buff=0.32).move_to(UP * 0.3)
        with self.say("Welcome to ACE, where we make SSLC maths easy to see, and easy to remember."):
            self.play(FadeIn(c, shift=DOWN * 0.2), run_time=0.5)
            self.play(Write(t1), run_time=0.8)
            self.play(FadeIn(t2, shift=UP * 0.3), run_time=0.8)
            self.play(FadeIn(sub), run_time=0.5)
        with self.say("This is chapter five, Arithmetic Progressions. In this first video, we answer one big question: what exactly is an arithmetic progression?"):
            self.play(Circumscribe(t2, color=AMBER, run_time=1.6))
        self.play(FadeOut(g, shift=UP * 0.5), run_time=0.6)

        hd = tx("In this video", 40, INK, BOLD).move_to([0, 2.55, 0])
        items = [("1", "Patterns in real life", TEAL), ("2", "Terms and common difference", SKY),
                 ("3", "The textbook definition and general form", LAV), ("4", "How to check if a list is an AP", AMBER),
                 ("5", "Board exam questions, solved", CORAL), ("6", "Practice questions with hints", GREEN)]
        rows = VGroup()
        for n, s, col in items:
            dot = Circle(radius=0.26, stroke_width=0, fill_color=col, fill_opacity=1)
            nt = tx(n, 22, BG, BOLD).move_to(dot)
            rows.add(VGroup(VGroup(dot, nt), tx(s, 30, INK, MEDIUM)).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.26, aligned_edge=LEFT).move_to([0, -0.25, 0])
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
        with self.say("Here's our plan. First, we spot patterns in real life. Then we learn two key words: term, and common difference."):
            for r in rows[:2]:
                self.sfx("pop", -16)
                self.play(FadeIn(r, shift=RIGHT * 0.4), run_time=0.5)
                self.wait(1.2)
        with self.say("Next, the exact textbook definition and the general form. Then, a simple method to check if any list is an AP."):
            for r in rows[2:4]:
                self.sfx("pop", -16)
                self.play(FadeIn(r, shift=RIGHT * 0.4), run_time=0.5)
                self.wait(1.4)
        with self.say("And finally, real board exam questions, solved step by step, and practice questions for you to try."):
            for r in rows[4:]:
                self.sfx("pop", -16)
                self.play(FadeIn(r, shift=RIGHT * 0.4), run_time=0.5)
                self.wait(1.0)
        self.close_part()


# =================================================================== P1 patterns
class P1(AceScene):
    part = (1, "Patterns in real life")

    def construct(self):
        self.backdrop()
        self.open_part()
        with self.say("Your textbook opens this chapter with patterns from daily life. Let's look at five of them, and find out what makes some of them special."):
            src = chip("Textbook  §5.1  Introduction", PANEL2, 20, INK)
            src.to_edge(UP, buff=0.95)
            self.play(FadeIn(src), run_time=0.5)

        # ---- 1. Reena salary bars
        title = tx("① Reena's monthly salary", 30, TEAL, SEMIBOLD).move_to([-3.6, 2.2, 0])
        axis = Line([-6.2, -2.0, 0], [-0.8, -2.0, 0], color=DIM, stroke_width=3)
        vals = [8000, 8500, 9000, 9500]
        bars = VGroup()
        for i, v in enumerate(vals):
            h = (v - 6000) / 4000 * 3.2
            b = RoundedRectangle(corner_radius=0.08, width=0.95, height=h, stroke_width=0,
                                 fill_color=interpolate_color(ManimColor(TEAL), ManimColor(SKY), i / 3), fill_opacity=1)
            b.move_to([-5.5 + i * 1.3, -2.0 + h / 2, 0])
            lab = tx(f"₹{v}", 20, INK, SEMIBOLD).next_to(b, UP, buff=0.1)
            yr = tx(f"Year {i + 1}", 16, MUTED).next_to(axis, DOWN, buff=0.12).set_x(b.get_x())
            bars.add(VGroup(b, lab, yr))
        with self.say("One. Reena gets a job with a starting salary of eight thousand rupees a month, and a raise of five hundred rupees every year."):
            self.play(FadeOut(src), FadeIn(title), Create(axis), run_time=0.6)
            self.play(GrowFromEdge(bars[0][0], DOWN), FadeIn(bars[0][1]), FadeIn(bars[0][2]), run_time=0.7)
        with self.say("So her salary goes: eight thousand, eight thousand five hundred, nine thousand, nine thousand five hundred. Each year, we add five hundred."):
            for i in range(1, 4):
                self.sfx("pop", -16)
                self.play(GrowFromEdge(bars[i][0], DOWN), FadeIn(bars[i][1]), FadeIn(bars[i][2]), run_time=0.6)
                pl = tx("+500", 18, AMBER, BOLD).move_to([(bars[i - 1][0].get_x() + bars[i][0].get_x()) / 2, bars[i][1].get_top()[1] + 0.3, 0])
                self.play(FadeIn(pl, shift=UP * 0.2), run_time=0.3)
                bars[i].add(pl)

        # ---- 2. Ladder
        t2 = tx("② Ladder rungs (cm)", 30, LAV, SEMIBOLD).move_to([3.6, 2.2, 0])
        rails = VGroup(Line([1.4, -2.1, 0], [2.4, 1.7, 0]), Line([5.8, -2.1, 0], [4.8, 1.7, 0])).set_stroke(MUTED, 5)
        rungs = VGroup()
        lens = [45, 43, 41, 39, 37, 35, 33, 31]
        for i, L in enumerate(lens):
            y = -1.85 + i * 0.47
            frac_ = (y + 2.1) / 3.8
            xl = 1.4 + frac_ * 1.0
            xr = 5.8 - frac_ * 1.0
            r = Line([xl, y, 0], [xr, y, 0], stroke_width=6, color=interpolate_color(ManimColor(LAV), ManimColor(CORAL), i / 7))
            lab = tx(str(L), 16, INK, SEMIBOLD).next_to(r, RIGHT, buff=0.95 - frac_ * 0.9 + 0.1).set_x(6.4)
            rungs.add(VGroup(r, lab))
        with self.say("Two. The rungs of a ladder get shorter by two centimetres, from bottom to top: forty-five, forty-three, forty-one, and so on, down to thirty-one."):
            self.play(FadeIn(t2), Create(rails), run_time=0.6)
            self.play(LaggedStart(*[AnimationGroup(Create(r[0]), FadeIn(r[1])) for r in rungs], lag_ratio=0.35), run_time=3.8)
        with self.say("Here, each time, we add minus two. Adding a negative number is still adding a fixed number."):
            m2 = tx("each step: + (−2)", 24, AMBER, BOLD).move_to([3.6, -2.55, 0])
            self.play(FadeIn(m2, shift=UP * 0.2), run_time=0.5)
            self.play(Indicate(rungs[1][1], color=AMBER), Indicate(rungs[2][1], color=AMBER), run_time=1.0)
        left_group = VGroup(title, axis, bars)
        right_group = VGroup(t2, rails, rungs, m2)
        self.play(left_group.animate.scale(0.38).move_to([-5.2, 1.65, 0]), right_group.animate.scale(0.38).move_to([-2.4, 1.65, 0]),
                  run_time=0.9)

        # ---- 3,4,5 other patterns
        def mini(title_s, seq_s, color, rule):
            t = tx(title_s, 22, color, SEMIBOLD)
            s = tx(seq_s, 28, INK, BOLD)
            r = tx(rule, 18, MUTED)
            return VGroup(t, s, r).arrange(DOWN, buff=0.14)

        sv = mini("③ Savings scheme (₹)", "10000, 12500, 15625, ...", SKY, "× 5/4 every 3 years")
        sq = mini("④ Unit squares in squares", "1, 4, 9, 16, ...", GREEN, "square numbers")
        rb = mini("⑤ Pairs of rabbits", "1, 1, 2, 3, 5, 8", CORAL, "add the previous two")
        sv.move_to([3.0, 1.6, 0])
        sq.move_to([3.0, 0.0, 0])
        rb.move_to([3.0, -1.6, 0])
        # little square grids
        grids = VGroup()
        for k in (1, 2, 3):
            g = VGroup(*[Square(0.16, stroke_width=1.5, stroke_color=GREEN, fill_color=GREEN, fill_opacity=0.25)
                         for _ in range(k * k)]).arrange_in_grid(k, k, buff=0)
            grids.add(g)
        grids.arrange(RIGHT, buff=0.25, aligned_edge=DOWN).next_to(sq, LEFT, buff=0.4)
        with self.say("Three. In a savings scheme, the money becomes five by four times every three years: ten thousand, twelve thousand five hundred, fifteen thousand six hundred twenty-five. Here we multiply. We are not adding a fixed number."):
            self.play(FadeIn(sv, shift=LEFT * 0.3), run_time=0.6)
            self.wait(3.0)
            self.play(Indicate(sv[2], color=AMBER), run_time=1.0)
        with self.say("Four. The unit squares inside squares of side one, two and three are one, four, nine: the square numbers."):
            self.play(FadeIn(sq, shift=LEFT * 0.3), LaggedStart(*[FadeIn(g, scale=0.5) for g in grids], lag_ratio=0.4), run_time=1.5)
        with self.say("And five. A family of rabbits grows as one, one, two, three, five, eight. Each number is the sum of the previous two."):
            self.play(FadeIn(rb, shift=LEFT * 0.3), run_time=0.6)

        # sort into bins: clean slate with five chips
        self.clear_content(0.5)
        chips_data = [("Salary: 8000, 8500, 9000, ...", TEAL, True), ("Ladder: 45, 43, 41, ...", LAV, True),
                      ("Savings: 10000, 12500, 15625, ...", SKY, False), ("Squares: 1, 4, 9, 16, ...", GREEN, False),
                      ("Rabbits: 1, 1, 2, 3, 5, 8", CORAL, False)]
        chs = VGroup(*[chip(t, PANEL2, 22, c) for t, c, _ in chips_data]).arrange(DOWN, buff=0.18).move_to([0, 0.6, 0])
        for ch_, (_, c, _) in zip(chs, chips_data):
            ch_[0].set_stroke(c, 2)
        binL = card(6.2, 2.5, GREEN).move_to([-3.4, -0.9, 0])
        binR = card(6.2, 2.5, CORAL).move_to([3.4, -0.9, 0])
        bl = tx("Add the SAME fixed number", 26, GREEN, BOLD).next_to(binL, UP, buff=0.12)
        br = tx("Other patterns", 26, CORAL, BOLD).next_to(binR, UP, buff=0.12)
        with self.say("Now let's sort them. Which patterns are made by adding the same fixed number every time?"):
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chs], lag_ratio=0.15), run_time=1.2)
            self.play(chs.animate.scale(0.8).move_to([0, 2.0, 0]), run_time=0.6)
            self.play(FadeIn(binL), FadeIn(binR), Write(bl), Write(br), run_time=0.9)
        with self.say("Reena's salary, and the ladder rungs! The other three use multiplying, squaring, or adding the previous two."):
            good = [c for c, d in zip(chs, chips_data) if d[2]]
            bad = [c for c, d in zip(chs, chips_data) if not d[2]]
            self.sfx("correct", -12)
            self.play(*[c.animate.scale(1.1).move_to(binL.get_center() + UP * (0.45 - 0.9 * i)) for i, c in enumerate(good)], run_time=1.0)
            self.sfx("pop", -14)
            self.play(*[c.animate.move_to(binR.get_center() + UP * (0.7 - 0.7 * i)) for i, c in enumerate(bad)], run_time=1.0)
        with self.say("Lists made by adding the same fixed number again and again are called arithmetic progressions. That's what this whole chapter is about."):
            self.play(Circumscribe(binL, color=AMBER, run_time=1.6))
            ap = chip("Arithmetic Progressions  (AP)", TEAL, 30).move_to([0, -2.6, 0])
            self.sfx("chime", -12)
            self.play(FadeIn(ap, shift=UP * 0.2), run_time=0.5)
        self.close_part()


# =================================================================== P2 3D auditorium
class P2(Ace3DScene):
    part = (2, "An example you can picture")

    def construct(self):
        self.set_camera_orientation(phi=62 * DEGREES, theta=-90 * DEGREES, zoom=0.9)
        self.backdrop()
        self.open_part()
        floor = Rectangle(width=13, height=9, stroke_width=0, fill_color="#121a3d", fill_opacity=1).shift(DOWN * 0.5)
        stage = Prism(dimensions=[8, 1.6, 0.5]).set_fill("#3B2F63", 1).set_stroke(width=0).move_to([0, 3.4, 0.25])
        screen = Rectangle(width=6, height=1.6, stroke_width=0, fill_color="#5B4B9A", fill_opacity=1)
        screen.rotate(PI / 2, axis=RIGHT).move_to([0, 4.2, 1.3])
        stxt = tx("STAGE", 32, INK, BOLD).rotate(PI / 2, axis=RIGHT).move_to([0, 4.15, 1.3])
        counts = [8, 10, 12, 14]
        cols = [TEAL, SKY, "#7C9CF0", LAV]
        rows = []
        for i, (n, c) in enumerate(zip(counts, cols)):
            y = 1.6 - i * 1.35
            seats = VGroup()
            for k in range(n):
                x = (k - (n - 1) / 2) * 0.78
                base = Prism(dimensions=[0.6, 0.55, 0.3]).set_fill(c, 1).set_stroke(BLACK, 0.5, 0.3).move_to([x, y, 0.15])
                back = Prism(dimensions=[0.6, 0.12, 0.6]).set_fill(interpolate_color(ManimColor(c), ManimColor(BLACK), 0.3), 1) \
                    .set_stroke(BLACK, 0.5, 0.3).move_to([x, y - 0.3, 0.45])
                seats.add(VGroup(base, back))
            rows.append(seats)
        with self.say("Here is one more example. This one is not from the textbook. We made it up, so you can picture an AP. Imagine your school auditorium."):
            self.play(FadeIn(stage), FadeIn(screen), FadeIn(stxt), run_time=1.0)
            self.move_camera(theta=-80 * DEGREES, run_time=2.5)
        labels = []
        for i, n in enumerate(counts):
            lab = VGroup(chip(f"Row {i + 1}", cols[i], 22), tx(f"{n} seats", 28, INK, BOLD)).arrange(RIGHT, buff=0.25)
            lab.to_edge(LEFT, buff=0.6).shift(UP * (1.3 - i * 0.75))
            bgl = RoundedRectangle(corner_radius=0.14, width=3.3, height=0.62, stroke_width=0, fill_color=BG,
                                   fill_opacity=0.85).move_to(lab).align_to(lab, LEFT).shift(LEFT * 0.12)
            labels.append(VGroup(bgl, lab))
        words = ["The first row has eight seats.", "The second row has ten.", "The third row has twelve.", "And the fourth row has fourteen."]
        for i in range(4):
            with self.say(words[i]):
                self.sfx("pop", -14)
                self.play(LaggedStart(*[FadeIn(s, shift=OUT * 0.8) for s in rows[i]], lag_ratio=0.08), run_time=1.2)
                self.add_fixed_in_frame_mobjects(labels[i])
                self.play(FadeIn(labels[i], shift=RIGHT * 0.3), run_time=0.4)
        with self.say("Every row has exactly two more seats than the row in front of it."):
            self.move_camera(phi=50 * DEGREES, theta=-62 * DEGREES, zoom=0.95, run_time=3.0)
        seq = VGroup(*[tile(n, c, w=1.0, h=0.85, size=36) for n, c in zip(counts, cols)]).arrange(RIGHT, buff=0.5)
        plus = VGroup(*[tx("+2", 24, AMBER, BOLD) for _ in range(3)])
        for k in range(3):
            plus[k].move_to((seq[k].get_right() + seq[k + 1].get_left()) / 2 + UP * 0.6)
        panel = card(seq.width + 1.0, 2.1, AMBER, PANEL, 0.97)
        G = VGroup(panel, seq, plus)
        seq.move_to(panel).shift(DOWN * 0.15)
        plus.shift(DOWN * 0.15)
        G.to_edge(RIGHT, buff=0.4).shift(DOWN * 1.2)
        with self.say("Eight, ten, twelve, fourteen. Start at eight, and keep adding two. That is an arithmetic progression, hiding in plain sight."):
            self.add_fixed_in_frame_mobjects(G)
            self.play(FadeIn(panel), LaggedStart(*[FadeIn(t, scale=0.6) for t in seq], lag_ratio=0.3), run_time=1.6)
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in plus], lag_ratio=0.3), run_time=1.0)
            self.begin_ambient_camera_rotation(rate=0.05)
        self.stop_ambient_camera_rotation()
        self.close_part()


# =================================================================== P3 terms
class P3(AceScene):
    part = (3, "Terms and their names")

    def construct(self):
        self.backdrop()
        self.open_part()
        ts, cm = seq_row([8, 10, 12, 14], y=0.9)
        dots = tx(". . .", 46, MUTED, BOLD).next_to(ts, RIGHT, buff=0.5)
        with self.say("Let's keep only the numbers: eight, ten, twelve, fourteen. Each number in the list is called a term."):
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in ts], lag_ratio=0.25), FadeIn(cm), run_time=1.4)
            lbl = tx("Each number in the list is called a  term", 30, INK, SEMIBOLD, t2c={"term": AMBER}).move_to([0, 2.45, 0])
            self.play(FadeIn(lbl, shift=DOWN * 0.2), run_time=0.6)
            for t in ts:
                self.play(Indicate(t, color=AMBER, scale_factor=1.1), run_time=0.35)
        names = VGroup()
        for i, t in enumerate(ts):
            n = VGroup(tx("a", 34, TEAL, BOLD), tx(str(i + 1), 20, TEAL, BOLD))
            n[1].next_to(n[0], DR, buff=0.02).shift(UP * 0.12)
            n.next_to(t, DOWN, buff=0.3)
            names.add(n)
        with self.say("We give each term a name using its position. The first term is {a|ay} one, the second is {a|ay} two, then {a|ay} three, {a|ay} four. The small number tells us the position."):
            self.play(LaggedStart(*[FadeIn(n, shift=UP * 0.2) for n in names], lag_ratio=0.45), run_time=3.2)
        pos = VGroup(*[tx(s, 18, MUTED) for s in ["1st", "2nd", "3rd", "4th"]])
        for p, n in zip(pos, names):
            p.next_to(n, DOWN, buff=0.12)
        with self.say("In general, {a|ay} sub n means the term in the n-th position."):
            self.play(FadeIn(pos), run_time=0.6)
            gen = VGroup(tx("a", 40, AMBER, BOLD), tx("n", 24, AMBER, BOLD))
            gen[1].next_to(gen[0], DR, buff=0.02).shift(UP * 0.14)
            gtxt = VGroup(gen, tx("=  the term in the nth position", 28, INK)).arrange(RIGHT, buff=0.3).move_to([0, -1.75, 0])
            self.play(FadeIn(gtxt, shift=UP * 0.2), run_time=0.7)
        with self.say("Terms that come one right after another are called consecutive terms. Eight and ten. Ten and twelve. Twelve and fourteen."):
            self.play(FadeOut(gtxt), run_time=0.3)
            br = SurroundingRectangle(VGroup(ts[0], ts[1]), color=AMBER, buff=0.15, corner_radius=0.22, stroke_width=4)
            ct = tx("consecutive terms", 28, AMBER, BOLD).move_to([0, -1.75, 0])
            self.play(Create(br), FadeIn(ct), run_time=0.8)
            self.play(br.animate.become(SurroundingRectangle(VGroup(ts[1], ts[2]), color=AMBER, buff=0.15, corner_radius=0.22, stroke_width=4)), run_time=0.7)
            self.wait(0.4)
            self.play(br.animate.become(SurroundingRectangle(VGroup(ts[2], ts[3]), color=AMBER, buff=0.15, corner_radius=0.22, stroke_width=4)), run_time=0.7)
        self.clear_content(0.5)

        # finite vs infinite
        l1 = tx("147,  148,  149,  . . . ,  157", 32, INK, BOLD)
        l1c = tx("Heights (cm) of students in a queue", 22, MUTED)
        l2 = tx("1,  2,  3,  4,  . . .", 34, INK, BOLD)
        l2c = tx("goes on forever", 22, MUTED)
        c1 = card(6.2, 2.6, TEAL).move_to([-3.3, 0.4, 0])
        c2 = card(6.2, 2.6, LAV).move_to([3.3, 0.4, 0])
        h1 = chip("FINITE AP", TEAL, 24).next_to(c1, UP, buff=-0.3)
        h2 = chip("INFINITE AP", LAV, 24).next_to(c2, UP, buff=-0.3)
        VGroup(l1, l1c).arrange(DOWN, buff=0.25).move_to(c1).shift(DOWN * 0.1)
        VGroup(l2, l2c).arrange(DOWN, buff=0.25).move_to(c2).shift(DOWN * 0.1)
        with self.say("One more idea from the textbook. The heights of students standing in a queue, one hundred forty-seven, one hundred forty-eight, up to one hundred fifty-seven centimetres, form an AP that stops. It has a last term. That's a finite AP."):
            self.play(FadeIn(c1), FadeIn(h1), run_time=0.5)
            self.play(Write(l1), FadeIn(l1c), run_time=1.5)
            lt = tx("last term", 20, AMBER, BOLD).next_to(c1, DOWN, buff=0.15).align_to(l1, RIGHT)
            self.play(FadeIn(lt, shift=UP * 0.15), Indicate(l1[-3:], color=AMBER), run_time=0.9)
        with self.say("But one, two, three, four, and so on, never stops. The three dots tell you it continues forever. It has no last term. That's an infinite AP."):
            self.play(FadeIn(c2), FadeIn(h2), run_time=0.5)
            self.play(Write(l2), FadeIn(l2c), run_time=1.3)
            self.play(Indicate(l2[-5:], color=AMBER, scale_factor=1.3), run_time=1.0)
        self.close_part()


# =================================================================== P4 common difference
class P4(AceScene):
    part = (4, "The common difference, d")

    def construct(self):
        self.backdrop()
        self.open_part()
        ts, cm = seq_row([8, 10, 12, 14], y=1.4)
        self.play(FadeIn(ts), FadeIn(cm), run_time=0.5)
        eqs = VGroup()
        with self.say("Now the most important idea of this video. Subtract each term from the term that comes right after it."):
            hint = tx("next term  −  term before it", 28, MUTED).move_to([0, 2.6, 0])
            self.play(FadeIn(hint, shift=DOWN * 0.2), run_time=0.5)
        pairs = [(10, 8, "a₂ − a₁"), (12, 10, "a₃ − a₂"), (14, 12, "a₄ − a₃")]
        lines = ["{a|ay} two minus {a|ay} one: ten minus eight is two.", "{a|ay} three minus {a|ay} two: twelve minus ten is two.",
                 "{a|ay} four minus {a|ay} three: fourteen minus twelve is two."]
        for k, (b, a, nm) in enumerate(pairs):
            with self.say(lines[k]):
                arc = jump_arc(ts[k], ts[k + 1], "+2")
                eq_ = VGroup(tx(f"{b} − {a}  =", 34, INK, SEMIBOLD), tx("2", 38, AMBER, BOLD)).arrange(RIGHT, buff=0.15)
                e = VGroup(tx(nm, 26, MUTED, MEDIUM), eq_).arrange(DOWN, buff=0.12)
                e.move_to([(-4.2 + 4.2 * k), -1.2, 0])
                self.sfx("pop", -16)
                self.play(Create(arc[0]), FadeIn(arc[1]), run_time=0.6)
                self.play(FadeIn(e, shift=UP * 0.2), run_time=0.5)
                eqs.add(VGroup(arc, e))
        with self.say("The difference is the same every time. This fixed number is called the common difference, and we write it as d. Here, d equals two."):
            self.play(*[Circumscribe(e[1][1][1], Circle, color=AMBER) for e in eqs], run_time=1.2)
            banner = chip("Common difference   d = 2", TEAL, 30).move_to([0, -2.55, 0])
            self.sfx("chime", -12)
            self.play(FadeIn(banner, shift=UP * 0.3), run_time=0.6)
        with self.say("In symbols: d equals {a|ay} two minus {a|ay} one, which equals {a|ay} three minus {a|ay} two, and so on. Any term minus the term just before it."):
            self.play(FadeOut(hint), run_time=0.3)
            sym = tx("d  =  a₂ − a₁  =  a₃ − a₂  =  a₄ − a₃  =  . . .", 34, AMBER, BOLD).move_to([0, 2.6, 0])
            self.play(Write(sym), run_time=1.6)
        self.clear_content(0.5)

        # ---- d can be positive, negative or zero  (textbook 5.2 lists)
        hd = tx("d can be positive, negative or zero", 36, INK, BOLD).move_to([0, 2.65, 0])
        with self.say("Your textbook says: remember, the common difference can be positive, negative, or zero. Let's see all three, using lists straight from section five point two."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
            ch = chip("Textbook §5.2", PANEL2, 18, INK).next_to(hd, DOWN, buff=0.18)
            self.play(FadeIn(ch), run_time=0.4)

        def lane(vals, y, color, dlabel, nl_range):
            nl = NumberLine(x_range=nl_range, length=7.2, include_numbers=False, color=DIM, stroke_width=3)
            nl.move_to([1.9, y, 0])
            ticks = VGroup(*[tx(str(v), 16, MUTED).next_to(nl.n2p(v), DOWN, buff=0.12) for v in vals])
            seq = tx(",  ".join(str(v) for v in vals) + ",  ...", 26, INK, BOLD).move_to([-4.4, y + 0.05, 0])
            dl = tx(dlabel, 26, color, BOLD).next_to(seq, DOWN, buff=0.12)
            return nl, ticks, seq, dl

        A = lane([100, 70, 40, 10], 0.75, CORAL, "d = 70 − 100 = −30", [0, 110, 10])
        B = lane([1, 2, 3, 4], -0.65, GREEN, "d = 2 − 1 = 1", [0, 5, 1])
        C = lane([3, 3, 3, 3], -2.05, SKY, "d = 3 − 3 = 0", [0, 6, 1])
        with self.say("One, two, three, four. Each step adds one. d equals plus one, so the terms move to the right, and get bigger."):
            nl, tk, sq, dl = B
            self.play(FadeIn(sq), Create(nl), run_time=0.7)
            dot = Dot(nl.n2p(1), radius=0.12, color=GREEN)
            self.play(FadeIn(dot), FadeIn(tk[0]), run_time=0.3)
            for v in (2, 3, 4):
                a = ArcBetweenPoints(nl.n2p(v - 1) + UP * 0.12, nl.n2p(v) + UP * 0.12, angle=-PI / 1.7, color=GREEN, stroke_width=3)
                self.play(Create(a), dot.animate.move_to(nl.n2p(v)), FadeIn(tk[v - 1]), run_time=0.45)
            self.play(FadeIn(dl), run_time=0.4)
        with self.say("One hundred, seventy, forty, ten. Each term is thirty less than the one before. Here d equals minus thirty: the terms move left, and get smaller."):
            nl, tk, sq, dl = A
            self.play(FadeIn(sq), Create(nl), run_time=0.7)
            dot = Dot(nl.n2p(100), radius=0.12, color=CORAL)
            self.play(FadeIn(dot), FadeIn(tk[0]), run_time=0.3)
            for k, v in enumerate([70, 40, 10]):
                a = ArcBetweenPoints(nl.n2p(v + 30) + UP * 0.12, nl.n2p(v) + UP * 0.12, angle=PI / 1.7, color=CORAL, stroke_width=3)
                self.play(Create(a), dot.animate.move_to(nl.n2p(v)), FadeIn(tk[k + 1]), run_time=0.5)
            self.play(FadeIn(dl), run_time=0.4)
        with self.say("And three, three, three, three. We add zero each time. d equals zero: the terms stay where they are. This is still an AP!"):
            nl, tk, sq, dl = C
            self.play(FadeIn(sq), Create(nl), run_time=0.7)
            dot = Dot(nl.n2p(3), radius=0.12, color=SKY)
            self.play(FadeIn(dot), FadeIn(tk[0]), run_time=0.3)
            for _ in range(3):
                self.play(dot.animate.scale(1.5), run_time=0.25)
                self.play(dot.animate.scale(1 / 1.5), run_time=0.25)
            self.play(FadeIn(dl), run_time=0.4)
        self.clear_content(0.5)

        # ---- order of subtraction
        ts, cm = seq_row([6, 3, 0, "−3"], color=AMBER, y=1.3)
        with self.say("Now, the most common mistake. Look at six, three, zero, minus three. To find d, we subtract six from three, not three from six."):
            self.play(FadeIn(ts), FadeIn(cm), run_time=0.6)
            right = VGroup(tick_mark(GREEN, 0.45), tx("d = 3 − 6 = −3", 40, GREEN, BOLD)).arrange(RIGHT, buff=0.35).move_to([-3.2, -0.6, 0])
            wrong = VGroup(cross_mark(CORAL, 0.35), tx("d = 6 − 3 = 3", 40, CORAL, BOLD)).arrange(RIGHT, buff=0.35).move_to([3.2, -0.6, 0])
            self.play(FadeIn(right, shift=UP * 0.2), run_time=0.6)
            self.sfx("correct", -14)
            self.wait(0.6)
            self.play(FadeIn(wrong, shift=UP * 0.2), run_time=0.6)
            self.sfx("wrong", -14)
            self.play(wrong[1].animate.set_opacity(0.4), run_time=0.4)
        with self.say("Always take a term, minus the term before it, even when the next term is smaller. Then the sign of d comes out right."):
            n = self.note("Rule:  d = (a term) − (the term just before it)", AMBER, -2.0, 28)
            self.play(FadeIn(n, shift=UP * 0.2), run_time=0.6)
        self.close_part()


# =================================================================== P5 definition + general form
class P5(AceScene):
    part = (5, "Definition and general form")

    def construct(self):
        self.backdrop()
        self.open_part()
        card_ = card(12.8, 2.7, TEAL).move_to([0, 1.25, 0])
        bar = Rectangle(width=0.12, height=2.3, stroke_width=0, fill_color=TEAL, fill_opacity=1).next_to(card_.get_left(), RIGHT, buff=0.25)
        lines = ["An arithmetic progression is a list of numbers",
                 "in which each term is obtained by adding a fixed number",
                 "to the preceding term except the first term."]
        para = VGroup(*[Text(l, font=FONT, font_size=31, color=INK, weight=MEDIUM,
                             t2c={"fixed number": AMBER, "preceding term": AMBER, "arithmetic progression": TEAL})
                        for l in lines]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        para.move_to(card_).align_to(bar, LEFT).shift(RIGHT * 0.45)
        src = chip("Textbook §5.2  ·  Definition", PANEL2, 18, INK).next_to(card_, UP, buff=0.15).align_to(card_, LEFT)
        with self.say("Now we're ready for the exact definition from your textbook. An arithmetic progression is a list of numbers in which each term is obtained by adding a fixed number to the preceding term, except the first term."):
            self.play(FadeIn(card_), GrowFromEdge(bar, DOWN), FadeIn(src), run_time=0.7)
            for l in para:
                self.play(AddTextLetterByLetter(l), run_time=2.3)
        with self.say("Why except the first term? Because the first term has nothing before it. It's where we start."):
            u = Underline(para[2][-15:], color=AMBER, stroke_width=4)
            self.play(Create(u), run_time=0.6)
            self.play(Indicate(para[2][-15:], color=AMBER), run_time=1.0)
        self.play(VGroup(card_, bar, para, src, u).animate.scale(0.62).to_edge(UP, buff=0.95), run_time=0.8)

        # general form builder
        with self.say("So every AP is built from just two things. A starting value, the first term, which we call {a|ay}. And the fixed number we keep adding, d."):
            ta = tile("a", TEAL, w=1.5, h=1.0, size=44).move_to([-5.0, 0.0, 0])
            self.play(FadeIn(ta, scale=0.6), run_time=0.5)
            dch = chip("+ d", AMBER, 32).move_to([-5.0, -1.4, 0])
            self.play(FadeIn(dch, shift=UP * 0.2), run_time=0.5)
        forms = ["a + d", "a + 2d", "a + 3d"]
        tiles = [ta]
        with self.say("Start with {a|ay}. Add d: {a|ay} plus d. Add d again: {a|ay} plus two d. Again: {a|ay} plus three d. And so on."):
            for k, f in enumerate(forms):
                nt = tile(f, TEAL, w=2.0, h=1.0, size=34).move_to([-5.0 + 2.6 * (k + 1), 0.0, 0])
                arc = jump_arc(tiles[-1], nt, "+d", AMBER, up=False, size=24)
                self.sfx("pop", -16)
                self.play(Create(arc[0]), FadeIn(arc[1]), TransformFromCopy(tiles[-1], nt), run_time=0.8)
                self.wait(0.5)
                tiles.append(nt)
            dots = tx(". . .", 40, MUTED, BOLD).next_to(tiles[-1], RIGHT, buff=0.3)
            self.play(FadeIn(dots), run_time=0.3)
        with self.say("{a|ay}, {a|ay} plus d, {a|ay} plus two d, {a|ay} plus three d. This is called the general form of an AP."):
            gf = chip("General form:   a,  a + d,  a + 2d,  a + 3d,  . . .", TEAL, 30).move_to([0, -2.4, 0])
            self.sfx("chime", -12)
            self.play(FadeIn(gf, shift=UP * 0.3), run_time=0.7)
        self.clear_content(0.5)

        # minimum info: a and d
        hd = tx("Know a and d  →  know the whole AP", 36, INK, BOLD).move_to([0, 2.6, 0])
        rowsdata = [("a = 6,  d = 3", ["6", "9", "12", "15"], TEAL), ("a = 6,  d = −3", ["6", "3", "0", "−3"], CORAL),
                    ("a = −7,  d = −2", ["−7", "−9", "−11", "−13"], LAV), ("a = 2,  d = 0", ["2", "2", "2", "2"], SKY)]
        with self.say("What's the minimum information you need to write an AP? Just two values: {a|ay} and d. Watch."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
        speak = ["{a|ay} equals six, d equals three: six, nine, twelve, fifteen.",
                 "{a|ay} equals six, d equals minus three: six, three, zero, minus three.",
                 "{a|ay} equals minus seven, d equals minus two: minus seven, minus nine, minus eleven, minus thirteen.",
                 "And {a|ay} equals two, d equals zero: two, two, two, two."]
        for i, (lab, vals, col) in enumerate(rowsdata):
            y = 1.45 - i * 1.15
            l = tx(lab, 28, col, BOLD).move_to([-4.3, y, 0])
            ar = Arrow([-2.4, y, 0], [-1.6, y, 0], buff=0, color=DIM, stroke_width=4)
            ts = VGroup(*[tile(v, col, w=1.15, h=0.8, size=30) for v in vals]).arrange(RIGHT, buff=0.3).move_to([1.7, y, 0])
            with self.say(speak[i]):
                self.play(FadeIn(l, shift=RIGHT * 0.2), GrowArrow(ar), run_time=0.5)
                self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.3) for t in ts], lag_ratio=0.3), run_time=1.3)
        self.close_part()


# =================================================================== P6 is it an AP?
class P6(AceScene):
    part = (6, "Is it an AP?  The 3-step check")

    def construct(self):
        self.backdrop()
        self.open_part()
        steps = [("1", "Find the differences of consecutive terms:  a₂ − a₁,  a₃ − a₂,  a₄ − a₃", TEAL),
                 ("2", "All differences equal?  →  It IS an AP, and d = that difference", GREEN),
                 ("3", "Any difference not equal?  →  It is NOT an AP", CORAL)]
        rows = VGroup()
        for n, s, c in steps:
            d = Circle(radius=0.3, stroke_width=0, fill_color=c, fill_opacity=1)
            t = tx(n, 24, BG, BOLD).move_to(d)
            rows.add(VGroup(VGroup(d, t), tx(s, 25, INK, MEDIUM)).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.3, 0])
        hd = tx("How to check if a list is an AP", 38, INK, BOLD).move_to([0, 2.55, 0])
        with self.say("Given any list of numbers, how do you decide if it's an AP? Use this three-step check."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
        say_ = ["Step one. Find the difference between every pair of consecutive terms.",
                "Step two. If all the differences are equal, it is an AP, and that difference is d.",
                "Step three. If even one difference is different, it is not an AP."]
        for r, s in zip(rows, say_):
            with self.say(s):
                self.sfx("pop", -16)
                self.play(FadeIn(r, shift=RIGHT * 0.4), run_time=0.6)
        self.clear_content(0.5)

        # ---- Textbook Example 1 (fractions)
        ch = chip("Textbook  Example 1", AMBER, 22).move_to([0, 2.6, 0])
        q = tx("For the AP below, write the first term a and the common difference d.", 26, INK).move_to([0, 2.0, 0])
        ft = VGroup(ftile(3, 2), ftile(1, 2), ftile(1, 2, "−"), ftile(3, 2, "−")).arrange(RIGHT, buff=0.55).move_to([0, 0.5, 0])
        with self.say("Let's do textbook example one. For the AP: three by two, one by two, minus one by two, minus three by two, write the first term, {a|ay}, and the common difference, d."):
            self.play(FadeIn(ch), FadeIn(q), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in ft], lag_ratio=0.25), run_time=1.4)
        with self.say("The first term is simply the first number. {a|ay} equals three by two."):
            r1 = SurroundingRectangle(ft[0], color=TEAL, buff=0.1, corner_radius=0.2)
            a_eq = VGroup(tx("a  =", 38, TEAL, BOLD), frac(3, 2, 34, TEAL)).arrange(RIGHT, buff=0.25).move_to([-3.5, -1.5, 0])
            self.play(Create(r1), FadeIn(a_eq, shift=UP * 0.2), run_time=0.8)
        with self.say("For d, take the second term minus the first: one by two minus three by two. That's minus two by two, which is minus one."):
            d_eq = VGroup(tx("d  =", 38, AMBER, BOLD), frac(1, 2, 34, AMBER), tx("−", 38, AMBER, BOLD), frac(3, 2, 34, AMBER),
                          tx("=", 38, AMBER, BOLD), frac(2, 2, 34, AMBER, "−"), tx("=  −1", 38, AMBER, BOLD)).arrange(RIGHT, buff=0.2)
            d_eq.move_to([2.6, -1.5, 0])
            self.play(Indicate(ft[1], color=AMBER), Indicate(ft[0], color=AMBER), run_time=0.8)
            self.play(FadeIn(d_eq[:4], shift=UP * 0.2), run_time=0.7)
            self.wait(1.2)
            self.play(FadeIn(d_eq[4:], shift=UP * 0.2), run_time=0.7)
            self.sfx("correct", -14)
        with self.say("Once you know the numbers are in AP, you can use any two consecutive terms to find d."):
            n = self.note("a = 3/2,   d = −1", GREEN, -2.6, 26)
            self.play(FadeIn(n), run_time=0.5)
        self.clear_content(0.5)

        # ---- Textbook Example 2
        ch = chip("Textbook  Example 2", AMBER, 22).move_to([0, 2.6, 0])
        q = tx("Which of these lists form an AP? If they do, write the next two terms.", 26, INK).move_to([0, 2.0, 0])
        with self.say("Textbook example two. Which of these lists form an AP? If they form an AP, write the next two terms."):
            self.play(FadeIn(ch), FadeIn(q), run_time=0.6)

        cases = [
            ("(i)", ["4", "10", "16", "22"], ["6", "6", "6"], True, "d = 6.  Next: 22 + 6 = 28,  28 + 6 = 34",
             "Part one: four, ten, sixteen, twenty-two. Ten minus four is six. Sixteen minus ten is six. Twenty-two minus sixteen is six.",
             "All equal, so it is an AP with d equals six. The next two terms are twenty-eight and thirty-four."),
            ("(ii)", ["1", "−1", "−3", "−5"], ["−2", "−2", "−2"], True, "d = −2.  Next: −5 + (−2) = −7,  −9",
             "Part two: one, minus one, minus three, minus five. Minus one minus one is minus two. Minus three minus minus one is minus two. Minus five minus minus three is also minus two.",
             "All equal again, so it's an AP with d equals minus two. The next two terms are minus seven and minus nine."),
            ("(iii)", ["−2", "2", "−2", "2"], ["4", "−4", "4"], False, "4 ≠ −4  →  NOT an AP",
             "Part three: minus two, two, minus two, two. Two minus minus two is four. But minus two minus two is minus four.",
             "Four and minus four are not equal. So this list is not an AP. One mismatch is enough."),
        ]
        prev = VGroup()
        for lab, vals, diffs, ok, res, s1, s2 in cases:
            ts, cm = seq_row(vals, color=SKY if ok else CORAL, y=0.6, w=1.25, h=0.95, size=40)
            lb = tx(lab, 32, MUTED, BOLD).next_to(ts, LEFT, buff=0.6)
            with self.say(s1):
                if len(prev):
                    self.play(FadeOut(prev), run_time=0.35)
                self.play(FadeIn(lb), LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in ts], lag_ratio=0.2), FadeIn(cm), run_time=0.9)
                arcs = VGroup()
                for k in range(3):
                    a = jump_arc(ts[k], ts[k + 1], diffs[k], AMBER if (ok or k == 0) else CORAL)
                    self.play(Create(a[0]), FadeIn(a[1]), run_time=0.6)
                    arcs.add(a)
                    self.wait(0.9)
            with self.say(s2):
                mark = tick_mark(GREEN, 0.5) if ok else cross_mark(CORAL, 0.4)
                rt = tx(res, 28, GREEN if ok else CORAL, BOLD)
                rg = VGroup(mark, rt).arrange(RIGHT, buff=0.35).move_to([0, -2.0, 0])
                self.sfx("correct" if ok else "wrong", -14)
                self.play(Create(mark), FadeIn(rt, shift=UP * 0.2), run_time=0.7)
            prev = VGroup(ts, cm, lb, arcs, rg)

        # (iv)
        vals = ["1", "1", "1", "2", "2", "2", "3", "3", "3"]
        ts, cm = seq_row(vals, color=CORAL, y=0.6, w=0.85, h=0.8, size=32, buff=0.45)
        lb = tx("(iv)", 30, MUTED, BOLD).next_to(ts, LEFT, buff=0.35)
        VGroup(ts, cm, lb).scale_to_fit_width(12.6).move_to([0, 0.6, 0])
        with self.say("And part four: one, one, one, two, two, two, three, three, three. One minus one is zero. One minus one, zero. But two minus one is one."):
            self.play(FadeOut(prev), run_time=0.35)
            self.play(FadeIn(lb), FadeIn(ts), FadeIn(cm), run_time=0.6)
            for k, d in enumerate(["0", "0", "1"]):
                a = jump_arc(ts[k], ts[k + 1], d, AMBER if k < 2 else CORAL, size=22)
                self.play(Create(a[0]), FadeIn(a[1]), run_time=0.5)
                self.wait(0.6)
        with self.say("Zero, zero, one. The differences are not all the same, so it is not an AP."):
            rg = VGroup(cross_mark(CORAL, 0.4), tx("0, 0, 1  →  NOT an AP", 28, CORAL, BOLD)).arrange(RIGHT, buff=0.35).move_to([0, -2.0, 0])
            self.sfx("wrong", -14)
            self.play(FadeIn(rg, shift=UP * 0.2), run_time=0.6)
        self.close_part()


# =================================================================== P7 board exam corner
def mcq_card(tag, question_lines, options, color=AMBER):
    t = chip(tag, color, 20)
    ql = VGroup(*[tx(l, 30, INK, SEMIBOLD) for l in question_lines]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    opts = VGroup()
    for L, o in zip("ABCD", options):
        b = RoundedRectangle(corner_radius=0.16, width=2.6, height=0.75, stroke_color=DIM, stroke_width=2,
                             fill_color=PANEL, fill_opacity=1)
        lt = tx(f"({L})", 22, MUTED, BOLD)
        ot = tx(o, 28, INK, BOLD)
        VGroup(lt, ot).arrange(RIGHT, buff=0.2).move_to(b)
        opts.add(VGroup(b, lt, ot))
    opts.arrange(RIGHT, buff=0.3)
    g = VGroup(t, ql, opts).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    g.move_to([0, 1.3, 0])
    return g


class P7(AceScene):
    part = (7, "Board exam corner")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Real SSLC board questions on this topic", 34, INK, BOLD).move_to([0, 2.4, 0])
        yrs = VGroup(*[chip(y, c, 22) for y, c in [("2015", TEAL), ("2020", SKY), ("2021", LAV), ("2022", AMBER), ("2024", CORAL), ("2025", GREEN), ("2026", TEAL)]]).arrange(RIGHT, buff=0.3).move_to([0, 1.2, 0])
        sub = VGroup(tx("1-mark question on spotting an AP, d, or the middle term", 28, INK, SEMIBOLD),
                     tx("appeared in 7 of 12 board papers checked (one per year, 2015–2026)", 24, MUTED)).arrange(DOWN, buff=0.15).move_to([0, 0.0, 0])
        with self.say("Now, real board exam questions. We checked twelve SSLC board papers, one from every year from twenty fifteen to twenty twenty-six. A one-mark question on spotting an AP, finding d, or finding the middle term appeared in seven of them. Let's solve the most common types."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(y, scale=0.6) for y in yrs], lag_ratio=0.25), run_time=1.2)
            self.play(FadeIn(sub), run_time=0.5)
        self.clear_content(0.5)

        # ---------- Q1: 2025 Exam-1 Q7
        g = mcq_card("SSLC 2025  ·  Exam-1  ·  Q7  ·  1 mark",
                     ["The common difference of the arithmetic progression", "−1, −3, −5, ...  is"],
                     ["−1", "2", "−2", "3"], LAV)
        with self.say("From the twenty twenty-five exam one paper, question seven. The common difference of the arithmetic progression minus one, minus three, minus five, is: A, minus one. B, two. C, minus two. D, three."):
            self.play(FadeIn(g[0]), FadeIn(g[1], shift=UP * 0.2), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.2) for o in g[2]], lag_ratio=0.2), run_time=1.2)
        self.pause_timer(4, pos=(5.8, -1.5, 0), label="Think")
        with self.say("Subtract the first term from the second. Minus three, minus minus one. That's minus three plus one, which is minus two."):
            st = VGroup(tx("d = a₂ − a₁", 32, MUTED, SEMIBOLD), tx("= (−3) − (−1)", 34, INK, SEMIBOLD),
                        tx("= −3 + 1", 34, INK, SEMIBOLD), tx("= −2", 38, AMBER, BOLD)).arrange(RIGHT, buff=0.3).move_to([0, -1.2, 0])
            for k in range(4):
                self.play(FadeIn(st[k], shift=UP * 0.2), run_time=0.5)
                self.wait(0.5)
        with self.say("So the answer is C, minus two. A common trap: choosing two. The terms are getting smaller, so d must be negative."):
            ok = g[2][2][0]
            self.sfx("correct", -12)
            self.play(ok.animate.set_stroke(GREEN, 4).set_fill(GREEN, 0.25), run_time=0.6)
            trap = self.note("Trap: (B) 2. Terms decreasing → d is negative.", CORAL, -2.35, 24)
            self.play(FadeIn(trap), g[2][1][0].animate.set_stroke(CORAL, 3), run_time=0.6)
        self.clear_content(0.5)

        # ---------- Q2: 2022 Q2
        g = mcq_card("SSLC 2022  ·  April  ·  Q2  ·  1 mark",
                     ["The common difference of the Arithmetic progression", "8, 5, 2, −1, ...  is"],
                     ["−3", "−2", "3", "8"], TEAL)
        with self.say("Twenty twenty-two, question two. The common difference of the AP eight, five, two, minus one, is: A, minus three. B, minus two. C, three. D, eight."):
            self.play(FadeIn(g[0]), FadeIn(g[1], shift=UP * 0.2), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.2) for o in g[2]], lag_ratio=0.2), run_time=1.2)
        self.pause_timer(4, pos=(5.8, -1.5, 0), label="Think")
        with self.say("Five minus eight is minus three. Check one more pair: two minus five is also minus three. The answer is A, minus three."):
            st = VGroup(tx("d = 5 − 8 = −3", 36, INK, SEMIBOLD), tx("check: 2 − 5 = −3 ✓", 30, MUTED, SEMIBOLD)).arrange(RIGHT, buff=0.7).move_to([0, -1.2, 0])
            self.play(FadeIn(st[0], shift=UP * 0.2), run_time=0.6)
            self.wait(0.8)
            self.play(FadeIn(st[1], shift=UP * 0.2), run_time=0.6)
            self.sfx("correct", -12)
            self.play(g[2][0][0].animate.set_stroke(GREEN, 4).set_fill(GREEN, 0.25), run_time=0.6)
        self.clear_content(0.5)

        # ---------- Q2b: 2021 Q7 identify AP
        g = mcq_card("SSLC 2021  ·  Q7  ·  1 mark",
                     ["Which of the following is an Arithmetic Progression?"],
                     ["1, −1, −2, ...", "1, 5, 9, ...", "2, −2, 2, ...", "1, 2, 4, 8, ..."], LAV)
        for o in g[2]:
            o[0].stretch_to_fit_width(3.0)
            VGroup(o[1], o[2]).move_to(o[0])
        g[2].arrange(RIGHT, buff=0.2)
        g.move_to([0, 1.3, 0])
        with self.say("Twenty twenty-one, question seven. Which of the following is an arithmetic progression? A: one, minus one, minus two. B: one, five, nine. C: two, minus two, two. D: one, two, four, eight."):
            self.play(FadeIn(g[0]), FadeIn(g[1], shift=UP * 0.2), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.2) for o in g[2]], lag_ratio=0.2), run_time=1.2)
        self.pause_timer(4, pos=(5.8, -1.5, 0), label="Think")
        with self.say("Use the three-step check on each option. A: the differences are minus two, then minus one. Not equal. C: minus four, then plus four. Not equal. D: one, two, four. Not equal."):
            ch_ = VGroup(tx("(A)  −2, −1   ✗", 28, CORAL, BOLD), tx("(C)  −4, +4   ✗", 28, CORAL, BOLD),
                         tx("(D)  1, 2, 4   ✗", 28, CORAL, BOLD)).arrange(RIGHT, buff=0.7).move_to([0, -0.8, 0])
            for c_ in ch_:
                self.play(FadeIn(c_, shift=UP * 0.2), run_time=0.5)
                self.wait(1.3)
        with self.say("B: five minus one is four, nine minus five is four. Equal! The answer is B: one, five, nine."):
            okb = tx("(B)  4, 4   ✓   →  AP with d = 4", 32, GREEN, BOLD).move_to([0, -1.7, 0])
            self.play(FadeIn(okb, shift=UP * 0.2), run_time=0.5)
            mark_option(self, g, 1)
        self.clear_content(0.5)

        # ---------- Q3: 2024 Q7 middle term
        g = mcq_card("SSLC 2024  ·  Exam-1  ·  Q7  ·  1 mark",
                     ["If 2, x, 26 are in Arithmetic progression,", "then the value of x is"],
                     ["12", "14", "28", "24"], SKY)
        with self.say("Twenty twenty-four, exam one, question seven. If two, x, twenty-six are in arithmetic progression, then the value of x is: A, twelve. B, fourteen. C, twenty-eight. D, twenty-four."):
            self.play(FadeIn(g[0]), FadeIn(g[1], shift=UP * 0.2), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.2) for o in g[2]], lag_ratio=0.2), run_time=1.2)
        self.pause_timer(4, pos=(5.8, -1.5, 0), label="Think")
        with self.say("Use what we learned today. In an AP, consecutive differences are equal. So x minus two equals twenty-six minus x."):
            st1 = tx("x − 2  =  26 − x", 38, INK, BOLD).move_to([-3.2, -1.1, 0])
            lab = tx("(equal differences)", 22, MUTED).next_to(st1, DOWN, buff=0.12)
            self.play(FadeIn(st1, shift=UP * 0.2), FadeIn(lab), run_time=0.7)
        with self.say("Add x to both sides, and add two: two x equals twenty-eight. So x equals fourteen. The answer is B."):
            st2 = VGroup(tx("2x = 28", 38, INK, BOLD), tx("x = 14", 42, AMBER, BOLD)).arrange(RIGHT, buff=0.8).move_to([2.6, -1.1, 0])
            self.play(FadeIn(st2[0], shift=UP * 0.2), run_time=0.6)
            self.wait(0.7)
            self.play(FadeIn(st2[1], shift=UP * 0.2), run_time=0.6)
            self.sfx("correct", -12)
            self.play(g[2][1][0].animate.set_stroke(GREEN, 4).set_fill(GREEN, 0.25), run_time=0.6)
        with self.say("Check: two, fourteen, twenty-six. The difference is twelve each time. It works! The twenty twenty-one paper asked the same type: four, x, ten. Try it: x is seven."):
            chk = self.note("Check:  2 → 14 → 26  (+12, +12) ✓      Similar: 2021 Q12  4, x, 10  →  x = 7", GREEN, -2.4, 24)
            self.play(FadeIn(chk), run_time=0.5)
        self.clear_content(0.5)

        # ---------- Q4: 2026 Q6
        g = mcq_card("SSLC 2026  ·  Q6  ·  1 mark   (same as 2020 Q2)",
                     ["In an arithmetic progression if  aₙ = 2n + 1,", "then the common difference is"],
                     ["1", "2", "3", "4"], AMBER)
        with self.say("And the latest paper, twenty twenty-six, question six. This exact question also came in twenty twenty! In an AP, if {a|ay} n equals two n plus one, then the common difference is: A, one. B, two. C, three. D, four."):
            self.play(FadeIn(g[0]), FadeIn(g[1], shift=UP * 0.2), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.2) for o in g[2]], lag_ratio=0.2), run_time=1.2)
        self.pause_timer(4, pos=(5.8, -1.5, 0), label="Think")
        with self.say("Don't panic at the formula. Just make the terms! Put n equals one: two times one plus one is three. Put n equals two: two times two plus one is five."):
            r = VGroup(tx("n = 1:  a₁ = 2(1) + 1 = 3", 32, INK, SEMIBOLD), tx("n = 2:  a₂ = 2(2) + 1 = 5", 32, INK, SEMIBOLD)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([-2.6, -1.25, 0])
            self.play(FadeIn(r[0], shift=UP * 0.2), run_time=0.6)
            self.wait(1.5)
            self.play(FadeIn(r[1], shift=UP * 0.2), run_time=0.6)
        with self.say("Now d equals five minus three, which is two. The answer is B. Notice: d is the number in front of n."):
            dd = tx("d = 5 − 3 = 2", 40, AMBER, BOLD).move_to([3.2, -1.25, 0])
            self.play(FadeIn(dd, shift=UP * 0.2), run_time=0.6)
            self.sfx("correct", -12)
            self.play(g[2][1][0].animate.set_stroke(GREEN, 4).set_fill(GREEN, 0.25), run_time=0.6)
            tip = self.note("Shortcut: if aₙ = pn + q, then d = p", TEAL, -2.45, 24)
            self.play(FadeIn(tip), run_time=0.5)
        self.close_part()


# =================================================================== P8 your turn + practice
class P8(AceScene):
    part = (8, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        badge = chip("CHALLENGE", AMBER, 28).move_to([0, 2.55, 0])
        ts, cm = seq_row([5, 10, 15, 20], color=LAV, y=1.0)
        q = VGroup(tx("1.  Is it an AP?", 30, INK, SEMIBOLD), tx("2.  If yes, what are a and d?", 30, INK, SEMIBOLD),
                   tx("3.  Write the next two terms.", 30, INK, SEMIBOLD)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([-1.2, -1.2, 0])
        with self.say("Your turn. Look at this list: five, ten, fifteen, twenty. Is it an AP? If yes, what are {a|ay} and d? And what are the next two terms? Pause the video and try it."):
            self.play(GrowFromCenter(badge), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in ts], lag_ratio=0.25), FadeIn(cm), run_time=1.2)
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.3) for x in q], lag_ratio=0.5), run_time=2.0)
        self.pause_timer(5)
        with self.say("Let's check. Ten minus five is five. Fifteen minus ten is five. Twenty minus fifteen is five. All equal!"):
            self.play(FadeOut(q), run_time=0.3)
            for k in range(3):
                a = jump_arc(ts[k], ts[k + 1], "5", AMBER)
                self.play(Create(a[0]), FadeIn(a[1]), run_time=0.5)
                self.wait(0.7)
        with self.say("So yes, it is an AP, with {a|ay} equals five, and d equals five. The next two terms are twenty-five and thirty."):
            res = VGroup(tick_mark(GREEN, 0.5), tx("AP  ·  a = 5,  d = 5  ·  next: 25, 30", 32, GREEN, BOLD)).arrange(RIGHT, buff=0.35).move_to([0, -1.8, 0])
            self.sfx("correct", -12)
            self.play(Create(res[0]), FadeIn(res[1], shift=UP * 0.2), run_time=0.8)
        self.clear_content(0.5)

        # Practice board
        hd = VGroup(chip("PRACTICE", GREEN, 26), tx("from Textbook Exercise 5.1", 24, MUTED)).arrange(RIGHT, buff=0.3).move_to([0, 2.6, 0])
        qs = [
            ("Ex 5.1 Q2(iii)", "Write the first four terms:  a = 4,  d = −3", "Keep adding −3 (subtract 3)."),
            ("Ex 5.1 Q3(i)", "Write a and d:  3, 1, −1, −3, ...", "d = 1 − 3. Watch the sign!"),
            ("Ex 5.1 Q3(iv)", "Write a and d:  0.6, 1.7, 2.8, 3.9, ...", "Subtract decimals carefully."),
            ("Ex 5.1 Q4(i)", "Is it an AP?  2, 4, 8, 16, ...", "Find all three differences."),
            ("Ex 5.1 Q4(iv)", "Is it an AP?  −10, −6, −2, 2, ...", "−6 − (−10) = ?"),
            ("Ex 5.1 Q1(i)", "Taxi fare: ₹15 for the first km, ₹8 for each extra km. AP?", "List the fares: 15, 23, ..."),
        ]
        rows = VGroup()
        for ref, qq, hint in qs:
            r = VGroup(chip(ref, PANEL2, 16, MUTED, h=0.42), tx(qq, 22, INK, MEDIUM)).arrange(RIGHT, buff=0.3)
            h = tx("Hint: " + hint, 18, AMBER, MEDIUM)
            rows.add(VGroup(r, h))
        for r in rows:
            r[1].next_to(r[0][1], DOWN, buff=0.06, aligned_edge=LEFT)
        rows.arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0, -0.15, 0])
        with self.say("Now some practice from your textbook, exercise five point one. Each question has a small hint. Pause the video, solve them in your notebook, and check your answers with your teacher or your textbook."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.35), run_time=4.5)
        self.wait(5)
        self.close_part()


# =================================================================== P9 recap
class P9(AceScene):
    part = (9, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Quick recap", 44, INK, BOLD).move_to([0, 2.7, 0])
        items = [("AP", "each term = previous term + the same fixed number", TEAL),
                 ("Term", "each number in the list;  aₙ = term in the nth position", SKY),
                 ("d", "d = a term − the term before it  (can be +, − or 0)", AMBER),
                 ("Form", "a,  a + d,  a + 2d,  a + 3d,  . . .", LAV),
                 ("Check", "all consecutive differences equal  →  AP", GREEN)]
        cards = VGroup()
        for name, desc, c in items:
            box = card(12.2, 0.85, c)
            ch = chip(name, c, 22, h=0.56)
            ch[0].stretch_to_fit_width(1.8)
            ch[1].move_to(ch[0])
            d = tx(desc, 25, INK)
            row = VGroup(ch, d).arrange(RIGHT, buff=0.4).move_to(box).align_to(box, LEFT).shift(RIGHT * 0.2)
            cards.add(VGroup(box, row))
        cards.arrange(DOWN, buff=0.18).move_to([0, -0.35, 0])
        lines = ["Let's recap what we learned.",
                 "An arithmetic progression is a list where each term is the previous term plus the same fixed number.",
                 "Each number is a term. {a|ay} sub n is the term in the n-th position.",
                 "The common difference, d, is any term minus the term before it. It can be positive, negative, or zero.",
                 "The general form is {a|ay}, {a|ay} plus d, {a|ay} plus two d, and so on.",
                 "And to check for an AP, make sure all the consecutive differences are equal."]
        with self.say(lines[0]):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
        for c, l in zip(cards, lines[1:]):
            with self.say(l):
                self.sfx("pop", -16)
                self.play(FadeIn(c, shift=RIGHT * 0.4), run_time=0.6)
        self.clear_content(0.6)
        nxt = chip("NEXT VIDEO", TEAL, 24)
        nt = tx("Ch 5 · Video 2:  The nth term of an AP", 46, INK, BOLD)
        q = tx("What is Reena's salary in her 25th year, without listing all 25?", 26, MUTED)
        g = VGroup(nxt, nt, q).arrange(DOWN, buff=0.3).move_to([0, 0.5, 0])
        with self.say("In the next video, we'll find any term of an AP directly. Like Reena's salary in her twenty-fifth year, without writing all twenty-five numbers. See you there, and keep practising!"):
            self.play(FadeIn(nxt, shift=UP * 0.2), FadeIn(nt, shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(q), run_time=0.6)
        logo = ace_logo(2.2).move_to([0, -1.7, 0])
        self.sfx("chime", -12)
        self.play(FadeIn(logo, scale=0.8), run_time=0.7)
        self.wait(1.2)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
