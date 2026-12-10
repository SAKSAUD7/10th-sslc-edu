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


def two_pt(self, A, B, pts, h_lab="h", tcol=SKY, top_name="A", base_name="B", gx=(None, None)):
    """tower AB (A top, B base); pts = list of (point, name, angle_label, color)"""
    xs = [B[0]] + [p[0][0] for p in pts]
    gr = ground(gx[0] if gx[0] is not None else min(xs) - 0.6, gx[1] if gx[1] is not None else max(xs) + 0.6, B[1])
    tw = Line(B, A, color=tcol, stroke_width=7)
    g = VGroup(gr, tw, rmark(B, A, pts[0][0]), mt(top_name, size=26).next_to(A, UP, buff=0.1), mt(base_name, size=26).next_to(B, DOWN, buff=0.15))
    if h_lab:
        side = RIGHT if pts[0][0][0] < B[0] else LEFT
        g.add(mt(h_lab, size=28, color=CORAL).next_to(Line(A, B), side, buff=0.15))
    self.play(FadeIn(g), run_time=0.6)
    out = VGroup()
    for Pp, nm, al, c in pts:
        ln = Line(Pp, A, color=c, stroke_width=3.5)
        lab = mt(nm, size=26).next_to(Pp, DOWN, buff=0.15)
        arc = ang_arc(Pp, B, A, c, 0.55, al, 22, 0.38)
        self.play(Create(ln), FadeIn(lab), FadeIn(arc), run_time=0.5)
        out.add(VGroup(ln, lab, arc))
    return VGroup(g, out)


def dim(p, q, s, color=SKY, off=0.45, size=24):
    a, b = p + DOWN * off, q + DOWN * off
    return VGroup(DoubleArrow(a, b, buff=0, color=color, stroke_width=2, tip_length=0.12, max_tip_length_to_length_ratio=0.2),
                  mt(s, size=size, color=color).next_to((a + b) / 2, DOWN, buff=0.06))


def nm(s, p, d, size=24, color=INK):
    return mt(s, size=size, color=color).next_to(p, d, buff=0.1)


def ln(p, q, color=AMBER, sw=3.5, dashed=False):
    return (DashedLine if dashed else Line)(p, q, color=color, stroke_width=sw)


def show(self, *ms, rt=0.8):
    self.play(*[FadeIn(m) for m in ms], run_time=rt)


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        gr = ground(-5.5, 5.5, -2.4)
        t1 = tower(P(-3.0, -2.4), 4.2, 0.7, SKY)
        t2 = tower(P(2.6, -2.4), 2.0, 0.9, LAV)
        self.play(FadeIn(gr), FadeIn(t1), FadeIn(t2), run_time=0.7)
        hz = DashedLine(P(-2.65, -0.4), P(2.15, -0.4), color=AMBER, stroke_width=3)
        self.play(Create(hz), run_time=0.6)
        c = chip("draw the horizontal at the shorter top", AMBER, 28).move_to([0, 2.4, 0])
        self.play(FadeIn(c), run_time=0.4)
        self.at(1)
        self.clear_stage(0.6)
        t = tx("Some Applications of Trigonometry", 52, INK, BOLD).move_to([0, 0.9, 0])
        t3 = tx("Two Objects: Towers, Poles and Buildings", 42, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t3.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 9  ·  Video 3", TEAL, 26).next_to(t3, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t3, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 4 · p.25", r"Elevation of the top of a 10 m building from P is $30^\circ$; of the top of a flagstaff on it, $45^\circ$. Find the flagstaff and AP.", LAV)
        Pp, A = P(0.6, -2.4), P(5.6, -2.4)
        B, D = P(5.6, 0.2), P(5.6, 1.3)
        bld = Rectangle(width=0.8, height=B[1] - A[1], stroke_color=SKY, stroke_width=3, fill_color=SKY, fill_opacity=0.2).move_to((A + B) / 2 + RIGHT * 0.4)
        flag = VGroup(Line(B, D, color=CORAL, stroke_width=5), Polygon(D, D + DOWN * 0.3, D + LEFT * 0.45 + DOWN * 0.15, color=CORAL, fill_opacity=0.8, stroke_width=1))
        show(self, ground(0.0, 6.6, -2.4), bld, flag, nm("P", Pp, DOWN), nm("A", A, DOWN), nm("B", B, LEFT), nm("D", D, RIGHT), rmark(A, B, Pp),
             mt("10", size=26, color=SKY).next_to(Line(A, B), RIGHT, buff=0.95), mt("x", size=26, color=CORAL).next_to(Line(B, D), RIGHT, buff=0.15))
        show(self, ln(Pp, B, TEAL), ln(Pp, D, AMBER), ang_arc(Pp, A, B, TEAL, 1.3, r"30^\circ", 20, 0.35), ang_arc(Pp, A, D, AMBER, 0.75, r"45^\circ", 20, 0.35), rt=0.7)
        self.at(1)
        g = work(self, [r"\tan 30^\circ = \frac{10}{AP} \Rightarrow AP = 10\sqrt{3} \approx 17.32\text{ m}"], y=1.0, size=34)
        self.at(2)
        g2 = work(self, [r"\tan 45^\circ = \frac{10 + x}{10\sqrt{3}} = 1", r"x = 10(\sqrt{3} - 1) \approx 7.32\text{ m}"], y=g.get_bottom()[1] - 0.35, size=34, color=TEAL)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 6 · p.27", r"From the top of a tall building, the depressions of the top and bottom of an 8 m building are $30^\circ$ and $45^\circ$. Find the height and distance.", LAV)
        C, Pp = P(1.6, -2.5), P(1.6, 1.4)
        A, B = P(5.6, -2.5), P(5.6, -1.1)
        D = P(1.6, -1.1)
        Q = P(6.4, 1.4)
        show(self, ground(0.8, 6.6, -2.5), Line(C, Pp, color=SKY, stroke_width=7), Line(A, B, color=LAV, stroke_width=7),
             nm("P", Pp, UP), nm("C", C, DOWN), nm("A", A, DOWN), nm("B", B, UP), nm("D", D, LEFT), mt("8", size=24, color=LAV).next_to(Line(A, B), RIGHT, buff=0.12))
        show(self, ln(Pp, Q, MUTED, 2.5, True), ln(Pp, B, AMBER), ln(Pp, A, TEAL), ang_arc(Pp, Q, B, AMBER, 1.5, r"30^\circ", 20, 0.35), ang_arc(Pp, Q, A, TEAL, 0.8, r"45^\circ", 20, 0.4), rt=0.7)
        self.at(1)
        show(self, ln(D, B, MUTED, 2.5, True), mt("PD", size=24, color=CORAL).next_to(Line(Pp, D), LEFT, buff=0.12), rt=0.4)
        g = work(self, [r"BD = PD\sqrt{3},\quad PC = AC", r"PD + 8 = PD\sqrt{3}"], y=1.0, size=34)
        self.at(2)
        g2 = work(self, [r"PD = \frac{8}{\sqrt{3} - 1} = 4(\sqrt{3} + 1)", r"PC = AC = 4(3 + \sqrt{3})\text{ m}"], y=g.get_bottom()[1] - 0.35, size=34, color=TEAL)
        self.finish()


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2020 · Q36 · 4 marks", r"From the top of a 60 m tower, the depressions of the top and foot of a pole are $30^\circ$ and $60^\circ$. Find the height of the pole.")
        B, A = P(1.6, -2.5), P(1.6, 1.3)
        D, C = P(4.6, -2.5), P(4.6, -0.5)
        E = P(1.6, -0.5)
        Q = P(6.2, 1.3)
        show(self, ground(0.8, 6.6, -2.5), Line(B, A, color=SKY, stroke_width=7), Line(D, C, color=LAV, stroke_width=7),
             nm("A", A, UP), nm("B", B, DOWN), nm("C", C, UP), nm("D", D, DOWN), nm("E", E, LEFT), mt("60", size=24, color=SKY).next_to(Line(B, E), LEFT, buff=0.5))
        show(self, ln(A, Q, MUTED, 2.5, True), ln(A, C, AMBER), ln(A, D, TEAL), ang_arc(A, Q, C, AMBER, 1.6, r"30^\circ", 20, 0.35), ang_arc(A, Q, D, TEAL, 0.9, r"60^\circ", 20, 0.35), rt=0.7)
        self.at(1)
        g = work(self, [r"\tan 60^\circ = \frac{60}{BD} \Rightarrow BD = 20\sqrt{3}"], y=1.0, size=36)
        self.at(2)
        show(self, ln(E, C, MUTED, 2.5, True), rt=0.3)
        g2 = work(self, [r"AE = EC\tan 30^\circ = 20\sqrt{3}\times\tfrac{1}{\sqrt{3}} = 20", r"CD = 60 - 20 = 40\text{ m}"], y=g.get_bottom()[1] - 0.35, size=36, color=TEAL)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2022 · Q35 · 4 marks  =  Ex 9.1 Q9", r"Building's top from the tower's foot: $30^\circ$. Tower's top from the building's foot: $60^\circ$. Tower = 50 m. Find the building.")
        B, A = P(1.4, -2.5), P(1.4, 1.4)
        D, C = P(5.6, -2.5), P(5.6, -0.3)
        show(self, ground(0.6, 6.4, -2.5), Line(B, A, color=SKY, stroke_width=7), Line(D, C, color=LAV, stroke_width=7),
             nm("A", A, UP), nm("B", B, DOWN), nm("C", C, UP), nm("D", D, DOWN), mt("50", size=24, color=SKY).next_to(Line(A, B), LEFT, buff=0.12), mt("h", size=26, color=LAV).next_to(Line(C, D), RIGHT, buff=0.12))
        show(self, ln(D, A, TEAL), ln(B, C, AMBER), ang_arc(D, B, A, TEAL, 0.8, r"60^\circ", 20, 0.35), ang_arc(B, D, C, AMBER, 1.3, r"30^\circ", 20, 0.35), dim(B, D, "d", MUTED, 0.5), rt=0.7)
        self.at(1)
        g = work(self, [r"\tan 60^\circ = \frac{50}{d} \Rightarrow d = \frac{50}{\sqrt{3}}"], y=1.0, size=36)
        self.at(2)
        g2 = work(self, [r"h = d\tan 30^\circ = \frac{50}{\sqrt{3}}\times\frac{1}{\sqrt{3}} = \frac{50}{3} \approx 16.67\text{ m}"], y=g.get_bottom()[1] - 0.35, size=36, color=TEAL)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2025 · Q38 · 5 marks", r"Pole AB = 6 m. Elevation of A from the tower's foot D is $30^\circ$; of the tower top C from A is $60^\circ$. Find CD and AC.")
        B, A = P(1.6, -2.5), P(1.6, -1.0)
        D, C = P(5.0, -2.5), P(5.0, 1.2)
        E = P(5.0, -1.0)
        show(self, ground(0.8, 6.0, -2.5), Line(B, A, color=LAV, stroke_width=7), Line(D, C, color=SKY, stroke_width=7),
             nm("A", A, LEFT), nm("B", B, DOWN), nm("C", C, UP), nm("D", D, DOWN), nm("E", E, RIGHT), mt("6", size=24, color=LAV).next_to(Line(A, B), LEFT, buff=0.35))
        show(self, ln(D, A, TEAL), ang_arc(D, B, A, TEAL, 1.1, r"30^\circ", 20, 0.35), rt=0.5)
        show(self, ln(A, E, MUTED, 2.5, True), ln(A, C, AMBER), ang_arc(A, E, C, AMBER, 0.6, r"60^\circ", 20, 0.35), rt=0.5)
        self.at(1)
        g = work(self, [r"\tan 30^\circ = \frac{6}{BD} \Rightarrow BD = AE = 6\sqrt{3}"], y=1.0, size=34)
        self.at(2)
        g2 = work(self, [r"CE = 6\sqrt{3}\tan 60^\circ = 18,\ \ CD = 18 + 6 = 24\text{ m}", r"AC = \frac{AE}{\cos 60^\circ} = 12\sqrt{3} \approx 20.8\text{ m}"], y=g.get_bottom()[1] - 0.35, size=34, color=TEAL)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        qline(self, "Textbook Example 7 · p.28", r"From a bridge 3 m above the banks, the depressions of the two banks are $30^\circ$ and $45^\circ$. Find the width of the river.", LAV)
        A, B = P(0.4, -2.2), P(6.2, -2.2)
        D = P(4.0, -2.2)
        Pp = P(4.0, -0.4)
        water = Rectangle(width=B[0] - A[0], height=0.35, stroke_width=0, fill_color=SKY, fill_opacity=0.3).move_to((A + B) / 2 + DOWN * 0.18)
        show(self, water, ground(-0.4, 0.4, -2.2), ground(6.2, 6.9, -2.2), Line(P(-0.2, -0.4), P(6.8, -0.4), color=LAV, stroke_width=5),
             nm("A", A, DOWN), nm("B", B, DOWN), nm("D", D, DOWN), nm("P", Pp, UP), DashedLine(Pp, D, color=MUTED, stroke_width=3), mt("3", size=24, color=CORAL).next_to(Line(Pp, D), RIGHT, buff=0.1))
        show(self, ln(Pp, A, AMBER), ln(Pp, B, TEAL), ang_arc(A, D, Pp, AMBER, 1.3, r"30^\circ", 20, 0.35), ang_arc(B, D, Pp, TEAL, 0.7, r"45^\circ", 20, 0.35), rt=0.6)
        self.at(1)
        g = work(self, [r"DB = 3,\quad AD = \frac{3}{\tan 30^\circ} = 3\sqrt{3}", r"AB = 3 + 3\sqrt{3} = 3(\sqrt{3} + 1)\text{ m}"], y=1.0, size=36, color=TEAL)
        self.finish()


class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        tips = VGroup(chip("horizontal at the shorter top", AMBER, 30), chip("rectangle + two right triangles", TEAL, 30), chip("same horizontal distance in both", LAV, 30)).arrange(DOWN, buff=0.35).move_to([0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in tips], lag_ratio=0.3), run_time=1.4)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Practice", 40, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. Ex 9.1 Q7: a tower on a 20 m building; elevations of its bottom and top are $45^\circ$, $60^\circ$. Tower height?",
               r"2. Ex 9.1 Q8: a 1.6 m statue on a pedestal; elevations $60^\circ$ (statue top), $45^\circ$ (pedestal top). Pedestal?",
               r"3. Ex 9.1 Q10: equal poles on either side of an 80 m road; elevations $60^\circ$ and $30^\circ$. Height, distances?",
               r"4. Ex 9.1 Q12: from a 7 m building, a cable tower's top at $60^\circ$ up, its foot at $45^\circ$ down. Tower height?"]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        if pg.width > 12.8:
            pg.scale_to_fit_width(12.8)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.3)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Next: the 4-mark figure questions", TEAL, 28).move_to([0, -3.1, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
