# -*- coding: utf-8 -*-
# Gambar dari seri Kosakata Bahasa Inggris SD (disalin dari bahasa-inggris-sd/sumber/gambar.py). Semua digambar sendiri dengan bentuk dasar reportlab.
import math
from reportlab.lib.colors import Color, white
import dasar as D
from dasar import (INK, RED, ORANGE, YELLOW, GREEN, DGREEN, BLUE, LBLUE, PINK, BROWN, TAN, CREAM, PURPLE, GRAY,
                   poly, teardrop, blob)

SKIN = Color(0.98, 0.82, 0.66)
HAIR = Color(0.25, 0.17, 0.12)
SILVER = Color(0.84, 0.85, 0.88)
DYEL = Color(0.93, 0.68, 0.10)
GRAPE = Color(0.55, 0.30, 0.68)
DBLUE = Color(0.18, 0.38, 0.70)
WOOD = Color(0.72, 0.50, 0.30)
BLACK = Color(0.15, 0.15, 0.17)


def _path(c, pts, fill, close=True, stroke=1):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p, stroke=stroke, fill=1 if fill is not None else 0)


class outline:
    """Semua isian jadi putih (kecuali tinta) agar gambar bisa diwarnai anak."""
    def __init__(self, c): self.c = c
    def __enter__(self):
        c = self.c
        of, os_ = type(c).setFillColor, type(c).setStrokeColor
        def f(col, alpha=None): of(c, INK if col == INK else white)
        def s(col, alpha=None): os_(c, white if col == white else INK)
        c.setFillColor = f; c.setStrokeColor = s
    def __exit__(self, *a):
        del self.c.setFillColor; del self.c.setStrokeColor


NEW = set()

def art(c, name, cx, cy, s, col=None):
    """gambar seri ini; nama lain diteruskan ke gambar seri Calistung"""
    if name not in NEW:
        return D.pic(c, name, cx, cy, s, col)
    u = s / 2.0
    X = lambda a: cx + a * u
    Y = lambda b: cy + b * u
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(max(0.9, s / 42.0)); c.setLineJoin(1); c.setLineCap(1)
    lw = c._lineWidth
    P = lambda pts, fill, **k: _path(c, [(X(a), Y(b)) for a, b in pts], fill, **k)
    E = lambda x0, y0, x1, y1, fill, stroke=1: (c.setFillColor(fill), c.ellipse(X(x0), Y(y0), X(x1), Y(y1), stroke=stroke, fill=1))
    C = lambda x, y, r, fill, stroke=1: (c.setFillColor(fill), c.circle(X(x), Y(y), r * u, stroke=stroke, fill=1))
    R = lambda x, y, w, h, fill, rr=0, stroke=1: (c.setFillColor(fill), c.roundRect(X(x), Y(y), w * u, h * u, rr * u, stroke=stroke, fill=1) if rr else c.rect(X(x), Y(y), w * u, h * u, stroke=stroke, fill=1))
    eye = lambda x, y, r=0.08: (C(x, y, r, INK, 0), C(x + r * 0.35, y + r * 0.35, r * 0.35, white, 0))

    def rot_ellipse(x, y, rx, ry, ang, fill):
        c.saveState(); c.translate(X(x), Y(y)); c.rotate(ang)
        c.setFillColor(fill); c.ellipse(-rx * u, -ry * u, rx * u, ry * u, stroke=1, fill=1); c.restoreState()

    # ------------------------------------------------------------ hewan
    if name == 'kucing':
        k = col or ORANGE
        for sx in (-1, 1):
            P([(sx * 0.78, 0.15), (sx * 0.66, 0.95), (sx * 0.18, 0.55)], k)
            P([(sx * 0.66, 0.3), (sx * 0.62, 0.75), (sx * 0.34, 0.5)], PINK, stroke=0)
        E(-0.82, -0.78, 0.82, 0.62, k)
        for sx in (-1, 1):
            E(sx * 0.32 - 0.12, -0.08, sx * 0.32 + 0.12, 0.2, Color(0.55, 0.80, 0.30))
            E(sx * 0.32 - 0.035, -0.05, sx * 0.32 + 0.035, 0.17, INK, 0)
        P([(-0.1, -0.2), (0.1, -0.2), (0, -0.32)], PINK)
        c.line(X(0), Y(-0.32), X(0), Y(-0.42))
        c.arc(X(-0.24), Y(-0.55), X(0), Y(-0.3), 200, 140); c.arc(X(0), Y(-0.55), X(0.24), Y(-0.3), 200, 140)
        for sx in (-1, 1):
            for dy in (0.06, -0.08):
                c.line(X(sx * 0.3), Y(-0.33), X(sx * 0.95), Y(-0.33 + dy))
    elif name == 'anjing':
        k = col or TAN
        rot_ellipse(-0.66, 0.0, 0.26, 0.6, -18, BROWN); rot_ellipse(0.66, 0.0, 0.26, 0.6, 18, BROWN)
        E(-0.6, -0.82, 0.6, 0.78, k)
        E(-0.36, -0.82, 0.36, -0.18, CREAM)
        E(-0.15, -0.36, 0.15, -0.16, INK)
        c.line(X(0), Y(-0.36), X(0), Y(-0.52))
        c.arc(X(-0.2), Y(-0.66), X(0), Y(-0.46), 200, 140); c.arc(X(0), Y(-0.66), X(0.2), Y(-0.46), 200, 140)
        eye(-0.24, 0.16); eye(0.24, 0.16)
        E(-0.5, 0.3, -0.2, 0.55, BROWN, 0)
    elif name == 'kelinci':
        k = col or Color(0.93, 0.93, 0.95)
        for sx in (-1, 1):
            E(sx * 0.28 - 0.17, 0.05, sx * 0.28 + 0.17, 1.0, k)
            E(sx * 0.28 - 0.07, 0.25, sx * 0.28 + 0.07, 0.85, PINK, 0)
        E(-0.66, -0.9, 0.66, 0.38, k)
        eye(-0.25, -0.12, 0.09); eye(0.25, -0.12, 0.09)
        C(-0.42, -0.42, 0.11, Color(1.0, 0.78, 0.82), 0); C(0.42, -0.42, 0.11, Color(1.0, 0.78, 0.82), 0)
        P([(-0.09, -0.32), (0.09, -0.32), (0, -0.42)], PINK)
        c.line(X(0), Y(-0.42), X(0), Y(-0.5))
        R(-0.08, -0.66, 0.16, 0.16, white)
        c.line(X(0), Y(-0.66), X(0), Y(-0.5))
    elif name == 'sapi':
        k = col or white
        P([(-0.42, 0.7), (-0.62, 1.0), (-0.28, 0.82)], CREAM); P([(0.42, 0.7), (0.62, 1.0), (0.28, 0.82)], CREAM)
        for sx in (-1, 1):
            rot_ellipse(sx * 0.78, 0.38, 0.26, 0.12, sx * -15, k)
        E(-0.6, -0.55, 0.6, 0.88, k)
        c.saveState(); p = c.beginPath(); p.ellipse(X(-0.6), Y(-0.55), 1.2 * u, 1.43 * u); c.clipPath(p, stroke=0, fill=0)
        E(-0.75, 0.25, -0.15, 0.95, BLACK, 0); E(0.25, -0.1, 0.75, 0.35, BLACK, 0)
        c.restoreState()
        E(-0.6, -0.55, 0.6, 0.88, k, 0) if False else None
        c.setFillColor(white); c.ellipse(X(-0.6), Y(-0.55), X(0.6), Y(0.88), stroke=1, fill=0)
        eye(-0.26, 0.22); eye(0.26, 0.22)
        E(-0.55, -0.95, 0.55, -0.22, Color(1.0, 0.75, 0.78))
        E(-0.3, -0.66, -0.14, -0.5, INK, 0); E(0.14, -0.66, 0.3, -0.5, INK, 0)
    elif name == 'burung':
        k = col or BLUE
        P([(-0.5, 0.0), (-0.98, 0.25), (-0.95, -0.22)], k)
        E(-0.7, -0.52, 0.35, 0.32, k)
        C(0.35, 0.32, 0.33, k)
        P([(0.62, 0.42), (0.98, 0.3), (0.62, 0.2)], ORANGE)
        eye(0.43, 0.4, 0.07)
        rot_ellipse(-0.2, -0.1, 0.34, 0.17, -15, DBLUE if k == BLUE else Color(0.85, 0.20, 0.18))
        c.setStrokeColor(ORANGE); c.setLineWidth(lw * 1.5)
        for lx in (-0.22, 0.05):
            c.line(X(lx), Y(-0.48), X(lx), Y(-0.85)); c.line(X(lx), Y(-0.85), X(lx + 0.14), Y(-0.9)); c.line(X(lx), Y(-0.85), X(lx - 0.1), Y(-0.92))
    elif name == 'bebek':
        k = col or YELLOW
        c.setStrokeColor(ORANGE); c.setLineWidth(lw * 1.6)
        for lx in (-0.25, 0.05): c.line(X(lx), Y(-0.62), X(lx), Y(-0.82))
        c.setStrokeColor(INK); c.setLineWidth(lw)
        P([(-0.4, -0.86), (-0.05, -0.86), (-0.25, -0.78)], ORANGE); P([(-0.1, -0.86), (0.25, -0.86), (0.05, -0.78)], ORANGE)
        blob(c, [(X(-0.2), Y(-0.25), 0.55 * u), (X(-0.55), Y(-0.15), 0.38 * u), (X(0.38), Y(0.38), 0.34 * u), (X(0.25), Y(0.0), 0.3 * u)], k)
        P([(-0.85, 0.05), (-1.0, 0.3), (-0.7, 0.1)], k)
        P([(0.62, 0.42), (0.98, 0.4), (0.98, 0.28), (0.62, 0.24)], ORANGE)
        eye(0.45, 0.48, 0.07)
        p = c.beginPath(); p.moveTo(X(-0.6), Y(0.0)); p.curveTo(X(-0.3), Y(0.15), X(0.05), Y(0.0), X(0.1), Y(-0.25))
        p.curveTo(X(-0.15), Y(-0.45), X(-0.5), Y(-0.35), X(-0.6), Y(0.0)); p.close()
        c.setFillColor(DYEL); c.drawPath(p, stroke=1, fill=1)
    # ------------------------------------------------------------ buah dan sayur
    elif name == 'jeruk':
        c.setStrokeColor(BROWN); c.setLineWidth(lw * 1.6); c.line(X(0), Y(0.62), X(0.05), Y(0.82)); c.setStrokeColor(INK); c.setLineWidth(lw)
        rot_ellipse(0.3, 0.8, 0.24, 0.1, 20, GREEN)
        C(0, -0.1, 0.78, col or ORANGE)
        c.setFillColor(Color(0.88, 0.45, 0.10))
        for (a, b) in [(-0.35, 0.2), (0.25, 0.3), (0.4, -0.3), (-0.2, -0.45), (0.0, 0.0), (-0.5, -0.15)]:
            c.circle(X(a), Y(b), 0.035 * u, stroke=0, fill=1)
        E(-0.52, 0.12, -0.32, 0.38, white, 0)
    elif name == 'semangka':
        c.setFillColor(GREEN); c.wedge(X(-0.95), Y(-0.65), X(0.95), Y(1.25), 180, 180, stroke=1, fill=1)
        c.setFillColor(Color(0.92, 0.97, 0.85)); c.wedge(X(-0.83), Y(-0.53), X(0.83), Y(1.13), 180, 180, stroke=0, fill=1)
        c.setFillColor(col or Color(0.95, 0.30, 0.32)); c.wedge(X(-0.76), Y(-0.46), X(0.76), Y(1.06), 180, 180, stroke=0, fill=1)
        c.line(X(-0.95), Y(0.3), X(0.95), Y(0.3))
        for (a, b) in [(-0.45, 0.05), (-0.15, -0.15), (0.15, -0.15), (0.45, 0.05), (0.0, 0.1), (-0.3, -0.3), (0.3, -0.3)]:
            c.saveState(); c.translate(X(a), Y(b)); c.rotate(a * 60)
            c.setFillColor(INK); c.ellipse(-0.035 * u, -0.06 * u, 0.035 * u, 0.06 * u, stroke=0, fill=1); c.restoreState()
    elif name == 'anggur':
        c.setStrokeColor(BROWN); c.setLineWidth(lw * 1.8); c.line(X(0), Y(0.55), X(0.1), Y(0.92)); c.setStrokeColor(INK); c.setLineWidth(lw)
        rot_ellipse(0.38, 0.78, 0.26, 0.12, 15, GREEN)
        r = 0.17
        rows = [(0.42, [-0.51, -0.17, 0.17, 0.51]), (0.12, [-0.34, 0.0, 0.34]), (-0.18, [-0.34, 0.0, 0.34]), (-0.48, [-0.17, 0.17]), (-0.76, [0.0])]
        for (yy, xs) in rows:
            for xx in xs:
                C(xx, yy, r, col or GRAPE)
                C(xx - 0.05, yy + 0.06, 0.04, white, 0)
    elif name == 'mangga':
        c.setStrokeColor(BROWN); c.setLineWidth(lw * 1.6); c.line(X(0.15), Y(0.7), X(0.25), Y(0.92)); c.setStrokeColor(INK); c.setLineWidth(lw)
        rot_ellipse(-0.1, 0.78, 0.28, 0.1, -20, GREEN)
        p = c.beginPath(); p.moveTo(X(0.15), Y(0.7))
        p.curveTo(X(0.95), Y(0.65), X(0.85), Y(-0.75), X(0.05), Y(-0.85))
        p.curveTo(X(-0.7), Y(-0.9), X(-0.8), Y(-0.1), X(-0.45), Y(0.3))
        p.curveTo(X(-0.25), Y(0.55), X(-0.05), Y(0.7), X(0.15), Y(0.7)); p.close()
        c.setFillColor(col or Color(0.99, 0.74, 0.20)); c.drawPath(p, stroke=1, fill=1)
        E(0.3, 0.1, 0.55, 0.45, Color(1.0, 0.88, 0.55), 0)
    elif name == 'wortel':
        for (a, ang) in [(-0.15, 20), (0.0, 0), (0.15, -20)]:
            rot_ellipse(a, 0.72, 0.09, 0.28, ang, GREEN)
        p = c.beginPath(); p.moveTo(X(-0.32), Y(0.48)); p.curveTo(X(-0.3), Y(0.0), X(-0.1), Y(-0.6), X(0.0), Y(-0.98))
        p.curveTo(X(0.1), Y(-0.6), X(0.3), Y(0.0), X(0.32), Y(0.48)); p.close()
        c.setFillColor(col or ORANGE); c.drawPath(p, stroke=1, fill=1)
        for (yy, w) in [(0.2, 0.12), (-0.15, 0.1), (-0.5, 0.07)]:
            c.line(X(-w), Y(yy), X(w * 0.2), Y(yy))
    elif name == 'jagung':
        p = c.beginPath(); p.moveTo(X(0), Y(-0.95)); p.curveTo(X(-0.75), Y(-0.6), X(-0.6), Y(0.3), X(-0.45), Y(0.55))
        p.curveTo(X(-0.4), Y(-0.1), X(-0.2), Y(-0.6), X(0), Y(-0.95)); p.close(); c.setFillColor(GREEN); c.drawPath(p, stroke=1, fill=1)
        E(-0.3, -0.85, 0.3, 0.92, col or YELLOW)
        c.setFillColor(DYEL)
        for yy in [0.6, 0.35, 0.1, -0.15, -0.4]:
            for xx in [-0.13, 0.0, 0.13]:
                c.circle(X(xx), Y(yy), 0.045 * u, stroke=0, fill=1)
        p = c.beginPath(); p.moveTo(X(0), Y(-0.95)); p.curveTo(X(0.75), Y(-0.6), X(0.6), Y(0.3), X(0.45), Y(0.55))
        p.curveTo(X(0.4), Y(-0.1), X(0.2), Y(-0.6), X(0), Y(-0.95)); p.close(); c.setFillColor(GREEN); c.drawPath(p, stroke=1, fill=1)
    elif name == 'kentang':
        p = c.beginPath(); p.moveTo(X(-0.85), Y(0.0))
        p.curveTo(X(-0.9), Y(0.55), X(-0.2), Y(0.65), X(0.2), Y(0.5))
        p.curveTo(X(0.6), Y(0.4), X(0.95), Y(0.25), X(0.85), Y(-0.2))
        p.curveTo(X(0.75), Y(-0.65), X(0.0), Y(-0.6), X(-0.4), Y(-0.5))
        p.curveTo(X(-0.7), Y(-0.42), X(-0.82), Y(-0.25), X(-0.85), Y(0.0)); p.close()
        c.setFillColor(col or Color(0.82, 0.64, 0.40)); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(Color(0.55, 0.40, 0.22))
        for (a, b) in [(-0.45, 0.2), (0.1, 0.25), (0.5, 0.0), (-0.1, -0.25), (0.35, -0.3)]:
            c.circle(X(a), Y(b), 0.04 * u, stroke=0, fill=1)
    elif name == 'bawang':
        teardrop(c, cx, Y(0.95), Y(-0.72), 0.78 * u, col or Color(0.78, 0.45, 0.62))
        c.setStrokeColor(Color(0.55, 0.25, 0.42))
        c.arc(X(-0.5), Y(-0.75), X(0.1), Y(0.55), 120, 90); c.arc(X(-0.1), Y(-0.75), X(0.5), Y(0.55), -30, 90)
        c.setStrokeColor(BROWN)
        for dx in (-0.12, 0.0, 0.12): c.line(X(0), Y(-0.75), X(dx), Y(-0.92))
    # ------------------------------------------------------------ pakaian
    elif name == 'kaos':
        P([(-0.32, 0.78), (-0.95, 0.48), (-0.75, 0.05), (-0.55, 0.15), (-0.55, -0.88), (0.55, -0.88), (0.55, 0.15),
           (0.75, 0.05), (0.95, 0.48), (0.32, 0.78)], col or RED)
        p = c.beginPath(); p.moveTo(X(-0.32), Y(0.78)); p.curveTo(X(-0.2), Y(0.5), X(0.2), Y(0.5), X(0.32), Y(0.78))
        c.drawPath(p, stroke=1, fill=0)
    elif name == 'gaun':
        P([(-0.3, 0.95), (-0.17, 0.95), (-0.08, 0.72), (0.08, 0.72), (0.17, 0.95), (0.3, 0.95), (0.32, 0.3),
           (0.78, -0.9), (-0.78, -0.9), (-0.32, 0.3)], col or PINK)
        c.line(X(-0.32), Y(0.3), X(0.32), Y(0.3))
        C(0, 0.3, 0.07, col or PINK)
        for xx in (-0.5, -0.17, 0.17, 0.5): c.line(X(xx * 0.4), Y(0.2), X(xx), Y(-0.88))
    elif name == 'rok':
        P([(-0.45, 0.42), (0.45, 0.42), (0.85, -0.7), (-0.85, -0.7)], col or PURPLE)
        R(-0.5, 0.42, 1.0, 0.22, col or PURPLE)
        for xx in (-0.5, -0.17, 0.17, 0.5): c.line(X(xx * 0.55), Y(0.42), X(xx), Y(-0.7))
    elif name == 'kaus_kaki':
        for (ox, oy, kk) in [(-0.28, 0.08, col or GREEN), (0.2, -0.08, col or GREEN)]:
            p = c.beginPath(); p.moveTo(X(ox - 0.22), Y(oy + 0.85)); p.lineTo(X(ox + 0.18), Y(oy + 0.85))
            p.lineTo(X(ox + 0.18), Y(oy - 0.4)); p.lineTo(X(ox + 0.6), Y(oy - 0.55))
            p.curveTo(X(ox + 0.8), Y(oy - 0.62), X(ox + 0.75), Y(oy - 0.92), X(ox + 0.55), Y(oy - 0.9))
            p.lineTo(X(ox - 0.05), Y(oy - 0.88)); p.curveTo(X(ox - 0.3), Y(oy - 0.86), X(ox - 0.22), Y(oy - 0.6), X(ox - 0.22), Y(oy - 0.5))
            p.close(); c.setFillColor(kk); c.drawPath(p, stroke=1, fill=1)
            R(ox - 0.22, oy + 0.62, 0.4, 0.23, white)
            c.line(X(ox - 0.22), Y(oy + 0.73), X(ox + 0.18), Y(oy + 0.73))
    elif name == 'sepatu':
        for (ox, oy) in [(-0.12, 0.3), (0.12, -0.3)]:
            p = c.beginPath(); p.moveTo(X(ox - 0.85), Y(oy - 0.3)); p.lineTo(X(ox + 0.88), Y(oy - 0.3))
            p.curveTo(X(ox + 0.95), Y(oy - 0.05), X(ox + 0.6), Y(oy + 0.1), X(ox + 0.15), Y(oy + 0.12))
            p.lineTo(X(ox - 0.15), Y(oy + 0.4)); p.lineTo(X(ox - 0.85), Y(oy + 0.4)); p.close()
            c.setFillColor(col or Color(0.30, 0.45, 0.80)); c.drawPath(p, stroke=1, fill=1)
            R(ox - 0.88, oy - 0.42, 1.78, 0.13, white, 0.06)
            for k in range(3): c.line(X(ox - 0.12 + k * 0.12), Y(oy + 0.28 - k * 0.07), X(ox + 0.0 + k * 0.12), Y(oy + 0.18 - k * 0.06))
    elif name == 'jaket':
        P([(-0.3, 0.85), (-0.72, 0.66), (-0.95, -0.72), (-0.7, -0.8), (-0.55, 0.1), (-0.55, -0.9), (0.55, -0.9), (0.55, 0.1),
           (0.7, -0.8), (0.95, -0.72), (0.72, 0.66), (0.3, 0.85)], col or BLUE)
        P([(-0.3, 0.85), (0.0, 0.45), (0.3, 0.85), (0.38, 0.95), (0.0, 0.6), (-0.38, 0.95)], col or BLUE)
        c.line(X(0), Y(0.52), X(0), Y(-0.9))
        for sx in (-1, 1):
            R(sx * 0.32 - 0.13, -0.5, 0.26, 0.2, col or BLUE)
        for yy in (0.25, -0.05, -0.35, -0.65): c.circle(X(0.0), Y(yy), 0.025 * u, stroke=0, fill=1)
    elif name == 'topi_bundar':
        E(-0.95, -0.45, 0.95, 0.0, col or YELLOW)
        p = c.beginPath(); p.moveTo(X(-0.52), Y(-0.2)); p.curveTo(X(-0.55), Y(0.7), X(0.55), Y(0.7), X(0.52), Y(-0.2))
        p.curveTo(X(0.3), Y(-0.32), X(-0.3), Y(-0.32), X(-0.52), Y(-0.2)); p.close()
        c.setFillColor(col or YELLOW); c.drawPath(p, stroke=1, fill=1)
        p = c.beginPath(); p.moveTo(X(-0.53), Y(-0.02)); p.curveTo(X(-0.3), Y(-0.12), X(0.3), Y(-0.12), X(0.53), Y(-0.02))
        p.lineTo(X(0.52), Y(-0.2)); p.curveTo(X(0.3), Y(-0.32), X(-0.3), Y(-0.32), X(-0.52), Y(-0.2)); p.close()
        c.setFillColor(RED); c.drawPath(p, stroke=1, fill=1)
    # ------------------------------------------------------------ sekolah dan rumah
    elif name == 'pensil':
        c.translate(cx, cy); c.rotate(35)
        c.setFillColor(PINK); c.rect(-0.95 * u, -0.17 * u, 0.22 * u, 0.34 * u, stroke=1, fill=1)
        c.setFillColor(GRAY); c.rect(-0.73 * u, -0.17 * u, 0.12 * u, 0.34 * u, stroke=1, fill=1)
        c.setFillColor(col or YELLOW); c.rect(-0.61 * u, -0.17 * u, 1.08 * u, 0.34 * u, stroke=1, fill=1)
        poly(c, [(0.47 * u, -0.17 * u), (0.47 * u, 0.17 * u), (0.95 * u, 0)], TAN)
        poly(c, [(0.8 * u, -0.055 * u), (0.8 * u, 0.055 * u), (0.95 * u, 0)], INK)
    elif name == 'gunting':
        c.translate(cx, cy)
        c.setStrokeColor(Color(0.45, 0.47, 0.52)); c.setLineWidth(s / 11)
        c.line(-0.35 * u, 0.25 * u, 0.95 * u, -0.1 * u); c.line(-0.35 * u, -0.25 * u, 0.95 * u, 0.1 * u)
        c.setStrokeColor(col or RED); c.setLineWidth(s / 12); c.setFillColor(white)
        c.circle(-0.6 * u, 0.33 * u, 0.25 * u, stroke=1, fill=1); c.circle(-0.6 * u, -0.33 * u, 0.25 * u, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(0.2 * u, 0, 0.06 * u, stroke=0, fill=1)
    elif name == 'penggaris':
        c.translate(cx, cy); c.rotate(-20)
        c.setFillColor(col or Color(0.99, 0.86, 0.42)); c.rect(-0.98 * u, -0.22 * u, 1.96 * u, 0.44 * u, stroke=1, fill=1)
        for k in range(15):
            x = -0.88 * u + k * 0.126 * u
            c.line(x, 0.22 * u, x, (0.08 if k % 2 else -0.02) * u)
    elif name == 'tas':
        c.setLineWidth(lw * 2); c.setStrokeColor(INK)
        c.arc(X(-0.25), Y(0.45), X(0.25), Y(0.95), 0, 180)
        c.setLineWidth(lw)
        R(-0.65, -0.92, 1.3, 1.55, col or RED, 0.28)
        p = c.beginPath(); p.moveTo(X(-0.65), Y(0.25)); p.curveTo(X(-0.4), Y(-0.05), X(0.4), Y(-0.05), X(0.65), Y(0.25))
        c.drawPath(p, stroke=1, fill=0)
        R(-0.4, -0.78, 0.8, 0.5, Color(0.98, 0.62, 0.58) if not col else white, 0.12)
        R(-0.08, 0.0, 0.16, 0.16, YELLOW, 0.04)
    elif name == 'kursi':
        R(-0.55, -0.95, 0.14, 1.9, col or WOOD)
        R(-0.41, 0.25, 0.4, 0.12, col or WOOD); R(-0.41, 0.6, 0.4, 0.12, col or WOOD)
        R(-0.55, -0.12, 1.12, 0.18, col or WOOD)
        R(0.43, -0.95, 0.14, 0.83, col or WOOD)
    elif name == 'tempat_tidur':
        R(-0.95, -0.7, 0.16, 1.4, col or WOOD)
        R(0.82, -0.7, 0.13, 0.85, col or WOOD)
        R(-0.79, -0.4, 1.61, 0.32, white)
        R(-0.75, -0.08, 0.42, 0.2, white, 0.08)
        p = c.beginPath(); p.moveTo(X(-0.35), Y(-0.08)); p.lineTo(X(0.82), Y(-0.08)); p.lineTo(X(0.82), Y(-0.45)); p.lineTo(X(-0.35), Y(-0.45)); p.close()
        c.setFillColor(LBLUE); c.drawPath(p, stroke=1, fill=1)
    elif name == 'meja_polos':
        c.setFillColor(col or BROWN)
        for lx in (-0.78, 0.62): c.rect(X(lx), Y(-0.92), 0.16 * u, 1.2 * u, stroke=1, fill=1)
        c.setFillColor(col or TAN); c.rect(X(-0.66), Y(0.12), 1.32 * u, 0.16 * u, stroke=1, fill=1)
        c.setFillColor(col or TAN); c.rect(X(-0.95), Y(0.28), 1.9 * u, 0.2 * u, stroke=1, fill=1)
    elif name == 'pintu':
        R(-0.5, -0.95, 1.0, 1.9, col or WOOD, 0.05)
        R(-0.36, 0.1, 0.72, 0.68, Color(0.62, 0.40, 0.22) if not col else white, 0.04)
        R(-0.36, -0.8, 0.72, 0.68, Color(0.62, 0.40, 0.22) if not col else white, 0.04)
        C(0.32, -0.02, 0.07, YELLOW)
    elif name == 'jendela':
        R(-0.82, -0.72, 1.64, 1.5, white, 0.04)
        R(-0.7, -0.6, 1.4, 1.26, col or LBLUE)
        c.setLineWidth(lw * 2.5); c.setStrokeColor(white)
        c.line(X(0), Y(-0.6), X(0), Y(0.66)); c.line(X(-0.7), Y(0.03), X(0.7), Y(0.03))
        c.setStrokeColor(INK); c.setLineWidth(lw)
        R(-0.92, -0.86, 1.84, 0.14, WOOD)
        c.setStrokeColor(white); c.setLineWidth(lw * 1.5); c.line(X(-0.5), Y(-0.1), X(-0.25), Y(0.4)); c.setStrokeColor(INK)
    elif name == 'lampu':
        R(-0.4, -0.95, 0.8, 0.16, col or DBLUE, 0.06)
        c.setLineWidth(lw * 2); c.line(X(0), Y(-0.8), X(0), Y(0.1)); c.setLineWidth(lw)
        P([(-0.62, 0.05), (0.62, 0.05), (0.35, 0.85), (-0.35, 0.85)], YELLOW if not col else white)
    elif name == 'jam_dinding':
        C(0, 0, 0.9, col or RED); C(0, 0, 0.75, white)
        for k in range(12):
            a = math.radians(k * 30); r0 = 0.62 if k % 3 else 0.55
            c.line(X(r0 * math.cos(a)), Y(r0 * math.sin(a)), X(0.7 * math.cos(a)), Y(0.7 * math.sin(a)))
        c.setLineWidth(lw * 2.2); c.line(X(0), Y(0), X(-0.3), Y(0.17))
        c.setLineWidth(lw * 1.5); c.line(X(0), Y(0), X(0.3), Y(0.48))
        C(0, 0, 0.06, INK, 0)
    elif name == 'cangkir':
        c.setLineWidth(lw * 2.4); c.arc(X(0.25), Y(-0.55), X(0.85), Y(0.15), -90, 180); c.setLineWidth(lw)
        R(-0.6, -0.8, 1.05, 1.15, col or Color(0.40, 0.70, 0.55), 0.12)
        E(-0.6, 0.25, 0.45, 0.45, Color(0.55, 0.35, 0.2) if not col else white)
        c.setStrokeColor(GRAY)
        for xx in (-0.25, 0.1):
            p = c.beginPath(); p.moveTo(X(xx), Y(0.55)); p.curveTo(X(xx - 0.15), Y(0.7), X(xx + 0.15), Y(0.8), X(xx), Y(0.95)); c.drawPath(p, stroke=1, fill=0)
    elif name == 'sendok':
        c.translate(cx, cy); c.rotate(-35)
        c.setFillColor(col or SILVER); c.roundRect(-0.95 * u, -0.08 * u, 1.15 * u, 0.16 * u, 0.08 * u, stroke=1, fill=1)
        c.ellipse(0.12 * u, -0.3 * u, 0.95 * u, 0.3 * u, stroke=1, fill=1)
        c.setFillColor(white); c.ellipse(0.35 * u, 0.0, 0.7 * u, 0.16 * u, stroke=0, fill=1)
    elif name == 'piring':
        E(-0.95, -0.55, 0.95, 0.45, col or white)
        c.setStrokeColor(LBLUE); c.setLineWidth(lw * 2.5); c.ellipse(X(-0.82), Y(-0.45), X(0.82), Y(0.35), stroke=1, fill=0)
        c.setStrokeColor(INK); c.setLineWidth(lw); c.ellipse(X(-0.55), Y(-0.3), X(0.55), Y(0.2), stroke=1, fill=0)
    elif name == 'sofa':
        k = col or Color(0.90, 0.45, 0.35)
        R(-0.75, -0.1, 1.5, 0.75, k, 0.15)
        R(-0.75, -0.55, 1.5, 0.5, k, 0.1)
        R(-0.98, -0.65, 0.3, 0.95, k, 0.12); R(0.68, -0.65, 0.3, 0.95, k, 0.12)
        c.line(X(0), Y(-0.3), X(0), Y(0.6))
        R(-0.9, -0.85, 0.12, 0.2, BROWN); R(0.78, -0.85, 0.12, 0.2, BROWN)
    elif name == 'cermin':
        E(-0.62, -0.95, 0.62, 0.95, col or Color(0.85, 0.65, 0.25))
        E(-0.5, -0.82, 0.5, 0.82, Color(0.82, 0.92, 1.0) if not col else white)
        c.setStrokeColor(white); c.setLineWidth(lw * 2)
        c.line(X(-0.25), Y(0.1), X(0.05), Y(0.5)); c.line(X(-0.2), Y(-0.15), X(0.2), Y(0.38))
    c.restoreState()


NEW.update(['kucing', 'anjing', 'kelinci', 'sapi', 'burung', 'bebek', 'jeruk', 'semangka', 'anggur', 'mangga', 'wortel',
            'jagung', 'kentang', 'bawang', 'kaos', 'gaun', 'rok', 'kaus_kaki', 'sepatu', 'jaket', 'topi_bundar', 'pensil',
            'gunting', 'penggaris', 'tas', 'kursi', 'tempat_tidur', 'pintu', 'jendela', 'lampu', 'jam_dinding', 'cangkir',
            'sendok', 'piring', 'sofa', 'cermin', 'meja_polos'])


# ------------------------------------------------------------ orang
PEOPLE = {
    # tinggi relatif, warna baju, rambut, gaya
    'father':      dict(h=1.0, shirt=Color(0.30, 0.55, 0.85), hair=HAIR, style='short', dress=False),
    'mother':      dict(h=0.95, shirt=Color(0.92, 0.45, 0.55), hair=HAIR, style='long', dress=True),
    'grandfather': dict(h=0.93, shirt=Color(0.45, 0.62, 0.40), hair=SILVER, style='bald', dress=False, glasses=True, cane=True),
    'grandmother': dict(h=0.88, shirt=Color(0.62, 0.45, 0.75), hair=SILVER, style='bun', dress=True, glasses=True),
    'brother':     dict(h=0.72, shirt=Color(0.98, 0.70, 0.20), hair=HAIR, style='short', dress=False),
    'sister':      dict(h=0.66, shirt=Color(0.98, 0.55, 0.40), hair=HAIR, style='pigtails', dress=True),
    'boy':         dict(h=0.72, shirt=Color(0.30, 0.65, 0.45), hair=HAIR, style='short', dress=False),
    'girl':        dict(h=0.7, shirt=Color(0.95, 0.55, 0.70), hair=HAIR, style='long', dress=True),
}


def person(c, x, ybase, H0, kind, wave=False):
    """orang berdiri; H0 = tinggi orang dewasa penuh (pt), x = tengah, ybase = telapak kaki"""
    o = PEOPLE[kind]; h = H0 * o['h']
    child = o['h'] < 0.8
    r = h * (0.14 if child else 0.11)
    hx, hy = x, ybase + h - r
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(max(0.9, h / 80)); c.setLineJoin(1); c.setLineCap(1)
    lw = c._lineWidth
    neck = hy - r
    sh = h * 0.13 if not child else h * 0.15
    hip = ybase + h * 0.42
    # rambut panjang di belakang
    if o['style'] == 'long':
        c.setFillColor(o['hair']); c.roundRect(hx - r * 1.08, hy - r * 1.55, 2.16 * r, 1.9 * r, r * 0.5, stroke=1, fill=1)
    if o['style'] == 'pigtails':
        c.setFillColor(o['hair'])
        for sx in (-1, 1): c.ellipse(hx + sx * r * 1.0 - r * 0.32, hy - r * 0.9, hx + sx * r * 1.0 + r * 0.32, hy + r * 0.05, stroke=1, fill=1)
    if o['style'] == 'bun':
        c.setFillColor(o['hair']); c.circle(hx, hy + r * 1.05, r * 0.38, stroke=1, fill=1)
    # kaki
    leg_w = h * 0.07
    for sx in (-1, 1):
        lx = x + sx * h * 0.065
        c.setFillColor(Color(0.25, 0.30, 0.45) if not o['dress'] else SKIN)
        c.rect(lx - leg_w / 2, ybase + h * 0.04, leg_w, hip - ybase - h * 0.04 + 2, stroke=1, fill=1)
        c.setFillColor(BLACK); c.ellipse(lx - leg_w * 0.6 + sx * leg_w * 0.3, ybase, lx + leg_w * 0.6 + sx * leg_w * 0.3, ybase + h * 0.055, stroke=1, fill=1)
    # lengan
    arm_w = h * 0.055
    for sx in (-1, 1):
        sxp, syp = x + sx * sh * 0.95, neck - h * 0.05
        if wave and sx == 1:
            ex, ey = x + sx * sh * 1.9, neck + h * 0.12
        else:
            ex, ey = x + sx * sh * 1.35, hip - h * 0.02
        c.setLineWidth(arm_w + 2 * lw); c.setStrokeColor(INK); c.line(sxp, syp, ex, ey)
        c.setLineWidth(arm_w); c.setStrokeColor(o['shirt']); c.line(sxp, syp, sxp + (ex - sxp) * 0.55, syp + (ey - syp) * 0.55)
        c.setStrokeColor(SKIN); c.line(sxp + (ex - sxp) * 0.55, syp + (ey - syp) * 0.55, ex, ey)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        c.setFillColor(SKIN); c.circle(ex, ey, arm_w * 0.75, stroke=1, fill=1)
    # badan
    c.setFillColor(o['shirt'])
    if o['dress']:
        p = c.beginPath(); p.moveTo(x - sh, neck); p.lineTo(x + sh, neck); p.lineTo(x + sh * 1.45, ybase + h * 0.3); p.lineTo(x - sh * 1.45, ybase + h * 0.3); p.close()
        c.drawPath(p, stroke=1, fill=1)
    else:
        c.roundRect(x - sh, hip - 2, 2 * sh, neck - hip + 2, sh * 0.25, stroke=1, fill=1)
    # kepala
    c.setFillColor(SKIN); c.circle(hx, hy, r, stroke=1, fill=1)
    c.setFillColor(o['hair'])
    if o['style'] in ('short', 'long', 'pigtails', 'bun'):
        p = c.beginPath(); p.moveTo(hx - r * 1.02, hy + r * 0.05)
        p.curveTo(hx - r * 1.1, hy + r * 1.35, hx + r * 1.1, hy + r * 1.35, hx + r * 1.02, hy + r * 0.05)
        p.curveTo(hx + r * 0.6, hy + r * 0.45, hx - r * 0.2, hy + r * 0.55, hx - r * 1.02, hy + r * 0.05); p.close()
        c.drawPath(p, stroke=1, fill=1)
    elif o['style'] == 'bald':
        for sx in (-1, 1):
            c.ellipse(hx + sx * r * 0.98 - r * 0.22, hy - r * 0.05, hx + sx * r * 0.98 + r * 0.22, hy + r * 0.55, stroke=1, fill=1)
    # wajah
    c.setFillColor(INK)
    for sx in (-1, 1): c.circle(hx + sx * r * 0.36, hy + r * 0.02, r * 0.1, stroke=0, fill=1)
    c.arc(hx - r * 0.38, hy - r * 0.62, hx + r * 0.38, hy - r * 0.08, 200, 140)
    c.setFillColor(Color(1.0, 0.65, 0.62))
    for sx in (-1, 1): c.circle(hx + sx * r * 0.58, hy - r * 0.3, r * 0.12, stroke=0, fill=1)
    if o.get('glasses'):
        c.setFillColor(white)
        for sx in (-1, 1): c.circle(hx + sx * r * 0.36, hy + r * 0.02, r * 0.24, stroke=1, fill=0)
        c.line(hx - r * 0.12, hy + r * 0.05, hx + r * 0.12, hy + r * 0.05)
    if o.get('cane'):
        c.setStrokeColor(BROWN); c.setLineWidth(lw * 2.4)
        tx = x - sh * 1.35
        c.line(tx - h * 0.03, ybase, tx - h * 0.03, hip - h * 0.02)
    c.restoreState()
    return dict(head=(hx, hy, r), neck=neck, hip=hip, sh=sh)


def body_child(c, x, ybase, h):
    """anak besar untuk lembar anggota tubuh; mengembalikan titik-titik bagian tubuh"""
    r = h * 0.13
    hx, hy = x, ybase + h - r
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.6); c.setLineJoin(1); c.setLineCap(1)
    neck = hy - r; sh = h * 0.12; hip = ybase + h * 0.45
    pts = {}
    # kaki
    leg_w = h * 0.075
    for sx in (-1, 1):
        lx = x + sx * h * 0.06
        c.setFillColor(SKIN); c.rect(lx - leg_w / 2, ybase + h * 0.04, leg_w, hip - ybase - h * 0.04 + 2, stroke=1, fill=1)
        c.setFillColor(Color(0.25, 0.35, 0.65)); c.rect(lx - leg_w / 2 - 1, hip - h * 0.13, leg_w + 2, h * 0.13 + 2, stroke=1, fill=1)
        fx0 = lx - leg_w * 0.55 + (sx * leg_w * 0.45 if sx > 0 else -leg_w * 0.45)
        c.setFillColor(SKIN); c.roundRect(min(lx - leg_w / 2, lx + sx * leg_w * 1.2) - (0 if sx > 0 else 0), ybase, leg_w * 1.7, h * 0.045, h * 0.02, stroke=1, fill=1)
    pts['leg'] = (x - h * 0.06 - leg_w / 2, ybase + h * 0.18)
    pts['foot'] = (x + h * 0.06 + leg_w * 1.2, ybase + h * 0.022)
    # lengan
    arm_w = h * 0.06
    for sx in (-1, 1):
        sxp, syp = x + sx * sh * 0.9, neck - h * 0.04
        ex, ey = x + sx * sh * 2.2, hip + h * 0.02
        c.setLineWidth(arm_w + 3.2); c.setStrokeColor(INK); c.line(sxp, syp, ex, ey)
        c.setLineWidth(arm_w); c.setStrokeColor(SKIN); c.line(sxp, syp, ex, ey)
        c.setStrokeColor(Color(0.95, 0.75, 0.25)); c.line(sxp, syp, sxp + (ex - sxp) * 0.3, syp + (ey - syp) * 0.3)
        c.setStrokeColor(INK); c.setLineWidth(1.6)
        # tangan
        c.setFillColor(SKIN)
        c.ellipse(ex - arm_w * 0.8, ey - arm_w * 1.05, ex + arm_w * 0.8, ey + arm_w * 0.55, stroke=1, fill=1)
        c.saveState(); c.translate(ex - sx * arm_w * 0.75, ey - arm_w * 0.05); c.rotate(sx * 35)
        c.ellipse(-arm_w * 0.22, -arm_w * 0.42, arm_w * 0.22, arm_w * 0.42, stroke=1, fill=1); c.restoreState()
    pts['arm'] = (x + sh * 1.6, (neck + hip) / 2 + h * 0.02)
    pts['hand'] = (x - sh * 2.2, hip + h * 0.02 - h * 0.05)
    # badan
    c.setFillColor(Color(0.95, 0.75, 0.25)); c.roundRect(x - sh, hip - 2, 2 * sh, neck - hip + 2, sh * 0.3, stroke=1, fill=1)
    # telinga
    c.setFillColor(SKIN)
    for sx in (-1, 1): c.ellipse(hx + sx * r * 1.02 - r * 0.18, hy - r * 0.25, hx + sx * r * 1.02 + r * 0.18, hy + r * 0.2, stroke=1, fill=1)
    pts['ear'] = (hx + r * 1.15, hy - r * 0.02)
    # kepala
    c.setFillColor(SKIN); c.circle(hx, hy, r, stroke=1, fill=1)
    pts['head'] = (hx + r * 0.75, hy + r * 0.75)
    c.setFillColor(HAIR)
    p = c.beginPath(); p.moveTo(hx - r * 1.0, hy + r * 0.15)
    p.curveTo(hx - r * 1.1, hy + r * 1.35, hx + r * 1.1, hy + r * 1.35, hx + r * 1.0, hy + r * 0.15)
    p.curveTo(hx + r * 0.6, hy + r * 0.55, hx - r * 0.2, hy + r * 0.6, hx - r * 1.0, hy + r * 0.15); p.close()
    c.drawPath(p, stroke=1, fill=1)
    pts['hair'] = (hx - r * 0.55, hy + r * 0.85)
    for sx in (-1, 1):
        c.setFillColor(white); c.ellipse(hx + sx * r * 0.38 - r * 0.16, hy - r * 0.02, hx + sx * r * 0.38 + r * 0.16, hy + r * 0.28, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(hx + sx * r * 0.38, hy + r * 0.1, r * 0.08, stroke=0, fill=1)
    pts['eye'] = (hx - r * 0.38, hy + r * 0.13)
    c.setFillColor(Color(0.95, 0.70, 0.55))
    p = c.beginPath(); p.moveTo(hx, hy - r * 0.02); p.lineTo(hx - r * 0.1, hy - r * 0.3); p.lineTo(hx + r * 0.1, hy - r * 0.3); p.close(); c.drawPath(p, stroke=1, fill=1)
    pts['nose'] = (hx + r * 0.08, hy - r * 0.2)
    c.setFillColor(Color(0.85, 0.30, 0.30))
    p = c.beginPath(); p.moveTo(hx - r * 0.3, hy - r * 0.45); p.curveTo(hx - r * 0.15, hy - r * 0.72, hx + r * 0.15, hy - r * 0.72, hx + r * 0.3, hy - r * 0.45); p.close()
    c.drawPath(p, stroke=1, fill=1)
    pts['mouth'] = (hx - r * 0.2, hy - r * 0.55)
    c.restoreState()
    return pts
