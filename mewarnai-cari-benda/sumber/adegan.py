# -*- coding: utf-8 -*-
# Adegan ramai untuk seri Cari dan Warnai (deswara.id/worksheet): taman, kamar, dapur, kebun, pantai, laut, hutan, kelas,
# langit malam, pasar. Benda tersembunyi diambil dari ikon.py. Satuan: kotak 500 x 480, y ke bawah. Semua digambar sendiri.
import math
from reportlab.lib.colors import white
from garis import *
from kit import *
from ikon import IKON
import orang
from hewan import HEWAN

AW, AH = 500, 480

class Hider:
    """menggambar benda tersembunyi (boleh diputar) dan mencatat letaknya untuk kunci"""
    def __init__(self, a):
        self.a = a; self.found = []
    def __call__(self, name, cx, cy, size, rot=0):
        a = self.a; c = a.c
        x, y = a.pt(cx, cy); s = size * a.s
        c.saveState(); c.translate(x, y); c.rotate(-rot)
        IKON[name].draw(Art(c, -s / 2, -s / 2, s / 100, 100))
        c.restoreState()
        self.found.append((name, cx, cy, size))

def person(a, ox, oy, k, **kw):
    orang.kid(orang.T(a, ox, oy, k), **kw)

def obj(a, o, cx, cy, size):
    s = size / max(o.AW, o.AH)
    o.draw(Art(a.c, a.x + (cx - o.AW * s / 2) * a.s, a.y + (a.h - cy - o.AH * s / 2) * a.s, a.s * s, o.AH))

# ---------------------------------------------------------------- unsur adegan
def frame_d(): return 'M 0 0 L 500 0 L 500 480 L 0 480 Z'

def sun(a, x, y, r):
    for k in range(10):
        t = 2 * math.pi * k / 10
        a.line('M %g %g L %g %g' % (x + (r + 8) * math.cos(t), y + (r + 8) * math.sin(t), x + (r + 22) * math.cos(t), y + (r + 22) * math.sin(t)), MID)
    a.circle(x, y, r, OUT)

def cloud(a, x, y, w, h):
    a.shape(cloud_d(x, y, w, h), MID)

def tree(a, x, g, s=1.0, fruit=None):
    a.shape('M %g %g L %g %g L %g %g L %g %g Z' % (x - 14 * s, g, x - 10 * s, g - 90 * s, x + 10 * s, g - 90 * s, x + 14 * s, g), OUT)
    a.line('M %g %g C %g %g, %g %g, %g %g' % (x, g - 60 * s, x + 10 * s, g - 70 * s, x + 18 * s, g - 74 * s, x + 26 * s, g - 86 * s), MID)
    cs = [ellipse_d(x + dx * s, g - dy * s, r * s, r * s) for dx, dy, r in
          ((-40, 120, 40), (0, 150, 46), (40, 120, 40), (-22, 100, 36), (24, 100, 36), (0, 118, 40))]
    union(a, cs, OUT)
    for dx, dy in ((-30, 130), (20, 150), (34, 108)):
        a.line('M %g %g C %g %g, %g %g, %g %g' % (x + dx * s, g - dy * s, x + (dx + 6) * s, g - (dy + 8) * s, x + (dx + 14) * s, g - (dy + 8) * s, x + (dx + 20) * s, g - dy * s), THIN)

def bush(a, x, y, w):
    n = max(3, int(w // 34)); cs = []
    for k in range(n):
        cx = x - w / 2 + w * (k + 0.5) / n
        cs.append(ellipse_d(cx, y - 22 - (8 if k % 2 else 0), w / n * 0.72, 28))
    cs.append(rrect_d(x - w / 2 + 6, y - 30, w - 12, 30, 8))
    union(a, cs, MID)

def flower(a, x, g, h=40, r=13):
    a.line('M %g %g L %g %g' % (x, g, x, g - h), THIN)
    leaf(a, x, g - h * 0.4, x + 16, g - h * 0.6, 0.35, THIN, vein=False)
    petal_flower(a, x, g - h, r, 5, THIN, 0.4)

def fence(a, x0, x1, y, h=60):
    a.shape('M %g %g L %g %g L %g %g L %g %g Z' % (x0, y - h * 0.7, x1, y - h * 0.7, x1, y - h * 0.55, x0, y - h * 0.55), MID)
    a.shape('M %g %g L %g %g L %g %g L %g %g Z' % (x0, y - h * 0.3, x1, y - h * 0.3, x1, y - h * 0.15, x0, y - h * 0.15), MID)
    x = x0 + 6
    while x < x1 - 16:
        a.shape('M %g %g L %g %g L %g %g L %g %g L %g %g Z' % (x, y, x, y - h, x + 9, y - h - 10, x + 18, y - h, x + 18, y), MID)
        x += 30

def house(a, x, g, w=170, h=120):
    a.shape('M %g %g L %g %g L %g %g Z' % (x - w / 2 - 20, g - h, x, g - h - 80, x + w / 2 + 20, g - h), OUT)
    a.shape(rrect_d(x - w / 2, g - h, w, h, 2), OUT)
    a.shape(rrect_d(x - 22, g - 70, 44, 70, 4), MID); a.dot(x + 12, g - 34, 3)
    for wx in (x - w / 2 + 16, x + w / 2 - 54):
        a.shape(rrect_d(wx, g - h + 20, 38, 34, 3), MID)
        a.line('M %g %g L %g %g M %g %g L %g %g' % (wx + 19, g - h + 20, wx + 19, g - h + 54, wx, g - h + 37, wx + 38, g - h + 37), THIN)

def ground(a, y, wave=True):
    a.line('M 0 %g C 120 %g, 260 %g, 500 %g' % (y, y - 10, y + 8, y - 4) if wave else 'M 0 %g L 500 %g' % (y, y), MID)

def window(a, x, y, w, h, night=False):
    a.shape(rrect_d(x, y, w, h, 4), OUT)
    a.line('M %g %g L %g %g M %g %g L %g %g' % (x + w / 2, y, x + w / 2, y + h, x, y + h / 2, x + w, y + h / 2), MID)
    a.shape('M %g %g L %g %g C %g %g, %g %g, %g %g L %g %g Z' % (x - 10, y - 8, x + w * 0.3, y - 8, x + w * 0.1, y + h * 0.4, x + w * 0.2, y + h * 0.8, x + w * 0.05, y + h + 8, x - 10, y + h + 8), MID)
    a.shape(mirror('M %g %g L %g %g C %g %g, %g %g, %g %g L %g %g Z' % (x - 10, y - 8, x + w * 0.3, y - 8, x + w * 0.1, y + h * 0.4, x + w * 0.2, y + h * 0.8, x + w * 0.05, y + h + 8, x - 10, y + h + 8), x + w / 2), MID)
    a.line('M %g %g L %g %g' % (x - 16, y - 10, x + w + 16, y - 10), MID)

def table(a, x, y, w, h=70):
    a.shape(rrect_d(x, y, w, 16, 4), OUT)
    for lx in (x + 14, x + w - 26):
        a.shape(rrect_d(lx, y + 16, 12, h, 3), MID)

def shelf(a, x, y, w, h, rows=3):
    a.shape(rrect_d(x, y, w, h, 4), OUT)
    for k in range(1, rows):
        a.line('M %g %g L %g %g' % (x, y + h * k / rows, x + w, y + h * k / rows), MID)

def books(a, x, y, n, h=40):
    for k in range(n):
        bw = 12 + (k % 3) * 3
        a.shape(rrect_d(x, y - h + (k % 2) * 6, bw, h - (k % 2) * 6, 2), THIN)
        x += bw + 1

def wave_line(a, y, x0=0, x1=500, amp=8, step=40, lw=THIN):
    d = 'M %g %g' % (x0, y); x = x0
    while x < x1:
        d += ' C %g %g, %g %g, %g %g' % (x + step * 0.25, y - amp, x + step * 0.75, y - amp, x + step, y) if (x // step) % 2 == 0 else \
             ' C %g %g, %g %g, %g %g' % (x + step * 0.25, y + amp, x + step * 0.75, y + amp, x + step, y)
        x += step
    a.line(d, lw)

def seaweed(a, x, g, h):
    a.shape('M %g %g C %g %g, %g %g, %g %g C %g %g, %g %g, %g %g Z' % (
        x - 8, g, x - 30, g - h * 0.4, x + 20, g - h * 0.6, x, g - h, x + 34, g - h * 0.6, x - 10, g - h * 0.4, x + 10, g), MID)

def rock(a, x, g, w, h):
    a.shape(blob_d([(x - w / 2, g), (x - w * 0.4, g - h * 0.7), (x - w * 0.1, g - h), (x + w * 0.3, g - h * 0.85), (x + w / 2, g)], 0.8), MID)

def awning_stall(a, x, g, w, h):
    a.shape(rrect_d(x, g - h * 0.45, w, h * 0.45, 4), OUT)
    a.line('M %g %g L %g %g M %g %g L %g %g' % (x + 8, g - h * 0.45, x + 8, g - h, x + w - 8, g - h * 0.45, x + w - 8, g - h), MID)
    n = 5; sw = (w + 20) / n
    top = g - h - 10
    for k in range(n):
        sx = x - 10 + k * sw
        a.shape('M %g %g L %g %g L %g %g C %g %g, %g %g, %g %g Z' % (sx, top, sx + sw, top, sx + sw, top + 40, sx + sw * 0.8, top + 54, sx + sw * 0.2, top + 54, sx, top + 40), MID)

def basket(a, x, y, w, h=34):
    a.shape('M %g %g L %g %g L %g %g L %g %g Z' % (x, y, x + w, y, x + w - 8, y + h, x + 8, y + h), MID)
    a.clip('M %g %g L %g %g L %g %g L %g %g Z' % (x, y, x + w, y, x + w - 8, y + h, x + 8, y + h))
    for k in range(1, 3): a.line('M %g %g L %g %g' % (x, y + h * k / 3, x + w, y + h * k / 3), THIN * 0.8)
    a.unclip()

def sprinkle(a, kind, pts):
    for (x, y) in pts:
        if kind == 'batu': a.shape(blob_d([(x - 14, y), (x - 10, y - 9), (x + 2, y - 12), (x + 13, y - 6), (x + 14, y)], 0.8), THIN)
        elif kind == 'rumput': grass(a, x, y, 0.8)
        elif kind == 'bunga': flower(a, x, y, 28, 10)
        elif kind == 'burung': a.line('M %g %g C %g %g, %g %g, %g %g C %g %g, %g %g, %g %g' % (x - 14, y, x - 10, y - 8, x - 4, y - 8, x, y, x + 4, y - 8, x + 10, y - 8, x + 14, y), THIN)
        elif kind == 'gelembung': a.circle(x, y, 6, THIN); a.circle(x + 8, y - 14, 4, THIN)
        elif kind == 'daun': leaf(a, x - 10, y + 6, x + 10, y - 6, 0.35, THIN, vein=False)

# ---------------------------------------------------------------- adegan
def taman(a):
    h = Hider(a)
    sun(a, 70, 64, 34); cloud(a, 300, 60, 120, 60); cloud(a, 440, 100, 90, 46)
    ground(a, 360)
    tree(a, 400, 370, 1.15); tree(a, 92, 372, 0.95)
    # perosotan
    a.line('M 210 362 L 210 210 M 250 362 L 250 210', MID)
    for y in (240, 270, 300, 330): a.line('M 210 %g L 250 %g' % (y, y), THIN)
    a.shape('M 250 210 L 268 210 C 300 250, 330 330, 352 352 L 340 362 C 312 336, 286 262, 250 226 Z', MID)
    a.shape(rrect_d(204, 198, 52, 14, 4), MID)
    bush(a, 150, 396, 110); flower(a, 40, 420); flower(a, 300, 430); flower(a, 460, 424)
    for k, x in enumerate((240, 340, 420)): grass(a, x, 456)
    person(a, 268, 318, 0.42, hair='kuncir', bottom='rok', sleeve='pendek', arms=('samping', 'bawah'), mouth='tawa')
    sprinkle(a, 'bunga', ((200, 450), (340, 410), (470, 470))); sprinkle(a, 'batu', ((70, 470), (380, 470), (190, 380)))
    sprinkle(a, 'burung', ((170, 120), (210, 100), (380, 170))); sprinkle(a, 'rumput', ((20, 380), (440, 372)))
    h('bola', 120, 440, 40, 10); h('apel', 410, 236, 32, -8); h('kupu-kupu', 300, 140, 36, 14)
    h('bintang', 76, 248, 30, 0); h('kunci', 230, 410, 34, 30)
    return h.found

def kamar(a):
    h = Hider(a)
    a.line('M 0 330 L 500 330', MID)
    window(a, 60, 60, 130, 110)
    shelf(a, 330, 50, 140, 150, 3)
    books(a, 340, 100, 5); books(a, 400, 150, 4, 36)
    # tempat tidur
    a.shape(rrect_d(40, 240, 26, 130, 6), OUT)
    a.shape(rrect_d(40, 300, 290, 54, 8), OUT)
    a.shape(rrect_d(66, 270, 70, 38, 14), MID)
    a.shape('M 130 296 C 170 280, 290 280, 330 296 L 330 344 L 130 344 Z', MID)
    a.line('M 160 300 C 200 312, 260 312, 300 300', THIN)
    a.shape(rrect_d(310, 270, 22, 110, 6), OUT)
    obj(a, HEWAN['kelinci'], 110, 256, 70)
    a.shape(rrect_d(220, 190, 70, 56, 4), MID); a.shape(heart_d(255, 218, 14), THIN)
    a.line('M 226 190 L 255 176 L 284 190', THIN); a.dot(255, 176, 3)
    # karpet dan lampu
    a.ellipse(300, 430, 150, 36, MID); a.ellipse(300, 430, 118, 24, THIN, fill=None)
    a.line('M 440 330 L 440 230', MID); a.shape('M 410 236 L 470 236 L 456 196 L 424 196 Z', MID)
    a.shape(rrect_d(420, 320, 40, 14, 4), MID)
    h('kaus kaki', 220, 440, 40, -20); h('buku', 210, 320, 34, 8); h('bola', 400, 400, 38, 0)
    h('pensil', 400, 120, 34, 90); h('bulan', 160, 90, 30, 0)
    return h.found

def dapur(a):
    h = Hider(a)
    a.line('M 0 320 L 500 320', MID)
    window(a, 190, 50, 120, 96)
    # lemari atas dan kompor
    a.shape(rrect_d(20, 40, 130, 110, 4), OUT); a.line('M 85 40 L 85 150', MID); a.dot(76, 100, 3); a.dot(94, 100, 3)
    a.shape(rrect_d(20, 220, 170, 110, 4), OUT); a.line('M 20 250 L 190 250', MID)
    for x in (60, 150): a.circle(x, 290, 16, MID)
    a.shape('M 50 220 L 50 196 C 50 180, 110 180, 110 196 L 110 220 Z', MID); a.line('M 40 198 L 50 198 M 110 198 L 120 198', MID)
    # kulkas
    a.shape(rrect_d(380, 60, 100, 270, 10), OUT); a.line('M 380 150 L 480 150', MID)
    a.line('M 394 100 L 394 130 M 394 170 L 394 220', MID)
    # meja dengan mangkuk
    person(a, 112, 282, 0.46, hair='hijab', bottom='gamis', arms=('depan', 'bawah'))
    table(a, 210, 330, 150, 90)
    a.shape('M 240 330 C 240 300, 320 300, 320 330 Z', MID)
    a.line('M 250 316 C 270 324, 290 324, 310 316', THIN)
    for x in (160, 186): a.shape('M %g 300 L %g 260 L %g 260 L %g 300 Z' % (x, x - 4, x + 18, x + 14), THIN)
    a.shape(rrect_d(300, 220, 60, 50, 6), MID); a.line('M 300 236 L 360 236', THIN)
    h('sendok', 120, 90, 34, 40); h('apel', 280, 300, 30, 0); h('telur', 430, 120, 26, 0)
    h('cangkir', 80, 380, 38, 0); h('pisang', 430, 260, 34, -20)
    return h.found

def kebun(a):
    h = Hider(a)
    sun(a, 430, 60, 30); cloud(a, 140, 60, 110, 52)
    fence(a, 0, 500, 180, 60)
    a.line('M 0 180 L 500 180', MID)
    for row, y in enumerate((250, 340, 430)):
        a.line('M 10 %g C 160 %g, 340 %g, 490 %g' % (y, y - 6, y + 6, y), THIN)
        for k in range(5):
            x = 50 + k * 100 + (row % 2) * 30
            if row == 1:
                cs = [ellipse_d(x + dx, y - 22 + dy, r, r) for dx, dy, r in ((-18, 0, 20), (18, 0, 20), (0, -14, 22))]
                union(a, cs, MID); a.line('M %g %g C %g %g, %g %g, %g %g' % (x - 10, y - 30, x - 4, y - 20, x + 4, y - 20, x + 10, y - 30), THIN)
            else:
                for dx in (-12, 0, 12): leaf(a, x, y - 4, x + dx * 1.8, y - 46, 0.22, MID, vein=False)
                a.shape('M %g %g C %g %g, %g %g, %g %g Z' % (x - 14, y - 4, x - 14, y + 10, x + 14, y + 10, x + 14, y - 4), THIN)
    obj(a, HEWAN['kelinci'], 455, 300, 76)
    sprinkle(a, 'batu', ((20, 470), (200, 470), (330, 468))); sprinkle(a, 'burung', ((280, 40), (320, 60)))
    h('wortel', 240, 210, 36, -30); h('siput', 150, 300, 34, 0); h('kupu-kupu', 300, 110, 34, 10)
    h('sekop', 420, 400, 40, 0); h('lebah', 80, 140, 30, 0)
    return h.found

def pantai(a):
    h = Hider(a)
    sun(a, 80, 64, 30); cloud(a, 330, 54, 110, 48)
    a.line('M 0 170 L 500 170', MID)
    a.shape('M 360 160 L 460 160 L 440 176 L 380 176 Z', MID); a.line('M 410 160 L 410 104', MID)
    a.shape('M 412 108 L 412 156 L 452 156 Z', MID)
    wave_line(a, 200, step=50); wave_line(a, 230, step=60)
    a.line('M 0 280 C 100 268, 200 290, 300 276 C 380 266, 440 280, 500 274', MID)
    # payung dan istana pasir
    a.line('M 120 430 L 150 290', MID * 1.4)
    a.shape('M 60 310 C 80 250, 200 240, 240 290 C 210 280, 190 290, 180 300 C 160 286, 130 290, 120 304 C 100 292, 76 296, 60 310 Z', OUT)
    a.shape('M 280 430 L 280 380 L 300 380 L 300 392 L 320 392 L 320 380 L 340 380 L 340 392 L 360 392 L 360 380 L 380 380 L 380 430 Z', MID)
    a.shape('M 300 380 L 300 340 L 360 340 L 360 380 Z', MID); a.shape('M 300 340 L 330 314 L 360 340 Z', MID)
    a.shape(rrect_d(320, 402, 20, 28, 8), THIN)
    person(a, 180, 306, 0.4, hair='pendek', bottom='pendek', sleeve='pendek', arms=('samping', 'bawah'), mouth='tawa')
    sprinkle(a, 'burung', ((200, 90), (240, 110), (480, 70))); sprinkle(a, 'batu', ((150, 460), (400, 466)))
    for x in (40, 230, 450): a.dot(x, 380, 3); a.dot(x + 20, 410, 3)
    h('kerang', 220, 410, 32, 0); h('bintang laut', 440, 440, 36, 20); h('ember', 60, 440, 38, 0)
    h('ikan', 250, 216, 36, 0); h('bola', 420, 320, 34, 0)
    return h.found

def laut(a):
    h = Hider(a)
    wave_line(a, 26, step=50, lw=MID)
    for (x, y, r) in ((60, 80, 10), (80, 120, 7), (440, 90, 9), (420, 140, 6)): a.circle(x, y, r, THIN)
    a.line('M 0 400 C 120 386, 240 410, 360 394 C 420 386, 470 396, 500 392', MID)
    seaweed(a, 40, 400, 150); seaweed(a, 470, 396, 170); seaweed(a, 300, 400, 110)
    rock(a, 120, 410, 120, 60); rock(a, 400, 404, 90, 46)
    # peti harta
    a.shape(rrect_d(180, 356, 100, 60, 6), OUT); a.shape('M 180 356 C 180 320, 280 320, 280 356 Z', OUT)
    a.shape(rrect_d(222, 350, 16, 22, 3), MID)
    # karang
    for (x, s) in ((340, 1.0), (90, 0.8)):
        a.shape('M %g 400 L %g 340 L %g 310 L %g 330 L %g 300 L %g 336 L %g 316 L %g 346 L %g 400 Z' % (
            x - 10 * s, x - 10 * s, x - 30 * s, x - 6 * s, x + 4 * s, x + 12 * s, x + 32 * s, x + 14 * s, x + 12 * s), MID)
    # ikan besar
    a.shape('M 330 180 C 360 150, 390 140, 396 150 C 388 170, 388 190, 396 210 C 390 220, 360 210, 330 180 Z', OUT)
    a.ellipse(260, 180, 86, 56, OUT)
    a.line('M 290 130 C 300 150, 300 210, 290 230', MID); a.eye(208, 170, 9, 11); a.line('M 186 196 C 192 204, 202 204, 208 198', THIN)
    a.ellipse(120, 260, 40, 24, MID); a.shape('M 158 260 L 180 244 L 180 276 Z', MID); a.eye(100, 254, 5, 6)
    sprinkle(a, 'gelembung', ((160, 60), (340, 100), (230, 280), (60, 330)))
    sprinkle(a, 'batu', ((250, 450), (450, 450), (40, 450)))
    h('kunci', 330, 430, 34, 0); h('bintang laut', 460, 300, 34, 0); h('kerang', 160, 440, 30, 0)
    h('hati', 260, 190, 28, 0); h('siput', 400, 380, 30, 0)
    return h.found

def hutan(a):
    h = Hider(a)
    tree(a, 70, 300, 1.25); tree(a, 250, 270, 1.1); tree(a, 430, 300, 1.3)
    a.line('M 0 300 C 160 290, 320 310, 500 296', MID)
    # sungai dan batang kayu
    a.shape('M 0 360 C 120 340, 200 380, 320 360 C 400 346, 450 360, 500 350 L 500 400 C 440 410, 380 396, 300 410 C 200 426, 120 390, 0 410 Z', MID)
    wave_line(a, 384, 40, 460, 5, 40)
    a.shape(rrect_d(300, 300, 150, 36, 18), MID); a.ellipse(300, 318, 14, 18, MID); a.ellipse(300, 318, 6, 9, THIN)
    for (x, y, s) in ((150, 452, 1.0), (420, 450, 0.8)):
        a.shape('M %g %g L %g %g L %g %g L %g %g Z' % (x - 8 * s, y, x - 10 * s, y - 30 * s, x + 10 * s, y - 30 * s, x + 8 * s, y), MID)
        a.shape('M %g %g C %g %g, %g %g, %g %g Z' % (x - 30 * s, y - 28 * s, x - 30 * s, y - 70 * s, x + 30 * s, y - 70 * s, x + 30 * s, y - 28 * s), MID)
    bush(a, 250, 300, 90); grass(a, 40, 460); grass(a, 300, 462)
    obj(a, HEWAN['kelinci'], 210, 270, 64)
    sprinkle(a, 'daun', ((30, 330), (120, 440), (260, 460), (470, 440), (380, 470))); sprinkle(a, 'burung', ((150, 30), (360, 40)))
    h('jamur', 60, 440, 34, 0); h('burung', 250, 140, 34, 0); h('apel', 440, 160, 30, 0)
    h('siput', 360, 300, 28, 0); h('kupu-kupu', 200, 450, 32, 0)
    return h.found

def kelas(a):
    h = Hider(a)
    a.line('M 0 300 L 500 300', MID)
    a.shape(rrect_d(110, 40, 280, 150, 6), OUT); a.shape(rrect_d(124, 54, 252, 122, 3), MID)
    a.line('M 150 90 C 170 80, 190 100, 210 90 M 150 130 L 260 130', THIN)
    a.shape(rrect_d(160, 190, 180, 10, 3), MID)
    a.circle(440, 80, 36, OUT); a.line('M 440 80 L 440 56 M 440 80 L 458 90', MID)
    shelf(a, 16, 140, 80, 160, 3); books(a, 22, 192, 4); books(a, 22, 245, 3)
    person(a, 112, 228, 0.44, hair='pendek', top='kemeja', arms=('depan', 'depan'))
    person(a, 332, 228, 0.44, hair='hijab', arms=('depan', 'angkat'))
    for (x, y) in ((80, 360), (300, 360)):
        a.shape(rrect_d(x, y, 150, 18, 4), OUT)
        for lx in (x + 10, x + 128): a.shape(rrect_d(lx, y + 18, 12, 90, 3), MID)
    a.shape(rrect_d(200, 300, 100, 40, 6), MID)
    a.shape(rrect_d(420, 230, 50, 66, 4), MID); a.circle(445, 254, 12, THIN)
    a.line('M 20 120 C 60 110, 80 130, 100 118', THIN)
    h('pensil', 300, 110, 34, 0); h('buku', 380, 350, 34, 0); h('apel', 160, 350, 30, 0)
    h('bintang', 60, 50, 30, 0); h('gunting', 250, 440, 34, 0)
    return h.found

def malam(a):
    h = Hider(a)
    a.shape('M 380 40 C 330 50, 316 110, 350 140 C 380 166, 430 156, 450 130 C 410 134, 380 110, 380 80 C 380 64, 384 50, 380 40 Z', OUT)
    for (x, y, r) in ((60, 50, 12), (170, 90, 10), (260, 40, 14), (470, 200, 9), (110, 170, 9)):
        a.shape(star_d(x, y, r), THIN)
    cloud(a, 230, 160, 120, 50)
    a.line('M 0 330 L 500 330', MID)
    for (x, w, hh) in ((70, 110, 150), (200, 90, 110), (320, 120, 170), (450, 90, 120)):
        a.shape(rrect_d(x - w / 2, 330 - hh, w, hh, 2), OUT)
        for wy in range(int(330 - hh + 20), 300, 40):
            for wx in (x - w / 4, x + w / 4):
                a.shape(rrect_d(wx - 10, wy, 20, 20, 2), THIN)
    fence(a, 0, 500, 420, 44); grass(a, 80, 470); grass(a, 400, 470)
    tree(a, 470, 330, 0.7); sprinkle(a, 'batu', ((160, 468), (300, 466)))
    h('roket', 120, 250, 40, -20); h('kunci', 230, 466, 32, 0); h('hati', 230, 160, 28, 0)
    h('balon', 440, 260, 36, 0); h('bulan', 40, 120, 30, 0)
    return h.found

def pasar(a):
    h = Hider(a)
    cloud(a, 100, 40, 110, 46); cloud(a, 400, 36, 100, 40)
    person(a, 330, 160, 0.42, hair='cepak', top='kemeja', arms=('bawah', 'angkat'))
    awning_stall(a, 20, 310, 210, 220); awning_stall(a, 270, 310, 210, 220)
    basket(a, 40, 230, 80); basket(a, 130, 230, 80); basket(a, 290, 230, 80); basket(a, 380, 230, 80)
    for (x0) in (40, 130, 290, 380):
        for k in range(3): a.circle(x0 + 20 + k * 20, 222, 13, MID)
    a.line('M 0 390 L 500 390', MID)
    for (x, y) in ((110, 420), (380, 430)):
        a.shape('M %g %g C %g %g, %g %g, %g %g L %g %g Z' % (x - 40, y, x - 40, y - 40, x + 40, y - 40, x + 40, y, x - 40, y), MID)
        a.line('M %g %g C %g %g, %g %g, %g %g' % (x - 24, y - 30, x - 30, y - 70, x + 30, y - 70, x + 24, y - 30), MID)
    sprinkle(a, 'batu', ((40, 470), (200, 466), (460, 470))); sprinkle(a, 'burung', ((240, 60), (270, 80)))
    h('pisang', 70, 270, 34, -10); h('jeruk', 410, 210, 28, 0); h('ikan', 330, 280, 34, 0)
    h('telur', 240, 420, 26, 0); h('wortel', 460, 380, 34, -30)
    return h.found

ADEGAN = {k: f for k, f in [('taman', taman), ('kamar', kamar), ('dapur', dapur), ('kebun', kebun), ('pantai', pantai),
                             ('laut', laut), ('hutan', hutan), ('kelas', kelas), ('malam', malam), ('pasar', pasar)]}
