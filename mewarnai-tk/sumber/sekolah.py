# -*- coding: utf-8 -*-
# WR4 Di Sekolah: tas, buku, dan pensil berwajah lucu.
from garis import *

AW, AH = 500, 540

def draw(a):
    a.line('M 14 512 L 486 512', MID)
    a.shape(star_d(60, 74, 20), MID); a.shape(star_d(440, 56, 15), MID); a.shape(heart_d(250, 50, 14), MID)
    # buku berdiri (kiri, di belakang tas)
    a.shape('M 30 236 L 140 222 L 150 506 L 42 512 Z', OUT)                    # halaman (tebal buku)
    a.shape('M 22 244 L 128 230 L 138 508 L 34 512 Z', OUT)                     # sampul depan
    a.line('M 40 246 L 50 510', MID)                                           # punggung
    a.shape(rrect_d(58, 280, 62, 36, 8), THIN)                                 # label judul
    a.face(90, 380, 0.62)
    # tas
    a.shape('M 214 150 C 214 110, 286 110, 286 150 L 272 152 C 272 128, 228 128, 228 152 Z', MID)   # pegangan
    tas = 'M 150 200 C 150 150, 190 140, 250 140 C 310 140, 350 150, 350 200 L 356 470 C 356 494, 340 506, 316 506 L 184 506 C 160 506, 144 494, 144 470 Z'
    a.shape(tas, OUT)
    a.line('M 152 220 C 210 236, 290 236, 348 220', MID)                        # jahitan atas
    a.shape(rrect_d(176, 346, 148, 132, 22), OUT)                              # kantong depan
    a.shape('M 176 372 C 176 350, 190 346, 210 346 L 290 346 C 310 346, 324 350, 324 372 C 300 392, 200 392, 176 372 Z', MID)  # tutup kantong
    a.shape(rrect_d(238, 374, 24, 30, 6), THIN)                                # gesper
    a.face(250, 282, 1.05)
    # pensil (kanan, di depan)
    pen = 'M 384 150 L 444 150 L 444 420 L 414 500 L 384 420 Z'
    a.shape(rrect_d(384, 112, 60, 44, 12), OUT)                                # penghapus
    a.shape(pen, OUT)
    a.shape('M 384 150 L 444 150 L 444 176 L 384 176 Z', MID)                    # cincin logam
    a.line('M 384 163 L 444 163', THIN)
    a.shape(star_d(414, 360, 16), THIN)
    a.shape('M 384 420 L 444 420 L 414 500 Z', MID)                            # kayu runcing
    a.shape('M 403 470 L 425 470 L 414 500 Z', THIN, fill=INKL)                # ujung pensil
    a.face(414, 258, 0.58, cheeks=False)
