# -*- coding: utf-8 -*-
# Gambar kecil untuk dihitung dan diwarnai (deswara.id/worksheet). Satuan: kotak 100 x 100, y ke bawah.
# Garis luar tetap tebal supaya jelas walau dicetak kecil. Semua digambar sendiri.
import math
from garis import *
from kit import leaf, leaf_d, rot_ellipse, smile, tube
from halaman import Obj

O, D = 5.0, 3.4      # garis luar, garis rincian

def apel(a):
    a.line('M 52 26 C 52 18, 54 12, 58 6', D)
    a.shape(leaf_d(54, 20, 78, 10, 0.4), D)
    a.shape('M 50 28 C 38 18, 12 22, 12 50 C 12 76, 32 94, 50 88 C 68 94, 88 76, 88 50 C 88 22, 62 18, 50 28 Z', O)
    a.line('M 26 46 C 26 38, 30 34, 36 32', D)

def jeruk(a):
    a.circle(50, 56, 38, O)
    a.shape(leaf_d(50, 20, 74, 8, 0.4), D)
    a.dot(50, 22, 3)
    for (x, y) in ((36, 44), (62, 40), (68, 62), (40, 70), (54, 56)):
        a.dot(x, y, 1.8)

def stroberi(a):
    body = 'M 50 92 C 30 86, 14 60, 16 42 C 18 30, 34 26, 50 30 C 66 26, 82 30, 84 42 C 86 60, 70 86, 50 92 Z'
    a.shape(body, O)
    for (x, y) in ((34, 46), (50, 44), (66, 46), (40, 60), (60, 60), (50, 74)):
        a.shape(rot_ellipse(x, y, 2.2, 3.6, 0, 8), 1.2)
    a.shape('M 50 30 L 30 22 L 40 34 L 26 36 L 50 38 L 74 36 L 60 34 L 70 22 Z', D)
    a.line('M 50 30 L 52 14', D)

def ikan_k(a):
    a.shape('M 70 50 C 80 36, 94 30, 96 36 C 92 44, 92 56, 96 64 C 94 70, 80 64, 70 50 Z', O)
    a.ellipse(44, 50, 34, 26, O)
    a.line('M 54 32 C 58 42, 58 58, 54 68', D)
    a.eye(28, 46, 4.5, 5.5)
    a.line('M 14 56 C 17 59, 21 59, 24 57', D * 0.8)

def bebek(a):
    a.shape('M 18 60 C 14 86, 82 92, 90 66 C 92 56, 84 50, 76 56 C 70 46, 56 44, 46 52 Z', O)
    a.line('M 46 66 C 54 76, 68 76, 74 66', D)
    a.shape('M 16 36 L 2 42 L 16 48 Z', D)
    a.circle(30, 38, 18, O)
    a.eye(28, 34, 3.6, 4.4)

def siput(a):
    a.shape('M 8 84 C 8 74, 18 70, 30 70 L 80 70 C 90 70, 96 78, 96 86 L 14 88 C 10 88, 8 86, 8 84 Z', O)
    a.line('M 84 70 L 90 48 M 92 70 L 98 52', D)
    a.dot(90, 46, 3); a.dot(98, 50, 3)
    a.circle(46, 52, 32, O)
    a.line('M 48 52 C 56 52, 56 42, 47 42 C 36 42, 34 60, 47 63 C 64 66, 72 44, 62 30', D)

def bintang(a):
    a.shape(star_d(50, 54, 46, 21), O)
    a.eye(42, 52, 3.4, 4.2); a.eye(58, 52, 3.4, 4.2)
    smile(a, 50, 62, 5, D * 0.8)

def awan(a):
    a.shape(cloud_d(50, 56, 88, 56), O)
    a.eye(40, 58, 3.4, 4.2); a.eye(58, 58, 3.4, 4.2)

def balon(a):
    a.line('M 50 76 C 40 84, 60 90, 48 100', D)
    a.shape('M 50 80 C 22 74, 14 44, 22 26 C 30 8, 70 8, 78 26 C 86 44, 78 74, 50 80 Z', O)
    a.shape('M 44 80 L 56 80 L 50 72 Z', D)
    a.line('M 30 32 C 32 24, 36 20, 42 18', D)

def bunga(a):
    a.line('M 50 56 L 50 98', D)
    a.shape(leaf_d(50, 84, 74, 72, 0.4), D)
    for i in range(5):
        t = 2 * math.pi * i / 5 - math.pi / 2
        a.circle(50 + math.cos(t) * 21, 38 + math.sin(t) * 21, 16, O)
    a.circle(50, 38, 13, O)

def kupu(a):
    w = 'M 48 46 C 30 14, 4 14, 6 34 C 8 48, 24 52, 46 50 Z'
    w2 = 'M 46 52 C 26 52, 10 64, 18 80 C 26 92, 42 80, 48 58 Z'
    for d in (w, w2):
        a.shape(d, O); a.shape(mirror(d, 50), O)
    a.circle(24, 34, 6, D); a.circle(76, 34, 6, D)
    a.ellipse(50, 54, 6, 22, O)
    a.line('M 48 34 C 44 24, 40 18, 36 16 M 52 34 C 56 24, 60 18, 64 16', D)

def lebah(a):
    a.ellipse(36, 30, 16, 20, D); a.ellipse(60, 28, 16, 20, D)
    b = ellipse_d(50, 58, 38, 28)
    a.shape(b, O)
    a.clip(b)
    for x in (50, 70):
        a.ink('M %g 20 L %g 20 L %g 100 L %g 100 Z' % (x - 5, x + 5, x + 5, x - 5))
    a.unclip()
    a.shape(b, O, fill=None)
    a.shape('M 88 58 L 98 54 L 98 62 Z', D)
    a.eye(26, 54, 3.4, 4.2)

def telur(a):
    a.shape('M 50 8 C 74 8, 86 44, 86 62 C 86 82, 70 94, 50 94 C 30 94, 14 82, 14 62 C 14 44, 26 8, 50 8 Z', O)
    a.line('M 30 40 C 32 30, 36 24, 42 20', D)

def anak_ayam(a):
    a.line('M 40 86 L 38 96 M 58 86 L 60 96', D)
    a.shape(blob_d([(50, 22), (78, 40), (84, 68), (62, 90), (36, 90), (16, 68), (22, 40)], 0.9), O)
    a.shape('M 50 16 C 46 8, 52 4, 56 8', D)
    a.shape('M 18 52 L 4 58 L 18 64 Z', D)
    a.eye(34, 48, 4, 5)
    a.line('M 50 64 C 58 72, 70 70, 74 60', D)

def kerang(a):
    s = 'M 50 90 C 20 90, 6 66, 8 46 C 10 24, 30 10, 50 10 C 70 10, 90 24, 92 46 C 94 66, 80 90, 50 90 Z'
    a.shape('M 36 92 L 50 80 L 64 92 Z', D)
    a.shape(s, O)
    for x in (22, 36, 50, 64, 78):
        a.line('M 50 86 L %g %g' % (x, 18 + abs(x - 50) * 0.5), D * 0.8)

def bintang_laut(a):
    a.shape(star_d(50, 54, 46, 24), O)
    for (x, y) in ((50, 28), (28, 48), (72, 48), (38, 74), (62, 74)):
        a.dot(x, y, 2.4)
    smile(a, 50, 56, 6, D * 0.8)

def bola_k(a):
    b = ellipse_d(50, 50, 42, 42)
    a.shape(b, O)
    a.clip(b)
    a.line('M 50 8 C 30 26, 30 74, 50 92', D); a.line('M 50 8 C 70 26, 70 74, 50 92', D)
    a.line('M 50 8 C 18 16, 6 50, 14 72', D); a.line('M 50 8 C 82 16, 94 50, 86 72', D)
    a.unclip()
    a.shape(b, O, fill=None)
    a.circle(50, 10, 7, D)

def mobil_k(a):
    a.shape('M 24 46 C 28 28, 38 24, 52 24 C 66 24, 74 28, 78 46 Z', O)
    a.shape('M 8 70 C 8 54, 14 46, 28 46 L 82 46 C 92 46, 94 56, 94 70 C 94 74, 92 76, 88 76 L 14 76 C 10 76, 8 74, 8 70 Z', O)
    a.circle(28, 76, 12, O); a.circle(74, 76, 12, O)

def balok(a):
    a.shape('M 14 32 L 34 14 L 90 14 L 70 32 Z', O)
    a.shape('M 70 32 L 90 14 L 90 72 L 70 90 Z', O)
    a.shape(rrect_d(14, 32, 56, 58, 3), O)
    a.circle(42, 61, 14, D)

def wortel_k(a):
    a.shape(leaf_d(60, 28, 52, 4, 0.25), D); a.shape(leaf_d(62, 28, 82, 8, 0.25), D)
    a.shape('M 46 28 C 62 18, 84 26, 78 44 C 72 60, 40 86, 20 96 C 14 98, 12 94, 14 90 C 24 70, 34 40, 46 28 Z', O)
    a.line('M 42 48 L 52 46 M 36 64 L 46 62', D * 0.8)

def pisang(a):
    p = 'M 14 30 C 20 72, 58 92, 88 72 C 92 68, 90 62, 84 64 C 62 74, 36 62, 26 30 C 24 24, 16 22, 14 30 Z'
    a.shape(p, O)
    a.line('M 22 34 C 30 62, 56 76, 82 68', D * 0.8)
    a.shape(rrect_d(12, 20, 12, 12, 3), D)

def daun(a):
    a.shape(leaf_d(12, 88, 88, 12, 0.36), O)
    a.line('M 22 78 L 76 24 M 40 60 L 34 40 M 40 60 L 60 66 M 58 42 L 54 26 M 58 42 L 74 46', D * 0.8)

def lilin(a):
    a.shape('M 50 6 C 60 18, 60 28, 50 32 C 40 28, 40 18, 50 6 Z', D)
    a.shape(rrect_d(38, 36, 24, 60, 5), O)
    a.line('M 38 52 L 62 44 M 38 68 L 62 60 M 38 84 L 62 76', D * 0.8)

def hati(a):
    a.shape(heart_d(50, 52, 42), O)

def kunci(a):
    a.circle(30, 50, 22, O); a.circle(30, 50, 9, D)
    a.shape('M 50 44 L 94 44 L 94 56 L 86 56 L 86 68 L 76 68 L 76 56 L 66 56 L 66 64 L 58 64 L 58 56 L 50 56 Z', O)

def pensil(a):
    a.shape('M 14 86 L 20 66 L 72 14 L 86 28 L 34 80 Z', O)
    a.line('M 20 66 L 34 80', D); a.line('M 62 24 L 76 38', D)
    a.ink('M 14 86 L 17 76 L 24 83 Z')

def sendok(a):
    a.ellipse(34, 32, 20, 26, O)
    a.shape('M 44 52 L 88 90 C 92 94, 86 98, 82 94 L 38 56 Z', O)

def cangkir(a):
    a.shape('M 80 40 C 98 40, 98 70, 76 72', O)
    a.shape('M 16 30 L 80 30 L 74 82 C 72 88, 66 90, 60 90 L 36 90 C 30 90, 24 88, 22 82 Z', O)
    a.line('M 36 18 C 32 12, 40 8, 36 2 M 54 18 C 50 12, 58 8, 54 2', D)

def kaus_kaki(a):
    a.shape('M 30 8 L 60 8 L 60 58 L 84 70 C 96 78, 90 96, 76 94 L 38 88 C 30 86, 28 80, 30 72 Z', O)
    a.line('M 30 22 L 60 22', D); a.line('M 60 58 C 54 64, 54 74, 60 80', D)

def jamur(a):
    a.shape('M 38 54 L 62 54 L 66 92 L 34 92 Z', O)
    a.shape('M 8 56 C 8 20, 92 20, 92 56 C 70 62, 30 62, 8 56 Z', O)
    a.circle(34, 40, 7, D); a.circle(62, 34, 8, D); a.circle(76, 48, 5, D)

def bulan(a):
    a.shape('M 60 8 C 28 14, 12 44, 22 70 C 32 94, 66 100, 86 82 C 58 84, 40 64, 42 42 C 44 26, 52 14, 60 8 Z', O)

def buku(a):
    a.shape('M 50 24 C 38 14, 20 14, 8 18 L 8 84 C 20 80, 38 80, 50 90 Z', O)
    a.shape('M 50 24 C 62 14, 80 14, 92 18 L 92 84 C 80 80, 62 80, 50 90 Z', O)
    a.line('M 18 36 C 28 34, 36 36, 42 40 M 58 40 C 64 36, 72 34, 82 36', D * 0.8)

def ember(a):
    a.line('M 22 40 C 22 0, 78 0, 78 40', D)
    a.shape('M 14 36 L 86 36 L 76 92 L 24 92 Z', O)
    a.line('M 18 54 L 82 54', D)

def roket(a):
    a.shape('M 30 66 L 14 92 L 36 80 Z', D); a.shape(mirror('M 30 66 L 14 92 L 36 80 Z', 50), D)
    a.shape('M 42 84 L 50 100 L 58 84 Z', D)
    a.shape('M 50 4 C 74 22, 72 60, 64 84 L 36 84 C 28 60, 26 22, 50 4 Z', O)
    a.circle(50, 42, 10, D)

def burung(a):
    a.shape('M 80 40 L 98 46 L 80 52 Z', D)
    a.shape('M 10 58 C 20 34, 50 26, 70 36 C 86 44, 84 66, 66 74 C 46 82, 20 76, 10 58 Z', O)
    a.shape('M 30 54 C 40 40, 58 42, 60 56 C 50 62, 38 62, 30 54 Z', D)
    a.eye(70, 46, 3.4, 4.2)
    a.line('M 46 76 L 44 90 M 58 76 L 60 90', D)

def sekop(a):
    a.shape('M 52 54 L 82 84 L 92 74 L 62 44 Z', O)
    a.shape('M 8 22 L 30 8 L 56 40 C 60 46, 56 54, 48 54 L 40 54 C 30 54, 26 50, 22 40 Z', O)

def gunting_k(a):
    a.circle(24, 72, 14, O); a.circle(52, 84, 14, O)
    a.line('M 32 60 L 84 10 M 46 72 L 92 28', O)
    a.dot(52, 50, 4)

IKON = {k: Obj(100, 100, f) for k, f in [
    ('apel', apel), ('jeruk', jeruk), ('stroberi', stroberi), ('ikan', ikan_k), ('bebek', bebek), ('siput', siput),
    ('bintang', bintang), ('awan', awan), ('balon', balon), ('bunga', bunga), ('kupu-kupu', kupu), ('lebah', lebah),
    ('telur', telur), ('anak ayam', anak_ayam), ('kerang', kerang), ('bintang laut', bintang_laut), ('bola', bola_k),
    ('mobil', mobil_k), ('balok', balok), ('wortel', wortel_k), ('pisang', pisang), ('daun', daun), ('lilin', lilin), ('hati', hati),
    ('kunci', kunci), ('pensil', pensil), ('sendok', sendok), ('cangkir', cangkir), ('kaus kaki', kaus_kaki), ('jamur', jamur),
    ('bulan', bulan), ('buku', buku), ('ember', ember), ('roket', roket), ('burung', burung), ('sekop', sekop), ('gunting', gunting_k)]}
