# -*- coding: utf-8 -*-
# WR2 Buah dan Sayur: semangka, pisang, wortel berwajah lucu.
from garis import *

AW, AH = 500, 540

def draw(a):
    # rumput di dasar
    for x0 in (30, 200, 330, 450):
        a.line('M %g 520 C %g 505, %g 495, %g 488 M %g 520 C %g 500, %g 490, %g 478 M %g 520 C %g 505, %g 497, %g 492' % (
            x0, x0 - 2, x0 - 6, x0 - 12, x0 + 8, x0 + 8, x0 + 10, x0 + 12, x0 + 16, x0 + 18, x0 + 22, x0 + 28), THIN)
    a.line('M 14 522 L 486 522', MID)
    a.shape(star_d(52, 70, 22), MID); a.shape(star_d(452, 62, 16), MID); a.shape(heart_d(96, 112, 13), MID)
    # semangka (potongan segitiga, kulit di bawah)
    sem = 'M 238 96 C 244 84, 256 84, 262 96 L 398 392 C 340 470, 160 470, 102 392 Z'
    a.shape(sem, OUT)
    a.clip(sem)
    a.line('M 60 318 C 160 422, 340 422, 440 318', MID)     # batas daging-putih
    a.line('M 60 346 C 160 450, 340 450, 440 346', MID)     # batas putih-kulit
    a.unclip()
    a.shape(sem, OUT, fill=None)
    for sx, sy, r in ((220, 190, 18), (284, 178, 10), (190, 330, 0), (172, 300, 22), (325, 300, -22), (250, 350, 0), (300, 352, 8), (205, 360, -8)):
        a.ink('M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g Z' % (
            sx, sy - 9, sx + 7, sy - 2, sx + 6, sy + 8, sx, sy + 8, sx - 6, sy + 8, sx - 7, sy - 2, sx, sy - 9)) if (sx, sy) not in ((190, 330),) else None
    a.face(250, 262, 1.1, mouth='tertawa')
    # pisang (kiri, di depan)
    a.shape('M 98 182 L 104 146 C 105 140, 124 141, 124 147 L 126 186 Z', MID)          # tangkai
    pis = 'M 100 178 C 6 270, 16 432, 140 502 C 154 512, 176 504, 166 490 C 120 420, 114 300, 134 188 C 130 176, 108 172, 100 178 Z'
    a.shape(pis, OUT)
    a.line('M 122 198 C 92 290, 98 400, 152 488', MID)
    a.shape('M 140 500 C 150 508, 168 506, 166 494 C 160 488, 150 486, 146 490 Z', THIN, fill=INKL)
    a.face(76, 336, 0.7)
    # wortel (kanan, di depan)
    for d in ('M 378 236 C 350 200, 340 160, 352 122 C 372 150, 386 190, 388 236 Z',
              'M 386 236 C 384 190, 392 140, 412 108 C 424 146, 414 196, 398 236 Z',
              'M 396 238 C 412 196, 436 168, 468 158 C 462 196, 436 224, 404 240 Z'):
        a.shape(d, MID)
    a.line('M 360 140 C 370 170, 378 200, 384 232', THIN)
    a.line('M 410 126 C 404 160, 398 200, 392 234', THIN)
    a.line('M 456 172 C 436 192, 416 214, 400 236', THIN)
    wor = 'M 330 248 C 344 222, 434 220, 450 246 C 452 300, 424 420, 396 500 C 392 510, 382 510, 378 500 C 352 420, 324 300, 330 248 Z'
    a.shape(wor, OUT)
    for d in ('M 334 292 C 344 294, 354 296, 362 296', 'M 446 316 C 436 318, 426 320, 418 320',
              'M 346 384 C 354 386, 362 388, 370 388', 'M 430 404 C 422 406, 414 408, 408 408', 'M 372 456 C 378 458, 384 460, 390 460'):
        a.line(d, THIN)
    a.face(390, 326, 0.74)
