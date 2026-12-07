from ace_style import *

GRID = "#2A3563"


def T_(s, size=36, color=INK):
    return Tex(r"\mbox{" + s + "}", font_size=size, color=color)


def plane(xr, yr, w, h, xnums=None, ynums=None, fs=22, labels=True):
    ax = NumberPlane(x_range=xr, y_range=yr, x_length=w, y_length=h,
                     background_line_style={"stroke_color": GRID, "stroke_width": 1.2, "stroke_opacity": 0.9},
                     axis_config={"stroke_color": MUTED, "stroke_width": 2.5})
    if xnums is not None:
        ax.x_axis.add_numbers(xnums, font_size=fs)
        ax.x_axis.numbers.set_color(MUTED)
    if ynums is not None:
        ax.y_axis.add_numbers(ynums, font_size=fs)
        ax.y_axis.numbers.set_color(MUTED)
    if labels:
        xl = mt("x", size=30, color=MUTED).next_to(ax.x_axis.get_right(), UR, buff=0.08)
        yl = mt("y", size=30, color=MUTED).next_to(ax.y_axis.get_top(), UR, buff=0.08)
        ax.add(xl, yl)
    return ax


def mini(f, xr=(-3, 3), yr=(-2, 2), w=3.2, h=1.6, color=AMBER, roots=(), touch=()):
    ax = Axes(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1], x_length=w, y_length=h, tips=False,
              axis_config={"stroke_color": MUTED, "stroke_width": 2})
    c = ax.plot(f, x_range=[xr[0] + 0.15, xr[1] - 0.15], color=color, stroke_width=4)
    dots = VGroup(*[Dot(ax.c2p(r, 0), radius=0.08, color=TEAL) for r in list(roots) + list(touch)])
    bg = card(w + 0.3, h + 0.3, GRID, PANEL, r=0.14, sw=1.5).move_to(ax)
    return VGroup(bg, ax, c, dots)


def zdot(ax, x, color=TEAL, r=0.12):
    d = Dot(ax.c2p(x, 0), radius=r, color=color)
    g = Circle(radius=r + 0.08, stroke_color=color, stroke_width=5, stroke_opacity=0.35).move_to(d)
    return VGroup(g, d)


def tracer(ax, f, xa, color=AMBER, sw=5):
    t = ValueTracker(xa + 0.001)
    cur = always_redraw(lambda: ax.plot(f, x_range=[xa, max(t.get_value(), xa + 0.002)], color=color, stroke_width=sw))
    dot = always_redraw(lambda: Dot(ax.c2p(t.get_value(), f(t.get_value())), radius=0.1, color=INK))
    return t, cur, dot


def numchip(k, pos, color=TEAL):
    return chip(str(k), color, 22).move_to(pos)


# ------------------------------------------------------------------ S1 hook (fountain)
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        ax = Axes(x_range=[-1, 5, 1], y_range=[-0.5, 4.5, 1], x_length=8, y_length=4.4, tips=False,
                  axis_config={"stroke_color": MUTED, "stroke_width": 0}).move_to([0, -0.2, 0])
        ground = Line(ax.c2p(-1, 0), ax.c2p(5, 0), stroke_color=GREEN, stroke_width=5)
        grass = VGroup(*[Line(ax.c2p(x, 0), ax.c2p(x + 0.05, 0.18), stroke_color=GREEN, stroke_width=2)
                         for x in np.arange(-0.9, 5, 0.22)])
        f = lambda x: -x * (x - 4)
        nozzle = RoundedRectangle(corner_radius=0.05, width=0.3, height=0.25, fill_color=SKY, fill_opacity=1,
                                  stroke_width=0).move_to(ax.c2p(0, 0) + DOWN * 0.05)
        self.play(Create(ground), FadeIn(grass), FadeIn(nozzle), run_time=0.8)
        jet = ax.plot(f, x_range=[0, 4], color=SKY, stroke_width=7)
        drops = VGroup(*[Dot(radius=0.07, color=SKY) for _ in range(6)])
        self.play(Create(jet), run_time=1.6, rate_func=linear)
        for k, d in enumerate(drops):
            d.move_to(ax.c2p(0, 0))
        self.play(LaggedStart(*[MoveAlongPath(d, jet, rate_func=linear) for d in drops], lag_ratio=0.18),
                  run_time=2.4)
        self.remove(drops)
        self.at(1)
        q = tx("Where does the water hit the ground?", 34, INK, SEMIBOLD).to_edge(UP, buff=1.0)
        self.play(FadeIn(q, shift=DOWN * 0.2), run_time=0.7)
        self.at(2)
        xl = Arrow(ax.c2p(-1, 0) + LEFT * 0.4, ax.c2p(5, 0) + RIGHT * 0.5, buff=0, stroke_color=MUTED,
                   stroke_width=3, max_tip_length_to_length_ratio=0.03)
        xlab = tx("x-axis", 24, MUTED).next_to(xl, DOWN, buff=0.15).align_to(xl, RIGHT)
        self.play(Transform(ground, xl), FadeOut(grass), FadeIn(xlab), run_time=0.8)
        z1, z2 = zdot(ax, 0), zdot(ax, 4)
        self.play(GrowFromCenter(z1), GrowFromCenter(z2), Flash(z1, color=TEAL), Flash(z2, color=TEAL), run_time=0.8)
        lab = chip("ZEROES", TEAL, 26).move_to(ax.c2p(2, -0.45) + DOWN * 0.2)
        a1 = Arrow(lab.get_left(), z1.get_center(), buff=0.15, stroke_color=TEAL, stroke_width=4)
        a2 = Arrow(lab.get_right(), z2.get_center(), buff=0.15, stroke_color=TEAL, stroke_width=4)
        self.play(FadeIn(lab), GrowArrow(a1), GrowArrow(a2), run_time=0.7)
        self.at(3)
        self.clear_stage(0.6)
        t = tx("Polynomials", 90, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Zeroes on a Graph", 48, INK, SEMIBOLD).next_to(t, DOWN, buff=0.2)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 2  ·  Polynomials  ·  Video 2", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S2 linear
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        ax = plane([-3, 3, 1], [-2, 8, 1], 5.4, 5.8, xnums=[-3, -2, -1, 1, 2, 3], ynums=[2, 4, 6, 8]).move_to([-3.2, -0.45, 0])
        eq = mt(r"y = 2x + 3", size=50, color=AMBER).move_to([3.2, 2.4, 0])
        self.play(Create(ax), run_time=1.0)
        self.play(Write(eq), run_time=0.7)
        self.at(1)
        tb = VGroup(mt(r"(-2,\,-1)", size=40), mt(r"(2,\,7)", size=40)).arrange(RIGHT, buff=0.8).next_to(eq, DOWN, buff=0.4)
        p1 = Dot(ax.c2p(-2, -1), radius=0.1, color=AMBER)
        p2 = Dot(ax.c2p(2, 7), radius=0.1, color=AMBER)
        self.play(FadeIn(tb[0]), GrowFromCenter(p1), run_time=0.6)
        self.play(FadeIn(tb[1]), GrowFromCenter(p2), run_time=0.6)
        ln = ax.plot(lambda x: 2 * x + 3, x_range=[-2.5, 2.5], color=AMBER, stroke_width=5)
        self.play(Create(ln), run_time=1.2)
        self.at(2)
        z = zdot(ax, -1.5)
        self.play(GrowFromCenter(z), Flash(z, color=TEAL), run_time=0.7)
        zl = mt(r"\left(-\tfrac{3}{2},\,0\right)", size=38, color=TEAL).next_to(z, UL, buff=0.1)
        self.play(FadeIn(zl, shift=UP * 0.2), run_time=0.5)
        self.at(3)
        z2 = T_(r"zero of $2x + 3$ \,=\, $-\tfrac{3}{2}$", 38, TEAL).next_to(tb, DOWN, buff=0.5)
        same = chip("same number!", AMBER, 22).next_to(z2, DOWN, buff=0.2)
        self.play(FadeIn(z2, shift=UP * 0.2), run_time=0.6)
        self.play(GrowFromCenter(same), run_time=0.4)
        self.at(4)
        key = boxed(T_(r"zero \,=\, $x$-coordinate where the graph meets the $x$-axis", 30), TEAL, 0.25)
        key.move_to([3.15, -1.05, 0])
        if key.width > 6.6:
            key.scale_to_fit_width(6.6)
        self.play(FadeIn(key, scale=0.95), run_time=0.8)
        self.at(5)
        gen = VGroup(T_(r"$y = ax + b$ meets the $x$-axis at $\left(-\tfrac{b}{a},\,0\right)$", 32),
                     chip("exactly ONE zero", LAV, 22)).arrange(DOWN, buff=0.2).move_to([3.15, -2.65, 0])
        self.play(FadeIn(gen, shift=UP * 0.2), run_time=0.8)
        src = tx("Textbook §2.2, Fig. 2.1, p. 12", 18, MUTED).to_edge(DOWN, buff=0.25).shift(LEFT * 3.2)
        self.play(FadeIn(src), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S3 quadratic
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        xs = [-2, -1, 0, 1, 2, 3, 4, 5]
        f = lambda x: x * x - 3 * x - 4
        cw = 0.82
        hdr = VGroup(mt("x", size=34, color=MUTED), mt(r"y = x^2 - 3x - 4", size=30, color=LAV))
        hdr.arrange(DOWN, buff=0.28, aligned_edge=RIGHT)
        cols = VGroup()
        for x in xs:
            cols.add(VGroup(mt(str(x), size=34, color=INK), mt(str(f(x)), size=34, color=AMBER)).arrange(DOWN, buff=0.3))
        for k, c in enumerate(cols):
            c.move_to([k * cw, 0, 0])
        cols.next_to(hdr, RIGHT, buff=0.4)
        for c in cols:
            c[0].align_to(hdr[0], DOWN)
            c[1].match_y(hdr[1])
        table = VGroup(hdr, cols).move_to([0, 2.35, 0])
        tbg = card(table.width + 0.5, table.height + 0.35, GRID, PANEL, r=0.16, sw=1.5).move_to(table)
        lab = tx("Table 2.1", 18, MUTED).next_to(tbg, DOWN, buff=0.08).align_to(tbg, RIGHT)
        self.play(FadeIn(tbg), FadeIn(hdr), FadeIn(lab), run_time=0.6)
        ax = plane([-3, 6, 1], [-7, 7, 1], 5.6, 4.3, xnums=[-2, -1, 1, 2, 3, 4, 5], ynums=[-6, -4, 4, 6], fs=18)
        ax.move_to([-2.9, -1.45, 0])
        self.play(Create(ax), run_time=0.8)
        self.at(1)
        pts = VGroup()
        for k, x in enumerate(xs):
            d = Dot(ax.c2p(x, f(x)), radius=0.09, color=AMBER)
            pts.add(d)
            self.play(FadeIn(cols[k], shift=DOWN * 0.1), GrowFromCenter(d), run_time=0.45)
        self.at(2)
        par = ax.plot(f, x_range=[-2.3, 5.3], color=AMBER, stroke_width=5)
        self.play(Create(par), run_time=1.5)
        nm = chip("PARABOLA", AMBER, 22).move_to([2.6, 0.6, 0])
        self.play(GrowFromCenter(nm), run_time=0.4)
        self.at(3)
        z1, z2 = zdot(ax, -1), zdot(ax, 4)
        r1 = SurroundingRectangle(cols[1], color=TEAL, buff=0.08, corner_radius=0.08)
        r2 = SurroundingRectangle(cols[6], color=TEAL, buff=0.08, corner_radius=0.08)
        self.play(GrowFromCenter(z1), GrowFromCenter(z2), Create(r1), Create(r2), run_time=0.8)
        zz = VGroup(tx("zeroes:", 28, MUTED), chip("−1", TEAL, 28), chip("4", TEAL, 28)).arrange(RIGHT, buff=0.25)
        zz.move_to([2.9, -0.4, 0])
        self.play(FadeIn(zz, shift=UP * 0.2), run_time=0.6)
        self.at(4)
        up = mini(lambda x: 0.45 * x * x - 1.2, xr=(-2.6, 2.6), yr=(-1.5, 2), w=2.2, h=1.3, color=AMBER)
        dn = mini(lambda x: -0.45 * x * x + 1.2, xr=(-2.6, 2.6), yr=(-2, 1.5), w=2.2, h=1.3, color=CORAL)
        g1 = VGroup(up, mt(r"a > 0", size=32, color=AMBER)).arrange(DOWN, buff=0.12)
        g2 = VGroup(dn, mt(r"a < 0", size=32, color=CORAL)).arrange(DOWN, buff=0.12)
        gg = VGroup(g1, g2).arrange(RIGHT, buff=0.4).move_to([3.1, -2.4, 0])
        self.play(FadeIn(g1, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(g2, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S4 three cases
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        h = tx("Three possible cases", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        specs = [(lambda x: 0.5 * x * x - 1.3, (-1.6125, 1.6125), (), "2 zeroes", "cuts at 2 points", TEAL),
                 (lambda x: 0.5 * x * x, (), (0,), "1 zero", "touches at 1 point", AMBER),
                 (lambda x: 0.5 * x * x + 0.6, (), (), "no zero", "never meets the axis", CORAL)]
        cards = VGroup()
        for f, roots, touch, a, b, c in specs:
            m = mini(f, xr=(-2.6, 2.6), yr=(-1.6, 3.2), w=3.4, h=2.6, color=c, roots=roots, touch=touch)
            lab = VGroup(chip(a, c, 26), tx(b, 22, MUTED)).arrange(DOWN, buff=0.15).next_to(m, DOWN, buff=0.25)
            cards.add(VGroup(m, lab))
        cards.arrange(RIGHT, buff=0.5).move_to([0, 0.1, 0])
        names = ["Case (i)", "Case (ii)", "Case (iii)"]
        for i, cd in enumerate(cards):
            self.at(i + 1)
            nm = tx(names[i], 22, LAV, SEMIBOLD).next_to(cd, UP, buff=0.15)
            m = cd[0]
            self.play(FadeIn(m[0]), Create(m[1]), FadeIn(nm), run_time=0.5)
            self.play(Create(m[2]), run_time=0.9)
            if len(m[3]):
                self.play(LaggedStart(*[GrowFromCenter(d) for d in m[3]], lag_ratio=0.3), run_time=0.5)
            self.play(FadeIn(cd[1], shift=UP * 0.2), run_time=0.5)
            if i == 2:
                d2 = m[1].plot(lambda x: -0.4 * x * x - 0.5, x_range=[-1.75, 1.75], color=CORAL, stroke_width=4)
                d2 = DashedVMobject(d2, num_dashes=24)
                orr = tx("or below", 18, CORAL).next_to(m[1].c2p(1.9, -1.3), RIGHT, buff=0.02).shift(LEFT * 0.9)
                self.play(Create(d2), FadeIn(orr), run_time=0.6)
        self.at(4)
        r = boxed(T_(r"A quadratic has \textbf{at most 2} zeroes", 40), AMBER).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(r, shift=UP * 0.2), run_time=0.8)
        src = tx("Textbook Figs 2.3 to 2.5, pp. 14-15", 18, MUTED).to_corner(DR, buff=0.25)
        self.play(FadeIn(src), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S5 cubics
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        f = lambda x: x ** 3 - 4 * x
        ax = plane([-3, 3, 1], [-4, 4, 1], 4.6, 4.4, xnums=[-2, -1, 1, 2], ynums=[-3, 3], fs=20).move_to([-4.0, 0.3, 0])
        eq = mt(r"y = x^3 - 4x", size=40, color=AMBER).next_to(ax, UP, buff=0.1)
        self.play(Create(ax), Write(eq), run_time=1.0)
        tbl = VGroup(*[mt(f"({x},\\,{f(x)})", size=28, color=INK) for x in (-2, -1, 0, 1, 2)]).arrange(RIGHT, buff=0.25)
        tbl.next_to(ax, DOWN, buff=0.25)
        dots = VGroup(*[Dot(ax.c2p(x, f(x)), radius=0.08, color=AMBER) for x in (-2, -1, 0, 1, 2)])
        self.play(FadeIn(tbl), LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.2), run_time=1.2)
        self.at(1)
        t, cur, dot = tracer(ax, f, -2.35)
        self.add(cur, dot)
        zs = VGroup()
        for k, r in enumerate((-2, 0, 2)):
            self.play(t.animate.set_value(r), run_time=1.0, rate_func=smooth)
            z = zdot(ax, r)
            nc = numchip(k + 1, ax.c2p(r, 0) + DOWN * 0.45 + RIGHT * 0.25)
            zs.add(z, nc)
            self.play(GrowFromCenter(z), FadeIn(nc), run_time=0.35)
        self.play(t.animate.set_value(2.35), run_time=0.6)
        cur.clear_updaters()
        dot.clear_updaters()
        self.remove(dot)
        c3 = chip("3 zeroes", TEAL, 24).next_to(eq, RIGHT, buff=0.3)
        self.play(GrowFromCenter(c3), run_time=0.4)

        def small(g, roots, label, n, xr):
            a = plane([-2, 2, 1], [-2, 2, 1], 2.6, 2.5, labels=False)
            c = a.plot(g, x_range=xr, color=LAV, stroke_width=4)
            ds = VGroup(*[zdot(a, r, r=0.09) for r in roots])
            e = mt(label, size=28, color=LAV).next_to(a, UP, buff=0.1)
            ch = chip(n, TEAL, 22).next_to(a, DOWN, buff=0.15)
            return VGroup(a, c, ds, e, ch)

        A = small(lambda x: x ** 3, [0], r"y = x^3", "1 zero", [-1.25, 1.25]).move_to([0.9, 0.6, 0])
        B = small(lambda x: x ** 3 - x ** 2, [0, 1], r"y = x^3 - x^2 = x^2(x - 1)", "2 zeroes", [-0.9, 1.55]).move_to([4.4, 0.6, 0])
        self.at(2)
        self.play(Create(A[0]), Write(A[3]), run_time=0.6)
        self.play(Create(A[1]), run_time=0.8)
        self.play(GrowFromCenter(A[2]), FadeIn(A[4]), run_time=0.5)
        self.at(3)
        self.play(Create(B[0]), Write(B[3]), run_time=0.6)
        self.play(Create(B[1]), run_time=0.8)
        self.play(GrowFromCenter(B[2]), FadeIn(B[4]), run_time=0.5)
        self.at(4)
        r = boxed(T_(r"Degree $n$ \;$\Rightarrow$\; \textbf{at most $n$} zeroes", 40), AMBER, 0.3).move_to([2.65, -2.3, 0])
        self.play(FadeIn(r, shift=UP * 0.2), run_time=0.8)
        src = tx("Textbook Figs 2.6 to 2.8, pp. 15-17", 18, MUTED).next_to(r, DOWN, buff=0.15)
        self.play(FadeIn(src), run_time=0.3)
        self.finish()


# ------------------------------------------------------------------ S6 counting rule + Example 1 style
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        h = tx("How many zeroes?  The counting rule", 38, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        yes = VGroup(tick_mark(TEAL, 0.4), tx("count every point ON the x-axis:  crossing  +  touching", 26, INK)).arrange(RIGHT, buff=0.25)
        yes.move_to([0, 2.2, 0])
        self.play(FadeIn(yes, shift=RIGHT * 0.2), run_time=0.6)
        self.at(2)
        no = VGroup(cross_mark(CORAL, 0.3), tx("don't count turns  ·  don't count the y-axis", 26, INK)).arrange(RIGHT, buff=0.25)
        no.next_to(yes, DOWN, buff=0.25).align_to(yes, LEFT)
        self.play(FadeIn(no, shift=RIGHT * 0.2), run_time=0.6)
        specs = [(lambda x: 0.8 * x, (0,), (), 1),
                 (lambda x: 0.5 * x * x - 1.2, (-1.549, 1.549), (), 2),
                 (lambda x: 0.25 * x ** 3 - 1.0 * x, (-2, 0, 2), (), 3),
                 (lambda x: -0.45 * (x - 0.3) ** 2, (), (0.3,), 1),
                 (lambda x: 0.12 * x ** 3 + 0.4 * x + 0.5, (-1.0566,), (), 1),
                 (lambda x: 0.12 * (x * x - 0.8) * (x * x - 5), (-2.236, -0.894, 0.894, 2.236), (), 4)]
        minis = VGroup()
        for f, roots, touch, n in specs:
            m = mini(f, xr=(-2.8, 2.8), yr=(-1.8, 1.8), w=3.0, h=1.45, roots=roots, touch=touch)
            ch = chip(str(n), TEAL, 26).next_to(m, RIGHT, buff=0.12)
            minis.add(VGroup(m, ch))
        minis.arrange_in_grid(2, 3, buff=(0.45, 0.35)).move_to([0, -1.15, 0])
        romans = ["(i)", "(ii)", "(iii)", "(iv)", "(v)", "(vi)"]
        for i, g in enumerate(minis):
            if i == 0:
                self.at(3)
            if i == 3:
                self.at(4)
            rn = tx(romans[i], 18, MUTED).next_to(g[0], UL, buff=0.02).shift(RIGHT * 0.35 + DOWN * 0.3)
            self.play(FadeIn(g[0]), FadeIn(rn), run_time=0.45)
            self.play(LaggedStart(*[Flash(d, color=TEAL, flash_radius=0.2) for d in g[0][3]], lag_ratio=0.2),
                      GrowFromCenter(g[1]), run_time=0.6)
        src = tx("in the style of Textbook Example 1, Fig. 2.9, p. 17  (answers 1, 2, 3, 1, 1, 4)", 18, MUTED).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(src), run_time=0.3)
        self.finish()


def exam_graph(scene, ax, f, xa, xb, roots, stops_at, color=AMBER):
    """trace the curve, stopping at each root at given narration marks."""
    t, cur, dot = tracer(ax, f, xa, color)
    scene.add(cur, dot)
    marks = VGroup()
    for k, r in enumerate(roots):
        if stops_at[k] is not None:
            scene.at(stops_at[k])
        scene.play(t.animate.set_value(r), run_time=1.1, rate_func=smooth)
        z = zdot(ax, r)
        nc = numchip(k + 1, ax.c2p(r, 0) + UP * 0.45 + RIGHT * 0.3)
        marks.add(z, nc)
        scene.play(GrowFromCenter(z), FadeIn(nc, scale=0.6), Flash(z, color=TEAL), run_time=0.5)
    scene.play(t.animate.set_value(xb), run_time=0.7)
    cur.clear_updaters()
    dot.clear_updaters()
    scene.remove(dot)
    return cur, marks


# ------------------------------------------------------------------ S7 SSLC 2020 Q10
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qc = qcard([r"The following graph represents the polynomial $y = p(x)$.",
                    r"Write the number of zeroes that $p(x)$ has."], "SSLC 2020  ·  Q10  ·  1 mark", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        f = lambda x: 0.6 * (x + 1) * (x - 1.3) * (x - 3.4)
        ax = plane([-3, 5, 1], [-4, 4, 1], 6.2, 4.0, labels=True).move_to([-2.6, -1.55, 0])
        lab = mt(r"y = p(x)", size=30, color=AMBER).move_to(ax.c2p(1.9, 3.3))
        self.play(Create(ax), FadeIn(lab), run_time=0.8)
        cur, marks = exam_graph(self, ax, f, -1.35, 3.85, [-1, 1.3, 3.4], [1, None, 2])
        self.at(3)
        ans = VGroup(tx("meets the x-axis at", 26, MUTED), tx("3 points", 34, INK, BOLD),
                     chip("3 zeroes", TEAL, 32)).arrange(DOWN, buff=0.25).move_to([4.1, -1.4, 0])
        self.play(FadeIn(ans[:2], shift=UP * 0.2), run_time=0.6)
        self.play(GrowFromCenter(ans[2]), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S8 SSLC 2023 Q1 + MQP4 Q9
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        qc = qcard([r"The number of zeroes of the polynomial $y = p(x)$ in the given graph is",
                    r"(A) $3$ \qquad (B) $2$ \qquad (C) $1$ \qquad (D) $4$"], "SSLC 2023  ·  Q1  ·  MCQ", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        f = lambda x: 0.5 * (x + 1.2) * (x - 0.9) * (x - 3.0)
        ax = plane([-3, 5, 1], [-4, 4, 1], 6.2, 3.9).move_to([-2.6, -1.55, 0])
        lab = mt(r"y = p(x)", size=30, color=AMBER).move_to(ax.c2p(2.4, 2.4))
        self.play(Create(ax), FadeIn(lab), run_time=0.8)
        self.at(1)
        cur, marks = exam_graph(self, ax, f, -1.45, 3.45, [-1.2, 0.9, 3.0], [None, None, None])
        self.at(2)
        a = chip("(A)  3", TEAL, 34).move_to([4.0, -1.5, 0])
        self.play(GrowFromCenter(a), Circumscribe(qc[1][1], color=TEAL, run_time=1.0), run_time=1.0)
        self.at(3)
        self.play(*[FadeOut(m) for m in (qc, ax, lab, cur, marks, a)], run_time=0.4)
        b = exam_badge("Model Paper 4 (2026-27)  ·  Q9  ·  1 mark", color=LAV)
        q = T_(r"Write the number of zeroes of the polynomial $p(x)$ in the given graph.", 32)
        hdr = VGroup(b, q).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0, 2.2, 0])
        self.play(FadeIn(hdr, shift=UP * 0.2), run_time=0.4)
        g = lambda x: 2.5 * np.exp(-x * x / 1.2) + 2.0 * np.exp(-((x - 2.3) / 0.6) ** 2) - 1.2
        ax2 = plane([-3, 4, 1], [-2, 2, 1], 6.2, 3.4).move_to([-2.6, -1.1, 0])
        roots = []
        for a0 in np.arange(-2.6, 3.3, 0.01):
            if g(a0) * g(a0 + 0.01) < 0:
                lo, hi = a0, a0 + 0.01
                for _ in range(40):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
                roots.append(lo)
        self.play(Create(ax2), run_time=0.4)
        t, cur2, dot = tracer(ax2, g, -2.6)
        self.add(cur2, dot)
        for k, r in enumerate(roots):
            self.play(t.animate.set_value(r), run_time=0.45, rate_func=smooth)
            z = zdot(ax2, r)
            self.add(z, numchip(k + 1, ax2.c2p(r, 0) + (UP if k % 2 == 0 else DOWN) * 0.45 + RIGHT * 0.3))
            self.play(Flash(z, color=TEAL), run_time=0.25)
        self.play(t.animate.set_value(3.3), run_time=0.4)
        cur2.clear_updaters()
        dot.clear_updaters()
        self.remove(dot)
        self.play(GrowFromCenter(chip("4 zeroes", TEAL, 32).move_to([4.0, -1.1, 0])), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S9 SSLC 2025 Q14
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2025  ·  Q14  ·  1 mark")
        q = VGroup(T_(r"Write the zeroes of the polynomial", 32), T_(r"$y = p(x)$ in the given graph.", 32)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        hdr = VGroup(b, q).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([2.9, 2.35, 0])
        self.play(FadeIn(hdr, shift=UP * 0.2), run_time=0.8)
        f = lambda x: x * x - 3 * x - 4
        ax = plane([-5, 5, 1], [-7, 7, 1], 5.4, 6.4, xnums=[-4, -2, -1, 1, 2, 4], ynums=[-6, -4, -2, 2, 4, 6], fs=18)
        ax.move_to([-3.6, -0.35, 0])
        par = ax.plot(f, x_range=[-2.2, 5.15], color=AMBER, stroke_width=5)
        pts = VGroup(*[Dot(ax.c2p(x, f(x)), radius=0.07, color=AMBER) for x in (-2, -1.5, -1, 0, 0.5, 1, 2, 2.5, 4, 5)])
        self.play(Create(ax), run_time=0.8)
        self.play(Create(par), FadeIn(pts), run_time=1.4)
        self.at(1)
        w = VGroup(chip("WHICH", CORAL, 22), tx("values, not how many", 26, INK)).arrange(RIGHT, buff=0.2).move_to([2.9, 1.1, 0])
        self.play(FadeIn(w, shift=UP * 0.2), run_time=0.6)
        self.at(2)
        z1, z2 = zdot(ax, -1), zdot(ax, 4)
        self.play(GrowFromCenter(z1), Flash(z1, color=TEAL), run_time=0.6)
        self.play(GrowFromCenter(z2), Flash(z2, color=TEAL), run_time=0.6)
        ans = VGroup(tx("zeroes:", 30, MUTED), chip("−1", TEAL, 32), chip("4", TEAL, 32)).arrange(RIGHT, buff=0.25).move_to([2.9, 0.0, 0])
        self.play(FadeIn(ans, shift=UP * 0.2), run_time=0.6)
        self.at(3)
        yi = Dot(ax.c2p(0, -4), radius=0.12, color=CORAL)
        cm = cross_mark(CORAL, 0.18).next_to(yi, LEFT, buff=0.1)
        tr = VGroup(cross_mark(CORAL, 0.25), T_(r"$-4$ is where it cuts the $y$-axis. NOT a zero.", 30, CORAL)).arrange(RIGHT, buff=0.25)
        tr.move_to([2.9, -1.2, 0])
        self.play(GrowFromCenter(yi), FadeIn(cm), FadeIn(tr, shift=UP * 0.2), run_time=0.8)
        self.at(4)
        p = boxed(mt(r"p(x) = x^2 - 3x - 4", size=40, color=LAV), LAV, 0.25).move_to([2.9, -2.35, 0])
        same = VGroup(chip("Textbook Fig. 2.2", LAV, 18), chip("Model Paper 3 · Q9", LAV, 18)).arrange(RIGHT, buff=0.2)
        same.next_to(p, DOWN, buff=0.2)
        self.play(FadeIn(p, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(same), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S10 linear exam: 2026 Q16 + MQP1 Q2
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        qc = qcard([r"Write the coordinates of the point where the graph of linear",
                    r"polynomial $p(x) = x + 5$ intersects the $x$-axis."], "SSLC 2026  ·  Q16  ·  1 mark", y=2.15, size=32)
        self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.9)
        ax = plane([-7, 2, 1], [-2, 6, 1], 5.0, 3.6, xnums=[-6, -5, -4, -2, 1], ynums=[5], fs=20).move_to([-3.3, -1.55, 0])
        ln = ax.plot(lambda x: x + 5, x_range=[-6.8, 0.9], color=AMBER, stroke_width=5)
        self.play(Create(ax), run_time=0.6)
        self.play(Create(ln), run_time=0.8)
        self.at(1)
        s = mt(r"x + 5 = 0 \;\Rightarrow\; x = -5", size=46).move_to([3.0, -0.7, 0])
        self.play(Write(s), run_time=1.0)
        self.at(2)
        z = zdot(ax, -5)
        a = chip("(−5, 0)", TEAL, 34).move_to([3.0, -1.9, 0])
        n = tx("on the x-axis, y = 0", 24, MUTED).next_to(a, DOWN, buff=0.2)
        self.play(GrowFromCenter(z), Flash(z, color=TEAL), run_time=0.6)
        self.play(GrowFromCenter(a), FadeIn(n), run_time=0.6)
        self.at(3)
        self.clear_stage(0.5)
        qc2 = qcard([r"If the graph of a linear polynomial intersects $x$-axis at the point $(3, 0)$,",
                     r"then the polynomial is",
                     r"(A) $P(x) = x - 3$ \quad (B) $P(x) = x + 3$ \quad (C) $P(x) = 3x$ \quad (D) $P(x) = 3$"],
                    "Model Paper 1 (2026-27)  ·  Q2  ·  MCQ", y=1.75, size=32, bcolor=LAV)
        self.play(FadeIn(qc2, shift=UP * 0.2), run_time=0.9)
        self.at(4)
        rows = VGroup()
        for e, v, ok in [(r"3 - 3", "0", True), (r"3 + 3", "6", False), (r"3 \times 3", "9", False), (r"3", "3", False)]:
            m = mt(e, "=", v, size=40)
            mk = tick_mark(TEAL, 0.3) if ok else cross_mark(CORAL, 0.2)
            rows.add(VGroup(m, mk).arrange(RIGHT, buff=0.3))
        rows.arrange(RIGHT, buff=0.7).move_to([0, -1.1, 0])
        for k, rr in enumerate(rows):
            lab = tx("(" + "ABCD"[k] + ")", 22, MUTED).next_to(rr, UP, buff=0.15)
            self.play(FadeIn(rr), FadeIn(lab), run_time=0.45)
        a2 = chip("(A)  P(x) = x − 3", TEAL, 32).move_to([0, -2.5, 0])
        self.play(GrowFromCenter(a2), run_time=0.5)
        self.finish()


# ------------------------------------------------------------------ S11 maximum zeroes
class S11(Base):
    sid = "s11"

    def construct(self):
        self.backdrop()
        h = tx("Maximum number of zeroes", 40, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        r1 = VGroup(exam_badge("Model Paper 4 · Q1 · MCQ", color=LAV),
                    T_(r"The maximum number of zeroes of a quadratic polynomial is", 32),
                    T_(r"(A) $4$ \quad (B) $1$ \quad (C) $2$ \quad (D) $3$", 32)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        r1.move_to([-0.8, 1.3, 0])
        a1 = chip("(C)  2", TEAL, 30).next_to(r1, RIGHT, buff=0.5)
        self.play(FadeIn(r1, shift=RIGHT * 0.2), run_time=0.8)
        self.play(GrowFromCenter(a1), run_time=0.5)
        self.at(2)
        r2 = VGroup(exam_badge("Model Paper 2 · Q12 · 1 mark", color=LAV),
                    T_(r"What is the maximum number of zeroes can a cubic polynomial have?", 32)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        r2.move_to([-0.8, -0.5, 0])
        a2 = chip("3", TEAL, 30).next_to(r2, RIGHT, buff=0.5)
        self.play(FadeIn(r2, shift=RIGHT * 0.2), run_time=0.8)
        self.play(GrowFromCenter(a2), run_time=0.5)
        self.at(3)
        r = boxed(T_(r"maximum zeroes \,=\, degree", 44), AMBER).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(r, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S12 practice
class S12(Base):
    sid = "s12"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [(r"Where does the graph of $y = 2x - 8$ meet the $x$-axis?", "put y = 0"),
                 (r"A graph cuts the $x$-axis at $-3$, $0$ and $2$. How many zeroes? Which?", "read the x-values"),
                 (r"A parabola lies completely above the $x$-axis. How many zeroes?", "Case (iii)"),
                 (r"Can a quadratic polynomial have $3$ zeroes? Why?", "max = degree"),
                 (r"A graph crosses the $x$-axis at $-2$ and touches it at $1$. Zeroes?", "touching counts")]
        ys = [1.7, 0.7, -0.3, -1.3, -2.3]
        for k, ((q, hint), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            row = VGroup(chip(str(k + 1), TEAL, 22), T_(q, 32),
                         VGroup(chip("Hint", AMBER, 16), tx(hint, 20, AMBER)).arrange(RIGHT, buff=0.15)).arrange(RIGHT, buff=0.35)
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
            row.move_to([0, y, 0]).to_edge(LEFT, buff=0.7)
            self.play(FadeIn(row, shift=RIGHT * 0.3), run_time=0.7)
        src = tx("ACE practice", 18, MUTED).to_edge(DOWN, buff=0.3)
        self.add(src)
        self.finish()


# ------------------------------------------------------------------ S13 recap
class S13(Base):
    sid = "s13"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [(r"Zeroes = $x$-coordinates where the graph meets the $x$-axis.", TEAL),
               (r"Count every crossing and every touch. Ignore turns and the $y$-axis.", AMBER),
               (r"Linear: exactly 1 \;·\; quadratic: at most 2 \;·\; cubic: at most 3 \;·\; degree $n$: at most $n$", LAV)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, T_(s, 34)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.6, 0])
        if rows.width > 12.8:
            rows.scale_to_fit_width(12.8)
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Zeroes and Coefficients", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.1, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
