# -*- coding: utf-8 -*-
# Gambar tambahan untuk seri Huruf Hijaiyah 2 (dibuat sendiri dengan bentuk dasar reportlab).
# Bulan sabit disalin dari sumber seri Ramadan TK; ikan dan daun memakai icons.py (seri Calistung).
import math
from reportlab.lib.colors import Color, white
from icons import icon, poly, INK, YELLOW, GREEN, DGREEN, BROWN, PURPLE, LBLUE, GRAY

def crescent_pts(cx, cy, R, dx=0.42, dy=0.20, rr=0.86, n=60):
    """bulan sabit: lingkaran besar dikurangi lingkaran kecil yang bergeser ke kanan atas"""
    ox, oy, r2 = cx + dx * R, cy + dy * R, rr * R
    d = math.hypot(ox - cx, oy - cy)
    a = (R * R - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(R * R - a * a, 0))
    bx, by = cx + a * (ox - cx) / d, cy + a * (oy - cy) / d
    p1 = (bx + h * (oy - cy) / d, by - h * (ox - cx) / d)
    p2 = (bx - h * (oy - cy) / d, by + h * (ox - cx) / d)
    ang = lambda p, x, y: math.atan2(p[1] - y, p[0] - x)
    a1, a2 = ang(p1, cx, cy), ang(p2, cx, cy)
    # busur luar: dari p1 ke p2 melewati sisi yang jauh dari lingkaran kecil
    mid = math.atan2(-(oy - cy), -(ox - cx))
    def span(s, e, through):
        e1 = e
        while e1 <= s: e1 += 2 * math.pi
        t = through
        while t <= s: t += 2 * math.pi
        return (s, e1) if t < e1 else (s, e1 - 2 * math.pi)
    s, e = span(a1, a2, mid)
    pts = [(cx + R * math.cos(s + (e - s) * i / n), cy + R * math.sin(s + (e - s) * i / n)) for i in range(n + 1)]
    b1, b2 = ang(p2, ox, oy), ang(p1, ox, oy)
    mid2 = math.atan2(cy - oy, cx - ox)
    s, e = span(b1, b2, mid2)
    pts += [(ox + r2 * math.cos(s + (e - s) * i / n), oy + r2 * math.sin(s + (e - s) * i / n)) for i in range(1, n)]
    return pts


def gambar(c, name, cx, cy, s):
    """name: bulan, ikan, daun, susu, anggur, pohon. s = lebar kira-kira."""
    u = s / 2.0
    if name in ('ikan', 'daun'):
        icon(c, name, cx, cy, s); return
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(max(0.9, s / 42.0)); c.setLineJoin(1); c.setLineCap(1)
    lw = c._lineWidth
    if name == 'bulan':
        poly(c, crescent_pts(cx - 0.12 * u, cy, 0.9 * u), YELLOW)
    elif name == 'susu':
        # gelas berisi susu putih
        c.setFillColor(Color(0.90, 0.95, 1.0))
        poly(c, [(cx - 0.5 * u, cy + 0.9 * u), (cx + 0.5 * u, cy + 0.9 * u), (cx + 0.38 * u, cy - 0.9 * u), (cx - 0.38 * u, cy - 0.9 * u)], Color(0.90, 0.95, 1.0))
        poly(c, [(cx - 0.46 * u, cy + 0.45 * u), (cx + 0.46 * u, cy + 0.45 * u), (cx + 0.38 * u, cy - 0.9 * u), (cx - 0.38 * u, cy - 0.9 * u)], white)
        c.setStrokeColor(LBLUE); c.setLineWidth(lw * 2); c.line(cx - 0.26 * u, cy + 0.25 * u, cx - 0.2 * u, cy - 0.65 * u)
    elif name == 'anggur':
        c.setStrokeColor(BROWN); c.setLineWidth(lw * 2); c.line(cx, cy + 0.6 * u, cx + 0.12 * u, cy + 0.95 * u)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        c.saveState(); c.translate(cx + 0.35 * u, cy + 0.78 * u); c.rotate(20)
        c.setFillColor(GREEN); c.ellipse(-0.3 * u, -0.13 * u, 0.3 * u, 0.13 * u, stroke=1, fill=1); c.restoreState()
        r = 0.2 * u
        rows = [(0.42, [-0.42, -0.14, 0.14, 0.42]), (0.08, [-0.28, 0.0, 0.28]), (-0.26, [-0.14, 0.14]), (-0.58, [0.0])]
        for yy, xs in rows:
            for xx in xs:
                c.setFillColor(PURPLE); c.circle(cx + xx * u, cy + yy * u, r, stroke=1, fill=1)
                c.setFillColor(white); c.circle(cx + xx * u - 0.07 * u, cy + yy * u + 0.07 * u, 0.04 * u, stroke=0, fill=1)
    elif name == 'pohon':
        c.setFillColor(BROWN); c.rect(cx - 0.13 * u, cy - 0.95 * u, 0.26 * u, 0.75 * u, stroke=1, fill=1)
        for (x, y, r) in [(-0.42, 0.05, 0.42), (0.42, 0.05, 0.42), (0.0, 0.45, 0.5), (0.0, 0.0, 0.45)]:
            c.setFillColor(GREEN); c.circle(cx + x * u, cy + y * u, r * u, stroke=1, fill=1)
        for (x, y, r) in [(-0.42, 0.05, 0.42), (0.42, 0.05, 0.42), (0.0, 0.45, 0.5), (0.0, 0.0, 0.45)]:
            c.setFillColor(GREEN); c.circle(cx + x * u, cy + y * u, r * u - lw / 2, stroke=0, fill=1)
    else:
        raise ValueError(name)
    c.restoreState()
