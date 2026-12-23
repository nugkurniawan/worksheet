# -*- coding: utf-8 -*-
# WR8 Simetri: burung hantu. Separuh kiri bergaris tebal, separuh kanan titik-titik untuk ditebalkan.
from garis import *

AW, AH = 500, 520

def burung_hantu(a):
    # dahan
    a.shape(rrect_d(20, 470, 460, 26, 13), OUT)
    a.line('M 90 476 C 100 482, 112 484, 126 484', THIN); a.line('M 410 476 C 400 482, 388 484, 374 484', THIN)
    a.shape('M 60 472 C 40 440, 52 414, 92 404 C 100 440, 88 462, 60 472 Z', MID)
    a.shape(mirror('M 60 472 C 40 440, 52 414, 92 404 C 100 440, 88 462, 60 472 Z', 250), MID)
    # jambul telinga
    tuft = 'M 138 168 C 128 136, 118 104, 112 72 C 140 86, 170 108, 196 128 Z'
    a.shape(tuft, OUT); a.shape(mirror(tuft, 250), OUT)
    # badan
    a.shape('M 250 96 C 352 96, 404 182, 404 292 C 404 404, 340 472, 250 472 C 160 472, 96 404, 96 292 C 96 182, 148 96, 250 96 Z', OUT)
    # sayap
    wing = 'M 112 252 C 64 300, 66 392, 124 442 C 148 400, 154 330, 140 280 C 134 266, 124 256, 112 252 Z'
    a.shape(wing, OUT); a.shape(mirror(wing, 250), OUT)
    for d in ('M 92 330 C 104 336, 116 340, 130 340', 'M 92 370 C 104 376, 118 380, 132 380'):
        a.line(d, THIN); a.line(mirror(d, 250), THIN)
    # perut dan bulu
    a.shape('M 250 300 C 316 300, 348 350, 344 400 C 340 440, 300 462, 250 462 C 200 462, 160 440, 156 400 C 152 350, 184 300, 250 300 Z', MID)
    for row, (y, xs) in enumerate(((350, (214, 250, 286)), (388, (196, 232, 268, 304)), (426, (214, 250, 286)))):
        for x in xs:
            a.line('M %g %g C %g %g %g %g %g %g' % (x - 14, y, x - 8, y + 12, x + 8, y + 12, x + 14, y), THIN)
    # mata
    for ex in (192, 308):
        a.circle(ex, 214, 56, OUT)
        a.eye(ex, 216, 26, 30)
    # paruh dan kaki
    a.shape('M 234 262 C 240 258, 260 258, 266 262 L 252 292 C 251 294, 249 294, 248 292 Z', MID)
    for fx in (214, 286):
        for dx in (-12, 0, 12):
            a.shape(ellipse_d(fx + dx, 474, 7, 11), THIN)

def draw(a):
    a.clip('M -10 -10 L 250 -10 L 250 %g L -10 %g Z' % (AH + 10, AH + 10))
    burung_hantu(a)
    a.unclip()
    b = Art(a.c, a.x, a.y, a.s, a.h, dotted=True)
    b.clip('M 250 -10 L %g -10 L %g %g L 250 %g Z' % (AW + 10, AW + 10, AH + 10, AH + 10))
    burung_hantu(b)
    b.unclip()

def draw_full(a):
    burung_hantu(a)
