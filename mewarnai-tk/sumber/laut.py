# -*- coding: utf-8 -*-
# WR9 Hewan laut: gurita, kura-kura, ikan badut, bintang laut, rumput laut, gelembung.
from garis import *

AW, AH = 500, 530

def gurita(a, f):
    tA = 'M 176 270 C 140 300, 104 330, 96 370 C 90 400, 112 420, 134 408 C 118 398, 116 378, 128 360 C 146 334, 180 312, 206 290 Z'
    tB = 'M 212 286 C 200 330, 184 370, 190 404 C 196 430, 224 434, 232 414 C 218 412, 210 398, 214 380 C 220 352, 232 322, 242 292 Z'
    for t in (tA, mirror(tA, 250), tB, mirror(tB, 250)):
        a.shape(f(t), OUT)
    for x, y in ((150, 330), (122, 352), (206, 340), (198, 372)):
        a.shape(f(ellipse_d(x, y, 5, 5)), THIN); a.shape(f(ellipse_d(500 - x, y, 5, 5)), THIN)
    a.shape(f('M 160 240 C 150 140, 196 100, 250 100 C 304 100, 350 140, 340 240 C 336 270, 320 292, 298 298 '
              'L 202 298 C 180 292, 164 270, 160 240 Z'), OUT)
    for x, y, r in ((196, 148, 11), (300, 136, 8), (316, 166, 6), (220, 124, 6)):
        a.shape(f(ellipse_d(x, y, r, r)), THIN)

def ikan_badut(a, cx, cy):
    a.shape('M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g Z' % (cx - 50, cy, cx - 80, cy - 34, cx - 92, cy - 20, cx - 88, cy,
                                                                  cx - 92, cy + 20, cx - 80, cy + 34, cx - 50, cy), MID)       # ekor
    a.shape('M %g %g C %g %g %g %g %g %g Z' % (cx - 20, cy - 30, cx - 10, cy - 58, cx + 24, cy - 56, cx + 22, cy - 30), MID)    # sirip atas
    body = ellipse_d(cx, cy, 60, 36)
    a.shape(body, OUT)
    a.clip(body)
    for x in (cx - 36, cx + 2):
        a.line('M %g %g C %g %g %g %g %g %g' % (x - 4, cy - 40, x + 6, cy - 14, x + 6, cy + 14, x - 4, cy + 40), MID)
        a.line('M %g %g C %g %g %g %g %g %g' % (x + 14, cy - 40, x + 24, cy - 14, x + 24, cy + 14, x + 14, cy + 40), MID)
    a.unclip()
    a.shape(body, OUT, fill=None)
    a.shape('M %g %g C %g %g %g %g %g %g Z' % (cx - 4, cy + 12, cx - 20, cy + 30, cx - 6, cy + 34, cx + 10, cy + 22), THIN)     # sirip samping
    a.eye(cx + 38, cy - 8, 7, 9)
    a.line('M %g %g C %g %g %g %g %g %g' % (cx + 46, cy + 12, cx + 50, cy + 16, cx + 54, cy + 14, cx + 56, cy + 10), THIN)

def kura(a, cx, cy):
    for dx, dy, rx, ry in ((-56, 10, 26, 13), (52, 12, 24, 12)):
        a.ellipse(cx + dx, cy + dy, rx, ry, MID)                                          # kaki
    a.circle(cx + 86, cy - 14, 22, OUT)                                                   # kepala
    a.dot(cx + 94, cy - 18, 4.2)
    a.line('M %g %g C %g %g %g %g %g %g' % (cx + 90, cy - 4, cx + 94, cy, cx + 100, cy, cx + 104, cy - 4), THIN)
    shell = 'M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g Z' % (cx - 72, cy + 6, cx - 70, cy - 76, cx + 70, cy - 76, cx + 72, cy + 6,
                                                                  cx + 30, cy + 14, cx - 30, cy + 14, cx - 72, cy + 6)
    a.shape(shell, OUT)
    a.clip(shell)
    a.shape(blob_d([(cx - 22, cy - 46), (cx + 22, cy - 46), (cx + 34, cy - 16), (cx + 12, cy + 2), (cx - 12, cy + 2), (cx - 34, cy - 16)], 0.4), MID)
    for d in ((-22, -46, -40, -66), (22, -46, 40, -66), (34, -16, 80, -20), (-34, -16, -80, -20), (-12, 2, -20, 20), (12, 2, 20, 20)):
        a.line('M %g %g L %g %g' % (cx + d[0], cy + d[1], cx + d[2], cy + d[3]), MID)
    a.unclip()
    a.shape(shell, OUT, fill=None)
    a.line('M %g %g C %g %g %g %g %g %g' % (cx - 74, cy + 6, cx - 30, cy + 18, cx + 30, cy + 18, cx + 74, cy + 6), MID)

def ikan_kecil(a, cx, cy):
    a.shape('M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g Z' % (cx + 34, cy, cx + 60, cy - 26, cx + 70, cy - 14, cx + 66, cy,
                                                                  cx + 70, cy + 14, cx + 60, cy + 26, cx + 34, cy), MID)
    a.ellipse(cx, cy, 42, 26, OUT)
    a.eye(cx - 20, cy - 5, 6, 8)
    a.line('M %g %g C %g %g %g %g %g %g' % (cx - 34, cy + 9, cx - 31, cy + 13, cx - 27, cy + 13, cx - 24, cy + 9), THIN)
    for dx in (4, 18):
        a.line('M %g %g C %g %g %g %g %g %g' % (cx + dx, cy - 20, cx + dx + 10, cy - 8, cx + dx + 10, cy + 8, cx + dx, cy + 20), THIN)

def draw(a):
    # gelembung
    for x, y, r in ((186, 86, 9), (204, 58, 13), (392, 86, 15), (424, 52, 10), (446, 120, 8), (60, 230, 10), (40, 200, 6)):
        a.circle(x, y, r, MID)
    # rumput laut
    a.shape('M 448 500 C 430 440, 470 410, 450 350 C 440 316, 456 290, 470 270 C 478 300, 470 330, 476 360 C 486 410, 456 450, 472 500 Z', MID)
    a.shape('M 474 500 C 470 460, 496 430, 488 390 C 498 420, 500 470, 492 500 Z', MID)
    # pasir
    a.shape('M 0 486 C 90 468, 170 496, 250 482 C 330 468, 410 494, 500 478 L 500 530 L 0 530 Z', MID)
    for x, y in ((120, 506), (300, 512), (210, 516), (380, 506)):
        a.dot(x, y, 3)
    # gurita (diperkecil sedikit)
    f = lambda d: move(d, 0, 4, 0.9, 250, 260)
    gurita(a, f)
    a.face(250, move('M 250 212', 0, 4, 0.9, 250, 260) and 214, 1.05, mouth='tertawa')
    ikan_badut(a, 104, 112)
    ikan_kecil(a, 400, 236)
    kura(a, 108, 462)
    a.shape(star_d(420, 492, 34, 16), OUT)
    a.dot(410, 488, 3); a.dot(430, 488, 3); a.line('M 414 500 C 418 504, 422 504, 426 500', THIN)
