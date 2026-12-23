# -*- coding: utf-8 -*-
# WR7 Warnai sesuai huruf: pelangi a i u e o dengan dua awan.
import math
from reportlab.lib.colors import Color
from garis import *

AW, AH = 500, 450
WARNA = [('a', 'merah', Color(0.90, 0.22, 0.22)), ('i', 'jingga', Color(0.98, 0.58, 0.16)),
         ('u', 'kuning', Color(1.0, 0.84, 0.18)), ('e', 'hijau', Color(0.30, 0.68, 0.28)),
         ('o', 'biru', Color(0.25, 0.55, 0.92))]
KEY = {n: col for n, _, col in WARNA}
CX, CY = 250, 380
R = [236, 202, 168, 134, 100, 66]

def band_d(r0, r1, n=72):
    pts = [(CX + r0 * math.cos(math.pi * (1 - k / n)), CY - r0 * math.sin(math.pi * (1 - k / n))) for k in range(n + 1)]
    pts += [(CX + r1 * math.cos(math.pi * k / n), CY - r1 * math.sin(math.pi * k / n)) for k in range(n + 1)]
    return 'M ' + ' L '.join('%.2f %.2f' % p for p in pts) + ' Z'

def awan(a, cx, cy):
    union(a, [ellipse_d(cx + dx, cy + dy, r, r) for dx, dy, r in
              ((-52, 12, 32), (-18, -14, 40), (26, -10, 36), (56, 14, 30), (0, 18, 38))], OUT)
    a.face(cx + 2, cy + 6, 0.62)

def draw(a):
    for k in range(4):
        a.shape(star_d([40, 460, 70, 430][k], [60, 70, 150, 160][k], [18, 15, 11, 12][k]), MID)
    for k, (h, _, _) in enumerate(WARNA):
        a.shape(band_d(R[k], R[k + 1]), OUT, part=h)
        rm = (R[k] + R[k + 1]) / 2
        for t in (150, 115, 90, 65, 30) if k < 3 else (140, 90, 40):
            ang = math.radians(t)
            a.label(CX + rm * math.cos(ang), CY - rm * math.sin(ang), h, 25)
    awan(a, 96, 392); awan(a, 404, 392)
