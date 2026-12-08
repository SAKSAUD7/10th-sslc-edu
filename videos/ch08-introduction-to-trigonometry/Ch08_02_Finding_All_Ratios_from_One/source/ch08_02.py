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


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        c = mt(r"\tan A = \frac{4}{3}", size=64, color=AMBER).move_to([-3.5, 0.3, 0])
        self.play(Write(c), run_time=0.8)
        f = tri_fig(("A", "B", "C"), "", "", "", None, A=P(1.4, 1.8), B=P(1.4, -1.8), C=P(4.4, -1.8))
        f = rtri(P(4.4, -1.8), P(1.4, -1.8), P(1.4, 2.2), names=("A", "B", "C"), dirs=[DR, DL, UP])
        ar = Arrow(c.get_right() + RIGHT * 0.2, P(0.9, 0.3), color=MUTED, buff=0)
        self.play(GrowArrow(ar), Create(f[0]), FadeIn(f[1:]), run_time=0.9)
        six = VGroup(*[mt(s, size=34, color=TEAL) for s in [r"\sin", r"\cos", r"\operatorname{cosec}", r"\sec", r"\cot"]]).arrange(DOWN, buff=0.25).move_to([5.8, 0.2, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.2) for m in six], lag_ratio=0.2), run_time=1.0)
        self.at(1)
        self.clear_stage(0.6)
        t = tx("Introduction to Trigonometry", 64, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Finding All Ratios from One", 44, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 8  ·  Video 2", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 1 · p.6", r"Given $\tan A = \frac{4}{3}$, find the other trigonometric ratios of the angle $A$.", LAV)
        self.at(1)
        A, B, C = P(1.4, -2.6), P(5.6, -2.6), P(5.6, 1.0)
        t = rtri(A, B, C, dirs=[LEFT, DR, UR])
        aA = ang_arc(A, B, C, AMBER, 0.7, "A", 28)
        self.play(Create(t[0]), FadeIn(t[1:]), FadeIn(aA), run_time=0.8)
        l1 = sl("4k", B, C, CORAL, 32, A, 0.45)
        l2 = sl("3k", A, B, SKY, 32, C, 0.4)
        e = work(self, [r"\tan A = \frac{BC}{AB} = \frac{4}{3}"], y=1.1, size=36)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.5)
        self.at(2)
        g = work(self, [r"AC^2 = (4k)^2 + (3k)^2 = 25k^2", r"AC = 5k"], y=e.get_bottom()[1] - 0.3, size=36)
        l3 = sl("5k", A, C, LAV, 32, B, 0.45)
        self.play(FadeIn(l3), run_time=0.4)
        self.at(3)
        r = VGroup(mt(r"\sin A = \tfrac{4}{5},\quad \cos A = \tfrac{3}{5}", size=36, color=TEAL),
                   mt(r"\cot A = \tfrac{3}{4},\ \operatorname{cosec} A = \tfrac{5}{4},\ \sec A = \tfrac{5}{3}", size=36, color=AMBER)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        r.align_to([-6.2, 0, 0], LEFT).set_y(g.get_bottom()[1] - 1.0)
        self.play(Write(r[0]), run_time=0.8)
        self.play(Write(r[1]), run_time=0.9)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2015 · Q24 · 2 marks", r"If $24\tan\theta = 7$, then find (i) $\sin\theta$ (ii) $\cos\theta$.")
        self.at(1)
        A, B, C = P(1.2, -2.6), P(5.8, -2.6), P(5.8, -0.2)
        t = rtri(A, B, C, names=("", "", ""))
        aA = ang_arc(A, B, C, AMBER, 0.9, r"\theta", 30)
        self.play(Create(t[0]), FadeIn(t[1]), FadeIn(aA), run_time=0.7)
        e = work(self, [r"\tan\theta = \frac{7}{24}"], y=1.1, size=38)
        self.play(FadeIn(sl("7", B, C, CORAL, 32, A, 0.35)), FadeIn(sl("24", A, B, SKY, 32, C, 0.35)), run_time=0.5)
        self.at(2)
        g = work(self, [r"\text{hyp} = \sqrt{49 + 576} = \sqrt{625} = 25"], y=e.get_bottom()[1] - 0.35, size=36)
        self.play(FadeIn(sl("25", A, C, LAV, 32, B, 0.4)), run_time=0.4)
        g2 = work(self, [r"\sin\theta = \frac{7}{25},\qquad \cos\theta = \frac{24}{25}"], y=g.get_bottom()[1] - 0.35, size=38, color=TEAL)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2019 · Q27 · 2 marks", r"If $\sin\theta = \frac{12}{13}$, find the values of $\cos\theta$ and $\tan\theta$.")
        self.at(1)
        A, B, C = P(2.2, -2.6), P(5.2, -2.6), P(5.2, 1.0)
        t = rtri(A, B, C, names=("", "", ""))
        aA = ang_arc(A, B, C, AMBER, 0.6, r"\theta", 30)
        self.play(Create(t[0]), FadeIn(t[1]), FadeIn(aA), FadeIn(sl("12", B, C, CORAL, 32, A, 0.4)), FadeIn(sl("13", A, C, LAV, 32, B, 0.45)), run_time=0.8)
        e = work(self, [r"\text{adj} = \sqrt{169 - 144} = \sqrt{25} = 5"], y=1.1, size=36)
        self.play(FadeIn(sl("5", A, B, SKY, 32, C, 0.35)), run_time=0.4)
        self.at(2)
        g = work(self, [r"\cos\theta = \frac{5}{13},\qquad \tan\theta = \frac{12}{5}"], y=e.get_bottom()[1] - 0.35, size=38, color=TEAL)
        tr = VGroup(*[chip(s, c, 24) for s, c in [("3, 4, 5", SKY), ("5, 12, 13", TEAL), ("7, 24, 25", AMBER), ("8, 15, 17", LAV)]]).arrange(RIGHT, buff=0.25)
        tr.align_to([-6.2, 0, 0], LEFT).set_y(-1.6)
        hd = tx("common triples", 22, MUTED).next_to(tr, UP, buff=0.15, aligned_edge=LEFT)
        self.play(FadeIn(hd), LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tr], lag_ratio=0.2), run_time=1.0)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 4 · p.8", r"$\triangle ABC$, right-angled at $B$, $\tan A = 1$. Verify that $2\sin A\cos A = 1$.", LAV)
        self.at(1)
        A, B, C = P(1.8, -2.6), P(5.4, -2.6), P(5.4, 1.0)
        t = rtri(A, B, C, dirs=[LEFT, DR, UR])
        aA = ang_arc(A, B, C, AMBER, 0.7, "A", 28)
        self.play(Create(t[0]), FadeIn(t[1:]), FadeIn(aA), FadeIn(sl("k", A, B, SKY, 32, C, 0.35)), FadeIn(sl("k", B, C, CORAL, 32, A, 0.35)), run_time=0.8)
        e = work(self, [r"BC = AB = k,\quad AC = \sqrt{k^2 + k^2} = k\sqrt{2}"], y=1.1, size=36)
        self.play(FadeIn(sl(r"k\sqrt{2}", A, C, LAV, 32, B, 0.5)), run_time=0.4)
        self.at(2)
        g = work(self, [r"\sin A = \cos A = \frac{1}{\sqrt{2}}", r"2 \times \frac{1}{\sqrt{2}} \times \frac{1}{\sqrt{2}} = \frac{2}{2} = 1"], y=e.get_bottom()[1] - 0.35, size=36, color=TEAL)
        a = ans_left("verified")
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.4)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 5 · p.8", r"$\triangle OPQ$, right-angled at $P$, $OP = 7$ cm, $OQ - PQ = 1$ cm. Find $\sin Q$ and $\cos Q$.", LAV)
        O, Pp, Q = P(2.0, 0.9), P(2.0, -2.6), P(5.8, -2.6)
        t = rtri(O, Pp, Q, names=("O", "P", "Q"), dirs=[UP, DL, DR])
        aQ = ang_arc(Q, O, Pp, AMBER, 0.7, "", 28)
        self.play(Create(t[0]), FadeIn(t[1:]), FadeIn(aQ), FadeIn(sl("7", O, Pp, CORAL, 32, Q, 0.35)), run_time=0.8)
        self.at(1)
        e = work(self, [r"(1 + PQ)^2 = 7^2 + PQ^2", r"1 + 2PQ = 49"], y=1.1, size=36)
        self.at(2)
        g = work(self, [r"PQ = 24,\quad OQ = 25"], y=e.get_bottom()[1] - 0.3, size=36)
        self.play(FadeIn(sl("24", Pp, Q, SKY, 32, O, 0.35)), FadeIn(sl("25", O, Q, LAV, 32, Pp, 0.45)), run_time=0.5)
        g2 = work(self, [r"\sin Q = \frac{OP}{OQ} = \frac{7}{25},\quad \cos Q = \frac{24}{25}"], y=g.get_bottom()[1] - 0.35, size=36, color=TEAL)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 3 · p.7", r"$\triangle ACB$, right-angled at $C$, $AB = 29$, $BC = 21$, $\angle ABC = \theta$. Find $\cos^2\theta + \sin^2\theta$.", LAV)
        A, C, B = P(2.2, 0.9), P(2.2, -2.6), P(5.8, -2.6)
        t = rtri(A, C, B, names=("A", "C", "B"), dirs=[UP, DL, DR])
        aB = ang_arc(B, A, C, AMBER, 0.7, r"\theta", 28)
        self.play(Create(t[0]), FadeIn(t[1:]), FadeIn(aB), FadeIn(sl("21", C, B, SKY, 32, A, 0.35)), FadeIn(sl("29", A, B, LAV, 32, C, 0.45)), run_time=0.8)
        self.at(1)
        e = work(self, [r"AC = \sqrt{29^2 - 21^2} = \sqrt{400} = 20", r"\sin\theta = \tfrac{20}{29},\quad \cos\theta = \tfrac{21}{29}"], y=1.1, size=34)
        self.play(FadeIn(sl("20", A, C, CORAL, 32, B, 0.4)), run_time=0.4)
        self.at(2)
        g = work(self, [r"\frac{441 + 400}{841} = \frac{841}{841} = 1"], y=e.get_bottom()[1] - 0.35, size=38, color=TEAL)
        c = chip("preview: sin²θ + cos²θ = 1  (video 5)", AMBER, 24).align_to([-6.2, 0, 0], LEFT).set_y(-3.0)
        self.play(FadeIn(c, shift=UP * 0.2), run_time=0.5)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        steps = VGroup(chip("1  write the ratio as side / side", TEAL, 30),
                       chip("2  third side by Pythagoras", AMBER, 30),
                       chip("3  read off the ratios you need", LAV, 30)).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in steps], lag_ratio=0.4), run_time=1.5)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 8.1 Q3: if $\sin A = \frac{3}{4}$, calculate $\cos A$ and $\tan A$.",
               r"2. Ex 8.1 Q4: given $15\cot A = 8$, find $\sin A$ and $\sec A$.",
               r"3. Ex 8.1 Q5: given $\sec\theta = \frac{13}{12}$, calculate all other trigonometric ratios.",
               r"4. Ex 8.1 Q10: $\triangle PQR$, right-angled at $Q$, $PR + QR = 25$ cm, $PQ = 5$ cm. Find $\sin P$, $\cos P$, $\tan P$."]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: ratios of 0°, 30°, 45°, 60°, 90°", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
