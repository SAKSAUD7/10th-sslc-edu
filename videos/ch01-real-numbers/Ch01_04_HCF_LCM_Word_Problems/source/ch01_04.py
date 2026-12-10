from ace_style import *


def kind_chip(kind):
    return chip("HCF problem" if kind == "H" else "LCM problem", TEAL if kind == "H" else AMBER, 24)


def work(lines, x=-6.3, y=0.2, size=42, buff=0.28):
    g = VGroup(*[mt(l, size=size) if isinstance(l, str) else l for l in lines]).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    g.move_to([0, y, 0]).align_to([x, 0, 0], LEFT)
    return g


# ------------------------------------------------------------------ S1
class S1(Base):
    sid = "s1"

    def construct(self):
        self.backdrop(tag=False)
        words = ["runners", "tiles", "garlands", "soldiers", "books", "rods"]
        cols = [AMBER, TEAL, CORAL, LAV, SKY, GREEN]
        cl = VGroup(*[chip(w, c, 28) for w, c in zip(words, cols)])
        pos = [[-4.5, 1.6], [-0.5, 2.1], [3.8, 1.5], [-3.6, -1.2], [0.6, -1.7], [4.4, -1.0]]
        for c, p in zip(cl, pos):
            c.move_to([p[0], p[1], 0])
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cl], lag_ratio=0.15), run_time=1.6)
        self.at(1)
        self.play(*[c.animate.move_to(ORIGIN).set_opacity(0) for c in cl], run_time=1.0)
        q = tx("one hidden question", 44, INK, BOLD)
        self.play(FadeIn(q, scale=0.8), run_time=0.6)
        self.at(2)
        self.play(q.animate.shift(UP * 1.5), run_time=0.5)
        a = VGroup(chip("SPLIT into biggest equal parts?", TEAL, 30), tx("or", 30, MUTED),
                   chip("WAIT for things to line up again?", AMBER, 30)).arrange(DOWN, buff=0.35)
        self.play(FadeIn(a[0], shift=RIGHT * 0.3), run_time=0.6)
        self.play(FadeIn(a[1]), FadeIn(a[2], shift=LEFT * 0.3), run_time=0.8)
        self.at(4)
        self.clear_stage(0.6)
        t = VGroup(tx("HCF & LCM", 84, INK, BOLD), tx("Word Problems", 56, INK, SEMIBOLD)).arrange(DOWN, buff=0.15)
        t[1].set_color_by_gradient(TEAL, AMBER)
        t.move_to([0, 0.5, 0])
        sub = chip("Chapter 1  ·  Real Numbers  ·  Video 4", TEAL, 26).next_to(t, DOWN, buff=0.5)
        self.play(FadeIn(t, scale=0.92), run_time=1.0)
        self.play(FadeIn(sub, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S2 decision guide
class S2(Base):
    sid = "s2"

    def construct(self):
        self.backdrop()
        h = tx("Decision guide", 42, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        L = card(6.0, 5.0, TEAL, PANEL).move_to([-3.25, -0.6, 0])
        R = card(6.0, 5.0, AMBER, PANEL).move_to([3.25, -0.6, 0])
        # HCF icon: bar cut into equal pieces
        bar = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.8, height=0.32, stroke_width=0, fill_color=TEAL,
                                        fill_opacity=1) for _ in range(4)]).arrange(RIGHT, buff=0.1)
        # LCM icon: cycle arrows
        cyc = VGroup(Arc(radius=0.4, start_angle=0.3, angle=2.6, color=AMBER, stroke_width=6).add_tip(tip_length=0.18),
                     Arc(radius=0.4, start_angle=3.44, angle=2.6, color=AMBER, stroke_width=6).add_tip(tip_length=0.18))
        lh = VGroup(chip("HCF", TEAL, 34), bar).arrange(RIGHT, buff=0.4).move_to(L.get_top() + DOWN * 0.6)
        rh = VGroup(chip("LCM", AMBER, 34), cyc).arrange(RIGHT, buff=0.4).move_to(R.get_top() + DOWN * 0.6)
        self.at(1)
        ld = para(["splitting · sharing · cutting", "packing into equal groups"], 26, INK, MEDIUM, 0.12)
        ld.next_to(lh, DOWN, buff=0.35)
        self.play(FadeIn(L), FadeIn(lh), run_time=0.7)
        self.play(FadeIn(ld, shift=UP * 0.2), run_time=0.6)
        self.at(2)
        kw1 = VGroup(*[chip(w, PANEL2, 22, TEAL) for w in ("largest", "greatest", "maximum", "divides exactly")])
        kw1.arrange_in_grid(2, 2, buff=0.18).next_to(ld, DOWN, buff=0.35)
        n1 = tx("answer ≤ the given numbers", 22, MUTED).next_to(kw1, DOWN, buff=0.3)
        self.play(LaggedStart(*[FadeIn(k, scale=0.7) for k in kw1], lag_ratio=0.15), FadeIn(n1), run_time=1.2)
        self.at(3)
        rd = para(["repeating cycles", "things happening together"], 26, INK, MEDIUM, 0.12).next_to(rh, DOWN, buff=0.35)
        self.play(FadeIn(R), FadeIn(rh), run_time=0.7)
        self.play(FadeIn(rd, shift=UP * 0.2), Rotate(cyc, -PI, rate_func=smooth), run_time=0.8)
        self.at(4)
        kw2 = VGroup(*[chip(w, PANEL2, 22, AMBER) for w in ("least", "minimum", "meet again", "same time")])
        kw2.arrange_in_grid(2, 2, buff=0.18).next_to(rd, DOWN, buff=0.35)
        n2 = tx("answer ≥ the given numbers", 22, MUTED).next_to(kw2, DOWN, buff=0.3)
        self.play(LaggedStart(*[FadeIn(k, scale=0.7) for k in kw2], lag_ratio=0.15), FadeIn(n2), run_time=1.2)
        self.finish()


# ------------------------------------------------------------------ S3 Sonia & Ravi
class S3(Base):
    sid = "s3"

    def construct(self):
        self.backdrop()
        b = exam_badge("Textbook  ·  Exercise 1.1  Q7", color=LAV).move_to([-3.9, 2.85, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        qc = qcard([r"There is a circular path around a sports field. Sonia takes $18$ minutes to drive one round",
                    r"of the field, while Ravi takes $12$ minutes for the same. Suppose they both start at the same",
                    r"point and at the same time, and go in the same direction. After how many minutes will they",
                    r"meet again at the starting point?"], "", y=1.25, size=29)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=1.0)
        self.at(2, -0.6)
        self.play(FadeOut(qc[1]), run_time=0.5)
        c = Circle(radius=1.75, color=MUTED, stroke_width=10).move_to([-3.2, -0.3, 0])
        inner = Circle(radius=1.45, color="#2A3563", stroke_width=2).move_to(c)
        start = VGroup(Line(c.point_at_angle(PI / 2) + DOWN * 0.25, c.point_at_angle(PI / 2) + UP * 0.25, color=INK,
                            stroke_width=5), tx("START", 18, INK, BOLD).next_to(c.point_at_angle(PI / 2), UP, buff=0.3))
        t = ValueTracker(0)

        def pos(T, r):
            a = PI / 2 - 2 * PI * t.get_value() / T
            return c.get_center() + r * np.array([np.cos(a), np.sin(a), 0])

        rv = always_redraw(lambda: Dot(pos(12, 1.88), radius=0.16, color=TEAL))
        sn = always_redraw(lambda: Dot(pos(18, 1.62), radius=0.16, color=AMBER))
        clock = always_redraw(lambda: tx(f"{t.get_value():4.1f} min", 36, INK, BOLD).move_to(c))
        leg = VGroup(VGroup(Dot(color=TEAL), tx("Ravi · 12 min", 24, TEAL)).arrange(RIGHT, buff=0.15),
                     VGroup(Dot(color=AMBER), tx("Sonia · 18 min", 24, AMBER)).arrange(RIGHT, buff=0.15)) \
            .arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(c, DOWN, buff=0.35)
        self.play(Create(c), FadeIn(inner), FadeIn(start), FadeIn(leg), run_time=0.8)
        self.add(rv, sn, clock)
        self.play(t.animate.set_value(12), run_time=3.0, rate_func=linear)
        m1 = chip("12: Ravi only", TEAL, 22).move_to([2.6, 1.6, 0])
        self.play(FadeIn(m1), run_time=0.4)
        self.at(3)
        self.play(t.animate.set_value(18), run_time=1.6, rate_func=linear)
        m2 = chip("18: Sonia only", AMBER, 22).next_to(m1, DOWN, buff=0.2)
        self.play(FadeIn(m2), run_time=0.4)
        self.at(4)
        self.play(t.animate.set_value(36), run_time=3.2, rate_func=linear)
        m3 = chip("36: together!", CORAL, 26).next_to(m2, DOWN, buff=0.2)
        self.play(FadeIn(m3, scale=1.3), Flash(c.point_at_angle(PI / 2), color=CORAL), run_time=0.7)
        self.at(5)
        self.play(FadeOut(VGroup(m1, m2, m3)), run_time=0.4)
        kc = kind_chip("L").move_to([2.6, 1.7, 0])
        w = work([r"18 = 2 \times 3^2", r"12 = 2^2 \times 3"], x=0.5, y=0.55, size=44)
        self.play(FadeIn(kc), Write(w), run_time=1.4)
        self.at(6)
        ans = mt(r"\text{LCM} = 2^2 \times 3^2 = 36", size=44, color=AMBER).next_to(w, DOWN, buff=0.35).align_to(w, LEFT)
        self.play(Write(ans), run_time=1.0)
        fin = boxed(tx("They meet after 36 minutes", 26, AMBER, BOLD), AMBER).next_to(ans, DOWN, buff=0.45).align_to(w, LEFT)
        self.play(FadeIn(fin, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S4 MQP-2 Q24 books
class S4(Base):
    sid = "s4"

    def construct(self):
        self.backdrop()
        b = exam_badge("KSEAB Model Question Paper 2 (2026-27)  ·  Q24", color=LAV).move_to([-2.6, 2.85, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        qc = qcard([r"In a school, there are $45$ and $54$ students in A and B sections of 10th standard",
                    r"respectively. Find the minimum number of books to be purchased for the school library",
                    r"so that when distributed to section-A or section-B separately such that each student",
                    r"gets equal number of books."], "", y=1.05, size=29)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=1.0)
        self.at(2)
        self.play(FadeOut(qc[1]), run_time=0.5)
        kc = kind_chip("L").move_to([-4.6, 1.9, 0])
        why = tx("minimum  ·  shared equally by 45 OR by 54", 24, MUTED).next_to(kc, RIGHT, buff=0.35)
        self.play(FadeIn(kc), FadeIn(why), run_time=0.7)
        self.at(3)
        w = work([r"45 = 3^2 \times 5", r"54 = 2 \times 3^3"], x=-5.8, y=0.6, size=44)
        self.play(Write(w), run_time=1.4)
        self.at(4)
        ans = mt(r"\text{LCM} = 2 \times 3^3 \times 5 = 270", size=46, color=AMBER).move_to([2.6, 0.6, 0])
        self.play(Write(ans), run_time=1.1)
        self.at(5)
        fin = VGroup(boxed(tx("270 books", 34, AMBER, BOLD), AMBER),
                     VGroup(chip("A: 270 ÷ 45 = 6 each", TEAL, 22), chip("B: 270 ÷ 54 = 5 each", LAV, 22))
                     .arrange(DOWN, buff=0.15)).arrange(RIGHT, buff=0.5).next_to(ans, DOWN, buff=0.5)
        self.play(FadeIn(fin, shift=UP * 0.2), run_time=0.8)
        self.finish()


# ------------------------------------------------------------------ S5 garlands
class S5(Base):
    sid = "s5"

    def construct(self):
        self.backdrop()
        b = exam_badge("KSEAB LBA Question Bank  ·  Unit 1 Q76 (tagged SLP 2026)", color=LAV).move_to([-2.2, 2.85, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        qc = qcard([r"Two students A and B are preparing rose garlands by using $24$ roses and $60$ roses",
                    r"respectively for each garland. After making a few garlands the number of flowers used by",
                    r"them are equal. Find the least number of roses equally used by them to make the garlands",
                    r"and find how many such garlands have been prepared by them."], "", y=1.05, size=29)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=1.0)
        self.at(2)
        self.play(FadeOut(qc[1]), run_time=0.5)
        kc = kind_chip("L").move_to([-4.6, 1.9, 0])
        why = tx("equal totals  ·  least", 24, MUTED).next_to(kc, RIGHT, buff=0.35)
        self.play(FadeIn(kc), FadeIn(why), run_time=0.7)
        self.at(3)
        w = work([r"24 = 2^3 \times 3", r"60 = 2^2 \times 3 \times 5",
                  mt(r"\text{LCM} = 2^3 \times 3 \times 5 = 120", size=42, color=AMBER)], x=-6.2, y=0.3, size=42)
        self.play(Write(w), run_time=2.4)
        self.at(4)

        def garland(r, col):
            ring = Circle(radius=r, color=col, stroke_width=5)
            dots = VGroup(*[Dot(ring.point_at_angle(a), radius=0.05, color=CORAL) for a in np.linspace(0, TAU, 12, endpoint=False)])
            return VGroup(ring, dots)

        ga = VGroup(*[garland(0.28, TEAL) for _ in range(5)]).arrange(RIGHT, buff=0.15)
        gb = VGroup(*[garland(0.42, LAV) for _ in range(2)]).arrange(RIGHT, buff=0.2)
        la = tx("A: 120 ÷ 24 = 5 garlands", 26, TEAL, SEMIBOLD)
        lb = tx("B: 120 ÷ 60 = 2 garlands", 26, LAV, SEMIBOLD)
        GA = VGroup(la, ga).arrange(DOWN, buff=0.2)
        GB = VGroup(lb, gb).arrange(DOWN, buff=0.2)
        VGroup(GA, GB).arrange(DOWN, buff=0.4).move_to([3.4, 0.0, 0])
        self.play(FadeIn(la), LaggedStart(*[Create(g) for g in ga], lag_ratio=0.2), run_time=1.4)
        self.play(FadeIn(lb), LaggedStart(*[Create(g) for g in gb], lag_ratio=0.2), run_time=1.0)
        self.finish()


# ------------------------------------------------------------------ S6 tiles
class S6(Base):
    sid = "s6"

    def construct(self):
        self.backdrop()
        b = exam_badge("KSEAB LBA Question Bank  ·  Unit 1 Q73 (tagged SLP 2026)", color=LAV).move_to([-2.2, 2.85, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        qc = qcard([r"The floor of an auditorium is to be paved completely with square tiles. The length and",
                    r"breadth of the floor are $112$ feet and $72$ feet respectively. Find the maximum side length",
                    r"of the square tiles which can be used to exactly fit the area of the floor. Also calculate",
                    r"the total number of tiles required for the flooring of the auditorium."], "", y=1.05, size=29)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=1.0)
        self.at(2)
        self.play(FadeOut(qc[1]), run_time=0.5)
        kc = kind_chip("H").move_to([-4.6, 1.9, 0])
        why = tx("maximum  ·  fits exactly in both sides", 24, MUTED).next_to(kc, RIGHT, buff=0.35)
        self.play(FadeIn(kc), FadeIn(why), run_time=0.7)
        u = 0.042
        floor = Rectangle(width=112 * u, height=72 * u, stroke_color=INK, stroke_width=3, fill_color=PANEL2,
                          fill_opacity=1).move_to([2.9, -0.55, 0])
        lw = tx("112 ft", 22, MUTED).next_to(floor, DOWN, buff=0.12)
        bw = tx("72 ft", 22, MUTED).next_to(floor, LEFT, buff=0.12)
        self.play(FadeIn(floor), FadeIn(lw), FadeIn(bw), run_time=0.6)
        self.at(3)
        w = work([r"112 = 2^4 \times 7", r"72 = 2^3 \times 3^2"], x=-6.3, y=0.6, size=44)
        self.play(Write(w), run_time=1.4)
        self.at(4)
        h = mt(r"\text{HCF} = 2^3 = 8", size=46, color=TEAL).next_to(w, DOWN, buff=0.35).align_to(w, LEFT)
        self.play(Write(h), run_time=0.8)
        tiles = VGroup()
        x0, y0 = floor.get_corner(UL)[0], floor.get_corner(UL)[1]
        s = 8 * u
        for i in range(9):
            for j in range(14):
                tiles.add(Square(side_length=s * 0.92, stroke_width=0, fill_color=interpolate_color(
                    ManimColor(TEAL), ManimColor(LAV), (i + j) / 22), fill_opacity=0.9).move_to(
                    [x0 + (j + 0.5) * s, y0 - (i + 0.5) * s, 0]))
        self.play(LaggedStart(*[FadeIn(t, scale=0.5) for t in tiles], lag_ratio=0.01), run_time=2.4)
        self.at(5)
        c1 = mt(r"112 \div 8 = 14", size=40).next_to(h, DOWN, buff=0.35).align_to(w, LEFT)
        c2 = mt(r"72 \div 8 = 9", size=40).next_to(c1, DOWN, buff=0.2).align_to(w, LEFT)
        self.play(Write(c1), run_time=0.7)
        self.play(Write(c2), run_time=0.7)
        self.at(6)
        fin = boxed(mt(r"14 \times 9 = 126 \text{ tiles}", size=44, color=AMBER), AMBER).next_to(c2, DOWN, buff=0.4).align_to(w, LEFT)
        self.play(FadeIn(fin, shift=UP * 0.2), run_time=0.7)
        self.finish()


# ------------------------------------------------------------------ S7 army
class S7(Base):
    sid = "s7"

    def construct(self):
        self.backdrop()
        b = exam_badge("KSEAB LBA Question Bank  ·  Unit 1 Q90", color=LAV).move_to([-3.4, 2.85, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        qc = qcard([r"An army contingent of $616$ members is to march behind an army band of $32$ members in a",
                    r"parade. The two groups are to march in the same number of columns. What is the maximum",
                    r"number of columns in which they can march?"], "", y=1.25, size=29)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=1.0)
        self.at(2)
        self.play(FadeOut(qc[1]), run_time=0.5)
        kc = kind_chip("H").move_to([-4.6, 1.9, 0])
        why = tx("same number of equal columns  ·  maximum", 24, MUTED).next_to(kc, RIGHT, buff=0.35)
        self.play(FadeIn(kc), FadeIn(why), run_time=0.7)
        self.at(3)
        w = work([r"616 = 2^3 \times 7 \times 11", r"32 = 2^5"], x=-6.3, y=0.6, size=44)
        self.play(Write(w), run_time=1.4)
        self.at(4)
        h = mt(r"\text{HCF} = 2^3 = 8 \text{ columns}", size=46, color=TEAL).next_to(w, DOWN, buff=0.35).align_to(w, LEFT)
        self.play(Write(h), run_time=0.9)
        band = VGroup(*[Dot(radius=0.09, color=AMBER) for _ in range(32)]).arrange_in_grid(4, 8, buff=0.17)
        army = VGroup(*[Dot(radius=0.09, color=TEAL) for _ in range(48)]).arrange_in_grid(6, 8, buff=0.17)
        dots = tx("⋮", 36, TEAL).next_to(army, DOWN, buff=0.05)
        grp = VGroup(band, army, dots).arrange(DOWN, buff=0.3).move_to([3.6, -0.5, 0])
        bl = tx("band", 20, AMBER).next_to(band, RIGHT, buff=0.25)
        al = tx("army", 20, TEAL).next_to(army, RIGHT, buff=0.25)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in band], lag_ratio=0.02), FadeIn(bl), run_time=1.0)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in army], lag_ratio=0.02), FadeIn(al), FadeIn(dots), run_time=1.2)
        self.at(5)
        r = VGroup(mt(r"616 \div 8 = 77 \text{ rows}", size=40), mt(r"32 \div 8 = 4 \text{ rows}", size=40)) \
            .arrange(DOWN, buff=0.2, aligned_edge=LEFT).next_to(h, DOWN, buff=0.4).align_to(w, LEFT)
        self.play(Write(r), run_time=1.2)
        self.finish()


# ------------------------------------------------------------------ S8 field rod
class S8(Base):
    sid = "s8"

    def construct(self):
        self.backdrop()
        b = exam_badge("KSEAB LBA Question Bank  ·  Unit 1 Q79 (tagged May 2025)", color=LAV).move_to([-2.4, 2.85, 0])
        self.play(FadeIn(b, shift=DOWN * 0.2), run_time=0.5)
        self.at(1)
        qc = qcard([r"The length and breadth of a rectangular field are $147$ m and $56$ m respectively. Calculate",
                    r"the maximum length of a rod that can be used to measure both length and breadth exactly.",
                    r"How many times this rod has to be used to measure the length of the field?"], "", y=1.25, size=29)
        self.play(FadeIn(qc[1], shift=UP * 0.2), run_time=1.0)
        self.at(2)
        self.play(FadeOut(qc[1]), run_time=0.5)
        kc = kind_chip("H").move_to([-4.6, 1.9, 0])
        why = tx("maximum  ·  measures both exactly", 24, MUTED).next_to(kc, RIGHT, buff=0.35)
        self.play(FadeIn(kc), FadeIn(why), run_time=0.7)
        self.at(3)
        w = work([r"147 = 3 \times 7^2", r"56 = 2^3 \times 7", mt(r"\text{HCF} = 7 \text{ m}", size=46, color=TEAL)],
                 x=-6.3, y=0.2, size=44)
        self.play(Write(w), run_time=2.0)
        self.at(4)
        u = 0.038
        fld = Rectangle(width=147 * u, height=56 * u, stroke_color=GREEN, stroke_width=3, fill_color="#123B30",
                        fill_opacity=1).move_to([3.0, 0.0, 0])
        rods = VGroup(*[Line(LEFT * 7 * u / 2 * 0.9, RIGHT * 7 * u / 2 * 0.9, stroke_width=8,
                             color=AMBER if k % 2 == 0 else CORAL) for k in range(21)])
        for k, r in enumerate(rods):
            r.move_to([fld.get_left()[0] + (k + 0.5) * 7 * u, fld.get_bottom()[1] - 0.2, 0])
        self.play(FadeIn(fld), run_time=0.5)
        self.play(LaggedStart(*[Create(r) for r in rods], lag_ratio=0.08), run_time=2.0)
        c = boxed(mt(r"147 \div 7 = 21 \text{ times}", size=44, color=AMBER), AMBER).next_to(fld, DOWN, buff=0.6)
        self.play(FadeIn(c, shift=UP * 0.2), run_time=0.6)
        self.finish()


# ------------------------------------------------------------------ S9 practice
class S9(Base):
    sid = "s9"

    def construct(self):
        self.backdrop()
        h = VGroup(tx("Your turn", 46, INK, BOLD), chip("PAUSE  ⏸", AMBER, 24),
                   tx("decide HCF or LCM first", 24, MUTED)).arrange(RIGHT, buff=0.4)
        h.to_edge(UP, buff=0.85)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.6)
        items = [
            (r"Tables $84$ cm and $126$ cm long, both $42$ cm wide: largest square glass sheet to fit both?",
             "KSEAB LBA Question Bank (tagged MQP 2026)", "HCF of 84, 126 and 42"),
            (r"$420$ kaju barfis and $130$ badam barfis: equal stacks, least tray area. Barfis per stack?",
             "KSEAB LBA Question Bank", "least area = biggest stacks"),
            (r"Largest number that divides $438$ and $606$ without leaving any remainder.",
             "KSEAB LBA Question Bank (tagged MTE 2024)", "largest that divides"),
            (r"Circular path: A takes $18$ minutes, B takes $24$ minutes. When do they meet at the start?",
             "KSEAB LBA Question Bank", "meet again"),
            (r"Maximum length of a rod which can measure rods of $24$ m and $36$ m exactly.",
             "KSEAB LBA Question Bank", "maximum + exactly"),
        ]
        ys = [1.75, 0.7, -0.35, -1.4, -2.45]
        for k, ((q, src, hint), y) in enumerate(zip(items, ys)):
            self.at(k + 1)
            n = chip(str(k + 1), TEAL, 22)
            qt = Tex(r"\mbox{" + q + "}", font_size=30, color=INK)
            row = VGroup(n, qt).arrange(RIGHT, buff=0.3)
            s = tx(src, 17, MUTED)
            hn = VGroup(chip("Hint", AMBER, 16), tx(hint, 20, AMBER)).arrange(RIGHT, buff=0.15)
            sub = VGroup(s, hn).arrange(RIGHT, buff=0.4)
            sub.next_to(qt, DOWN, buff=0.08, aligned_edge=LEFT)
            VGroup(row, sub).move_to([0, y, 0]).to_edge(LEFT, buff=0.7)
            self.play(FadeIn(row, shift=RIGHT * 0.3), FadeIn(s), run_time=0.7)
            self.play(FadeIn(hn, shift=LEFT * 0.1), run_time=0.4)
        self.finish()


# ------------------------------------------------------------------ S10 recap
class S10(Base):
    sid = "s10"

    def construct(self):
        self.backdrop()
        h = tx("Recap", 46, INK, BOLD).to_edge(UP, buff=0.9)
        self.play(FadeIn(h, shift=DOWN * 0.2), run_time=0.5)
        pts = [("Splitting into the biggest equal parts  →  HCF", TEAL),
               ("Waiting for things to line up again  →  LCM", AMBER),
               ("Always answer the second part (tiles, garlands, rows).", CORAL)]
        rows = VGroup()
        for s, c in pts:
            d = Circle(radius=0.12, fill_color=c, fill_opacity=1, stroke_width=0)
            rows.add(VGroup(d, tx(s, 32, INK, MEDIUM)).arrange(RIGHT, buff=0.3))
        rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.5, 0])
        for i in range(3):
            self.at(i + 1)
            self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        self.at(4)
        nx = VGroup(tx("NEXT", 22, MUTED, BOLD), tx("Why √2 Is Irrational", 34, INK, SEMIBOLD)).arrange(DOWN, buff=0.12)
        nb = boxed(nx, LAV, 0.35).move_to([0, -2.2, 0])
        self.play(FadeIn(nb, shift=UP * 0.3), run_time=0.8)
        self.at(5)
        self.clear_stage(0.6)
        logo = ace_logo(3.2).move_to([0, 0.4, 0])
        tag = tx("Karnataka SSLC Maths  ·  made simple", 30, MUTED).next_to(logo, DOWN, buff=0.5)
        self.play(FadeIn(logo, scale=0.8), run_time=1.0)
        self.play(FadeIn(tag, shift=UP * 0.2), run_time=0.6)
        self.finish()
