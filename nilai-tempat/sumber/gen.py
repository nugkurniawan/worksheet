# -*- coding: utf-8 -*-
# deswara.id/worksheet: Nilai Tempat sampai Ribuan, kelas 2-3 SD (NT1-NT10).
# NT1 mengulang puluhan dan satuan (bilangan sampai 100, fase A). NT2-NT10 bilangan cacah sampai 10.000 (fase B Matematika Kurikulum Merdeka):
# membaca, menulis, nilai tempat, bentuk panjang, membandingkan, mengurutkan, pola, dan uang dengan ribuan sebagai satuan.
# Semua jawaban dihitung oleh program dan diperiksa oleh cek() sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok_umum import *

K.series = 'NILAI TEMPAT SAMPAI RIBUAN'
K.themes = {
 'PULUHAN':  dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'RATUSAN':  dict(main=Color(0.22, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'RIBUAN':   dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'MEMBANDINGKAN': dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'TEKA-TEKI': dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['PULUHAN']

# ================================================================ bilangan
SATU = ['nol', 'satu', 'dua', 'tiga', 'empat', 'lima', 'enam', 'tujuh', 'delapan', 'sembilan', 'sepuluh', 'sebelas']

def tb(n):
    """terbilang bahasa Indonesia untuk 1-9.999"""
    assert 0 < n < 10000
    def rest(p, r): return p + (' ' + tb(r) if r else '')
    if n < 12: return SATU[n]
    if n < 20: return SATU[n - 10] + ' belas'
    if n < 100: return rest(SATU[n // 10] + ' puluh', n % 10)
    if n < 200: return rest('seratus', n - 100)
    if n < 1000: return rest(SATU[n // 100] + ' ratus', n % 100)
    if n < 2000: return rest('seribu', n - 1000)
    return rest(SATU[n // 1000] + ' ribu', n % 1000)

def digits(n, k):
    s = str(n).rjust(k, '0'); return [int(ch) for ch in s]

def bentuk_panjang(n):
    s = str(n); L = len(s)
    return [int(ch) * 10 ** (L - 1 - i) for i, ch in enumerate(s) if ch != '0']

def bp_str(n):
    return ' + '.join(angka(v) for v in bentuk_panjang(n))

NAMA_TEMPAT = ['ribuan', 'ratusan', 'puluhan', 'satuan']

def nilai_angka(n, pos_from_right):
    return int(str(n)[::-1][pos_from_right]) * 10 ** pos_from_right

# ================================================================ gambar balok dienes
BLK = Color(0.98, 0.80, 0.35); BLK2 = Color(0.55, 0.80, 0.98); BLK3 = Color(0.62, 0.86, 0.60); BLK4 = Color(0.85, 0.72, 0.98)

def unit(c, x, y, q, col=BLK):
    c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(0.6); c.rect(x, y, q, q, stroke=1, fill=1)

def rod(c, x, y, q, col=BLK3):
    c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(0.6)
    for k in range(10): c.rect(x, y + k * q, q, q, stroke=1, fill=1)

def flat(c, x, y, q, col=BLK2):
    c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(0.4)
    c.rect(x, y, 10 * q, 10 * q, stroke=1, fill=1)
    for k in range(1, 10):
        c.line(x + k * q, y, x + k * q, y + 10 * q); c.line(x, y + k * q, x + 10 * q, y + k * q)
    c.setLineWidth(0.8); c.rect(x, y, 10 * q, 10 * q, stroke=1, fill=0)

def cube(c, x, y, q, col=BLK4):
    """kubus ribuan (gambar miring), kiri bawah sisi depan (x, y); lebar 10q + 4q"""
    s = 10 * q; d = 4 * q
    front = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
    top = [(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)]
    side = [(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)]
    c.setStrokeColor(INK); c.setLineWidth(0.4)
    for pts, f in [(front, col), (top, Color(0.93, 0.86, 1.0)), (side, Color(0.72, 0.58, 0.90))]:
        poly(c, pts, f)
    for k in range(1, 10):
        c.line(x + k * q, y, x + k * q, y + s); c.line(x, y + k * q, x + s, y + k * q)
        c.line(x + k * q, y + s, x + k * q + d, y + s + d); c.line(x + s, y + k * q, x + s + d, y + k * q + d)
    for t in range(1, 10):
        c.line(x + d * t / 10, y + s + d * t / 10, x + s + d * t / 10, y + s + d * t / 10)
        c.line(x + s + d * t / 10, y + d * t / 10, x + s + d * t / 10, y + s + d * t / 10)

def blocks_w(n, q):
    th, h, t, o = digits(n, 4)
    w = th * (14 * q + 6) + h * (10 * q + 5) + t * (q + 3) + ((o + 4) // 5) * (q + 2) + 8 * (sum(1 for v in (th, h, t, o) if v) - 1)
    return w

def blocks(c, n, x, y, w, h, qmax=7.0):
    th, hh, t, o = digits(n, 4)
    q = qmax
    while blocks_w(n, q) > w and q > 1.5: q -= 0.1
    if th: q = min(q, (h - 4) / 14)
    else: q = min(q, (h - 4) / 10)
    tw = blocks_w(n, q)
    xx = x + (w - tw) / 2; yb = y + (h - (14 if th else 10) * q) / 2
    for _ in range(th): cube(c, xx, yb, q); xx += 14 * q + 6
    if th and (hh or t or o): xx += 8
    for _ in range(hh): flat(c, xx, yb, q); xx += 10 * q + 5
    if hh and (t or o): xx += 8
    for _ in range(t): rod(c, xx, yb, q); xx += q + 3
    if t and o: xx += 8
    for k in range(o):
        col, row = divmod(k, 5)
        unit(c, xx + col * (q + 2), yb + row * (q + 2), q)

def uang(c, x, y, s, kind):
    """lembar Rp1.000 atau koin Rp100/Rp500; kiri bawah (x, y), tinggi s"""
    if kind == 1000:
        c.setFillColor(Color(0.82, 0.92, 0.80)); c.setStrokeColor(DGREEN); c.setLineWidth(1)
        c.roundRect(x, y, 1.9 * s, s, 3, stroke=1, fill=1)
        c.setStrokeColor(Color(0.55, 0.75, 0.55)); c.circle(x + 1.45 * s, y + s / 2, s * 0.3, stroke=1, fill=0)
        text(c, x + 0.62 * s, y + s / 2 - s * 0.16, '1.000', s * 0.42, 'CB', DGREEN, 'c')
        return 1.9 * s
    col = Color(0.90, 0.90, 0.92) if kind == 100 else Color(0.98, 0.86, 0.50)
    c.setFillColor(col); c.setStrokeColor(GRAY if kind == 100 else Color(0.80, 0.62, 0.20)); c.setLineWidth(1.2)
    c.circle(x + s / 2, y + s / 2, s / 2, stroke=1, fill=1)
    text(c, x + s / 2, y + s / 2 - s * 0.15, str(kind), s * 0.38, 'CB', INK, 'c')
    return s

# ================================================================ blok khusus
def blk_dienes(c, y, b, ybot):
    """kartu balok: b['nums'], b['toks'](n) baris token"""
    if b.get('judul'): y = blk_head(c, y, b['judul'], b.get('sub', ''))
    items = b['nums']; ncol = b.get('kolom', 2); gap = 10; ch = b['tinggi']
    cw = (W - 2 * M - (ncol - 1) * gap) / ncol
    for i, n in enumerate(items):
        r, q = divmod(i, ncol)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 15, yt - 15, 'abcdefgh'[i], r=10, size=12)
        lines = b['toks'](n, i == 0 and b.get('contoh'))
        ph = ch - len(lines) * 28 - 10
        blocks(c, n, x + 30, yt - ph - 2, cw - 40, ph - 8)
        for k, toks in enumerate(lines):
            cy = yt - ph - k * 28 - 14
            w_ = eqx_w(toks, 12.5, 26); eqx(c, x + (cw - w_) / 2, cy, toks, 12.5, 26)
    nrow = (len(items) + ncol - 1) // ncol
    return y - nrow * ch - (nrow - 1) * gap - 10

def blk_banding(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    pairs = b['pairs']; ncol = b.get('kolom', 3); cw = (W - 2 * M) / ncol; rh = 36
    for i, (p, q) in enumerate(pairs):
        r, k = divmod(i, ncol)
        cx = M + k * cw + cw / 2; cy = y - r * rh - 16
        toks = [angka(p), ('(' + sym(p, q) + ')') if i == 0 else '()', angka(q)]
        w_ = eqx_w(toks, 15); eqx(c, cx - w_ / 2, cy, toks, 15)
    return y - ((len(pairs) + ncol - 1) // ncol) * rh - 6

def blk_uang(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    items = b['items']; ncol = 2; gap = 10; ch = b['tinggi']; cw = (W - 2 * M - gap) / 2
    for i, (n1000, n500, n100) in enumerate(items):
        r, q = divmod(i, ncol)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 15, yt - 15, 'abcd'[i], r=10, size=12)
        s_ = 21; x0 = x + 32; yy = yt - 8 - s_
        for k in range(n1000):
            rr, cc = divmod(k, 4)
            uang(c, x0 + cc * (1.9 * s_ + 6), yy - rr * (s_ + 6), s_, 1000)
        yy -= ((n1000 + 3) // 4) * (s_ + 6)
        coins = [500] * n500 + [100] * n100
        for k, v in enumerate(coins):
            rr, cc = divmod(k, 7)
            uang(c, x0 + cc * (s_ + 5), yy - rr * (s_ + 5), s_, v)
        eqx(c, x + cw - 150, yt - ch + 18, ['Jumlah: Rp', '[]'], 12.5, 70)
    nrow = (len(items) + 1) // 2
    return y - nrow * ch - (nrow - 1) * gap - 10

def blk_teka(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    rows = b['rows']; gap = 8; cw = (W - 2 * M - gap) / 2
    nr = (len(rows) + 1) // 2; ch = (y - ybot - (nr - 1) * gap) / nr
    for i, (t, _) in enumerate(rows):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, K.T['tint'], K.T['mid'])
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=10, size=12)
        para(c, t, x + 32, yt - 8, cw - 42, sty(11.5, 14))
        eqx(c, x + cw - 126, yt - ch + 16, ['Aku', '[]'], 13, 72, 22)
    return ybot

EXTRA.update(dienes=blk_dienes, banding=blk_banding, uang=blk_uang, teka=blk_teka)

def sym(p, q): return '>' if p > q else '<' if p < q else '='

def place_table(nums, cols):
    """baris pertama contoh, baris lain kotak kosong"""
    rows = []
    for i, n in enumerate(nums):
        d = digits(n, len(cols))
        rows.append([angka(n)] + ([str(v) for v in d] if i == 0 else [None] * len(cols)))
    return rows

# ================================================================ data
NT1_A = [46, 70, 83, 19]
NT1_B = [57, 92, 30, 68]
NT1_C = [(64, 1), (38, 0), (95, 1), (71, 0)]
NT1_D = [(30, 8), (50, 4), (70, 1), (20, 6)]
NT2_A = [243, 315, 402, 160]
NT2_C = [(5, 0, 8), (2, 6, 0), (9, 1, 1)]
NT3_T = [528, 306, 790, 941, 115]
NT3_N = [(528, 2), (306, 2), (790, 1), (941, 0)]
NT3_BP = [638, 407, 251, 960]
NT3_R = [(300, 50, 2), (800, 0, 9), (100, 70, 0), (600, 10, 4)]
NT4_TULIS = [235, 407, 610, 118, 999]
NT4_BACA = [426, 711, 105, 940, 380]
NT5_A = [1243, 2031, 3102, 1106]
NT6_T = [4271, 3045, 7608, 5200, 9013]
NT6_N = [(4271, 3), (3045, 1), (7608, 2), (9013, 0)]
NT6_BP = [3045, 7608, 5200, 6391]
NT6_R = [(4000, 300, 60, 2), (9000, 0, 80, 1), (2000, 500, 0, 0), (7000, 0, 0, 5)]
NT7_TULIS = [1250, 3008, 6415, 9090, 2700]
NT7_BACA = [2017, 5600, 1111, 8030, 4909]
NT8_CMP = [(468, 486), (2307, 2370), (1000, 999), (5050, 5005), (3999, 4001), (7200, 7200), (812, 1208), (6140, 6104), (9009, 9090)]
NT8_URUT = [[715, 571, 157, 751], [3402, 3024, 3240, 3420], [2999, 9002, 2909, 9020]]
NT8_KARTU = [3, 8, 1, 5]
NT8_ANTARA = [(2398, 2400), (5999, 6001), (1009, 1011)]
NT9_T = [356, 2480, 4905, 7091, 1996]
NT9_POLA = [([2350, 2450, 2550], 100), ([6080, 6090, 6100], 10), ([1200, 2200, 3200], 1000), ([5040, 4940, 4840], -100), ([8075, 8065, 8055], -10)]
NT10_UANG = [(3, 0, 4), (5, 1, 2), (2, 1, 5), (6, 1, 4)]

def teka_solve(conds):
    return [n for n in range(1000, 10000) if conds(*digits(n, 4), n)]

NT10_TEKA = [
 ('Angka ribuanku 2, ratusanku 0, puluhanku 5, dan satuanku 7. Siapakah aku?', lambda a, b, c_, d, n: (a, b, c_, d) == (2, 0, 5, 7)),
 ('Aku punya 4 ribuan, 3 ratusan, dan 9 satuan. Aku tidak punya puluhan. Siapakah aku?', lambda a, b, c_, d, n: (a, b, c_, d) == (4, 3, 0, 9)),
 ('Aku 10 lebih banyak daripada 3.495. Siapakah aku?', lambda a, b, c_, d, n: n == 3495 + 10),
 ('Aku 100 lebih sedikit daripada 6.020. Siapakah aku?', lambda a, b, c_, d, n: n == 6020 - 100),
 ('Semua angkaku sama, dan jumlah keempat angkaku 20. Siapakah aku?', lambda a, b, c_, d, n: a == b == c_ == d and a + b + c_ + d == 20),
 ('Angka ribuanku 1. Setiap angka berikutnya dua kali angka di sebelah kirinya. Siapakah aku?',
  lambda a, b, c_, d, n: a == 1 and b == 2 * a and c_ == 2 * b and d == 2 * c_),
]

# ================================================================ token kartu
def tok_rps(n, ex):
    th, h, t, o = digits(n, 4)
    v = lambda d: f'[{d}]' if ex else '[]'
    if n >= 1000:
        return [[v(th), 'ribuan', v(h), 'ratusan'], [v(t), 'puluhan', v(o), 'satuan', '=', f'[{angka(n)}]' if ex else '[]']]
    if n >= 100:
        return [[v(h), 'ratusan', v(t), 'puluhan', v(o), 'satuan'], ['=', f'[{n}]' if ex else '[]']]
    return [[v(t), 'puluhan', v(o), 'satuan', '=', f'[{n}]' if ex else '[]']]

F_ = lambda xs: '; '.join(xs)

SHEETS = [
 dict(code='NT1', kind='PULUHAN', level='Kelas 2', title='Puluhan dan Satuan', sub='Mengulang nilai tempat bilangan sampai 100',
      ayo='Satu batang berisi 10 kotak kecil, jadi satu batang = 1 puluhan. Satu kotak kecil = 1 satuan.',
      blok=[dict(t='dienes', judul='Bagian A', sub='hitung batang dan kotak, lalu tulis bilangannya (a contoh)', nums=NT1_A, tinggi=112, toks=tok_rps, contoh=True,
                 kunci=lettered([f'{n // 10} puluhan {n % 10} satuan = {n}' for n in NT1_A])),
            dict(t='deret', judul='Bagian B', sub='pecah bilangan', kolom=2, tinggi_baris=34, size=13.5, bw=28,
                 items=[[f'{n} =', '[]', 'puluhan +', '[]', 'satuan'] for n in NT1_B], kunci=numbered([f'{n // 10} puluhan + {n % 10} satuan' for n in NT1_B])),
            dict(t='deret', judul='Bagian C', sub='berapa nilai angkanya?', kolom=2, tinggi_baris=34, size=13.5, bw=40,
                 items=[[f'Angka {str(n)[::-1][p]} pada {n} bernilai', '[]'] for n, p in NT1_C], kunci=numbered([str(nilai_angka(n, p)) for n, p in NT1_C])),
            dict(t='deret', judul='Bagian D', sub='tulis bilangannya', kolom=4, tinggi_baris=34, size=14, bw=40,
                 items=[[f'{a} + {b} =', '[]'] for a, b in NT1_D], kunci=numbered([str(a + b) for a, b in NT1_D]))],
      tips='Bagian A gambar d berisi 1 batang dan 9 kotak, yaitu 19 (bukan 91). Untuk Bagian C, minta anak menunjuk tempat angkanya dulu: angka 6 pada 64 ada di tempat puluhan, jadi nilainya 60.',
      amati='Anak menulis bilangan dua angka dari puluhan dan satuan, dan menyebut nilai setiap angkanya.'),
 dict(code='NT2', kind='RATUSAN', level='Kelas 2-3', title='Mengenal Ratusan', sub='Sepuluh puluhan sama dengan satu ratusan',
      ayo='Satu lembar persegi berisi 10 batang. Jadi 1 ratusan = 10 puluhan = 100 satuan.',
      blok=[dict(t='dienes', judul='Bagian A', sub='hitung lembar, batang, dan kotak (a contoh)', nums=NT2_A, tinggi=114, toks=tok_rps, contoh=True,
                 kunci=lettered([f'{n // 100} ratusan {n // 10 % 10} puluhan {n % 10} satuan = {n}' for n in NT2_A])),
            dict(t='isian', judul='Bagian B', rows=[('10 puluhan =', 'ratusan', '1'), ('1 ratusan =', 'satuan', '100'), ('300 = ', 'ratusan', '3'),
                                                    ('7 ratusan =', 'puluhan', '70'), ('Bilangan sesudah 199 adalah', '', '200')], panjang=60),
            dict(t='deret', judul='Bagian C', sub='tulis bilangannya', kolom=1, tinggi_baris=34, size=13.5, bw=56,
                 items=[[f'{h} ratusan + {t} puluhan + {o} satuan =', '[]'] for h, t, o in NT2_C], kunci=numbered([str(100 * h + 10 * t + o) for h, t, o in NT2_C]))],
      tips='Pada gambar c tidak ada batang, jadi angka puluhannya 0 dan bilangannya 402. Pada gambar d tidak ada kotak kecil, jadi angka satuannya 0: 160. Untuk 7 ratusan = 70 puluhan, ingat 1 ratusan = 10 puluhan.',
      amati='Anak tahu bahwa 10 puluhan = 1 ratusan dan menulis bilangan tiga angka, termasuk yang memakai angka 0.'),
 dict(code='NT3', kind='RATUSAN', level='Kelas 3', title='Nilai Tempat Tiga Angka', sub='Ratusan, puluhan, dan satuan',
      ayo='Pada 528, angka 5 ada di tempat ratusan (nilainya 500), angka 2 di puluhan (20), dan angka 8 di satuan (8). Jadi 528 = 500 + 20 + 8.',
      blok=[dict(t='tab', judul='Bagian A', sub='tulis angka di tempatnya (baris pertama contoh)', kolom=['Bilangan', 'Ratusan', 'Puluhan', 'Satuan'],
                 lebar=[110, 110, 110, 110], rows=place_table(NT3_T, ['r', 'p', 's'])[:], rh=28, kunci=F_([f'{n}: {"-".join(map(str, digits(n, 3)))}' for n in NT3_T[1:]])),
            dict(t='deret', judul='Bagian B', sub='nilai angka', kolom=2, tinggi_baris=32, size=13.5, bw=44,
                 items=[[f'Angka {str(n)[::-1][p]} pada {n} bernilai', '[]'] for n, p in NT3_N], kunci=numbered([str(nilai_angka(n, p)) for n, p in NT3_N])),
            dict(t='deret', judul='Bagian C', sub='bentuk panjang', kolom=2, tinggi_baris=34, size=13.5, bw=40,
                 items=[[f'{n} =', '[]', '+', '[]', '+', '[]'] for n in NT3_BP], kunci=numbered([bp_str(n) for n in NT3_BP])),
            dict(t='deret', judul='Bagian D', sub='tulis bilangannya', kolom=2, tinggi_baris=34, size=13.5, bw=50,
                 items=[[' + '.join(str(v) for v in r if v) + ' =', '[]'] for r in NT3_R], kunci=numbered([str(sum(r)) for r in NT3_R]))],
      tips='Pada 407 tidak ada puluhan, jadi bentuk panjangnya cukup 400 + 7. Kotak yang tidak perlu diisi boleh diisi 0 atau dicoret. Pada Bagian D, 800 + 9 ditulis 809, bukan 89.',
      amati='Anak menyebut nilai setiap angka bilangan tiga angka dan menulis bentuk panjangnya, termasuk bilangan yang punya angka 0.'),
 dict(code='NT4', kind='RATUSAN', level='Kelas 3', title='Membaca dan Menulis Ratusan', sub='Lambang bilangan dan nama bilangan tiga angka',
      ayo='Baca dari kiri: ratusan dulu, lalu puluhan dan satuan. Contoh: 235 dibaca dua ratus tiga puluh lima. Ingat: 100 dibaca seratus, 11 dibaca sebelas.',
      blok=[dict(t='garis', judul='Bagian A', sub='tulis nama bilangannya', tinggi=170, label=[f'{n} :' for n in NT4_TULIS]),
            dict(t='deret', judul='Bagian B', sub='tulis lambang bilangannya', kolom=1, tinggi_baris=32, size=13, bw=60, items=[[tb(n) + ' =', '[]'] for n in NT4_BACA],
                 kunci=numbered([str(n) for n in NT4_BACA])),
            dict(t='pg', judul='Bagian C', tanya='Lima ratus tiga ditulis ...', opsi=['530', '503', '5003'], ans=1),
            dict(t='pg', judul='Bagian D', tanya='Bilangan 118 dibaca ...', opsi=['seratus delapan belas', 'satu ratus delapan belas', 'seratus sebelas delapan'], ans=0)],
      tips='Kesalahan yang sering terjadi: lima ratus tiga ditulis 5003 atau 530. Pakai tabel nilai tempat: ratusan 5, puluhan 0, satuan 3. Ingatkan juga bahwa 100 dibaca seratus, bukan satu ratus.',
      amati='Anak membaca dan menulis bilangan tiga angka dengan benar, termasuk yang memakai angka 0, sebelas, dan seratus.'),
 dict(code='NT5', kind='RIBUAN', level='Kelas 3', title='Mengenal Ribuan', sub='Sepuluh ratusan sama dengan satu ribuan',
      ayo='Sepuluh lembar ratusan ditumpuk menjadi satu kubus. Jadi 1 ribuan = 10 ratusan = 1.000. Bilangan ribuan ditulis dengan titik: 1.243.',
      blok=[dict(t='dienes', judul='Bagian A', sub='hitung kubus, lembar, batang, dan kotak (a contoh)', nums=NT5_A, tinggi=170, toks=tok_rps, contoh=True,
                 kunci=lettered([f'{angka(n)}' for n in NT5_A])),
            dict(t='isian', judul='Bagian B', rows=[('10 ratusan =', 'ribuan', '1'), ('1 ribuan =', 'ratusan', '10'), ('6.000 =', 'ribuan', '6'),
                                                    ('Bilangan sesudah 999 adalah', '', '1.000')], panjang=60)],
      tips='Pada gambar b tidak ada lembar ratusan, jadi angka ratusannya 0: 2.031. Pada gambar c tidak ada batang, jadi angka puluhannya 0: 3.102. Kalau tidak punya balok, pakai kertas berpetak yang digunting.',
      amati='Anak tahu bahwa 10 ratusan = 1 ribuan dan menulis bilangan empat angka dengan titik ribuan.'),
 dict(code='NT6', kind='RIBUAN', level='Kelas 3', title='Nilai Tempat Empat Angka', sub='Ribuan, ratusan, puluhan, dan satuan',
      ayo='Pada 4.271, angka 4 bernilai 4.000, angka 2 bernilai 200, angka 7 bernilai 70, dan angka 1 bernilai 1. Jadi 4.271 = 4.000 + 200 + 70 + 1.',
      blok=[dict(t='tab', judul='Bagian A', sub='tulis angka di tempatnya (baris pertama contoh)', kolom=['Bilangan', 'Ribuan', 'Ratusan', 'Puluhan', 'Satuan'],
                 lebar=[100, 92, 92, 92, 92], rows=place_table(NT6_T, ['a', 'b', 'c', 'd']), rh=27, kunci=F_([f'{angka(n)}: {"-".join(map(str, digits(n, 4)))}' for n in NT6_T[1:]])),
            dict(t='deret', judul='Bagian B', sub='nilai angka', kolom=2, tinggi_baris=32, size=13.5, bw=50,
                 items=[[f'Angka {str(n)[::-1][p]} pada {angka(n)} bernilai', '[]'] for n, p in NT6_N], kunci=numbered([angka(nilai_angka(n, p)) for n, p in NT6_N])),
            dict(t='deret', judul='Bagian C', sub='bentuk panjang', kolom=1, tinggi_baris=32, size=13.5, bw=50,
                 items=[[f'{angka(n)} =', '[]', '+', '[]', '+', '[]', '+', '[]'] for n in NT6_BP], kunci=numbered([bp_str(n) for n in NT6_BP])),
            dict(t='deret', judul='Bagian D', sub='tulis bilangannya', kolom=2, tinggi_baris=32, size=13, bw=56,
                 items=[[' + '.join(angka(v) for v in r if v) + ' =', '[]'] for r in NT6_R], kunci=numbered([angka(sum(r)) for r in NT6_R]))],
      tips='Bilangan seperti 3.045 dan 5.200 punya angka 0. Angka 0 tetap ditulis supaya angka lain berada di tempat yang benar, tetapi tidak perlu ditulis di bentuk panjang. Kotak yang tidak perlu diisi boleh dicoret.',
      amati='Anak menyebut nilai setiap angka bilangan empat angka dan menyusun bilangan dari bentuk panjang.'),
 dict(code='NT7', kind='RIBUAN', level='Kelas 3', title='Membaca dan Menulis Ribuan', sub='Lambang bilangan dan nama bilangan empat angka',
      ayo='Baca dari kiri: ribuan, ratusan, puluhan, lalu satuan. Contoh: 1.250 dibaca seribu dua ratus lima puluh. Angka 0 tidak dibaca.',
      blok=[dict(t='garis', judul='Bagian A', sub='tulis nama bilangannya', tinggi=170, label=[f'{angka(n)} :' for n in NT7_TULIS]),
            dict(t='deret', judul='Bagian B', sub='tulis lambang bilangannya', kolom=1, tinggi_baris=31, size=13, bw=66, items=[[tb(n) + ' =', '[]'] for n in NT7_BACA],
                 kunci=numbered([angka(n) for n in NT7_BACA])),
            dict(t='pg', judul='Bagian C', tanya='Empat ribu empat ditulis ...', opsi=['4.400', '4.040', '4.004'], ans=2),
            dict(t='bs', judul='Bagian D', rows=[('2.700 dibaca dua ribu tujuh ratus.', True), ('1.111 dibaca satu ribu seratus sebelas.', False)])],
      tips='Untuk menulis empat ribu empat, buat empat kotak dulu (ribuan, ratusan, puluhan, satuan), isi angka 4 di ribuan dan satuan, lalu isi 0 di kotak yang kosong: 4.004. Ingat: 1.000 dibaca seribu.',
      amati='Anak membaca dan menulis bilangan empat angka, termasuk yang memakai angka 0 dan seribu.'),
 dict(code='NT8', kind='MEMBANDINGKAN', level='Kelas 3', title='Membandingkan dan Mengurutkan', sub='Lebih besar, lebih kecil, atau sama',
      ayo='Bilangan yang angkanya lebih banyak itu lebih besar. Jika banyak angkanya sama, bandingkan dari angka paling kiri.',
      blok=[dict(t='banding', judul='Bagian A', sub='isi lingkaran dengan >, <, atau = (yang pertama contoh)', pairs=NT8_CMP),
            dict(t='urut', judul='Bagian B', sub='urutkan dari yang terkecil', rows=[([angka(v) for v in r], sorted(r)) for r in NT8_URUT],
                 kunci=F_([', '.join(angka(v) for v in sorted(r)) for r in NT8_URUT])),
            dict(t='isian', judul='Bagian C', rows=[('Dari kartu angka 3, 8, 1, 5, bilangan terbesar:', '', ''), ('Dari kartu yang sama, bilangan terkecil:', '', '')], panjang=80),
            dict(t='pg', judul='Bagian D', tanya='Tinggi Gunung A 3.142 m, Gunung B 3.428 m, Gunung C 3.265 m. Gunung yang paling tinggi adalah ...', opsi=['Gunung A', 'Gunung B', 'Gunung C'], ans=1),
            dict(t='deret', judul='Bagian E', sub='tulis bilangan di antaranya', kolom=2, tinggi_baris=34, size=13.5, bw=56,
                 items=[[angka(a), '<', '[]', '<', angka(b)] for a, b in NT8_ANTARA], kunci=numbered([angka((a + b) // 2) for a, b in NT8_ANTARA]))],
      tips='Pada 812 dan 1.208, banyak angkanya berbeda, jadi 1.208 pasti lebih besar. Untuk Bagian C, setiap kartu hanya dipakai sekali: angka terbesar ditaruh di tempat ribuan untuk bilangan terbesar, angka terkecil di tempat ribuan untuk bilangan terkecil.',
      amati='Anak membandingkan dan mengurutkan bilangan sampai 10.000 dengan melihat banyak angka dan nilai tempatnya.'),
 dict(code='NT9', kind='MEMBANDINGKAN', level='Kelas 3', title='Lompat 10, 100, dan 1.000', sub='Lebih banyak, lebih sedikit, dan pola bilangan',
      ayo='Tambah 10 mengubah angka puluhan. Tambah 100 mengubah angka ratusan. Tambah 1.000 mengubah angka ribuan.',
      blok=[dict(t='tab', judul='Bagian A', sub='baris pertama contoh', kolom=['Bilangan', '10 lebih', '100 lebih', '1.000 lebih', '10 kurang'], lebar=[96, 92, 92, 96, 92],
                 rows=[[angka(n)] + ([angka(n + 10), angka(n + 100), angka(n + 1000), angka(n - 10)] if i == 0 else [None] * 4) for i, n in enumerate(NT9_T)], rh=25,
                 kunci=F_([f'{angka(n)}: {angka(n + 10)}, {angka(n + 100)}, {angka(n + 1000)}, {angka(n - 10)}' for n in NT9_T[1:]])),
            dict(t='deret', judul='Bagian B', sub='lanjutkan polanya', kolom=1, tinggi_baris=31, size=13.5, bw=58,
                 items=[[angka(a), ',', angka(b), ',', angka(c_), ',', '[]', ',', '[]'] for (a, b, c_), d in NT9_POLA],
                 kunci=numbered([f'{angka(p[2] + d)}, {angka(p[2] + 2 * d)} (lompat {"+" if d > 0 else MINUS}{angka(abs(d))})' for p, d in NT9_POLA])),
            dict(t='bs', judul='Bagian C', rows=[('100 lebih dari 2.950 adalah 3.050.', True), ('10 lebih dari 4.995 adalah 4.905.', False)]),
            dict(t='isian', judul='Bagian D', rows=[(f'10 lebih dari', 'adalah 7.000', '6.990'), (f'100 lebih dari', 'adalah 5.023', '4.923'), (f'1.000 kurang dari', 'adalah 2.468', '3.468')], panjang=70)],
      tips='Bilangan 1.996 dan 4.995 adalah jebakan: 1.996 + 10 = 2.006, karena 9 puluhan ditambah 1 puluhan menjadi 1 ratusan baru. Pola Bagian B nomor 4 dan 5 menurun, jadi bilangannya makin kecil.',
      amati='Anak menemukan bilangan 10, 100, dan 1.000 lebih banyak atau lebih sedikit, termasuk saat angkanya berganti tempat.'),
 dict(code='NT10', kind='TEKA-TEKI', level='Kelas 3', title='Uang dan Teka-teki Bilangan', sub='Ribuan sebagai satuan dan menebak bilangan',
      ayo='Satu lembar Rp1.000 sama dengan 10 koin Rp100. Hitung uang ribuan dulu, lalu ratusan.',
      blok=[dict(t='uang', judul='Bagian A', sub='berapa jumlah uangnya?', items=NT10_UANG, tinggi=118),
            dict(t='teka', judul='Bagian B', sub='siapakah aku? Tulis bilangannya', rows=[])],
      tips='Pada Bagian A, satu koin Rp500 sama dengan 5 koin Rp100. Pada Bagian B, buat empat kotak (ribuan, ratusan, puluhan, satuan) di kertas coretan, lalu isi satu per satu sesuai petunjuk.',
      amati='Anak menghitung jumlah uang dalam ribuan dan ratusan, dan memakai nilai tempat untuk menebak bilangan.'),
]

def uang_total(t): return t[0] * 1000 + t[1] * 500 + t[2] * 100
SHEETS[9]['blok'][0]['kunci'] = lettered([rp(uang_total(t)) for t in NT10_UANG])
TEKA_ANS = [teka_solve(f) for _, f in NT10_TEKA]
SHEETS[9]['blok'][1]['rows'] = [(t, a[0]) for (t, _), a in zip(NT10_TEKA, TEKA_ANS)]
SHEETS[9]['blok'][1]['kunci'] = numbered([angka(a[0]) for a in TEKA_ANS])
big = int(''.join(map(str, sorted(NT8_KARTU, reverse=True)))); small = int(''.join(map(str, sorted(NT8_KARTU))))
SHEETS[7]['blok'][2]['rows'] = [(r[0], r[1], a) for r, a in zip(SHEETS[7]['blok'][2]['rows'], [angka(big), angka(small)])]
for s in SHEETS: s['fn'] = sheet_fn

def key_extra():
    d = {}
    d['NT8'] = 'Bagian A: ' + ', '.join(f'{angka(p)} {sym(p, q)} {angka(q)}' for p, q in NT8_CMP)
    d['NT4'] = 'Bagian A: ' + '; '.join(f'{n} = {tb(n)}' for n in NT4_TULIS)
    d['NT7'] = 'Bagian A: ' + '; '.join(f'{angka(n)} = {tb(n)}' for n in NT7_TULIS)
    return d

# ================================================================ pemeriksaan
def cek():
    # terbilang dibandingkan dengan contoh yang sudah pasti
    known = {11: 'sebelas', 100: 'seratus', 105: 'seratus lima', 118: 'seratus delapan belas', 503: 'lima ratus tiga', 1000: 'seribu', 1111: 'seribu seratus sebelas',
             2017: 'dua ribu tujuh belas', 4004: 'empat ribu empat', 9090: 'sembilan ribu sembilan puluh', 1250: 'seribu dua ratus lima puluh', 2700: 'dua ribu tujuh ratus',
             610: 'enam ratus sepuluh', 940: 'sembilan ratus empat puluh', 8030: 'delapan ribu tiga puluh', 4909: 'empat ribu sembilan ratus sembilan'}
    for n, w in known.items(): assert tb(n) == w, (n, tb(n))
    # terbilang dapat dibaca balik dengan cara lain (urai kata) untuk semua 1-9999
    val = {w: i for i, w in enumerate(SATU)}
    def parse(s):
        t = s.split(); total = 0; cur = 0; i = 0
        while i < len(t):
            w = t[i]
            if w == 'seribu': total += 1000
            elif w == 'seratus': cur += 100
            elif w == 'sepuluh': cur += 10
            elif w == 'sebelas': cur += 11
            elif w in val:
                nx = t[i + 1] if i + 1 < len(t) else ''
                mult = {'ribu': 1000, 'ratus': 100, 'puluh': 10, 'belas': None}.get(nx)
                if nx == 'ribu': total += val[w] * 1000; i += 1
                elif nx == 'ratus': cur += val[w] * 100; i += 1
                elif nx == 'puluh': cur += val[w] * 10; i += 1
                elif nx == 'belas': cur += val[w] + 10; i += 1
                else: cur += val[w]
            else: raise ValueError(s)
            i += 1
        return total + cur
    for n in range(1, 10000): assert parse(tb(n)) == n, n
    assert all(len(a) == 1 for a in TEKA_ANS), TEKA_ANS
    assert [a[0] for a in TEKA_ANS] == [2057, 4309, 3505, 5920, 5555, 1248]
    assert [uang_total(t) for t in NT10_UANG] == [3400, 5700, 3000, 6900] and max(uang_total(t) for t in NT10_UANG) < 10000
    assert big == 8531 and small == 1358
    assert [(a + b) // 2 for a, b in NT8_ANTARA] == [2399, 6000, 1010] and 6990 + 10 == 7000 and 4923 + 100 == 5023 and 3468 - 1000 == 2468
    assert [sym(p, q) for p, q in NT8_CMP] == ['<', '<', '>', '>', '<', '=', '<', '>', '<']
    for r in NT8_URUT: assert len(set(r)) == 4
    assert NT9_T[-1] + 10 == 2006 and 2950 + 100 == 3050 and 4995 + 10 != 4905
    for p, d in NT9_POLA: assert p[1] - p[0] == d and p[2] - p[1] == d
    assert [sum(r) for r in NT3_R] == [352, 809, 170, 614] and [sum(r) for r in NT6_R] == [4362, 9081, 2500, 7005]
    assert bp_str(407) == '400 + 7' and bp_str(3045) == '3.000 + 40 + 5'
    for n in NT1_A + NT2_A + NT5_A: assert sum(bentuk_panjang(n)) == n
    assert tb(503) == 'lima ratus tiga' and tb(118) == 'seratus delapan belas' and tb(4004) == 'empat ribu empat' and tb(1111) != 'satu ribu seratus sebelas'
    assert max([n for n in NT9_T]) + 1000 < 10000 and max(max(r) for r in NT8_URUT) < 10000
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    return True

SHEETS[0]['_key'] = key_text_for(SHEETS, None)

def build_cover(c):
    K.T = K.themes['RATUSAN']
    band = 320
    c.setFillColor(Color(0.12, 0.25, 0.45)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Nilai Tempat', 44, 'CB', white)
    text(c, M + 4, H - 158, 'sampai Ribuan', 44, 'CB', white)
    text(c, M + 4, H - 190, 'Satuan, puluhan, ratusan, dan ribuan', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  kelas 2-3  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.74, 0.86, 1.0))
    c.setFillColor(white); c.roundRect(W - M - 210, H - band + 24, 210, 230, 10, stroke=0, fill=1)
    blocks(c, 1243, W - M - 200, H - band + 90, 190, 120, 5)
    text(c, W - M - 105, H - band + 52, '1.000 + 200 + 40 + 3', 13, 'CB', INK, 'c')
    text(c, W - M - 105, H - band + 34, '= 1.243', 15, 'CB', K.T['main'], 'c')
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. NT1-NT2 untuk kelas 2: puluhan, satuan, dan mengenal ratusan dengan gambar balok.<br/>'
            '2. NT3-NT7 untuk kelas 3: nilai tempat, bentuk panjang, membaca, dan menulis bilangan sampai 10.000.<br/>'
            '3. NT8-NT10 untuk kelas 3: membandingkan, mengurutkan, pola lompat 10, 100, 1.000, uang, dan teka-teki.<br/>'
            '4. Satu lembar sekitar 20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi bilangan cacah sampai 10.000 (membaca, menulis, nilai tempat, membandingkan, mengurutkan, komposisi dan dekomposisi, serta uang dengan ribuan sebagai satuan) '
            'termasuk Matematika fase B Kurikulum Merdeka. NT1 mengulang puluhan dan satuan dari fase A dengan gambar balok, berbeda dari lembar ikatan lidi di seri Penjumlahan dan Pengurangan SD. '
            'Semua jawaban diperiksa dengan program sebelum lembar ini dibuat.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    SHEETS[0]['_key'] = key_text_for(SHEETS, key_extra())
    build_all(sys.argv[1], SHEETS, 'Nilai Tempat sampai Ribuan', 'Nilai-Tempat-sampai-Ribuan', build_cover)
