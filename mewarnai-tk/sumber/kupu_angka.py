# -*- coding: utf-8 -*-
# WR6 Warnai sesuai angka: kupu-kupu di atas daun.
from reportlab.lib.colors import Color
from garis import *

AW, AH = 500, 500
WARNA = [('1', 'merah', Color(0.90, 0.22, 0.22)), ('2', 'kuning', Color(1.0, 0.84, 0.18)),
         ('3', 'biru', Color(0.25, 0.55, 0.92)), ('4', 'hijau', Color(0.30, 0.68, 0.28)),
         ('5', 'cokelat', Color(0.55, 0.36, 0.20))]
KEY = {n: col for n, _, col in WARNA}
SZ = 30

UPPER = 'M 236 236 C 180 252, 92 250, 62 200 C 32 150, 48 80, 108 72 C 170 66, 222 128, 238 180 Z'
LOWER = 'M 238 262 C 200 258, 122 268, 96 318 C 74 364, 108 414, 160 406 C 202 400, 230 352, 240 300 Z'
SPOTS = [(126, 146, 30), (192, 210, 13), (154, 344, 24)]

def draw(a):
    # dahan dan daun (4)
    a.line('M 60 470 C 160 452, 300 446, 440 460', OUT)
    leaf = 'M 70 468 C 26 426, 50 378, 116 380 C 128 432, 112 464, 70 468 Z'
    a.shape(leaf, MID, part='4'); a.shape(mirror(leaf, 250), MID, part='4')
    a.shape('M 250 470 C 218 446, 220 414, 250 394 C 280 414, 282 446, 250 470 Z', MID, part='4')
    for x, y in ((84, 428), (416, 428), (250, 438)):
        a.label(x, y, '4', SZ * 0.85)
    # sayap
    for side in (0, 1):
        f = (lambda d: d) if side == 0 else (lambda d: mirror(d, 250))
        a.shape(f(UPPER), OUT, part='1')
        a.shape(f(LOWER), OUT, part='2')
        for x, y, r in SPOTS:
            a.circle(x if side == 0 else 500 - x, y, r, MID, part='3')
    # badan, kepala, antena (5)
    for side in (1, -1):
        a.line('M %g 120 C %g 90, %g 70, %g 58' % (250 - 8 * side, 250 - 16 * side, 250 - 30 * side, 250 - 44 * side), MID)
        a.circle(250 - 48 * side, 54, 9, MID, part='5')
    a.ellipse(250, 252, 17, 104, OUT, part='5')
    a.circle(250, 132, 26, OUT, part='5')
    for y in (200, 240, 280, 320):
        a.line('M 236 %g C 244 %g, 256 %g, 264 %g' % (y, y + 5, y + 5, y), THIN)
    a.face(250, 128, 0.42, cheeks=False)
    # angka
    for side in (0, 1):
        X = (lambda x: x) if side == 0 else (lambda x: 500 - x)
        for x, y, n in ((68, 148, '1'), (134, 216, '1'), (206, 318, '2'), (110, 334, '2'),
                        (126, 146, '3'), (154, 344, '3')):
            a.label(X(x), y, n, SZ)
    a.label(250, 262, '5', SZ * 0.62)
