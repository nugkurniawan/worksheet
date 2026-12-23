# -*- coding: utf-8 -*-
# WR5 Rumahku: rumah, pohon, dan matahari.
import math
from garis import *

AW, AH = 500, 540

def bunga_kecil(a, cx, cy, r=12):
    a.line('M %g %g L %g %g' % (cx, cy + r, cx, 500), MID)
    for k in range(5):
        t = math.radians(-90 + k * 72)
        a.circle(cx + r * math.cos(t), cy + r * math.sin(t), r * 0.75, THIN)
    a.circle(cx, cy, r * 0.6, THIN)

def draw(a):
    a.shape(cloud_d(110, 78, 130, 56), MID)
    # matahari
    for k in range(10):
        t = math.radians(k * 36)
        cx, cy = 410 + 66 * math.cos(t), 92 + 66 * math.sin(t)
        px, py = -math.sin(t), math.cos(t)
        a.shape('M %g %g L %g %g L %g %g Z' % (410 + 50 * math.cos(t) + 9 * px, 92 + 50 * math.sin(t) + 9 * py,
                                             410 + 76 * math.cos(t), 92 + 76 * math.sin(t),
                                             410 + 50 * math.cos(t) - 9 * px, 92 + 50 * math.sin(t) - 9 * py), MID)
    a.circle(410, 92, 50, OUT)
    a.face(410, 86, 0.75, mouth='tertawa')
    # tanah dan jalan setapak
    a.line('M 12 500 L 488 500', MID)
    a.line('M 228 500 C 222 510, 210 520, 196 532', MID); a.line('M 272 500 C 278 510, 290 520, 304 532', MID)
    # pohon
    a.shape('M 400 500 L 404 320 L 436 320 L 442 500 Z', OUT)
    a.line('M 418 470 C 414 450, 416 430, 422 420', THIN)
    union(a, [ellipse_d(x, y, r, r) for x, y, r in ((420, 226, 50), (420, 270, 44), (378, 258, 44), (462, 254, 42), (398, 306, 46), (448, 304, 42))])
    for x, y in ((396, 250), (448, 262), (416, 306)):
        a.circle(x, y, 11, THIN)
        a.line('M %g %g C %g %g %g %g %g %g' % (x, y - 11, x + 1, y - 16, x + 3, y - 19, x + 6, y - 21), THIN)
    # rumah
    a.shape('M 292 168 L 326 168 L 326 238 L 292 238 Z', OUT)                   # cerobong
    a.shape(rrect_d(286, 158, 46, 16, 5), MID)
    a.shape('M 120 268 L 360 268 L 360 500 L 120 500 Z', OUT)                     # dinding
    a.shape('M 92 280 C 86 280, 84 274, 88 270 L 232 150 C 236 146, 244 146, 248 150 L 392 270 C 396 274, 394 280, 388 280 Z', OUT)  # atap
    a.circle(240, 226, 20, MID); a.line('M 240 206 L 240 246', THIN); a.line('M 220 226 L 260 226', THIN)
    a.shape('M 208 500 L 208 404 C 208 378, 272 378, 272 404 L 272 500 Z', OUT)  # pintu
    a.dot(260, 448, 4.5)
    for x in (142, 290):                                                       # jendela
        a.shape(rrect_d(x, 312, 52, 52, 6), MID)
        a.line('M %g 314 L %g 362 M %g 338 L %g 338' % (x + 26, x + 26, x + 2, x + 50), THIN)
        a.shape(rrect_d(x - 6, 364, 64, 10, 4), THIN)
    bunga_kecil(a, 52, 440); bunga_kecil(a, 86, 462, 10)
