# -*- coding: utf-8 -*-
# Alat gambar tambahan untuk seri mewarnai (deswara.id/worksheet): pipa bergaris (kaki, leher, tali),
# titik pada kurva, garis melintang, rumput, tanah. Semua digambar sendiri.
import math
from reportlab.lib.colors import white
from garis import *
from halaman import Obj

def tube(a, d, w, lw=OUT):
    """garis tebal berongga: tepi hitam selebar lw, isi putih (kaki tipis, leher, tali tebal)"""
    c = a.c; p = a._path(d)
    c.saveState(); c.setLineCap(1); c.setLineJoin(1)
    c.setStrokeColor(INKL); c.setLineWidth(w * a.s); c.drawPath(p, stroke=1, fill=0)
    c.setStrokeColor(white); c.setLineWidth((w - 2 * lw) * a.s); c.drawPath(a._path(d), stroke=1, fill=0)
    c.restoreState()

def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
            u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1])

def samples(d, n=200):
    """titik-titik merata (kira-kira) sepanjang path M ... C ... (dengan arah)"""
    pts = []; cur = None
    for cmd, q in parse(d):
        if cmd == 'M': cur = q[0]
        elif cmd == 'L':
            for i in range(1, 21): pts.append((cur[0] + (q[0][0] - cur[0]) * i / 20, cur[1] + (q[0][1] - cur[1]) * i / 20))
            cur = q[0]
        elif cmd == 'C':
            for i in range(1, 41): pts.append(bez(cur, q[0], q[1], q[2], i / 40))
            cur = q[2]
    # samakan jarak
    L = [0]
    for i in range(1, len(pts)): L.append(L[-1] + math.dist(pts[i - 1], pts[i]))
    out = []; j = 0
    for k in range(n + 1):
        t = L[-1] * k / n
        while j < len(L) - 2 and L[j + 1] < t: j += 1
        seg = max(L[j + 1] - L[j], 1e-9); f = (t - L[j]) / seg
        x = pts[j][0] + (pts[j + 1][0] - pts[j][0]) * f; y = pts[j][1] + (pts[j + 1][1] - pts[j][1]) * f
        ang = math.atan2(pts[j + 1][1] - pts[j][1], pts[j + 1][0] - pts[j][0])
        out.append((x, y, ang))
    return out

def bands(a, d, w, ts, lw=MID, curve=0.0):
    """garis melintang pada pipa (belang ular, ruas) di posisi ts (0..1)"""
    sm = samples(d, 400)
    for t in ts:
        x, y, ang = sm[int(t * 400)]
        nx, ny = -math.sin(ang), math.cos(ang); h = w / 2 - OUT * 0.5
        bx, by = math.cos(ang) * curve, math.sin(ang) * curve
        a.line('M %.2f %.2f Q %.2f %.2f %.2f %.2f' % (x - nx * h, y - ny * h, x + bx, y + by, x + nx * h, y + ny * h), lw)

def grass(a, x0, y, k=1.0, lw=THIN):
    a.line('M %g %g C %g %g, %g %g, %g %g M %g %g C %g %g, %g %g, %g %g M %g %g C %g %g, %g %g, %g %g' % (
        x0, y, x0 - 2 * k, y - 15 * k, x0 - 6 * k, y - 25 * k, x0 - 12 * k, y - 32 * k,
        x0 + 8 * k, y, x0 + 8 * k, y - 20 * k, x0 + 10 * k, y - 30 * k, x0 + 12 * k, y - 42 * k,
        x0 + 16 * k, y, x0 + 18 * k, y - 15 * k, x0 + 22 * k, y - 23 * k, x0 + 28 * k, y - 28 * k), lw)

def rot_ellipse(cx, cy, rx, ry, deg, n=12):
    r = math.radians(deg); pts = []
    for i in range(n):
        t = 2 * math.pi * i / n
        x, y = rx * math.cos(t), ry * math.sin(t)
        pts.append((cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))
    return blob_d(pts, 1.0)

def petal_flower(a, cx, cy, r, n=6, lw=MID, center=0.42):
    """bunga sederhana: kelopak bulat di sekeliling, tengah bulat"""
    for i in range(n):
        t = 2 * math.pi * i / n - math.pi / 2
        a.ellipse(cx + math.cos(t) * r * 0.62, cy + math.sin(t) * r * 0.62, r * 0.42, r * 0.42, lw)
    a.circle(cx, cy, r * center, lw)

def leaf_d(x0, y0, x1, y1, w=0.35):
    """daun runcing dari (x0, y0) ke (x1, y1)"""
    dx, dy = x1 - x0, y1 - y0; nx, ny = -dy * w, dx * w
    return ('M %.2f %.2f C %.2f %.2f %.2f %.2f %.2f %.2f C %.2f %.2f %.2f %.2f %.2f %.2f Z' % (
        x0, y0, x0 + dx * 0.3 + nx, y0 + dy * 0.3 + ny, x0 + dx * 0.75 + nx * 0.8, y0 + dy * 0.75 + ny * 0.8, x1, y1,
        x0 + dx * 0.75 - nx * 0.8, y0 + dy * 0.75 - ny * 0.8, x0 + dx * 0.3 - nx, y0 + dy * 0.3 - ny, x0, y0))

def leaf(a, x0, y0, x1, y1, w=0.35, lw=MID, vein=True):
    a.shape(leaf_d(x0, y0, x1, y1, w), lw)
    if vein:
        a.line('M %.2f %.2f L %.2f %.2f' % (x0 + (x1 - x0) * 0.12, y0 + (y1 - y0) * 0.12, x0 + (x1 - x0) * 0.8, y0 + (y1 - y0) * 0.8), THIN * 0.8)

def smile(a, cx, cy, w, lw=THIN):
    a.line('M %g %g C %g %g %g %g %g %g' % (cx - w, cy, cx - w * 0.6, cy + w, cx + w * 0.6, cy + w, cx + w, cy), lw)

def cheeks(a, cx, cy, dx, rx=9, ry=5.5, lw=THIN):
    a.ellipse(cx - dx, cy, rx, ry, lw); a.ellipse(cx + dx, cy, rx, ry, lw)
