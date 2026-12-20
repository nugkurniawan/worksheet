# -*- coding: utf-8 -*-
# Ikon tambahan untuk seri Aksara Jawa 2 (dibuat sendiri dengan bentuk dasar reportlab).
from reportlab.lib.colors import Color, white
from icons import INK, RED, ORANGE, YELLOW, GREEN, BLUE, LBLUE, BROWN, TAN, CREAM, GRAY, poly


def icon2(c, name, cx, cy, s):
    u = s / 2.0
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(max(0.9, s / 42.0)); c.setLineJoin(1); c.setLineCap(1)
    if name == 'lampu':
        c.setFillColor(YELLOW); c.circle(cx, cy + 0.22 * u, 0.58 * u, stroke=1, fill=1)
        poly(c, [(cx - 0.30 * u, cy - 0.28 * u), (cx + 0.30 * u, cy - 0.28 * u), (cx + 0.24 * u, cy - 0.55 * u), (cx - 0.24 * u, cy - 0.55 * u)], YELLOW)
        c.setFillColor(GRAY); c.roundRect(cx - 0.26 * u, cy - 0.92 * u, 0.52 * u, 0.38 * u, 0.06 * u, stroke=1, fill=1)
        c.line(cx - 0.26 * u, cy - 0.73 * u, cx + 0.26 * u, cy - 0.73 * u)
        c.setStrokeColor(ORANGE); c.line(cx - 0.14 * u, cy + 0.05 * u, cx, cy + 0.35 * u); c.line(cx, cy + 0.35 * u, cx + 0.14 * u, cy + 0.05 * u)
        c.setStrokeColor(white); c.setLineWidth(s / 22); c.arc(cx - 0.42 * u, cy - 0.15 * u, cx + 0.2 * u, cy + 0.6 * u, 110, 50)
    elif name == 'pensil':
        c.translate(cx, cy); c.rotate(35)
        c.setFillColor(YELLOW); c.rect(-0.62 * u, -0.17 * u, 1.05 * u, 0.34 * u, stroke=1, fill=1)
        c.setFillColor(RED); c.roundRect(-0.92 * u, -0.17 * u, 0.30 * u, 0.34 * u, 0.08 * u, stroke=1, fill=1)
        poly(c, [(0.43 * u, -0.17 * u), (0.43 * u, 0.17 * u), (0.92 * u, 0)], TAN)
        poly(c, [(0.76 * u, -0.06 * u), (0.76 * u, 0.06 * u), (0.92 * u, 0)], INK)
        c.line(-0.62 * u, 0, 0.43 * u, 0)
    elif name == 'kunci':
        c.setFillColor(YELLOW); c.circle(cx - 0.48 * u, cy, 0.38 * u, stroke=1, fill=1)
        c.setFillColor(white); c.circle(cx - 0.48 * u, cy, 0.14 * u, stroke=1, fill=1)
        c.setFillColor(YELLOW); c.rect(cx - 0.12 * u, cy - 0.10 * u, 1.0 * u, 0.20 * u, stroke=1, fill=1)
        c.rect(cx + 0.50 * u, cy - 0.38 * u, 0.14 * u, 0.28 * u, stroke=1, fill=1)
        c.rect(cx + 0.74 * u, cy - 0.30 * u, 0.14 * u, 0.20 * u, stroke=1, fill=1)
    elif name == 'sendhok':
        c.translate(cx, cy); c.rotate(-35)
        c.setFillColor(GRAY); c.ellipse(-0.30 * u, 0.20 * u, 0.30 * u, 0.95 * u, stroke=1, fill=1)
        c.roundRect(-0.09 * u, -0.95 * u, 0.18 * u, 1.18 * u, 0.08 * u, stroke=1, fill=1)
        c.setFillColor(white); c.ellipse(-0.16 * u, 0.52 * u, -0.04 * u, 0.82 * u, stroke=0, fill=1)
    elif name == 'kendhang':
        c.setFillColor(BROWN)
        p = c.beginPath()
        p.moveTo(cx - 0.62 * u, cy + 0.42 * u); p.curveTo(cx - 0.3 * u, cy + 0.62 * u, cx + 0.3 * u, cy + 0.62 * u, cx + 0.62 * u, cy + 0.32 * u)
        p.lineTo(cx + 0.62 * u, cy - 0.32 * u); p.curveTo(cx + 0.3 * u, cy - 0.62 * u, cx - 0.3 * u, cy - 0.62 * u, cx - 0.62 * u, cy - 0.42 * u)
        p.close(); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(CREAM); c.ellipse(cx - 0.80 * u, cy - 0.42 * u, cx - 0.44 * u, cy + 0.42 * u, stroke=1, fill=1)
        c.ellipse(cx + 0.48 * u, cy - 0.32 * u, cx + 0.76 * u, cy + 0.32 * u, stroke=1, fill=1)
        c.setStrokeColor(TAN)
        for k in range(5):
            x = cx - 0.42 * u + k * 0.24 * u
            c.line(x, cy + 0.44 * u - k * 0.02 * u, x + 0.14 * u, cy - 0.44 * u + k * 0.02 * u)
    elif name == 'gunting':
        c.setFillColor(GRAY)
        poly(c, [(cx - 0.12 * u, cy - 0.05 * u), (cx + 0.9 * u, cy + 0.62 * u), (cx + 0.82 * u, cy + 0.70 * u), (cx - 0.20 * u, cy + 0.12 * u)], GRAY)
        poly(c, [(cx - 0.12 * u, cy + 0.05 * u), (cx + 0.9 * u, cy - 0.62 * u), (cx + 0.82 * u, cy - 0.70 * u), (cx - 0.20 * u, cy - 0.12 * u)], GRAY)
        c.setFillColor(RED)
        c.circle(cx - 0.52 * u, cy + 0.36 * u, 0.30 * u, stroke=1, fill=1)
        c.circle(cx - 0.52 * u, cy - 0.36 * u, 0.30 * u, stroke=1, fill=1)
        c.setFillColor(white)
        c.circle(cx - 0.52 * u, cy + 0.36 * u, 0.15 * u, stroke=1, fill=1)
        c.circle(cx - 0.52 * u, cy - 0.36 * u, 0.15 * u, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(cx - 0.16 * u, cy, 0.05 * u, stroke=0, fill=1)
    c.restoreState()
