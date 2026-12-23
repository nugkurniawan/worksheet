# -*- coding: utf-8 -*-
# Benda, buah, dan makanan bergaris tebal untuk seri mewarnai (deswara.id/worksheet). Satuan: kotak AW x AH, y ke bawah.
# Semua digambar sendiri dengan path, tanpa gambar dari pihak lain.
import math
from garis import *
from kit import *

def bola(a):
    a.ellipse(150, 282, 90, 12, THIN)
    b = ellipse_d(150, 160, 112, 112)
    a.shape(b, OUT)
    a.clip(b)
    a.line('M 150 48 C 96 90, 96 230, 150 272', MID)
    a.line('M 150 48 C 204 90, 204 230, 150 272', MID)
    a.line('M 150 48 C 60 70, 34 150, 52 214', MID)
    a.line('M 150 48 C 240 70, 266 150, 248 214', MID)
    a.unclip()
    a.shape(b, OUT, fill=None)
    a.circle(150, 50, 16, MID)
    a.line('M 78 104 C 86 88, 98 78, 110 72', THIN)

def es_krim(a):
    cone = 'M 92 150 L 208 150 L 156 290 C 153 296, 147 296, 144 290 Z'
    a.shape(cone, OUT)
    a.clip(cone)
    for k in range(-6, 8):
        a.line('M %g 140 L %g 300' % (60 + k * 26, 120 + k * 26), THIN)
        a.line('M %g 140 L %g 300' % (240 - k * 26, 180 - k * 26), THIN)
    a.unclip()
    a.shape(cone, OUT, fill=None)
    a.shape('M 84 150 C 70 110, 100 80, 128 92 C 140 60, 196 60, 202 98 C 232 96, 240 132, 216 150 C 214 166, 196 170, 190 160 '
            'C 186 176, 168 178, 164 162 C 150 168, 120 168, 112 158 C 100 166, 84 164, 84 150 Z', OUT)
    a.line('M 106 120 C 112 108, 122 102, 132 102', THIN)
    a.shape('M 112 96 C 104 60, 132 34, 160 40 C 190 34, 206 64, 196 94 C 180 104, 128 106, 112 96 Z', OUT)
    a.line('M 134 62 C 140 54, 150 52, 158 54', THIN)
    a.line('M 158 30 C 160 20, 166 12, 176 8', MID)
    a.circle(156, 34, 14, OUT)
    a.eye(136, 128, 7, 9); a.eye(166, 128, 7, 9); smile(a, 151, 140, 8)

def layang(a):
    a.line('M 150 236 C 120 262, 182 268, 150 296', MID)
    for (x, y) in ((134, 252), (168, 280)):
        a.shape('M %g %g L %g %g L %g %g Z M %g %g L %g %g L %g %g Z' % (x, y, x - 18, y - 10, x - 18, y + 10, x, y, x + 18, y - 10, x + 18, y + 10), THIN)
    a.line('M 250 120 C 270 180, 240 240, 280 296', THIN)
    kite = 'M 150 22 L 250 120 L 150 236 L 50 120 Z'
    a.shape(kite, OUT)
    a.line('M 150 22 L 150 236', MID); a.line('M 50 120 L 250 120', MID)
    a.eye(122, 100, 7, 9); a.eye(178, 100, 7, 9); smile(a, 150, 140, 10)

def mobil(a):
    a.shape('M 70 120 C 80 72, 110 60, 150 60 C 190 60, 214 72, 226 120 Z', OUT)
    a.shape('M 92 116 C 98 86, 112 78, 140 78 L 140 116 Z', MID)
    a.shape('M 160 78 C 186 78, 200 86, 206 116 L 160 116 Z', MID)
    body = 'M 30 190 C 28 150, 40 120, 80 118 L 236 118 C 266 120, 276 146, 276 190 C 276 206, 268 212, 256 212 L 46 212 C 34 212, 30 206, 30 190 Z'
    a.shape(body, OUT)
    a.line('M 150 120 L 150 200', MID)
    a.line('M 120 150 L 134 150', MID); a.line('M 166 150 L 180 150', MID)
    a.shape(rrect_d(250, 138, 22, 22, 8), MID)
    a.shape(rrect_d(28, 146, 18, 18, 6), MID)
    for x in (88, 214):
        a.circle(x, 212, 38, OUT); a.circle(x, 212, 16, MID)
    a.line('M 20 250 L 280 250', MID)

def nanas(a):
    for (x0, y0, x1, y1) in ((150, 100, 150, 14), (150, 100, 110, 30), (150, 100, 190, 30), (150, 100, 84, 58), (150, 100, 216, 58)):
        leaf(a, x0, y0, x1, y1, 0.22, MID, vein=False)
    body = ellipse_d(150, 190, 82, 100)
    a.shape(body, OUT)
    a.clip(body)
    for k in range(-6, 7):
        a.line('M %g 80 L %g 300' % (150 + k * 32 - 110, 150 + k * 32 + 110), THIN)
        a.line('M %g 80 L %g 300' % (150 + k * 32 + 110, 150 + k * 32 - 110), THIN)
    a.unclip()
    a.shape(body, OUT, fill=None)

def onde_onde(a):
    a.ellipse(150, 248, 136, 34, OUT)
    a.ellipse(150, 244, 108, 22, THIN, fill=None)
    for (cx, cy, r) in ((96, 196, 52), (204, 196, 52), (150, 132, 54)):
        b = ellipse_d(cx, cy, r, r)
        a.shape(b, OUT)
        for k in range(14):
            t = k * 2.4; rr = r * (0.25 + 0.6 * ((k * 37) % 10) / 10)
            x = cx + rr * math.cos(t); y = cy + rr * math.sin(t)
            a.shape(rot_ellipse(x, y, 5.5, 2.8, (k * 47) % 180, 8), THIN * 0.7)
    a.line('M 128 98 C 134 90, 142 86, 152 86', THIN)

def payung(a):
    a.line('M 150 60 L 150 248', MID * 1.6)
    a.shape('M 150 248 C 150 280, 104 284, 104 256 C 104 248, 116 248, 116 256 C 116 268, 138 268, 138 248 Z', MID)
    top = ('M 24 150 C 30 80, 90 40, 150 40 C 210 40, 270 80, 276 150 C 256 136, 232 136, 213 150 '
           'C 194 136, 170 136, 150 150 C 130 136, 106 136, 87 150 C 68 136, 44 136, 24 150 Z')
    a.shape(top, OUT)
    a.line('M 150 42 C 126 70, 112 110, 113 145', MID); a.line('M 150 42 C 174 70, 188 110, 187 145', MID)
    a.line('M 150 40 L 150 24', MID * 1.4)
    a.circle(150, 22, 6, MID)

def quran(a):
    # rehal (tempat membaca) dan kitab terbuka tanpa tulisan
    a.line('M 70 270 L 230 160', OUT); a.line('M 230 270 L 70 160', OUT)
    a.line('M 56 272 L 92 272', OUT); a.line('M 208 272 L 244 272', OUT)
    a.shape('M 150 214 L 26 150 L 64 92 L 150 140 L 236 92 L 274 150 Z', OUT)
    a.shape('M 150 138 C 120 112, 82 104, 48 112 L 40 166 C 76 158, 116 166, 150 194 Z', MID)
    a.shape('M 150 138 C 180 112, 218 104, 252 112 L 260 166 C 224 158, 184 166, 150 194 Z', MID)
    for k in range(3):
        a.line('M %g %g C %g %g, %g %g, %g %g' % (66, 130 + k * 14, 90, 126 + k * 14, 116, 132 + k * 14, 136, 146 + k * 14), THIN * 0.8)
        a.line(mirror('M %g %g C %g %g, %g %g, %g %g' % (66, 130 + k * 14, 90, 126 + k * 14, 116, 132 + k * 14, 136, 146 + k * 14), 150), THIN * 0.8)
    a.shape(star_d(150, 54, 22), MID)

def roti(a):
    a.shape('M 40 140 C 30 96, 70 70, 110 78 C 130 56, 182 56, 196 80 C 236 72, 270 100, 260 142 L 252 236 C 250 252, 240 260, 226 260 '
            'L 74 260 C 60 260, 50 252, 48 236 Z', OUT)
    for x in (98, 150, 202):
        a.line('M %g 92 C %g 104, %g 118, %g 128' % (x - 12, x - 4, x + 4, x + 12), MID)
    a.line('M 46 150 C 110 166, 190 166, 256 150', THIN)
    a.eye(122, 196, 8, 10); a.eye(178, 196, 8, 10); smile(a, 150, 214, 10); cheeks(a, 150, 214, 46, 9, 5)

def topi(a):
    a.ellipse(150, 196, 140, 52, OUT)
    a.ellipse(150, 190, 100, 30, THIN, fill=None)
    crown = 'M 82 186 C 78 120, 104 80, 150 80 C 196 80, 222 120, 218 186 C 190 200, 110 200, 82 186 Z'
    a.shape(crown, OUT)
    a.shape('M 84 162 C 110 176, 190 176, 216 162 L 218 186 C 190 200, 110 200, 82 186 Z', MID)
    petal_flower(a, 188, 166, 30, 5, MID, 0.38)
    leaf(a, 168, 170, 132, 156, 0.3, MID)

def vas(a):
    for (x0, y0, x1, y1) in ((150, 160, 150, 70), (150, 160, 92, 96), (150, 160, 208, 96)):
        a.line('M %g %g Q %g %g %g %g' % (x0, y0, (x0 + x1) / 2 + (x1 - x0) * 0.1, (y0 + y1) / 2, x1, y1), MID)
    leaf(a, 140, 134, 108, 124, 0.32, MID); leaf(a, 160, 128, 194, 118, 0.32, MID)
    petal_flower(a, 150, 62, 38, 6, MID)
    petal_flower(a, 88, 92, 30, 5, MID)
    petal_flower(a, 212, 92, 30, 5, MID)
    v = 'M 112 150 L 188 150 C 188 170, 178 176, 182 190 C 226 210, 230 280, 184 290 L 116 290 C 70 280, 74 210, 118 190 C 122 176, 112 170, 112 150 Z'
    a.shape(v, OUT)
    a.line('M 100 232 C 130 244, 170 244, 200 232', MID)
    a.line('M 98 252 C 130 264, 170 264, 202 252', MID)

def wortel(a):
    leaf(a, 168, 92, 140, 20, 0.22, MID, vein=False); leaf(a, 172, 92, 196, 18, 0.22, MID, vein=False)
    leaf(a, 176, 98, 236, 46, 0.22, MID, vein=False)
    body = 'M 130 96 C 160 76, 214 84, 208 128 C 200 168, 130 250, 82 288 C 74 294, 66 288, 70 278 C 96 220, 104 120, 130 96 Z'
    a.shape(body, OUT)
    for (x, y) in ((140, 130), (176, 150), (124, 184), (152, 206), (110, 238)):
        a.line('M %g %g L %g %g' % (x - 14, y + 4, x + 6, y - 2), THIN)
    a.eye(150, 112, 6, 8); a.eye(176, 114, 6, 8)

def xilofon(a):
    xs = [40 + k * 38 for k in range(6)]; hs = [180 - k * 18 for k in range(6)]; cy = 140
    tops = [(x + 15, cy - h / 2 + 18) for x, h in zip(xs, hs)]; bots = [(x + 15, cy + h / 2 - 18) for x, h in zip(xs, hs)]
    for pts in (tops, bots):
        (x0, y0), (x1, y1) = pts[0], pts[-1]
        a.shape(rrect_d(0, 0, 1, 1, 0.3), 0.1, stroke=False)
        a.line('M %g %g L %g %g' % (x0 - 26, y0 - (y1 - y0) / (x1 - x0) * 26, x1 + 26, y1 + (y1 - y0) / (x1 - x0) * 26), OUT * 1.8)
        a.line('M %g %g L %g %g' % (x0 - 26, y0 - (y1 - y0) / (x1 - x0) * 26, x1 + 26, y1 + (y1 - y0) / (x1 - x0) * 26), 0.1)
    for x, h in zip(xs, hs):
        a.shape(rrect_d(x, cy - h / 2, 30, h, 9), OUT)
        a.dot(x + 15, cy - h / 2 + 18, 4.5); a.dot(x + 15, cy + h / 2 - 18, 4.5)
    for (x0, y0, x1, y1) in ((70, 292, 140, 254), (176, 296, 236, 250)):
        a.line('M %g %g L %g %g' % (x0, y0, x1, y1), MID * 1.4)
        a.circle(x1, y1, 15, OUT)

def yoyo(a):
    a.line('M 150 20 C 150 80, 150 120, 150 150', MID)
    a.circle(150, 20, 12, MID)
    a.circle(150, 196, 90, OUT)
    a.circle(150, 196, 60, MID)
    a.circle(150, 196, 18, MID)
    for k in range(8):
        t = k * math.pi / 4
        a.line('M %g %g L %g %g' % (150 + 26 * math.cos(t), 196 + 26 * math.sin(t), 150 + 52 * math.cos(t), 196 + 52 * math.sin(t)), THIN)
    a.line('M 84 156 C 92 140, 104 128, 118 122', THIN)

BENDA = {
    'bola': Obj(300, 300, bola), 'es krim': Obj(300, 300, es_krim), 'layang-layang': Obj(300, 300, layang),
    'mobil': Obj(300, 260, mobil), 'nanas': Obj(300, 300, nanas), 'onde-onde': Obj(300, 290, onde_onde),
    'payung': Obj(300, 290, payung), 'Quran': Obj(300, 285, quran), 'roti': Obj(300, 280, roti),
    'topi': Obj(300, 260, topi), 'vas bunga': Obj(300, 300, vas), 'wortel': Obj(300, 300, wortel),
    'xilofon': Obj(300, 300, xilofon), 'yoyo': Obj(300, 300, yoyo),
}
