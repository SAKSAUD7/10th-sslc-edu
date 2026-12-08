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


def mini_table(x=4.3, y=0.2, size=24):
    rows = [r[:5] for r in TBL[:4]]
    cells, lines = table(rows, x0=x - 3.0, y0=y + 1.0, cw=(1.4, 1.0, 1.15, 1.15, 1.15), rh=0.82, size=size)
    return VGroup(lines, cells)


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        steps = VGroup(chip("1  write each value", TEAL, 34), chip("2  substitute", AMBER, 34), chip("3  simplify", LAV, 34)).arrange(RIGHT, buff=0.5).move_to([0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in steps], lag_ratio=0.4), run_time=1.5)
        self.at(1)
        self.clear_stage(0.6)
        t = tx("Introduction to Trigonometry", 64, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Evaluating Expressions with Standard Angles", 40, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 8  ·  Video 4", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


def row(self, badge, expr, y, color=CORAL, ans=None, size=36):
    b = exam_badge(badge, color=color).align_to([-6.2, 0, 0], LEFT).set_y(y + 0.55)
    e = mt(expr, size=size).align_to([-6.2, 0, 0], LEFT).set_y(y - 0.15)
    g = VGroup(b, e)
    self.play(FadeIn(b), Write(e), run_time=1.0)
    if ans:
        a = chip(ans, TEAL, 24).next_to(e, RIGHT, buff=0.35)
        self.play(FadeIn(a), run_time=0.3)
        g.add(a)
    return g


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        row(self, "SSLC 2020 · Q11 · 1 mark", r"\tan 45^\circ + \cot 45^\circ = 1 + 1 = 2", 2.0)
        self.at(1)
        row(self, "SSLC 2021 · Q17 · 1 mark", r"\sin 30^\circ + \cos 60^\circ - \tan 45^\circ = \tfrac{1}{2} + \tfrac{1}{2} - 1 = 0", 0.3, ans="(D) 0")
        self.at(2)
        row(self, "SSLC 2022 · Q4 · 1 mark", r"\cos(90^\circ - 30^\circ) = \cos 60^\circ = \tfrac{1}{2}", -1.4, ans="(B) 1/2")
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2024 · Q21 OR · 2 marks", r"Prove that $\dfrac{\sin 30^\circ + \cos 60^\circ}{\operatorname{cosec} 30^\circ - \cot 45^\circ} = \sin 90^\circ$.")
        mt_ = mini_table()
        self.play(FadeIn(mt_), run_time=0.6)
        self.at(1)
        g = work(self, [r"\text{LHS} = \frac{\tfrac{1}{2} + \tfrac{1}{2}}{2 - 1} = \frac{1}{1} = 1", r"\text{RHS} = \sin 90^\circ = 1"], y=0.9, size=36)
        a = ans_left("LHS = RHS")
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        b = exam_badge("Textbook Exercise 8.2 · Q1 (i), (ii)", color=LAV).align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = mt(r"\text{(i)}\ \sin 60^\circ\cos 30^\circ + \sin 30^\circ\cos 60^\circ", size=36).align_to([-6.2, 0, 0], LEFT).set_y(1.8)
        self.play(FadeIn(b), Write(q), run_time=0.9)
        self.at(1)
        g = work(self, [r"= \frac{\sqrt{3}}{2}\cdot\frac{\sqrt{3}}{2} + \frac{1}{2}\cdot\frac{1}{2} = \frac{3}{4} + \frac{1}{4} = 1"], y=1.0, size=36, color=TEAL)
        self.at(2)
        q2 = mt(r"\text{(ii)}\ 2\tan^2 45^\circ + \cos^2 30^\circ - \sin^2 60^\circ", size=36).align_to([-6.2, 0, 0], LEFT).set_y(-0.5)
        self.play(Write(q2), run_time=0.7)
        g2 = work(self, [r"= 2(1)^2 + \left(\tfrac{\sqrt{3}}{2}\right)^2 - \left(\tfrac{\sqrt{3}}{2}\right)^2 = 2 + \tfrac{3}{4} - \tfrac{3}{4} = 2"], y=-1.3, size=36, color=TEAL)
        c = chip("square the value, not the angle", AMBER, 24).align_to([-6.2, 0, 0], LEFT).set_y(-2.7)
        self.play(FadeIn(c), run_time=0.4)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2016 · Q34 OR · 3 marks", r"If $A = 60^\circ$, $B = 30^\circ$, verify that $\cos(A + B) = \cos A\cos B - \sin A\sin B$.")
        self.at(1)
        g = work(self, [r"\text{LHS} = \cos 90^\circ = 0"], y=1.1, size=38)
        self.at(2)
        g2 = work(self, [r"\text{RHS} = \tfrac{1}{2}\cdot\tfrac{\sqrt{3}}{2} - \tfrac{\sqrt{3}}{2}\cdot\tfrac{1}{2} = \tfrac{\sqrt{3}}{4} - \tfrac{\sqrt{3}}{4} = 0"], y=g.get_bottom()[1] - 0.4, size=38)
        a = ans_left("LHS = RHS = 0,  verified")
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2025 · Q27 OR · 3 marks  =  Ex 8.2 Q1 (v)").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = mt(r"\frac{5\cos^2 60^\circ + 4\sec^2 30^\circ - \tan^2 45^\circ}{\sin^2 30^\circ + \cos^2 30^\circ}", size=40).align_to([-6.2, 0, 0], LEFT).set_y(1.5)
        self.play(FadeIn(b), Write(q), run_time=1.1)
        self.at(1)
        g = work(self, [r"5\cdot\tfrac{1}{4} = \tfrac{5}{4},\quad 4\cdot\tfrac{4}{3} = \tfrac{16}{3},\quad \tan^2 45^\circ = 1"], y=0.4, size=36)
        self.at(2)
        g2 = work(self, [r"\text{num} = \frac{15 + 64 - 12}{12} = \frac{67}{12},\quad \text{den} = \tfrac{1}{4} + \tfrac{3}{4} = 1"], y=g.get_bottom()[1] - 0.35, size=36)
        a = ans_left("67/12")
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2026 · Q29 OR · 3 marks").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = mt(r"\frac{\sec 60^\circ}{\cot 45^\circ} - \frac{2\sin 90^\circ}{\cos 0^\circ} + \frac{\tan 45^\circ}{\operatorname{cosec} 30^\circ} = \sin^2 45^\circ\,(\operatorname{cosec}^2 45^\circ - \sec^2 0^\circ)", size=34).align_to([-6.2, 0, 0], LEFT).set_y(1.6)
        if q.width > 12.6:
            q.scale_to_fit_width(12.6).align_to([-6.2, 0, 0], LEFT)
        self.play(FadeIn(b), Write(q), run_time=1.3)
        self.at(1)
        g = work(self, [r"\text{LHS} = \frac{2}{1} - \frac{2(1)}{1} + \frac{1}{2} = \frac{1}{2}"], y=0.5, size=38)
        self.at(2)
        g2 = work(self, [r"\text{RHS} = \frac{1}{2}\,(2 - 1) = \frac{1}{2}"], y=g.get_bottom()[1] - 0.4, size=38)
        a = ans_left("LHS = RHS")
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        tips = VGroup(chip("write every value first", TEAL, 30), chip("square the value, not the angle", AMBER, 30),
                      chip("work LHS and RHS separately", LAV, 30)).arrange(DOWN, buff=0.4).move_to([0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tips], lag_ratio=0.4), run_time=1.5)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 8.2 Q1 (iii): $\dfrac{\cos 45^\circ}{\sec 30^\circ + \operatorname{cosec} 30^\circ}$",
               r"2. Ex 8.2 Q1 (iv): $\dfrac{\sin 30^\circ + \tan 45^\circ - \operatorname{cosec} 60^\circ}{\sec 30^\circ + \cos 60^\circ + \cot 45^\circ}$",
               r"3. Ex 8.2 Q2 (ii): $\dfrac{1 - \tan^2 45^\circ}{1 + \tan^2 45^\circ}$ = (A) $\tan 90^\circ$ (B) 1 (C) $\sin 45^\circ$ (D) 0",
               r"4. Ex 8.2 Q2 (iv): $\dfrac{2\tan 30^\circ}{1 - \tan^2 30^\circ}$ = (A) $\cos 60^\circ$ (B) $\sin 60^\circ$ (C) $\tan 60^\circ$ (D) $\sin 30^\circ$"]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.0, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.3)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: trigonometric identities", TEAL, 28).move_to([0, -3.2, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
