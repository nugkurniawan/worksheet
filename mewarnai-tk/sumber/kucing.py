# -*- coding: utf-8 -*-
# Kucing duduk dengan bola benang, digambar sendiri. Satuan: kotak 500 x 560, y ke bawah.
from garis import *

KW, KH = 500, 560

def kucing(a):
    # karpet bulat (paling belakang)
    a.ellipse(250, 530, 238, 27, OUT)
    a.ellipse(250, 530, 206, 16, THIN, fill=None)
    # bola benang
    bola = ellipse_d(72, 470, 52, 52)
    a.shape(bola, OUT)
    a.clip(bola)
    a.line('M 22 446 C 56 452, 96 472, 120 512', THIN)
    a.line('M 34 418 C 72 426, 110 448, 128 480', THIN)
    a.line('M 46 524 C 46 486, 70 448, 112 424', THIN)
    a.line('M 18 494 C 36 472, 62 448, 96 416', THIN)
    a.unclip()
    a.shape(bola, OUT, fill=None)
    # ekor
    ekor = ('M 352 492 C 410 500, 462 478, 466 420 C 470 372, 440 344, 410 352 '
            'C 388 358, 386 386, 404 392 C 420 396, 434 404, 432 428 '
            'C 430 458, 400 470, 356 462 Z')
    a.shape(ekor, OUT)
    a.clip(ekor)                                   # belang ekor
    a.line('M 434 335 C 431 360, 428 380, 426 402', MID)
    a.line('M 418 411 C 440 406, 460 402, 482 397', MID)
    a.line('M 392 440 C 408 458, 424 476, 444 498', MID)
    a.unclip()
    a.shape(ekor, OUT, fill=None)
    # badan
    a.shape('M 178 300 C 140 345, 118 420, 124 470 C 128 508, 150 528, 192 530 L 308 530 '
            'C 350 528, 372 508, 376 470 C 382 420, 360 345, 322 300 Z', OUT)
    # paha belakang
    a.line('M 134 438 C 168 436, 196 472, 194 528', MID)
    a.line(mirror('M 134 438 C 168 436, 196 472, 194 528', 250), MID)
    # kaki depan dan telapak
    a.line('M 204 404 C 200 440, 198 470, 200 500', MID)
    a.line('M 296 404 C 300 440, 302 470, 300 500', MID)
    a.line('M 250 424 L 250 498', MID)
    a.ellipse(224, 510, 30, 19, OUT)
    a.ellipse(276, 510, 30, 19, OUT)
    for x in (214, 234, 266, 286):
        a.line('M %g 497 L %g 507' % (x, x), THIN)
    # kalung
    a.shape('M 160 300 C 200 336, 300 336, 340 300 L 346 322 C 304 362, 196 362, 154 322 Z', MID)
    # telinga
    ear = 'M 132 182 C 118 126, 104 76, 116 54 C 126 38, 150 48, 178 70 C 198 88, 212 104, 220 116 Z'
    inner = 'M 146 158 C 138 122, 132 92, 138 80 C 145 72, 160 84, 184 106'
    a.shape(ear, OUT); a.shape(mirror(ear, 250), OUT)
    a.line(inner, THIN); a.line(mirror(inner, 250), THIN)
    # kepala
    a.shape('M 250 96 C 332 96, 386 132, 394 196 C 401 252, 382 300, 332 322 '
            'C 302 336, 198 336, 168 322 C 118 300, 99 252, 106 196 C 114 132, 168 96, 250 96 Z', OUT)
    # belang dahi
    a.line('M 226 104 C 229 115, 231 122, 237 132', MID)
    a.line('M 250 99 L 250 128', MID)
    a.line('M 274 104 C 271 115, 269 122, 263 132', MID)
    # mata
    for ex in (196, 304):
        a.eye(ex, 222, 25, 31)
    # pipi
    a.ellipse(156, 272, 18, 11, THIN)
    a.ellipse(344, 272, 18, 11, THIN)
    # hidung dan mulut
    a.shape('M 236 260 C 236 252, 264 252, 264 260 C 264 268, 255 275, 250 277 C 245 275, 236 268, 236 260 Z', THIN)
    a.line('M 250 277 L 250 287', THIN)
    a.line('M 226 284 C 231 299, 248 300, 250 287 C 252 300, 269 299, 274 284', THIN)
    # kumis
    for d in ('M 98 254 C 78 248, 60 244, 40 244', 'M 98 270 C 78 270, 60 272, 38 278', 'M 100 285 C 82 292, 66 300, 50 312'):
        a.line(d, THIN); a.line(mirror(d, 250), THIN)
    # lonceng
    a.circle(250, 364, 17, MID)
    a.line('M 234 360 L 266 360', THIN)
    a.dot(250, 371, 3.5)
    a.line('M 250 374 L 250 381', THIN)

AW, AH = KW, KH
draw = kucing
