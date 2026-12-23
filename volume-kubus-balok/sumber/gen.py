# -*- coding: utf-8 -*-
# deswara.id/worksheet: Volume Kubus dan Balok kelas 5-6 SD (Z1-Z10).
# Materi pengukuran volume kelas 5-6: kubus satuan, volume balok dan kubus, satuan volume dan liter, bangun gabungan.
# Semua gambar kubus dibuat dari daftar kubus di skrip, dan semua jawaban dihitung ulang oleh cek() sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok_umum import *

K.series = 'VOLUME KUBUS DAN BALOK'
K.themes = {
 'KUBUS SATUAN':  dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'VOLUME':        dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'SATUAN VOLUME': dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'PROYEK':        dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'SOAL CERITA':   dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['KUBUS SATUAN']
CM3 = 'cm' + CUBE
DEP = 0.5 * math.cos(math.radians(45))      # proyeksi miring: kedalaman digambar setengah, miring 45 derajat

def shade(col, f):
    return Color(min(1, col.red * f), min(1, col.green * f), min(1, col.blue * f))

def light(col, f):
    return Color(col.red + (1 - col.red) * f, col.green + (1 - col.green) * f, col.blue + (1 - col.blue) * f)

# ================================================================ gambar
def proj(ox, oy, s, x, y, z):
    return ox + s * (x + y * DEP), oy + s * (z + y * DEP)

def face(c, pts, fill, lw=0.9):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.setFillColor(fill); c.setStrokeColor(INK); c.setLineWidth(lw); c.drawPath(p, stroke=1, fill=1)

def cubes(c, ox, oy, s, cells, col):
    """kubus satuan; cells = (x, y, z), y = ke belakang. Urutan gambar: belakang ke depan, bawah ke atas, kiri ke kanan."""
    front, top, side = light(col, 0.15), light(col, 0.55), shade(col, 0.8)
    for (x, y, z) in sorted(cells, key=lambda t: (-t[1], t[2], t[0])):
        P = lambda a, b, cc: proj(ox, oy, s, a, b, cc)
        face(c, [P(x, y, z), P(x + 1, y, z), P(x + 1, y, z + 1), P(x, y, z + 1)], front)
        face(c, [P(x, y, z + 1), P(x + 1, y, z + 1), P(x + 1, y + 1, z + 1), P(x, y + 1, z + 1)], top)
        face(c, [P(x + 1, y, z), P(x + 1, y + 1, z), P(x + 1, y + 1, z + 1), P(x + 1, y, z + 1)], side)

def fit(x, y, w, h, nx, ny, nz, smax=40, pad=0):
    s = min((w - 2 * pad) / (nx + ny * DEP), (h - 2 * pad) / (nz + ny * DEP), smax)
    ow = s * (nx + ny * DEP); oh = s * (nz + ny * DEP)
    return x + (w - ow) / 2, y + (h - oh) / 2, s

def cubes_fit(c, x, y, w, h, cells, col, smax=34):
    nx = max(t[0] for t in cells) + 1; ny = max(t[1] for t in cells) + 1; nz = max(t[2] for t in cells) + 1
    ox, oy, s = fit(x, y, w, h, nx, ny, nz, smax)
    cubes(c, ox, oy, s, cells, col)

def full(p, l, t):
    return [(x, y, z) for x in range(p) for y in range(l) for z in range(t)]

def box3d(c, x, y, w, h, p, l, t, col, labs=None, smax=None, size=11.5):
    """balok padat, ukuran digambar sebanding; labs = (panjang, lebar, tinggi) ditulis di rusuk"""
    padl = 34 if labs else 4; padb = 18 if labs else 4; padr = 40 if labs else 4
    m = max(p, l, t)
    ox, oy, s = fit(x + padl, y + padb, w - padl - padr, h - padb - 6, p / m, l / m, t / m, smax or 999)
    P = lambda a, b, cc: proj(ox, oy, s, a / m, b / m, cc / m)
    face(c, [P(0, 0, 0), P(p, 0, 0), P(p, 0, t), P(0, 0, t)], light(col, 0.15), 1.2)
    face(c, [P(0, 0, t), P(p, 0, t), P(p, l, t), P(0, l, t)], light(col, 0.55), 1.2)
    face(c, [P(p, 0, 0), P(p, l, 0), P(p, l, t), P(p, 0, t)], shade(col, 0.8), 1.2)
    if labs:
        lp, ll, lt = labs
        a = P(0, 0, 0); b = P(p, 0, 0); text(c, (a[0] + b[0]) / 2, a[1] - 13, lp, size, 'CB', INK, 'c')
        d = P(0, 0, t); text(c, a[0] - 5, (a[1] + d[1]) / 2 - 4, lt, size, 'CB', INK, 'r')
        e = P(p, l, 0); text(c, (b[0] + e[0]) / 2 + 5, (b[1] + e[1]) / 2 - 6, ll, size, 'CB', INK)

BLUE2 = Color(0.30, 0.60, 0.93); ORANGE2 = Color(0.98, 0.60, 0.20); GREEN2 = Color(0.38, 0.72, 0.30); PURPLE2 = Color(0.60, 0.42, 0.85)
RED2 = Color(0.91, 0.40, 0.36); TEAL2 = Color(0.20, 0.70, 0.70)
COLS = [BLUE2, ORANGE2, GREEN2, PURPLE2, RED2, TEAL2]

# ================================================================ data
Z1_SHAPES = [
    full(3, 1, 2),
    full(2, 2, 2),
    [(0, 0, 0), (0, 0, 1), (0, 0, 2), (1, 0, 0), (1, 0, 1), (2, 0, 0)],
    full(3, 2, 1) + [(0, 1, 1)],
    full(4, 2, 1) + [(x, y, 1) for x in range(2) for y in range(2)],
    full(3, 3, 1) + [(x, y, 1) for x in range(2) for y in (1, 2)] + [(0, 2, 2)],
]
Z2_BOX = [(4, 3, 2), (5, 2, 3), (3, 3, 4), (6, 2, 2)]
Z3_BOX = [(8, 5, 4), (10, 6, 3), (12, 4, 5), (7, 7, 2), (15, 10, 6), (20, 8, 5)]
Z4_POW = [2, 3, 4, 5, 6, 10]
Z4_CUBE = [4, 7, 9, 12]
Z5_ROOT = [27, 125, 512, 1000, 343, 64]
Z5_MISS = [(120, 6, 5, None), (200, 10, None, 4), (180, None, 3, 5), (240, 8, 6, None)]
Z6_CONV = [('2 liter =', '[]', CM3, 2000), ('3.500 ' + CM3 + ' =', '[]', 'liter', '3,5'), ('1 m' + CUBE + ' =', '[]', 'liter', 1000),
           ('750 mL =', '[]', CM3, 750), ('4 dm' + CUBE + ' =', '[]', 'liter', 4), ('2,5 m' + CUBE + ' =', '[]', 'dm' + CUBE, 2500)]
Z6_AKU = (50, 30, 40)
Z7_BOX = [('A', 6, 4, 5), ('B', 5, 5, 5), ('C', 10, 3, 4)]
Z8_SHAPES = [(full(5, 3, 1) + [(x, y, z) for x in range(2) for y in range(3) for z in (1, 2)], (15, 12)),
             (full(4, 3, 2) + [(x, 2, 2) for x in range(4)], (24, 4))]

def vol(cells):
    return len(set(cells))

# ================================================================ blok khusus
def kartu_cubes(cells, col):
    return lambda c, x, y, w, h: cubes_fit(c, x + 14, y, w - 28, h, cells, col)

def kartu_box(p, l, t, col, labs, smax=None):
    return lambda c, x, y, w, h: box3d(c, x, y, w, h, p, l, t, col, labs, smax)

def blk_info(c, y, b, ybot):
    """kartu satuan volume: gambar kubus 10 cm di kiri, daftar hubungan satuan di kanan"""
    h = b['tinggi']
    card(c, M, y - h, W - 2 * M, h, fill=K.T['tint'], stroke=K.T['mid'])
    box3d(c, M + 6, y - h + 8, 170, h - 16, 10, 10, 10, Color(0.55, 0.78, 0.98), ('10 cm', '10 cm', '10 cm'))
    yy = y - 16
    for line in b['baris']:
        yy = para(c, line, M + 196, yy, W - 2 * M - 210, sty(12.5, 16.5)) - 6
    return y - h - 10

def blk_tabkosong(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    tw = sum(b['lebar']); x = (W - tw) / 2
    rows = [[str(i + 1)] + [''] * (len(b['kolom']) - 1) for i in range(b['baris'])]
    yb = table2(c, x, y, b['kolom'], rows, b['lebar'], b.get('rh', 32), 12, hh=26)
    return yb - 12

EXTRA.update(info=blk_info, tabkosong=blk_tabkosong)

L_SAT = ['Volume =', '[]', 'kubus satuan']

SHEETS = [
 dict(code='Z1', kind='KUBUS SATUAN', level='Kelas 5', title='Menghitung Kubus Satuan', sub='Volume adalah banyak kubus yang mengisi bangun',
      ayo='Volume adalah banyak kubus satuan yang mengisi sebuah bangun. Hitung semua kubus, termasuk kubus di bawah dan di belakang yang tidak terlihat.',
      blok=[dict(t='kartu', judul='Bagian A', sub='berapa kubus satuan pada setiap bangun?', kolom=3, tinggi=172, size=12.5, bw=40,
                 items=[(kartu_cubes(cl, COLS[i]), [['Volume =', '[]', 'kubus']]) for i, cl in enumerate(Z1_SHAPES)],
                 kunci=lettered([f'{vol(cl)} kubus' for cl in Z1_SHAPES])),
            dict(t='bs', judul='Bagian B', rows=[('Bangun a dan bangun c volumenya sama.', True), ('Bangun b volumenya paling besar.', False)]),
            dict(t='isian', judul='Bagian C', rows=[('Bangun yang volumenya paling besar adalah bangun', '', 'f'),
                                                    ('Selisih volume bangun e dan bangun d:', 'kubus', '5')], panjang=70)],
      tips='Setiap kubus pasti berdiri di atas kubus lain atau di atas lantai. Jadi pada bangun f, lapisan bawahnya penuh 3 \u00d7 3 = 9 kubus walaupun sebagian tertutup. Ajak anak menghitung per lapis dari bawah: 9 + 4 + 1 = 14. Bila ada balok mainan atau dadu, susun bangunnya dengan benda nyata.',
      amati='Anak menghitung kubus satuan per lapis, termasuk kubus yang tidak terlihat.'),
 dict(code='Z2', kind='KUBUS SATUAN', level='Kelas 5', title='Volume Balok dengan Lapisan', sub='Satu lapis dikali banyak lapis',
      ayo='Balok tersusun dari lapisan kubus yang sama. Hitung kubus di satu lapis (panjang \u00d7 lebar), lalu kalikan dengan banyak lapis.',
      blok=[dict(t='kartu', judul='Bagian A', kolom=2, tinggi=214, size=13, bw=40, lh=27,
                 items=[(kartu_cubes(full(p, l, t), COLS[i]), [['Satu lapis =', '[]', 'kubus'], ['Banyak lapis =', '[]'], L_SAT])
                        for i, (p, l, t) in enumerate(Z2_BOX)],
                 kunci=lettered([f'{p * l} \u00d7 {t} = {p * l * t} kubus' for p, l, t in Z2_BOX])),
            dict(t='isian', judul='Bagian B', rows=[('Kotak diisi 5 kubus memanjang, 4 kubus melebar, dan 3 lapis. Banyak kubus:', 'kubus', '60'),
                                                    ('Satu lapis berisi 8 kubus. Kotak penuh berisi 40 kubus. Banyak lapis:', 'lapis', '5')], panjang=60)],
      tips='Pada gambar a, lapisan bawah berisi 4 kubus memanjang dan 3 kubus ke belakang, jadi 4 \u00d7 3 = 12 kubus. Ada 2 lapis, jadi volumenya 12 \u00d7 2 = 24 kubus. Cara ini nanti menjadi rumus volume balok.',
      amati='Anak menghitung isi satu lapis dengan perkalian, lalu mengalikan dengan banyak lapis.'),
 dict(code='Z3', kind='VOLUME', level='Kelas 5', title='Rumus Volume Balok', sub='V = panjang \u00d7 lebar \u00d7 tinggi',
      ayo='Volume balok = panjang \u00d7 lebar \u00d7 tinggi. Jika ukurannya dalam cm, volumenya dalam cm\u00b3 (sentimeter kubik), yaitu banyak kubus bersisi 1 cm.',
      blok=[dict(t='kartu', judul='Bagian A', sub='hitung volume setiap balok', kolom=3, tinggi=180, size=12, bw=34, lh=26,
                 items=[(kartu_box(p, l, t, COLS[i], (f'{p} cm', f'{l} cm', f'{t} cm')), [['V =', '[]', TIMES, '[]', TIMES, '[]'], ['V =', '[]', CM3]])
                        for i, (p, l, t) in enumerate(Z3_BOX)],
                 kunci=lettered([f'{p} \u00d7 {l} \u00d7 {t} = {angka(p * l * t)} ' + CM3 for p, l, t in Z3_BOX])),
            dict(t='pg', judul='Bagian B', tanya='Balok mana yang volumenya paling besar?', opsi=['balok b', 'balok e', 'balok f'], ans=1),
            dict(t='isian', judul='Bagian C', rows=[('Selisih volume balok f dan balok e:', CM3, '100'), ('Balok 9 cm \u00d7 4 cm \u00d7 3 cm volumenya', CM3, '108')], panjang=70)],
      tips='Urutan perkalian boleh dibalik: 8 \u00d7 5 \u00d7 4 sama dengan 8 \u00d7 4 \u00d7 5. Cari pasangan yang mudah, misalnya 5 \u00d7 4 = 20, lalu 20 \u00d7 8 = 160. Ingatkan anak menulis satuan cm\u00b3, bukan cm.',
      amati='Anak memakai rumus p \u00d7 l \u00d7 t dan menulis satuan cm\u00b3.'),
 dict(code='Z4', kind='VOLUME', level='Kelas 5', title='Volume Kubus', sub='V = sisi \u00d7 sisi \u00d7 sisi',
      ayo='Semua rusuk kubus sama panjang. Volume kubus = s \u00d7 s \u00d7 s, ditulis s\u00b3 dan dibaca s pangkat tiga. Contoh: 3\u00b3 = 3 \u00d7 3 \u00d7 3 = 27.',
      blok=[dict(t='deret', judul='Bagian A', sub='bilangan pangkat tiga', kolom=3, tinggi_baris=40, bw=56,
                 items=[[f'{n}{CUBE} =', '[]'] for n in Z4_POW], kunci=numbered([angka(n ** 3) for n in Z4_POW])),
            dict(t='kartu', judul='Bagian B', sub='hitung volume kubus', kolom=2, tinggi=150, size=12.5, bw=60, lh=28,
                 items=[(kartu_box(s, s, s, COLS[i + 1], (f'{s} cm', f'{s} cm', f'{s} cm')), [['V =', '[]', CM3]]) for i, s in enumerate(Z4_CUBE)],
                 kunci=lettered([f'{s}{CUBE} = {angka(s ** 3)} ' + CM3 for s in Z4_CUBE])),
            dict(t='bs', judul='Bagian C', rows=[('Kubus bersisi 2 cm volumenya 6 ' + CM3 + '.', False), ('Volume kubus bersisi 10 cm adalah 1.000 ' + CM3 + '.', True),
                                                ('5\u00b3 sama dengan 5 \u00d7 3.', False)])],
      tips='Kesalahan yang sering terjadi: 2\u00b3 dihitung 2 \u00d7 3 = 6. Pangkat tiga berarti bilangan itu dikalikan dengan dirinya sendiri tiga kali: 2 \u00d7 2 \u00d7 2 = 8. Untuk 12\u00b3, hitung 12 \u00d7 12 = 144 dulu, lalu 144 \u00d7 12 = 1.728.',
      amati='Anak menghitung bilangan pangkat tiga dan volume kubus dengan tepat.'),
 dict(code='Z5', kind='VOLUME', level='Kelas 6', title='Mencari Ukuran yang Hilang', sub='Dari volume ke sisi, panjang, lebar, atau tinggi',
      ayo='Jika volume balok dan dua ukurannya diketahui, bagi volume dengan hasil kali dua ukuran itu. Untuk kubus, cari bilangan yang jika dipangkatkan tiga hasilnya sama dengan volume.',
      blok=[dict(t='deret', judul='Bagian A', sub='bilangan berapa? (akar pangkat tiga)', kolom=3, tinggi_baris=46, bw=44,
                 items=[['[]', CUBE + ' =', angka(v)] for v in Z5_ROOT], kunci=numbered([str(round(v ** (1 / 3))) for v in Z5_ROOT])),
            dict(t='tab', judul='Bagian B', sub='lengkapi ukuran balok yang hilang', kolom=['Volume (' + CM3 + ')', 'Panjang (cm)', 'Lebar (cm)', 'Tinggi (cm)'],
                 rows=[[str(v), *(None if d is None else str(d) for d in (p, l, t))] for v, p, l, t in Z5_MISS], lebar=[120, 110, 110, 110], rh=36,
                 kunci=numbered([str(v // math.prod(d for d in (p, l, t) if d)) for v, p, l, t in Z5_MISS])),
            dict(t='isian', judul='Bagian C', rows=[('Panjang sisi kubus yang volumenya 216 ' + CM3 + ':', 'cm', '6'),
                                                    ('Tinggi balok bervolume 300 ' + CM3 + ' dengan alas 10 cm \u00d7 6 cm:', 'cm', '5'),
                                                    ('Kubus bervolume 1.000 ' + CM3 + '. Luas satu sisinya:', 'cm\u00b2', '100')], panjang=60)],
      tips='Hafalkan kubus bilangan 1 sampai 10 (1, 8, 27, 64, 125, 216, 343, 512, 729, 1.000) supaya akar pangkat tiga mudah dicari. Angka satuan juga membantu: 343 berakhiran 3, jadi sisinya berakhiran 7. Untuk balok, 120 : (6 \u00d7 5) = 120 : 30 = 4.',
      amati='Anak mencari sisi kubus dari volumenya dan ukuran balok yang hilang dengan pembagian.'),
 dict(code='Z6', kind='SATUAN VOLUME', level='Kelas 5-6', title='Satuan Volume dan Liter', sub='cm\u00b3, dm\u00b3, m\u00b3, liter, dan mililiter',
      ayo='Kubus bersisi 10 cm volumenya 1.000 cm\u00b3. Isi kubus ini tepat 1 liter. Jadi 1 liter = 1 dm\u00b3 = 1.000 cm\u00b3.',
      blok=[dict(t='info', tinggi=150, baris=['<b>1 liter = 1 dm\u00b3 = 1.000 cm\u00b3</b>', '<b>1 cm\u00b3 = 1 mL</b> (mililiter)', '<b>1 m\u00b3 = 1.000 dm\u00b3 = 1.000 liter</b>',
                                                 'Kubus bersisi 10 cm = 1 dm. Volumenya 10 \u00d7 10 \u00d7 10 = 1.000 cm\u00b3.']),
            dict(t='deret', judul='Bagian A', sub='ubah satuannya', kolom=2, tinggi_baris=36, bw=64,
                 items=[[a, b, u] for a, b, u, _ in Z6_CONV], kunci=numbered([angka(v) + ' ' + u for _, _, u, v in Z6_CONV])),
            dict(t='isian', judul='Bagian B', rows=[('Akuarium 50 cm \u00d7 30 cm \u00d7 40 cm. Volumenya:', CM3, '60.000'), ('Jika penuh, akuarium itu berisi air sebanyak', 'liter', '60')], panjang=80),
            dict(t='pg', judul='Bagian C', tanya='Wadah berbentuk kubus mana yang dapat menampung tepat 1 liter air?', opsi=['sisi 1 cm', 'sisi 10 cm', 'sisi 100 cm'], ans=1)],
      tips='Pakai botol air mineral 1,5 liter atau kotak susu 1 liter untuk menunjukkan ukuran 1 liter. Untuk mengubah cm\u00b3 ke liter, bagi dengan 1.000: 60.000 cm\u00b3 = 60 liter. Untuk m\u00b3 ke liter, kalikan dengan 1.000.',
      amati='Anak mengubah satuan volume dan liter, dan menghitung isi wadah dalam liter.'),
 dict(code='Z7', kind='VOLUME', level='Kelas 6', title='Membandingkan Volume', sub='Hitung dulu, baru bandingkan',
      ayo='Kotak yang tampak paling panjang belum tentu volumenya paling besar. Hitung volume setiap kotak dulu, lalu bandingkan.',
      blok=[dict(t='kartu', judul='Bagian A', kolom=3, tinggi=184, size=12, bw=56, lh=28, abjad=False, huruf=False,
                 items=[(kartu_box(p, l, t, COLS[i + 3], (f'{p} cm', f'{l} cm', f'{t} cm')), [['Kotak ' + n + ':', '[]', CM3]]) for i, (n, p, l, t) in enumerate(Z7_BOX)],
                 kunci=', '.join(f'kotak {n} {angka(p * l * t)} ' + CM3 for n, p, l, t in Z7_BOX)),
            dict(t='isian', judul='Bagian B', rows=[('Kotak yang volumenya paling besar adalah kotak', '', 'B'),
                                                    ('Selisih volume kotak B dan kotak A:', CM3, '5')], panjang=70),
            dict(t='bs', judul='Bagian C', rows=[('Volume kotak A sama dengan volume kotak C.', True), ('Kotak C paling panjang, jadi volumenya paling besar.', False)]),
            dict(t='pg', judul='Bagian D', tanya='Kubus besar bersisi 4 cm dan kubus kecil bersisi 2 cm. Volume kubus besar berapa kali volume kubus kecil?',
                 opsi=['2 kali', '4 kali', '8 kali'], ans=2),
            dict(t='isian', judul='Bagian E', rows=[('Kubus bersisi 2 cm dimasukkan ke kotak 8 cm \u00d7 6 cm \u00d7 4 cm. Banyaknya:', 'kubus', '24')], panjang=50)],
      tips='Bagian D sering dijawab 2 kali karena sisinya 2 kali. Ajak anak menghitung: 4\u00b3 = 64 dan 2\u00b3 = 8, jadi 64 : 8 = 8 kali. Untuk Bagian E, hitung berapa kubus memanjang (8 : 2 = 4), melebar (6 : 2 = 3), dan ke atas (4 : 2 = 2), lalu kalikan.',
      amati='Anak membandingkan volume dengan menghitung, bukan hanya melihat bentuknya.'),
 dict(code='Z8', kind='VOLUME', level='Kelas 6', title='Volume Bangun Gabungan', sub='Pecah menjadi dua balok',
      ayo='Bangun gabungan bisa dipecah menjadi dua balok. Hitung volume setiap balok, lalu jumlahkan.',
      blok=[dict(t='kartu', judul='Bagian A', sub='setiap kubus bersisi 1 cm', kolom=2, tinggi=236, size=13, bw=44, lh=30,
                 items=[(kartu_cubes(cl, COLS[i * 2 + 1]), [['[]', '+', '[]', '=', '[]', CM3]]) for i, (cl, _) in enumerate(Z8_SHAPES)],
                 kunci=lettered([f'{a} + {b} = {a + b} ' + CM3 for _, (a, b) in Z8_SHAPES])),
            dict(t='soal', judul='Bagian B', rows=[('Anak tangga semen terdiri atas dua balok. Balok bawah 80 cm \u00d7 40 cm \u00d7 20 cm. Balok atas 40 cm \u00d7 40 cm \u00d7 20 cm. Berapa volume semennya?', '96.000', CM3),
                                                   ('Rak buku berbentuk dua balok bertumpuk. Bawah 100 cm \u00d7 40 cm \u00d7 50 cm, atas 60 cm \u00d7 40 cm \u00d7 50 cm. Berapa volume rak itu?', '320.000', CM3)])],
      tips='Pada bangun a, lapisan bawah adalah balok 5 \u00d7 3 \u00d7 1 = 15 kubus. Di atasnya ada balok 2 \u00d7 3 \u00d7 2 = 12 kubus. Jumlahnya 27. Cara memecah boleh berbeda, asalkan tidak ada kubus yang dihitung dua kali.',
      amati='Anak memecah bangun gabungan menjadi dua balok dan menjumlahkan volumenya.'),
 dict(code='Z9', kind='PROYEK', level='Kelas 5-6', title='Volume Benda di Rumah', sub='Mengukur kotak sungguhan',
      ayo='Cari 4 benda berbentuk balok atau kubus di rumah, misalnya kotak susu, kotak pensil, kardus, atau kotak tisu. Tebak dulu mana yang paling besar, lalu ukur dan hitung.',
      blok=[dict(t='garis', judul='Langkah 1', sub='tebak dulu', label=['Benda yang menurutku volumenya paling besar:'], tinggi=46),
            dict(t='tabkosong', judul='Langkah 2', sub='ukur dengan penggaris (bulatkan ke cm terdekat), lalu hitung', kolom=['No', 'Nama benda', 'Panjang', 'Lebar', 'Tinggi', 'Volume (' + CM3 + ')'],
                 lebar=[34, 150, 74, 74, 74, 112], baris=4, rh=38),
            dict(t='garis', judul='Langkah 3', sub='kesimpulan', label=['Benda yang volumenya paling besar:', 'Apakah tebakanku benar?', 'Yang kupelajari:'])],
      tips='Bantu anak mengukur dari ujung ke ujung dan membulatkan ke sentimeter terdekat supaya hitungannya tidak terlalu rumit. Pada kotak susu biasanya tertulis isinya, misalnya 200 mL. Bandingkan dengan volume yang dihitung anak; hasilnya sedikit lebih besar karena tebal kemasan dan ruang kosong.',
      amati='Anak mengukur panjang, lebar, dan tinggi benda nyata, menghitung volumenya, dan membandingkan dengan tebakannya.'),
 dict(code='Z10', kind='SOAL CERITA', level='Kelas 6', title='Soal Cerita Volume', sub='Bak mandi, akuarium, kardus, dan kolam',
      ayo='Baca soal dengan teliti. Tulis ukuran yang diketahui, pilih rumus kubus atau balok, lalu perhatikan satuan yang ditanyakan.',
      blok=[dict(t='soal', rows=[])],
      tips='Soal 1, 2, dan 4 meminta jawaban dalam liter: hitung volume dalam cm\u00b3 atau m\u00b3 dulu, lalu ubah. Soal 3 dapat dihitung dengan membagi volume kardus dengan volume satu kotak sabun, atau dengan menghitung banyak kotak memanjang, melebar, dan ke atas (4 \u00d7 6 \u00d7 5).',
      amati='Anak memilih rumus yang tepat dan menjawab dengan satuan yang diminta.'),
]

Z10_SOAL = [('Bak mandi berbentuk kubus dengan panjang rusuk 80 cm. Berapa liter air yang dapat ditampung bak itu jika penuh?', angka(80 ** 3 // 1000), 'liter'),
            ('Akuarium berukuran 60 cm \u00d7 30 cm \u00d7 40 cm diisi air setengahnya. Berapa liter air di akuarium?', angka(60 * 30 * 40 // 2 // 1000), 'liter'),
            ('Kardus berukuran 40 cm \u00d7 30 cm \u00d7 20 cm diisi kotak sabun berukuran 10 cm \u00d7 5 cm \u00d7 4 cm. Berapa kotak sabun yang muat?', angka((40 // 10) * (30 // 5) * (20 // 4)), 'kotak'),
            ('Kolam ikan berbentuk balok berukuran 5 m \u00d7 3 m \u00d7 1 m. Berapa liter air untuk mengisi penuh kolam itu?', angka(5 * 3 * 1 * 1000), 'liter'),
            ('Volume sebuah balok 360 ' + CM3 + '. Panjangnya 12 cm dan lebarnya 5 cm. Berapa tinggi balok itu?', angka(360 // (12 * 5)), 'cm'),
            ('Kardus A berbentuk kubus bersisi 30 cm. Kardus B berukuran 40 cm \u00d7 25 cm \u00d7 25 cm. Berapa selisih volume kedua kardus?', angka(30 ** 3 - 40 * 25 * 25), CM3)]
SHEETS[-1]['blok'][0]['rows'] = Z10_SOAL
for s in SHEETS: s['fn'] = sheet_fn

# ================================================================ pemeriksaan
def cek():
    v1 = [vol(cl) for cl in Z1_SHAPES]
    assert v1 == [6, 8, 6, 7, 12, 14]
    for cl in Z1_SHAPES + [cl for cl, _ in Z8_SHAPES]:
        assert len(cl) == len(set(cl))
        for (x, y, z) in cl: assert z == 0 or (x, y, z - 1) in cl      # setiap kubus berdiri di atas kubus lain
    assert v1[0] == v1[2] and max(v1) != v1[1] and v1.index(max(v1)) == 5 and v1[4] - v1[3] == 5
    assert [p * l * t for p, l, t in Z2_BOX] == [24, 30, 36, 24] and 5 * 4 * 3 == 60 and 40 // 8 == 5
    v3 = [p * l * t for p, l, t in Z3_BOX]
    assert v3 == [160, 180, 240, 98, 900, 800] and v3.index(max(v3)) == 4 and v3[4] - v3[5] == 100 and 9 * 4 * 3 == 108
    assert [n ** 3 for n in Z4_POW] == [8, 27, 64, 125, 216, 1000] and [s ** 3 for s in Z4_CUBE] == [64, 343, 729, 1728]
    assert 2 ** 3 != 6 and 10 ** 3 == 1000 and 5 ** 3 != 15
    for v in Z5_ROOT: assert round(v ** (1 / 3)) ** 3 == v
    for v, p, l, t in Z5_MISS:
        known = [d for d in (p, l, t) if d]; assert len(known) == 2 and v % math.prod(known) == 0
    assert [v // math.prod(d for d in (p, l, t) if d) for v, p, l, t in Z5_MISS] == [4, 5, 12, 5]
    assert 6 ** 3 == 216 and 300 // 60 == 5 and 10 * 10 == 100
    assert [2 * 1000, '3,5', 1 * 1000, 750, 4, 2500] == [v for *_, v in Z6_CONV] and 3500 / 1000 == 3.5
    assert math.prod(Z6_AKU) == 60000 and math.prod(Z6_AKU) // 1000 == 60
    v7 = {n: p * l * t for n, p, l, t in Z7_BOX}
    assert v7 == {'A': 120, 'B': 125, 'C': 120} and max(v7, key=v7.get) == 'B' and v7['B'] - v7['A'] == 5
    assert max(Z7_BOX, key=lambda r: r[1])[0] == 'C' and 4 ** 3 // 2 ** 3 == 8 and (8 // 2) * (6 // 2) * (4 // 2) == 24
    for cl, (a, b) in Z8_SHAPES: assert vol(cl) == a + b
    assert 80 * 40 * 20 + 40 * 40 * 20 == 96000 and 100 * 40 * 50 + 60 * 40 * 50 == 320000
    assert [a for _, a, _ in Z10_SOAL] == ['512', '36', '120', '15.000', '6', '2.000']
    assert 40 * 30 * 20 // (10 * 5 * 4) == 120 and 40 % 10 == 0 and 30 % 5 == 0 and 20 % 4 == 0
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    return True

def build_cover(c):
    K.T = K.themes['VOLUME']
    band = 320
    c.setFillColor(Color(0.12, 0.25, 0.45)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Volume Kubus', 44, 'CB', white)
    text(c, M + 4, H - 158, 'dan Balok', 44, 'CB', white)
    text(c, M + 4, H - 190, 'Kubus satuan, rumus volume, dan liter', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  kelas 5-6  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.74, 0.86, 1.0))
    c.setFillColor(white); c.roundRect(W - M - 200, H - band + 24, 200, 230, 10, stroke=0, fill=1)
    cubes_fit(c, W - M - 190, H - band + 60, 180, 180, full(4, 3, 3), ORANGE2, smax=34)
    text(c, W - M - 100, H - band + 40, '4 \u00d7 3 \u00d7 3 = 36 kubus', 14, 'CB', INK, 'c')
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Z1-Z4 untuk kelas 5: menghitung kubus satuan, lapisan, rumus volume balok, dan volume kubus.<br/>'
            '2. Z5-Z8 untuk kelas 6: ukuran yang hilang, satuan volume dan liter, membandingkan, dan bangun gabungan.<br/>'
            '3. Z9 adalah proyek mengukur benda di rumah (siapkan penggaris). Z10 berisi soal cerita.<br/>'
            '4. Satu lembar sekitar 20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi pengukuran volume untuk kelas 5-6: kubus satuan, volume kubus dan balok, satuan volume dan liter, serta bangun gabungan. '
            'Seri ini melanjutkan seri Bangun Datar dan Bangun Ruang yang membahas nama, sisi, dan jaring-jaring. Semua jawaban diperiksa dengan program sebelum lembar ini dibuat.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    SHEETS[0]['_key'] = key_text_for(SHEETS, {'Z9': 'Sesuai benda yang diukur anak. Periksa: volume = panjang \u00d7 lebar \u00d7 tinggi, dengan satuan cm\u00b3'})
    build_all(sys.argv[1], SHEETS, 'Volume Kubus dan Balok SD', 'Volume-Kubus-dan-Balok', build_cover)
