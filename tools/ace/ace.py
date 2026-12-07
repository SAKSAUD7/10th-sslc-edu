"""ACE video toolkit: shared style, narration (Kokoro TTS), captions, SFX, transitions.

Usage in a scene:
    class P1(AceScene):
        part = (1, "Patterns around us")
        def construct(self):
            self.open_part()
            with self.say("Hello students."):
                self.play(...)
            self.close_part()

Text inside {cap|speech} shows `cap` in captions and speaks `speech`.
"""
from manim import *
import hashlib, os, re, json, textwrap
import numpy as np

# ------------------------------------------------------------------ config
CH_TAG = os.environ.get("ACE_CH_TAG", "Ch 5  ·  Arithmetic Progressions")
VIDEO_TAG = os.environ.get("ACE_VIDEO_TAG", "")
VOICE = os.environ.get("ACE_VOICE", "af_heart")
SPEED = float(os.environ.get("ACE_SPEED", "0.97"))
CACHE = "/tmp/ace/cache"
SFX = "/tmp/ace/sfx"
LOG = os.environ.get("ACE_LOG", "/tmp/ace/lines.jsonl")

BG = "#0A0F24"
INK = "#F1F5F9"
MUTED = "#94A3B8"
DIM = "#475569"
TEAL = "#2EC4B6"
AMBER = "#FFB703"
CORAL = "#FF6B6B"
LAV = "#A78BFA"
SKY = "#4CC9F0"
GREEN = "#4ADE80"
PANEL = "#131A38"
PANEL2 = "#1B2450"
FONT = "Inter"
MONO = "JetBrains Mono"

config.background_color = BG
config.frame_rate = int(os.environ.get("ACE_FPS", "30"))

_kokoro = None


def tts(speech):
    key = hashlib.sha1(f"{VOICE}|{SPEED}|{speech}".encode()).hexdigest()[:16]
    path = f"{CACHE}/{key}.wav"
    if not os.path.exists(path):
        global _kokoro
        import soundfile as sf
        if _kokoro is None:
            from kokoro_onnx import Kokoro
            _kokoro = Kokoro("/tmp/kokoro/kokoro-v1.0.onnx", "/tmp/kokoro/voices-v1.0.bin")
        s, sr = _kokoro.create(speech, voice=VOICE, speed=SPEED, lang="en-us")
        s = np.asarray(s, dtype=np.float32)
        # trim leading/trailing silence a bit
        nz = np.where(np.abs(s) > 0.01)[0]
        if len(nz):
            s = s[max(0, nz[0] - 1200): nz[-1] + 2400]
        sf.write(path, s, sr)
    import soundfile as sf
    info = sf.info(path)
    return path, info.frames / info.samplerate


_SPLIT = re.compile(r"\{([^|{}]*)\|([^{}]*)\}")


def split_text(text):
    cap = _SPLIT.sub(lambda m: m.group(1), text)
    speech = _SPLIT.sub(lambda m: m.group(2), text)
    return cap, speech


def tx(s, size=36, color=INK, weight=MEDIUM, font=FONT, **kw):
    return Text(s, font=font, font_size=size, color=color, weight=weight, **kw)


def mtx(s, size=40, color=INK, weight=SEMIBOLD, **kw):
    """Math-ish text (Inter has good − × ÷ glyphs)."""
    return Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def chip(label, color=TEAL, size=22, fg=BG, pad=0.28, h=None):
    t = tx(label, size, fg, BOLD)
    r = RoundedRectangle(corner_radius=0.16, width=t.width + 2 * pad, height=h or (t.height + 0.32),
                         stroke_width=0, fill_color=color, fill_opacity=1)
    t.move_to(r)
    return VGroup(r, t)


def card(w, h, color=TEAL, fill=PANEL, op=0.96, sw=2, r=0.22):
    return RoundedRectangle(corner_radius=r, width=w, height=h, stroke_color=color, stroke_width=sw,
                            fill_color=fill, fill_opacity=op)


def tile(n, color=TEAL, w=1.3, h=1.05, size=46, fill=PANEL):
    box = RoundedRectangle(corner_radius=0.18, width=w, height=h, stroke_color=color,
                           stroke_width=3, fill_color=fill, fill_opacity=1)
    glow = RoundedRectangle(corner_radius=0.24, width=w + 0.16, height=h + 0.16,
                            stroke_color=color, stroke_width=8, stroke_opacity=0.16, fill_opacity=0)
    t = tx(str(n), size, INK, BOLD).move_to(box)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.25)
    return VGroup(glow, box, t)


def seq_row(vals, color=TEAL, y=0.6, buff=0.9, w=1.3, h=1.05, size=46, commas=True):
    ts = VGroup(*[tile(v, color, w=w, h=h, size=size) for v in vals]).arrange(RIGHT, buff=buff).move_to([0, y, 0])
    cm = VGroup()
    if commas:
        for i in range(len(vals) - 1):
            cm.add(tx(",", size, MUTED, BOLD).move_to((ts[i].get_right() + ts[i + 1].get_left()) / 2 + DOWN * 0.15))
    return ts, cm


def jump_arc(m1, m2, label, color=AMBER, up=False, size=26):
    if up:
        a = CurvedArrow(m1.get_top() + UP * 0.08, m2.get_top() + UP * 0.08, angle=-PI / 2.3, color=color, stroke_width=4)
        l = tx(label, size, color, BOLD).next_to(a, UP, buff=0.06)
    else:
        a = CurvedArrow(m1.get_bottom() + DOWN * 0.08, m2.get_bottom() + DOWN * 0.08, angle=PI / 2.3, color=color,
                        stroke_width=4)
        l = tx(label, size, color, BOLD).next_to(a, DOWN, buff=0.06)
    return VGroup(a, l)


def tick_mark(color=GREEN, s=0.5):
    return VMobject(stroke_color=color, stroke_width=10).set_points_as_corners(
        [[-0.5, 0, 0], [-0.15, -0.35, 0], [0.55, 0.45, 0]]).scale(s)


def cross_mark(color=CORAL, s=0.4):
    return VGroup(Line([-0.5, -0.5, 0], [0.5, 0.5, 0]), Line([-0.5, 0.5, 0], [0.5, -0.5, 0])).set_stroke(color, 10).scale(s)


def ace_logo(scale=1.0):
    a = tx("ACE", 30, INK, HEAVY)
    a.set_color_by_gradient(TEAL, SKY, LAV)
    bar = RoundedRectangle(corner_radius=0.03, width=a.width, height=0.06, stroke_width=0, fill_color=AMBER,
                           fill_opacity=1).next_to(a, DOWN, buff=0.06)
    return VGroup(a, bar).scale(scale)


class _Say:
    def __init__(self, scene, end, cap_mob):
        self.scene, self.end, self.cap = scene, end, cap_mob

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.scene.sync(self.end)
        if self.cap is not None:
            self.cap.clear_updaters()
            self.scene.remove(self.cap)
            if self.scene._is3d:
                self.scene.remove_fixed_in_frame_mobjects(self.cap)


class AceMixin:
    part = (0, "")
    parts_total = 0
    _is3d = False

    # ---------------- timing
    def sync(self, t):
        if t > self.time + 1e-3:
            self.wait(t - self.time)

    def fixed(self, *m):
        if self._is3d:
            self.add_fixed_in_frame_mobjects(*m)
        else:
            self.add(*m)

    # ---------------- narration with captions
    def say(self, text, gap=0.28, captions=True):
        cap, speech = split_text(text)
        path, dur = tts(speech)
        start = self.time
        self.add_sound(path)
        try:
            with open(LOG, "a") as f:
                f.write(json.dumps({"scene": type(self).__name__, "t": round(start, 2), "dur": round(dur, 2), "text": cap}) + "\n")
        except Exception:
            pass
        cap_mob = None
        if captions:
            chunks = self._chunks(cap)
            total = sum(len(c) for c in chunks)
            bounds, acc = [], 0
            for c in chunks:
                acc += len(c)
                bounds.append(acc / total * dur)
            mobs = [self._cap_mob(c) for c in chunks]
            cap_mob = mobs[0].copy()
            cap_mob.idx = 0
            scene = self

            def upd(m):
                t = scene.time - start
                i = 0
                while i < len(bounds) - 1 and t > bounds[i]:
                    i += 1
                if i != m.idx:
                    m.become(mobs[i])
                    m.idx = i
                    if scene._is3d:
                        scene.add_fixed_in_frame_mobjects(m)
            cap_mob.add_updater(upd)
            self.fixed(cap_mob)
        return _Say(self, start + dur + gap, cap_mob)

    def _chunks(self, cap):
        sents = re.split(r"(?<=[.!?])\s+", cap.strip())
        out = []
        for s in sents:
            if len(s) <= 120:
                out.append(s)
            else:
                lines = textwrap.wrap(s, 64)
                # pair lines into chunks of two
                for i in range(0, len(lines), 2):
                    out.append(" ".join(lines[i:i + 2]))
        return out or [cap]

    def _cap_mob(self, s):
        lines = textwrap.wrap(s, 64)
        t = VGroup(*[tx(l, 23, INK, MEDIUM) for l in lines]).arrange(DOWN, buff=0.08)
        bg = RoundedRectangle(corner_radius=0.14, width=t.width + 0.5, height=t.height + 0.26, stroke_width=0,
                              fill_color="#000000", fill_opacity=0.55)
        g = VGroup(bg, t.move_to(bg))
        g.move_to([0, -3.42 + (0.0 if len(lines) == 1 else 0.12), 0])
        return g

    def sfx(self, name, gain=-8):
        self.add_sound(f"{SFX}/{name}.wav", gain=gain)

    # ---------------- background + HUD
    def backdrop(self, label=True):
        blobs = VGroup()
        for c, pos, r in [(TEAL, [-5.8, 2.8, 0], 3.4), (LAV, [6.0, -2.6, 0], 3.8), (AMBER, [4.8, 3.6, 0], 1.9)]:
            for k in range(7):
                blobs.add(Circle(radius=r * (1 - k * 0.12), stroke_width=0, fill_color=c,
                                 fill_opacity=0.014 + k * 0.005).move_to(pos))
        dots = VGroup(*[Dot([x, y, 0], radius=0.011, color="#232D5A")
                        for x in np.arange(-7, 7.01, 0.5) for y in np.arange(-4, 4.01, 0.5)])
        logo = ace_logo(0.9).to_corner(UL, buff=0.32)
        tag = tx(CH_TAG, 17, MUTED).to_corner(UR, buff=0.38)
        hud = VGroup(logo, tag)
        if label and self.part[1]:
            pl = tx(f"{self.part[0]:02d}  {self.part[1]}", 15, DIM, SEMIBOLD).next_to(logo, RIGHT, buff=0.35).align_to(logo, UP).shift(DOWN * 0.08)
            hud.add(pl)
        self.bg = VGroup(dots, blobs)
        self.hud = hud
        if self._is3d:
            self.add_fixed_in_frame_mobjects(self.bg)
            self.add_fixed_in_frame_mobjects(hud)
        else:
            self.add(self.bg, hud)
        for m in (self.bg, hud):
            m._keep = True

    def content(self):
        return [m for m in self.mobjects if not getattr(m, "_keep", False)]

    def clear_content(self, rt=0.5, shift=None):
        c = self.content()
        if c:
            self.play(*[FadeOut(m, shift=shift) if shift is not None else FadeOut(m) for m in c], run_time=rt)

    # ---------------- transitions
    def _panels(self):
        cols = [TEAL, LAV, PANEL2]
        ps = VGroup()
        for i, c in enumerate(cols):
            p = Polygon([-9, -5, 0], [9, -5, 0], [11, 5, 0], [-7, 5, 0], stroke_width=0, fill_color=c, fill_opacity=1)
            ps.add(p)
        return ps

    def wipe_in(self, rt=0.8):
        """Panels sweep in from the left and cover the frame."""
        ps = self._panels()
        for i, p in enumerate(ps):
            p.shift(LEFT * (22 + 2.5 * (2 - i)))
        self.fixed(ps)
        ps._keep = True
        self.sfx("whoosh", -10)
        self.play(*[p.animate.shift(RIGHT * (22 + 2.5 * (2 - i))) for i, p in enumerate(ps)],
                  run_time=rt, rate_func=rate_functions.ease_in_out_cubic)
        return ps

    def open_part(self, title=None, number=None, hold=1.3):
        """Start covered by panels, show part title, sweep away to reveal scene."""
        number = number if number is not None else self.part[0]
        title = title or self.part[1]
        ps = self._panels()
        self.fixed(ps)
        ps._keep = True
        lab = tx(f"PART {number}", 26, BG, BOLD) if number else tx("", 10)
        ttl = tx(title, 64, INK, BOLD)
        if ttl.width > 12:
            ttl.scale_to_fit_width(12)
        g = VGroup(lab, ttl).arrange(DOWN, buff=0.25)
        lab_bg = RoundedRectangle(corner_radius=0.18, width=lab.width + 0.5, height=lab.height + 0.3, stroke_width=0,
                                  fill_color=AMBER, fill_opacity=1).move_to(lab)
        title_g = VGroup(lab_bg, lab, ttl)
        self.fixed(title_g)
        title_g._keep = True
        self.play(FadeIn(ttl, shift=UP * 0.3), FadeIn(lab_bg), FadeIn(lab), run_time=0.5)
        self.wait(hold)
        self.sfx("whoosh", -10)
        self.play(FadeOut(title_g, shift=RIGHT * 2),
                  *[p.animate.shift(RIGHT * (24 + 2.5 * i)) for i, p in enumerate(ps)],
                  run_time=0.85, rate_func=rate_functions.ease_in_out_cubic)
        self.remove(ps, title_g)
        if self._is3d:
            self.remove_fixed_in_frame_mobjects(ps, title_g)

    def close_part(self, tail=0.3):
        self.wait(tail)
        self.wipe_in()
        self.wait(0.05)

    # ---------------- helpers
    def note(self, text, color=AMBER, y=-2.55, size=22):
        t = tx(text, size, color, SEMIBOLD)
        b = RoundedRectangle(corner_radius=0.16, width=t.width + 0.6, height=t.height + 0.3, stroke_color=color,
                             stroke_width=2, fill_color=PANEL, fill_opacity=0.95)
        g = VGroup(b, t.move_to(b)).move_to([0, y, 0])
        return g

    def pause_timer(self, seconds=5, pos=(5.6, -1.6, 0), label="Pause & try"):
        ring = Circle(radius=0.5, stroke_color="#2A3563", stroke_width=10).move_to(pos)
        num = tx(str(seconds), 36, AMBER, BOLD).move_to(ring)
        lab = tx(label, 20, MUTED).next_to(ring, DOWN, buff=0.18)
        self.play(FadeIn(ring), FadeIn(num), FadeIn(lab), run_time=0.3)
        arc = Arc(radius=0.5, start_angle=PI / 2, angle=-0.001, color=AMBER, stroke_width=10).move_to(ring)
        self.add(arc)
        for s in range(seconds - 1, -1, -1):
            tgt = Arc(radius=0.5, start_angle=PI / 2, angle=-TAU * (seconds - s) / seconds + 1e-4, color=AMBER,
                      stroke_width=10).shift(ring.get_center())
            self.sfx("tick", -14)
            self.play(Transform(arc, tgt), Transform(num, tx(str(s) if s else "✓", 36, AMBER, BOLD).move_to(ring)),
                      run_time=1.0, rate_func=linear)
        self.play(FadeOut(VGroup(ring, num, lab, arc)), run_time=0.3)


class AceScene(AceMixin, MovingCameraScene):
    pass


class Ace3DScene(AceMixin, ThreeDScene):
    _is3d = True


# ------------------------------------------------------------------ shared math widgets
def frac(n, d, size=40, color=INK, sign=""):
    num = tx(str(n), size, color, BOLD)
    den = tx(str(d), size, color, BOLD)
    w = max(num.width, den.width) + 0.12
    line = Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=3.5, color=color)
    g = VGroup(num, line, den).arrange(DOWN, buff=0.08)
    if sign:
        s = tx(sign, size, color, BOLD).next_to(line, LEFT, buff=0.1)
        g = VGroup(s, g)
    return g


def mcq_card(tag, question_lines, options, color=AMBER, y=1.3):
    t = chip(tag, color, 20)
    ql = VGroup(*[tx(l, 30, INK, SEMIBOLD) for l in question_lines]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    opts = VGroup()
    for L, o in zip("ABCD", options):
        b = RoundedRectangle(corner_radius=0.16, width=2.6, height=0.75, stroke_color=DIM, stroke_width=2,
                             fill_color=PANEL, fill_opacity=1)
        lt = tx(f"({L})", 22, MUTED, BOLD)
        ot = tx(o, 28, INK, BOLD)
        VGroup(lt, ot).arrange(RIGHT, buff=0.2).move_to(b)
        opts.add(VGroup(b, lt, ot))
    opts.arrange(RIGHT, buff=0.3)
    g = VGroup(t, ql, opts).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    if g.width > 12.8:
        g.scale_to_fit_width(12.8)
    g.move_to([0, y, 0])
    return g


def q_card(tag, lines, color=AMBER, y=2.1, size=28, width=None):
    """Board/textbook question header: tag chip + wrapped question lines, top of screen."""
    t = chip(tag, color, 20)
    wrapped = []
    for l in lines:
        l = l.replace(". . .", "…").replace("  ", " ")
        wrapped += textwrap.wrap(l, 64) or [l]
    ql = VGroup(*[tx(l, size, INK, SEMIBOLD) for l in wrapped]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    if ql.width > 12.6:
        ql.scale_to_fit_width(12.6)
    g = VGroup(t, ql).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    g.move_to([0, y, 0]).align_to([-6.4, 0, 0], LEFT)
    if g.get_top()[1] > 3.1:
        g.shift(DOWN * (g.get_top()[1] - 3.1))
    return g


def steps_col(lines, x=-6.2, y=0.6, size=32, color=INK, buff=0.22, hl=None):
    """Column of solution lines, left-aligned. hl: index set to highlight in amber."""
    hl = hl or set()
    g = VGroup(*[tx(l, size, AMBER if i in hl else color, BOLD if i in hl else SEMIBOLD) for i, l in enumerate(lines)])
    g.arrange(DOWN, buff=buff, aligned_edge=LEFT)
    g.align_to([x, 0, 0], LEFT).set_y(y - 0 if False else g.get_y())
    g.shift(UP * (y - g.get_top()[1]))
    return g


def formula_box(text, color=TEAL, size=44, label=None):
    t = tx(text, size, INK, BOLD)
    b = RoundedRectangle(corner_radius=0.25, width=t.width + 1.0, height=t.height + 0.6, stroke_color=color,
                         stroke_width=4, fill_color=PANEL, fill_opacity=1)
    glow = RoundedRectangle(corner_radius=0.32, width=b.width + 0.25, height=b.height + 0.25, stroke_color=color,
                            stroke_width=12, stroke_opacity=0.18, fill_opacity=0)
    g = VGroup(glow, b, t.move_to(b))
    if label:
        l = chip(label, color, 20).next_to(b, UP, buff=-0.2)
        g.add(l)
    return g


def _intro_sting(scene):
    letters = VGroup(*[tx(c, 150, INK, HEAVY) for c in "ACE"]).arrange(RIGHT, buff=0.12)
    letters.set_color_by_gradient(TEAL, SKY, LAV)
    bar = RoundedRectangle(corner_radius=0.05, width=letters.width, height=0.14, stroke_width=0,
                           fill_color=AMBER, fill_opacity=1).next_to(letters, DOWN, buff=0.22)
    tag = tx("Understand it.  Practise it.  ACE it.", 30, MUTED, MEDIUM).next_to(bar, DOWN, buff=0.45)
    glow = VGroup(*[Circle(radius=0.6 + 0.35 * k, stroke_width=0, fill_color=TEAL, fill_opacity=0.05)
                    for k in range(8)]).move_to(letters)
    scene.sfx("rise", -10)
    scene.play(FadeIn(glow, scale=0.3), run_time=0.9)
    scene.sfx("boom", -6)
    scene.play(LaggedStart(*[FadeIn(l, shift=DOWN * 0.8, scale=1.4) for l in letters], lag_ratio=0.18),
               run_time=0.9, rate_func=rate_functions.ease_out_back)
    scene.play(GrowFromEdge(bar, LEFT), run_time=0.5)
    shine = Rectangle(width=0.5, height=2.6, stroke_width=0, fill_color=WHITE, fill_opacity=0.25).rotate(0.3)
    shine.move_to(letters.get_left() + LEFT * 0.6)
    scene.add(shine)
    scene.play(shine.animate.move_to(letters.get_right() + RIGHT * 0.6), FadeIn(tag, shift=UP * 0.2), run_time=0.8)
    scene.remove(shine)
    scene.wait(0.5)
    scene.play(FadeOut(VGroup(letters, bar, tag, glow), scale=0.9), run_time=0.6)


def ace_intro(scene, label, t1, t2, welcome, agenda, agenda_lines):
    """Logo sting, title card, agenda. agenda: list of str; agenda_lines: list of (narration, count_of_items)."""
    _intro_sting(scene)
    scene.backdrop(label=False)
    c = chip(label, AMBER, 24)
    a = tx(t1, 52, INK, BOLD)
    b = tx(t2, 72, INK, HEAVY)
    if b.width > 12.5:
        b.scale_to_fit_width(12.5)
    b.set_color_by_gradient(TEAL, LAV)
    sub = tx("Karnataka SSLC Class 10 Mathematics", 28, MUTED)
    g = VGroup(c, a, b, sub).arrange(DOWN, buff=0.3).move_to(UP * 0.3)
    with scene.say(welcome):
        scene.play(FadeIn(c, shift=DOWN * 0.2), run_time=0.5)
        scene.play(Write(a), run_time=0.8)
        scene.play(FadeIn(b, shift=UP * 0.3), run_time=0.8)
        scene.play(FadeIn(sub), run_time=0.5)
        scene.play(Circumscribe(b, color=AMBER, run_time=1.4))
    scene.play(FadeOut(g, shift=UP * 0.5), run_time=0.6)
    hd = tx("In this video", 40, INK, BOLD).move_to([0, 2.55, 0])
    cols = [TEAL, SKY, LAV, AMBER, CORAL, GREEN, TEAL]
    rows = VGroup()
    for i, s in enumerate(agenda):
        dot = Circle(radius=0.26, stroke_width=0, fill_color=cols[i % 7], fill_opacity=1)
        nt = tx(str(i + 1), 22, BG, BOLD).move_to(dot)
        rows.add(VGroup(VGroup(dot, nt), tx(s, 29, INK, MEDIUM)).arrange(RIGHT, buff=0.35))
    rows.arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([0, -0.3, 0])
    if rows.height > 4.5:
        rows.scale_to_fit_height(4.5)
    if rows.get_top()[1] > 2.05:
        rows.next_to(hd, DOWN, buff=0.4)
    scene.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
    k = 0
    for line, n in agenda_lines:
        with scene.say(line):
            for r in rows[k:k + n]:
                scene.sfx("pop", -16)
                scene.play(FadeIn(r, shift=RIGHT * 0.4), run_time=0.5)
                scene.wait(0.6)
        k += n
    scene.close_part()


def ace_outro(scene, recap_items, recap_lines, next_label, next_title, next_q, next_line):
    hd = tx("Quick recap", 44, INK, BOLD).move_to([0, 2.7, 0])
    cards = VGroup()
    for name, desc, c in recap_items:
        box = card(12.4, 0.85, c)
        ch = chip(name, c, 22, h=0.56)
        ch[0].stretch_to_fit_width(1.9)
        ch[1].move_to(ch[0])
        if ch[1].width > 1.7:
            ch[1].scale_to_fit_width(1.7)
        d = tx(desc, 25, INK)
        if d.width > 9.8:
            d.scale_to_fit_width(9.8)
        row = VGroup(ch, d).arrange(RIGHT, buff=0.4).move_to(box).align_to(box, LEFT).shift(RIGHT * 0.2)
        cards.add(VGroup(box, row))
    cards.arrange(DOWN, buff=0.18).move_to([0, -0.35, 0])
    with scene.say(recap_lines[0]):
        scene.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
    for c, l in zip(cards, recap_lines[1:]):
        with scene.say(l):
            scene.sfx("pop", -16)
            scene.play(FadeIn(c, shift=RIGHT * 0.4), run_time=0.6)
    scene.clear_content(0.6)
    nxt = chip(next_label, TEAL, 24)
    nt = tx(next_title, 46, INK, BOLD)
    if nt.width > 12.5:
        nt.scale_to_fit_width(12.5)
    q = tx(next_q, 26, MUTED)
    g = VGroup(nxt, nt, q).arrange(DOWN, buff=0.3).move_to([0, 0.5, 0])
    with scene.say(next_line):
        scene.play(FadeIn(nxt, shift=UP * 0.2), FadeIn(nt, shift=UP * 0.2), run_time=0.8)
        scene.play(FadeIn(q), run_time=0.6)
    logo = ace_logo(2.2).move_to([0, -1.7, 0])
    scene.sfx("chime", -12)
    scene.play(FadeIn(logo, scale=0.8), run_time=0.7)
    scene.wait(1.2)
    scene.play(*[FadeOut(m) for m in scene.mobjects], run_time=0.8)


def practice_board(scene, title_sub, qs, line, hold=6):
    """qs: list of (ref, question, hint)."""
    hd = VGroup(chip("PRACTICE", GREEN, 26), tx(title_sub, 24, MUTED)).arrange(RIGHT, buff=0.3).move_to([0, 2.65, 0])
    rows = VGroup()
    for ref, qq, hint in qs:
        r = VGroup(chip(ref, PANEL2, 16, MUTED, h=0.42), tx(qq, 22, INK, MEDIUM)).arrange(RIGHT, buff=0.3)
        if r.width > 12.6:
            r.scale_to_fit_width(12.6)
        h = tx("Hint: " + hint, 18, AMBER, MEDIUM)
        h.next_to(r[1], DOWN, buff=0.06, aligned_edge=LEFT)
        rows.add(VGroup(r, h))
    rows.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    if rows.height > 5.0:
        rows.scale_to_fit_height(5.0)
    rows.move_to([0, -0.2, 0])
    with scene.say(line):
        scene.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
        scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.35), run_time=0.6 * len(qs))
    scene.wait(hold)


def mark_option(scene, g, idx, ok=True):
    col = GREEN if ok else CORAL
    scene.sfx("correct" if ok else "wrong", -12)
    scene.play(g[2][idx][0].animate.set_stroke(col, 4).set_fill(col, 0.25), run_time=0.6)


def show_mcq(scene, g, line, think=4):
    with scene.say(line):
        scene.play(FadeIn(g[0]), FadeIn(g[1], shift=UP * 0.2), run_time=0.8)
        scene.play(LaggedStart(*[FadeIn(o, shift=UP * 0.2) for o in g[2]], lag_ratio=0.2), run_time=1.2)
    if think:
        scene.pause_timer(think, pos=(5.8, -1.5, 0), label="Think")


def show_q(scene, g, line, think=0):
    with scene.say(line):
        scene.play(FadeIn(g[0], shift=DOWN * 0.2), run_time=0.4)
        scene.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in g[1]], lag_ratio=0.3), run_time=0.9)
    if think:
        scene.pause_timer(think, pos=(5.8, -2.2, 0), label="Try it")


def write_steps(scene, steps, line, per=0.9):
    with scene.say(line):
        for s in steps:
            scene.play(FadeIn(s, shift=UP * 0.15), run_time=0.45)
            scene.wait(per)
