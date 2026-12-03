from manim import *
import json, numpy as np

T = json.load(open("/tmp/ap/timing.json"))
TAIL = 0.9  # seconds of visual tail after narration ends

BG = "#0B1026"
INK = "#F1F5F9"
MUTED = "#94A3B8"
TEAL = "#2EC4B6"
AMBER = "#FFB703"
CORAL = "#FF6B6B"
LAV = "#A78BFA"
PANEL = "#141B3A"
FONT = "Inter"

config.background_color = BG


def tx(s, size=36, color=INK, weight=MEDIUM, **kw):
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def seg(sid, i):
    m = T[sid]["marks"][i]
    return m[1]


class Base(Scene):
    sid = ""

    def sync(self, t):
        if t > self.time + 1e-3:
            self.wait(t - self.time)

    def finish(self):
        self.sync(T[self.sid]["dur"] + 0.05)
        keep = [m for m in self.mobjects if getattr(m, "_keep", False)]
        out = [m for m in self.mobjects if m not in keep]
        if out:
            self.play(*[FadeOut(m) for m in out], run_time=0.6)
        self.sync(T[self.sid]["dur"] + TAIL)

    def backdrop(self):
        # soft glow blobs + faint dot grid for depth
        blobs = VGroup()
        for c, pos, r in [(TEAL, [-5.5, 2.6, 0], 3.2), (LAV, [5.8, -2.4, 0], 3.6), (AMBER, [4.5, 3.4, 0], 1.8)]:
            for k in range(6):
                blobs.add(Circle(radius=r * (1 - k * 0.14), stroke_width=0,
                                 fill_color=c, fill_opacity=0.018 + k * 0.006).move_to(pos))
        dots = VGroup(*[Dot([x, y, 0], radius=0.012, color="#2A3563")
                        for x in np.arange(-7, 7.01, 0.5) for y in np.arange(-4, 4.01, 0.5)])
        brand = VGroup(
            RoundedRectangle(corner_radius=0.08, width=0.36, height=0.36, stroke_width=0,
                             fill_color=TEAL, fill_opacity=1),
            tx("360", 13, BG, BOLD),
        )
        brand[1].move_to(brand[0])
        name = tx("360Devraise", 20, INK, SEMIBOLD).next_to(brand, RIGHT, buff=0.14)
        b = VGroup(brand, name).to_corner(UL, buff=0.35)
        tag = tx("Class 10 Maths  ·  Arithmetic Progressions", 18, MUTED).to_corner(UR, buff=0.4)
        bg = VGroup(dots, blobs)
        for m in (bg, b, tag):
            m._keep = True
        self.add(bg, b, tag)


def tile(n, color=TEAL, w=1.35, h=1.1, size=48):
    box = RoundedRectangle(corner_radius=0.18, width=w, height=h, stroke_color=color,
                           stroke_width=3, fill_color=PANEL, fill_opacity=1)
    glow = RoundedRectangle(corner_radius=0.24, width=w + 0.16, height=h + 0.16,
                            stroke_color=color, stroke_width=8, stroke_opacity=0.18, fill_opacity=0)
    t = tx(str(n), size, INK, BOLD).move_to(box)
    return VGroup(glow, box, t)


def seat(color):
    back = RoundedRectangle(corner_radius=0.06, width=0.34, height=0.26, stroke_width=0,
                            fill_color=color, fill_opacity=1)
    base = RoundedRectangle(corner_radius=0.04, width=0.38, height=0.1, stroke_width=0,
                            fill_color=interpolate_color(ManimColor(color), ManimColor(BLACK), 0.35),
                            fill_opacity=1).next_to(back, DOWN, buff=0.03)
    return VGroup(back, base)


def tick_mark(color=TEAL, s=0.5):
    return VMobject(stroke_color=color, stroke_width=10).set_points_as_corners(
        [[-0.5, 0, 0], [-0.15, -0.35, 0], [0.55, 0.45, 0]]).scale(s)


def cross_mark(color=CORAL, s=0.4):
    return VGroup(Line([-0.5, -0.5, 0], [0.5, 0.5, 0]), Line([-0.5, 0.5, 0], [0.5, -0.5, 0])).set_stroke(
        color, 10).scale(s)


# ---------------------------------------------------------------- Scene 1
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop()
        # staircase growing by equal steps
        steps = VGroup()
        for i in range(5):
            r = RoundedRectangle(corner_radius=0.06, width=0.9, height=0.6 * (i + 1), stroke_width=0,
                                 fill_color=interpolate_color(ManimColor(TEAL), ManimColor(LAV), i / 4),
                                 fill_opacity=1)
            steps.add(r)
        steps.arrange(RIGHT, buff=0.08, aligned_edge=DOWN).move_to([-3.2, -0.6, 0])
        plus = VGroup(*[tx("+1", 22, AMBER, BOLD).next_to(steps[i], UP, buff=0.12) for i in range(1, 5)])
        q = tx("Same jump.  Every time.", 40, INK, SEMIBOLD).move_to([3.2, 0.4, 0])
        q2 = tx("What do we call this pattern?", 28, MUTED).next_to(q, DOWN, buff=0.3)
        self.play(LaggedStart(*[GrowFromEdge(s, DOWN) for s in steps], lag_ratio=0.25), run_time=2.2)
        self.play(LaggedStart(*[FadeIn(p, shift=0.2 * UP) for p in plus], lag_ratio=0.2), run_time=1.2)
        self.play(Write(q), run_time=1.0)
        self.sync(seg("s1", 1))
        self.play(FadeIn(q2, shift=0.2 * UP))
        # seats mini preview
        seats = VGroup(*[VGroup(*[seat(AMBER) for _ in range(n)]).arrange(RIGHT, buff=0.06)
                         for n in (4, 5, 6)]).arrange(DOWN, buff=0.15).scale(0.8).next_to(q2, DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=0.1 * DOWN) for r in seats], lag_ratio=0.3), run_time=1.4)
        self.sync(seg("s1", 2) + 0.3)
        self.play(*[FadeOut(m) for m in (steps, plus, q, q2, seats)], run_time=0.8)
        title = tx("Arithmetic Progression", 76, INK, BOLD)
        under = Line(LEFT * 4.6, RIGHT * 4.6, stroke_width=6).set_color([TEAL, LAV]).next_to(title, DOWN, buff=0.25)
        self.play(FadeIn(title, scale=0.9), Create(under), run_time=1.2)
        self.sync(seg("s1", 3) + 1.3)
        badge = VGroup(RoundedRectangle(corner_radius=0.3, width=2.4, height=1.1, stroke_width=0,
                                        fill_color=AMBER, fill_opacity=1), tx("AP", 60, BG, BOLD))
        badge[1].move_to(badge[0])
        badge.next_to(under, DOWN, buff=0.5)
        self.play(GrowFromCenter(badge), run_time=0.6)
        self.finish()


# ---------------------------------------------------------------- Scene 2
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        stage = VGroup(
            RoundedRectangle(corner_radius=0.2, width=7.5, height=0.8, stroke_width=0,
                             fill_color="#3B2F63", fill_opacity=1),
            tx("STAGE", 24, INK, BOLD),
        )
        stage[1].move_to(stage[0])
        stage.move_to([1.6, 2.65, 0])
        curtainL = VGroup(*[Line([-2.2 + 0.12 * k, 3.1, 0], [-2.2 + 0.12 * k, 2.25, 0], stroke_width=4,
                                 color="#B23A48") for k in range(4)])
        curtainR = curtainL.copy().shift(RIGHT * 7.2)
        hall = tx("School Auditorium", 28, INK, SEMIBOLD).move_to([-4.6, 2.65, 0])
        self.play(FadeIn(stage, shift=DOWN * 0.3), FadeIn(curtainL), FadeIn(curtainR), run_time=0.9)
        self.play(FadeIn(hall), run_time=0.5)
        counts = [8, 10, 12, 14]
        cols = [TEAL, "#4CB8D9", "#7C9CF0", LAV]
        ys = [1.45, 0.45, -0.6, -1.7]
        scales = [0.92, 1.0, 1.08, 1.16]
        rows = VGroup()
        self.rowlabels = VGroup()
        nums = VGroup()
        for i, (n, c, y, s) in enumerate(zip(counts, cols, ys, scales)):
            r = VGroup(*[seat(c) for _ in range(n)]).arrange(RIGHT, buff=0.09).scale(s).move_to([0.4, y, 0])
            rows.add(r)
            lab = tx(f"Row {i + 1}", 24, MUTED, SEMIBOLD).move_to([-5.6, y, 0], aligned_edge=LEFT)
            self.rowlabels.add(lab)
            nb = tile(n, c, w=0.95, h=0.75, size=34).move_to([5.75, y, 0])
            nums.add(nb)
        for i in range(4):
            self.sync(seg("s2", i + 1))
            self.play(FadeIn(self.rowlabels[i], shift=RIGHT * 0.2), run_time=0.25)
            self.play(LaggedStart(*[FadeIn(s, scale=0.4, shift=0.15 * UP) for s in rows[i]],
                                  lag_ratio=0.08), run_time=1.1)
            self.play(FadeIn(nums[i], scale=0.6), run_time=0.3)
        self.sync(seg("s2", 5))
        nt_ = tx("Illustrative real-life example (not from the textbook)", 22, AMBER)
        note = VGroup(RoundedRectangle(corner_radius=0.18, width=nt_.width + 0.8, height=0.62, stroke_color=AMBER,
                                       stroke_width=2, fill_color=PANEL, fill_opacity=0.95), nt_)
        note[1].move_to(note[0])
        note.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(note, shift=UP * 0.2))
        self.finish()


# ---------------------------------------------------------------- shared sequence row
def seq_row(vals, color=TEAL, y=0.6):
    ts = VGroup(*[tile(v, color) for v in vals]).arrange(RIGHT, buff=1.25).move_to([0, y, 0])
    commas = VGroup(*[tx(",", 48, MUTED, BOLD).next_to(ts[i], RIGHT, buff=0.5).shift(DOWN * 0.15)
                      for i in range(len(vals) - 1)])
    return ts, commas


# ---------------------------------------------------------------- Scene 3
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        # recreate number column from scene 2, then fly into a row
        cols = [TEAL, "#4CB8D9", "#7C9CF0", LAV]
        ys = [1.45, 0.45, -0.6, -1.7]
        col = VGroup(*[tile(n, c, w=0.95, h=0.75, size=34).move_to([5.75, y, 0])
                       for n, c, y in zip([8, 10, 12, 14], cols, ys)])
        self.add(col)
        ts, commas = seq_row([8, 10, 12, 14])
        self.play(*[Transform(col[i], ts[i]) for i in range(4)], run_time=1.4, rate_func=smooth)
        self.play(FadeIn(commas), run_time=0.4)
        self.sync(seg("s3", 1))
        for i, t in enumerate(seg_times := [seg("s3", 1) + k * 0.48 for k in range(4)]):
            self.sync(t)
            self.play(Indicate(col[i], color=AMBER, scale_factor=1.15), run_time=0.45)
        self.sync(seg("s3", 2))
        lbl = tx("Sequence  (a list of numbers in a definite order)", 30, INK, SEMIBOLD).move_to([0, 2.3, 0])
        arr = Arrow(LEFT * 5.6, RIGHT * 5.6, buff=0, stroke_width=5, color=MUTED,
                    max_tip_length_to_length_ratio=0.03).move_to([0, -0.4, 0])
        self.play(FadeIn(lbl, shift=DOWN * 0.2), GrowArrow(arr), run_time=1.0)
        self.sync(seg("s3", 3))
        term = tx("Each number = a term", 30, AMBER, SEMIBOLD).move_to([0, -1.15, 0])
        self.play(FadeIn(term, shift=UP * 0.2),
                  LaggedStart(*[c[0].animate.set_stroke(opacity=0.6) for c in col], lag_ratio=0.1), run_time=0.9)
        self.sync(seg("s3", 4))
        names = ["1st term", "2nd term", "3rd term", "4th term"]
        tags = VGroup(*[tx(n, 22, MUTED).next_to(col[i], UP, buff=0.22) for i, n in enumerate(names)])
        self.play(FadeOut(term), LaggedStart(*[FadeIn(t, shift=DOWN * 0.15) for t in tags], lag_ratio=0.4),
                  run_time=2.4)
        self.sync(seg("s3", 5))
        br = RoundedRectangle(corner_radius=0.25, width=4.0, height=1.5, stroke_color=AMBER,
                              stroke_width=4).move_to(VGroup(col[0], col[1]))
        cons = tx("consecutive terms", 30, AMBER, SEMIBOLD).next_to(br, DOWN, buff=0.75)
        self.play(Create(br), FadeIn(cons, shift=UP * 0.2), run_time=1.0)
        self.wait(1.2)
        self.play(br.animate.move_to(VGroup(col[1], col[2])), cons.animate.shift(RIGHT * (col[1].get_x() - col[0].get_x())),
                  run_time=0.9)
        self.wait(0.6)
        self.play(br.animate.move_to(VGroup(col[2], col[3])), cons.animate.shift(RIGHT * (col[1].get_x() - col[0].get_x())),
                  run_time=0.9)
        self.finish()


# ---------------------------------------------------------------- Scene 4
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        ts, commas = seq_row([8, 10, 12, 14], y=1.0)
        q = tx("How much does each row grow?", 34, INK, SEMIBOLD).move_to([0, 2.6, 0])
        self.play(FadeIn(ts), FadeIn(commas), run_time=0.6)
        self.play(Write(q), run_time=1.0)
        self.sync(seg("s4", 1))
        hint = tx("next term  −  previous term", 28, MUTED).move_to([0, -0.4, 0])
        self.play(FadeIn(hint, shift=UP * 0.2))
        eqs = VGroup()
        arcs = VGroup()
        pairs = [(10, 8), (12, 10), (14, 12)]
        for k, (b, a) in enumerate(pairs):
            self.sync(seg("s4", 2 + k))
            if k == 0:
                self.play(FadeOut(hint), run_time=0.3)
            arc = CurvedArrow(ts[k].get_bottom() + DOWN * 0.1, ts[k + 1].get_bottom() + DOWN * 0.1,
                              angle=PI / 2.2, color=AMBER, stroke_width=4)
            plus = tx("+2", 30, AMBER, BOLD).next_to(arc, DOWN, buff=0.08)
            e = VGroup(tx(f"{b} − {a} = ", 38, INK, SEMIBOLD), tx("2", 42, AMBER, BOLD)).arrange(RIGHT, buff=0.12)
            e.move_to([(-4.2 + 4.2 * k), -1.7, 0])
            self.play(Create(arc), FadeIn(plus, scale=0.5),
                      Indicate(ts[k + 1], color=AMBER, scale_factor=1.08), run_time=0.8)
            self.play(FadeIn(e, shift=UP * 0.25), run_time=0.5)
            arcs.add(VGroup(arc, plus))
            eqs.add(e)
        self.sync(seg("s4", 5))
        self.play(*[Circumscribe(e[1], Circle, color=AMBER, run_time=1.0) for e in eqs])
        bt_ = tx("Difference between consecutive terms is CONSTANT", 28, BG, BOLD)
        banner = VGroup(RoundedRectangle(corner_radius=0.25, width=bt_.width + 1.0, height=0.9, stroke_width=0,
                                         fill_color=TEAL, fill_opacity=1), bt_)
        banner[1].move_to(banner[0])
        banner.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(banner, shift=UP * 0.3), run_time=0.7)
        self.finish()


# ---------------------------------------------------------------- Scene 5
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        hdr = tx("Textbook definition", 26, TEAL, SEMIBOLD).move_to([0, 2.75, 0])
        self.play(FadeIn(hdr, shift=DOWN * 0.2), run_time=0.6)
        self.sync(seg("s5", 1))
        card = RoundedRectangle(corner_radius=0.3, width=12.8, height=2.7, stroke_color=TEAL,
                                stroke_width=2, fill_color=PANEL, fill_opacity=0.97).move_to([0, 1.0, 0])
        bar = Rectangle(width=0.12, height=2.5, stroke_width=0, fill_color=TEAL, fill_opacity=1) \
            .next_to(card.get_left(), RIGHT, buff=0.25)
        lines = [
            "An arithmetic progression is a list of numbers",
            "in which each term is obtained by adding a fixed number",
            "to the preceding term except the first term.",
        ]
        para = VGroup(*[Text(l, font=FONT, font_size=30, color=INK, weight=MEDIUM,
                             t2c={"fixed number": AMBER, "preceding term": AMBER, "arithmetic progression": TEAL})
                        for l in lines]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        para.move_to(card).align_to(bar, LEFT).shift(RIGHT * 0.45)
        src = tx("Source: KTBS Class 10 Mathematics textbook, chapter Arithmetic Progressions",
                 16, MUTED).next_to(card, DOWN, buff=0.15).align_to(card, RIGHT)
        self.play(FadeIn(card), GrowFromEdge(bar, DOWN), run_time=0.6)
        for k, l in enumerate(para):
            self.play(AddTextLetterByLetter(l), run_time=2.2)
        self.play(FadeIn(src), run_time=0.4)
        self.sync(seg("s5", 2))
        # number line jumps
        nl = NumberLine(x_range=[6, 16, 2], length=9, include_numbers=False, color=MUTED, stroke_width=3)
        nl.move_to([0, -2.2, 0])
        labels = VGroup(*[tx(str(v), 26, INK, SEMIBOLD).next_to(nl.n2p(v), DOWN, buff=0.2) for v in range(6, 17, 2)])
        self.play(Create(nl), FadeIn(labels), run_time=0.7)
        dot = Dot(nl.n2p(8), radius=0.14, color=TEAL)
        self.play(FadeIn(dot, scale=0.3), Indicate(labels[1], color=TEAL), run_time=0.5)
        jumps = VGroup()
        for v in (8, 10, 12):
            a = ArcBetweenPoints(nl.n2p(v) + UP * 0.15, nl.n2p(v + 2) + UP * 0.15, angle=-PI / 1.6,
                                 color=AMBER, stroke_width=4)
            p = tx("+2", 24, AMBER, BOLD).next_to(a, UP, buff=0.05)
            self.play(Create(a), FadeIn(p), dot.animate.move_to(nl.n2p(v + 2)), run_time=0.6)
            jumps.add(a, p)
        self.sync(seg("s5", 3))
        self.play(*[FadeOut(m) for m in (nl, labels, dot, jumps)], run_time=0.5)
        ts, commas = seq_row([1, 2, 4, 8], color=CORAL, y=-1.4)
        VGroup(ts, commas).scale(0.75).move_to([-0.8, -1.45, 0])
        self.play(FadeIn(ts), FadeIn(commas), run_time=0.6)
        self.sync(seg("s5", 4))
        diffs = VGroup()
        for k, d in enumerate([1, 2, 4]):
            t = tx(f"+{d}", 26, CORAL, BOLD).move_to((ts[k].get_center() + ts[k + 1].get_center()) / 2 + DOWN * 0.75)
            diffs.add(t)
        self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.15) for d in diffs], lag_ratio=0.35), run_time=1.3)
        x = cross_mark().next_to(ts, RIGHT, buff=0.6)
        nap = tx("Not an AP", 28, CORAL, BOLD).next_to(x, RIGHT, buff=0.25)
        self.play(Create(x), FadeIn(nap), run_time=0.6)
        self.finish()


# ---------------------------------------------------------------- Scene 6
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        ts, commas = seq_row([8, 10, 12, 14], y=0.9)
        hd = tx("Two values describe every AP", 34, INK, SEMIBOLD).move_to([0, 2.6, 0])
        self.play(FadeIn(ts), FadeIn(commas), Write(hd), run_time=1.0)
        self.sync(seg("s6", 1))
        ring = SurroundingRectangle(ts[0], color=TEAL, buff=0.12, corner_radius=0.2, stroke_width=5)
        acard = VGroup(RoundedRectangle(corner_radius=0.2, width=4.6, height=1.3, stroke_color=TEAL, stroke_width=3,
                                        fill_color=PANEL, fill_opacity=1),
                       VGroup(tx("First term", 24, MUTED), tx("a = 8", 46, TEAL, BOLD)).arrange(DOWN, buff=0.1))
        acard[1].move_to(acard[0])
        acard.move_to([-3.4, -1.2, 0])
        link = Line(ring.get_bottom(), acard.get_top(), color=TEAL, stroke_width=3)
        self.play(Create(ring), run_time=0.5)
        self.play(Create(link), FadeIn(acard, shift=UP * 0.2), run_time=0.8)
        self.sync(seg("s6", 2))
        dcard = VGroup(RoundedRectangle(corner_radius=0.2, width=5.6, height=1.3, stroke_color=AMBER, stroke_width=3,
                                        fill_color=PANEL, fill_opacity=1),
                       VGroup(tx("Common difference", 24, MUTED), tx("d = ?", 46, AMBER, BOLD)).arrange(DOWN, buff=0.1))
        dcard[1].move_to(dcard[0])
        dcard.move_to([3.6, -1.2, 0])
        arcs = VGroup(*[CurvedArrow(ts[k].get_top() + UP * 0.1, ts[k + 1].get_top() + UP * 0.1, angle=-PI / 2.4,
                                    color=AMBER, stroke_width=4) for k in range(3)])
        self.play(FadeIn(dcard, shift=UP * 0.2), FadeOut(hd), LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.3),
                  run_time=1.4)
        self.sync(seg("s6", 3))
        rule = tx("d  =  a term  −  the term before it", 32, INK, SEMIBOLD).move_to([0, 2.65, 0])
        self.play(FadeIn(rule, shift=DOWN * 0.2), run_time=0.7)
        self.sync(seg("s6", 4))
        newd = tx("d = 10 − 8 = 2", 42, AMBER, BOLD).move_to(dcard[1][1])
        self.play(Indicate(ts[1], color=AMBER), Indicate(ts[0], color=AMBER), run_time=0.8)
        self.play(Transform(dcard[1][1], newd), run_time=0.8)
        self.sync(seg("s6", 5))
        warn = VGroup(tx("✓  10 − 8", 30, TEAL, BOLD), tx("✗  8 − 10", 30, CORAL, BOLD)).arrange(RIGHT, buff=1.0)
        warn.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(warn, shift=UP * 0.2), Circumscribe(rule, color=AMBER), run_time=1.0)
        self.finish()


# ---------------------------------------------------------------- Scene 7
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        badge = VGroup(RoundedRectangle(corner_radius=0.35, width=3.6, height=0.8, stroke_width=0,
                                        fill_color=AMBER, fill_opacity=1), tx("YOUR TURN", 32, BG, BOLD))
        badge[1].move_to(badge[0])
        badge.move_to([0, 2.55, 0])
        self.play(GrowFromCenter(badge), run_time=0.6)
        self.sync(seg("s7", 1))
        ts, commas = seq_row([5, 10, 15, 20], color=LAV, y=0.9)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3, scale=0.8) for t in ts], lag_ratio=0.3),
                  FadeIn(commas), run_time=2.0)
        self.sync(seg("s7", 2))
        qs = VGroup(tx("1.  Is it an AP?", 32, INK, SEMIBOLD),
                    tx("2.  What is the common difference?", 32, INK, SEMIBOLD)).arrange(DOWN, buff=0.25,
                                                                                          aligned_edge=LEFT)
        qs.move_to([0, -1.2, 0])
        self.play(FadeIn(qs[0], shift=RIGHT * 0.2), run_time=0.5)
        self.wait(0.9)
        self.play(FadeIn(qs[1], shift=RIGHT * 0.2), run_time=0.5)
        self.sync(seg("s7", 3))
        # countdown ring
        pause_start = seg("s7", 5) - 4.0
        ringbg = Circle(radius=0.55, stroke_color="#2A3563", stroke_width=10).move_to([5.6, -1.2, 0])
        num = tx("4", 40, AMBER, BOLD).move_to(ringbg)
        think = tx("Think…", 26, MUTED).next_to(ringbg, DOWN, buff=0.2)
        self.play(FadeIn(ringbg), FadeIn(num), FadeIn(think), run_time=0.4)
        self.sync(pause_start)
        arc = Arc(radius=0.55, start_angle=PI / 2, angle=-TAU * 0.001, color=AMBER, stroke_width=10).move_to(ringbg)
        self.add(arc)
        for s in (3, 2, 1, 0):
            target = Arc(radius=0.55, start_angle=PI / 2, angle=-TAU * (4 - s) / 4 + 1e-4, color=AMBER,
                         stroke_width=10).shift(ringbg.get_center())
            self.play(Transform(arc, target), Transform(num, tx(str(s) if s else "✓", 40, AMBER, BOLD).move_to(ringbg)),
                      run_time=1.0, rate_func=linear)
        self.sync(seg("s7", 5))
        self.play(FadeOut(VGroup(ringbg, num, think, arc)), FadeOut(qs), run_time=0.5)
        self.sync(seg("s7", 6))
        eqs = VGroup()
        for k, (b, a) in enumerate([(10, 5), (15, 10), (20, 15)]):
            arcm = CurvedArrow(ts[k].get_bottom() + DOWN * 0.1, ts[k + 1].get_bottom() + DOWN * 0.1,
                               angle=PI / 2.2, color=AMBER, stroke_width=4)
            e = VGroup(tx(f"{b} − {a} = ", 34, INK, SEMIBOLD), tx("5", 38, AMBER, BOLD)).arrange(RIGHT, buff=0.1)
            e.move_to([(-4.2 + 4.2 * k), -1.0, 0])
            self.play(Create(arcm), FadeIn(e, shift=UP * 0.2), run_time=0.8)
            eqs.add(VGroup(arcm, e))
            self.wait(1.15)
        self.sync(seg("s7", 7))
        ans = VGroup(tick_mark(TEAL, 0.55), tx("Yes, it is an AP", 36, TEAL, BOLD)).arrange(RIGHT, buff=0.35)
        ad = tx("a = 5      d = 5", 40, AMBER, BOLD)
        res = VGroup(ans, ad).arrange(DOWN, buff=0.3)
        panel = RoundedRectangle(corner_radius=0.25, width=8.0, height=2.0, stroke_color=TEAL, stroke_width=3,
                                 fill_color=PANEL, fill_opacity=0.97)
        VGroup(panel, res).to_edge(DOWN, buff=0.3)
        res.move_to(panel)
        self.play(FadeIn(panel), Create(ans[0]), FadeIn(ans[1]), run_time=0.9)
        self.wait(1.3)
        self.play(FadeIn(ad, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ---------------------------------------------------------------- Scene 8
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        hd = tx("Quick recap", 44, INK, BOLD).move_to([0, 2.75, 0])
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
        items = [
            ("Sequence", "a list of numbers in a definite order", TEAL),
            ("AP", "each term = previous term + the same fixed number", LAV),
            ("a and d", "a = first term,  d = a term − the term before it", AMBER),
            ("Check", "differences not all equal  →  not an AP", CORAL),
        ]
        cards = VGroup()
        for name, desc, c in items:
            box = RoundedRectangle(corner_radius=0.18, width=12.4, height=0.95, stroke_color=c, stroke_width=2,
                                   fill_color=PANEL, fill_opacity=0.97)
            chip = RoundedRectangle(corner_radius=0.14, width=2.0, height=0.62, stroke_width=0, fill_color=c,
                                    fill_opacity=1)
            ct = tx(name, 24, BG, BOLD).move_to(chip)
            d = tx(desc, 25, INK)
            row = VGroup(VGroup(chip, ct), d).arrange(RIGHT, buff=0.45)
            row.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.25)
            cards.add(VGroup(box, row))
        cards.arrange(DOWN, buff=0.22).move_to([0, -0.45, 0])
        for k in range(4):
            self.sync(seg("s8", k + 1))
            self.play(FadeIn(cards[k], shift=RIGHT * 0.4), run_time=0.6)
        self.sync(seg("s8", 5))
        self.play(FadeOut(cards), FadeOut(hd), run_time=0.6)
        nxt = tx("NEXT VIDEO", 24, TEAL, BOLD)
        nt = tx("The nth term of an AP", 52, INK, BOLD)
        g = VGroup(nxt, nt).arrange(DOWN, buff=0.25).move_to([0, 0.5, 0])
        brand = tx("360Devraise  ·  Karnataka SSLC Mathematics", 26, MUTED).next_to(g, DOWN, buff=0.7)
        self.play(FadeIn(nxt, shift=UP * 0.2), FadeIn(nt, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(brand), run_time=0.6)
        self.finish()
