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


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        G = P(-4.5, -2.5)
        tw = Rectangle(width=0.8, height=4.6, stroke_color=SKY, stroke_width=3, fill_color=SKY, fill_opacity=0.15).move_to(P(3.4, -0.2))
        top = tw.get_top()
        ground = Line(P(-6, -2.5), P(5.5, -2.5), color=MUTED, stroke_width=3)
        girl = VGroup(Circle(radius=0.16, color=INK).move_to(G + UP * 0.95), Line(G + UP * 0.8, G + UP * 0.25, color=INK), Line(G + UP * 0.25, G + LEFT * 0.15, color=INK), Line(G + UP * 0.25, G + RIGHT * 0.15, color=INK))
        self.play(Create(ground), FadeIn(tw), FadeIn(girl), run_time=0.8)
        E = G + UP * 0.95
        sight = DashedLine(E, top, color=AMBER, stroke_width=3)
        foot = P(top[0], E[1])
        hz = DashedLine(E, foot, color=MUTED, stroke_width=2)
        self.play(Create(sight), Create(hz), run_time=0.8)
        q = mt("h = ?", size=40, color=CORAL).next_to(tw, RIGHT, buff=0.3)
        self.play(FadeIn(ang_arc(E, foot, top, AMBER, 0.8)), Write(q), run_time=0.6)
        self.at(1)
        self.clear_stage(0.5)
        w = VGroup(tx("tri", 44, TEAL, BOLD), tx("+", 40, MUTED), tx("gon", 44, AMBER, BOLD), tx("+", 40, MUTED), tx("metron", 44, LAV, BOLD)).arrange(RIGHT, buff=0.3).move_to([0, 1.2, 0])
        w2 = VGroup(tx("three", 24, TEAL), tx("sides", 24, AMBER), tx("measure", 24, LAV))
        for t, s in zip(w2, [w[0], w[2], w[4]]):
            t.next_to(s, DOWN, buff=0.15)
        self.play(FadeIn(w, shift=UP * 0.2), FadeIn(w2), run_time=0.8)
        c = chip("Ch 8: 12 of 12 SSLC papers  ·  6 marks", TEAL, 30).move_to([0, -1.0, 0])
        self.play(FadeIn(c, scale=0.85), run_time=0.6)
        self.at(2)
        self.clear_stage(0.6)
        t = tx("Introduction to Trigonometry", 64, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("The Six Trigonometric Ratios", 44, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 8  ·  Video 1", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


A0, B0, C0 = P(-4.6, -2.4), P(0.4, -2.4), P(0.4, 1.4)


def base_tri():
    return rtri(A0, B0, C0, dirs=[LEFT, DR, UR])


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        t = base_tri()
        self.play(Create(t[0]), FadeIn(t[1]), FadeIn(t[2]), run_time=0.9)
        aA = ang_arc(A0, B0, C0, AMBER, 0.7, "A", 28)
        self.play(FadeIn(aA), run_time=0.4)
        self.at(1)
        o = Line(B0, C0, color=CORAL, stroke_width=8)
        h = Line(A0, C0, color=LAV, stroke_width=8)
        a = Line(A0, B0, color=SKY, stroke_width=8)
        lo = sl("opposite", B0, C0, CORAL, 30, A0, 0.95)
        lh = sl("hypotenuse", A0, C0, LAV, 30, B0, 0.9)
        la = sl("adjacent", A0, B0, SKY, 30, C0, 0.4)
        self.play(Create(o), FadeIn(lo), run_time=0.6)
        self.play(Create(h), FadeIn(lh), run_time=0.6)
        self.play(Create(a), FadeIn(la), run_time=0.6)
        hd = chip("from angle A", AMBER, 26).move_to([4.2, 1.5, 0])
        self.play(FadeIn(hd), run_time=0.3)
        self.at(2)
        aC = ang_arc(C0, A0, B0, TEAL, 0.7, "C", 28)
        lo2 = sl("opposite", A0, B0, CORAL, 30, C0, 0.4)
        la2 = sl("adjacent", B0, C0, SKY, 30, A0, 0.95)
        hd2 = chip("from angle C", TEAL, 26).move_to(hd)
        self.play(FadeOut(aA), FadeIn(aC), Transform(hd, hd2), run_time=0.5)
        self.play(o.animate.put_start_and_end_on(A0, B0), a.animate.put_start_and_end_on(B0, C0), Transform(lo, lo2), Transform(la, la2), run_time=1.0)
        tip = tx("name the sides from the angle", 26, AMBER, SEMIBOLD).move_to([4.1, 0.6, 0])
        self.play(FadeIn(tip), run_time=0.4)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        t = base_tri()
        aA = ang_arc(A0, B0, C0, AMBER, 0.7, "A", 28)
        self.add(t, aA)
        x = 1.6
        rows = [(r"\sin A = \frac{\text{opposite}}{\text{hypotenuse}} = \frac{BC}{AC}", CORAL, LAV),
                (r"\cos A = \frac{\text{adjacent}}{\text{hypotenuse}} = \frac{AB}{AC}", SKY, LAV),
                (r"\tan A = \frac{\text{opposite}}{\text{adjacent}} = \frac{BC}{AB}", CORAL, SKY)]
        sides = {CORAL: (B0, C0), LAV: (A0, C0), SKY: (A0, B0)}
        prev = VGroup()
        for i, (s, c1, c2) in enumerate(rows):
            if i:
                self.at(i)
            e = mt(s, size=36).align_to([x, 0, 0], LEFT).set_y(1.9 - i * 1.5)
            hl = VGroup(Line(*sides[c1], color=c1, stroke_width=9), Line(*sides[c2], color=c2, stroke_width=9))
            self.play(FadeOut(prev), Create(hl), Write(e), run_time=1.0)
            prev = hl
        tq = mt(r"\tan A = \frac{\sin A}{\cos A}", size=36, color=AMBER)
        tb = boxed(tq, AMBER, 0.2).move_to([3.9, -2.75, 0])
        self.play(FadeIn(tb[0]), Write(tq), run_time=0.8)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        L = [(r"\sin A = \frac{\text{opp}}{\text{hyp}}", r"\operatorname{cosec} A = \frac{1}{\sin A} = \frac{\text{hyp}}{\text{opp}}"),
             (r"\cos A = \frac{\text{adj}}{\text{hyp}}", r"\sec A = \frac{1}{\cos A} = \frac{\text{hyp}}{\text{adj}}"),
             (r"\tan A = \frac{\text{opp}}{\text{adj}}", r"\cot A = \frac{1}{\tan A} = \frac{\text{adj}}{\text{opp}} = \frac{\cos A}{\sin A}")]
        cols = [TEAL, SKY, LAV]
        lefts = VGroup(*[mt(a, size=36, color=c) for (a, b), c in zip(L, cols)]).arrange(DOWN, buff=0.55, aligned_edge=LEFT).align_to([-6.2, 0, 0], LEFT).set_y(0.5)
        self.play(LaggedStart(*[FadeIn(m) for m in lefts], lag_ratio=0.3), run_time=1.0)
        rights = VGroup()
        for i, ((a, b), c) in enumerate(zip(L, cols)):
            if i == 1:
                self.at(1)
            r = mt(b, size=36, color=c).next_to(lefts[i], RIGHT, buff=0.9).align_to([-1.6, 0, 0], LEFT)
            ar = Arrow(lefts[i].get_right() + RIGHT * 0.1, r.get_left() + LEFT * 0.1, buff=0, color=MUTED, stroke_width=3, max_tip_length_to_length_ratio=0.2)
            self.play(GrowArrow(ar), Write(r), run_time=0.8)
            rights.add(r)
        self.at(2)
        pr = VGroup(chip("sin × cosec = 1", TEAL, 26), chip("cos × sec = 1", SKY, 26), chip("tan × cot = 1", LAV, 26)).arrange(RIGHT, buff=0.4).move_to([0, -2.9, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in pr], lag_ratio=0.3), run_time=1.0)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        A, B, C = P(-5.0, -2.6), P(1.0, -2.6), P(1.0, 1.9)
        big = rtri(A, B, C, dirs=[LEFT, DR, UR])
        aA = ang_arc(A, B, C, AMBER, 0.7, "A", 28)
        self.play(Create(big[0]), FadeIn(big[1:]), FadeIn(aA), run_time=0.8)
        Pp = A + (C - A) * 0.55
        M = P(Pp[0], A[1])
        small = VGroup(Polygon(A, M, Pp, stroke_color=AMBER, stroke_width=4, fill_color=AMBER, fill_opacity=0.25), rmark(M, A, Pp),
                       mt("P", size=30).next_to(Pp, UL, buff=0.1), mt("M", size=30).next_to(M, DOWN, buff=0.12))
        self.play(Create(DashedLine(Pp, M, color=AMBER, stroke_width=3)), FadeIn(small), run_time=0.8)
        aa = chip("ΔAMP ~ ΔABC (AA)", LAV, 24).move_to([4.2, 2.0, 0])
        self.play(FadeIn(aa), run_time=0.4)
        self.at(1)
        e = mt(r"\frac{MP}{AP} = \frac{BC}{AC} = \sin A", size=40).move_to([4.2, 0.6, 0])
        self.play(Write(e), run_time=0.9)
        k = chip("ratio depends only on the angle", TEAL, 24).move_to([4.2, -0.7, 0])
        self.play(FadeIn(k), run_time=0.4)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        rows = [("SSLC 2016 · Q7", r"\sin\theta = \tfrac{3}{5} \;\Rightarrow\; \operatorname{cosec}\theta = \tfrac{5}{3}", "(B)"),
                ("SSLC 2018 · Q13", r"\sin\theta = \tfrac{5}{13} \;\Rightarrow\; \operatorname{cosec}\theta = \tfrac{13}{5}", ""),
                ("SSLC 2020 · Q4", r"13\sin\theta = 12 \;\Rightarrow\; \sin\theta = \tfrac{12}{13} \;\Rightarrow\; \operatorname{cosec}\theta = \tfrac{13}{12}", "(D)"),
                ("SSLC 2026 · Q2", r"\operatorname{cosec}\theta = \tfrac{5}{3} \;\Rightarrow\; \sin\theta = \tfrac{3}{5}", "(D)")]
        ys = [2.3, 1.0, -0.4, -1.8]
        for i, ((b, e, o), y) in enumerate(zip(rows, ys)):
            if i == 2:
                self.at(1)
            if i == 3:
                self.at(2)
            bb = exam_badge(b, color=CORAL if i != 3 else LAV).align_to([-6.2, 0, 0], LEFT).set_y(y + 0.05)
            ee = mt(e, size=36).next_to(bb, RIGHT, buff=0.4)
            g = VGroup(bb, ee)
            if o:
                g.add(chip(o, TEAL, 24).next_to(ee, RIGHT, buff=0.35))
            self.play(FadeIn(bb), Write(ee), *[FadeIn(m) for m in g[2:]], run_time=0.9)
        tip = chip("cosec = 1 / sin: flip the fraction", AMBER, 26).move_to([0, -3.0, 0])
        self.play(FadeIn(tip, shift=UP * 0.2), run_time=0.4)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2021 · Q20 · 1 mark").align_to([-6.2, 0, 0], LEFT).set_y(2.4)
        e = mt(r"\sin\theta \times \operatorname{cosec}\theta = \sin\theta \times \frac{1}{\sin\theta} = 1", size=40).align_to([-6.2, 0, 0], LEFT).set_y(1.5)
        self.play(FadeIn(b), Write(e), run_time=1.0)
        a = chip("(B) 1", TEAL, 26).next_to(e, RIGHT, buff=0.4)
        self.play(FadeIn(a), run_time=0.3)
        self.at(1)
        b2 = exam_badge("SSLC 2017 · Q5 · 1 mark").align_to([-6.2, 0, 0], LEFT).set_y(0.3)
        q2 = T_(r"$\tan\theta = \frac{1}{\sqrt{3}}$ and $\cos\theta = \frac{\sqrt{3}}{2}$. Find $\sin\theta$.", 32).align_to([-6.2, 0, 0], LEFT).set_y(-0.4)
        self.play(FadeIn(b2), Write(q2), run_time=0.8)
        g = work(self, [r"\sin\theta = \tan\theta \times \cos\theta = \frac{1}{\sqrt{3}} \times \frac{\sqrt{3}}{2} = \frac{1}{2}"], y=-1.3, size=38)
        a2 = ans_left("(B) 1/2")
        self.play(FadeIn(a2, shift=UP * 0.2), run_time=0.4)
        self.finish()


def fig_tri(A, B, C, ab, bc, ac, th, al, color=TEAL):
    """figure: right angle at B; th/al = (vertex name, label)"""
    t = rtri(A, B, C, dirs=[UP, DL, DR], color=color)
    L = VGroup(sl(ab, A, B, INK, 30, C), sl(bc, B, C, INK, 30, A), sl(ac, A, C, INK, 30, B))
    pts = {"A": (A, B, C), "C": (C, A, B)}
    arcs = VGroup()
    for (v, lb), col_ in [(th, AMBER), (al, LAV)]:
        V, p1, p2 = pts[v]
        arcs.add(ang_arc(V, p1, p2, col_, 0.55, lb, 30, 0.3))
    return VGroup(t, L, arcs)


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2022 · Q24 · 2 marks").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q = T_(r"Find (i) $\sin\theta$ (ii) $\tan\alpha$.", 32).align_to([-6.2, 0, 0], LEFT).set_y(1.9)
        A, B, C = P(2.0, 1.6), P(2.0, -2.4), P(5.4, -2.4)
        f = fig_tri(A, B, C, "12", "5", "13", ("C", r"\theta"), ("A", r"\alpha"))
        self.play(FadeIn(b), Write(q), Create(f[0][0]), FadeIn(f[0][1:]), FadeIn(f[1]), FadeIn(f[2]), run_time=1.0)
        self.at(1)
        g = work(self, [r"\sin\theta = \frac{AB}{AC} = \frac{12}{13}", r"\tan\alpha = \frac{BC}{AB} = \frac{5}{12}"], y=1.1, size=38)
        self.at(2)
        self.clear_stage(0.5)
        b2 = exam_badge("SSLC 2025 · Q17  =  SSLC 2026 · Q20 · 2 marks").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        q2 = T_(r"$\angle ABC = 90^\circ$. Find (i) $\sin\alpha$ (ii) $\tan\theta$.", 32).align_to([-6.2, 0, 0], LEFT).set_y(1.9)
        A, B, C = P(2.2, 0.9), P(2.2, -2.3), P(6.2, -2.3)
        f2 = fig_tri(A, B, C, "3", "4", "5", ("A", r"\theta"), ("C", r"\alpha"))
        self.play(FadeIn(b2), Write(q2), Create(f2[0][0]), FadeIn(f2[0][1:]), FadeIn(f2[1]), FadeIn(f2[2]), run_time=1.0)
        g2 = work(self, [r"\sin\alpha = \frac{AB}{AC} = \frac{3}{5}", r"\tan\theta = \frac{BC}{AB} = \frac{4}{3}"], y=1.1, size=38)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        rows = VGroup(mt(r"\sin = \frac{\text{opp}}{\text{hyp}} \qquad \cos = \frac{\text{adj}}{\text{hyp}} \qquad \tan = \frac{\text{opp}}{\text{adj}}", size=40, color=TEAL),
                      mt(r"\operatorname{cosec} = \frac{1}{\sin} \qquad \sec = \frac{1}{\cos} \qquad \cot = \frac{1}{\tan}", size=40, color=LAV)).arrange(DOWN, buff=0.5).move_to([0, 1.2, 0])
        self.play(FadeIn(rows[0]), run_time=0.7)
        self.play(FadeIn(rows[1]), run_time=0.7)
        tip = chip("name the sides from the angle", AMBER, 26).next_to(rows, DOWN, buff=0.6)
        self.play(FadeIn(tip), run_time=0.4)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 8.1 Q1: $\triangle ABC$, right-angled at $B$, $AB = 24$, $BC = 7$. Find $\sin A, \cos A, \sin C, \cos C$.",
               r"2. SSLC 2023 Q21: $AB = 1$, $BC = \sqrt{3}$, $AC = 2$, $\theta$ at $C$, $\alpha$ at $A$. Find $\sin\theta$, $\cos\alpha$.",
               r"3. Ex 8.1 Q11 (ii): true or false? $\sec A = \frac{12}{5}$ for some angle $A$.",
               r"4. Ex 8.1 Q11 (v): true or false? $\sin\theta = \frac{4}{3}$ for some angle $\theta$."]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: all six ratios from one", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
