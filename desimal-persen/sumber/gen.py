# -*- coding: utf-8 -*-
# deswara.id/worksheet: Desimal dan Persen kelas 5-6 SD (Q1-Q10).
# Materi mengikuti Matematika fase C Kurikulum Merdeka (bilangan: desimal, persen, hubungan pecahan-desimal-persen, operasi desimal, persen dalam masalah sehari-hari).
# Semua jawaban dihitung ulang oleh cek() dengan bilangan pecahan tepat (Fraction) sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys
from fractions import Fraction as Fr
from decimal import Decimal as D
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok_umum import *

K.series = 'DESIMAL DAN PERSEN'
K.themes = {
 'DESIMAL':     dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'MEMBANDINGKAN': dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'BERHITUNG':   dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'PERSEN':      dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'SOAL CERITA': dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['DESIMAL']

def dk(x):
    """Decimal/str ke tulisan koma: D('0.70') -> '0,7'"""
    x = D(str(x)).normalize()
    s = format(x, 'f')
    if '.' in s:
        a, b = s.split('.'); return angka(int(a)) + ',' + b
    return angka(int(s))

# ================================================================ gambar
def strip10(c, x, y, w, h, k, col):
    cw = w / 10
    for i in range(10):
        c.setFillColor(col if i < k else white); c.setStrokeColor(INK); c.setLineWidth(0.9)
        c.rect(x + i * cw, y, cw, h, stroke=1, fill=1)

def grid100(c, x, y, s, k, col):
    """kotak 10 x 10, diwarnai per kolom (satu kolom = sepersepuluh)"""
    cs = s / 10
    for i in range(100):
        q, r = divmod(i, 10)            # q kolom, r baris dari atas
        c.setFillColor(col if i < k else white); c.setStrokeColor(GRAY); c.setLineWidth(0.5)
        c.rect(x + q * cs, y + s - (r + 1) * cs, cs, cs, stroke=1, fill=1)
    c.setStrokeColor(INK); c.setLineWidth(1.1); c.rect(x, y, s, s, stroke=1, fill=0)

def numline(c, x0, x1, y, a, b, step, label_at, marks, size=11.5):
    """garis bilangan dari a ke b (Fraction), garis kecil tiap step; label_at = nilai yang diberi angka; marks = {huruf: nilai}"""
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.4); c.line(x0 - 8, y, x1 + 8, y)
    n = int((b - a) / step)
    for i in range(n + 1):
        v = a + step * i; xx = x0 + (x1 - x0) * i / n
        big = v in label_at
        c.setLineWidth(1.3 if big else 0.8); c.line(xx, y - (8 if big else 5), xx, y + (8 if big else 5))
        if big: text(c, xx, y - 22, dk(D(v.numerator) / D(v.denominator)), size, 'CB', INK, 'c')
    for lab, v in marks.items():
        xx = x0 + (x1 - x0) * float((v - a) / (b - a))
        c.setFillColor(K.T['main']); c.circle(xx, y, 3.6, stroke=0, fill=1)
        c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.circle(xx, y + 22, 9, stroke=1, fill=1)
        text(c, xx, y + 18, lab, 11.5, 'CB', K.T['main'], 'c')
        c.setLineWidth(0.8); c.line(xx, y + 13, xx, y + 5)
    c.restoreState()

def bersusun(c, x, ytop, a, b, op, cw=20, rh=26):
    """penjumlahan/pengurangan bersusun desimal dengan koma sejajar; a, b string seperti '4,6'"""
    def parts(s):
        i, f = (s.split(',') + [''])[:2]; return i, f
    ia, fa = parts(a); ib, fb = parts(b)
    ni = max(len(ia), len(ib)) + 1; nf = max(len(fa), len(fb))
    xc = x + ni * cw + 8           # posisi koma
    def put(row, ip, fp):
        yy = ytop - (row + 1) * rh + 8
        for k, ch in enumerate(reversed(ip)): text(c, xc - 6 - k * cw - cw / 2, yy, ch, 16, 'CB', INK, 'c')
        if fp != '' or nf: text(c, xc - 2, yy, ',' if fp != '' else '', 16, 'CB', INK, 'c')
        for k, ch in enumerate(fp): text(c, xc + 4 + k * cw + cw / 2, yy, ch, 16, 'CB', INK, 'c')
    put(0, ia, fa); put(1, ib, fb)
    text(c, x + 2, ytop - 2 * rh + 8, op, 16, 'CB', K.T['main'])
    xe = xc + 4 + nf * cw
    c.setStrokeColor(INK); c.setLineWidth(1.3); c.line(x, ytop - 2 * rh - 2, xe + 4, ytop - 2 * rh - 2)
    yb = ytop - 3 * rh - 6
    for k in range(ni):
        abox(c, xc - 6 - (k + 1) * cw + 1, yb, cw - 2, rh - 2, dashed=True)
    text(c, xc - 2, yb + 7, ',', 16, 'CB', INK, 'c')
    for k in range(nf):
        abox(c, xc + 4 + k * cw + 1, yb, cw - 2, rh - 2, dashed=True)
    return xe

def pv_table(c, x, ytop, nums, rh=30, show_first=True):
    cols = ['Bilangan', 'Puluhan', 'Satuan', ',', 'Persepuluhan', 'Perseratusan']
    widths = [100, 80, 80, 26, 110, 110]
    rows = []
    for i, s in enumerate(nums):
        ip, fp = (s.split(',') + [''])[:2]
        ip = ip.rjust(2, ' '); fp = fp.ljust(2, ' ')
        digs = [ip[0].strip(), ip[1].strip(), ',', fp[0].strip(), fp[1].strip()]
        if i == 0 and show_first: rows.append([s] + [d if d else '' for d in digs])
        else: rows.append([s, None if digs[0] else '', None, ',', None if digs[3] else '', None if digs[4] else ''])
    return table2(c, x, ytop, cols, rows, widths, rh, 14)

# ================================================================ data
Q1_STRIP = [7, 3, 9, 5]
Q1_MORE = [(1, 4), (2, 6)]
Q2_GRID = [23, 45, 7, 60]
Q3_NUM = ['12,45', '3,07', '40,6', '0,93', '25,18']
Q5_CMP = [('0,7', '0,65'), ('0,3', '0,30'), ('1,09', '1,1'), ('2,5', '2,45'), ('0,08', '0,8'), ('3,40', '3,4'), ('5,61', '5,16'), ('0,99', '1')]
Q5_URUT = [['0,6', '0,06', '0,66', '0,16'], ['1,25', '1,5', '1,05', '1,52'], ['3,4', '3,04', '4,3', '3,44']]
Q6_A = [(1, 2, 10), (2, 5, 10), (1, 4, 100), (3, 4, 100), (7, 20, 100), (9, 25, 100)]
Q6_B = ['0,8', '0,25', '0,15', '0,04']
Q6_C = [(2, 1, 2), (1, 3, 4), (3, 2, 5)]
Q7_SUS = [('3,45', '2,32', '+'), ('4,6', '1,75', '+'), ('12,8', '5,46', '+'), ('7,25', '3,12', MINUS), ('9,4', '2,65', MINUS), ('10', '3,6', MINUS)]
Q7_DAT = [('0,5', '+', '0,25'), ('1,2', MINUS, '0,7'), ('2,75', '+', '0,25'), ('5', MINUS, '0,45')]
Q8_GRID = [30, 45, 8, 75]
Q9_ROWS = [('F', Fr(1, 2)), ('F', Fr(3, 10)), ('D', Fr(1, 4)), ('P', Fr(3, 5)), ('F', Fr(3, 4)), ('D', Fr(1, 20)), ('P', Fr(3, 25)), ('F', Fr(1, 5))]
Q10_PCT = [(10, 80), (25, 40), (50, 36), (20, 150), (75, 60), (5, 200)]

def cv(s):
    return D(s.replace(',', '.'))

def fr_dec(f):
    return dk(D(f.numerator) / D(f.denominator))

def fr_str(f):
    return f'{f.numerator}/{f.denominator}'

COL = [Color(0.30, 0.60, 0.93), Color(0.98, 0.60, 0.20), Color(0.38, 0.72, 0.30), Color(0.60, 0.42, 0.85)]

# ================================================================ blok khusus
def blk_strip(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    rh = 50
    for i, k in enumerate(b['data']):
        yy = y - i * rh
        number_bubble(c, M + 12, yy - 16, 'abcd'[i], r=10, size=12)
        strip10(c, M + 32, yy - 30, 270, 28, k, COL[i])
        eqx(c, M + 322, yy - 16, ['=', 'F:[]/10', '=', '[]'], 15, bw=50)
    return y - len(b['data']) * rh - 4

def blk_strip2(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    rh = 44
    for i, (whole, k) in enumerate(b['data']):
        yy = y - i * rh
        number_bubble(c, M + 12, yy - 16, 'ef'[i], r=10, size=12)
        x = M + 32; sw = min(150, (W - 2 * M - 140) / (whole + 1) - 8)
        for j in range(whole + 1):
            strip10(c, x, yy - 30, sw, 28, 10 if j < whole else k, COL[(i + 2) % 4]); x += sw + 8
        eqx(c, x + 10, yy - 16, ['=', '[]'], 15, bw=56)
    return y - len(b['data']) * rh - 4

def blk_grids(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    n = len(b['data']); gw = (W - 2 * M) / n; s = b.get('s', 104)
    for i, k in enumerate(b['data']):
        x = M + i * gw + (gw - s) / 2
        number_bubble(c, x - 10, y - 8, 'abcd'[i], r=10, size=12)
        grid100(c, x + 8, y - s - 4, s, k, COL[i])
        toks = b['toks']
        w_ = eqx_w(toks, 14, bw=46)
        eqx(c, M + i * gw + (gw - w_) / 2, y - s - 36, toks, 14, bw=46)
    return y - s - 62

def blk_lines(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    for (a, bb, step, labs, marks) in b['garis']:
        numline(c, M + 30, W - M - 30, y - 44, a, bb, step, labs, marks)
        y -= 82
        x = M + 30
        for lab in marks:
            text(c, x, y - 4, lab + ' =', 13, 'CB', K.T['main']); abox(c, x + 26, y - 12, 58, 22, dashed=True); x += (W - 2 * M - 60) / len(marks)
        y -= 36
    return y

def blk_pv(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    yb = pv_table(c, (W - 506) / 2, y, b['nums'], 28)
    return yb - 12

def blk_banding(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    pairs = b['pairs']; ncol = 4; cw = (W - 2 * M) / ncol; rh = 38
    for i, (p, q) in enumerate(pairs):
        r, k = divmod(i, ncol)
        cx = M + k * cw + cw / 2; cy = y - r * rh - 18
        if i == 0: toks = [p, '(' + b['contoh'] + ')', q]
        else: toks = [p, '()', q]
        w_ = eqx_w(toks, 15); eqx(c, cx - w_ / 2, cy, toks, 15)
    return y - ((len(pairs) + ncol - 1) // ncol) * rh - 4

def blk_susun(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    items = b['items']; ncol = 3; cw = (W - 2 * M) / ncol; rh = 112
    for i, (p, q, op) in enumerate(items):
        r, k = divmod(i, ncol)
        x = M + k * cw; yt = y - r * rh
        card(c, x + 4, yt - rh + 8, cw - 8, rh - 10, fill=K.T['tint'], stroke=K.T['mid'])
        number_bubble(c, x + 18, yt - 16, str(i + 1), r=9, size=11)
        bersusun(c, x + 40, yt - 6, p, q, op)
    return y - ((len(items) + ncol - 1) // ncol) * rh - 2

def blk_konversi(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    rows = []
    for i, (kind, f) in enumerate(b['rows']):
        full = ['F:' + fr_str(f), fr_dec(f), f'{f * 100}%']
        if i == 0: rows.append(full)
        else: rows.append([full[j] if 'FDP'[j] == kind else ('F:[]/[]' if j == 0 else None) for j in range(3)])
    yb = table2(c, (W - 390) / 2, y, ['Pecahan', 'Desimal', 'Persen'], rows, [130, 130, 130], b.get('rh', 40), 13.5, hh=24)
    return yb - 12

EXTRA.update(strip=blk_strip, strip2=blk_strip2, grids=blk_grids, lines=blk_lines, pv=blk_pv, banding=blk_banding, susun=blk_susun, konversi=blk_konversi)

F = Fr
SHEETS = [
 dict(code='Q1', kind='DESIMAL', level='Kelas 5', title='Persepuluhan', sub='Satu dibagi sepuluh bagian sama',
      ayo='Satu batang dibagi menjadi 10 bagian yang sama. Satu bagian adalah 1/10, ditulis 0,1 dan dibaca nol koma satu.',
      blok=[dict(t='strip', judul='Bagian A', sub='tulis pecahan dan desimal bagian yang berwarna', data=Q1_STRIP),
            dict(t='strip2', judul='Bagian B', sub='lebih dari satu: batang penuh bernilai 1', data=Q1_MORE),
            dict(t='isian', judul='Bagian C', rows=[('Tujuh persepuluh ditulis', '', '0,7'), ('Dua koma lima ditulis', '', '2,5'),
                                                    ('0,9 dibaca', '', 'nol koma sembilan'), ('Banyak persepuluhan dalam 1 utuh:', 'persepuluhan', '10')], panjang=120)],
      tips='Bacakan desimal dengan benar: 0,7 dibaca nol koma tujuh, bukan nol koma tujuh puluh. Tunjukkan bahwa 10 bagian berwarna sama dengan satu batang penuh, jadi 10 persepuluhan sama dengan 1.',
      amati='Anak menulis bagian berwarna sebagai pecahan persepuluhan dan desimal, termasuk yang lebih dari satu.'),
 dict(code='Q2', kind='DESIMAL', level='Kelas 5', title='Perseratusan', sub='Satu dibagi seratus kotak kecil',
      ayo='Kotak besar dibagi menjadi 100 kotak kecil. Satu kotak kecil adalah 1/100, ditulis 0,01. Satu kolom berisi 10 kotak kecil, sama dengan 0,1.',
      blok=[dict(t='grids', judul='Bagian A', sub='hitung kotak berwarna, lalu tulis pecahan dan desimalnya', data=Q2_GRID, toks=['F:[]/100', '=', '[]']),
            dict(t='isian', judul='Bagian B', rows=[('Tiga puluh lima perseratus ditulis', '', '0,35'), ('0,08 dibaca', '', 'nol koma nol delapan'),
                                                    ('Banyak kotak kecil yang diwarnai untuk 0,4:', 'kotak', '40')], panjang=120),
            dict(t='pg', judul='Bagian C', tanya='Bilangan desimal 0,4 sama nilainya dengan ...', opsi=['4/100', '40/100', '4/1000'], ans=1),
            dict(t='bs', judul='Bagian D', rows=[('0,60 sama dengan 0,6.', True), ('0,7 lebih kecil daripada 0,07.', False)])],
      tips='Gambar a berisi 2 kolom penuh dan 3 kotak, jadi 23 kotak atau 0,23. Pada gambar d ada 6 kolom penuh, yaitu 60 kotak: 0,60 boleh ditulis 0,6. Ingatkan anak bahwa angka nol di akhir desimal tidak mengubah nilainya.',
      amati='Anak menulis perseratusan sebagai pecahan dan desimal, dan tahu bahwa 0,6 sama dengan 0,60.'),
 dict(code='Q3', kind='DESIMAL', level='Kelas 5', title='Nilai Tempat Desimal', sub='Satuan, persepuluhan, dan perseratusan',
      ayo='Angka di kanan koma punya nama tempat. Angka pertama setelah koma adalah persepuluhan, angka kedua adalah perseratusan.',
      blok=[dict(t='pv', judul='Bagian A', sub='tulis setiap angka di tempatnya (baris pertama contoh)', nums=Q3_NUM),
            dict(t='isian', judul='Bagian B', rows=[('Angka 7 pada 3,07 bernilai', '', '0,07'), ('Angka 4 pada 12,45 bernilai', '', '0,4'),
                                                    ('Angka 9 pada 0,93 bernilai', '', '0,9'), ('Angka 2 pada 25,18 bernilai', '', '20')], panjang=80),
            dict(t='deret', judul='Bagian C', sub='bentuk panjang', kolom=1, tinggi_baris=36,
                 items=[['5,38', '=', '[5]', '+', '[0,3]', '+', '[0,08]'], ['26,04', '=', '[]', '+', '[]', '+', '[]'], ['7,9', '=', '[]', '+', '[]'],
                        ['13,25', '=', '[]', '+', '[]', '+', '[]', '+', '[]']], bw=50,
                 kunci='26,04 = 20 + 6 + 0,04; 7,9 = 7 + 0,9; 13,25 = 10 + 3 + 0,2 + 0,05')],
      tips='Pakai tabel nilai tempat untuk soal Bagian B: angka 7 pada 3,07 ada di tempat perseratusan, jadi nilainya 0,07. Pada 26,04 tempat persepuluhan berisi 0, jadi bentuk panjangnya cukup 20 + 6 + 0,04.',
      amati='Anak menyebut nama tempat setiap angka desimal dan menulis bentuk panjangnya.'),
 dict(code='Q4', kind='DESIMAL', level='Kelas 5', title='Desimal di Garis Bilangan', sub='Membaca titik di antara dua bilangan',
      ayo='Hitung dulu banyak loncatan di antara dua angka. Jika ada 10 loncatan, satu loncatan bernilai sepersepuluh dari jaraknya.',
      blok=[dict(t='lines', judul='Bagian A', sub='tulis desimal untuk setiap huruf',
                 garis=[(F(0), F(1), F(1, 10), {F(0), F(1, 2), F(1)}, {'A': F(3, 10), 'B': F(7, 10), 'C': F(9, 10)}),
                        (F(2), F(3), F(1, 10), {F(2), F(3)}, {'D': F(21, 10), 'E': F(26, 10), 'F': F(29, 10)}),
                        (F(1, 5), F(3, 10), F(1, 100), {F(1, 5), F(1, 4), F(3, 10)}, {'G': F(22, 100), 'H': F(27, 100), 'I': F(29, 100)})]),
            dict(t='pg', judul='Bagian B', tanya='Bilangan yang tepat berada di tengah-tengah 0,4 dan 0,5 adalah ...', opsi=['0,41', '0,45', '0,9'], ans=1),
            dict(t='bs', judul='Bagian C', rows=[('Pada garis bilangan, 0,8 berada di sebelah kanan 0,75.', True), ('Bilangan 1,3 berada di antara 0 dan 1.', False)])],
      tips='Garis ketiga adalah perbesaran: dari 0,2 sampai 0,3 dibagi 10 loncatan, jadi satu loncatan bernilai 0,01. Titik G berada 2 loncatan setelah 0,2, jadi nilainya 0,22.',
      amati='Anak menentukan nilai satu loncatan dan membaca desimal pada garis bilangan.'),
 dict(code='Q5', kind='MEMBANDINGKAN', level='Kelas 5', title='Membandingkan Desimal', sub='Lebih besar, lebih kecil, atau sama',
      ayo='Bandingkan dari angka paling kiri: satuan dulu, lalu persepuluhan, lalu perseratusan. Tambah 0 di belakang supaya banyak angka di kanan koma sama: 0,5 = 0,50.',
      blok=[dict(t='banding', judul='Bagian A', sub='isi lingkaran dengan >, <, atau = (yang pertama contoh)', pairs=Q5_CMP, contoh='>'),
            dict(t='urut', judul='Bagian B', sub='urutkan dari yang terkecil', rows=[(r, sorted(r, key=cv)) for r in Q5_URUT],
                 kunci='; '.join(', '.join(sorted(r, key=cv)) for r in Q5_URUT)),
            dict(t='bs', judul='Bagian C', rows=[('0,45 lebih besar daripada 0,5 karena 45 lebih dari 5.', False),
                                                ('Tinggi Rina 1,42 m dan tinggi Sari 1,4 m, jadi Rina lebih tinggi.', True),
                                                ('Semangka 3,5 kg lebih berat daripada melon 3,45 kg.', True)]),
            dict(t='pg', judul='Bagian D', tanya='Waktu lari 60 m: Andi 12,8 detik, Budi 12,58 detik, Caca 12,85 detik. Siapa yang paling cepat sampai?',
                 opsi=['Andi', 'Budi', 'Caca'], ans=1)],
      tips='Kesalahan yang sering terjadi: anak mengira 0,45 lebih besar dari 0,5 karena 45 lebih dari 5. Tulis 0,5 menjadi 0,50, lalu bandingkan 45 dan 50. Pada Bagian D, waktu paling sedikit berarti paling cepat.',
      amati='Anak membandingkan dan mengurutkan desimal dengan menyamakan banyak angka di belakang koma.'),
 dict(code='Q6', kind='DESIMAL', level='Kelas 5-6', title='Pecahan dan Desimal', sub='Mengubah pecahan menjadi desimal dan sebaliknya',
      ayo='Ubah pecahan menjadi pecahan senilai berpenyebut 10 atau 100, lalu tulis desimalnya. Contoh: 3/5 = 6/10 = 0,6.',
      blok=[dict(t='deret', judul='Bagian A', sub='pecahan ke desimal (nomor 1 contoh)', kolom=2, tinggi_baris=46, size=15, bw=48,
                 items=[['F:1/2', '=', 'F:[5]/10', '=', '[0,5]']] + [['F:%d/%d' % (a, b), '=', 'F:[]/%d' % d, '=', '[]'] for a, b, d in Q6_A[1:]],
                 kunci=numbered([f'{a}/{b} = {Fr(a, b) * d}/{d} = {fr_dec(Fr(a, b))}' for a, b, d in Q6_A])),
            dict(t='deret', judul='Bagian B', sub='desimal ke pecahan paling sederhana', kolom=2, tinggi_baris=46, bw=48,
                 items=[[s, '=', 'F:[]/[]'] for s in Q6_B], kunci=numbered([f'{s} = {fr_str(Fr(cv(s)))}' for s in Q6_B])),
            dict(t='deret', judul='Bagian C', sub='pecahan campuran ke desimal', kolom=3, tinggi_baris=46, bw=52,
                 items=[['F:%d %d/%d' % t, '=', '[]'] for t in Q6_C], kunci=numbered([f'{w} {a}/{b} = {fr_dec(w + Fr(a, b))}' for w, a, b in Q6_C])),
            dict(t='pg', judul='Bagian D', tanya='Pecahan yang sama nilainya dengan 0,75 adalah ...', opsi=['3/4', '7/5', '75/10'], ans=0),
            dict(t='bs', judul='Bagian E', rows=[('1/5 sama dengan 0,5.', False), ('0,2 sama dengan 1/5.', True)])],
      tips='Untuk 1/4, kalikan pembilang dan penyebut dengan 25 supaya penyebutnya 100: 1/4 = 25/100 = 0,25. Pada Bagian B, sederhanakan pecahannya: 0,8 = 8/10 = 4/5. Pada Bagian C, bagian utuh tetap di depan koma: 2 1/2 = 2,5.',
      amati='Anak mengubah pecahan berpenyebut 2, 4, 5, 20, dan 25 menjadi desimal, dan sebaliknya.'),
 dict(code='Q7', kind='BERHITUNG', level='Kelas 5-6', title='Menjumlah dan Mengurang Desimal', sub='Koma harus sejajar',
      ayo='Tulis bersusun dengan koma lurus ke bawah. Jika banyak angka di belakang koma berbeda, tambah 0 dulu. Hitung dari kanan seperti biasa.',
      blok=[dict(t='susun', judul='Bagian A', sub='hitung bersusun', items=Q7_SUS,
                 kunci=numbered([dk(cv(a) + cv(b)) if o == '+' else dk(cv(a) - cv(b)) for a, b, o in Q7_SUS])),
            dict(t='deret', judul='Bagian B', sub='hitung mendatar', kolom=2, tinggi_baris=34, bw=56,
                 items=[[a, o, b, '=', '[]'] for a, o, b in Q7_DAT],
                 kunci=numbered([dk(cv(a) + cv(b)) if o == '+' else dk(cv(a) - cv(b)) for a, o, b in Q7_DAT])),
            dict(t='soal', judul='Bagian C', rows=[('Pita merah panjangnya 1,25 m dan pita biru 0,8 m. Berapa panjang kedua pita?', '2,05', 'm'),
                                                   ('Botol berisi 1,5 liter air. Diminum 0,35 liter. Berapa sisa air di botol?', '1,15', 'liter')])],
      tips='Pada soal 2 (4,6 + 1,75) dan soal 5 (9,4 dikurangi 2,65), minta anak menulis 4,60 dan 9,40 dulu. Pada soal 6, tulis 10 sebagai 10,0. Kotak jawaban sengaja dibuat lebih banyak; kotak paling kiri boleh dikosongkan.',
      amati='Anak menyusun desimal dengan koma sejajar, menambah nol bila perlu, dan menghitung dengan teliti.'),
 dict(code='Q8', kind='PERSEN', level='Kelas 5-6', title='Mengenal Persen', sub='Persen berarti per seratus',
      ayo='Persen (%) berarti per seratus. 25% artinya 25 dari 100 bagian, sama dengan 25/100 atau 0,25.',
      blok=[dict(t='grids', judul='Bagian A', sub='berapa persen kotak yang berwarna?', data=Q8_GRID, toks=['[]', '%'], s=96),
            dict(t='deret', judul='Bagian B', sub='tulis sebagai pecahan paling sederhana', kolom=4, tinggi_baris=46, bw=26,
                 items=[['50%', '=', 'F:[]/[]'], ['25%', '=', 'F:[]/[]'], ['10%', '=', 'F:[]/[]'], ['20%', '=', 'F:[]/[]']],
                 kunci='1) 1/2; 2) 1/4; 3) 1/10; 4) 1/5'),
            dict(t='isian', judul='Bagian C', rows=[('Jika 35% kotak diwarnai, kotak yang tidak diwarnai:', '%', '65'),
                                                    ('Di kelas, 40% siswa laki-laki. Siswa perempuan:', '%', '60'),
                                                    ('Semua siswa hadir berarti yang hadir:', '%', '100')], panjang=60),
            dict(t='bs', judul='Bagian D', rows=[('75% lebih dari setengah.', True), ('8% sama dengan 0,8.', False)])],
      tips='Seluruh bagian sama dengan 100%. Jadi jika 35% diwarnai, sisanya 100% dikurangi 35%, yaitu 65%. Untuk Bagian D, 8% = 8/100 = 0,08, bukan 0,8.',
      amati='Anak membaca persen dari kotak seratus, mengubah persen menjadi pecahan, dan tahu bahwa seluruhnya 100%.'),
 dict(code='Q9', kind='PERSEN', level='Kelas 6', title='Pecahan, Desimal, dan Persen', sub='Satu nilai, tiga cara menulis',
      ayo='Pecahan, desimal, dan persen bisa menunjukkan nilai yang sama. Contoh: 1/2 = 0,5 = 50%. Isi bagian tabel yang kosong.',
      blok=[dict(t='konversi', judul='Bagian A', sub='baris pertama contoh, tulis pecahan paling sederhana', rows=Q9_ROWS, rh=42,
                 kunci=numbered([f'{fr_str(f)} = {fr_dec(f)} = {f * 100}%' for _, f in Q9_ROWS])),
            dict(t='urut', judul='Bagian B', sub='urutkan dari yang terkecil', rows=[(['0,4', '3/10', '35%', '1/2'], [1, 2, 3, 4])],
                 kunci='3/10; 35%; 0,4; 1/2'),
            dict(t='pg', judul='Bagian C', tanya='Mana yang nilainya TIDAK sama dengan yang lain?', opsi=['0,7', '70%', '7/100'], ans=2)],
      tips='Jembatan yang paling mudah adalah penyebut 100: 3/5 = 60/100 = 0,6 = 60%. Untuk Bagian B, ubah semua menjadi persen dulu: 0,4 = 40%, 3/10 = 30%, 1/2 = 50%. Jawaban pecahan yang benar tetapi belum paling sederhana, misalnya 25/100, boleh diberi nilai dan dibantu disederhanakan.',
      amati='Anak mengubah bilangan di antara pecahan, desimal, dan persen, serta membandingkan ketiganya.'),
 dict(code='Q10', kind='SOAL CERITA', level='Kelas 6', title='Soal Cerita Persen dan Desimal', sub='Diskon, bagian dari jumlah, dan ukuran',
      ayo='Persen dari suatu bilangan: 20% dari 50 = 20/100 \u00d7 50 = 10. Diskon 20% artinya harga turun 20% dari harga awal.',
      blok=[dict(t='deret', judul='Bagian A', sub='hitung', kolom=3, tinggi_baris=34, bw=50,
                 items=[[f'{p}% dari {n} =', '[]'] for p, n in Q10_PCT], kunci=numbered([angka(Fr(p, 100) * n) for p, n in Q10_PCT])),
            dict(t='soal', rows=[])],
      tips='10% mudah dihitung: bagi bilangan dengan 10. Dari 10% anak bisa mencari 20%, 5%, atau 25%. Untuk diskon, hitung besar diskon dulu, lalu kurangkan dari harga awal: diskon 25% dari Rp80.000 adalah Rp20.000, jadi harganya Rp60.000.',
      amati='Anak menghitung persen dari suatu bilangan dan memakai desimal untuk masalah sehari-hari.'),
]

Q10_SOAL = [('Di kelas ada 30 siswa. Sebanyak 40% siswa ikut pramuka. Berapa siswa yang ikut pramuka?', angka(Fr(40, 100) * 30), 'siswa'),
            ('Harga tas ' + rp(80000) + ' mendapat diskon 25%. Berapa harga tas setelah diskon?', rp(80000 - Fr(25, 100) * 80000), ''),
            ('Ibu membeli 2,5 kg gula dan 1,75 kg tepung. Berapa berat belanjaan Ibu seluruhnya?', dk(cv('2,5') + cv('1,75')), 'kg'),
            ('Dari 200 butir telur, 5% pecah di jalan. Berapa butir telur yang tidak pecah?', angka(200 - Fr(5, 100) * 200), 'butir'),
            ('Uang saku Dina ' + rp(50000) + '. Sebanyak 30% ditabung. Berapa rupiah yang ditabung Dina?', rp(Fr(30, 100) * 50000), ''),
            ('Kain sepanjang 3 m dipotong 1,35 m. Berapa meter sisa kain?', dk(cv('3') - cv('1,35')), 'm')]
SHEETS[-1]['blok'][1]['rows'] = Q10_SOAL
for s in SHEETS: s['fn'] = sheet_fn

EXTRA_KEY = {
 'Q1': None, 'Q2': None, 'Q4': None, 'Q5': None, 'Q8': None,
}

def key_extra():
    d = {}
    d['Q1'] = 'Bagian A: ' + lettered([f'{k}/10 = {dk(D(k) / 10)}' for k in Q1_STRIP]) + '. Bagian B: ' + 'e) 1,4; f) 2,6'
    d['Q2'] = 'Bagian A: ' + lettered([f'{k}/100 = {dk(D(k) / 100)}' for k in Q2_GRID])
    m = SHEETS[3]['blok'][0]['garis']
    d['Q4'] = 'Bagian A: ' + ', '.join(f'{lab} = {fr_dec(v)}' for g in m for lab, v in g[4].items())
    d['Q5'] = 'Bagian A: ' + ', '.join(f'{p} {sym(p, q)} {q}' for p, q in Q5_CMP)
    d['Q8'] = 'Bagian A: ' + lettered([f'{k}%' for k in Q8_GRID])
    d['Q3'] = 'Bagian A: ' + '; '.join(f'{s}: ' + ', '.join(pv_names(s)) for s in Q3_NUM[1:])
    return d

def sym(p, q):
    a, b = cv(p), cv(q)
    return '>' if a > b else '<' if a < b else '='

def pv_names(s):
    ip, fp = (s.split(',') + [''])[:2]
    out = []
    names_i = ['satuan', 'puluhan']
    for k, ch in enumerate(reversed(ip)): out.append(f'{names_i[k]} {ch}')
    out = list(reversed(out))
    for k, ch in enumerate(fp): out.append(['persepuluhan', 'perseratusan'][k] + ' ' + ch)
    return out

# ================================================================ pemeriksaan
def cek():
    assert all(0 < k < 10 for k in Q1_STRIP)
    assert [dk(w + D(k) / 10) for w, k in Q1_MORE] == ['1,4', '2,6']
    assert [dk(D(k) / 100) for k in Q2_GRID] == ['0,23', '0,45', '0,07', '0,6']
    assert Fr(4, 10) == Fr(40, 100) and cv('0,60') == cv('0,6') and not cv('0,7') < cv('0,07')
    # Q3
    assert pv_names('3,07') == ['satuan 3', 'persepuluhan 0', 'perseratusan 7']
    assert cv('26,04') == 20 + 6 + cv('0,04') and cv('7,9') == 7 + cv('0,9') and cv('13,25') == 10 + 3 + cv('0,2') + cv('0,05') and cv('5,38') == 5 + cv('0,3') + cv('0,08')
    isi3 = SHEETS[2]['blok'][1]['rows']
    assert [a for *_, a in isi3] == ['0,07', '0,4', '0,9', '20']
    # Q4
    for a, b, step, labs, marks in SHEETS[3]['blok'][0]['garis']:
        for v in marks.values(): assert a < v < b and ((v - a) / step).denominator == 1
    assert (cv('0,4') + cv('0,5')) / 2 == cv('0,45') and cv('0,8') > cv('0,75') and not (0 < cv('1,3') < 1)
    # Q5
    assert sym(*Q5_CMP[0]) == '>' and [sym(p, q) for p, q in Q5_CMP] == ['>', '=', '<', '>', '<', '=', '>', '<']
    assert not cv('0,45') > cv('0,5') and cv('1,42') > cv('1,4') and min(['12,8', '12,58', '12,85'], key=cv) == '12,58'
    # Q6
    for a, b, d in Q6_A: assert (Fr(a, b) * d).denominator == 1
    assert [fr_dec(Fr(a, b)) for a, b, _ in Q6_A] == ['0,5', '0,4', '0,25', '0,75', '0,35', '0,36']
    assert [fr_str(Fr(cv(s))) for s in Q6_B] == ['4/5', '1/4', '3/20', '1/25']
    assert [fr_dec(w + Fr(a, b)) for w, a, b in Q6_C] == ['2,5', '1,75', '3,4']
    # Q7
    assert [dk(cv(a) + cv(b)) if o == '+' else dk(cv(a) - cv(b)) for a, b, o in Q7_SUS] == ['5,77', '6,35', '18,26', '4,13', '6,75', '6,4']
    assert [dk(cv(a) + cv(b)) if o == '+' else dk(cv(a) - cv(b)) for a, o, b in Q7_DAT] == ['0,75', '0,5', '3', '4,55']
    assert dk(cv('1,25') + cv('0,8')) == '2,05' and dk(cv('1,5') - cv('0,35')) == '1,15'
    # Q8
    assert [Fr(p, 100) for p in (50, 25, 10, 20)] == [Fr(1, 2), Fr(1, 4), Fr(1, 10), Fr(1, 5)] and cv('0,08') == D(8) / 100
    # Q9
    assert [f'{f * 100}%' for _, f in Q9_ROWS] == ['50%', '30%', '25%', '60%', '75%', '5%', '12%', '20%']
    assert sorted([Fr(4, 10), Fr(3, 10), Fr(35, 100), Fr(1, 2)]) == [Fr(3, 10), Fr(35, 100), Fr(4, 10), Fr(1, 2)]
    assert Fr(7, 10) == Fr(70, 100) != Fr(7, 100)
    assert Fr(cv('0,75')) == Fr(3, 4) != Fr(7, 5) and Fr(1, 5) != Fr(cv('0,5')) and Fr(cv('0,2')) == Fr(1, 5) and cv('3,5') > cv('3,45')
    assert [sorted(r, key=cv) for r in Q5_URUT][2] == ['3,04', '3,4', '3,44', '4,3']
    # Q10
    assert [angka(Fr(p, 100) * n) for p, n in Q10_PCT] == ['8', '10', '18', '30', '45', '10']
    assert [a for _, a, _ in Q10_SOAL] == ['12', 'Rp60.000', '4,25', '190', 'Rp15.000', '1,65']
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    return True

SHEETS[0]['_key'] = key_text_for(SHEETS, None)

def build_cover(c):
    K.T = K.themes['DESIMAL']
    band = 320
    c.setFillColor(Color(0.12, 0.25, 0.45)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Desimal', 44, 'CB', white)
    text(c, M + 4, H - 158, 'dan Persen', 44, 'CB', white)
    text(c, M + 4, H - 190, 'Persepuluhan, perseratusan, dan persen', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  kelas 5-6  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.74, 0.86, 1.0))
    c.setFillColor(white); c.roundRect(W - M - 200, H - band + 24, 200, 230, 10, stroke=0, fill=1)
    grid100(c, W - M - 180, H - band + 74, 160, 45, Color(0.98, 0.60, 0.20))
    text(c, W - M - 100, H - band + 44, '45/100 = 0,45 = 45%', 14, 'CB', INK, 'c')
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Q1-Q5 untuk kelas 5: persepuluhan, perseratusan, nilai tempat, garis bilangan, dan membandingkan desimal.<br/>'
            '2. Q6-Q7 untuk kelas 5-6: pecahan ke desimal dan menjumlah atau mengurang desimal bersusun.<br/>'
            '3. Q8-Q10 untuk kelas 5-6: persen, hubungan pecahan-desimal-persen, dan soal cerita diskon.<br/>'
            '4. Satu lembar sekitar 20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi mengikuti Matematika fase C Kurikulum Merdeka (bilangan desimal dan persen, hubungan pecahan-desimal-persen, serta penggunaannya dalam masalah sehari-hari). '
            'Lembar ini tidak mengulang seri Pecahan SD. Semua jawaban diperiksa dengan program sebelum lembar ini dibuat.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    SHEETS[0]['_key'] = key_text_for(SHEETS, key_extra())
    build_all(sys.argv[1], SHEETS, 'Desimal dan Persen SD', 'Desimal-dan-Persen', build_cover)
