# -*- coding: utf-8 -*-
# Anak dengan pakaian dan alat kerja untuk seri Cita-citaku (deswara.id/worksheet). Kotak 420 x 360, y ke bawah.
# Semua digambar sendiri dengan path, tanpa gambar atau karakter dari pihak lain.
import math
from reportlab.lib.colors import white
from garis import *
from kit import *
from halaman import Obj
import huruf
from orang import T, kid

def floor(a, y=346):
    a.line('M 0 %g L 420 %g' % (y, y), MID)

# ---------------------------------------------------------------- dokter
def dokter(a):
    floor(a)
    a.shape(rrect_d(282, 268, 110, 78, 10), OUT)
    a.shape('M 314 268 L 314 250 C 314 240, 360 240, 360 250 L 360 268', MID, fill=None)
    a.shape('M 330 290 L 344 290 L 344 300 L 354 300 L 354 314 L 344 314 L 344 324 L 330 324 L 330 314 L 320 314 L 320 300 L 330 300 Z', MID)
    def coat(t):
        t.shape('M 56 230 L 144 230 L 150 286 L 50 286 Z', OUT)
        t.line('M 100 232 L 100 286', THIN)
        t.shape(rrect_d(112, 250, 22, 18, 3), THIN)
    def stetho(t):
        t.line('M 74 172 C 62 206, 80 226, 100 228 C 120 226, 138 206, 126 172', MID)
        t.circle(100, 234, 9, MID)
    kid(T(a, 50, 6), hair='hijab', top='jas', bottom='gamis', over_body=coat, over_head=stetho, arms=('bawah', 'bawah'))

# ---------------------------------------------------------------- guru
def guru(a):
    floor(a)
    a.line('M 262 300 L 250 346 M 376 300 L 390 346', MID)
    a.shape(rrect_d(232, 70, 176, 140, 6), OUT); a.shape(rrect_d(244, 82, 152, 116, 3), MID)
    a.line('M 300 210 L 300 300 M 340 210 L 340 300', MID)
    c = a.c
    for (s, x, y) in (('a b c', 262, 130), ('1 2 3', 262, 180)):
        px, py = a.pt(x, y)
        huruf.draw(c, s, px, py, 13 * a.s, 'solid', lw=max(1.4, 4 * a.s))
    kid(T(a, 20, 6), hair='panjang', top='kemeja', bottom='rok', arms=('depan', 'samping'))
    a.shape('M 80 214 L 112 206 L 116 244 L 84 252 Z', MID); a.line('M 98 210 L 100 248', THIN)

# ---------------------------------------------------------------- petani
def petani(a):
    floor(a)
    for x in (24, 300, 350, 400):
        for dx in (-10, 0, 10):
            a.line('M %g 346 C %g 320, %g 300, %g 280' % (x, x + dx * 0.4, x + dx, x + dx * 1.8), THIN)
        a.line('M %g 290 C %g 282, %g 276, %g 270' % (x + 18, x + 20, x + 24, x + 30), THIN)
        for k in range(4): a.ellipse(x + 20 + k * 3, 276 + k * 6, 3.5, 2.2, THIN * 0.7)
    a.line('M 226 70 L 250 336', MID * 1.5)
    a.shape('M 250 326 L 248 300 L 292 296 L 298 324 Z', OUT)
    def caping(t):
        d = 'M 8 76 L 100 10 L 192 76 C 150 88, 50 88, 8 76 Z'
        t.shape(d, OUT)
        for k in range(-4, 5): t.line('M 100 14 L %g 82' % (100 + k * 20), THIN * 0.8)
    kid(T(a, 40, 6), hair='cepak', top='kaos', bottom='pendek', sleeve='pendek', arms=('bawah', 'samping'), over_head=caping)

# ---------------------------------------------------------------- polisi
def polisi(a):
    floor(a)
    a.line('M 340 346 L 340 170', OUT * 1.2)
    a.shape(rrect_d(306, 60, 68, 160, 12), OUT)
    for y in (90, 140, 190): a.circle(340, y, 19, MID)
    def cap(t):
        t.shape('M 40 74 C 34 36, 166 36, 160 74 Z', OUT)
        t.shape('M 32 72 L 168 72 L 156 88 L 44 88 Z', OUT)
        t.shape(star_d(100, 58, 12), THIN)
    def uni(t):
        t.shape(rrect_d(70, 172, 22, 18, 3), THIN); t.shape(rrect_d(108, 172, 22, 18, 3), THIN)
        t.shape(star_d(119, 164, 8), THIN * 0.8)
        t.shape(rrect_d(58, 226, 84, 14, 3), MID); t.shape(rrect_d(92, 226, 16, 14, 2), THIN)
    kid(T(a, 60, 6), hair='cepak', top='kemeja', bottom='celana', arms=('hormat', 'bawah'), over_head=cap, over_body=uni)

# ---------------------------------------------------------------- pemadam kebakaran
def pemadam(a):
    floor(a)
    for (x, s) in ((372, 1.0), (404, 0.7)):
        a.shape('M %g 346 C %g 320, %g 300, %g %g C %g %g, %g %g, %g 346 Z' % (x - 22 * s, x - 30 * s, x - 10 * s, x, 270 - 40 * s, x + 14 * s, 300 - 20 * s, x + 30 * s, 320, x + 22 * s), MID)
        a.shape('M %g 346 C %g 330, %g 320, %g %g C %g %g, %g %g, %g 346 Z' % (x - 10 * s, x - 14 * s, x - 4 * s, x, 312 - 10 * s, x + 6 * s, 324, x + 14 * s, 334, x + 10 * s), THIN)
    for k in range(5):
        a.line('M %g %g C %g %g, %g %g, %g %g' % (238, 196 + k * 4, 280, 176 + k * 10, 320, 190 + k * 16, 350, 236 + k * 14), THIN)
    for (x, y) in ((300, 172), (334, 196), (360, 228), (318, 250)):
        a.shape('M %g %g C %g %g, %g %g, %g %g C %g %g, %g %g, %g %g Z' % (x, y - 8, x + 6, y, x + 4, y + 6, x, y + 6, x - 4, y + 6, x - 6, y, x, y - 8), THIN)
    tube(a, 'M 10 346 C 20 300, 60 260, 120 224 C 160 210, 200 206, 230 198', 18)
    a.shape('M 222 186 L 250 190 L 248 206 L 220 208 Z', MID)
    def helm(t):
        t.shape('M 22 86 C 60 76, 140 76, 178 86 C 180 94, 176 98, 170 96 C 140 90, 60 90, 30 96 C 24 98, 20 94, 22 86 Z', OUT)
        t.shape('M 42 84 C 40 32, 160 32, 158 84 Z', OUT)
        t.shape('M 86 44 L 114 44 L 112 76 L 100 84 L 88 76 Z', MID)
        t.line('M 100 32 L 100 44', MID)
    def jaket(t):
        for y in (196, 210): t.line('M 58 %g L 142 %g' % (y, y), THIN)
        for y in (276, 286): t.line('M 64 %g L 136 %g' % (y, y), THIN)
    kid(T(a, 40, 6), hair='custom', top='polos', bottom='celana', arms=('depan', 'depan'), over_head=helm, over_body=jaket)

# ---------------------------------------------------------------- pilot
def pilot(a):
    floor(a)
    pl = ('M 250 70 C 290 60, 360 58, 400 62 C 414 64, 414 78, 400 80 C 360 84, 290 84, 250 80 Z')
    a.shape('M 330 66 L 300 20 L 318 20 L 360 66 Z', MID); a.shape('M 330 78 L 296 124 L 316 124 L 360 78 Z', MID)
    a.shape('M 262 66 L 248 40 L 262 40 L 280 66 Z', MID)
    a.shape(pl, OUT)
    for x in (300, 320, 340, 360, 380): a.circle(x, 70, 4, THIN)
    a.shape(cloud_d(330, 170, 100, 46), MID); a.shape(cloud_d(380, 250, 70, 34), MID)
    def cap(t):
        t.shape('M 40 74 C 34 36, 166 36, 160 74 Z', OUT)
        t.shape('M 32 72 L 168 72 L 156 88 L 44 88 Z', OUT)
        t.shape('M 100 52 C 84 46, 70 48, 62 54 C 74 56, 86 58, 100 60 C 114 58, 126 56, 138 54 C 130 48, 116 46, 100 52 Z', THIN)
        t.circle(100, 56, 5, THIN)
    def tie(t):
        t.shape('M 94 152 L 106 152 L 110 200 L 100 212 L 90 200 Z', THIN)
        for x in (60, 140): t.line('M %g 166 L %g 166' % (x - 8, x + 8), THIN)
    kid(T(a, 30, 6), hair='kuncir', top='jas', bottom='celana', arms=('bawah', 'samping'), over_head=cap, over_body=tie)

# ---------------------------------------------------------------- koki
def koki(a):
    floor(a)
    a.shape(rrect_d(262, 246, 140, 100, 6), OUT); a.line('M 262 270 L 402 270', MID)
    a.shape('M 284 246 L 284 200 L 380 200 L 380 246 Z', OUT)
    a.line('M 270 204 L 284 204 M 380 204 L 394 204', MID)
    for x in (306, 332, 358):
        a.line('M %g 190 C %g 176, %g 170, %g 156 C %g 144, %g 138, %g 126' % (x, x - 6, x + 6, x, x - 6, x + 6, x), THIN)
    def hat(t):
        union(t.a, [t.d(ellipse_d(72, 40, 26, 26)), t.d(ellipse_d(100, 28, 30, 30)), t.d(ellipse_d(128, 40, 26, 26))], OUT * t.k ** 0.5)
        t.shape(rrect_d(54, 50, 92, 32, 6), OUT)
    def apron(t):
        t.shape('M 74 172 L 126 172 L 134 280 L 66 280 Z', MID)
        t.line('M 74 172 L 84 150 M 126 172 L 116 150', THIN)
        t.shape(rrect_d(86, 220, 28, 20, 3), THIN)
    kid(T(a, 30, 6), hair='cepak', top='kaos', bottom='celana', arms=('bawah', 'samping'), over_head=hat, over_body=apron)
    a.line('M 216 214 L 236 206', MID * 1.4)
    a.ellipse(262, 196, 30, 12, OUT)

# ---------------------------------------------------------------- nelayan
def nelayan(a):
    wave_d = 'M 0 250'
    for k in range(11): wave_d += ' C %g 240, %g 240, %g 250' % (k * 40 + 10, k * 40 + 30, k * 40 + 40) if k % 2 == 0 else ' C %g 260, %g 260, %g 250' % (k * 40 + 10, k * 40 + 30, k * 40 + 40)
    a.line(wave_d, MID)
    a.shape('M 300 236 L 410 236 L 396 258 L 314 258 Z', MID); a.line('M 356 236 L 356 190', MID); a.shape('M 358 194 L 358 232 L 392 232 Z', THIN)
    a.line('M 0 346 L 420 346', MID)
    for x in (230, 280, 330, 380): a.line('M %g 290 C %g 286, %g 286, %g 290' % (x, x + 8, x + 16, x + 24), THIN)
    a.line('M 196 98 L 300 18', MID); a.line('M 300 18 L 300 120', THIN)
    a.shape('M 300 124 C 286 124, 278 140, 286 150 C 290 160, 310 160, 314 150 C 322 140, 314 124, 300 124 Z', MID)
    a.shape('M 300 156 L 292 170 L 308 170 Z', THIN); a.eye(296, 136, 3, 3.6)
    def hat(t):
        t.shape('M 26 86 C 40 74, 160 74, 174 86 L 166 96 C 126 88, 74 88, 34 96 Z', OUT)
        t.shape('M 48 84 C 48 40, 152 40, 152 84 Z', OUT)
        t.line('M 50 74 C 80 66, 120 66, 150 74', THIN)
    kid(T(a, 30, 6), hair='custom', top='kaos', bottom='pendek', sleeve='pendek', arms=('bawah', 'angkat'), over_head=hat)

# ---------------------------------------------------------------- astronot
def astronot(a):
    for (x, y, r) in ((30, 40, 10), (380, 30, 12), (250, 60, 8), (400, 150, 8), (20, 200, 8)):
        a.shape(star_d(x, y, r), THIN)
    a.circle(360, 300, 34, MID); a.ellipse(360, 300, 64, 14, MID, fill=None)
    a.circle(360, 300, 34, MID); a.line('M 300 304 C 320 318, 400 318, 424 300', 0.1)
    a.shape('M 330 290 C 350 280, 370 280, 392 290', MID, fill=None)
    a.shape('M 290 220 L 274 256 L 296 246 Z', MID); a.shape('M 334 220 L 350 256 L 328 246 Z', MID)
    a.shape('M 312 90 C 342 110, 342 200, 330 250 L 294 250 C 282 200, 282 110, 312 90 Z', OUT)
    a.circle(312, 160, 14, MID)
    a.shape('M 300 252 L 312 276 L 324 252 Z', MID)
    def back(t):
        t.shape(rrect_d(44, 150, 112, 96, 14), OUT)
        t.circle(100, 98, 76, OUT)
    def suit(t):
        t.shape(rrect_d(80, 184, 40, 30, 4), MID)
        for x in (90, 100, 110): t.circle(x, 199, 3.5, THIN)
        t.shape(rrect_d(52, 146, 96, 14, 6), MID)
    def visor(t):
        t.line('M 52 70 C 66 44, 90 32, 116 32', MID)
        t.line('M 132 40 C 140 46, 146 52, 150 60', MID)
    kid(T(a, 20, 6), hair='custom', top='polos', bottom='celana', arms=('samping', 'samping'), behind=back, over_body=suit, over_head=visor)

CITA = {
    'dokter': Obj(420, 360, dokter), 'guru': Obj(420, 360, guru), 'petani': Obj(420, 360, petani), 'polisi': Obj(420, 360, polisi),
    'pemadam': Obj(420, 360, pemadam), 'pilot': Obj(420, 360, pilot), 'koki': Obj(420, 360, koki), 'nelayan': Obj(420, 360, nelayan),
    'astronot': Obj(420, 360, astronot),
}
