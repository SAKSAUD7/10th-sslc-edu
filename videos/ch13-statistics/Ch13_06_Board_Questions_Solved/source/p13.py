"""Shared helpers for Chapter 13 (Statistics) ACE videos."""
import os
os.environ["ACE_CH_TAG"] = "Ch 13  ·  Statistics"
import sys
sys.path.insert(0, "/tmp/ace/c14")
sys.path.insert(0, "/tmp/ace")
from p14 import *
from p14 import _QB


def ftable(headers, rows, cw=1.7, rh=0.5, size=22, hsize=None, hcol=SKY, total=None):
    """Grid table. rows: list of lists of str ('' = empty, fill later). total: optional last row (list of str).
    Returns VGroup(head, body) with attributes .cells[r][c] (VGroup(rect, text)) and .heads[c]."""
    if isinstance(cw, (int, float)):
        cw = [cw] * len(headers)
    hsize = hsize or size - 2
    xs = [sum(cw[:i]) + cw[i] / 2 for i in range(len(cw))]
    heads = VGroup()
    for i, h in enumerate(headers):
        r = Rectangle(width=cw[i], height=rh * 1.15, stroke_color=DIM, stroke_width=1.5, fill_color=PANEL2, fill_opacity=1)
        t = tx(h, hsize, hcol, BOLD)
        if t.width > cw[i] - 0.12:
            t.scale_to_fit_width(cw[i] - 0.12)
        heads.add(VGroup(r, t.move_to(r)).move_to([xs[i], 0, 0]))
    allrows = list(rows) + ([total] if total else [])
    cells, body = [], VGroup()
    for j, row in enumerate(allrows):
        crow = []
        is_tot = total is not None and j == len(allrows) - 1
        for i, v in enumerate(row):
            r = Rectangle(width=cw[i], height=rh, stroke_color=DIM, stroke_width=1.5,
                          fill_color=("#1B2550" if is_tot else PANEL), fill_opacity=1)
            t = tx(v if v else " ", size, AMBER if is_tot else INK, BOLD if is_tot else SEMIBOLD)
            c = VGroup(r, t.move_to(r)).move_to([xs[i], -rh * 1.075 - rh * (j + 0.5) + rh / 2 - 0.0, 0])
            c.shift(DOWN * 0.0)
            crow.append(c)
            body.add(c)
        cells.append(crow)
    g = VGroup(heads, body)
    g.cells, g.heads = cells, heads
    return g


def cell_text(g, r, c, v, color=INK, size=None):
    old = g.cells[r][c][1]
    size = size or 22
    t = tx(v, size, color, SEMIBOLD)
    w = g.cells[r][c][0].width - 0.1
    if t.width > w:
        t.scale_to_fit_width(w)
    return t.move_to(g.cells[r][c][0])


def fill_col(scene, g, c, vals, color=INK, size=22, rt=0.25, start=0):
    """Animate writing vals into column c, rows start..; returns list of new texts."""
    news = []
    for k, v in enumerate(vals):
        r = start + k
        t = cell_text(g, r, c, v, color, size)
        scene.play(FadeOut(g.cells[r][c][1], run_time=0.01), FadeIn(t, scale=0.8), run_time=rt)
        g.cells[r][c].remove(g.cells[r][c][1])
        g.cells[r][c].add(t)
        news.append(t)
    return news


def show_table(scene, g, rt=1.0, cols=None):
    """Fade in header + all cells (texts in columns not in cols are hidden: use for blank-then-fill)."""
    scene.play(FadeIn(g.heads), LaggedStart(*[FadeIn(c) for c in g[1]], lag_ratio=0.01), run_time=rt)


def hl_row(scene, g, r, color=AMBER, op=0.35, rt=0.4):
    scene.play(*[c[0].animate.set_fill(color, op) for c in g.cells[r]], run_time=rt)


def unhl_row(scene, g, r, rt=0.3):
    scene.play(*[c[0].animate.set_fill(PANEL, 1) for c in g.cells[r]], run_time=rt)


def eq_row(parts, size=34):
    """parts: list of str or Mobject (use frac(...) for fractions). Returns a row."""
    ms = [tx(p, size, INK, BOLD) if isinstance(p, str) else p for p in parts]
    return VGroup(*ms).arrange(RIGHT, buff=0.18)


def mean_direct(size=38, color=INK):
    return eq_row(["Mean  =", frac("Σ fᵢxᵢ", "Σ fᵢ", size, color)], size)


def class_mark(size=34):
    return eq_row(["Class mark  =", frac("upper limit + lower limit", "2", int(size * 0.8), INK)], size)


def mean_assumed(size=38):
    return eq_row(["Mean  =  a  +", frac("Σ fᵢdᵢ", "Σ fᵢ", size, INK)], size)


def mean_step(size=38):
    return eq_row(["Mean  =  a  +", frac("Σ fᵢuᵢ", "Σ fᵢ", size, INK), "×  h"], size)


def mode_f(size=38):
    return eq_row(["Mode  =  l  +", frac("f₁ − f₀", "2f₁ − f₀ − f₂", size, INK), "×  h"], size)


def median_f(size=38):
    return eq_row(["Median  =  l  +", frac("n/2 − cf", "f", size, INK), "×  h"], size)
