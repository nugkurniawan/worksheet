# -*- coding: utf-8 -*-
# Anak lucu (kepala besar) yang bisa diberi rambut, kerudung, baju, dan bawahan berbeda, untuk seri mewarnai
# (deswara.id/worksheet). Kotak dasar 200 x 340 satuan, y ke bawah, kaki di y = 330. Semua digambar sendiri.
from garis import *
from kit import tube as _tube, smile as _smile

class T:
    """penggeser: semua koordinat digeser (ox, oy) dan diperbesar k kali (pakai di gambar berisi beberapa orang)"""
    def __init__(self, a, ox=0, oy=0, k=1.0, flip=False):
        self.a, self.ox, self.oy, self.k, self.flip = a, ox, oy, k, flip
    def d(self, d):
        if self.flip: d = mirror(d, 100)
        return move(d, self.ox, self.oy, self.k)
    def x(self, x): return self.ox + ((200 - x) if self.flip else x) * self.k
    def y(self, y): return self.oy + y * self.k
    def shape(self, d, lw=OUT, **kw): self.a.shape(self.d(d), lw * self.k ** 0.5, **kw)
    def line(self, d, lw=MID): self.a.line(self.d(d), lw * self.k ** 0.5)
    def ink(self, d): self.a.ink(self.d(d))
    def ellipse(self, cx, cy, rx, ry, lw=OUT, fill=white): self.a.ellipse(self.x(cx), self.y(cy), rx * self.k, ry * self.k, lw * self.k ** 0.5, fill)
    def circle(self, cx, cy, r, lw=OUT, fill=white): self.ellipse(cx, cy, r, r, lw, fill)
    def eye(self, cx, cy, rx, ry): self.a.eye(self.x(cx), self.y(cy), rx * self.k, ry * self.k)
    def dot(self, cx, cy, r): self.a.dot(self.x(cx), self.y(cy), r * self.k)
    def tube(self, d, w, lw=OUT): _tube(self.a, self.d(d), w * self.k, lw * self.k ** 0.5)
    def clip(self, d): self.a.clip(self.d(d))
    def unclip(self): self.a.unclip()

HAIR_CAP = 'M 38 98 C 32 42, 68 24, 100 24 C 136 24, 170 44, 162 98 C 152 78, 134 68, 114 72 C 104 62, 90 60, 78 68 C 62 68, 48 80, 38 98 Z'
SHIRT = 'M 72 150 C 60 152, 56 162, 56 176 L 60 246 L 140 246 L 144 176 C 144 162, 140 152, 128 150 Z'

def arm_path(pose, side):
    """jalur lengan kiri (side=0) atau kanan (side=1) dan titik tangan"""
    P = {
        'bawah': ('M 62 166 C 50 190, 46 214, 46 232', (46, 238)),
        'depan': ('M 62 166 C 50 192, 66 210, 86 212', (90, 212)),
        'angkat': ('M 62 166 C 42 150, 34 126, 34 104', (34, 98)),
        'samping': ('M 62 166 C 44 180, 30 196, 20 206', (16, 210)),
        'pinggang': ('M 62 166 C 40 180, 40 206, 62 214', (64, 214)),
        'hormat': ('M 62 166 C 36 160, 36 120, 58 94', (62, 90)),
    }
    d, h = P[pose]
    if side: return mirror(d, 100), (200 - h[0], h[1])
    return d, h

def kid(t, hair='pendek', top='kaos', bottom='celana', arms=('bawah', 'bawah'), sleeve='panjang',
        behind=None, over_body=None, over_head=None, mouth='senyum', shoes=True, face=True):
    """gambar anak lengkap; behind/over_body/over_head = fungsi(t) tambahan (topi, alat, aksesori)"""
    if behind: behind(t)
    if hair == 'panjang':
        t.shape('M 40 96 C 34 150, 42 184, 62 194 L 138 194 C 158 184, 166 150, 160 96 Z', OUT)
    if hair == 'kuncir':
        for x in (34, 166):
            t.shape(ellipse_d(x, 120, 16, 26), MID)
    # kaki dan bawahan
    if bottom == 'celana':
        if shoes:
            t.shape('M 64 306 C 62 296, 72 292, 84 292 L 96 292 L 96 318 L 66 318 C 60 318, 60 312, 64 306 Z', MID)
            t.shape(mirror('M 64 306 C 62 296, 72 292, 84 292 L 96 292 L 96 318 L 66 318 C 60 318, 60 312, 64 306 Z', 100), MID)
        t.shape('M 64 240 L 136 240 L 138 298 L 104 298 L 100 262 L 96 298 L 62 298 Z', OUT)
    elif bottom == 'pendek':
        for x in (84, 116):
            t.shape(rrect_d(x - 10, 268, 20, 36, 6), MID)
        if shoes:
            t.shape('M 66 312 C 64 302, 72 298, 84 298 L 94 298 L 94 320 L 68 320 C 62 320, 62 316, 66 312 Z', MID)
            t.shape(mirror('M 66 312 C 64 302, 72 298, 84 298 L 94 298 L 94 320 L 68 320 C 62 320, 62 316, 66 312 Z', 100), MID)
        t.shape('M 64 240 L 136 240 L 138 276 L 104 276 L 100 262 L 96 276 L 62 276 Z', OUT)
    elif bottom == 'rok':
        for x in (84, 116):
            t.shape(rrect_d(x - 9, 280, 18, 26, 6), MID)
        if shoes:
            t.shape('M 66 312 C 64 302, 72 298, 84 298 L 94 298 L 94 320 L 68 320 C 62 320, 62 316, 66 312 Z', MID)
            t.shape(mirror('M 66 312 C 64 302, 72 298, 84 298 L 94 298 L 94 320 L 68 320 C 62 320, 62 316, 66 312 Z', 100), MID)
        t.shape('M 66 236 L 134 236 L 150 290 C 120 298, 80 298, 50 290 Z', OUT)
    elif bottom in ('kain', 'sarung', 'gamis', 'jarik'):
        if shoes:
            t.shape('M 66 316 C 64 306, 72 302, 84 302 L 94 302 L 94 322 L 68 322 C 62 322, 62 320, 66 316 Z', MID)
            t.shape(mirror('M 66 316 C 64 306, 72 302, 84 302 L 94 302 L 94 322 L 68 322 C 62 322, 62 320, 66 316 Z', 100), MID)
        kd = 'M 64 236 L 136 236 L 142 310 L 58 310 Z'
        t.shape(kd, OUT)
        if bottom == 'kain':
            t.line('M 112 238 C 116 270, 118 290, 122 310', MID)
            for k in range(3):
                t.line('M %g 290 L %g 310' % (114 + k * 6, 117 + k * 6), THIN * 0.8)
        elif bottom == 'jarik':
            t.clip(kd)
            for k in range(-3, 7):
                x = 40 + k * 22
                t.line('M %g 312 C %g 290, %g 270, %g 236' % (x, x + 14, x + 30, x + 44), THIN * 0.8)
            t.unclip()
            t.shape(kd, OUT, fill=None)
            t.line('M 112 238 C 116 270, 118 290, 122 310', MID)
            for k in range(3):
                t.line('M %g 290 L %g 310' % (114 + k * 6, 117 + k * 6), THIN * 0.8)
        elif bottom == 'sarung':
            t.clip(kd)
            for y in (258, 282):
                t.line('M 50 %g L 150 %g' % (y, y), THIN)
            for x in (82, 118):
                t.line('M %g 236 L %g 312' % (x, x + 3), THIN)
            t.unclip()
    # lengan di belakang badan untuk pose tertentu tidak perlu; lengan digambar sesudah badan
    if top in ('kaos', 'kemeja', 'jas', 'kebaya', 'beskap', 'polos'):
        t.shape(SHIRT, OUT)
    if top == 'kemeja':
        t.shape('M 86 150 L 100 168 L 114 150 L 108 146 L 100 156 L 92 146 Z', THIN)
        t.line('M 100 168 L 100 244', THIN)
        for y in (186, 210, 232): t.dot(104, y, 2.6)
    elif top == 'kaos':
        t.line('M 84 150 C 90 160, 110 160, 116 150', THIN)
    elif top == 'jas':
        t.line('M 86 150 L 100 200 L 114 150', MID)
        t.line('M 100 200 L 100 244', THIN)
        for y in (210, 228): t.dot(104, y, 3)
    if over_body: over_body(t)
    # lengan
    for side in (0, 1):
        d, (hx, hy) = arm_path(arms[side], side)
        t.tube(d, 24 if sleeve == 'panjang' else 22)
        if sleeve == 'pendek':
            from kit import samples
            sm = samples(d, 40)[:13]
            t.tube('M ' + ' L '.join('%.2f %.2f' % (x, y) for x, y, _ in sm), 32, MID)
        t.circle(hx, hy, 12, MID)
    # leher, telinga, kepala
    t.shape(rrect_d(90, 136, 20, 20, 4), MID)
    if hair != 'hijab':
        t.circle(42, 102, 11, MID); t.circle(158, 102, 11, MID)
    if hair == 'hijab':
        t.shape('M 100 24 C 150 24, 172 62, 170 110 C 168 148, 160 168, 172 196 C 142 212, 58 212, 28 196 C 40 168, 32 148, 30 110 C 28 62, 50 24, 100 24 Z', OUT)
        t.ellipse(100, 108, 46, 50, MID)
    else:
        t.circle(100, 96, 60, OUT)
    if hair in ('pendek', 'kuncir', 'panjang'):
        t.shape(HAIR_CAP, OUT)
    elif hair == 'cepak':
        t.shape('M 42 86 C 40 46, 70 32, 100 32 C 130 32, 160 46, 158 86 C 140 70, 60 70, 42 86 Z', OUT)
    if hair == 'kuncir':
        for x in (40, 160):
            t.circle(x, 96, 7, THIN)
    if face:
        ey = 108 if hair == 'hijab' else 104
        t.eye(80, ey, 7, 9); t.eye(120, ey, 7, 9)
        t.ellipse(66, ey + 18, 8, 5, THIN); t.ellipse(134, ey + 18, 8, 5, THIN)
        if mouth == 'senyum':
            t.line('M 92 %g C 95 %g, 105 %g, 108 %g' % (ey + 20, ey + 28, ey + 28, ey + 20), THIN)
        elif mouth == 'tawa':
            t.shape('M 90 %g C 92 %g, 108 %g, 110 %g Z' % (ey + 20, ey + 34, ey + 34, ey + 20), THIN)
    if over_head: over_head(t)

def hand(arms, side):
    return arm_path(arms[side], side)[1]
