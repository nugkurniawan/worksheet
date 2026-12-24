# -*- coding: utf-8 -*-
# Mahkota, topeng hewan, dan jam tangan kertas untuk seri Warnai, Gunting, Tempel (deswara.id/worksheet).
# Satuan: kotak AW x AH, y ke bawah. Lubang mata digambar putus-putus (garis gunting). Semua digambar sendiri.
import math
from garis import *
from kit import *
from halaman import Obj, cut_style, scissors
import huruf

def cut_shape(a, d, lw=1.6):
    c = a.c; c.saveState(); cut_style(c, lw); c.setLineJoin(1); c.drawPath(a._path(d), stroke=1, fill=0); c.restoreState()

def eye_hole(a, cx, cy, rx, ry, surround=True):
    if surround:
        a.shape('M %g %g C %g %g, %g %g, %g %g C %g %g, %g %g, %g %g Z' % (
            cx - rx * 1.55, cy + ry * 0.2, cx - rx * 0.9, cy - ry * 2.0, cx + rx * 0.9, cy - ry * 2.0, cx + rx * 1.55, cy + ry * 0.2,
            cx + rx * 0.9, cy + ry * 1.9, cx - rx * 0.9, cy + ry * 1.9, cx - rx * 1.55, cy + ry * 0.2), MID)
    cut_shape(a, ellipse_d(cx, cy, rx, ry))
    x, y = a.pt(cx + rx * 0.9, cy - ry * 1.05)
    scissors(a.c, x, y, 7, -35)

def punch(a, cx, cy):
    a.circle(cx, cy, 9, THIN)
    a.dot(cx, cy, 2.5)

# ---------------------------------------------------------------- mahkota
def mahkota_raja(a):
    d = 'M 10 196 L 10 74 L 72 124 L 130 34 L 190 112 L 250 14 L 310 112 L 370 34 L 428 124 L 490 74 L 490 196 Z'
    a.shape(d, OUT)
    for (x, y, r) in ((10, 74, 13), (130, 34, 15), (250, 14, 17), (370, 34, 15), (490, 74, 13)):
        a.circle(x, y, r, MID)
    a.line('M 10 140 L 490 140', MID)
    a.line('M 10 184 L 490 184', THIN)
    for k, x in enumerate(range(50, 470, 60)):
        if k % 2 == 0: a.shape('M %g 162 L %g 148 L %g 162 L %g 176 Z' % (x - 16, x, x + 16, x), MID)
        else: a.ellipse(x, 162, 15, 11, MID)
    a.shape(heart_d(250, 96, 18), MID)
    a.shape(star_d(130, 100, 16), THIN); a.shape(star_d(370, 100, 16), THIN)
    a.circle(52, 116, 8, THIN); a.circle(448, 116, 8, THIN); a.circle(190, 128, 6, THIN); a.circle(310, 128, 6, THIN)

def mahkota_bunga(a):
    band = rrect_d(10, 124, 480, 72, 10)
    for i, x in enumerate((50, 150, 250, 350, 450)):
        leaf(a, x + 30, 126, x + 64, 86, 0.35, MID)
    for i, x in enumerate((50, 150, 250, 350, 450)):
        r = 58 if i % 2 == 0 else 50
        n = 6 if i % 2 == 0 else 5
        for k in range(n):
            t = 2 * math.pi * k / n - math.pi / 2
            a.ellipse(x + math.cos(t) * r * 0.6, 84 + math.sin(t) * r * 0.6, r * 0.44, r * 0.44, OUT)
    a.shape(band, OUT)
    for i, x in enumerate((50, 150, 250, 350, 450)):
        r = 58 if i % 2 == 0 else 50
        a.circle(x, 84, r * 0.38, MID)
    for x in range(30, 480, 40):
        a.dot(x, 176, 4)
    a.line('M 10 150 C 60 140, 100 160, 150 150 C 200 140, 240 160, 290 150 C 340 140, 380 160, 430 150 C 460 145, 480 150, 490 152', THIN)

# ---------------------------------------------------------------- topeng
def topeng_kucing(a):
    ear = 'M 102 150 C 104 90, 112 46, 126 26 C 160 48, 196 76, 226 104 Z'
    a.shape(ear, OUT); a.shape(mirror(ear, 260), OUT)
    a.line('M 126 128 C 128 96, 132 70, 138 56 C 156 72, 176 88, 192 104', THIN)
    a.line(mirror('M 126 128 C 128 96, 132 70, 138 56 C 156 72, 176 88, 192 104', 260), THIN)
    face = 'M 260 76 C 384 76, 470 136, 480 236 C 490 334, 400 402, 260 402 C 120 402, 30 334, 40 236 C 50 136, 136 76, 260 76 Z'
    a.shape(face, OUT)
    for x in (236, 260, 284):
        a.line('M %g 84 C %g 104, %g 122, %g 140' % (x, x + (x - 260) * 0.15, x + (x - 260) * 0.25, x + (x - 260) * 0.3), MID)
    eye_hole(a, 176, 222, 40, 26); eye_hole(a, 344, 222, 40, 26)
    a.shape('M 240 290 C 240 278, 280 278, 280 290 C 280 300, 266 310, 260 314 C 254 310, 240 300, 240 290 Z', MID)
    a.line('M 260 314 L 260 328 M 222 324 C 230 346, 256 346, 260 328 C 264 346, 290 346, 298 324', MID)
    for d in ('M 180 296 C 140 288, 110 288, 76 292', 'M 182 314 C 142 316, 108 322, 80 332', 'M 188 330 C 156 340, 126 352, 104 368'):
        a.line(d, THIN); a.line(mirror(d, 260), THIN)
    a.ellipse(140, 290, 20, 12, THIN); a.ellipse(380, 290, 20, 12, THIN)
    punch(a, 62, 230); punch(a, 458, 230)

def topeng_singa(a):
    cs = []
    for i in range(16):
        t = 2 * math.pi * i / 16
        cs.append(ellipse_d(260 + 196 * math.cos(t), 226 + 172 * math.sin(t), 48, 48))
    cs.append(ellipse_d(260, 226, 200, 176))
    union(a, cs, OUT)
    for i in range(16):
        t = 2 * math.pi * (i + 0.5) / 16
        a.line('M %g %g L %g %g' % (260 + 176 * math.cos(t), 226 + 154 * math.sin(t), 260 + 222 * math.cos(t), 226 + 196 * math.sin(t)), THIN)
    a.circle(156, 104, 34, OUT); a.circle(364, 104, 34, OUT)
    a.circle(156, 104, 18, THIN); a.circle(364, 104, 18, THIN)
    a.shape('M 260 86 C 360 86, 412 150, 410 230 C 408 318, 344 370, 260 370 C 176 370, 112 318, 110 230 C 108 150, 160 86, 260 86 Z', OUT)
    eye_hole(a, 196, 206, 36, 24); eye_hole(a, 324, 206, 36, 24)
    a.ellipse(232, 302, 36, 26, MID); a.ellipse(288, 302, 36, 26, MID)
    for (x, y) in ((216, 296), (232, 310), (246, 294), (274, 294), (288, 310), (304, 296)):
        a.dot(x, y, 3.5)
    a.shape('M 238 266 C 238 254, 282 254, 282 266 C 282 278, 268 288, 260 292 C 252 288, 238 278, 238 266 Z', MID)
    a.shape('M 240 326 C 244 346, 276 346, 280 326 Z', MID)
    a.line('M 196 152 C 206 144, 222 144, 232 150', THIN); a.line(mirror('M 196 152 C 206 144, 222 144, 232 150', 260), THIN)
    punch(a, 38, 226); punch(a, 482, 226)

def topeng_kelinci(a):
    for x in (186, 334):
        a.shape(ellipse_d(x, 112, 42, 108), OUT)
        a.shape(ellipse_d(x, 120, 22, 78), THIN)
    face = ellipse_d(260, 310, 210, 154)
    a.shape(face, OUT)
    a.line('M 176 196 C 188 186, 204 184, 214 190', THIN); a.line(mirror('M 176 196 C 188 186, 204 184, 214 190', 260), THIN)
    eye_hole(a, 186, 284, 38, 25); eye_hole(a, 334, 284, 38, 25)
    a.shape(heart_d(260, 356, 20), MID)
    a.line('M 260 372 L 260 384 M 230 382 C 240 398, 256 398, 260 384 C 264 398, 280 398, 290 382', MID)
    a.shape('M 246 392 L 274 392 L 274 418 C 274 424, 246 424, 246 418 Z', THIN)
    a.line('M 260 392 L 260 422', THIN * 0.8)
    for d in ('M 200 358 L 130 348', 'M 200 372 L 132 382'):
        a.line(d, THIN); a.line(mirror(d, 260), THIN)
    a.ellipse(152, 346, 18, 11, THIN); a.ellipse(368, 346, 18, 11, THIN)
    punch(a, 68, 310); punch(a, 452, 310)

def topeng_beruang(a):
    for x in (118, 402):
        a.circle(x, 112, 58, OUT); a.circle(x, 112, 32, THIN)
    a.shape('M 260 64 C 392 64, 482 140, 480 242 C 478 340, 390 404, 260 404 C 130 404, 42 340, 40 242 C 38 140, 128 64, 260 64 Z', OUT)
    a.line('M 222 92 C 236 84, 250 84, 260 92 C 270 84, 284 84, 298 92', THIN)
    eye_hole(a, 178, 214, 40, 26); eye_hole(a, 342, 214, 40, 26)
    a.ellipse(260, 316, 88, 64, MID)
    a.shape('M 228 290 C 228 274, 292 274, 292 290 C 292 304, 272 314, 260 316 C 248 314, 228 304, 228 290 Z', MID)
    a.line('M 260 316 L 260 334 M 232 336 C 240 352, 256 352, 260 334 C 264 352, 280 352, 288 336', MID)
    a.ellipse(126, 300, 22, 13, THIN); a.ellipse(394, 300, 22, 13, THIN)
    punch(a, 64, 244); punch(a, 456, 244)

# ---------------------------------------------------------------- jam tangan
def jam_tangan(a, title=None):
    a.shape(rrect_d(4, 46, 492, 56, 26), OUT)
    for x in range(330, 470, 22):
        a.circle(x, 74, 5, THIN)
    a.shape(rrect_d(100, 52, 26, 44, 6), MID)
    a.line('M 113 52 L 113 96', THIN)
    a.circle(250, 74, 70, OUT)
    a.circle(250, 74, 56, MID)
    c = a.c
    for k in range(12):
        t = math.radians(k * 30 - 90)
        if k % 3: a.dot(250 + 47 * math.cos(t), 74 + 47 * math.sin(t), 2.6)
    for s, (dx, dy) in (('12', (0, -40)), ('3', (40, 0)), ('6', (0, 40)), ('9', (-40, 0))):
        u = 7.2
        x, y = a.pt(250 + dx, 74 + dy)
        w = huruf.width(s) * u * a.s
        huruf.draw(c, s, x - w / 2, y - u * a.s, u * a.s, 'solid', lw=max(1.2, 2.2 * a.s))
    a.dot(250, 74, 6)
    a.shape(rrect_d(238, 0, 24, 8, 3), MID)

PAKAI = {
    'mahkota raja': Obj(500, 210, mahkota_raja), 'mahkota bunga': Obj(500, 210, mahkota_bunga),
    'kucing': Obj(520, 420, topeng_kucing), 'singa': Obj(520, 450, topeng_singa),
    'kelinci': Obj(520, 470, topeng_kelinci), 'beruang': Obj(520, 420, topeng_beruang),
    'jam tangan': Obj(500, 150, jam_tangan),
}
