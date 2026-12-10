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


def rope_fig(self):
    O, B, D = P(0.4, -2.5), P(2.6, -2.5), P(6.0, -2.5)
    A = P(2.6, -1.2)
    C = P(6.0, 1.3)
    E = P(6.0, -1.2)
    g = VGroup(ground(0.0, 6.6, -2.5), Line(B, A, color=LAV, stroke_width=7), Line(D, C, color=SKY, stroke_width=7), Line(O, A, color=AMBER, stroke_width=3.5),
               nm("O", O, DOWN), nm("B", B, DOWN), nm("D", D, DOWN), nm("A", A, UL), nm("C", C, UP), nm("E", E, RIGHT),
               ang_arc(O, B, A, AMBER, 0.8, r"30^\circ", 20, 0.35), mt(r"20\text{ m}", size=22, color=AMBER).move_to((O + A) / 2 + UL * 0.3), dim(O, D, r"30\text{ m}", MUTED, 0.55))
    self.play(FadeIn(g), run_time=0.8)
    return g, dict(O=O, B=B, D=D, A=A, C=C, E=E)


class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        a = VGroup(exam_badge("SSLC 2023 · Q37"), mt(r"=", size=44, color=MUTED), exam_badge("SSLC 2026 · Q37")).arrange(RIGHT, buff=0.4).move_to([0, 0.8, 0])
        self.play(FadeIn(a, shift=UP * 0.2), run_time=0.7)
        c = chip("4-mark figure question, repeated word for word", AMBER, 28).move_to([0, -0.5, 0])
        self.play(FadeIn(c), run_time=0.4)
        self.at(1)
        self.clear_stage(0.6)
        t = tx("Some Applications of Trigonometry", 52, INK, BOLD).move_to([0, 0.9, 0])
        t2 = tx("Four-mark Figure Questions", 44, INK, SEMIBOLD).next_to(t, DOWN, buff=0.25)
        t2.set_color_by_gradient(TEAL, LAV)
        sub = chip("Chapter 9  ·  Video 4", TEAL, 26).next_to(t2, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=0.9)
        self.play(FadeIn(t2, shift=UP * 0.2), FadeIn(sub, shift=UP * 0.2), run_time=0.7)
        self.finish()


class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2023 · Q37  =  SSLC 2026 · Q37 · 4 marks", r"Rope OA = 20 m at $30^\circ$; from A, elevation of C is $60^\circ$; OD = 30 m. Find CD. (Take $\sqrt{3} = 1.73$)")
        g, k = rope_fig(self)
        self.play(Create(DashedLine(k["A"], k["E"], color=MUTED, stroke_width=2.5)), Create(Line(k["A"], k["C"], color=TEAL, stroke_width=3.5)),
                  FadeIn(ang_arc(k["A"], k["E"], k["C"], TEAL, 0.6, r"60^\circ", 20, 0.35)), run_time=0.6)
        self.at(1)
        w = work(self, [r"AB = 20\sin 30^\circ = 10\text{ m}", r"OB = 20\cos 30^\circ = 10\sqrt{3}\text{ m}"], y=1.0, size=36)
        self.finish()


class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2023 · Q37  =  SSLC 2026 · Q37 · continued").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        self.add(b)
        g, k = rope_fig(self)
        self.play(Create(DashedLine(k["A"], k["E"], color=MUTED, stroke_width=2.5)), Create(Line(k["A"], k["C"], color=TEAL, stroke_width=3.5)),
                  FadeIn(ang_arc(k["A"], k["E"], k["C"], TEAL, 0.6, r"60^\circ", 20, 0.35)), run_time=0.5)
        w0 = mt(r"AB = 10,\ OB = 10\sqrt{3}", size=32, color=MUTED).align_to([-6.2, 0, 0], LEFT).set_y(1.7)
        self.add(w0)
        w = work(self, [r"AE = BD = 30 - 10\sqrt{3}"], y=0.9, size=34)
        self.at(1)
        w2 = work(self, [r"CE = AE\tan 60^\circ = 30\sqrt{3} - 30"], y=w.get_bottom()[1] - 0.3, size=34)
        self.at(2)
        w3 = work(self, [r"CD = CE + ED = 30\sqrt{3} - 20", r"\approx 51.9 - 20 = 31.9\text{ m}"], y=w2.get_bottom()[1] - 0.3, size=34, color=TEAL)
        self.finish()


def poles24(self):
    B, Pp, D = P(1.0, -2.5), P(2.4, -2.5), P(5.2, -2.5)
    A, C = P(1.0, -1.7), P(5.2, 1.5)
    g = VGroup(ground(0.4, 6.0, -2.5), Line(B, A, color=LAV, stroke_width=7), Line(D, C, color=SKY, stroke_width=7), Line(Pp, A, color=AMBER, stroke_width=3.5), Line(Pp, C, color=TEAL, stroke_width=3.5),
               nm("B", B, DOWN), nm("P", Pp, DOWN), nm("D", D, DOWN), nm("A", A, LEFT), nm("C", C, UP), mt(r"20\sqrt{3}", size=22, color=SKY).next_to(Line(C, D), RIGHT, buff=0.12),
               dim(B, Pp, "10", MUTED, 0.5, 22), dim(Pp, D, "20", MUTED, 0.5, 22), ang_arc(Pp, B, A, AMBER, 0.5, "", 20), ang_arc(Pp, D, C, TEAL, 0.5, "", 20))
    self.play(FadeIn(g), run_time=0.8)
    return g, dict(B=B, P=Pp, D=D, A=A, C=C)


class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2024 · Q36 · 4 marks", r"From P the elevations of the tops of poles AB, CD are complementary. CD = $20\sqrt{3}$, PD = 20, BP = 10. Find AB and AC.")
        g, k = poles24(self)
        self.at(1)
        w = work(self, [r"\tan\angle CPD = \frac{20\sqrt{3}}{20} = \sqrt{3} \Rightarrow 60^\circ"], y=1.0, size=34)
        self.at(2)
        w2 = work(self, [r"\angle APB = 90^\circ - 60^\circ = 30^\circ", r"AB = 10\tan 30^\circ = \frac{10}{\sqrt{3}} \approx 5.77\text{ m}"], y=w.get_bottom()[1] - 0.3, size=34, color=TEAL)
        self.finish()


class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        b = exam_badge("SSLC 2024 · Q36 · continued").align_to([-6.2, 0, 0], LEFT).set_y(2.5)
        self.add(b)
        g, k = poles24(self)
        self.play(Create(DashedLine(k["A"], k["C"], color=CORAL, stroke_width=3)), FadeIn(rmark(k["P"], k["A"], k["C"], color=CORAL)), run_time=0.6)
        w = work(self, [r"\angle APC = 180^\circ - 30^\circ - 60^\circ = 90^\circ"], y=1.6, size=34)
        self.at(1)
        w2 = work(self, [r"AP = \frac{10}{\cos 30^\circ} = \frac{20}{\sqrt{3}},\quad PC = \frac{20}{\cos 60^\circ} = 40"], y=w.get_bottom()[1] - 0.3, size=34)
        self.at(2)
        w3 = work(self, [r"AC^2 = \frac{400}{3} + 1600 = \frac{5200}{3}", r"AC \approx 41.6\text{ m}"], y=w2.get_bottom()[1] - 0.3, size=34, color=TEAL)
        self.finish()


class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        qline(self, "SSLC 2026 · Q37 OR · 4 marks", r"Tower AB, building DE = 10 m. Elevation of A: $30^\circ$ from C, $60^\circ$ from D. CB = $30\sqrt{3}$ m. Find BE and AD.")
        C, B, E = P(0.4, -2.5), P(4.6, -2.5), P(5.8, -2.5)
        A, D = P(4.6, 0.9), P(5.8, -1.4)
        Pp = P(4.6, -1.4)
        g = VGroup(ground(0.0, 6.5, -2.5), Line(B, A, color=SKY, stroke_width=7), Rectangle(width=0.5, height=1.1, stroke_color=LAV, stroke_width=3, fill_color=LAV, fill_opacity=0.25).move_to((D + E) / 2 + RIGHT * 0.25),
                   Line(C, A, color=AMBER, stroke_width=3.5), nm("C", C, DOWN), nm("B", B, DOWN), nm("E", E, DOWN), nm("A", A, UP), nm("D", D, UP), nm("P", Pp, LEFT),
                   ang_arc(C, B, A, AMBER, 0.9, r"30^\circ", 20, 0.35), mt("10", size=22, color=LAV).next_to(Line(D, E), RIGHT, buff=0.6), dim(C, B, r"30\sqrt{3}", MUTED, 0.5, 22))
        self.play(FadeIn(g), run_time=0.8)
        self.at(1)
        w = work(self, [r"AB = 30\sqrt{3}\tan 30^\circ = 30\text{ m}"], y=1.0, size=34)
        self.at(2)
        self.play(Create(DashedLine(D, Pp, color=MUTED, stroke_width=2.5)), Create(Line(D, A, color=TEAL, stroke_width=3.5)), FadeIn(ang_arc(D, Pp, A, TEAL, 0.45, r"60^\circ", 18, 0.32)), run_time=0.6)
        w2 = work(self, [r"AP = 30 - 10 = 20", r"BE = PD = \frac{20}{\tan 60^\circ} = \frac{20}{\sqrt{3}} \approx 11.5\text{ m}", r"AD = \frac{20}{\sin 60^\circ} = \frac{40}{\sqrt{3}} \approx 23.1\text{ m}"], y=w.get_bottom()[1] - 0.3, size=32, color=TEAL)
        self.finish()


class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        steps = VGroup(chip("1  copy the figure, mark every length and angle", TEAL, 28), chip("2  split with horizontals into right triangles", AMBER, 28),
                       chip("3  solve the triangle with two known values first", LAV, 28), chip("4  carry the answer into the next triangle", SKY, 28),
                       chip("5  √3 = 1.73 only when asked", CORAL, 28)).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, 0.2, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in steps], lag_ratio=0.35), run_time=2.2)
        self.at(1)
        self.clear_stage(0.5)
        hd = tx("Revision: solve again without the video", 36, AMBER, BOLD).move_to([0, 2.5, 0])
        its = [r"1. SSLC 2017 Q35: flag post, $30^\circ$ from C, $60^\circ$ after walking 6 m. Height?",
               r"2. SSLC 2020 Q36: 60 m tower; depressions $30^\circ$, $60^\circ$ of a pole's top and foot. Pole?",
               r"3. SSLC 2022 Q35 OR: 75 m lighthouse; ships at depressions $30^\circ$, $45^\circ$. Gap?",
               r"4. SSLC 2025 Q38: 6 m pole, $30^\circ$ from the tower's foot, $60^\circ$ to the tower top. CD, AC?"]
        pg = VGroup(*[T_(s, 30) for s in its]).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        if pg.width > 12.8:
            pg.scale_to_fit_width(12.8)
        pg.move_to([0, 0.1, 0])
        src = tx("answers in the source sheet", 20, MUTED).next_to(pg, DOWN, buff=0.3)
        self.play(FadeIn(hd), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in pg], lag_ratio=0.3), FadeIn(src), run_time=2.0)
        self.at(2)
        nx = chip("Chapters 1–14 complete  ·  All the best!", TEAL, 30).move_to([0, -3.1, 0])
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.6)
        self.finish()
