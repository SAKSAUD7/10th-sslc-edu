from ace_style import *


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def story(self, lines, badge, y=2.2, size=30, color=CORAL):
    qc = qcard(lines, badge, y=y, size=size, bcolor=color)
    if qc.width > 11.4:
        qc.scale_to_fit_width(11.4)
    qc.shift(UP * (y - qc[1].get_center()[1]))
    self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
    return qc


def col(lines, x, y, size=40, color=INK, buff=0.3):
    g = VGroup(*[mt(l, size=size, color=color) for l in lines]).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    g.align_to([x, 0, 0], LEFT).align_to([0, y, 0], UP)
    return g


def answer(s, y=-3.05, color=TEAL, size=28, extra=None):
    items = [chip(s, color, size)]
    if extra is not None:
        items = [extra, tick_mark(TEAL, 0.26)] + items
    return VGroup(*items).arrange(RIGHT, buff=0.35).move_to([0, y, 0])


def write_lines(self, g, rt=0.9):
    for m in g:
        self.play(Write(m), run_time=rt)


FX = 4.0
FY = -0.6


def info(rows, head=None, color=TEAL):
    """rows: list of (label, [tex cells])"""
    g = VGroup()
    if head:
        g.add(VGroup(Rectangle(width=0.05, height=0.05, stroke_opacity=0), *[tx(h, 22, MUTED, SEMIBOLD) for h in head]))
    for lab, cells in rows:
        g.add(VGroup(tx(lab, 24, INK, SEMIBOLD), *[mt(c, size=32, color=color) for c in cells]))
    ncol = len(g[0])
    widths = [max(r[i].width for r in g) for i in range(ncol)]
    for r in g:
        x = 0
        for i, m in enumerate(r):
            m.move_to([x + widths[i] / 2, 0, 0])
            x += widths[i] + 0.45
    g.arrange(DOWN, buff=0.28)
    for r in g:
        r[0].align_to(g, LEFT)
    return boxed(g, color, 0.25).move_to([FX, FY, 0])


def wp(self, lines, badge, fig, groups, ans, ans_mark, color=CORAL, qsize=28, ly=1.0, size=36, qy=2.3):
    story(self, lines, badge, y=qy, size=qsize, color=color)
    y = ly
    first = True
    for mark, ls, *rest in groups:
        if mark is not None:
            self.at(mark)
        if fig is not None and first:
            self.play(FadeIn(fig, shift=LEFT * 0.2), run_time=0.8)
        first = False
        if not ls:
            continue
        g = col(ls, -6.2, y, size=size)
        if rest:
            g.set_color(rest[0])
        write_lines(self, g, 0.85)
        y = g.get_bottom()[1] - 0.3
    if ans_mark is not None:
        self.at(ans_mark)
    a = answer(ans, y=-3.15)
    self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        cats = VGroup(*[chip(s, c, 30) for s, c in [("numbers", TEAL), ("ages", AMBER), ("speed", SKY), ("money", LAV)]]).arrange(RIGHT, buff=0.5).move_to([0, 2.3, 0])
        self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in cats], lag_ratio=0.25), run_time=1.2)
        self.at(1)
        k1 = mt(r"\text{time} = \frac{\text{distance}}{\text{speed}}", size=46, color=SKY).move_to([-3.3, 0.6, 0])
        k2 = mt(r"\text{share} = \frac{\text{total}}{\text{number}}", size=46, color=LAV).move_to([3.3, 0.6, 0])
        self.play(Write(k1), run_time=1.0)
        self.play(Write(k2), run_time=1.0)
        self.at(2)
        k3 = mt(r"\frac{12}{x} - \frac{12}{x + 2} = \frac{1}{2}", size=46, color=AMBER).move_to([0, -1.4, 0])
        lab = tx("bigger fraction − smaller fraction = the difference", 26, MUTED).next_to(k3, DOWN, buff=0.3)
        self.play(Write(k3), FadeIn(lab), run_time=1.2)
        self.at(3)
        self.clear_stage(0.6)
        t = tx("Quadratic Equations", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Word Problems: Numbers, Ages, Speed, Money", 40, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 4  ·  Video 6", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        fig = info([("1st", ["x"]), ("2nd", ["x + 2"])], color=TEAL)
        wp(self, [r"The sum of the squares of two consecutive even positive integers is 164. Find the integers."],
           "SSLC 2025 · Q32 OR · 3 marks", fig,
           [(1, [r"x^2 + (x + 2)^2 = 164"]),
            (2, [r"2x^2 + 4x + 4 = 164", r"x^2 + 2x - 80 = 0", r"(x + 10)(x - 8) = 0 \;\Rightarrow\; x = 8"])],
           "8 and 10   (64 + 100 = 164)", 3)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        fig = info([("son", ["x", "x + 8"]), ("mother", ["2x^2", "2x^2 + 8"])], head=["now", "after 8 yrs"], color=AMBER)
        wp(self, [r"Age of mother is twice the square of age of her son. After 8 years mother's age becomes",
                  r"4 years more than the thrice of age of her son. Find their present ages."],
           "SSLC 2024 · Q30 · 3 marks", fig,
           [(1, [r"\text{son} = x,\; \text{mother} = 2x^2"]),
            (2, [r"2x^2 + 8 = 3(x + 8) + 4", r"2x^2 - 3x - 20 = 0"]),
            (3, [r"2x^2 - 8x + 5x - 20 = 0", r"(2x + 5)(x - 4) = 0"]),
            (4, [r"x = 4 \;(\text{not } -\tfrac{5}{2})"], TEAL)],
           "son 4 years,  mother 32 years", None, size=34)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        fig = info([("A", ["19", "19 + x"]), ("B", ["15", "15 + x"])], head=["now", "after x yrs"], color=AMBER)
        wp(self, [r"The ages of two students A and B are 19 years and 15 years respectively. Find how many",
                  r"years it will take so that the product of their ages becomes equal to 480."],
           "Model Paper 2 · Q28 · 3 marks", fig,
           [(1, [r"(19 + x)(15 + x) = 480", r"x^2 + 34x - 195 = 0"]),
            (2, [r"(x + 39)(x - 5) = 0 \;\Rightarrow\; x = 5"], TEAL)],
           "after 5 years   (24 × 20 = 480)", None, color=LAV)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        fig = info([("A", ["x", r"\tfrac{12}{x}"]), ("B", ["x + 2", r"\tfrac{12}{x + 2}"])], head=["speed", "time"], color=SKY)
        wp(self, [r"Two persons A and B ride bicycle for a distance of 12 km to reach their office. As the speed of B",
                  r"is 2 km/h more than that of A, B takes 30 minutes less than A. Find the time taken by A and B."],
           "SSLC 2020 · Q26 · 3 marks", fig,
           [(1, []),
            (2, [r"\frac{12}{x} - \frac{12}{x + 2} = \frac{1}{2}"]),
            (3, [r"\frac{24}{x(x + 2)} = \frac{1}{2} \;\Rightarrow\; x^2 + 2x - 48 = 0"]),
            (4, [r"(x + 8)(x - 6) = 0 \;\Rightarrow\; x = 6"], TEAL)],
           "A: 2 hours,   B: 1½ hours", None, size=36)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        fig = info([("before", ["x", r"\tfrac{132}{x}"]), ("flyover", ["x + 11", r"\tfrac{132}{x + 11}"])], head=["speed", "time"], color=SKY)
        wp(self, [r"The distance between cities A and B is 132 km. Because of flyovers, the average speed of a car",
                  r"increases by 11 km/h and it takes 1 hour less than earlier. Find the current average speed."],
           "SSLC 2023 · Q32 · 3 marks", fig,
           [(1, [r"\frac{132}{x} - \frac{132}{x + 11} = 1"]),
            (2, [r"x^2 + 11x - 1452 = 0", r"(x + 44)(x - 33) = 0 \;\Rightarrow\; x = 33"])],
           "current speed = 33 + 11 = 44 km/h", 3)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        story(self, [r"A function costing Rs 1,000 was to be shared equally by the pupils. Since 10 of them failed to join,",
                     r"each had to pay Rs 5 more. Find the number of pupils in the class."], "SSLC 2016 · Q35 · 3 marks", y=2.3, size=28)
        self.at(1)
        g = col([r"\frac{1000}{x - 10} - \frac{1000}{x} = 5"], -6.2, 1.0, size=38)
        write_lines(self, g)
        self.at(2)
        g2 = col([r"x^2 - 10x - 2000 = 0 \;\Rightarrow\; (x - 50)(x + 40) = 0 \;\Rightarrow\; x = 50"], -6.2, -0.1, size=36, color=TEAL)
        write_lines(self, g2)
        a1 = chip("50 pupils", TEAL, 26).next_to(g2, DOWN, buff=0.25).align_to(g2, LEFT)
        self.play(FadeIn(a1), run_time=0.4)
        self.at(3)
        b = VGroup(exam_badge("Model Paper 4 · Q30", color=LAV), tx("₹60 for x pens; 5 more pens → ₹1 less each", 26, MUTED)).arrange(RIGHT, buff=0.35).move_to([0, -1.75, 0])
        self.play(FadeIn(b), run_time=0.6)
        e = mt(r"\frac{60}{x} - \frac{60}{x + 5} = 1 \;\Rightarrow\; x^2 + 5x - 300 = 0 \;\Rightarrow\; x = 15", size=36).move_to([0, -2.55, 0])
        self.play(Write(e), run_time=1.2)
        a = chip("15 pens at ₹4 each", TEAL, 26).move_to([0, -3.3, 0])
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        story(self, [r"A dealer sells an article for Rs 16 and loses as much per cent as the cost price of the article.",
                     r"Find the cost price of the article."], "SSLC 2018 · Q33 OR · 3 marks", y=2.3, size=28)
        self.at(1)
        g = col([r"\text{CP} = x,\quad \text{loss} = \frac{x}{100} \times x = \frac{x^2}{100}", r"x - \frac{x^2}{100} = 16"], -6.2, 1.1, size=36)
        write_lines(self, g)
        self.at(2)
        g2 = col([r"x^2 - 100x + 1600 = 0 \;\Rightarrow\; (x - 20)(x - 80) = 0"], -6.2, g.get_bottom()[1] - 0.3, size=36, color=TEAL)
        write_lines(self, g2)
        self.at(3)
        a1 = chip("cost price ₹20 or ₹80 (both work)", TEAL, 26).next_to(g2, DOWN, buff=0.25).align_to(g2, LEFT)
        self.play(FadeIn(a1), run_time=0.5)
        gb = VGroup(exam_badge("Model Paper 2 · Q28 OR", color=LAV),
                    mt(r"x + \frac{x^2}{100} = 24 \Rightarrow x^2 + 100x - 2400 = 0 \Rightarrow x = 20", size=34)).arrange(RIGHT, buff=0.35)
        if gb.width > 13.2:
            gb.scale_to_fit_width(13.2)
        gb.move_to([0, -3.05, 0])
        self.play(FadeIn(gb, shift=UP * 0.2), run_time=0.9)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [("Two consecutive odd positive integers: sum of squares 290", "x and x + 2", "Question Bank Q62"),
                 ("Father 30 years older than son; in 5 years product of ages 400", "(x + 5)(x + 35) = 400", "Question Bank Q69"),
                 ("Train: 480 km; 10 km/h faster → 4 hours less. Speed?", "480/x − 480/(x + 10) = 4", "Question Bank Q74"),
                 ("Picnic food ₹900; 10 didn't come, each paid ₹15 more. How many went?", "900/(x − 10) − 900/x = 15", "Question Bank Q72"),
                 ("Pottery: cost of each = 2 × number + 3; total ₹90", "x(2x + 3) = 90", "Ex 4.2 Q6")]
        ys = [1.6, 0.6, -0.4, -1.4, -2.4]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            top = VGroup(chip(str(k + 1), TEAL, 22), tx(q, 26, INK)).arrange(RIGHT, buff=0.35)
            bot = VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER), tx(src, 18, LAV)).arrange(RIGHT, buff=0.3)
            bot.next_to(top[1], DOWN, buff=0.1, aligned_edge=LEFT)
            row = VGroup(top, bot)
            if row.width > 12.6:
                row.scale_to_fit_width(12.6)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=0.9)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Consecutive: $x, x + 1$; \; consecutive even/odd: $x, x + 2$", TEAL),
               (r"Speed and sharing: subtract the two fractions $=$ the difference", AMBER),
               (r"Reject negatives; answer exactly what is asked", LAV)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 36)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, 0.6, 0])
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        done = chip("Chapter 4 complete", TEAL, 26)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Chapter 6: Triangles", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        g = VGroup(done, boxed(nx, LAV, 0.35)).arrange(RIGHT, buff=0.6).move_to([0, -2.1, 0])
        self.play(FadeIn(g, shift=UP * 0.3), run_time=0.8)
        self.wait(1.0)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
