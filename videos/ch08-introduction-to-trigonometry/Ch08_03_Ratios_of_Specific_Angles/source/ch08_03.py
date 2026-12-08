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




# ---------- geometry helpers ----------
def P(x, y):
    return np.array([x, y, 0.0])


def lab(s, p, d, color=INK, size=30, buff=0.12):
    return mt(s, size=size, color=color).next_to(p, d, buff=buff)


def seg(p, q, color=INK, sw=4):
    return Line(p, q, color=color, stroke_width=sw)


def parmark(p, q, color=AMBER, n=1, at=0.5):
    u = (q - p) / np.linalg.norm(q - p)
    v = np.array([-u[1], u[0], 0])
    g = VGroup()
    mid = p + (q - p) * at
    for k in range(n):
        c = mid + u * (k - (n - 1) / 2) * 0.18
        g.add(VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(
            [c - u * 0.1 + v * 0.11, c + u * 0.06, c - u * 0.1 - v * 0.11]))
    return g


def side_lab(s, p, q, color=INK, size=28, off=0.32, flip=False):
    u = (q - p) / np.linalg.norm(q - p)
    v = np.array([-u[1], u[0], 0])
    if flip:
        v = -v
    return mt(s, size=size, color=color).move_to((p + q) / 2 + v * off)


def dot(p, color=INK):
    return Dot(p, radius=0.06, color=color)


def ans_left(s, y=-3.15, color=TEAL, size=28):
    a = VGroup(tick_mark(TEAL, 0.26), chip(s, color, size)).arrange(RIGHT, buff=0.3)
    return a.align_to([-6.2, 0, 0], LEFT).set_y(y)


def mcq(self, q, opts, badge, y=2.0, size=30, color=CORAL):
    lines = (q if isinstance(q, list) else [q]) + opts
    return story(self, lines, badge, y=y, size=size, color=color)


def photo(w, h, color=SKY):
    fr = Rectangle(width=w, height=h, stroke_color=INK, stroke_width=3, fill_color=PANEL2, fill_opacity=1)
    s = w / 2
    mtn = Polygon([-0.9 * s, -0.5 * h, 0], [-0.25 * s, 0.15 * h, 0], [0.1 * s, -0.15 * h, 0], [0.45 * s, 0.25 * h, 0],
                  [0.95 * s, -0.5 * h, 0], stroke_width=0, fill_color=color, fill_opacity=0.9)
    sun = Circle(radius=0.12 * h, stroke_width=0, fill_color=AMBER, fill_opacity=1).move_to([-0.5 * s, 0.28 * h, 0])
    g = VGroup(fr, mtn, sun)
    return g


def eq_tri(c, r, color):
    return RegularPolygon(3, radius=r, stroke_color=color, stroke_width=4).move_to(c)


class Plane:
    """simple coordinate plane: grid, axes, tick labels"""
    def __init__(self, xmin, xmax, ymin, ymax, unit=0.5, center=(3.6, -0.8), step=1, lstep=None, labels=True, lsize=18):
        self.u = unit
        cx = (xmin + xmax) / 2
        cy = (ymin + ymax) / 2
        self.o = P(center[0] - cx * unit, center[1] - cy * unit)
        lstep = lstep or step
        g = VGroup()
        for x in np.arange(xmin, xmax + 1e-6, step):
            g.add(Line(self.c(x, ymin), self.c(x, ymax), color="#26305E", stroke_width=1.2))
        for y in np.arange(ymin, ymax + 1e-6, step):
            g.add(Line(self.c(xmin, y), self.c(xmax, y), color="#26305E", stroke_width=1.2))
        ax = VGroup(Arrow(self.c(xmin - 0.4 * step, 0), self.c(xmax + 0.6 * step, 0), buff=0, color=MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.03, tip_length=0.15),
                    Arrow(self.c(0, ymin - 0.4 * step), self.c(0, ymax + 0.6 * step), buff=0, color=MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.03, tip_length=0.15))
        lab_ = VGroup(mt("x", size=24, color=MUTED).next_to(self.c(xmax + 0.6 * step, 0), DOWN, buff=0.1),
                      mt("y", size=24, color=MUTED).next_to(self.c(0, ymax + 0.6 * step), LEFT, buff=0.1))
        nums = VGroup()
        if labels:
            for x in np.arange(xmin, xmax + 1e-6, lstep):
                if abs(x) > 1e-6:
                    nums.add(mt(f"{x:g}", size=lsize, color=MUTED).next_to(self.c(x, 0), DOWN, buff=0.08))
            for y in np.arange(ymin, ymax + 1e-6, lstep):
                if abs(y) > 1e-6:
                    nums.add(mt(f"{y:g}", size=lsize, color=MUTED).next_to(self.c(0, y), LEFT, buff=0.08))
            nums.add(mt("O", size=lsize, color=MUTED).next_to(self.c(0, 0), DL, buff=0.05))
        self.grid, self.axes, self.nums = g, VGroup(ax, lab_), nums
        self.all = VGroup(g, self.axes, nums)

    def c(self, x, y):
        return self.o + P(x * self.u, y * self.u)

    def pt(self, x, y, name=None, color=AMBER, d=UR, size=26):
        p = self.c(x, y)
        g = VGroup(Dot(p, radius=0.07, color=color))
        if name:
            g.add(mt(name, size=size, color=color).next_to(p, d, buff=0.1))
        return g


def legs(pl, a, b, ca=TEAL, cb=LAV, la=None, lb=None, size=24):
    """right-angle legs from point a=(x1,y1) to b=(x2,y2): horizontal then vertical"""
    A_, T_p, B_ = pl.c(*a), pl.c(b[0], a[1]), pl.c(*b)
    g = VGroup(DashedLine(A_, T_p, color=ca, stroke_width=3), DashedLine(T_p, B_, color=cb, stroke_width=3))
    if la:
        g.add(mt(la, size=size, color=ca).next_to((A_ + T_p) / 2, DOWN if b[1] >= a[1] else UP, buff=0.1))
    if lb:
        g.add(mt(lb, size=size, color=cb).next_to((T_p + B_) / 2, RIGHT if b[0] >= a[0] else LEFT, buff=0.1))
    return g


def work(self, lines, x=-6.2, y=1.0, size=36, color=INK, rt=0.85, buff=0.3):
    g = col(lines, x, y, size=size, color=color, buff=buff)
    write_lines(self, g, rt)
    return g


def plot_pts(self, pl, pts, color=AMBER, rt=0.6):
    g = VGroup(*[pl.pt(x, y, n, color, d) for x, y, n, d in pts])
    self.play(LaggedStart(*[FadeIn(m, scale=1.5) for m in g], lag_ratio=0.25), run_time=rt)
    return g


SF = r"\left(\frac{m_1x_2 + m_2x_1}{m_1 + m_2},\ \frac{m_1y_2 + m_2y_1}{m_1 + m_2}\right)"


def qline(self, badge, text, color=CORAL, size=30):
    b = exam_badge(badge, color=color).align_to([-6.2, 0, 0], LEFT).set_y(2.5)
    q = T_(text, size).align_to([-6.2, 0, 0], LEFT).set_y(1.95)
    if q.width > 12.8:
        q.scale_to_fit_width(12.8).align_to([-6.2, 0, 0], LEFT)
    self.play(FadeIn(b), Write(q), run_time=0.9)
    return VGroup(b, q)


def seg_split(A, B, m1, m2, ca=TEAL, cb=AMBER):
    Pp = A + (B - A) * m1 / (m1 + m2)
    return VGroup(Line(A, Pp, color=ca, stroke_width=7), Line(Pp, B, color=cb, stroke_width=7),
                  Dot(A, radius=0.08), Dot(B, radius=0.08), Dot(Pp, radius=0.1, color=INK)), Pp


MF = r"\left(\frac{x_1 + x_2}{2},\ \frac{y_1 + y_2}{2}\right)"


def ang_arc(V, P1, P2, color=AMBER, r=0.55, label=None, size=30, lbuff=0.32):
    """arc at vertex V between rays V->P1 and V->P2 (smaller angle)"""
    a1 = np.arctan2(*(P1 - V)[1::-1])
    a2 = np.arctan2(*(P2 - V)[1::-1])
    d = (a2 - a1 + PI) % TAU - PI
    arc = Arc(radius=r, start_angle=a1, angle=d, arc_center=V, color=color, stroke_width=4)
    g = VGroup(arc)
    if label:
        mid = a1 + d / 2
        g.add(mt(label, size=size, color=color).move_to(V + (r + lbuff) * np.array([np.cos(mid), np.sin(mid), 0])))
    return g


def rmark(B, A, C, s=0.25, color=INK):
    u = (A - B) / np.linalg.norm(A - B) * s
    v = (C - B) / np.linalg.norm(C - B) * s
    return VMobject(color=color, stroke_width=3).set_points_as_corners([B + u, B + u + v, B + v])


def rtri(A, B, C, names=("A", "B", "C"), color=TEAL, size=32, fill=0.12, dirs=None):
    """right triangle, right angle at B"""
    tri = Polygon(A, B, C, stroke_color=color, stroke_width=4, fill_color=color, fill_opacity=fill)
    cen = (A + B + C) / 3
    labs = VGroup()
    for nm, p, i in zip(names, (A, B, C), range(3)):
        if not nm:
            continue
        d = dirs[i] if dirs else (p - cen) / np.linalg.norm(p - cen)
        labs.add(mt(nm, size=size).next_to(p, d, buff=0.12))
    return VGroup(tri, rmark(B, A, C), labs)


def sl(s, p, q, color=INK, size=30, inside=None, off=0.3):
    """side label at midpoint of pq, pushed away from point `inside`"""
    m = (p + q) / 2
    d = q - p
    nrm = np.array([-d[1], d[0], 0]) / np.linalg.norm(d)
    if inside is not None and np.dot(nrm, inside - m) > 0:
        nrm = -nrm
    return mt(s, size=size, color=color).move_to(m + nrm * off)


def ratio_line(name, num, den, cn=AMBER, size=40):
    return mt(rf"\{name} A = \frac{{\text{{{num}}}}}{{\text{{{den}}}}}", size=size)


def tri_fig(names, ab, bc, ac, ang=None, A=P(1.6, 1.4), B=P(1.6, -2.4), C=P(5.6, -2.4), color=TEAL):
    """right angle at B (vertical AB, horizontal BC). ang = (vertex idx 0 or 2, label)"""
    t = rtri(A, B, C, names=names, dirs=[UP, DL, DR], color=color)
    L = VGroup()
    for s, p, q, o in [(ab, A, B, C), (bc, B, C, A), (ac, A, C, B)]:
        if s:
            L.add(sl(s, p, q, INK, 30, o, 0.45 if q is C and p is A else 0.4))
    g = VGroup(t, L)
    if ang:
        i, lb = ang
        V, p1, p2 = [(A, B, C), None, (C, A, B)][i]
        g.add(ang_arc(V, p1, p2, AMBER, 0.6, lb, 30, 0.3))
    return g


def show_fig(self, f, rt=0.9):
    self.play(Create(f[0][0]), FadeIn(f[0][1:]), *[FadeIn(m) for m in f[1:]], run_time=rt)


TBL = [["A", "0^\\circ", "30^\\circ", "45^\\circ", "60^\\circ", "90^\\circ"],
       ["\\sin A", "0", "\\frac{1}{2}", "\\frac{1}{\\sqrt{2}}", "\\frac{\\sqrt{3}}{2}", "1"],
       ["\\cos A", "1", "\\frac{\\sqrt{3}}{2}", "\\frac{1}{\\sqrt{2}}", "\\frac{1}{2}", "0"],
       ["\\tan A", "0", "\\frac{1}{\\sqrt{3}}", "1", "\\sqrt{3}", "\\text{n.d.}"],
       ["\\operatorname{cosec} A", "\\text{n.d.}", "2", "\\sqrt{2}", "\\frac{2}{\\sqrt{3}}", "1"],
       ["\\sec A", "1", "\\frac{2}{\\sqrt{3}}", "\\sqrt{2}", "2", "\\text{n.d.}"],
       ["\\cot A", "\\text{n.d.}", "\\sqrt{3}", "1", "\\frac{1}{\\sqrt{3}}", "0"]]


def table(rows=TBL, x0=-5.2, y0=2.5, cw=(2.2, 1.6, 1.6, 1.6, 1.6, 1.6), rh=0.78, size=32):
    cells = VGroup()
    xs = [x0 + sum(cw[:j]) + cw[j] / 2 for j in range(len(cw))]
    for i, r in enumerate(rows):
        row = VGroup()
        for j, s in enumerate(r):
            c = AMBER if i == 0 else (TEAL if j == 0 else INK)
            row.add(mt(s, size=size, color=c).move_to([xs[j], y0 - i * rh, 0]))
        cells.add(row)
    W = sum(cw)
    lines = VGroup(Line([x0, y0 - rh / 2, 0], [x0 + W, y0 - rh / 2, 0], color=MUTED, stroke_width=2),
                   Line([x0 + cw[0], y0 + rh / 2, 0], [x0 + cw[0], y0 - (len(rows) - 0.5) * rh, 0], color=MUTED, stroke_width=2))
    return cells, lines


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        angs = VGroup(*[mt(s, size=60, color=c) for s, c in zip(["0^\\circ", "30^\\circ", "45^\\circ", "60^\\circ", "90^\\circ"], [SKY, TEAL, AMBER, LAV, CORAL])]).arrange(RIGHT, buff=0.8).move_to([0, 0.8, 0])
        self.play(LaggedStart(*[FadeIn(m, scale=1.3) for m in angs], lag_ratio=0.2), run_time=1.2)
        c = chip("used in 9 of 12 SSLC papers", TEAL, 30).move_to([0, -0.8, 0])
        self.play(FadeIn(c, scale=0.85), run_time=0.6)
        self.at(1)
        self.clear_stage(0.6)
        t = tx("Introduction to Trigonometry", 64, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Ratios of 0°, 30°, 45°, 60° and 90°", 44, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 8  ·  Video 3", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        A, B, C = P(-5.4, -2.6), P(-1.4, -2.6), P(-1.4, 1.4)
        t = rtri(A, B, C, dirs=[LEFT, DR, UR])
        self.play(Create(t[0]), FadeIn(t[1:]), run_time=0.8)
        a1 = ang_arc(A, B, C, AMBER, 0.8, r"45^\circ", 26, 0.45)
        a2 = ang_arc(C, A, B, AMBER, 0.6, r"45^\circ", 26, 0.45)
        self.play(FadeIn(a1), FadeIn(a2), FadeIn(sl("a", A, B, SKY, 34, C, 0.35)), FadeIn(sl("a", B, C, CORAL, 34, A, 0.35)), run_time=0.7)
        self.at(1)
        self.play(FadeIn(sl(r"a\sqrt{2}", A, C, LAV, 34, B, 0.5)), run_time=0.5)
        e = work(self, [r"AC^2 = a^2 + a^2 = 2a^2"], x=0.6, y=1.6, size=36)
        self.at(2)
        g = work(self, [r"\sin 45^\circ = \frac{a}{a\sqrt{2}} = \frac{1}{\sqrt{2}}", r"\cos 45^\circ = \frac{1}{\sqrt{2}}", r"\tan 45^\circ = \frac{a}{a} = 1"], x=0.6, y=0.6, size=36, color=TEAL)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        A, B, C = P(-3.4, 1.9), P(-5.6, -2.0), P(-1.2, -2.0)
        D = (B + C) / 2
        eq = Polygon(A, B, C, stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.1)
        labs = VGroup(mt("A", size=30).next_to(A, UP, buff=0.1), mt("B", size=30).next_to(B, DL, buff=0.1), mt("C", size=30).next_to(C, DR, buff=0.1))
        self.play(Create(eq), FadeIn(labs), run_time=0.8)
        s2 = VGroup(sl("2a", A, B, INK, 30, C, 0.35), sl("2a", A, C, INK, 30, B, 0.35))
        self.play(FadeIn(s2), run_time=0.4)
        ad = DashedLine(A, D, color=AMBER, stroke_width=3)
        self.play(Create(ad), FadeIn(mt("D", size=30).next_to(D, DOWN, buff=0.12)), FadeIn(rmark(D, A, C)), run_time=0.6)
        self.at(1)
        half = Polygon(A, B, D, stroke_width=0, fill_color=AMBER, fill_opacity=0.25)
        self.play(FadeIn(half), FadeIn(sl("a", B, D, SKY, 30, A, 0.3)), run_time=0.5)
        self.play(FadeIn(ang_arc(A, B, D, LAV, 0.7, r"30^\circ", 24, 0.4)), FadeIn(ang_arc(B, D, A, CORAL, 0.5, r"60^\circ", 24, 0.4)), run_time=0.5)
        e = work(self, [r"AD = \sqrt{4a^2 - a^2} = a\sqrt{3}"], x=0.4, y=2.2, size=34)
        self.play(FadeIn(mt(r"a\sqrt{3}", size=28, color=AMBER).next_to(ad, RIGHT, buff=0.1).shift(UP * 0.3)), run_time=0.4)
        self.at(2)
        g = work(self, [r"\sin 30^\circ = \tfrac{1}{2},\ \cos 30^\circ = \tfrac{\sqrt{3}}{2},\ \tan 30^\circ = \tfrac{1}{\sqrt{3}}"], x=0.4, y=0.9, size=34, color=LAV)
        self.at(3)
        g2 = work(self, [r"\sin 60^\circ = \tfrac{\sqrt{3}}{2},\ \cos 60^\circ = \tfrac{1}{2},\ \tan 60^\circ = \sqrt{3}"], x=0.4, y=-0.3, size=34, color=CORAL)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        A, B = P(-5.6, -2.4), P(-0.6, -2.4)
        h = ValueTracker(2.6)
        tri = always_redraw(lambda: Polygon(A, B, B + UP * h.get_value(), stroke_color=TEAL, stroke_width=4, fill_color=TEAL, fill_opacity=0.12))
        cl = always_redraw(lambda: mt("C", size=28).next_to(B + UP * h.get_value(), UR, buff=0.08))
        labs = VGroup(mt("A", size=28).next_to(A, LEFT, buff=0.1), mt("B", size=28).next_to(B, DR, buff=0.08))
        self.add(tri, cl, labs)
        self.play(h.animate.set_value(0.05), run_time=2.5)
        e = work(self, [r"\sin 0^\circ = 0,\quad \cos 0^\circ = 1"], x=0.6, y=1.8, size=38, color=SKY)
        self.at(1)
        self.remove(tri, cl, labs)
        B2, C2 = P(-2.6, -2.4), P(-0.6, -2.4)
        w = ValueTracker(3.2)
        tri2 = always_redraw(lambda: Polygon(B2 + LEFT * w.get_value(), B2, B2 + UP * 3.0, stroke_color=LAV, stroke_width=4, fill_color=LAV, fill_opacity=0.12))
        self.add(tri2)
        self.play(w.animate.set_value(0.05), run_time=2.5)
        g = work(self, [r"\sin 90^\circ = 1,\quad \cos 90^\circ = 0"], x=0.6, y=0.6, size=38, color=CORAL)
        self.at(2)
        g2 = work(self, [r"\tan 90^\circ,\ \cot 0^\circ:\ \text{not defined}"], x=0.6, y=-0.6, size=36, color=AMBER)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        cells, lines = table(y0=2.4, rh=0.8, size=30)
        self.play(FadeIn(lines), FadeIn(cells[0]), run_time=0.5)
        self.play(FadeIn(cells[1]), run_time=0.6)
        hint = mt(r"\frac{\sqrt{0}}{2},\ \frac{\sqrt{1}}{2},\ \frac{\sqrt{2}}{2},\ \frac{\sqrt{3}}{2},\ \frac{\sqrt{4}}{2}", size=30, color=AMBER).move_to([0.5, -3.1, 0])
        self.play(FadeIn(SurroundingRectangle(cells[1], color=AMBER, buff=0.08)), Write(hint), run_time=1.0)
        self.at(1)
        self.play(FadeIn(cells[2]), run_time=0.6)
        self.play(FadeIn(cells[3]), run_time=0.6)
        self.at(2)
        self.play(FadeOut(hint), LaggedStart(*[FadeIn(cells[i]) for i in (4, 5, 6)], lag_ratio=0.3), run_time=1.2)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2024 · Q16 · 1 mark").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = T_(r"Find the value of $\theta$ in the figure.", 32).align_to([-6.2, 0, 0], LEFT).set_y(1.9)
        A, B, C = P(2.4, 0.6), P(2.4, -1.6), P(6.2, -1.6)
        t = rtri(A, B, C, dirs=[UP, DL, DR])
        L = VGroup(sl("1", A, B, INK, 30, C, 0.3), sl(r"\sqrt{3}", B, C, INK, 30, A, 0.35), sl("2", A, C, INK, 30, B, 0.35), ang_arc(C, A, B, AMBER, 0.7, r"\theta", 28, 0.3))
        self.play(FadeIn(b), Write(q), Create(t[0]), FadeIn(t[1:]), FadeIn(L), run_time=1.0)
        self.at(1)
        g = work(self, [r"\sin\theta = \frac{AB}{AC} = \frac{1}{2} = \sin 30^\circ"], y=1.0, size=36)
        a = chip("θ = 30°", TEAL, 26).next_to(g, DOWN, buff=0.25, aligned_edge=LEFT)
        self.play(FadeIn(a), run_time=0.4)
        self.at(2)
        b2 = exam_badge("Textbook Example 7 · p.14", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(-1.2)
        g2 = mt(r"PQ = 3,\ PR = 6:\ \sin R = \tfrac{3}{6} = \tfrac{1}{2}", size=34).align_to([-6.2, 0, 0], LEFT).set_y(-1.9)
        self.play(FadeIn(b2), Write(g2), run_time=0.8)
        a2 = ans_left("∠R = 30°,  ∠P = 60°", y=-2.75, size=26)
        self.play(FadeIn(a2), run_time=0.4)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 6 · p.13", r"$\triangle ABC$, right-angled at $B$, $AB = 5$ cm, $\angle ACB = 30^\circ$. Find $BC$ and $AC$.", LAV)
        A, B, C = P(2.6, 1.3), P(2.6, -0.7), P(6.0, -0.7)
        t = rtri(A, B, C, dirs=[UP, DL, DR])
        L = VGroup(sl("5", A, B, CORAL, 30, C, 0.3), ang_arc(C, A, B, AMBER, 0.8, r"30^\circ", 24, 0.45))
        self.play(Create(t[0]), FadeIn(t[1:]), FadeIn(L), run_time=0.8)
        self.at(1)
        g = work(self, [r"\tan 30^\circ = \frac{AB}{BC}:\ \frac{1}{\sqrt{3}} = \frac{5}{BC} \Rightarrow BC = 5\sqrt{3}", r"\sin 30^\circ = \frac{AB}{AC}:\ \frac{1}{2} = \frac{5}{AC} \Rightarrow AC = 10"], y=1.1, size=32)
        self.at(2)
        b2 = exam_badge("SSLC 2015 · Q8 · 1 mark").align_to([-6.2, 0, 0], LEFT).set_y(-1.3)
        g2 = mt(r"BC = \sqrt{300},\ \angle C = 30^\circ:\ AB = \sqrt{300}\times\tfrac{1}{\sqrt{3}} = \sqrt{100} = 10\text{ m}", size=32).align_to([-6.2, 0, 0], LEFT).set_y(-2.0)
        self.play(FadeIn(b2), Write(g2), run_time=0.9)
        a = ans_left("(A) 10 m", y=-2.85, size=26)
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2016 · Q22 · 2 marks").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        g = mt(r"\sqrt{3}\tan\theta = 1 \Rightarrow \tan\theta = \tfrac{1}{\sqrt{3}} \Rightarrow \theta = 30^\circ;\quad \sin 3\theta = \sin 90^\circ = 1", size=34).align_to([-6.2, 0, 0], LEFT).set_y(1.85)
        self.play(FadeIn(b), Write(g), run_time=1.2)
        self.at(1)
        b2 = exam_badge("SSLC 2019 · Q27 OR · 2 marks").align_to([-6.2, 0, 0], LEFT).set_y(0.9)
        g2 = mt(r"\sin 3\theta + \cos 2\theta = \sin 90^\circ + \cos 60^\circ = 1 + \tfrac{1}{2} = \tfrac{3}{2}", size=34).align_to([-6.2, 0, 0], LEFT).set_y(0.25)
        self.play(FadeIn(b2), Write(g2), run_time=1.0)
        self.at(2)
        b3 = exam_badge("Textbook Example 8 · p.14", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(-0.7)
        g3 = col([r"\sin(A - B) = \tfrac{1}{2} \Rightarrow A - B = 30^\circ", r"\cos(A + B) = \tfrac{1}{2} \Rightarrow A + B = 60^\circ"], -6.2, -1.35, size=34)
        self.play(FadeIn(b3), run_time=0.3)
        write_lines(self, g3, 0.8)
        a = ans_left("A = 45°,  B = 15°", y=-3.2)
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        tips = VGroup(chip("45°: half a square  (a, a, a√2)", AMBER, 30),
                      chip("30°, 60°: half an equilateral triangle  (a, a√3, 2a)", LAV, 30),
                      chip("read the table both ways: value → angle", TEAL, 30)).arrange(DOWN, buff=0.4).move_to([0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tips], lag_ratio=0.4), run_time=1.5)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 8.2 Q3: $\tan(A + B) = \sqrt{3}$, $\tan(A - B) = \frac{1}{\sqrt{3}}$, $A > B$. Find $A$ and $B$.",
               r"2. Ex 8.2 Q2 (iii): $\sin 2A = 2\sin A$ is true when $A$ = (A) $0^\circ$ (B) $30^\circ$ (C) $45^\circ$ (D) $60^\circ$",
               r"3. Ex 8.2 Q2 (i): $\frac{2\tan 30^\circ}{1 + \tan^2 30^\circ}$ = (A) $\sin 60^\circ$ (B) $\cos 60^\circ$ (C) $\tan 60^\circ$ (D) $\sin 30^\circ$",
               r"4. SSLC 2021 Q16: $AB = 1$, $BC = \sqrt{3}$, $AC = 2$, $\angle B = 90^\circ$, $\theta$ at $C$. Find $\sin\theta$."]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: evaluating expressions with these values", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
