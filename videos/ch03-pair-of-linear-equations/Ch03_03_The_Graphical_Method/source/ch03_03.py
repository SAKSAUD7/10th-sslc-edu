from ace_style import *

GRID_C = "#2A3563"


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def plane(xr, yr, w, h, fs=18):
    ax = NumberPlane(x_range=xr, y_range=yr, x_length=w, y_length=h,
                     background_line_style={"stroke_color": GRID_C, "stroke_width": 1.2, "stroke_opacity": 0.9},
                     axis_config={"stroke_color": MUTED, "stroke_width": 2.5})
    xs = [v for v in range(int(xr[0]), int(xr[1]) + 1) if v != 0]
    ys = [v for v in range(int(yr[0]), int(yr[1]) + 1) if v != 0]
    ax.x_axis.add_numbers(xs, font_size=fs)
    ax.y_axis.add_numbers(ys, font_size=fs)
    ax.x_axis.numbers.set_color(MUTED)
    ax.y_axis.numbers.set_color(MUTED)
    o = mt("0", size=fs + 4, color=MUTED).next_to(ax.c2p(0, 0), DL, buff=0.05)
    ax.add(o)
    return ax


def table(eq, pts, color, size=32):
    """two-row x / y table with an equation heading"""
    head = mt(eq, size=size + 4, color=color)
    cells = VGroup()
    rows = [("x", [p[0] for p in pts]), ("y", [p[1] for p in pts])]
    grid = VGroup()
    for r, (lab, vals) in enumerate(rows):
        row = VGroup(mt(lab, size=size, color=MUTED), *[mt(str(v), size=size) for v in vals])
        for k, m in enumerate(row):
            m.move_to([k * 1.0, -r * 0.62, 0])
        grid.add(row)
    lines = VGroup(Line([-0.5, -0.31, 0], [len(pts) + 0.5, -0.31, 0], stroke_color=GRID_C, stroke_width=2),
                   Line([0.5, 0.31, 0], [0.5, -0.93, 0], stroke_color=GRID_C, stroke_width=2))
    body = VGroup(grid, lines)
    g = VGroup(head, body).arrange(DOWN, buff=0.22)
    bg = card(g.width + 0.45, g.height + 0.35, color, PANEL, r=0.16, sw=2).move_to(g)
    return VGroup(bg, g), grid


def eqline(ax, f, xr, color):
    return ax.plot(f, x_range=xr, color=color, stroke_width=5)


def solve_graph(scene, ax, e1, e2, sol, marks=None, show_pts=True, lab_pos=(UR, UR)):
    """e = (f, xrange, points, color, label). draws points, lines, meeting point."""
    out = VGroup()
    for k, (f, xr, pts, col, lab) in enumerate((e1, e2)):
        if marks and marks[k] is not None:
            scene.at(marks[k])
        ds = VGroup(*[Dot(ax.c2p(*p), radius=0.09, color=col) for p in pts])
        if show_pts:
            scene.play(LaggedStart(*[GrowFromCenter(d) for d in ds], lag_ratio=0.3), run_time=0.6)
        ln = eqline(ax, f, xr, col)
        scene.play(Create(ln), run_time=0.9)
        tag = mt(lab, size=26, color=col).next_to(ax.c2p(xr[1], f(xr[1])), lab_pos[k], buff=0.08)
        scene.play(FadeIn(tag), run_time=0.3)
        out.add(ds, ln, tag)
    if marks and marks[2] is not None:
        scene.at(marks[2])
    d = Dot(ax.c2p(*sol), radius=0.13, color=TEAL)
    ring = Circle(radius=0.24, stroke_color=TEAL, stroke_width=4).move_to(d)
    scene.play(GrowFromCenter(d), Create(ring), Flash(d, color=TEAL), run_time=0.7)
    lab = chip(f"({sol[0]}, {sol[1]})", TEAL, 24).next_to(d, UR, buff=0.12)
    scene.play(FadeIn(lab), run_time=0.3)
    out.add(d, ring, lab)
    return out


# ------------------------------------------------------------------ S1 hook
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        blocks = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.9, height=0.6, fill_color=PANEL2, fill_opacity=1, stroke_width=0)
                          .move_to([x, y, 0]) for x in np.arange(-6, 6.1, 1.3) for y in np.arange(-3, 3.1, 0.95)])
        blocks.set_opacity(0.6)
        self.play(FadeIn(blocks), run_time=0.6)
        r1 = Line([-6.5, -2.8, 0], [6.5, 2.4, 0], stroke_color=AMBER, stroke_width=14)
        r2 = Line([-6.0, 2.6, 0], [6.0, -2.9, 0], stroke_color=SKY, stroke_width=14)
        self.play(Create(r1), run_time=0.9)
        self.play(Create(r2), run_time=0.9)
        p = line_intersection([r1.get_start(), r1.get_end()], [r2.get_start(), r2.get_end()])
        pin = VGroup(Circle(radius=0.32, fill_color=CORAL, fill_opacity=1, stroke_width=0), Dot(radius=0.1, color=INK)).move_to(p + UP * 0.05)
        self.play(GrowFromCenter(pin), Flash(pin, color=CORAL), run_time=0.7)
        self.at(1)
        jl = chip("junction = solution", TEAL, 28).next_to(pin, UP, buff=0.4)
        self.play(FadeIn(jl, shift=DOWN * 0.2), run_time=0.6)
        self.at(2)
        m = chip("4 marks  ·  7 of the last 8 papers", CORAL, 26).to_edge(DOWN, buff=0.6)
        self.play(GrowFromCenter(m), run_time=0.6)
        self.at(3)
        self.clear_stage(0.6)
        t = tx("Pair of Linear Equations", 68, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("The Graphical Method", 48, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 3  ·  Video 3", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 4 steps + marking
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("Four steps", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        steps = [("Table for equation 1", "put x = 0, then y = 0", "1 mark"),
                 ("Table for equation 2", "same way", "1 mark"),
                 ("Plot the points, draw both lines", "use a ruler, extend them", "1 mark"),
                 ("Read the meeting point", "x = …,  y = …", "1 mark")]
        rows = VGroup()
        for k, (a, b, m) in enumerate(steps):
            rows.add(VGroup(chip(str(k + 1), TEAL, 26), tx(a, 30, INK, SEMIBOLD), tx(b, 22, MUTED), chip(m, AMBER, 20)).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.42, aligned_edge=LEFT).move_to([-0.3, 0.1, 0])
        for k in range(4):
            self.at(k + 1)
            self.play(FadeIn(rows[k][:3], shift=RIGHT * 0.2), run_time=0.6)
        self.at(5)
        self.play(LaggedStart(*[GrowFromCenter(r[3]) for r in rows], lag_ratio=0.25), run_time=1.2)
        src = tx("value points from the Model Paper 1 answer key, Q35:  tables 1 + 1, lines 1, solution 1", 20, MUTED).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(src), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S3 2026 Q34 tables
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Find the solution of the given pair of linear equations by graphical method:",
                    r"$x + 2y = 6$ \qquad $x + y = 5$"], "SSLC 2026  ·  Q34  ·  4 marks", y=2.05, size=32)
        also = chip("also SSLC 2022 · Q34", CORAL, 20).next_to(qc, DOWN, buff=0.15).align_to(qc, RIGHT)
        self.play(FadeIn(qc, shift=UP * 0.2), FadeIn(also), run_time=0.9)
        self.at(1)
        t1, g1 = table(r"x + 2y = 6", [(0, 3), (6, 0)], AMBER)
        t1.move_to([-3.2, -1.0, 0])
        w1 = mt(r"x = 0:\; 2y = 6 \Rightarrow y = 3", size=30, color=MUTED).next_to(t1, DOWN, buff=0.2)
        self.play(FadeIn(t1[0]), FadeIn(t1[1][0]), FadeIn(t1[1][1][1]), FadeIn(g1[0][0]), FadeIn(g1[1][0]), run_time=0.6)
        self.play(FadeIn(w1), FadeIn(g1[0][1]), FadeIn(g1[1][1]), run_time=0.8)
        self.play(FadeIn(g1[0][2]), FadeIn(g1[1][2]), run_time=0.6)
        self.at(2)
        t2, g2 = table(r"x + y = 5", [(0, 5), (5, 0)], SKY)
        t2.move_to([3.2, -1.0, 0])
        self.play(FadeIn(t2[0]), FadeIn(t2[1][0]), FadeIn(t2[1][1][1]), FadeIn(g2[0][0]), FadeIn(g2[1][0]), run_time=0.6)
        self.play(FadeIn(g2[0][1]), FadeIn(g2[1][1]), run_time=0.6)
        self.play(FadeIn(g2[0][2]), FadeIn(g2[1][2]), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S4 2026 Q34 plot
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        ax = plane([-1, 7, 1], [-1, 6, 1], 6.4, 5.6).move_to([-2.4, -0.3, 0])
        self.play(Create(ax), run_time=0.7)
        t1, _ = table(r"x + 2y = 6", [(0, 3), (6, 0)], AMBER, size=26)
        t2, _ = table(r"x + y = 5", [(0, 5), (5, 0)], SKY, size=26)
        VGroup(t1, t2).arrange(DOWN, buff=0.25).move_to([4.6, 0.85, 0])
        self.add(t1, t2)
        e1 = (lambda x: (6 - x) / 2, [-0.6, 6.8], [(0, 3), (6, 0)], AMBER, r"x + 2y = 6")
        e2 = (lambda x: 5 - x, [-0.5, 6.0], [(0, 5), (5, 0)], SKY, r"x + y = 5")
        solve_graph(self, ax, e1, e2, (4, 1), marks=[0, 1, 2], lab_pos=(DOWN, RIGHT))
        self.at(3)
        a = chip("x = 4,  y = 1", TEAL, 32).move_to([4.6, -1.3, 0])
        self.play(GrowFromCenter(a), run_time=0.5)
        self.at(4)
        ck = VGroup(mt(r"4 + 2(1) = 6", size=34), tick_mark(TEAL, 0.25), mt(r"4 + 1 = 5", size=34), tick_mark(TEAL, 0.25)).arrange(RIGHT, buff=0.2)
        ck.next_to(a, DOWN, buff=0.35)
        if ck.get_right()[0] > 6.9:
            ck.shift(LEFT * (ck.get_right()[0] - 6.8))
        self.play(FadeIn(ck, shift=UP * 0.2), run_time=0.7)
        self.finish()


def quick(scene, badge, eqtex, t1spec, t2spec, e1, e2, sol, xr, yr, marks, bcolor=CORAL, extra=None, lab_pos=(DOWN, RIGHT)):
    hdr = VGroup(exam_badge(badge, color=bcolor), mt(eqtex, size=40)).arrange(RIGHT, buff=0.45).to_edge(UP, buff=0.95)
    scene.play(FadeIn(hdr, shift=UP * 0.2), run_time=0.7)
    ax = plane(xr, yr, 6.2, 5.2).move_to([-2.6, -0.55, 0])
    scene.play(Create(ax), run_time=0.6)
    scene.at(marks[0])
    t1, _ = table(*t1spec, size=26)
    t2, _ = table(*t2spec, size=26)
    VGroup(t1, t2).arrange(DOWN, buff=0.25).move_to([4.5, 0.05, 0])
    scene.play(FadeIn(t1, shift=LEFT * 0.2), run_time=0.5)
    scene.play(FadeIn(t2, shift=LEFT * 0.2), run_time=0.5)
    solve_graph(scene, ax, e1, e2, sol, marks=[None, None, marks[1]], lab_pos=lab_pos)
    a = chip(f"x = {sol[0]},  y = {sol[1]}", TEAL, 30).move_to([4.5, -2.3, 0])
    scene.play(GrowFromCenter(a), run_time=0.5)
    return VGroup(hdr, ax, t1, t2, a)


# ------------------------------------------------------------------ S5 2024 Q34
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        quick(self, "SSLC 2024 · Q34 · 4 marks", r"2x + y = 8,\quad x + y = 5",
              (r"2x + y = 8", [(0, 8), (4, 0)], AMBER), (r"x + y = 5", [(0, 5), (5, 0)], SKY),
              (lambda x: 8 - 2 * x, [-0.3, 4.4], [(0, 8), (4, 0)], AMBER, r"2x + y = 8"),
              (lambda x: 5 - x, [-0.5, 6.0], [(0, 5), (5, 0)], SKY, r"x + y = 5"),
              (3, 2), [-1, 7, 1], [-1, 9, 1], [1, 2])
        self.finish()


# ------------------------------------------------------------------ S6 2023 Q35 / MQP1 Q35
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        g = quick(self, "SSLC 2023 · Q35 · 4 marks", r"2x + y = 8,\quad x - y = 1",
                  (r"2x + y = 8", [(0, 8), (4, 0)], AMBER), (r"x - y = 1", [(0, -1), (1, 0)], SKY),
                  (lambda x: 8 - 2 * x, [-0.3, 4.4], [(0, 8), (4, 0)], AMBER, r"2x + y = 8"),
                  (lambda x: x - 1, [-0.5, 5.5], [(0, -1), (1, 0)], SKY, r"x - y = 1"),
                  (3, 2), [-1, 6, 1], [-2, 9, 1], [1, 2], lab_pos=(DOWN, UP))
        mq = chip("= Model Paper 1 · Q35", LAV, 20).next_to(g[0], DOWN, buff=0.12)
        self.play(FadeIn(mq), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S7 2025 Q34 + list
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        g = quick(self, "SSLC 2025 · Q34 · 4 marks", r"x + 2y = 8,\quad x + y = 5",
                  (r"x + 2y = 8", [(0, 4), (8, 0)], AMBER), (r"x + y = 5", [(0, 5), (5, 0)], SKY),
                  (lambda x: (8 - x) / 2, [-0.6, 8.6], [(0, 4), (8, 0)], AMBER, r"x + 2y = 8"),
                  (lambda x: 5 - x, [-0.6, 6.0], [(0, 5), (5, 0)], SKY, r"x + y = 5"),
                  (2, 3), [-1, 9, 1], [-1, 6, 1], [0, 1])
        self.at(2)
        self.clear_stage(0.5)
        hh = tx("Same method, every year", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(hh, shift=DOWN * 0.2), run_time=0.5)
        rows = [("SSLC 2019 · Q37", r"2x + y = 6,\;\; 2x - y = 2", "(2, 2)", CORAL),
                ("SSLC 2020 · Q34", r"x + y = 7,\;\; 3x - y = 1", "(2, 5)", CORAL),
                ("Model Paper 2 · Q35", r"2x + y = 4,\;\; x + y = 3", "(1, 2)", LAV),
                ("Model Paper 3 · Q35", r"x + 2y = 10,\;\; x + y = 8", "(6, 2)", LAV),
                ("Model Paper 4 · Q36", r"x + 3y = 11,\;\; x + y = 5", "(2, 3)", LAV)]
        G = VGroup()
        for b, e, s, c in rows:
            G.add(VGroup(exam_badge(b, color=c), mt(e, size=38), chip(s, TEAL, 24)).arrange(RIGHT, buff=0.4))
        G.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -0.3, 0])
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in G[:2]], lag_ratio=0.4), run_time=1.4)
        self.at(3)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in G[2:]], lag_ratio=0.4), run_time=1.6)
        self.finish()


# ------------------------------------------------------------------ S8 graph reading 2019 Q9 + 2021 Q4
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2019 · Q9 · 1 mark")
        q = T_(r"The given graph represents a pair of linear equations. How many solutions?", 30)
        hdr = VGroup(b, q).arrange(DOWN, buff=0.15, aligned_edge=LEFT).to_edge(UP, buff=0.9)
        self.play(FadeIn(hdr, shift=UP * 0.2), run_time=0.8)
        ax = plane([-1, 8, 1], [-1, 6, 1], 6.0, 4.0, fs=16).move_to([-2.8, -1.2, 0])
        l1 = ax.plot(lambda x: x / 2, x_range=[-0.8, 8], color=AMBER, stroke_width=4)
        l2 = ax.plot(lambda x: 5 - 0.75 * x, x_range=[-0.4, 8], color=SKY, stroke_width=4)
        pts = VGroup(*[Dot(ax.c2p(*p), radius=0.07, color=AMBER) for p in ((0, 0), (2, 1), (6, 3))],
                     *[Dot(ax.c2p(*p), radius=0.07, color=SKY) for p in ((0, 5), (8, -1))])
        self.play(Create(ax), run_time=0.5)
        self.play(Create(l1), Create(l2), FadeIn(pts), run_time=1.0)
        self.at(1)
        d = Dot(ax.c2p(4, 2), radius=0.12, color=TEAL)
        self.play(GrowFromCenter(d), Flash(d, color=TEAL), run_time=0.6)
        a = VGroup(chip("Q(4, 2)", TEAL, 24), chip("one solution", TEAL, 30)).arrange(DOWN, buff=0.25).move_to([4.0, -1.0, 0])
        self.play(FadeIn(a), run_time=0.5)
        self.at(2)
        self.play(*[FadeOut(m) for m in (hdr, ax, l1, l2, pts, d, a)], run_time=0.5)
        b2 = exam_badge("SSLC 2021 · Q4 · MCQ")
        q2 = VGroup(T_(r"The pair of equations of lines as shown in the graph are", 30),
                    T_(r"(A) $x + y = 1$, $2x - y = 1$ \quad (B) $2x + y = 2$, $x + y = 2$", 28),
                    T_(r"(C) $2x - y = 2$, $4x - y = 4$ \quad (D) $y - x = 0$, $x - y = 1$", 28)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        hdr2 = VGroup(b2, q2).arrange(DOWN, buff=0.15, aligned_edge=LEFT).to_edge(UP, buff=0.85)
        self.play(FadeIn(hdr2, shift=UP * 0.2), run_time=0.8)
        ax2 = plane([-2, 4, 1], [-4, 4, 1], 3.6, 3.9, fs=16).move_to([-3.6, -1.6, 0])
        m1 = ax2.plot(lambda x: 2 * x - 2, x_range=[-0.9, 3.0], color=AMBER, stroke_width=4)
        m2 = ax2.plot(lambda x: 4 * x - 4, x_range=[-0.05, 2.0], color=SKY, stroke_width=4)
        p2 = VGroup(*[Dot(ax2.c2p(*p), radius=0.07, color=AMBER) for p in ((0, -2), (1, 0), (2, 2))],
                    *[Dot(ax2.c2p(*p), radius=0.07, color=SKY) for p in ((0, -4), (2, 4))])
        self.play(Create(ax2), Create(m1), Create(m2), FadeIn(p2), run_time=1.2)
        self.at(3)
        c1 = VGroup(mt(r"(0,-2),(1,0),(2,2)", size=30, color=AMBER), mt(r"\Rightarrow 2x - y = 2", size=34, color=AMBER)).arrange(RIGHT, buff=0.2)
        c2 = VGroup(mt(r"(0,-4),(1,0),(2,4)", size=30, color=SKY), mt(r"\Rightarrow 4x - y = 4", size=34, color=SKY)).arrange(RIGHT, buff=0.2)
        cc = VGroup(c1, c2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([2.6, -1.2, 0])
        self.play(FadeIn(c1, shift=LEFT * 0.2), run_time=0.7)
        self.play(FadeIn(c2, shift=LEFT * 0.2), run_time=0.7)
        ans = chip("(C)", TEAL, 32).next_to(cc, DOWN, buff=0.35)
        self.play(GrowFromCenter(ans), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S9 tips
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = tx("Four tips that save marks", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        tips = [(r"Fraction intercept? Pick easy $x$: \; $x + 3y = 11$ \; $\rightarrow$ \; $(2, 3)$, $(5, 2)$", TEAL),
                (r"Choose a scale that fits every point; extend lines past the meeting point.", AMBER),
                (r"Label each line with its equation; mark the meeting point.", SKY),
                (r"Write \; $x = \ldots$, $y = \ldots$ \; and verify in both equations.", LAV)]
        rows = VGroup()
        for k, (s, c) in enumerate(tips):
            rows.add(VGroup(chip(str(k + 1), c, 24), T_(s, 34)).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, -0.2, 0])
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        for k in range(4):
            self.at(k + 1)
            self.play(FadeIn(rows[k], shift=RIGHT * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S10 practice
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"$2x + y - 6 = 0$, \; $4x - 2y - 4 = 0$", "(0, 6), (3, 0)", "Ex 3.1 Q4 (iii)"),
                 (r"$2x + y = 4$, \; $x + y = 3$", "intercepts", "Model Paper 2 · Q35"),
                 (r"$x + 2y = 10$, \; $x + y = 8$", "(0, 5), (10, 0)", "Model Paper 3 · Q35"),
                 (r"$x + 3y = 11$, \; $x + y = 5$", "use (2, 3), (5, 2)", "Model Paper 4 · Q36"),
                 (r"$x - y + 1 = 0$, \; $3x + 2y - 12 = 0$: triangle with $x$-axis", "where each meets y = 0", "Ex 3.1 Q7")]
        ys = [1.6, 0.6, -0.4, -1.4, -2.4]
        for k, ((q, hint, src), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 34),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 22, AMBER)).arrange(RIGHT, buff=0.15),
                         tx(src, 18, LAV)).arrange(RIGHT, buff=0.4)
            if row.width > 12.6:
                row.scale_to_fit_width(12.6)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=0.9)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S11 recap
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Two tables, two points each: put $x = 0$, then $y = 0$.", TEAL),
               (r"Plot, draw both lines, read the meeting point.", AMBER),
               (r"Write $x = \ldots$, $y = \ldots$ and verify in both equations.", LAV)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 36)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.6, 0])
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Elimination and Substitution: the 2-mark question", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
