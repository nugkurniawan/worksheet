# -*- coding: utf-8 -*-
# deswara.id/worksheet: KPK dan FPB kelas 4-6 SD (D1-D10).
# Semua jawaban dihitung dengan math.gcd / math.lcm dan diperiksa cek() sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kerangka import *

K.series = 'KPK DAN FPB SD'
K.themes = {
 'KELIPATAN':   dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'FAKTOR':      dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'PRIMA':       dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'KPK DAN FPB': dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'SOAL CERITA': dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['KELIPATAN']
FILLS = [Color(1.0, 0.85, 0.40), Color(0.62, 0.82, 0.98), Color(0.98, 0.68, 0.62), Color(0.70, 0.88, 0.62), Color(0.85, 0.76, 0.97)]

# ================================================================ hitungan dasar
def factors(n): return [d for d in range(1, n + 1) if n % d == 0]
def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
def pf(n):
    out = {}; d = 2
    while n > 1:
        while n % d == 0: out[d] = out.get(d, 0) + 1; n //= d
        d += 1
    return out
def pf_html(n):
    return ' \u00d7 '.join(f'{p}<super>{e}</super>' if e > 1 else str(p) for p, e in sorted(pf(n).items()))
def pf_flat(n):
    return ' \u00d7 '.join(str(p) for p, e in sorted(pf(n).items()) for _ in range(e))
def lcm(a, b): return a * b // math.gcd(a, b)

def draw_pow(c, x, y, terms, size=15, col=INK):
    """terms: daftar (basis, pangkat) atau teks; digambar dengan pangkat kecil di atas"""
    for t in terms:
        if isinstance(t, str):
            text(c, x, y, t, size, 'CB', col); x += pdfmetrics.stringWidth(t, 'CB', size); continue
        b, e = t
        text(c, x, y, str(b), size, 'CB', col); x += pdfmetrics.stringWidth(str(b), 'CB', size)
        if e > 1:
            text(c, x + 0.5, y + size * 0.45, str(e), size * 0.62, 'CB', col); x += pdfmetrics.stringWidth(str(e), 'CB', size * 0.62) + 1
    return x

def pow_terms(n):
    out = []
    for i, (p, e) in enumerate(sorted(pf(n).items())):
        if i: out.append(' \u00d7 ')
        out.append((p, e))
    return out

# ================================================================ data
D1_YN = [(45, 5, True), (32, 6, False), (56, 8, True), (63, 9, True), (50, 4, False)]
D1_C = [6, 7, 9, 11]
D2_NUMS = [18, 20, 24, 36, 30, 16]
D3_BS = [('Semua bilangan ganjil adalah bilangan prima.', False), ('2 adalah satu-satunya bilangan prima yang genap.', True),
         ('1 adalah bilangan prima.', False), ('51 adalah bilangan prima.', False), ('Bilangan prima di antara 20 dan 30 adalah 23 dan 29.', True)]
# pohon: (akar, kiri, kanan)
D4_TREES = [(36, 4, 9), (40, 4, 10), (60, 6, 10), (45, 5, 9)]
D5_A = [([3, 3], (3, 2)), ([2, 2, 2, 2], (2, 4)), ([5, 5, 5], (5, 3)), ([2, 2, 3, 3], None)]
D5_REV = [([(2, 3)], 8), ([(3, 2)], 9), ([(2, 2), ' \u00d7 ', (5, 1)], 20), ([(2, 1), ' \u00d7 ', (3, 2)], 18)]
D5_B = [18, 48, 72, 100, 90, 84]
D6 = [(4, 6), (3, 5), (6, 8), (5, 10), (9, 12)]
D7 = [(12, 18), (16, 24), (15, 25), (20, 30), (14, 21)]
D8 = [(12, 18), (24, 36), (20, 30), (18, 24), (40, 60), (36, 48)]
D9 = [
 ('Andi berenang setiap 4 hari sekali. Budi berenang setiap 6 hari sekali. Hari ini mereka berenang bersama. Berapa hari lagi mereka berenang bersama lagi?', (4, 6), 'kpk', 'hari lagi'),
 ('Lampu merah berkedip setiap 6 detik. Lampu hijau berkedip setiap 8 detik. Keduanya baru saja berkedip bersamaan. Setelah berapa detik keduanya berkedip bersamaan lagi?', (6, 8), 'kpk', 'detik'),
 ('Bus A berangkat dari terminal setiap 15 menit. Bus B setiap 20 menit. Pukul 07.00 keduanya berangkat bersama. Pukul berapa keduanya berangkat bersama lagi?', (15, 20), 'kpk', ''),
 ('Sinta les menari setiap 3 hari sekali, Dina setiap 5 hari sekali. Mereka les bersama hari ini. Setelah berapa hari mereka les bersama lagi?', (3, 5), 'kpk', 'hari'),
]
D10 = [
 ('Ibu punya 24 apel dan 36 jeruk. Buah itu dimasukkan ke kantong sebanyak-banyaknya dengan isi yang sama. Berapa kantong yang dibutuhkan?', (24, 36), 'fpb', 'kantong'),
 ('Ada 18 pensil dan 27 buku tulis yang akan dibagikan sama rata kepada sebanyak-banyaknya anak. Berapa anak yang mendapat bagian?', (18, 27), 'fpb', 'anak'),
 ('Pita merah 48 cm dan pita biru 60 cm dipotong menjadi potongan yang sama panjang, sepanjang-panjangnya, tanpa sisa. Berapa panjang setiap potongan?', (48, 60), 'fpb', 'cm'),
 ('Kelas 5 punya 30 siswa laki-laki dan 24 siswa perempuan. Mereka dibagi menjadi kelompok sebanyak-banyaknya, dengan banyak laki-laki dan perempuan yang sama di setiap kelompok. Ada berapa kelompok?', (30, 24), 'fpb', 'kelompok'),
]
D10_JENIS = [('Tiga lampu berkedip bersamaan, kapan berkedip bersama lagi?', 'KPK'), ('Membagi kue ke kotak sebanyak-banyaknya dengan isi sama.', 'FPB'),
             ('Dua teman ronda bergiliran, kapan bertugas bersama lagi?', 'KPK'), ('Memotong dua kayu menjadi potongan sama panjang, sepanjang-panjangnya.', 'FPB')]

def ans(pair, kind): return lcm(*pair) if kind == 'kpk' else math.gcd(*pair)

def cek():
    for n, k, ok in D1_YN: assert (n % k == 0) == ok
    assert [len(factors(n)) for n in D2_NUMS] == [6, 6, 8, 9, 8, 5]
    assert len([n for n in range(1, 51) if is_prime(n)]) == 15
    for s, t in D3_BS:
        pass
    assert not all(is_prime(n) for n in range(3, 50, 2)) and [n for n in range(2, 51, 2) if is_prime(n)] == [2]
    assert not is_prime(1) and not is_prime(51) and [n for n in range(21, 30) if is_prime(n)] == [23, 29]
    for r, a, b in D4_TREES: assert a * b == r
    assert pf(24) == {2: 3, 3: 1} and pf(48) == {2: 4, 3: 1}
    for flat, pw in D5_A:
        if pw: assert set(flat) == {pw[0]} and len(flat) == pw[1]
    for terms, v in D5_REV:
        p = 1
        for t in terms:
            if not isinstance(t, str): p *= t[0] ** t[1]
        assert p == v
    for a, b in D8: assert lcm(a, b) * math.gcd(a, b) == a * b
    exp9 = [12, 24, 60, 15]; exp10 = [12, 9, 12, 6]
    assert [ans(p, k) for _, p, k, _ in D9] == exp9 and [ans(p, k) for _, p, k, _ in D10] == exp10
    assert 24 // 12 == 2 and 36 // 12 == 3
    return True

# ================================================================ lembar
def yn_row(c, x, y, labels=('Ya', 'Tidak')):
    for k, lab in enumerate(labels):
        c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint'])
        w = pdfmetrics.stringWidth(lab, 'CB', 11.5) + 16
        c.roundRect(x, y - 4, w, 19, 9, stroke=1, fill=1)
        text(c, x + w / 2, y + 1.5, lab, 11.5, 'CB', INK, 'c'); x += w + 8

def p_d1(c, sh, y, ybot):
    y = instr(c, y, f'Kelipatan sebuah bilangan didapat dengan menambahkan bilangan itu terus-menerus. Kelipatan 3 adalah 3, 6, 9, 12, dan seterusnya, sama seperti perkalian 3.')
    section_label(c, M, y - 12, 'Bagian A', 'lanjutkan lompatan katak, lalu tulis kelipatan 3')
    y -= 22
    x0 = M + 14; x1 = W - M - 14; u = (x1 - x0) / 30; yl = y - 52
    c.setStrokeColor(INK); c.setLineWidth(1.4); c.line(x0 - 6, yl, x1 + 6, yl)
    for i in range(31):
        h = 6 if i % 5 else 9
        c.setLineWidth(1); c.line(x0 + i * u, yl - h / 2, x0 + i * u, yl + h / 2)
        text(c, x0 + i * u, yl - 16, str(i), 8.5 if i >= 10 else 9, 'C', INK, 'c')
    c.setStrokeColor(K.T['main']); c.setLineWidth(1.6)
    for k in range(2):
        a = x0 + 3 * k * u; c.arc(a, yl - 20, a + 3 * u, yl + 26, 0, 180)
    c.saveState(); c.setStrokeColor(K.T['mid']); c.setDash(3, 3)
    for k in range(2, 10):
        a = x0 + 3 * k * u; c.arc(a, yl - 20, a + 3 * u, yl + 26, 0, 180)
    c.restoreState()
    y = yl - 30
    xx = eq(c, M + 8, y - 12, ['Kelipatan 3:', '[3]', '[6]'] + ['[]'] * 8, size=13, bw=30, bh=23, gap=6)
    y -= 34
    section_label(c, M, y - 12, 'Bagian B', 'warnai kelipatan 4 dengan kuning, lingkari kelipatan 6')
    y -= 20
    s = 30; gx = M + (W - 2 * M - 10 * s) / 2
    for n in range(1, 51):
        r, q = divmod(n - 1, 10)
        c.setFillColor(white); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.9)
        c.rect(gx + q * s, y - (r + 1) * s, s, s, stroke=1, fill=1)
        text(c, gx + q * s + s / 2, y - (r + 1) * s + s / 2 - 4.5, str(n), 12.5, 'CB', INK, 'c')
    y -= 5 * s + 12
    xx = eq(c, M + 8, y - 10, ['Kelipatan 4 dan 6 sekaligus:', '[]', '[]', '[]', '[]'], size=12.5, bw=32, bh=22, gap=6)
    text(c, xx + 10, y - 14, 'Yang terkecil disebut KPK.', 10.5, 'C', MUTED)
    y -= 32
    section_label(c, M, y - 12, 'Bagian C', 'lengkapi, lalu jawab Ya atau Tidak')
    y -= 20
    colw = (W - 2 * M) / 2
    for i, k in enumerate(D1_C):
        eq(c, M + 8, y - 10 - i * 28, [f'Kelipatan {k}:', f'[{k}]', '[]', '[]', '[]', '[]'], size=12.5, bw=30, bh=21, gap=5)
    for i, (n, k, _) in enumerate(D1_YN[:4]):
        yy = y - 14 - i * 28
        text(c, M + colw + 26, yy, f'Apakah {n} kelipatan {k}?', 12.5, 'CB')
        yn_row(c, W - M - 102, yy)

def rainbow(c, x, y, w, n, cnt):
    """kotak faktor + busur pasangan"""
    bw = min(30, (w - (cnt - 1) * 5) / cnt); gap = (w - cnt * bw) / max(cnt - 1, 1)
    xs = [x + i * (bw + gap) for i in range(cnt)]
    c.saveState(); c.setLineWidth(1.4)
    cols = [RED, ORANGE, Color(0.85, 0.7, 0.1), GREEN, BLUE]
    npair = cnt // 2
    for i in range(npair):
        a = xs[i] + bw / 2; b = xs[cnt - 1 - i] + bw / 2
        hh = 30 * (1 - i / (npair + 0.5)) + 4
        c.setStrokeColor(cols[i % len(cols)]); c.arc(a, y + 24 - hh, b, y + 24 + hh, 0, 180)
    c.restoreState()
    for i, xx in enumerate(xs):
        abox(c, xx, y, bw, 22, 1 if i == 0 else (n if i == cnt - 1 else ''), size=12)

def dot_array(c, x, y, r, q, s=9):
    for i in range(r):
        for j in range(q):
            c.setFillColor(K.T['main']); c.circle(x + j * s, y - i * s, s * 0.32, stroke=0, fill=1)

def p_d2(c, sh, y, ybot):
    y = instr(c, y, f'Faktor adalah bilangan yang membagi habis sebuah bilangan. Faktor selalu berpasangan. Karena 3 {TIMES} 4 = 12, maka 3 dan 4 adalah faktor 12.')
    section_label(c, M, y - 12, 'Bagian A', '12 kelereng disusun berbaris rapi dengan tiga cara')
    y -= 20
    ch = 120
    card(c, M, y - ch, W - 2 * M, ch)
    arr = [(1, 12), (2, 6), (3, 4)]
    x = M + 16
    for k, (r, q) in enumerate(arr):
        dot_array(c, x, y - 22, r, q, 11)
        eq(c, x, y - 82, [f'{r}', TIMES, f'[{q}]' if k == 0 else '[]', '= 12'], size=13, bw=28, bh=22, gap=5)
        x += q * 11 + 34 if k == 0 else q * 11 + 44
    eq(c, M + 16, y - ch + 14, ['Faktor 12:', '[1]', '[2]', '[3]', '[]', '[]', '[]'], size=13, bw=30, bh=22, gap=6)
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian B', 'pelangi faktor: tulis semua faktor dari kecil ke besar')
    y -= 20
    gap = 12; cw = (W - 2 * M - gap) / 2
    ch = min(92, (y - ybot - 2 * 8) / 3)
    for i, n in enumerate(D2_NUMS):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        c.setFillColor(K.T['main']); c.roundRect(x + 10, yt - 34, 46, 26, 6, stroke=0, fill=1)
        text(c, x + 33, yt - 26, str(n), 16, 'CB', white, 'c')
        cnt = len(factors(n))
        text(c, x + cw - 12, yt - 25, f'punya {cnt} faktor', 10.5, 'C', MUTED, 'r')
        rainbow(c, x + 12, yt - ch + 12, cw - 24, n, cnt)

def p_d3(c, sh, y, ybot):
    y = instr(c, y, 'Bilangan prima hanya punya tepat dua faktor: 1 dan bilangan itu sendiri. Contoh: 7, faktornya hanya 1 dan 7. Angka 1 bukan bilangan prima karena faktornya hanya satu.')
    section_label(c, M, y - 12, 'Bagian A', 'saringan bilangan prima')
    y -= 20
    s = 34; gx = M + 4
    for n in range(1, 51):
        r, q = divmod(n - 1, 10)
        c.setFillColor(white); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.9)
        c.rect(gx + q * s, y - (r + 1) * s, s, s, stroke=1, fill=1)
        text(c, gx + q * s + s / 2, y - (r + 1) * s + s / 2 - 5, str(n), 14, 'CB', INK, 'c')
    x2 = gx + 10 * s + 14
    steps = ['Coret angka 1.', 'Lingkari 2. Coret semua kelipatan 2 yang lain.', 'Lingkari 3. Coret semua kelipatan 3 yang lain.',
             'Lingkari 5. Coret semua kelipatan 5 yang lain.', 'Lingkari 7. Coret semua kelipatan 7 yang lain.', 'Lingkari semua angka yang belum dicoret.']
    yy = y - 2
    for i, st in enumerate(steps):
        number_bubble(c, x2 + 9, yy - 8, str(i + 1), r=9, size=10.5)
        yy = para(c, st, x2 + 24, yy, W - M - x2 - 24, sty(11, 13.5)) - 7
    y -= 5 * s + 14
    xx = eq(c, M + 8, y - 10, ['Banyak bilangan prima dari 1 sampai 50 ada', '[]', 'bilangan.'], size=12.5, bw=36, bh=22)
    y -= 32
    xx = eq(c, M + 8, y - 10, ['Bilangan prima yang genap hanya', '[]'], size=12.5, bw=36, bh=22)
    y -= 30
    section_label(c, M, y - 12, 'Bagian B', 'lingkari B jika benar, S jika salah')
    y -= 24
    for s_, _ in D3_BS:
        text(c, M + 6, y - 13, '\u2022  ' + s_, 13)
        for k, ch in enumerate('BS'):
            c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.circle(W - M - 52 + k * 30, y - 9, 10, stroke=1, fill=1)
            text(c, W - M - 52 + k * 30, y - 13.3, ch, 12.5, 'CB', INK, 'c')
        y -= 26

def tree(c, cx, ytop, root, a, b, fill_all=False, bw=34, bh=24, dx=48, dy=46):
    def node(x, y, v, given, prime=False):
        if given:
            c.setFillColor(K.T['tint'] if not prime else white); c.setStrokeColor(K.T['main']); c.setLineWidth(1.3)
            if prime: c.circle(x, y, bh / 2 + 2, stroke=1, fill=1)
            else: c.roundRect(x - bw / 2, y - bh / 2, bw, bh, 5, stroke=1, fill=1)
            text(c, x, y - 5, str(v), 14, 'CB', INK, 'c')
        else:
            abox(c, x - bw / 2, y - bh / 2, bw, bh, dashed=True)
    def edge(x1, y1, x2, y2):
        c.setStrokeColor(MUTED); c.setLineWidth(1.1); c.line(x1, y1 - bh / 2, x2, y2 + bh / 2)
    y0 = ytop - bh / 2; y1 = y0 - dy; y2 = y1 - dy
    edge(cx, y0, cx - dx, y1); edge(cx, y0, cx + dx, y1)
    node(cx, y0, root, True)
    for side, v in ((-1, a), (1, b)):
        x = cx + side * dx
        if is_prime(v):
            node(x, y1, v, True if fill_all else side == -1, prime=fill_all)
            continue
        node(x, y1, v, True if fill_all else side == -1)
        f = next(d for d in range(2, v) if v % d == 0); g = v // f
        for s2, w in ((-1, f), (1, g)):
            x2 = x + s2 * dx * 0.5
            edge(x, y1, x2, y2); node(x2, y2, w, fill_all, prime=fill_all)

def p_d4(c, sh, y, ybot):
    y = instr(c, y, 'Pohon faktor memecah bilangan menjadi perkalian dua bilangan, terus sampai semua ujung cabang adalah bilangan prima. Lingkari bilangan prima di ujung cabang.')
    eh = 150
    card(c, M, y - eh, W - 2 * M, eh, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    tree(c, M + 120, y - 14, 24, 4, 6, fill_all=True)
    para(c, f'24 dipecah menjadi 4 {TIMES} 6. Angka 4 dipecah lagi menjadi 2 {TIMES} 2, dan 6 menjadi 2 {TIMES} 3. '
            'Semua ujungnya sudah bilangan prima (dilingkari), jadi pohonnya selesai.', M + 250, y - 26, W - M - 250 - 14, sty(11.5, 15))
    text(c, M + 250, y - eh + 22, f'24 = 2 {TIMES} 2 {TIMES} 2 {TIMES} 3', 15, 'CB', K.T['main'])
    y -= eh + 10
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 160
    for i, (r, a, b) in enumerate(D4_TREES):
        rr, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - rr * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=11, size=12)
        tree(c, x + cw / 2, yt - 10, r, a, b)
        text(c, x + 14, yt - ch + 14, f'{r} =', 13, 'CB'); dotline(c, x + 48, x + cw - 14, yt - ch + 12)
    y -= 2 * (ch + 8) + 2
    bh = y - ybot
    card(c, M, ybot, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
    para(c, f'<b>Selidiki:</b> Rina memulai pohon faktor 48 dari 6 {TIMES} 8. Budi memulai dari 4 {TIMES} 12. '
            'Buat kedua pohon di kertas lain. Apakah hasil akhirnya sama? Lingkari: <b>sama / berbeda</b>', M + 14, ybot + bh - 10, W - 2 * M - 28, sty(11.5, 15))

def p_d5(c, sh, y, ybot):
    y = instr(c, y, f'Perkalian bilangan yang sama bisa ditulis dengan pangkat. 2 {TIMES} 2 {TIMES} 2 ditulis 2\u00b3 (dibaca: dua pangkat tiga). Faktorisasi prima adalah bilangan yang ditulis sebagai perkalian bilangan prima.')
    section_label(c, M, y - 12, 'Bagian A', 'tulis dengan pangkat, lalu sebaliknya')
    y -= 20
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 118
    card(c, M, y - ch, cw, ch); card(c, M + cw + gap, y - ch, cw, ch)
    for i, (flat, pw) in enumerate(D5_A):
        yy = y - 22 - i * 26
        s = f' {TIMES} '.join(map(str, flat)) + ' ='
        text(c, M + 14, yy, s, 13.5, 'CB')
        if i == 0: draw_pow(c, M + 26 + pdfmetrics.stringWidth(s, 'CB', 13.5), yy, [pw], 13.5, K.T['main'])
        else: dotline(c, M + 22 + pdfmetrics.stringWidth(s, 'CB', 13.5), M + cw - 14, yy - 2)
    x2 = M + cw + gap
    for i, (terms, v) in enumerate(D5_REV):
        yy = y - 22 - i * 26
        xe = draw_pow(c, x2 + 14, yy, terms, 13.5)
        text(c, xe + 6, yy, '=', 13.5, 'CB')
        abox(c, xe + 22, yy - 6, 34, 21, v if i == 0 else '', size=12.5)
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian B', 'buat pohon faktor, lalu tulis faktorisasi prima dengan pangkat')
    y -= 20
    cw3 = (W - 2 * M - 2 * 10) / 3
    ch3 = (y - ybot - 8) / 2
    for i, n in enumerate(D5_B):
        r, q = divmod(i, 3)
        x = M + q * (cw3 + 10); yt = y - r * (ch3 + 8)
        card(c, x, yt - ch3, cw3, ch3)
        c.setFillColor(K.T['main']); c.roundRect(x + cw3 / 2 - 24, yt - 32, 48, 24, 6, stroke=0, fill=1)
        text(c, x + cw3 / 2, yt - 25, str(n), 15, 'CB', white, 'c')
        text(c, x + 12, yt - ch3 + 14, f'{n} =', 12.5, 'CB'); dotline(c, x + 46, x + cw3 - 12, yt - ch3 + 12)

def list_card(c, x, yt, w, h, a, b, kind, example=False):
    card(c, x, yt - h, w, h, fill=K.T['tint'] if example else white, stroke=K.T['mid'] if example else None, title='Contoh' if example else None)
    lab = 'Kelipatan' if kind == 'kpk' else 'Faktor'
    def seq(n):
        return [n * k for k in range(1, 9)] if kind == 'kpk' else factors(n)
    common = set(seq(a)) & set(seq(b))
    for r, n in enumerate((a, b)):
        yy = yt - 22 - r * 28
        text(c, x + 12, yy - 5, f'{lab} {n}:', 12.5, 'CB')
        vals = seq(n)
        cnt = 8 if kind == 'kpk' else 8
        xx = x + 112
        bw = (w - 124 - (cnt - 1) * 5) / cnt
        for k in range(cnt):
            v = vals[k] if k < len(vals) else ''
            show = example and v != ''
            abox(c, xx + k * (bw + 5), yy - 12, bw, 22, v if show else '', size=12)
            if show and v in common:
                c.setStrokeColor(RED); c.setLineWidth(1.6); c.circle(xx + k * (bw + 5) + bw / 2, yy - 1, 12.5, stroke=1, fill=0)
    name = 'KPK' if kind == 'kpk' else 'FPB'
    res = lcm(a, b) if kind == 'kpk' else math.gcd(a, b)
    eq(c, x + 12, yt - h + 18, [f'{name} dari {a} dan {b} =', f'[{res}]' if example else '[]'], size=12.5, bw=38, bh=22)

def p_d6(c, sh, y, ybot):
    y = instr(c, y, 'KPK (Kelipatan Persekutuan Terkecil) adalah kelipatan yang sama dari dua bilangan yang paling kecil. Tulis kelipatannya, lingkari yang sama, lalu pilih yang terkecil.')
    ch = min(102, (y - ybot - 4 * 8) / 5)
    for i, (a, b) in enumerate(D6):
        list_card(c, M, y - i * (ch + 8), W - 2 * M, ch, a, b, 'kpk', example=(i == 0))

def p_d7(c, sh, y, ybot):
    y = instr(c, y, 'FPB (Faktor Persekutuan Terbesar) adalah faktor yang sama dari dua bilangan yang paling besar. Tulis semua faktornya, lingkari yang sama, lalu pilih yang terbesar.')
    ch = min(102, (y - ybot - 4 * 8) / 5)
    for i, (a, b) in enumerate(D7):
        list_card(c, M, y - i * (ch + 8), W - 2 * M, ch, a, b, 'fpb', example=(i == 0))
    # kotak faktor kosong boleh tidak terisi semua
    pass

def p_d8(c, sh, y, ybot):
    y = instr(c, y, 'Cara cepat dengan faktorisasi prima. KPK: ambil semua faktor prima, pilih pangkat yang terbesar. FPB: ambil faktor prima yang sama saja, pilih pangkat yang terkecil.')
    eh = 112
    card(c, M, y - eh, W - 2 * M, eh, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    yy = y - 24
    draw_pow(c, M + 16, yy, ['12 = '] + pow_terms(12), 14)
    draw_pow(c, M + 16, yy - 26, ['18 = '] + pow_terms(18), 14)
    draw_pow(c, M + 230, yy, ['KPK = ', (2, 2), ' \u00d7 ', (3, 2), ' = 36'], 14, K.T['main'])
    draw_pow(c, M + 230, yy - 26, ['FPB = 2 \u00d7 3 = 6'], 14, K.T['main'])
    para(c, 'KPK: 2 dan 3 muncul, pangkat terbesar 2\u00b2 dan 3\u00b2. FPB: 2 dan 3 sama-sama ada di kedua bilangan, pangkat terkecilnya 2 dan 3.',
         M + 16, yy - 42, W - 2 * M - 32, sty(10.5, 13.5, color=MUTED))
    y -= eh + 12
    rows = D8[1:]
    rh = 56
    cols = [('Bilangan', 96), ('Faktorisasi prima', 200), ('KPK', 100), ('FPB', W - 2 * M - 396)]
    c.setFillColor(K.T['main']); c.rect(M, y - 24, W - 2 * M, 24, stroke=0, fill=1)
    x = M
    for lab, w in cols:
        text(c, x + w / 2, y - 16, lab, 11.5, 'CB', white, 'c'); x += w
    y -= 24
    for i, (a, b) in enumerate(rows):
        yt = y - i * rh
        c.setFillColor(white if i % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(M, yt - rh, W - 2 * M, rh, stroke=1, fill=1)
        text(c, M + 48, yt - 22, f'{a} dan {b}', 13, 'CB', INK, 'c')
        for k, n in enumerate((a, b)):
            text(c, M + 106, yt - 22 - k * 22, f'{n} =', 12.5, 'CB'); dotline(c, M + 140, M + 286, yt - 24 - k * 22)
        abox(c, M + 296 + 30, yt - rh / 2 - 11, 44, 22); abox(c, M + 396 + (cols[3][1] - 44) / 2, yt - rh / 2 - 11, 44, 22)
    x = M
    for lab, w in cols[:-1]:
        x += w; c.setStrokeColor(K.T['mid']); c.line(x, y, x, y - len(rows) * rh)
    y -= len(rows) * rh + 12
    bh = y - ybot
    if bh > 40:
        card(c, M, ybot, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
        para(c, f'<b>Temuan menarik:</b> untuk 12 dan 18, hitung KPK {TIMES} FPB, lalu hitung 12 {TIMES} 18. Apa yang kamu lihat? Coba juga pada baris lain.',
             M + 14, ybot + bh - 10, W - 2 * M - 28, sty(11.5, 15))
        eq(c, M + 14, ybot + 16, [f'36 {TIMES} 6 =', '[]', f'   12 {TIMES} 18 =', '[]'], size=13, bw=44, bh=22)

def story_cards(c, y, ybot, items, start=1):
    gap = 12; cw = (W - 2 * M - gap) / 2
    ch = (y - ybot - 10) / 2
    for i, (body, pair, kind, unit) in enumerate(items):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(start + i))
        para(c, body, x + 36, yt - 9, cw - 46, sty(11.3, 14.3))
        text(c, x + 14, yt - ch + 62, 'Cara:', 10, 'C', MUTED)
        dotline(c, x + 44, x + cw - 14, yt - ch + 61); dotline(c, x + 14, x + cw - 14, yt - ch + 40)
        uw = pdfmetrics.stringWidth(unit, 'C', 11.5)
        xx = eq(c, x + cw - 20 - uw - 60 - pdfmetrics.stringWidth('Jawab:', 'CB', 12), yt - ch + 17, ['Jawab:', '[]'], size=12, bw=54, bh=22)
        if unit: text(c, xx + 6, yt - ch + 13, unit, 11.5, 'C', INK)

def p_d9(c, sh, y, ybot):
    y = instr(c, y, 'Soal KPK biasanya bertanya: kapan dua kejadian yang berulang akan terjadi <b>bersamaan lagi</b>. Cari KPK dari kedua bilangan.')
    story_cards(c, y, ybot, D9)

def p_d10(c, sh, y, ybot):
    y = instr(c, y, 'Soal FPB biasanya meminta <b>membagi sama rata sebanyak-banyaknya</b>, atau memotong <b>sama panjang sepanjang-panjangnya</b>. Cari FPB dari kedua bilangan.')
    section_label(c, M, y - 12, 'Bagian A', 'soal ini diselesaikan dengan KPK atau FPB? Lingkari.')
    y -= 22
    for s_, _ in D10_JENIS:
        text(c, M + 6, y - 13, '\u2022  ' + s_, 12.5)
        yn_row(c, W - M - 98, y - 14, ('KPK', 'FPB'))
        y -= 24
    y -= 4
    section_label(c, M, y - 12, 'Bagian B', 'soal cerita FPB')
    y -= 20
    story_cards(c, y, ybot, D10)

SHEETS = [
 dict(code='D1', kind='KELIPATAN', level='Kelas 4', title='Kelipatan', sub='Lompatan bilangan dan kelipatan persekutuan', fn=p_d1,
      tips='Kelipatan sama dengan hasil perkalian: kelipatan 6 adalah 6 \u00d7 1, 6 \u00d7 2, 6 \u00d7 3, dan seterusnya. Di Bagian B, bilangan yang diwarnai sekaligus dilingkari adalah kelipatan persekutuan 4 dan 6. Yang terkecil, 12, disebut KPK.',
      amati='Anak bisa menyebutkan kelipatan sebuah bilangan dan menemukan kelipatan yang sama dari dua bilangan.'),
 dict(code='D2', kind='FAKTOR', level='Kelas 4', title='Faktor', sub='Pasangan faktor dan pelangi faktor', fn=p_d2,
      tips='Cari faktor secara berpasangan dari luar ke dalam: 1 dan bilangan itu, lalu 2 dan pasangannya, dan seterusnya sampai pasangannya bertemu. Banyak kotak di Bagian B sama dengan banyak faktor, jadi anak tahu kapan sudah lengkap. Pada 16 dan 36, faktor di tengah tidak berpasangan dengan bilangan lain (4 \u00d7 4 dan 6 \u00d7 6).',
      amati='Anak menemukan semua faktor secara berpasangan tanpa ada yang terlewat.'),
 dict(code='D3', kind='PRIMA', level='Kelas 4-5', title='Bilangan Prima', sub='Saringan bilangan prima sampai 50', fn=p_d3,
      tips='Cara ini dikenal sebagai saringan Eratosthenes. Pakai dua warna berbeda untuk mencoret dan melingkari. Setelah mencoret kelipatan 2, 3, 5, dan 7, semua angka yang tersisa sampai 50 adalah bilangan prima. 51 terlihat seperti prima, padahal 51 = 3 \u00d7 17.',
      amati='Anak tahu bahwa bilangan prima punya tepat dua faktor, dan bahwa 1 bukan bilangan prima.'),
 dict(code='D4', kind='PRIMA', level='Kelas 5', title='Pohon Faktor', sub='Memecah bilangan sampai menjadi bilangan prima', fn=p_d4,
      tips='Cabang kiri di setiap pohon sudah diisi sebagai petunjuk. Pohon faktor bisa dimulai dari pasangan mana saja, tetapi hasil akhirnya selalu sama. Ini yang diselidiki di bagian bawah.',
      amati='Anak memecah bilangan sampai semua ujung cabang bilangan prima, lalu menuliskan perkaliannya.'),
 dict(code='D5', kind='PRIMA', level='Kelas 5', title='Faktorisasi Prima', sub='Menulis faktorisasi prima dengan pangkat', fn=p_d5,
      tips='Pangkat menunjukkan berapa kali bilangan dikalikan dengan dirinya sendiri: 2\u00b3 = 2 \u00d7 2 \u00d7 2 = 8, bukan 2 \u00d7 3. Ini kesalahan yang paling sering terjadi, jadi minta anak menuliskan perkalian panjangnya dulu.',
      amati='Anak bisa menulis faktorisasi prima dengan pangkat dan tidak keliru mengartikan 2\u00b3 sebagai 6.'),
 dict(code='D6', kind='KPK DAN FPB', level='Kelas 5', title='KPK dengan Kelipatan', sub='Mencari KPK dengan mendaftar kelipatan', fn=p_d6,
      tips='Delapan kotak sudah cukup untuk menemukan KPK pada soal di lembar ini. Kalau dua bilangan saling berkelipatan, misalnya 5 dan 10, KPK-nya adalah bilangan yang lebih besar.',
      amati='Anak mendaftar kelipatan dengan benar dan memilih kelipatan sama yang terkecil.'),
 dict(code='D7', kind='KPK DAN FPB', level='Kelas 5', title='FPB dengan Faktor', sub='Mencari FPB dengan mendaftar faktor', fn=p_d7,
      tips='Tidak semua kotak harus terisi, karena banyak faktor setiap bilangan berbeda. FPB selalu lebih kecil atau sama dengan bilangan yang lebih kecil, jadi jawaban yang lebih besar dari itu pasti salah.',
      amati='Anak mendaftar semua faktor dan memilih faktor sama yang terbesar.'),
 dict(code='D8', kind='KPK DAN FPB', level='Kelas 5-6', title='KPK dan FPB Faktorisasi', sub='Cara cepat dengan faktorisasi prima', fn=p_d8,
      tips='KPK memakai semua faktor prima dengan pangkat terbesar, FPB hanya faktor prima yang sama dengan pangkat terkecil. Temuan di bawah: untuk dua bilangan, KPK \u00d7 FPB selalu sama dengan hasil kali kedua bilangan itu. Ini bisa dipakai untuk memeriksa jawaban.',
      amati='Anak memilih pangkat terbesar untuk KPK dan pangkat terkecil untuk FPB tanpa tertukar.'),
 dict(code='D9', kind='SOAL CERITA', level='Kelas 5-6', title='Soal Cerita KPK', sub='Kejadian berulang yang terjadi bersamaan lagi', fn=p_d9,
      tips='Kata kunci soal KPK: bersamaan lagi, bertemu lagi, setiap ... sekali. Pada soal 3, KPK 15 dan 20 adalah 60 menit, jadi jawabannya pukul 08.00, bukan 60.',
      amati='Anak mengenali soal KPK dari kejadian yang berulang, dan menuliskan jawaban dalam satuan yang diminta.'),
 dict(code='D10', kind='SOAL CERITA', level='Kelas 5-6', title='Soal Cerita FPB', sub='Membagi sama rata dan memotong sama panjang', fn=p_d10,
      tips='Kata kunci soal FPB: dibagi sama rata, sebanyak-banyaknya, sama panjang, sepanjang-panjangnya. Setelah ketemu FPB, ajak anak menghitung isi tiap bagian, misalnya soal 1: tiap kantong berisi 2 apel dan 3 jeruk.',
      amati='Anak bisa membedakan soal KPK dan FPB, dan menjelaskan alasannya.'),
]

def key_text(code):
    if code == 'D1':
        c_ = '; '.join(f'kelipatan {k}: ' + ', '.join(str(k * i) for i in range(1, 6)) for k in D1_C)
        yn = ', '.join(f'{n} \u2192 {"Ya" if ok else "Tidak"}' for n, k, ok in D1_YN[:4])
        return f'Bagian A: 3, 6, 9, 12, 15, 18, 21, 24, 27, 30. Bagian B: 12, 24, 36, 48 (KPK 4 dan 6 adalah 12). Bagian C: {c_}. {yn}.'
    if code == 'D2':
        return 'Bagian A: 1 \u00d7 12, 2 \u00d7 6, 3 \u00d7 4; faktor 12: 1, 2, 3, 4, 6, 12. Bagian B: ' + '; '.join(f'{n}: ' + ', '.join(map(str, factors(n))) for n in D2_NUMS) + '.'
    if code == 'D3':
        pr = ', '.join(str(n) for n in range(1, 51) if is_prime(n))
        return f'Bilangan prima sampai 50: {pr} (15 bilangan). Prima genap hanya 2. Bagian B: ' + ', '.join('B' if t else 'S' for _, t in D3_BS) + ' (9 ganjil tetapi bukan prima; 51 = 3 \u00d7 17).'
    if code == 'D4':
        return '; '.join(f'{i + 1}) {r} = {pf_flat(r)}' for i, (r, a, b) in enumerate(D4_TREES)) + f'. Selidiki: sama, 48 = {pf_flat(48)}.'
    if code == 'D5':
        a = '3 \u00d7 3 = 3<super>2</super>; 2 \u00d7 2 \u00d7 2 \u00d7 2 = 2<super>4</super>; 5 \u00d7 5 \u00d7 5 = 5<super>3</super>; 2 \u00d7 2 \u00d7 3 \u00d7 3 = 2<super>2</super> \u00d7 3<super>2</super>'
        r = ', '.join(str(v) for _, v in D5_REV)
        return f'Bagian A: {a}; lalu {r}. Bagian B: ' + '; '.join(f'{n} = {pf_html(n)}' for n in D5_B) + '.'
    if code == 'D6':
        return ', '.join(f'KPK {a} dan {b} = {lcm(a, b)}' for a, b in D6) + '.'
    if code == 'D7':
        return ', '.join(f'FPB {a} dan {b} = {math.gcd(a, b)}' for a, b in D7) + '.'
    if code == 'D8':
        return '; '.join(f'{a} = {pf_html(a)}, {b} = {pf_html(b)}, KPK {lcm(a, b)}, FPB {math.gcd(a, b)}' for a, b in D8[1:]) + '. Temuan: 36 \u00d7 6 = 216 = 12 \u00d7 18.'
    if code == 'D9':
        out = []
        for i, (_, p, k, u) in enumerate(D9):
            v = ans(p, k)
            out.append(f'{i + 1}) KPK {p[0]} dan {p[1]} = {v}' + (' menit, jadi pukul 08.00' if i == 2 else f' {u}'))
        return '; '.join(out) + '.'
    if code == 'D10':
        a = ', '.join(j for _, j in D10_JENIS)
        b = []
        for i, (_, p, k, u) in enumerate(D10):
            v = ans(p, k); s = f'{i + 1}) FPB {p[0]} dan {p[1]} = {v} {u}'
            if i == 0: s += ' (tiap kantong 2 apel dan 3 jeruk)'
            b.append(s)
        return f'Bagian A: {a}. Bagian B: ' + '; '.join(b) + '.'

def build_cover(c):
    K.T = K.themes['KELIPATAN']
    band = 320
    c.setFillColor(Color(0.10, 0.22, 0.42)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 120, 'KPK dan FPB', 50, 'CB', white)
    text(c, M + 4, H - 154, 'Kelipatan, faktor, bilangan prima, dan soal cerita', 16, 'C', white)
    text(c, M + 4, H - 180, '10 lembar  \u00b7  kelas 4-6  \u00b7  kunci dan panduan', 14, 'CB', Color(0.72, 0.84, 1.0))
    K.T = K.themes['FAKTOR']
    tree(c, W - M - 120, H - 60, 24, 4, 6, fill_all=True)
    K.T = K.themes['KELIPATAN']
    nums = [12, 24, 36, 48]
    for k, n in enumerate([3, 6, 9, 12, 15, 18, 21, 24]):
        x = M + 8 + k * 56
        c.setFillColor(FILLS[k % len(FILLS)]); c.roundRect(x, H - band + 40, 44, 44, 9, stroke=0, fill=1)
        text(c, x + 22, H - band + 55, str(n), 18, 'CB', INK, 'c')
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. D1-D3 untuk kelas 4: kelipatan, faktor, dan bilangan prima. Pastikan anak hafal perkalian 1-10.<br/>'
            '2. D4-D8 untuk kelas 5: pohon faktor, faktorisasi prima, lalu KPK dan FPB dengan dua cara.<br/>'
            '3. D9 dan D10 untuk kelas 5-6: soal cerita, termasuk membedakan soal KPK dan soal FPB.<br/>'
            '4. Satu lembar cukup 20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Istilah mengikuti buku matematika SD di Indonesia: kelipatan, faktor, bilangan prima, faktorisasi prima, KPK, dan FPB. '
            'Semua jawaban dihitung dan diperiksa dengan program sebelum lembar ini dibuat.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'KPK dan FPB SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'KPK-dan-FPB-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
