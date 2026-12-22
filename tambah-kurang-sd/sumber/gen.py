# -*- coding: utf-8 -*-
# deswara.id/worksheet: Penjumlahan dan Pengurangan kelas 1-2 SD (A1-A10).
# Gambar dasar dari seri Calistung TK (gambar.py). Semua gambar dibuat sendiri dengan bentuk dasar reportlab.
# Semua jawaban diperiksa oleh cek() sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kerangka import *

K.series = 'PENJUMLAHAN DAN PENGURANGAN SD'
K.themes = {
 'PENJUMLAHAN': dict(main=Color(0.20, 0.56, 0.78), tint=Color(0.91, 0.96, 0.99), mid=Color(0.64, 0.84, 0.95)),
 'PENGURANGAN': dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
 'CAMPURAN':    dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'TANTANGAN':   dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
}
K.T = K.themes['PENJUMLAHAN']
NAVY = Color(0.10, 0.30, 0.42)
GOLD = Color(0.98, 0.78, 0.25)

# ================================================================ data (dicek di cek())
A1_EX = (3, 2, 'apel')
A1 = [(4, 3, 'ikan'), (2, 5, 'bunga'), (5, 4, 'balon'), (6, 3, 'tomat'), (4, 4, 'bintang')]
A1_B = [(2, 3), (4, 5), (6, 2), (3, 7), (5, 5), (1, 8), (7, 2), (0, 6), (3, 3), (2, 6), (4, 6), (9, 1)]

A2_EX = (4, 3)
A2 = [(6, 5), (9, 4), (12, 6)]                     # (mulai, banyak lompatan 1)
A2_B = [(8, 7), (11, 9)]
A2_C = [(9, 3), (8, 6), (7, 7), (13, 5), (15, 4), (6, 9)]

A3_EX = 6
A3_A = [7, 4, 9, 2, 5]
A3_B = [3, 8, 6, 1, 4, 7, 5, 9]                    # 10 = n + ?
A3_C_EX = (8, 5)
A3_C = [(9, 4), (7, 5), (8, 6), (9, 7)]

A4_EX = (7, 3, 'apel')
A4 = [(8, 2, 'balon'), (9, 4, 'ikan'), (6, 5, 'kue'), (10, 3, 'bunga'), (5, 2, 'tomat')]
A4_B = [(15, 4), (12, 5)]                          # (mulai, mundur)
A4_C = [(10, 6), (9, 4), (14, 3), (18, 8), (13, 5), (16, 9), (11, 7), (20, 10)]

A5_EX = (2, 3)
A5 = [(3, 5), (4, 0), (1, 8), (5, 2), (2, 7)]       # (ikat, lidi lepas)
A5_B = [64, 39, 70, 81, 15, 96]
A5_C = [(45, 54), (73, 37), ('6 puluhan', 60), (90, 89), (12, 21), (58, '5 puluhan 8 satuan')]

A6_EX = (36, 27)
A6_A = [(23, 14), (41, 35), (52, 26), (60, 29)]
A6_B = [(38, 25), (47, 36), (19, 19), (28, 44), (57, 35), (66, 16)]

A7_EX = (58, 23)
A7_A = [(47, 15), (69, 36), (86, 52), (98, 47), (75, 40), (64, 21), (39, 19), (88, 56)]
A7_B = [(76, 34), (59, 27)]

A8_EX = (52, 27)
A8 = [(41, 18), (60, 24), (73, 45), (85, 39), (92, 57), (34, 16), (50, 26), (81, 47)]

A9 = [
 ('Ada 8 burung di dahan. Lalu datang lagi 5 burung. Berapa burung di dahan sekarang?', 8 + 5, '8 + 5 = 13', 'burung', None),
 ('Rina membawa 15 permen. Ia memberikan 6 permen kepada adiknya. Berapa permen Rina sekarang?', 15 - 6, '15 \u2212 6 = 9', 'permen', None),
 ('Di rak ada 24 buku cerita dan 13 buku pelajaran. Berapa buku semuanya?', 24 + 13, '24 + 13 = 37', 'buku', 'buku'),
 ('Ayah memetik 36 tomat. Sebanyak 12 tomat diberikan kepada tetangga. Berapa tomat yang tersisa?', 36 - 12, '36 \u2212 12 = 24', 'tomat', 'tomat'),
 ('Kelas 2 punya 28 siswa. Hari ini 3 siswa tidak masuk karena sakit. Berapa siswa yang masuk?', 28 - 3, '28 \u2212 3 = 25', 'siswa', None),
 ('Di kandang ada 27 ayam dan 18 bebek. Berapa jumlah ayam dan bebek semuanya?', 27 + 18, '27 + 18 = 45', 'ekor', None),
 ('Pita punya 50 manik-manik. Sebanyak 23 manik-manik dipakai untuk membuat gelang. Berapa manik-manik yang belum dipakai?', 50 - 23, '50 \u2212 23 = 27', 'manik-manik', None),
 ('Di dalam bus ada 20 penumpang. Di halte, 6 orang turun, lalu 9 orang naik. Berapa penumpang di dalam bus sekarang?', 20 - 6 + 9, '20 \u2212 6 = 14, lalu 14 + 9 = 23', 'orang', None),
]

# piramida: (bawah kiri, tengah, kanan), kotak yang ditampilkan: kunci posisi
# posisi: 'a','b','c' (bawah), 'd'=a+b, 'e'=b+c (tengah), 'f'=d+e (atas)
A10_PYR = [((3, 5, 2), 'abc'), ((4, 2, 6), 'acd'), ((7, 1, 5), 'bdf')]
A10_CODE = [('H', 9, '+', 6), ('O', 17, '-', 9), ('R', 7, '+', 5), ('E', 20, '-', 4), ('B', 8, '+', 3), ('I', 14, '-', 7),
            ('S', 6, '+', 4), ('A', 19, '-', 5), ('K', 12, '+', 7), ('T', 13, '-', 10), ('U', 9, '+', 9), ('N', 11, '-', 9)]
A10_MSG = ['HORE', 'BISA']
A10_RIDDLE = [
 ('Kalau aku ditambah 5, hasilnya 12. Siapakah aku?', 7),
 ('Aku punya 3 puluhan dan 4 satuan. Siapakah aku?', 34),
 ('Aku 10 lebih banyak dari 25. Siapakah aku?', 35),
 ('Kalau aku dikurangi 8, hasilnya 10. Siapakah aku?', 18),
]

def pyr_vals(b):
    a, bb, cc = b
    return dict(a=a, b=bb, c=cc, d=a + bb, e=bb + cc, f=a + 2 * bb + cc)

def pyr_unique(b, shown):
    v = pyr_vals(b)
    sols = []
    for a in range(0, 31):
        for bb in range(0, 31):
            for cc in range(0, 31):
                w = pyr_vals((a, bb, cc))
                if all(w[k] == v[k] for k in shown): sols.append((a, bb, cc))
    return sols == [tuple(b)]

def calc(a, op, b):
    return a + b if op == '+' else a - b

def code_val(L):
    for (l, a, op, b) in A10_CODE:
        if l == L: return calc(a, op, b)
    raise KeyError(L)

def val(x):
    if isinstance(x, int): return x
    if x == '6 puluhan': return 60
    if x == '5 puluhan 8 satuan': return 58
    raise ValueError(x)

def sign(a, b):
    a, b = val(a), val(b)
    return '=' if a == b else ('>' if a > b else '<')

def carry(a, b): return (a % 10) + (b % 10) >= 10
def borrow(a, b): return (a % 10) < (b % 10)

def cek():
    for a, b, _ in [A1_EX] + A1: assert a + b <= 10 and a <= 6 and b <= 6
    for a, b in A1_B: assert a + b <= 10
    for s, k in [A2_EX] + A2 + A2_B: assert s + k <= 20
    for a, b in A2_C: assert 10 < a + b <= 20
    for n in [A3_EX] + A3_A + A3_B: assert 0 < n < 10
    assert len(set(A3_B)) == len(A3_B)
    for a, b in [A3_C_EX] + A3_C: assert a + b > 10 and a + b <= 20 and b > 10 - a
    for n, k, _ in [A4_EX] + A4: assert 0 < k < n <= 10
    for s, k in A4_B: assert s - k >= 0 and s <= 20
    for a, b in A4_C: assert 0 <= a - b and a <= 20
    for t, s in [A5_EX] + A5: assert t * 10 + s < 100
    for a, b in A5_C: sign(a, b)
    assert [sign(a, b) for a, b in A5_C] == ['<', '>', '=', '>', '<', '=']
    assert carry(*A6_EX) and sum(A6_EX) < 100
    for a, b in A6_A: assert not carry(a, b) and a + b < 100
    for a, b in A6_B: assert carry(a, b) and a + b < 100
    assert not borrow(*A7_EX)
    for a, b in A7_A + A7_B: assert not borrow(a, b) and a > b
    assert borrow(*A8_EX)
    for a, b in A8: assert borrow(a, b) and a > b
    exp = [13, 9, 37, 24, 25, 45, 27, 23]
    assert [t[1] for t in A9] == exp
    for body, ans, way, unit, _ in A9:
        assert int(way.split('=')[-1].strip()) == ans, way
    for b, shown in A10_PYR: assert pyr_unique(b, shown), (b, shown)
    vals = [calc(a, op, b) for (_, a, op, b) in A10_CODE]
    assert len(set(vals)) == len(vals) and min(vals) >= 0, vals
    for w in A10_MSG:
        for ch in w: code_val(ch)
    assert [x for x in range(0, 101) if x + 5 == 12] == [7]
    assert 3 * 10 + 4 == 34 and 25 + 10 == 35
    assert [x for x in range(0, 101) if x - 8 == 10] == [18]
    assert [t[1] for t in A10_RIDDLE] == [7, 34, 35, 18]
    return True

# ================================================================ A1 menambah dengan gambar
def two_groups(c, x, y, w, h, a, b, name):
    gw = min(96, (w - 30) / 2)
    x0 = x + (w - (2 * gw + 30)) / 2
    for i, n in enumerate((a, b)):
        gx = x0 + i * (gw + 30)
        plate(c, gx, y, gw, h)
        pic_group(c, name, n, gx + 3, y + 3, gw - 6, h - 6, maxcols=3, smax=22)
    text(c, x0 + gw + 15, y + h / 2 - 8, '+', 22, 'CB', K.T['main'], 'c')

def p_a1(c, sh, y, ybot):
    y = instr(c, y, 'Hitung gambar di setiap piring. Tulis angkanya, lalu jumlahkan.')
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 118
    for i, (a, b, name) in enumerate([A1_EX] + A1):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        ex = i == 0
        card(c, x, yt - ch, cw, ch, title='Contoh' if ex else None)
        if not ex: number_bubble(c, x + 18, yt - 18, str(i))
        two_groups(c, x + 34, yt - 74, cw - 46, 62, a, b, name)
        v = lambda s: '[' + (str(s) if ex else '') + ']'
        toks = [v(a), '+', v(b), '=', v(a + b)]
        eq(c, x + (cw - eq_w(toks, 15, 30, 25)) / 2, yt - ch + 20, toks, size=15, bw=30, bh=25)
    y -= 3 * (ch + 10) + 4
    section_label(c, M, y - 12, 'Bagian B', 'jumlahkan, boleh memakai jari atau gambar bulatan')
    y -= 30
    cw4 = (W - 2 * M) / 4
    for i, (a, b) in enumerate(A1_B):
        r, q = divmod(i, 4)
        eq(c, M + q * cw4 + 6, y - r * 38, [f'{a} + {b} =', '[]'], size=16, bw=34, bh=27)

# ================================================================ garis bilangan
def number_line(c, x0, x1, yb, top=20, start=None, k=0, back=False, blank=False):
    u = (x1 - x0) / top
    c.setStrokeColor(INK); c.setLineWidth(1.4); c.line(x0 - 6, yb, x1 + 6, yb)
    for i in range(top + 1):
        xx = x0 + i * u
        c.setLineWidth(1.2 if i % 5 == 0 else 0.8)
        c.line(xx, yb - (5 if i % 5 == 0 else 3), xx, yb + (5 if i % 5 == 0 else 3))
        text(c, xx, yb - 16, str(i), 9.5, 'CB' if i % 5 == 0 else 'C', INK, 'c')
    if start is None or blank: return
    T = K.T
    c.setFillColor(T['main']); c.circle(x0 + start * u, yb, 3.8, stroke=0, fill=1)
    c.setStrokeColor(T['main']); c.setLineWidth(1.6)
    d = -1 if back else 1
    for j in range(k):
        a = x0 + (start + d * j) * u; b = x0 + (start + d * (j + 1)) * u
        p = c.beginPath(); p.moveTo(a, yb + 3)
        p.curveTo(a + (b - a) * 0.2, yb + 15, b - (b - a) * 0.2, yb + 15, b, yb + 3)
        c.drawPath(p, stroke=1, fill=0)
        path(c, [(b, yb + 3), (b - d * 5, yb + 8), (b - d * 0.5, yb + 10)], T['main'], stroke=0)

def p_a2(c, sh, y, ybot):
    y = instr(c, y, 'Mulai dari titik biru. Hitung lompatannya ke kanan satu per satu. Di mana kamu berhenti?')
    ch = 80
    for i, (s, k) in enumerate([A2_EX] + A2):
        yt = y - i * (ch + 6)
        ex = i == 0
        card(c, M, yt - ch, W - 2 * M, ch, title='Contoh' if ex else None)
        if not ex: number_bubble(c, M + 18, yt - 18, str(i))
        number_line(c, M + 40, W - M - 22, yt - 32, 20, s, k)
        v = lambda t: '[' + (str(t) if ex else '') + ']'
        eq(c, M + 40, yt - ch + 14, ['Mulai dari', v(s), ', melompat', v(k), 'kali.   ', v(s), '+', v(k), '=', v(s + k)],
           size=11.5, bw=24, bh=19)
    y -= 4 * (ch + 6) + 2
    section_label(c, M, y - 12, 'Bagian B', 'gambar sendiri lompatannya, lalu tulis hasilnya')
    y -= 20
    bh = 54
    for i, (s, k) in enumerate(A2_B):
        yt = y - i * (bh + 6)
        card(c, M, yt - bh, W - 2 * M, bh)
        number_bubble(c, M + 18, yt - 18, str(4 + i))
        eq(c, M + 40, yt - 16, [f'{s} + {k} =', '[]'], size=13.5, bw=32, bh=22)
        number_line(c, M + 150, W - M - 22, yt - 26, 20)
    y -= 2 * (bh + 6) + 2
    section_label(c, M, y - 12, 'Bagian C', 'jumlahkan sampai 20')
    y -= 34
    cw6 = (W - 2 * M) / 6
    for i, (a, b) in enumerate(A2_C):
        eq(c, M + i * cw6 + 2, y, [f'{a} + {b} =', '[]'], size=13.5, bw=28, bh=24, gap=4)

# ================================================================ A3 pasangan bilangan 10
def ten_frame(c, x, y, n, s=19, fill=None):
    """kotak sepuluh 2 x 5, kiri bawah (x, y)"""
    T = K.T
    for k in range(10):
        r, q = divmod(k, 5)
        cx = x + q * s; cy = y + (1 - r) * s
        c.setStrokeColor(T['main']); c.setLineWidth(1); c.setFillColor(white); c.rect(cx, cy, s, s, stroke=1, fill=1)
        if k < n:
            c.setFillColor(fill or RED); c.setStrokeColor(INK); c.setLineWidth(0.8); c.circle(cx + s / 2, cy + s / 2, s * 0.34, stroke=1, fill=1)

def bond(c, cx, yt, top, left, right):
    """rumah angka: kotak atas berisi 'top', dua kotak bawah"""
    T = K.T
    c.setStrokeColor(T['mid']); c.setLineWidth(1.6)
    c.line(cx, yt - 14, cx - 24, yt - 42); c.line(cx, yt - 14, cx + 24, yt - 42)
    for (bx, by, v, main) in [(cx, yt - 14, top, True), (cx - 26, yt - 52, left, False), (cx + 26, yt - 52, right, False)]:
        c.setFillColor(T['main'] if main else white); c.setStrokeColor(T['main']); c.setLineWidth(1.3)
        c.circle(bx, by, 13, stroke=1, fill=1)
        if v is not None and v != '':
            text(c, bx, by - 5, str(v), 14, 'CB', white if main else INK, 'c')

def p_a3(c, sh, y, ybot):
    y = instr(c, y, 'Sepuluh kotak harus penuh. Hitung bulatan merahnya. Berapa lagi supaya jadi 10?')
    section_label(c, M, y - 12, 'Bagian A', 'kotak sepuluh')
    y -= 22
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3; ch = 96
    for i, n in enumerate([A3_EX] + A3_A):
        r, q = divmod(i, 3)
        x = M + q * (cw + gap); yt = y - r * (ch + 8)
        ex = i == 0
        card(c, x, yt - ch, cw, ch, title='Contoh' if ex else None)
        if not ex: number_bubble(c, x + 16, yt - 16, str(i), r=11, size=12)
        ten_frame(c, x + (cw - 95) / 2, yt - 52, n)
        v = lambda s: '[' + (str(s) if ex else '') + ']'
        toks = [v(n), '+', v(10 - n), '=', '10']
        eq(c, x + (cw - eq_w(toks, 13, 24, 20, 4)) / 2, yt - ch + 18, toks, size=13, bw=24, bh=20, gap=4)
    y -= 2 * (ch + 8) + 4
    section_label(c, M, y - 12, 'Bagian B', 'rumah angka 10: isi angka yang hilang')
    y -= 14
    cw4 = (W - 2 * M) / 4
    for i, n in enumerate(A3_B):
        r, q = divmod(i, 4)
        bond(c, M + cw4 * (q + 0.5), y - r * 72, 10, n, None)
    y -= 2 * 72 + 2
    section_label(c, M, y - 12, 'Bagian C', 'buat 10 dulu, baru tambahkan sisanya')
    y -= 22
    a, b = A3_C_EX
    eh = 44
    card(c, M, y - eh, W - 2 * M, eh, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    eq(c, M + 14, y - eh / 2, [f'{a} + {b} =', f'{a} +', f'[{10 - a}]', '+', f'[{b - (10 - a)}]', '=', '10 +', f'[{b - (10 - a)}]', '=', f'[{a + b}]'],
       size=13.5, bw=26, bh=22)
    text(c, W - M - 12, y - eh / 2 - 4, f'{b} dipecah jadi {10 - a} dan {b - (10 - a)}', 10.5, 'C', MUTED, 'r')
    y -= eh + 10
    gap2 = 12; cw2 = (W - 2 * M - gap2) / 2
    for i, (a, b) in enumerate(A3_C):
        r, q = divmod(i, 2)
        x = M + q * (cw2 + gap2); cy = y - r * 36 - 14
        number_bubble(c, x + 12, cy, str(i + 1), r=11, size=12)
        eq(c, x + 30, cy, [f'{a} + {b} =', f'{a} +', '[]', '+', '[]', '=', '[]'], size=13.5, bw=26, bh=22)

# ================================================================ A4 mengurang dengan coret
def p_a4(c, sh, y, ybot):
    y = instr(c, y, 'Gambar yang dicoret sudah diambil. Hitung semua gambar, hitung yang dicoret, lalu tulis sisanya.')
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 98
    for i, (n, k, name) in enumerate([A4_EX] + A4):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        ex = i == 0
        card(c, x, yt - ch, cw, ch, title='Contoh' if ex else None)
        if not ex: number_bubble(c, x + 18, yt - 18, str(i))
        plate(c, x + 40, yt - 62, cw - 60, 52)
        pic_group(c, name, n, x + 44, yt - 59, cw - 68, 46, maxcols=5, smax=21, crossed=k)
        v = lambda s: '[' + (str(s) if ex else '') + ']'
        toks = [v(n), MINUS, v(k), '=', v(n - k)]
        eq(c, x + (cw - eq_w(toks, 15, 30, 24)) / 2, yt - ch + 18, toks, size=15, bw=30, bh=24)
    y -= 3 * (ch + 8) + 2
    section_label(c, M, y - 12, 'Bagian B', 'melompat mundur ke kiri di garis bilangan')
    y -= 20
    bh = 54
    for i, (s, k) in enumerate(A4_B):
        yt = y - i * (bh + 6)
        card(c, M, yt - bh, W - 2 * M, bh)
        number_bubble(c, M + 18, yt - 18, str(6 + i))
        eq(c, M + 40, yt - 16, [f'{s} {MINUS} {k} =', '[]'], size=13.5, bw=32, bh=22)
        number_line(c, M + 150, W - M - 22, yt - 28, 20, s, k, back=True)
    y -= 2 * (bh + 6) + 2
    section_label(c, M, y - 12, 'Bagian C', 'kurangkan')
    y -= 30
    cw4 = (W - 2 * M) / 4
    for i, (a, b) in enumerate(A4_C):
        r, q = divmod(i, 4)
        eq(c, M + q * cw4 + 4, y - r * 32, [f'{a} {MINUS} {b} =', '[]'], size=14.5, bw=30, bh=24)

# ================================================================ A5 puluhan dan satuan
def stick(c, x, y, h, col=TAN):
    c.setFillColor(col); c.setStrokeColor(BROWN); c.setLineWidth(0.6)
    c.roundRect(x, y, 3.2, h, 1.2, stroke=1, fill=1)

def bundle(c, x, y, h=48):
    for k in range(10): stick(c, x + k * 2.2, y, h)
    c.setFillColor(RED); c.setStrokeColor(INK); c.setLineWidth(0.7)
    c.rect(x - 2, y + h * 0.42, 10 * 2.2 + 5, 6, stroke=1, fill=1)

def sticks_pic(c, x, y, tens, ones, h=48):
    """ikatan lidi (puluhan) dan lidi lepas (satuan), kiri bawah (x, y). Kembali lebar."""
    xx = x
    for t in range(tens):
        bundle(c, xx, y, h); xx += 32
    xx += 6
    for o in range(ones):
        stick(c, xx, y, h); xx += 7
    return xx - x

def p_a5(c, sh, y, ybot):
    y = instr(c, y, 'Satu ikat berisi 10 lidi. Hitung ikatan (puluhan) dan lidi lepas (satuan), lalu tulis bilangannya.')
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 88
    for i, (t, s) in enumerate([A5_EX] + A5):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 8)
        ex = i == 0
        card(c, x, yt - ch, cw, ch, title='Contoh' if ex else None)
        if not ex: number_bubble(c, x + 18, yt - 18, str(i))
        sticks_pic(c, x + 40, yt - 56, t, s, h=44)
        v = lambda z: '[' + (str(z) if ex else '') + ']'
        eq(c, x + 14, yt - ch + 17, [v(t), 'puluhan', v(s), 'satuan  =', v(t * 10 + s)], size=12, bw=26, bh=21, gap=4)
    y -= 3 * (ch + 8) + 2
    section_label(c, M, y - 12, 'Bagian B', 'pecah bilangan menjadi puluhan dan satuan')
    y -= 30
    gap2 = 12; cw2 = (W - 2 * M - gap2) / 2
    for i, n in enumerate(A5_B):
        r, q = divmod(i, 2)
        eq(c, M + q * (cw2 + gap2) + 4, y - r * 31, [f'{n} =', '[]', 'puluhan +', '[]', 'satuan'], size=13.5, bw=28, bh=23)
    y -= 3 * 31 + 2
    section_label(c, M, y - 12, 'Bagian C', 'isi lingkaran dengan tanda >, <, atau =')
    y -= 32
    for i, (a, b) in enumerate(A5_C):
        r, q = divmod(i, 2)
        x = M + q * (cw2 + gap2)
        eq(c, x + 4, y - r * 32, [str(a), '()', str(b)], size=14, bw=26, bh=23, gap=10)

# ================================================================ bersusun (puluhan, satuan)
def susun(c, x, yt, a, b, op='+', ex=False, cs=22, small=True, blank=False):
    """kisi bersusun kolom P S. x = kiri, yt = atas. Kotak kecil di atas untuk simpanan atau pinjaman."""
    T = K.T
    gx = x + 20
    for j, lab in enumerate('PS'):
        text(c, gx + j * cs + cs / 2, yt - 9, lab, 9, 'CB', MUTED, 'c')
    cy = yt - 27 if small else yt - 12
    if small:
        c.saveState(); c.setStrokeColor(T['main']); c.setLineWidth(0.9); c.setDash(2, 2); c.setFillColor(white)
        for j in ((0,) if op == '+' else (0, 1)): c.roundRect(gx + j * cs + 2, cy, cs - 4, 14, 3, stroke=1, fill=1)
        c.restoreState()
    rows_y = [cy - 3 - cs, cy - 3 - 2 * cs]
    for ri, s in enumerate(['  ', '  '] if blank else [f'{a:>2}', f'{b:>2}']):
        for j, ch_ in enumerate(s):
            c.setStrokeColor(LINE); c.setLineWidth(0.7); c.setFillColor(white)
            c.rect(gx + j * cs, rows_y[ri], cs, cs, stroke=1, fill=1)
            if ch_ != ' ': text(c, gx + j * cs + cs / 2, rows_y[ri] + cs / 2 - 5.5, ch_, 16, 'CB', INK, 'c')
    text(c, x + 8, rows_y[1] + cs / 2 - 5.5, op if op == '+' else MINUS, 16, 'CB', INK, 'c')
    ly = rows_y[1] - 3
    c.setStrokeColor(INK); c.setLineWidth(1.6); c.line(x, ly, gx + 2 * cs + 2, ly)
    ry = ly - 3 - cs
    res = a + b if op == '+' else a - b
    rs = f'{res:>2}'
    for j in range(2):
        c.setStrokeColor(T['main']); c.setLineWidth(1.1); c.setFillColor(T['tint'] if not ex else white)
        c.rect(gx + j * cs, ry, cs, cs, stroke=1, fill=1)
        if ex and rs[j] != ' ': text(c, gx + j * cs + cs / 2, ry + cs / 2 - 5.5, rs[j], 16, 'CB', T['main'], 'c')
    return dict(gx=gx, cy=cy, rows=rows_y, ry=ry, cs=cs)

def susun_row(c, items, start, yt, op, ch=112):
    cw = (W - 2 * M) / 4
    for i, (a, b) in enumerate(items):
        x = M + i * cw
        card(c, x + 2, yt - ch, cw - 8, ch)
        number_bubble(c, x + 16, yt - 16, str(start + i), r=11, size=12)
        susun(c, x + 36, yt - 4, a, b, op)

def p_a6(c, sh, y, ybot):
    y = instr(c, y, 'Jumlahkan satuan (S) dulu, lalu puluhan (P). Kalau satuan hasilnya 10 atau lebih, simpan 1 puluhan di kotak kecil.')
    eh = 112
    card(c, M, y - eh, W - 2 * M, eh, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    a, b = A6_EX
    g = susun(c, M + 16, y - 4, a, b, '+', ex=True)
    text(c, g['gx'] + g['cs'] * 0.5, g['cy'] + 3, '1', 11, 'CB', RED, 'c')
    para(c, f'<b>{a} + {b} = ?</b><br/>'
            f'<b>1. Satuan:</b> 6 + 7 = 13. Tulis <b>3</b> di kolom satuan, simpan <font color="#D9443D"><b>1</b></font> puluhan di kotak kecil atas kolom P.<br/>'
            f'<b>2. Puluhan:</b> 3 + 2 = 5, ditambah 1 yang disimpan, jadi <b>6</b>.<br/>'
            f'<b>Jadi {a} + {b} = {a + b}.</b> P = puluhan, S = satuan.',
         M + 110, y - 16, W - 2 * M - 130, sty(11, 14.5))
    y -= eh + 10
    section_label(c, M, y - 12, 'Bagian A', 'tanpa menyimpan')
    y -= 20
    susun_row(c, A6_A, 1, y, '+')
    y -= 112 + 8
    section_label(c, M, y - 12, 'Bagian B', 'dengan menyimpan')
    y -= 20
    susun_row(c, A6_B[:4], 5, y, '+')
    y -= 112 + 6
    cw = (W - 2 * M) / 4
    for i, (a, b) in enumerate(A6_B[4:]):
        x = M + i * cw
        card(c, x + 2, y - 112, cw - 8, 112)
        number_bubble(c, x + 16, y - 16, str(9 + i), r=11, size=12)
        susun(c, x + 36, y - 4, a, b, '+')
    x = M + 2 * cw + 2
    w = 2 * cw - 10
    card(c, x, y - 112, w, 112, fill=K.T['tint'], stroke=K.T['mid'])
    para(c, '<b>Buat soalmu sendiri.</b> Tulis dua bilangan dua angka yang satuannya jika dijumlah menjadi 10 atau lebih. Lalu jumlahkan.',
         x + 14, y - 14, w - 130, sty(11.5, 15))
    susun(c, x + w - 100, y - 4, 0, 0, '+', blank=True)

def p_a7(c, sh, y, ybot):
    y = instr(c, y, 'Kurangkan satuan (S) dulu, lalu puluhan (P). Pada lembar ini satuan di atas selalu cukup, jadi tidak perlu meminjam.')
    eh = 98
    card(c, M, y - eh, W - 2 * M, eh, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    a, b = A7_EX
    susun(c, M + 16, y - 8, a, b, '-', ex=True, small=False)
    para(c, f'<b>{a} {MINUS} {b} = ?</b><br/>'
            f'<b>1. Satuan:</b> 8 {MINUS} 3 = 5. Tulis <b>5</b> di kolom satuan.<br/>'
            f'<b>2. Puluhan:</b> 5 {MINUS} 2 = 3. Tulis <b>3</b> di kolom puluhan.<br/>'
            f'<b>Jadi {a} {MINUS} {b} = {a - b}.</b>',
         M + 110, y - 16, W - 2 * M - 130, sty(11.5, 15))
    y -= eh + 10
    section_label(c, M, y - 12, 'Bagian A', 'kurangkan bersusun')
    y -= 20
    cw = (W - 2 * M) / 4; ch = 94
    for rr in range(2):
        for i, (a, b) in enumerate(A7_A[rr * 4:rr * 4 + 4]):
            x = M + i * cw; yt = y - rr * (ch + 8)
            card(c, x + 2, yt - ch, cw - 8, ch)
            number_bubble(c, x + 16, yt - 16, str(rr * 4 + i + 1), r=11, size=12)
            susun(c, x + 36, yt - 2, a, b, '-', small=False)
    y -= 2 * (ch + 8) + 2
    section_label(c, M, y - 12, 'Bagian B', 'periksa pengurangan dengan penjumlahan')
    y -= 20
    bh = 72
    card(c, M, y - bh, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    a, b = A7_EX
    eq(c, M + 14, y - 22, [f'{a} {MINUS} {b} =', f'[{a - b}]'], size=14, bw=32, bh=23)
    eq(c, M + 14, y - 52, ['Periksa:', f'[{a - b}]', f'+ {b} =', f'[{a}]'], size=14, bw=32, bh=23)
    para(c, f'Hasil pengurangan ditambah angka pengurangnya harus kembali ke angka awal, yaitu {a}. Kalau tidak, ada yang keliru.',
         M + 250, y - 16, W - 2 * M - 270, sty(11, 14))
    y -= bh + 8
    gap2 = 12; cw2 = (W - 2 * M - gap2) / 2
    for i, (a, b) in enumerate(A7_B):
        x = M + i * (cw2 + gap2)
        card(c, x, y - 72, cw2, 72)
        number_bubble(c, x + 18, y - 18, str(9 + i))
        eq(c, x + 40, y - 20, [f'{a} {MINUS} {b} =', '[]'], size=14, bw=32, bh=23)
        eq(c, x + 40, y - 50, ['Periksa:', '[]', f'+ {b} =', '[]'], size=14, bw=32, bh=23)

def p_a8(c, sh, y, ybot):
    y = instr(c, y, 'Kalau satuan di atas lebih kecil, pinjam 1 puluhan. Puluhan berkurang 1, satuan bertambah 10.')
    eh = 122
    card(c, M, y - eh, W - 2 * M, eh, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    a, b = A8_EX
    g = susun(c, M + 16, y - 4, a, b, '-', ex=True)
    # coret angka atas lalu tulis angka baru di kotak kecil
    cs = g['cs']; gx = g['gx']; ty = g['rows'][0]
    c.setStrokeColor(RED); c.setLineWidth(1.5)
    for j in range(2): c.line(gx + j * cs + 5, ty + 4, gx + (j + 1) * cs - 5, ty + cs - 4)
    text(c, gx + cs * 0.5, g['cy'] + 3, str(a // 10 - 1), 11, 'CB', RED, 'c')
    text(c, gx + cs * 1.5, g['cy'] + 3, str(a % 10 + 10), 11, 'CB', RED, 'c')
    para(c, f'<b>{a} {MINUS} {b} = ?</b><br/>'
            f'<b>1. Satuan:</b> 2 {MINUS} 7 tidak bisa, karena 2 lebih kecil dari 7. Pinjam 1 puluhan: '
            f'<font color="#D9443D"><b>5</b></font> puluhan menjadi <font color="#D9443D"><b>4</b></font>, satuan 2 menjadi <font color="#D9443D"><b>12</b></font>.<br/>'
            f'<b>2.</b> 12 {MINUS} 7 = <b>5</b>. Tulis di kolom satuan.<br/>'
            f'<b>3. Puluhan:</b> 4 {MINUS} 2 = <b>2</b>. Tulis di kolom puluhan.<br/>'
            f'<b>Jadi {a} {MINUS} {b} = {a - b}.</b>',
         M + 110, y - 14, W - 2 * M - 130, sty(11, 14.3))
    y -= eh + 12
    section_label(c, M, y - 12, 'Ayo coba', 'tulis angka pinjaman di kotak kecil')
    y -= 20
    ch = 112
    susun_row(c, A8[:4], 1, y, '-', ch)
    y -= ch + 8
    susun_row(c, A8[4:], 5, y, '-', ch)
    y -= ch + 10
    bh = 84
    card(c, M, y - bh, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
    para(c, f'<b>Periksa dengan penjumlahan.</b> Pilih dua soal. Tambahkan hasilnya dengan angka pengurang. Hasilnya harus sama dengan angka di atas.',
         M + 14, y - 10, W - 2 * M - 28, sty(11.5, 15))
    for k in range(2):
        eq(c, M + 14 + k * (W - 2 * M) / 2, y - bh + 22, ['Soal nomor', '[]', '   ', '[]', '+', '[]', '=', '[]'], size=12.5, bw=30, bh=22, gap=4)

# ================================================================ A9 soal cerita
def p_a9(c, sh, y, ybot):
    y = instr(c, y, 'Baca soalnya baik-baik. Ditambah atau dikurangi? Tulis kalimat matematikanya, lalu jawabannya.')
    gap = 12; cw = (W - 2 * M - gap) / 2
    ch = min((y - ybot - 3 * 10) / 4, 132)
    for i, (body, ans, way, unit, ic) in enumerate(A9):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw - 46, sty(11.5, 14.5))
        text(c, x + 14, yt - ch + 42, 'Kalimat matematika:', 10, 'C', MUTED)
        dotline(c, x + 108, x + cw - 14, yt - ch + 41)
        uw = pdfmetrics.stringWidth(unit, 'C', 11)
        bw = 46
        xx = eq(c, x + cw - 14 - uw - 6 - bw - 6 - pdfmetrics.stringWidth('Jawab:', 'CB', 11.5), yt - ch + 17, ['Jawab:', '[]'], size=11.5, bw=bw, bh=21)
        text(c, xx + 6, yt - ch + 13, unit, 11, 'C', INK)
        if ic: pic(c, ic, x + 24, yt - ch + 18, 20)

# ================================================================ A10 teka-teki
def pyramid(c, cx, yb, vals, shown, s=34):
    T = K.T
    pos = {'a': (-1, 0), 'b': (0, 0), 'c': (1, 0), 'd': (-0.5, 1), 'e': (0.5, 1), 'f': (0, 2)}
    for k, (px, py) in pos.items():
        x = cx + px * s - s / 2; y = yb + py * s
        show = k in shown
        c.setFillColor(T['mid'] if show else white); c.setStrokeColor(T['main']); c.setLineWidth(1.2)
        c.rect(x, y, s, s, stroke=1, fill=1)
        if show: text(c, x + s / 2, y + s / 2 - 5.5, str(vals[k]), 15, 'CB', INK, 'c')

def p_a10(c, sh, y, ybot):
    y = instr(c, y, 'Ayo berpikir! Kerjakan teka-teki penjumlahan dan pengurangan di bawah ini.')
    section_label(c, M, y - 12, 'Bagian A', 'piramida angka: angka di kotak = jumlah dua kotak di bawahnya')
    y -= 20
    ph = 128
    cw3 = (W - 2 * M) / 3
    for i, (b, shown) in enumerate(A10_PYR):
        x = M + i * cw3
        card(c, x + 2, y - ph, cw3 - 8, ph)
        number_bubble(c, x + 16, y - 16, str(i + 1), r=11, size=12)
        pyramid(c, x + cw3 / 2, y - ph + 12, pyr_vals(b), shown)
    y -= ph + 10
    section_label(c, M, y - 12, 'Bagian B', 'hitung, lalu pakai hasilnya untuk membaca pesan rahasia')
    y -= 20
    cw = (W - 2 * M) / 4; rh = 40
    for i, (L, a, op, b) in enumerate(A10_CODE):
        r, q = divmod(i, 4)
        x = M + q * cw; yt = y - r * rh
        c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(1)
        c.roundRect(x + 2, yt - rh + 5, cw - 8, rh - 7, 7, stroke=1, fill=1)
        c.setFillColor(K.T['main']); c.circle(x + 20, yt - rh / 2 + 1, 11, stroke=0, fill=1)
        text(c, x + 20, yt - rh / 2 - 4, L, 14, 'CB', white, 'c')
        eq(c, x + 36, yt - rh / 2 + 1, [f'{a} {op if op == "+" else MINUS} {b} =', '[]'], size=13, bw=28, bh=20)
    y -= 3 * rh + 8
    mh = 82
    card(c, M, y - mh, W - 2 * M, mh, fill=white, stroke=K.T['mid'])
    bw = 38; g = 8; wg = 34
    total = sum(len(w) for w in A10_MSG) * (bw + g) - g + wg * (len(A10_MSG) - 1)
    x = (W - total) / 2
    for w in A10_MSG:
        for ch_ in w:
            c.setStrokeColor(K.T['main']); c.setLineWidth(1.5); c.setFillColor(white)
            c.roundRect(x, y - 50, bw, 38, 6, stroke=1, fill=1)
            text(c, x + bw / 2, y - 70, str(code_val(ch_)), 14, 'CB', K.T['main'], 'c')
            x += bw + g
        x += wg
    y -= mh + 10
    section_label(c, M, y - 12, 'Bagian C', 'tebak angkaku')
    y -= 20
    gap = 12; cw2 = (W - 2 * M - gap) / 2
    ch = min(66, (y - ybot - 10) / 2)
    for i, (body, ans) in enumerate(A10_RIDDLE):
        r, q = divmod(i, 2)
        x = M + q * (cw2 + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw2, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw2 - 100, sty(11.5, 14.5))
        eq(c, x + cw2 - 56, yt - ch / 2, ['[]'], bw=42, bh=30)

# ================================================================ data lembar
SHEETS = [
 dict(code='A1', kind='PENJUMLAHAN', level='Kelas 1', title='Menambah dengan Gambar', sub='Penjumlahan sampai 10 dengan benda', fn=p_a1,
      tips='Penjumlahan artinya menggabungkan. Kalau anak masih ragu, pakai benda nyata seperti kancing atau tutup botol: buat dua kelompok, gabungkan, lalu hitung semuanya. '
           'Di Bagian B anak boleh memakai jari atau menggambar bulatan kecil di samping soal.',
      amati='Anak bisa menulis 3 + 2 = 5 dari dua kelompok benda dan menjelaskan artinya.'),
 dict(code='A2', kind='PENJUMLAHAN', level='Kelas 1', title='Garis Bilangan sampai 20', sub='Menambah dengan melompat maju', fn=p_a2,
      tips='Pada garis bilangan, menambah berarti melompat ke kanan. Ajak anak menunjuk angka awal dengan jari, lalu melompat satu per satu sambil menghitung "satu, dua, tiga". '
           'Bisa juga diperagakan dengan melangkah di lantai yang diberi angka.',
      amati='Anak mulai dari angka awal (bukan dari 0) dan menghitung lompatannya dengan tepat.'),
 dict(code='A3', kind='PENJUMLAHAN', level='Kelas 1', title='Pasangan Bilangan 10', sub='Kotak sepuluh, rumah angka, dan membuat sepuluh', fn=p_a3,
      tips='Pasangan yang jumlahnya 10 (1 dan 9, 2 dan 8, 3 dan 7, 4 dan 6, 5 dan 5) sangat penting untuk menghitung cepat. '
           'Bagian C mengenalkan cara "membuat 10 dulu": 8 + 5 sama dengan 8 + 2 + 3, karena 5 bisa dipecah menjadi 2 dan 3.',
      amati='Anak hafal pasangan bilangan 10 dan bisa memecah angka kedua untuk membuat 10.'),
 dict(code='A4', kind='PENGURANGAN', level='Kelas 1', title='Mengurang dengan Coret', sub='Pengurangan sampai 20 dengan benda dan garis bilangan', fn=p_a4,
      tips='Pengurangan artinya mengambil atau mengurangi. Di Bagian A gambar yang dicoret sudah diambil, jadi yang dihitung hanya yang tersisa. '
           'Di Bagian B, mengurang berarti melompat mundur ke kiri.',
      amati='Anak menulis angka awal lebih dulu, baru angka yang diambil: 7 \u2212 3, bukan 3 \u2212 7.'),
 dict(code='A5', kind='PENJUMLAHAN', level='Kelas 1-2', title='Puluhan dan Satuan', sub='Nilai tempat bilangan sampai 99', fn=p_a5,
      tips='Satu ikat lidi berisi 10 lidi, jadi satu ikat = 1 puluhan. Kalau ada lidi atau sedotan di rumah, buat ikatan sendiri dengan karet. '
           'Pada 47, angka 4 berarti 4 puluhan (empat puluh) dan angka 7 berarti 7 satuan.',
      amati='Anak tahu bahwa angka di depan menunjukkan puluhan dan bisa membandingkan bilangan dari puluhannya dulu.'),
 dict(code='A6', kind='PENJUMLAHAN', level='Kelas 2', title='Menambah Bersusun', sub='Penjumlahan dua angka, tanpa dan dengan menyimpan', fn=p_a6,
      tips='Pastikan satuan ditulis tepat di bawah satuan, dan puluhan di bawah puluhan. Selalu mulai dari kolom satuan (kanan). '
           'Angka yang disimpan ditulis kecil di kotak atas, lalu ikut dijumlahkan di kolom puluhan.',
      amati='Anak mulai dari satuan dan tidak lupa menambahkan angka yang disimpan.'),
 dict(code='A7', kind='PENGURANGAN', level='Kelas 2', title='Mengurang Bersusun', sub='Pengurangan dua angka tanpa meminjam', fn=p_a7,
      tips='Pada pengurangan bersusun, angka yang lebih besar selalu ditulis di atas. Bagian B mengajarkan kebiasaan baik: memeriksa jawaban dengan penjumlahan. '
           'Kebiasaan ini berguna sampai kelas atas.',
      amati='Anak mengurang dari satuan dulu dan bisa memeriksa jawabannya sendiri dengan penjumlahan.'),
 dict(code='A8', kind='PENGURANGAN', level='Kelas 2', title='Meminjam Puluhan', sub='Pengurangan dua angka dengan meminjam', fn=p_a8,
      tips='Meminjam artinya menukar 1 puluhan menjadi 10 satuan. Peragakan dengan lidi: buka satu ikat, jadilah 10 lidi lepas. '
           'Angka puluhan yang dipinjam dicoret, lalu angka barunya ditulis di kotak kecil.',
      amati='Anak tahu kapan harus meminjam dan tidak lupa mengurangi angka puluhan yang dipinjam.'),
 dict(code='A9', kind='CAMPURAN', level='Kelas 1-2', title='Soal Cerita Sehari-hari', sub='Memilih penjumlahan atau pengurangan dari cerita', fn=p_a9,
      tips='Sebelum menghitung, ajak anak menjawab: "Apa yang diketahui?" dan "Apa yang ditanya?". Kata seperti "datang lagi" dan "semuanya" biasanya berarti ditambah. '
           '"Diberikan", "dipakai", dan "tersisa" biasanya berarti dikurangi. Tetapi tetap pahami ceritanya, jangan hanya mencari kata kunci. Soal 8 punya dua langkah.',
      amati='Anak bisa menjelaskan kenapa ia memakai tambah atau kurang.'),
 dict(code='A10', kind='TANTANGAN', level='Kelas 1-2', title='Teka-teki Angka', sub='Piramida angka, pesan rahasia, dan tebak angka', fn=p_a10,
      tips='Piramida nomor 2 dan 3 perlu dikerjakan mundur dengan pengurangan: kalau angka di atas 14 dan satu angka di bawahnya 8, angka lainnya adalah 14 \u2212 8 = 6. '
           'Tidak semua huruf di Bagian B dipakai, jadi semua soal perlu dihitung dengan benar.',
      amati='Anak bisa mencari angka yang hilang dengan pengurangan.'),
]

def key_text(code):
    m = MINUS
    if code == 'A1':
        a = '; '.join(f'{i + 1}) {x} + {y} = {x + y}' for i, (x, y, _) in enumerate(A1))
        b = ', '.join(f'{x} + {y} = {x + y}' for x, y in A1_B)
        return f'{a}. Bagian B: {b}.'
    if code == 'A2':
        a = '; '.join(f'{i + 1}) {s} + {k} = {s + k}' for i, (s, k) in enumerate(A2))
        b = '; '.join(f'{4 + i}) {s} + {k} = {s + k}' for i, (s, k) in enumerate(A2_B))
        cc = ', '.join(f'{x} + {y} = {x + y}' for x, y in A2_C)
        return f'{a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'A3':
        a = ', '.join(f'{i + 1}) {n} + {10 - n}' for i, n in enumerate(A3_A))
        b = ', '.join(f'10 = {n} + {10 - n}' for n in A3_B)
        cc = '; '.join(f'{i + 1}) {x} + {y} = {x} + {10 - x} + {y - (10 - x)} = {x + y}' for i, (x, y) in enumerate(A3_C))
        return f'Bagian A: {a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'A4':
        a = '; '.join(f'{i + 1}) {n} {m} {k} = {n - k}' for i, (n, k, _) in enumerate(A4))
        b = '; '.join(f'{6 + i}) {s} {m} {k} = {s - k}' for i, (s, k) in enumerate(A4_B))
        cc = ', '.join(f'{x} {m} {y} = {x - y}' for x, y in A4_C)
        return f'{a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'A5':
        a = '; '.join(f'{i + 1}) {t} puluhan {s} satuan = {t * 10 + s}' for i, (t, s) in enumerate(A5))
        b = ', '.join(f'{n} = {n // 10} puluhan + {n % 10} satuan' for n in A5_B)
        cc = ', '.join(f'{x} {sign(x, y)} {y}' for x, y in A5_C)
        return f'{a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'A6':
        def one(i, x, y):
            return f'{i}) {x} + {y} = {x + y}' + (' (simpan 1)' if carry(x, y) else '')
        s = ', '.join([one(i + 1, *p) for i, p in enumerate(A6_A)] + [one(i + 5, *p) for i, p in enumerate(A6_B)])
        return s + '. Soal buatan sendiri: jawaban bebas, periksa bahwa satuannya jika dijumlah 10 atau lebih.'
    if code == 'A7':
        a = ', '.join(f'{i + 1}) {x} {m} {y} = {x - y}' for i, (x, y) in enumerate(A7_A))
        b = '; '.join(f'{9 + i}) {x} {m} {y} = {x - y}, periksa {x - y} + {y} = {x}' for i, (x, y) in enumerate(A7_B))
        return f'Bagian A: {a}. Bagian B: {b}.'
    if code == 'A8':
        return ', '.join(f'{i + 1}) {x} {m} {y} = {x - y}' for i, (x, y) in enumerate(A8)) + '. Kotak periksa: jawaban tergantung soal yang dipilih anak.'
    if code == 'A9':
        return '; '.join(f'{i + 1}) {w} {u}' for i, (_, a, w, u, _) in enumerate(A9)) + '.'
    if code == 'A10':
        pa = '; '.join(f'{i + 1}) bawah {pyr_vals(b)["a"]}, {pyr_vals(b)["b"]}, {pyr_vals(b)["c"]}; tengah {pyr_vals(b)["d"]}, {pyr_vals(b)["e"]}; atas {pyr_vals(b)["f"]}'
                       for i, (b, _) in enumerate(A10_PYR))
        cb = ', '.join(f'{L} = {calc(a, op, b)}' for (L, a, op, b) in A10_CODE)
        rd = ', '.join(f'{i + 1}) {ans}' for i, (_, ans) in enumerate(A10_RIDDLE))
        return f'Bagian A: {pa}. Bagian B: {cb}. Pesannya <b>{" ".join(A10_MSG)}</b>. Bagian C: {rd}.'

# ================================================================ sampul
def build_cover(c):
    K.T = K.themes['PENJUMLAHAN']
    band = 320
    c.setFillColor(NAVY); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    rnd = random.Random(5)
    for _ in range(26):
        s = rnd.choice(['+', MINUS, '='])
        text(c, rnd.uniform(W / 2, W), rnd.uniform(H - band + 30, H - 20), s, rnd.uniform(18, 40), 'CB', Color(1, 1, 1, 0.12), 'c')
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', GOLD)
    text(c, M + 4, H - 114, 'Penjumlahan dan', 44, 'CB', white)
    text(c, M + 4, H - 160, 'Pengurangan', 44, 'CB', white)
    text(c, M + 4, H - 192, 'Lembar latihan berwarna untuk anak SD', 15.5, 'C', white)
    text(c, M + 4, H - 218, '10 lembar  \u00b7  kelas 1-2  \u00b7  kunci dan panduan', 14, 'CB', Color(0.78, 0.88, 0.95))
    bx = M + 4; by = H - band + 26
    for i, n in enumerate((3, 2)):
        gx = bx + i * 96
        c.setFillColor(Color(1, 1, 1, 0.92)); c.setStrokeColor(K.themes['PENJUMLAHAN']['mid']); c.setLineWidth(1.4)
        c.roundRect(gx, by, 70, 58, 16, stroke=1, fill=1)
        pic_group(c, 'apel', n, gx + 3, by + 3, 64, 52, maxcols=3, smax=24)
    text(c, bx + 83, by + 20, '+', 22, 'CB', white, 'c')
    text(c, bx + 190, by + 20, '3 + 2 = 5', 22, 'CB', white)
    for (sx, sy, r, s, key) in [(W - M - 70, H - 100, 46, '+', 'PENJUMLAHAN'), (W - M - 160, H - 190, 36, MINUS, 'PENGURANGAN'),
                                (W - M - 50, H - 220, 30, '=', 'CAMPURAN')]:
        c.setFillColor(K.themes[key]['main']); c.setStrokeColor(white); c.setLineWidth(3)
        c.circle(sx, sy, r, stroke=1, fill=1)
        text(c, sx, sy - r * 0.42, s, r * 1.25, 'CB', white, 'c')
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 116
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Kerjakan berurutan dari A1. Lembar A1 sampai A4 untuk kelas 1 (bilangan sampai 20).<br/>'
            '2. Lembar A5 mengenalkan puluhan dan satuan, bekal untuk A6 sampai A8 (kelas 2, bilangan sampai 99).<br/>'
            '3. Lembar A9 dan A10 untuk mengulang dan menantang. Satu lembar cukup 15-20 menit.<br/>'
            '4. Kunci dan panduan untuk orang tua dan guru ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Istilah mengikuti buku SD di Indonesia: puluhan dan satuan, menyimpan pada penjumlahan bersusun, dan meminjam pada pengurangan bersusun. '
            'Semua gambar dibuat sendiri dan boleh dicetak untuk dipakai di rumah, sekolah, atau bimbel. Lanjutan alami: seri Perkalian dan Pembagian SD.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

# ================================================================ main
if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Penjumlahan dan Pengurangan SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Penjumlahan-dan-Pengurangan-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
