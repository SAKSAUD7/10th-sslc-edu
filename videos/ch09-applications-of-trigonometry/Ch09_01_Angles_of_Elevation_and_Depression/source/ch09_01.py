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


GROUND = "#5B6B8C"


def ground(x0, x1, y):
    g = VGroup(Line(P(x0, y), P(x1, y), color=GROUND, stroke_width=4))
    for x in np.arange(x0 + 0.2, x1, 0.35):
        g.add(Line(P(x, y), P(x - 0.18, y - 0.18), color=GROUND, stroke_width=2))
    return g


def tower(base, h, w=0.35, color=SKY):
    return Rectangle(width=w, height=h, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.25).move_to(base + UP * h / 2)


def person(foot, h=0.9, color=INK):
    head = Circle(radius=0.11, color=color, stroke_width=3).move_to(foot + UP * (h - 0.11))
    body = Line(foot + UP * (h - 0.22), foot + UP * 0.35, color=color, stroke_width=3)
    legs = VGroup(Line(foot + UP * 0.35, foot + LEFT * 0.12, color=color, stroke_width=3), Line(foot + UP * 0.35, foot + RIGHT * 0.12, color=color, stroke_width=3))
    return VGroup(head, body, legs)


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        gr = ground(-6.5, 6.5, -2.6)
        tw = tower(P(3.5, -2.6), 4.4, 0.6)
        pp = person(P(-3.5, -2.6))
        self.play(FadeIn(gr), FadeIn(tw), FadeIn(pp), run_time=0.8)
        E = P(-3.5, -1.8)
        T = tw.get_top()
        ls = DashedLine(E, T, color=AMBER, stroke_width=3)
        hz = DashedLine(E, P(T[0], E[1]), color=MUTED, stroke_width=2)
        self.play(Create(ls), Create(hz), FadeIn(ang_arc(E, P(T[0], E[1]), T, AMBER, 0.9, r"\theta", 30)), run_time=0.8)
        q = mt("h = ?", size=40, color=CORAL).next_to(tw, RIGHT, buff=0.3)
        self.play(Write(q), run_time=0.4)
        self.at(1)
        self.clear_stage(0.5)
        c = VGroup(chip("10 of 12 SSLC papers", TEAL, 30), chip("blueprint: the 4-mark question", AMBER, 30)).arrange(DOWN, buff=0.35).move_to([0, 1.2, 0])
        self.play(FadeIn(c, shift=UP * 0.2), run_time=0.6)
        self.wait(2.0)
        self.clear_stage(0.6)
        t = tx("Some Applications of Trigonometry", 52, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Angles of Elevation and Depression", 44, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 9  ·  Video 1", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        gr = ground(-6.5, 6.5, -2.8)
        pp = person(P(-4.6, -2.8))
        E = P(-4.6, -2.0)
        bird = VGroup(Dot(P(1.0, 2.0), radius=0.1, color=AMBER), mt("object", size=26, color=AMBER).next_to(P(1.0, 2.0), UP, buff=0.12))
        self.play(FadeIn(gr), FadeIn(pp), FadeIn(bird), run_time=0.6)
        ls = Line(E, P(1.0, 2.0), color=AMBER, stroke_width=4)
        lbl = tx("line of sight", 26, AMBER).next_to(ls.get_center(), UL, buff=0.1).rotate(ls.get_angle(), about_point=ls.get_center() + UL * 0.3)
        self.play(Create(ls), FadeIn(lbl), run_time=0.7)
        self.at(1)
        hz = DashedLine(E, P(2.0, -2.0), color=MUTED, stroke_width=3)
        hzl = tx("horizontal", 22, MUTED).next_to(P(1.4, -2.0), DOWN, buff=0.1)
        ae = ang_arc(E, P(2.0, -2.0), P(1.0, 2.0), TEAL, 1.2, "", 28)
        al = tx("angle of elevation", 26, TEAL, SEMIBOLD).move_to(P(-1.6, -1.25))
        self.play(Create(hz), FadeIn(hzl), FadeIn(ae), FadeIn(al), run_time=0.8)
        self.at(2)
        self.clear_stage(0.5)
        gr2 = ground(-6.5, 6.5, -2.8)
        bal = tower(P(-4.2, -2.8), 4.0, 1.2, LAV)
        E2 = bal.get_top() + RIGHT * 0.2 + DOWN * 0.1
        pt = VGroup(Dot(P(3.5, -2.8), radius=0.1, color=CORAL), tx("object", 24, CORAL).next_to(P(3.5, -2.8), UP, buff=0.12))
        self.play(FadeIn(gr2), FadeIn(bal), FadeIn(pt), run_time=0.6)
        hz2 = DashedLine(E2, P(4.5, E2[1]), color=MUTED, stroke_width=3)
        ls2 = Line(E2, P(3.5, -2.8), color=CORAL, stroke_width=4)
        ad = ang_arc(E2, P(4.5, E2[1]), P(3.5, -2.8), CORAL, 1.3, "", 28)
        dl = tx("angle of depression", 26, CORAL, SEMIBOLD).move_to(E2 + P(2.9, 0.35))
        self.play(Create(hz2), Create(ls2), FadeIn(ad), FadeIn(dl), run_time=0.9)
        ch = chip("always measured from the horizontal", AMBER, 26).move_to([0.5, 2.6, 0])
        self.play(FadeIn(ch), run_time=0.4)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        T, B, Pp = P(-3.8, 1.6), P(-3.8, -2.4), P(1.2, -2.4)
        gr = ground(-5.4, 2.4, -2.4)
        tw = Line(B, T, color=SKY, stroke_width=6)
        hz = DashedLine(T, P(2.2, 1.6), color=MUTED, stroke_width=3)
        ls = Line(T, Pp, color=AMBER, stroke_width=4)
        self.play(FadeIn(gr), Create(tw), Create(hz), Create(ls), run_time=0.8)
        a1 = ang_arc(T, P(2.2, 1.6), Pp, CORAL, 0.9, r"\theta", 30, 0.35)
        a2 = ang_arc(Pp, T, B, TEAL, 0.9, r"\theta", 30, 0.35)
        self.play(FadeIn(a1), run_time=0.4)
        self.play(FadeIn(a2), run_time=0.4)
        k = VGroup(tx("depression from the top", 26, CORAL), tx("=", 30, INK), tx("elevation from the bottom", 26, TEAL)).arrange(DOWN, buff=0.12).move_to([4.6, 0.9, 0])
        alt = chip("alternate angles", LAV, 24).next_to(k, DOWN, buff=0.25)
        self.play(FadeIn(k), FadeIn(alt), run_time=0.6)
        self.at(1)
        rows = VGroup(chip("height + ground distance  →  tan", TEAL, 26), chip("slanting length (rope, ladder)  →  sin or cos", AMBER, 26)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.3, -1.3, 0])
        rows.scale_to_fit_width(6.0).move_to([3.9, -1.3, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in rows], lag_ratio=0.4), run_time=1.0)
        self.finish()


def scene_fig(self, A, B, C, hl=None, bl=None, cl=None, ang=None, names=("A", "B", "C"), tower_col=SKY):
    """right angle at B; AB vertical (tower), BC ground; ang = (vertex 'C', label)"""
    gr = ground(min(B[0], C[0]) - 0.8, max(B[0], C[0]) + 0.8, B[1])
    t = rtri(A, B, C, names=names, dirs=[UP, DL, DR], color=TEAL, fill=0.08)
    tw = Line(B, A, color=tower_col, stroke_width=7)
    L = VGroup()
    if hl:
        L.add(sl(hl, A, B, CORAL, 30, C, 0.45))
    if bl:
        L.add(sl(bl, B, C, SKY, 30, A, 0.4))
    if cl:
        L.add(sl(cl, A, C, LAV, 30, B, 0.45))
    if ang:
        L.add(ang_arc(C, A, B, AMBER, 0.75, ang, 28, 0.4))
    self.play(FadeIn(gr), Create(t[0]), FadeIn(t[1:]), Create(tw), FadeIn(L), run_time=0.9)
    return VGroup(gr, t, tw, L)


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 1 · p.23", r"From a point 15 m from the foot of a tower, the angle of elevation of its top is $60^\circ$. Find the height.", LAV)
        scene_fig(self, P(2.2, 1.0), P(2.2, -2.5), P(5.4, -2.5), "h", r"15\text{ m}", None, r"60^\circ")
        self.at(1)
        g = work(self, [r"\tan 60^\circ = \frac{AB}{BC}", r"\sqrt{3} = \frac{AB}{15}", r"AB = 15\sqrt{3}\text{ m}"], y=1.0, size=38)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2021 · Q19 · 1 mark  =  Ex 9.1 Q4", r"Point 30 m from a tower's foot, elevation of top $30^\circ$. Height? (A) 10 m (B) 30 m (C) $10\sqrt{3}$ m (D) $30\sqrt{3}$ m")
        scene_fig(self, P(2.0, -0.2), P(2.0, -2.5), P(6.0, -2.5), "h", r"30\text{ m}", None, r"30^\circ")
        self.at(1)
        g = work(self, [r"\tan 30^\circ = \frac{h}{30}", r"h = \frac{30}{\sqrt{3}} = 10\sqrt{3}\text{ m}"], y=0.9, size=38)
        a = ans_left("(C) 10√3 m")
        self.play(FadeIn(a), run_time=0.4)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        qline(self, "Exercise 9.1 Q1 · p.29", r"A 20 m rope is tied from the top of a pole to the ground at $30^\circ$. Find the height of the pole.", LAV)
        f = scene_fig(self, P(2.0, -0.3), P(2.0, -2.5), P(5.8, -2.5), "h", None, r"20\text{ m}", r"30^\circ")
        self.at(1)
        g = work(self, [r"\sin 30^\circ = \frac{h}{20}", r"h = 20 \times \tfrac{1}{2} = 10\text{ m}"], y=0.9, size=38)
        c = chip("rope = hypotenuse  →  sin", AMBER, 24).align_to([-6.2, 0, 0], LEFT).set_y(-1.2)
        self.play(FadeIn(c), run_time=0.4)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 2 · p.24", r"Reach 1.3 m below the top of a 5 m pole with a ladder at $60^\circ$. Find the ladder's length and the distance of its foot from the pole.", LAV)
        A, D, C = P(2.6, 1.0), P(2.6, -2.6), P(4.6, -2.6)
        Bp = P(2.6, 0.2)
        gr = ground(1.6, 6.0, -2.6)
        pole = Line(D, A, color=SKY, stroke_width=7)
        lad = Line(C, Bp, color=AMBER, stroke_width=6)
        labs = VGroup(mt("A", size=26).next_to(A, LEFT, buff=0.1), mt("B", size=26).next_to(Bp, LEFT, buff=0.1), mt("D", size=26).next_to(D, DL, buff=0.08), mt("C", size=26).next_to(C, DR, buff=0.08),
                      mt("1.3", size=24, color=MUTED).next_to(Line(A, Bp), RIGHT, buff=0.1), mt("3.7", size=26, color=CORAL).next_to(Line(Bp, D), LEFT, buff=0.45),
                      ang_arc(C, Bp, D, AMBER, 0.6, r"60^\circ", 24, 0.4), rmark(D, A, C))
        self.play(FadeIn(gr), Create(pole), Create(lad), FadeIn(labs), run_time=0.9)
        self.at(1)
        g = work(self, [r"BD = 5 - 1.3 = 3.7", r"\sin 60^\circ = \frac{3.7}{BC} \Rightarrow BC = \frac{3.7 \times 2}{\sqrt{3}} \approx 4.28\text{ m}"], y=1.0, size=34)
        self.at(2)
        g2 = work(self, [r"\cot 60^\circ = \frac{DC}{3.7} \Rightarrow DC = \frac{3.7}{\sqrt{3}} \approx 2.14\text{ m}"], y=g.get_bottom()[1] - 0.35, size=34, color=TEAL)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 3 · p.25", r"An observer 1.5 m tall is 28.5 m from a chimney. The angle of elevation of its top from her eyes is $45^\circ$. Find the height.", LAV)
        B, C = P(5.4, -2.6), P(1.6, -2.6)
        A = P(5.4, 1.3)
        D = P(1.6, -1.6)
        E = P(5.4, -1.6)
        gr = ground(1.0, 6.2, -2.6)
        ch = tower(B, A[1] - B[1], 0.5, SKY)
        pp = person(C, 1.0)
        self.play(FadeIn(gr), FadeIn(ch), FadeIn(pp), run_time=0.7)
        hz = DashedLine(D, E, color=MUTED, stroke_width=3)
        ls = Line(D, A, color=AMBER, stroke_width=4)
        labs = VGroup(ang_arc(D, E, A, AMBER, 0.7, r"45^\circ", 24, 0.45), mt("1.5", size=24, color=CORAL).next_to(Line(C, D), LEFT, buff=0.1),
                      mt("28.5", size=26, color=SKY).next_to(Line(D, E), DOWN, buff=0.12).shift(DOWN * 0.15), mt("A", size=26).next_to(A, UP, buff=0.1), mt("E", size=26).next_to(E, RIGHT, buff=0.35), mt("D", size=26).next_to(D, UL, buff=0.08))
        self.play(Create(hz), Create(ls), FadeIn(labs), run_time=0.8)
        self.at(1)
        g = work(self, [r"\tan 45^\circ = \frac{AE}{28.5} \Rightarrow AE = 28.5"], y=1.0, size=36)
        self.at(2)
        g2 = work(self, [r"AB = 28.5 + 1.5 = 30\text{ m}"], y=g.get_bottom()[1] - 0.35, size=38, color=TEAL)
        c = chip("don't forget the observer's height", CORAL, 24).align_to([-6.2, 0, 0], LEFT).set_y(-1.3)
        self.play(FadeIn(c), run_time=0.4)
        self.finish()


class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        tips = VGroup(chip("angles from the horizontal", TEAL, 30), chip("depression from top = elevation from bottom", LAV, 30),
                      chip("tan: height & distance  ·  sin/cos: slant length", AMBER, 30), chip("add the observer's height", CORAL, 30)).arrange(DOWN, buff=0.3).move_to([0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tips], lag_ratio=0.3), run_time=1.6)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 9.1 Q2: a tree breaks; its top touches the ground 8 m from the foot at $30^\circ$. Find the height of the tree.",
               r"2. Ex 9.1 Q3: slides of height 1.5 m at $30^\circ$ and 3 m at $60^\circ$. Find the length of each slide.",
               r"3. Ex 9.1 Q5: a kite is 60 m high; the string makes $60^\circ$ with the ground. Find the length of the string."]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        if pg.width > 12.6:
            pg.scale_to_fit_width(12.6)
        pg.move_to([0, 0.3, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.35)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=1.8)
        self.at(2)
        nx = chip("Next: two angles from two points", TEAL, 28).move_to([0, -3.0, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
