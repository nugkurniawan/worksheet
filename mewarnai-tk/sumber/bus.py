# -*- coding: utf-8 -*-
# WR3 Kendaraan: bus sekolah berisi anak-anak, jalan, dan awan.
from garis import *

AW, AH = 500, 520

def anak(a, cx, cy, rambut):
    a.circle(cx, cy, 20, MID)
    if rambut == 'pendek':
        a.shape('M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g Z' % (
            cx - 20, cy - 2, cx - 22, cy - 26, cx + 22, cy - 26, cx + 20, cy - 2,
            cx + 12, cy - 10, cx - 2, cy - 14, cx - 8, cy - 8, cx - 12, cy - 12, cx - 18, cy - 8, cx - 20, cy - 2), MID)
    else:   # dua kuncir
        a.circle(cx - 23, cy - 8, 8, MID); a.circle(cx + 23, cy - 8, 8, MID)
        a.circle(cx, cy, 20, MID)
        a.shape('M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g Z' % (
            cx - 20, cy - 2, cx - 20, cy - 26, cx + 20, cy - 26, cx + 20, cy - 2,
            cx + 8, cy - 12, cx - 8, cy - 12, cx - 20, cy - 2), MID)
    a.dot(cx - 7, cy + 4, 2.6); a.dot(cx + 7, cy + 4, 2.6)
    a.line('M %g %g C %g %g %g %g %g %g' % (cx - 6, cy + 11, cx - 3, cy + 15, cx + 3, cy + 15, cx + 6, cy + 11), THIN * 0.8)

def draw(a):
    a.shape(cloud_d(110, 92, 140, 62), MID); a.shape(cloud_d(392, 66, 112, 50), MID)
    # jalan
    a.line('M 10 432 L 490 432', MID)
    a.line('M 10 508 L 490 508', MID)
    for x in (30, 140, 250, 360):
        a.shape(rrect_d(x, 466, 70, 10, 5), THIN)
    # moncong depan dan bemper
    a.shape('M 396 268 L 446 270 C 462 272, 472 284, 472 300 L 472 372 C 472 380, 466 384, 458 384 L 396 384 Z', OUT)
    a.circle(458, 304, 9, THIN)
    a.shape(rrect_d(392, 368, 92, 18, 8), MID)
    # badan bus
    a.shape(rrect_d(32, 186, 384, 198, 26), OUT)
    a.line('M 34 214 L 414 214', MID)                     # garis atap
    for k, x in enumerate((58, 128, 198, 268)):           # jendela
        a.shape(rrect_d(x, 230, 56, 62, 10), MID)
    anak(a, 86, 268, 'pendek'); anak(a, 156, 268, 'kuncir'); anak(a, 296, 268, 'pendek')
    a.shape(rrect_d(342, 230, 58, 140, 8), MID)          # pintu
    a.line('M 371 232 L 371 368', THIN)
    a.shape(rrect_d(350, 240, 14, 50, 4), THIN); a.shape(rrect_d(378, 240, 14, 50, 4), THIN)
    a.line('M 34 306 L 334 306', MID); a.line('M 34 346 L 334 346', MID)
    a.label(184, 326, 'BUS SEKOLAH', 26)
    a.shape(rrect_d(414, 218, 10, 40, 4), THIN)          # spion
    # roda
    for cx in (116, 368):
        a.circle(cx, 386, 42, OUT); a.circle(cx, 386, 17, MID); a.dot(cx, 386, 4)
