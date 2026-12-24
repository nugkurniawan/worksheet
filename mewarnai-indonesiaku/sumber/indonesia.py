# -*- coding: utf-8 -*-
# Gambar budaya Indonesia untuk seri Indonesiaku (deswara.id/worksheet): pakaian adat, rumah adat, alat musik,
# makanan khas, dan bendera Merah Putih. Satuan: kotak AW x AH, y ke bawah. Semua digambar sendiri dengan path.
import math
from garis import *
from kit import *
from halaman import Obj
import orang
from orang import T, kid

# ================================================================ pakaian adat (anak, kotak 200 x 340)
HAIR_PARTED = 'M 38 98 C 30 42, 70 26, 100 26 C 130 26, 170 42, 162 98 C 152 72, 124 58, 100 62 C 76 58, 48 72, 38 98 Z'

def sanggul(t, flowers=False):
    t.circle(100, 32, 26, OUT)
    t.line('M 80 30 C 90 22, 110 22, 120 30', THIN)
    if flowers:
        for (x, y) in ((76, 30), (124, 30), (100, 10)):
            for k in range(5):
                a = 2 * math.pi * k / 5 - math.pi / 2
                t.ellipse(x + math.cos(a) * 7, y + math.sin(a) * 7, 6, 6, THIN)
            t.circle(x, y, 3.5, THIN * 0.8)

def kebaya_over(t, bros=True):
    t.shape('M 80 150 L 100 206 L 120 150 Z', THIN)
    t.line('M 86 174 L 114 174', THIN * 0.8)
    t.line('M 60 238 C 80 254, 120 254, 140 238', MID)
    if bros:
        for y in (172, 188, 204): t.circle(100, y + 14, 4.5, THIN)

def blangkon(t):
    d = 'M 36 98 C 30 40, 66 24, 100 24 C 134 24, 170 40, 164 98 C 150 82, 130 74, 100 74 C 70 74, 50 82, 36 98 Z'
    t.shape(d, OUT)
    t.clip(d)
    for k in range(-2, 9):
        x = 30 + k * 18
        t.line('M %g 100 C %g 80, %g 50, %g 20' % (x, x + 8, x + 18, x + 26), THIN * 0.7)
    t.unclip()
    t.shape(d, OUT, fill=None)
    t.line('M 40 84 C 70 66, 130 66, 160 84', MID)

def beskap_over(t):
    t.shape('M 86 146 L 114 146 L 114 158 L 86 158 Z', THIN)
    t.line('M 100 158 C 110 180, 124 210, 132 244', MID)
    for y in (172, 190, 208, 226): t.dot(100 + (y - 158) * 0.38 + 4, y, 3)
    t.shape(rrect_d(58, 226, 84, 12, 3), THIN)

def udeng(t):
    t.shape('M 90 68 C 92 50, 98 38, 104 30 C 110 40, 114 54, 116 68 Z', MID)
    d = 'M 38 86 C 66 60, 134 60, 162 86 L 162 104 C 134 80, 66 80, 38 104 Z'
    t.shape(d, OUT)
    t.line('M 40 95 C 68 72, 132 72, 160 95', THIN)
    t.shape(ellipse_d(103, 68, 10, 7), THIN)

def saput_over(t):
    d = 'M 58 226 L 142 226 L 148 276 C 120 286, 80 286, 52 276 Z'
    t.shape(d, OUT)
    t.line('M 104 228 C 108 248, 110 262, 112 282', THIN)
    t.shape(rrect_d(56, 222, 88, 12, 3), THIN)

def selendang_bali(t):
    t.shape(rrect_d(56, 216, 88, 16, 4), MID)
    t.shape('M 124 228 C 128 248, 132 262, 138 276 L 126 280 C 120 264, 118 248, 116 230 Z', MID)
    t.shape('M 112 226 C 110 218, 124 216, 126 224 C 128 232, 114 234, 112 226 Z', THIN)

def tingkuluak(t):
    d = 'M 100 30 C 64 30, 30 40, 2 18 C 12 50, 30 72, 52 80 L 148 80 C 170 72, 188 50, 198 18 C 170 40, 136 30, 100 30 Z'
    t.shape(d, OUT)
    t.clip(d)
    for k in range(9):
        t.line('M %g 30 L %g 84' % (40 + k * 15, 44 + k * 14), THIN * 0.7)
    t.unclip()
    t.shape(d, OUT, fill=None)
    t.line('M 50 80 C 80 70, 120 70, 150 80', MID)
    for x in range(56, 150, 12):
        t.line('M %g 80 L %g 90' % (x, x), THIN * 0.7)

def kurung_over(t):
    d = 'M 60 228 L 140 228 L 148 278 L 52 278 Z'
    t.shape(d, OUT)
    for k in range(8):
        x = 56 + k * 12
        t.shape('M %g 278 L %g 264 L %g 278 Z' % (x, x + 6, x + 12), THIN * 0.8)
    t.shape('M 62 154 L 80 150 L 146 238 L 132 248 Z', MID)
    for y in (240, 246, 252): pass

def deta(t):
    d = 'M 38 94 C 38 56, 62 38, 100 38 C 138 38, 162 56, 162 94 C 140 80, 60 80, 38 94 Z'
    t.shape('M 118 46 C 140 30, 160 22, 176 20 C 168 36, 160 52, 150 70 Z', MID)
    t.shape(d, OUT)
    for k in range(3):
        t.line('M %g %g C %g %g, %g %g, %g %g' % (48, 82 - k * 12, 80, 66 - k * 12, 120, 66 - k * 12, 152, 82 - k * 12), THIN * 0.8)

def samping_over(t):
    d = 'M 60 226 L 140 226 L 146 272 L 54 272 Z'
    t.shape(d, OUT)
    t.clip(d)
    for k in range(-4, 10):
        t.line('M %g 226 L %g 276' % (40 + k * 14, 60 + k * 14), THIN * 0.7)
        t.line('M %g 226 L %g 276' % (60 + k * 14, 40 + k * 14), THIN * 0.7)
    t.unclip()
    t.shape(d, OUT, fill=None)
    t.shape(rrect_d(58, 222, 84, 10, 3), THIN)
    t.shape('M 86 150 L 100 172 L 114 150', THIN, fill=None)

def pair(left, right, gap=20):
    """dua anak berdampingan dalam satu gambar (kotak 420 x 340)"""
    def f(a):
        kid(T(a, 0, 0), **left); kid(T(a, 200 + gap, 0), **right)
    return Obj(420, 340, f)

def jawa_l(): return dict(hair='custom', top='polos', bottom='jarik', over_head=blangkon, over_body=beskap_over, arms=('bawah', 'bawah'))
def jawa_p(): return dict(hair='custom', top='polos', bottom='jarik', behind=lambda t: sanggul(t),
                          over_head=lambda t: t.shape(HAIR_PARTED, OUT), over_body=kebaya_over, arms=('depan', 'depan'))
def bali_l(): return dict(hair='cepak', top='kemeja', bottom='kain', over_head=udeng, over_body=saput_over)
def bali_p(): return dict(hair='custom', top='polos', bottom='kain', behind=lambda t: sanggul(t, True),
                          over_head=lambda t: t.shape(HAIR_PARTED, OUT), over_body=lambda t: (kebaya_over(t, False), selendang_bali(t)), arms=('depan', 'depan'))
def minang_l(): return dict(hair='custom', top='polos', bottom='celana', over_head=deta, over_body=samping_over)
def minang_p(): return dict(hair='custom', top='polos', bottom='kain', over_head=tingkuluak, over_body=kurung_over, arms=('depan', 'depan'))

# ================================================================ rumah adat (kotak 400 x 320)
def joglo(a):
    a.line('M 0 306 L 400 306', MID)
    a.shape(rrect_d(20, 276, 360, 22, 3), OUT)
    a.shape(rrect_d(150, 298, 100, 10, 2), MID)
    a.shape(rrect_d(120, 196, 160, 80, 2), MID)
    a.shape(rrect_d(178, 214, 44, 62, 2), MID); a.line('M 200 214 L 200 276', THIN)
    for x in (134, 252): a.shape(rrect_d(x, 216, 22, 30, 2), THIN)
    for x in (50, 110, 290, 350):
        a.shape(rrect_d(x - 7, 196, 14, 80, 2), MID); a.shape(rrect_d(x - 12, 266, 24, 10, 2), THIN)
    low = 'M 0 206 L 76 148 L 324 148 L 400 206 Z'
    a.shape(low, OUT)
    a.clip(low)
    for x in range(-40, 440, 24): a.line('M %g 206 L %g 148' % (x, 200 + (x - 200) * 0.55), THIN * 0.7)
    a.unclip(); a.shape(low, OUT, fill=None)
    top = 'M 104 152 L 150 38 L 250 38 L 296 152 Z'
    a.shape(top, OUT)
    a.clip(top)
    for x in range(90, 320, 18): a.line('M %g 152 L %g 38' % (x, 200 + (x - 200) * 0.45), THIN * 0.7)
    a.unclip(); a.shape(top, OUT, fill=None)
    a.line('M 140 38 L 260 38', OUT)
    for x in (140, 260): a.shape('M %g 40 C %g 24, %g 20, %g 18' % (x, x, x + (8 if x > 200 else -8), x + (16 if x > 200 else -16)), MID, fill=None)

def gadang(a):
    a.line('M 0 306 L 400 306', MID)
    for x in range(64, 350, 34):
        a.shape(rrect_d(x - 5, 238, 10, 68, 2), MID)
    a.shape('M 170 306 L 180 240 L 220 240 L 230 306', MID, fill=None)
    for y in (258, 274, 290): a.line('M %g %g L %g %g' % (176 - (y - 240) * 0.1, y, 224 + (y - 240) * 0.1, y), THIN)
    wall = 'M 36 158 L 364 158 L 344 240 L 56 240 Z'
    a.shape(wall, OUT)
    a.clip(wall)
    for y in (182, 214):
        a.line('M 20 %g L 380 %g' % (y, y), THIN)
    for k in range(18):
        x = 40 + k * 20
        a.shape('M %g 182 L %g 198 L %g 214 L %g 198 Z' % (x, x + 10, x, x - 10), THIN * 0.8)
    a.unclip(); a.shape(wall, OUT, fill=None)
    for x in (100, 170, 230, 300): a.shape(rrect_d(x - 14, 218, 28, 18, 2), THIN)
    tips = [(12, 20), (126, 42), (274, 42), (388, 20)]
    vals = [(70, 120), (200, 114), (330, 120)]
    d = 'M %g %g' % tips[0]
    for k in range(3):
        (tx, ty), (vx, vy), (nx, ny) = tips[k], vals[k], tips[k + 1]
        d += ' C %g %g, %g %g, %g %g C %g %g, %g %g, %g %g' % (tx + 14, ty + 50, vx - 30, vy, vx, vy, vx + 30, vy, nx - 14, ny + 50, nx, ny)
    d += ' L 366 162 L 34 162 Z'
    a.shape(d, OUT)
    a.clip(d)
    for x in range(10, 400, 14): a.line('M %g 30 L %g 170' % (x, x), THIN * 0.6)
    a.unclip(); a.shape(d, OUT, fill=None)
    for (tx, ty) in tips: a.line('M %g %g L %g %g' % (tx, ty, tx + (6 if tx < 200 else -6), ty - 14), MID)

def honai(a):
    a.line('M 0 300 C 120 294, 280 304, 400 296', MID)
    wall = 'M 86 196 L 314 196 L 314 288 C 250 304, 150 304, 86 288 Z'
    a.shape(wall, OUT)
    a.clip(wall)
    for x in range(96, 314, 18): a.line('M %g 196 L %g 304' % (x, x), THIN * 0.8)
    a.unclip(); a.shape(wall, OUT, fill=None)
    a.shape('M 178 300 L 178 236 C 178 222, 222 222, 222 236 L 222 300 Z', MID)
    roof = 'M 46 214 C 40 70, 360 70, 354 214 C 260 236, 140 236, 46 214 Z'
    a.shape(roof, OUT)
    a.clip(roof)
    for k in range(-8, 9):
        a.line('M 200 70 C %g 120, %g 180, %g 240' % (200 + k * 10, 200 + k * 18, 200 + k * 24), THIN * 0.7)
    for y in (130, 175): a.line('M 40 %g C 130 %g, 270 %g, 360 %g' % (y, y + 12, y + 12, y), THIN)
    a.unclip(); a.shape(roof, OUT, fill=None)
    a.shape('M 186 86 L 200 56 L 214 86 Z', MID)
    for x in (30, 360): grass(a, x, 300)

def tongkonan(a):
    a.line('M 0 306 L 400 306', MID)
    for x in range(110, 300, 30): a.shape(rrect_d(x - 6, 232, 12, 74, 2), MID)
    a.shape(rrect_d(54, 170, 10, 136, 2), MID)
    body = 'M 96 160 L 304 160 L 304 236 L 96 236 Z'
    a.shape(body, OUT)
    a.clip(body)
    for y in (184, 210): a.line('M 90 %g L 310 %g' % (y, y), THIN)
    for k in range(11):
        x = 106 + k * 20
        a.circle(x, 172, 6, THIN * 0.8)
        a.shape('M %g 210 L %g 186 L %g 210 Z' % (x - 9, x, x + 9), THIN * 0.8)
        a.circle(x, 223, 5, THIN * 0.8)
    a.unclip(); a.shape(body, OUT, fill=None)
    roof = 'M 4 30 C 70 140, 330 140, 396 30 L 376 74 C 300 196, 100 196, 24 74 Z'
    a.shape(roof, OUT)
    a.clip(roof)
    for x in range(0, 400, 14): a.line('M %g 30 L %g 190' % (x, x), THIN * 0.6)
    a.unclip(); a.shape(roof, OUT, fill=None)
    a.line('M 24 74 C 100 146, 300 146, 376 74', MID)
    for k, y in enumerate((196, 220, 244)):
        a.shape('M 59 %g C 40 %g, 30 %g, 26 %g C 34 %g, 46 %g, 59 %g C 72 %g, 84 %g, 92 %g C 88 %g, 78 %g, 59 %g Z' % (
            y + 6, y + 4, y - 4, y - 14, y - 4, y - 2, y, y - 2, y - 4, y - 14, y - 4, y + 4, y + 6), THIN)

# ================================================================ alat musik (kotak 300 x 340)
def angklung(a):
    a.shape(rrect_d(18, 296, 264, 24, 10), OUT)
    for x in (30, 270): a.shape(rrect_d(x - 9, 40, 18, 266, 8), OUT)
    a.shape(rrect_d(12, 42, 276, 16, 8), MID)
    a.shape(rrect_d(12, 186, 276, 14, 7), MID)
    for (x0, w, top, mid) in ((62, 92, 70, 170), (170, 72, 118, 200)):
        a.shape(rrect_d(x0 + w * 0.5, top, w * 0.5, mid - top + 20, w * 0.25), OUT)
        a.shape(rrect_d(x0, mid, w, 296 - mid, 10), OUT)
        a.line('M %g %g L %g %g' % (x0, mid + 30, x0 + w, mid + 30), MID)
        a.line('M %g %g L %g %g' % (x0 + w * 0.5, top + 30, x0 + w, top + 30), THIN)

def kendang(a):
    for (x0, x1) in ((80, 70), (220, 230)):
        a.line('M %g 250 L %g 320' % (x0, x1), MID)
    a.line('M 60 320 L 240 320', MID)
    body = 'M 50 120 C 120 84, 200 92, 262 130 L 262 214 C 200 252, 120 260, 50 226 Z'
    a.shape(body, OUT)
    a.clip(body)
    pts = []
    for k in range(8):
        y = 108 + k * 18
        pts.append((56, y) if k % 2 == 0 else (258, y + 8))
    a.line('M ' + ' L '.join('%g %g' % p for p in pts), THIN)
    pts2 = [(258, 116 + k * 18) if k % 2 == 0 else (56, 108 + k * 18) for k in range(8)]
    a.line('M ' + ' L '.join('%g %g' % p for p in pts2), THIN)
    a.unclip(); a.shape(body, OUT, fill=None)
    a.ellipse(262, 172, 20, 44, OUT); a.ellipse(262, 172, 12, 32, THIN)
    a.ellipse(50, 173, 26, 56, OUT); a.ellipse(50, 173, 16, 42, THIN)

def sasando(a):
    leafd = 'M 150 46 C 40 70, 10 220, 54 318 L 246 318 C 290 220, 260 70, 150 46 Z'
    a.shape(leafd, OUT)
    a.clip(leafd)
    for k in range(-6, 7):
        a.line('M 150 52 C %g 140, %g 240, %g 330' % (150 + k * 8, 150 + k * 18, 150 + k * 24), THIN * 0.7)
    a.unclip(); a.shape(leafd, OUT, fill=None)
    a.line('M 54 318 C 120 330, 180 330, 246 318', MID)
    tube = rrect_d(126, 30, 48, 300, 18)
    a.shape(tube, OUT)
    for x in range(134, 170, 7): a.line('M %g 52 L %g 308' % (x, x), THIN * 0.6)
    for y in (90, 150, 210, 260):
        a.line('M 128 %g L 172 %g' % (y, y), THIN)
    a.shape(rrect_d(118, 20, 64, 22, 8), MID); a.shape(rrect_d(118, 306, 64, 22, 8), MID)
    for x in (130, 150, 170): a.circle(x, 31, 4, THIN)

def tifa(a):
    a.shape('M 172 136 C 246 140, 250 260, 172 262 L 172 244 C 222 240, 222 160, 172 156 Z', MID)
    body = 'M 98 56 C 108 140, 128 166, 128 196 C 128 236, 108 278, 102 330 L 198 330 C 192 278, 172 236, 172 196 C 172 166, 192 140, 202 56 Z'
    a.shape(body, OUT)
    a.clip(body)
    for y in (90, 290): a.line('M 80 %g L 220 %g' % (y, y), MID)
    for k in range(6):
        x = 104 + k * 16
        a.shape('M %g 290 L %g 330 L %g 290 Z' % (x, x + 8, x + 16), THIN * 0.8)
        a.line('M %g 62 L %g 90' % (x + 4, x + 10), THIN * 0.7)
    a.line('M 120 230 C 140 216, 160 216, 180 230 M 116 254 C 140 240, 160 240, 184 254', THIN)
    a.unclip(); a.shape(body, OUT, fill=None)
    a.ellipse(150, 56, 54, 16, OUT); a.ellipse(150, 56, 40, 10, THIN)

# ================================================================ makanan khas (kotak 400 x 300)
def tumpeng(a):
    a.ellipse(200, 252, 194, 44, OUT)
    a.ellipse(200, 248, 168, 32, THIN, fill=None)
    for k in range(16):
        t = math.pi * (0.05 + 0.9 * k / 15)
        a.line('M %g %g L %g %g' % (200 + 168 * math.cos(t + math.pi), 248 + 32 * math.sin(t + math.pi) * -1, 200 + 194 * math.cos(t + math.pi), 252 + 44 * math.sin(t + math.pi) * -1), THIN * 0.6)
    cone = 'M 200 34 C 214 34, 286 196, 288 226 C 248 244, 152 244, 112 226 C 114 196, 186 34, 200 34 Z'
    a.shape(cone, OUT)
    for (x, y) in ((190, 90), (212, 120), (180, 150), (226, 170), (196, 196), (160, 206), (244, 210)):
        a.shape(rot_ellipse(x, y, 4, 2.4, (x * 7) % 180, 8), THIN * 0.7)
    a.shape('M 200 34 L 190 18 L 200 6 L 210 18 Z', MID)
    for (cx, cy) in ((70, 236), (330, 236)):
        a.ellipse(cx, cy, 30, 20, MID); a.ellipse(cx, cy - 2, 12, 9, THIN)
    a.shape('M 100 262 C 92 240, 120 228, 136 244 L 160 262 C 166 268, 160 276, 152 272 L 130 262 C 120 274, 104 274, 100 262 Z', MID)
    for x in (240, 270):
        a.shape(rrect_d(x, 246, 26, 20, 3), MID)
        a.line('M %g 252 L %g 252 M %g 260 L %g 260' % (x + 4, x + 22, x + 4, x + 22), THIN * 0.7)
    a.circle(310, 270, 12, MID); a.circle(310, 270, 5, THIN)

def sate(a):
    a.ellipse(200, 236, 190, 58, OUT); a.ellipse(200, 232, 164, 44, THIN, fill=None)
    a.shape('M 278 214 C 278 250, 368 250, 368 214 Z', MID); a.ellipse(323, 214, 45, 12, MID)
    a.line('M 290 214 C 310 220, 336 220, 356 214', THIN)
    for (x, y) in ((70, 238), (104, 254)):
        a.shape(rrect_d(x, y - 16, 30, 32, 6), MID); a.ellipse(x + 30, y, 7, 16, THIN)
    for k in range(4):
        x0, y0 = 54 + k * 12, 176 + k * 20
        a.line('M %g %g L %g %g' % (x0, y0, x0 + 210, y0 + 36), MID)
        for jj in range(4):
            cx, cy = x0 + 46 + jj * 34, y0 + 8 + jj * 5.8
            a.shape(rot_ellipse(cx, cy, 16, 12, 16, 10), MID)
            a.dot(cx - 3, cy - 2, 1.8)

def rendang(a):
    leafd = 'M 20 240 C 60 180, 340 180, 386 236 C 330 280, 70 286, 20 240 Z'
    a.shape(leafd, OUT); a.line('M 30 238 C 140 226, 260 226, 376 236', THIN)
    bowl = 'M 80 150 L 320 150 C 316 230, 270 262, 200 262 C 130 262, 84 230, 80 150 Z'
    pieces = [(130, 142, 30, 22, 10), (180, 128, 34, 24, -8), (236, 134, 32, 22, 14), (276, 148, 28, 20, -6),
              (106, 156, 26, 18, 0), (160, 156, 30, 20, 6), (214, 158, 30, 20, -10), (156, 108, 26, 18, 12), (210, 104, 26, 18, -4)]
    for (x, y, rx, ry, r) in pieces:
        a.shape(rot_ellipse(x, y, rx, ry, r, 9), MID)
        a.dot(x - 6, y - 3, 2.2); a.dot(x + 7, y + 4, 2.2)
    a.shape(bowl, OUT)
    a.ellipse(200, 150, 120, 14, MID)
    a.line('M 110 190 C 160 206, 240 206, 290 190', THIN)
    leaf(a, 260, 96, 306, 70, 0.3, MID)

def pempek(a):
    a.ellipse(170, 238, 162, 52, OUT); a.ellipse(170, 234, 138, 38, THIN, fill=None)
    a.shape('M 60 210 C 60 160, 200 150, 220 196 C 230 222, 190 240, 140 240 C 90 240, 60 232, 60 210 Z', OUT)
    a.shape('M 96 196 C 110 178, 160 176, 176 196 C 160 212, 112 212, 96 196 Z', MID)
    a.ellipse(136, 196, 16, 10, THIN)
    for (x, y) in ((236, 214), (272, 228)):
        a.shape(rrect_d(x - 22, y - 26, 44, 34, 8), MID); a.ellipse(x, y - 26, 22, 8, MID)
    a.circle(240, 256, 16, MID); a.circle(206, 262, 14, MID)
    a.shape('M 300 186 C 300 226, 384 226, 384 186 Z', MID); a.ellipse(342, 186, 42, 11, MID)
    for (x, y) in ((328, 190), (346, 194), (360, 188)): a.shape(rrect_d(x - 4, y - 4, 8, 8, 2), THIN * 0.7)

# ================================================================ bendera
def bendera(a):
    a.line('M 0 430 C 150 424, 350 434, 500 426', MID)
    a.shape(rrect_d(234, 420, 32, 14, 4), MID)
    a.line('M 250 420 L 250 30', OUT * 1.4)
    a.circle(250, 26, 9, MID)
    flag = 'M 254 40 C 300 30, 340 52, 390 40 C 420 34, 440 40, 456 46 L 456 166 C 430 156, 410 158, 390 162 C 340 174, 300 152, 254 162 Z'
    a.shape(flag, OUT)
    a.line('M 254 101 C 300 92, 340 114, 390 102 C 420 96, 440 100, 456 106', MID)
    kid(T(a, 30, 90, 0.95), hair='pendek', top='kemeja', bottom='celana', arms=('hormat', 'bawah'))
    kid(T(a, 300, 196, 0.68, flip=True), hair='kuncir', top='kemeja', bottom='rok', sleeve='pendek', arms=('hormat', 'bawah'))
    for x in (20, 470, 240): grass(a, x, 436)

RUMAH = {'joglo': Obj(400, 320, joglo), 'rumah gadang': Obj(400, 320, gadang), 'honai': Obj(400, 320, honai), 'tongkonan': Obj(400, 320, tongkonan)}
MUSIK = {'angklung': Obj(300, 340, angklung), 'kendang': Obj(300, 340, kendang), 'sasando': Obj(300, 340, sasando), 'tifa': Obj(300, 340, tifa)}
MAKAN = {'tumpeng': Obj(400, 300, tumpeng), 'sate': Obj(400, 300, sate), 'rendang': Obj(400, 300, rendang), 'pempek': Obj(400, 300, pempek)}
BAJU = {'jawa laki-laki': Obj(200, 340, lambda a: kid(T(a), **jawa_l())), 'jawa perempuan': Obj(200, 340, lambda a: kid(T(a), **jawa_p())),
        'bali laki-laki': Obj(200, 340, lambda a: kid(T(a), **bali_l())), 'bali perempuan': Obj(200, 340, lambda a: kid(T(a), **bali_p())),
        'minang laki-laki': Obj(200, 340, lambda a: kid(T(a), **minang_l())), 'minang perempuan': Obj(200, 340, lambda a: kid(T(a), **minang_p()))}
BENDERA = Obj(500, 440, bendera)
