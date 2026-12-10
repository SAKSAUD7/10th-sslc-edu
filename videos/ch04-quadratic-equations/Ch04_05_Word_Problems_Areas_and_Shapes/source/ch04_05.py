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


FX = 4.3
FY = -0.7


def rect_fig(wl, hl, w=2.8, h=1.6, diag=None):
    r = Rectangle(width=w, height=h, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.1).move_to([FX, FY, 0])
    a = mt(wl, size=30, color=SKY).next_to(r, DOWN, buff=0.15)
    b = mt(hl, size=30, color=AMBER).next_to(r, LEFT, buff=0.15)
    g = VGroup(r, a, b)
    if diag:
        d = Line(r.get_corner(DL), r.get_corner(UR), stroke_color=CORAL, stroke_width=4)
        dl = mt(diag, size=28, color=CORAL).move_to(d.get_center() + np.array([-0.35, 0.3, 0]))
        g.add(d, dl)
    return g


def tri_fig(bl, al, hl=None, w=3.0, h=2.2):
    p0 = np.array([FX - w / 2, FY - h / 2, 0])
    t = Polygon(p0, p0 + RIGHT * w, p0 + UP * h, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.1)
    ra = Square(0.22, stroke_color=TEAL, stroke_width=2).move_to(p0 + np.array([0.11, 0.11, 0]))
    b = mt(bl, size=30, color=SKY).next_to(Line(p0, p0 + RIGHT * w), DOWN, buff=0.15)
    a = mt(al, size=30, color=AMBER).next_to(Line(p0, p0 + UP * h), LEFT, buff=0.15)
    g = VGroup(t, ra, b, a)
    if hl:
        c = mt(hl, size=30, color=CORAL).move_to(p0 + np.array([w / 2 + 0.45, h / 2 + 0.3, 0]))
        g.add(c)
    return g


def wp(self, lines, badge, fig, groups, ans, ans_mark, color=CORAL, qsize=28, ly=1.0, size=36, qy=2.3):
    story(self, lines, badge, y=qy, size=qsize, color=color)
    y = ly
    for mark, ls, *rest in groups:
        if mark is not None:
            self.at(mark)
        if fig is not None and mark == groups[0][0]:
            self.play(Create(fig[0]), *[FadeIn(m) for m in fig[1:]], run_time=0.9)
        g = col(ls, -6.2, y, size=size)
        if rest:
            g.set_color(rest[0])
        write_lines(self, g, 0.85)
        y = g.get_bottom()[1] - 0.3
    if ans_mark is not None:
        self.at(ans_mark)
    a = answer(ans, y=-3.15)
    self.play(FadeIn(a, shift=UP * 0.2), run_time=0.6)


# ------------------------------------------------------------------ S1 intro
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        big = VGroup(tx("10 of 12", 90, TEAL, BOLD), tx("board papers had a quadratic word problem", 34, INK)).arrange(DOWN, buff=0.2).move_to([0, 2.0, 0])
        self.play(FadeIn(big[0], scale=0.8), run_time=0.8)
        self.play(FadeIn(big[1]), run_time=0.6)
        icons = VGroup(Rectangle(width=1.6, height=1.0, stroke_color=TEAL, stroke_width=4),
                       Polygon([0, 0, 0], [1.6, 0, 0], [0, 1.1, 0], stroke_color=AMBER, stroke_width=4),
                       Square(1.0, stroke_color=LAV, stroke_width=4)).arrange(RIGHT, buff=1.0).move_to([0, 0.3, 0])
        self.play(LaggedStart(*[Create(i) for i in icons], lag_ratio=0.3), run_time=1.2)
        self.at(1)
        steps = VGroup(*[VGroup(chip(str(i + 1), TEAL, 22), tx(s, 28, INK)).arrange(RIGHT, buff=0.25)
                         for i, s in enumerate(["draw it, side = x", "area / Pythagoras → equation", "solve, reject negatives, answer with units"])])
        steps.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, -1.9, 0])
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in steps], lag_ratio=0.5), run_time=2.0)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Quadratic Equations", 72, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Word Problems: Areas and Shapes", 50, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 4  ·  Video 5", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        wp(self, [r"The length of a rectangular field is 3 times its breadth. If the area of the field is 147 sq.m,",
                  r"find its length and breadth."], "SSLC 2019 · Q26 · 2 marks",
           rect_fig("3x", "x"),
           [(1, [r"\text{breadth} = x,\; \text{length} = 3x", r"3x \times x = 147"]),
            (2, [r"x^2 = 49 \;\Rightarrow\; x = 7 \;(\text{not } -7)"], TEAL)],
           "breadth 7 m,  length 21 m", 3)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        wp(self, [r"The length of a rectangular playground is 2 m longer than its breadth. If the area of the",
                  r"playground is 195 sq.m, find the length and breadth of the field."], "SSLC 2015 · Q22 · 2 marks",
           rect_fig("x + 2", "x"),
           [(1, [r"x(x + 2) = 195", r"x^2 + 2x - 195 = 0"]),
            (2, [r"(x + 15)(x - 13) = 0", r"x = 13"], TEAL)],
           "breadth 13 m,  length 15 m", 3)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        wp(self, [r"The difference between the altitude and base of a right angled triangle is 5 cm. If the area",
                  r"of the triangle is 150 cm$^2$, then find the base and altitude of the triangle."], "SSLC 2025 · Q32 · 3 marks",
           tri_fig("x", "x + 5"),
           [(1, [r"\tfrac{1}{2}\, x (x + 5) = 150"]),
            (2, [r"x^2 + 5x - 300 = 0"]),
            (3, [r"(x + 20)(x - 15) = 0 \;\Rightarrow\; x = 15"], TEAL)],
           "base 15 cm,  altitude 20 cm", 4)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        wp(self, [r"In a right angled triangle, the length of the hypotenuse is 13 cm. Among the remaining two",
                  r"sides, the length of one side is 7 cm more than the other side. Find the sides of the triangle."],
           "SSLC 2022 · Q26 OR  =  Textbook Ex 4.2 Q5",
           tri_fig("x + 7", "x", "13"),
           [(1, [r"x^2 + (x + 7)^2 = 13^2"]),
            (2, [r"2x^2 + 14x + 49 = 169", r"x^2 + 7x - 60 = 0", r"(x + 12)(x - 5) = 0 \;\Rightarrow\; x = 5"])],
           "sides 5 cm and 12 cm", 3)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        wp(self, [r"The diagonal of a rectangular field is 60 m more than its shorter side. If the longer side",
                  r"is 30 m more than the shorter side, then find the sides of the field."], "SSLC 2022 · Q26 · 3 marks",
           rect_fig("x + 30", "x", diag="x + 60"),
           [(1, [r"x^2 + (x + 30)^2 = (x + 60)^2"]),
            (2, [r"2x^2 + 60x + 900 = x^2 + 120x + 3600"]),
            (3, [r"x^2 - 60x - 2700 = 0", r"(x - 90)(x + 30) = 0 \;\Rightarrow\; x = 90"], TEAL)],
           "sides 90 m and 120 m  (diagonal 150 m)", 4, size=34)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        s1 = Square(1.5, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.1)
        s2 = Square(2.25, stroke_color=LAV, stroke_width=4, fill_color=LAV, fill_opacity=0.1)
        sq = VGroup(s1, s2).arrange(RIGHT, buff=0.4, aligned_edge=DOWN).move_to([FX, FY, 0])
        l1 = mt("x", size=30, color=TEAL).next_to(s1, DOWN, buff=0.12)
        l2 = mt("x + 3", size=30, color=LAV).next_to(s2, DOWN, buff=0.12)
        n1 = tx("ABCD", 20, TEAL).move_to(s1)
        n2 = tx("PQRS", 20, LAV).move_to(s2)
        fig = VGroup(sq, l1, l2, n1, n2)
        wp(self, [r"The perimeter of square ABCD is 12 m less than the perimeter of the square PQRS. The sum",
                  r"of the areas of these two squares is 117 m$^2$. Find the ratio of the area of ABCD to the area of PQRS."],
           "SSLC 2026 · Q31 · 3 marks", fig,
           [(1, [r"4 \text{ sides: each side } 12 \div 4 = 3 \text{ less}"]),
            (2, [r"x^2 + (x + 3)^2 = 117", r"x^2 + 3x - 54 = 0"]),
            (3, [r"(x + 9)(x - 6) = 0 \;\Rightarrow\; x = 6,\; x + 3 = 9"], TEAL),
            (4, [r"36 : 81 = 4 : 9"], AMBER)],
           "ratio of areas  4 : 9", None, size=34)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        r = Rectangle(width=3.0, height=1.6).move_to([FX, FY, 0])
        wall = Line(r.get_corner(UL) + LEFT * 0.3, r.get_corner(UR) + RIGHT * 0.3, stroke_color=MUTED, stroke_width=12)
        fence = VGroup(DashedLine(r.get_corner(UL), r.get_corner(DL), color=AMBER), DashedLine(r.get_corner(DL), r.get_corner(DR), color=AMBER),
                       DashedLine(r.get_corner(DR), r.get_corner(UR), color=AMBER))
        wl = tx("house wall", 20, MUTED).next_to(wall, UP, buff=0.1)
        bl = mt("b", size=30, color=AMBER).next_to(r, LEFT, buff=0.15)
        ll = mt("30 - 2b", size=30, color=SKY).next_to(r, DOWN, buff=0.15)
        fig = VGroup(wall, fence, wl, bl, ll)
        wp(self, [r"A farmer wishes to grow a 100 m$^2$ rectangular vegetable garden. Since he has only 30 m barbed wire,",
                  r"he fences the sides of the garden letting his house compound wall act as the fourth side fence."],
           "Model Paper 3 · Q31 · 3 marks", fig,
           [(1, [r"b(30 - 2b) = 100"]),
            (2, [r"b^2 - 15b + 50 = 0", r"(b - 5)(b - 10) = 0"]),
            (3, [r"b = 5,\; l = 20 \quad\text{or}\quad b = 10,\; l = 10"], TEAL)],
           "20 m × 5 m  or  10 m × 10 m  (both work)", None, color=LAV)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [("Mango grove: length = 2 × breadth, area 800 m². Possible?", "2x² = 800", "Ex 4.3 Q3"),
                 ("Two squares: areas add to 640 m², perimeters differ by 64 m", "sides differ by 16", "Question Bank Q61"),
                 ("Triangle: base = 2 × height + 4, area 48 cm²", "½ h(2h + 4) = 48", "Question Bank Q71"),
                 ("Rectangle: area 60 m², perimeter 32 m", "l + b = 16", "Question Bank Q73"),
                 ("Plot: area 528 m², length = 2 × breadth + 1", "2x² + x − 528 = 0", "Ex 4.1 Q2 (i)")]
        ys = [1.6, 0.6, -0.4, -1.4, -2.4]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            top = VGroup(chip(str(k + 1), TEAL, 22), tx(q, 26, INK)).arrange(RIGHT, buff=0.35)
            bot = VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER), tx(src, 18, LAV)).arrange(RIGHT, buff=0.3)
            bot.next_to(top[1], DOWN, buff=0.1, aligned_edge=LEFT)
            row = VGroup(top, bot).move_to([0, y, 0]).to_edge(LEFT, buff=0.9)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Draw the figure; shorter side $= x$", TEAL),
               (r"Area, or Pythagoras for right triangles and diagonals", AMBER),
               (r"Reject negative lengths; if both roots are positive, check both", LAV)]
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
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Word Problems: Numbers, Ages, Speed, Money", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.wait(1.0)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
