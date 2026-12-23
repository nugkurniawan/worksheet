# -*- coding: utf-8 -*-
# deswara.id/worksheet: Diagram Batang dan Tabel kelas 4-5 SD (W1-W10).
# Materi mengikuti Matematika fase B-C Kurikulum Merdeka (analisis data: turus, tabel, piktogram, diagram batang dengan skala).
# Semua diagram digambar dari data di skrip ini, dan semua jawaban dihitung ulang oleh cek() sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok import *

K.series = 'DIAGRAM BATANG DAN TABEL'
K.themes = {
 'TABEL':          dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'PIKTOGRAM':      dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'DIAGRAM BATANG': dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'SURVEI':         dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'SOAL CERITA':    dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['TABEL']
BARCOL = [Color(0.30, 0.60, 0.93), Color(0.98, 0.60, 0.20), Color(0.38, 0.72, 0.30), Color(0.91, 0.27, 0.24), Color(0.60, 0.42, 0.85), Color(0.96, 0.55, 0.72)]

def rp(n):
    return 'Rp' + f'{n:,}'.replace(',', '.')

# ================================================================ data
W1_DATA = {'mangga': 8, 'pisang': 6, 'jeruk': 5, 'apel': 3, 'semangka': 2}
W1_LIST = ['mangga', 'pisang', 'jeruk', 'mangga', 'apel', 'pisang', 'semangka', 'mangga', 'jeruk', 'pisang', 'mangga', 'apel',
           'jeruk', 'mangga', 'pisang', 'semangka', 'mangga', 'jeruk', 'apel', 'pisang', 'mangga', 'jeruk', 'pisang', 'mangga']
W2_DATA = [('Senin', 12), ('Selasa', 18), ('Rabu', 9), ('Kamis', 15), ('Jumat', 6)]
W3_DATA = [('Ani', 8), ('Budi', 5), ('Citra', 10), ('Dodi', 3), ('Eka', 6)]
W3_NEW = [('Fajar', 4), ('Gita', 7)]
W4_DATA = [('sepak bola', 9), ('bulu tangkis', 7), ('voli', 4), ('renang', 6), ('lari', 3)]
W5_DATA = [('kucing', 8), ('ayam', 5), ('ikan', 6), ('burung', 3), ('kelinci', 2)]
W6_DATA = [('Senin', 35), ('Selasa', 20), ('Rabu', 45), ('Kamis', 30), ('Jumat', 50), ('Sabtu', 25)]
W7_DATA = [('Desa Sukamaju', 40), ('Desa Mekarsari', 65), ('Desa Tegalrejo', 55), ('Desa Karanganyar', 30)]
W8_DATA = [('Senin', 14), ('Selasa', 10), ('Rabu', 16), ('Kamis', 8), ('Jumat', 12)]
W8_HARGA = 3000
W10_TAB = [('Rina', [5000, 7000, 6000, 8000]), ('Sandi', [8000, 4000, 9000, 6000]), ('Tari', [6000, 6000, 6000, 6000])]

# ================================================================ gambar
def tally(c, x, yb, n, h=16, gap=5, col=INK):
    """turus: kelompok lima (empat garis tegak dan satu coret)"""
    c.saveState(); c.setStrokeColor(col); c.setLineWidth(1.6); c.setLineCap(1)
    for g in range(0, n, 5):
        k = min(5, n - g)
        for i in range(min(4, k)): c.line(x + i * gap, yb, x + i * gap, yb + h)
        if k == 5: c.line(x - 3, yb + 3, x + 3 * gap + 3, yb + h - 3)
        x += 4 * gap + 10
    c.restoreState()
    return x

def barchart(c, x, y, w, h, data, vmax, grid, label_every, title='', ylab='', show=True, horizontal=False, cat_size=11):
    """diagram batang di kotak (x, y kiri bawah). grid = jarak garis bantu, label_every = jarak angka sumbu."""
    padl = 46 if not horizontal else 112; padb = 34 if not horizontal else 30; padt = 26 if title else 10; padr = 14
    ax, ay = x + padl, y + padb; aw, ah = w - padl - padr, h - padb - padt
    if title: text(c, x + w / 2, y + h - 16, title, 12, 'CB', K.T['main'], 'c')
    n = len(data)
    c.saveState()
    # garis bantu
    v = 0
    while v <= vmax + 1e-9:
        major = abs(v / label_every - round(v / label_every)) < 1e-9
        c.setStrokeColor(LINE if major else Color(0.88, 0.89, 0.91)); c.setLineWidth(0.8 if major else 0.5)
        if horizontal:
            gx = ax + aw * v / vmax; c.line(gx, ay, gx, ay + ah)
            if major: text(c, gx, ay - 13, f'{v:g}', 10, 'C', MUTED, 'c')
        else:
            gy = ay + ah * v / vmax; c.line(ax, gy, ax + aw, gy)
            if major: text(c, ax - 6, gy - 3.5, f'{v:g}', 10, 'C', MUTED, 'r')
        v += grid
    # batang
    slot = (ah if horizontal else aw) / n
    bw = slot * 0.56
    for i, (nm, val) in enumerate(data):
        if horizontal:
            cy = ay + ah - (i + 0.5) * slot
            text(c, ax - 8, cy - 4, nm, cat_size, 'CB', INK, 'r')
            if show and val:
                c.setFillColor(BARCOL[i % len(BARCOL)]); c.setStrokeColor(INK); c.setLineWidth(0.8)
                c.rect(ax, cy - bw / 2, aw * val / vmax, bw, stroke=1, fill=1)
        else:
            cx = ax + (i + 0.5) * slot
            text(c, cx, ay - 14, nm, cat_size, 'CB', INK, 'c')
            if show and val:
                c.setFillColor(BARCOL[i % len(BARCOL)]); c.setStrokeColor(INK); c.setLineWidth(0.8)
                c.rect(cx - bw / 2, ay, bw, ah * val / vmax, stroke=1, fill=1)
    c.setStrokeColor(INK); c.setLineWidth(1.3); c.line(ax, ay, ax + aw, ay); c.line(ax, ay, ax, ay + ah)
    if ylab:
        if horizontal: text(c, ax + aw, ay - 26, ylab, 9.5, 'C', MUTED, 'r')
        else:
            c.saveState(); c.translate(x + 10, ay + ah / 2); c.rotate(90); text(c, 0, 0, ylab, 9.5, 'C', MUTED, 'c'); c.restoreState()
    c.restoreState()

def table(c, x, ytop, cols, rows, widths, rh=24, head=None, fill_cols=(), size=12.5):
    """tabel sederhana; kolom di fill_cols dikosongkan dengan kotak isian. Kembalikan y bawah."""
    tw = sum(widths)
    c.setFillColor(head or K.T['main']); c.rect(x, ytop - rh, tw, rh, stroke=0, fill=1)
    xx = x
    for cl, w_ in zip(cols, widths):
        text(c, xx + w_ / 2, ytop - rh + 8, cl, 11.5, 'CB', white, 'c'); xx += w_
    for r, row in enumerate(rows):
        yr = ytop - rh * (r + 2)
        c.setFillColor(white if r % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(x, yr, tw, rh, stroke=1, fill=1)
        xx = x
        for k, (val, w_) in enumerate(zip(row, widths)):
            if k in fill_cols: abox(c, xx + w_ / 2 - 26, yr + 3, 52, rh - 6, dashed=True)
            elif val != '': text(c, xx + (10 if k == 0 else w_ / 2), yr + rh / 2 - 4.5, str(val), size, 'CB' if k == 0 else 'C', INK, 'l' if k == 0 else 'c')
            xx += w_
    xx = x
    c.setStrokeColor(K.T['mid'])
    for w_ in widths[:-1]:
        xx += w_; c.line(xx, ytop - rh, xx, ytop - rh * (len(rows) + 1))
    return ytop - rh * (len(rows) + 1)

def book(c, cx, cy, s, half=False):
    c.saveState()
    if half:
        p = c.beginPath(); p.rect(cx - s, cy - s, s, 2 * s); c.clipPath(p, stroke=0, fill=0)
    c.setFillColor(Color(0.30, 0.60, 0.93)); c.setStrokeColor(INK); c.setLineWidth(1)
    c.roundRect(cx - s * 0.45, cy - s * 0.5, s * 0.9, s, 2, stroke=1, fill=1)
    c.setFillColor(white); c.rect(cx - s * 0.45 + 3, cy - s * 0.5 + 2, 3, s - 4, stroke=0, fill=1)
    c.setFillColor(YELLOW); c.rect(cx - s * 0.15, cy + s * 0.12, s * 0.4, s * 0.16, stroke=0, fill=1)
    c.restoreState()
    if half:
        c.saveState(); c.setStrokeColor(MUTED); c.setDash(2, 2); c.setLineWidth(0.7); c.line(cx, cy - s * 0.55, cx, cy + s * 0.55); c.restoreState()

def pictogram(c, x, y, w, h, data, per, empty_rows=()):
    rows = list(data) + [(nm, None) for nm in empty_rows]
    rh = (h - 44) / len(rows); s = min(22, rh * 0.8)
    for i, (nm, val) in enumerate(rows):
        yy = y + h - 10 - (i + 0.5) * rh
        c.setFillColor(K.T['tint'] if i % 2 == 0 else white); c.rect(x + 10, yy - rh / 2, w - 20, rh, stroke=0, fill=1)
        text(c, x + 22, yy - 4.5, nm, 13, 'CB')
        if val is None:
            dotline(c, x + 110, x + w - 24, yy - 6, MUTED)
        else:
            full, half = divmod(val, per)
            for k in range(full): book(c, x + 120 + k * (s + 8), yy, s)
            if half: book(c, x + 120 + full * (s + 8), yy, s, half=True)
    c.setStrokeColor(K.T['mid']); c.setLineWidth(1); c.line(x + 100, y + 30, x + 100, y + h - 10)
    book(c, x + 30, y + 15, 16); text(c, x + 44, y + 11, f'= {per} buku', 11.5, 'CB', K.T['main'])
    book(c, x + 140, y + 15, 16, half=True); text(c, x + 154, y + 11, f'= {per // 2} buku', 11.5, 'CB', K.T['main'])

def chips(c, x, y, w, h, words, cols=6):
    rows = (len(words) + cols - 1) // cols
    cw = (w - 24) / cols; ch = (h - 16) / rows
    colmap = {'mangga': Color(1.0, 0.85, 0.45), 'pisang': Color(1.0, 0.95, 0.55), 'jeruk': Color(1.0, 0.75, 0.50), 'apel': Color(0.98, 0.70, 0.70), 'semangka': Color(0.75, 0.92, 0.70)}
    for i, wd in enumerate(words):
        r, q = divmod(i, cols)
        bx = x + 12 + q * cw; by = y + h - 8 - (r + 1) * ch
        c.setFillColor(colmap.get(wd, white)); c.setStrokeColor(INK); c.setLineWidth(0.7)
        c.roundRect(bx + 3, by + 3, cw - 6, ch - 6, 6, stroke=1, fill=1)
        text(c, bx + cw / 2, by + ch / 2 - 4.5, wd, 12.5, 'CB', INK, 'c')

# ================================================================ blok khusus
def blk_garis(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    h = b.get('tinggi') or (y - ybot - 2)
    card(c, M, y - h, W - 2 * M, h, fill=K.T['tint'], stroke=K.T['mid'])
    labs = b.get('label', [])
    if labs: nrow = len(labs); gap = min(36, (h - 16) / nrow)
    else: nrow = int((h - 14) // 30); gap = 30
    for k in range(nrow):
        x0 = M + 12; yy = y - gap + 2 - k * gap
        lab = labs[k] if labs else ''
        if lab: text(c, x0, yy + 2, lab, 12, 'CB'); x0 += pdfmetrics.stringWidth(lab, 'CB', 12) + 8
        dotline(c, x0, W - M - 14, yy, MUTED)
    return y - h - (10 if b.get('tinggi') else 0)

def blk_soal(c, y, b, ybot):
    rows = b['rows']; gap = 12; cw = (W - 2 * M - gap) / 2
    nr = (len(rows) + 1) // 2
    ch = (y - ybot - (nr - 1) * 10) / nr
    for i, (body, ans, unit) in enumerate(rows):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw - 46, sty(11.5, 14.5))
        text(c, x + 14, yt - ch + 42, 'Cara:', 10, 'C', MUTED); dotline(c, x + 44, x + cw - 14, yt - ch + 41)
        uw = pdfmetrics.stringWidth(unit, 'C', 11.5); bw = 84
        xj = x + cw - 14 - uw - 6 - bw - 6 - pdfmetrics.stringWidth('Jawab:', 'CB', 11.5)
        xx = eq(c, xj, yt - ch + 18, ['Jawab:', '[]'], size=11.5, bw=bw, bh=22)
        text(c, xx + 6, yt - ch + 14, unit, 11.5, 'C', INK)
    return ybot

def blk_chart(c, y, b):
    y = blk_head(c, y, b.get('judul', ''), b.get('sub', '')) if b.get('judul') else y
    h = b['tinggi']
    card(c, M, y - h, W - 2 * M, h)
    barchart(c, M + 10, y - h + 6, W - 2 * M - 20, h - 12, b['data'], b['vmax'], b['grid'], b['label'], b.get('title', ''), b.get('ylab', ''),
             b.get('show', True), b.get('horizontal', False), b.get('cat', 11))
    return y - h - 10

def blk_tab(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', '')) if b.get('judul') else y
    tw = sum(b['lebar']); x = (W - tw) / 2 if b.get('tengah', True) else M
    yb = table(c, x, y, b['kolom'], b['rows'], b['lebar'], b.get('rh', 24), fill_cols=b.get('isi', ()))
    return yb - 12

def blk_isian(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    for pre, post, _ in b['rows']:
        w1 = pdfmetrics.stringWidth(pre, 'C', 12.5)
        text(c, M + 6, y - 14, pre, 12.5)
        bl = b.get('panjang', 90)
        dotline(c, M + 12 + w1, M + 12 + w1 + bl, y - 16)
        text(c, M + 18 + w1 + bl, y - 14, post, 12.5)
        y -= 24
    return y - 4

# ================================================================ lembar khusus
SHEETS = [
 dict(code='W1', kind='TABEL', level='Kelas 4', title='Turus dan Tabel', sub='Menghitung data dengan turus',
      ayo='Turus membantu kita menghitung data. Setiap data diberi satu garis, dan garis kelima dicoret miring. Jadi satu kelompok turus berarti 5.',
      blok=[dict(t='kotak', judul='Data', sub='buah kesukaan 24 siswa kelas 4', tinggi=134, fn=lambda c, x, y, w, h: chips(c, x, y, w, h, W1_LIST)),
            dict(t='turus', judul='Bagian A', sub='coret setiap nama buah yang sudah dihitung, lalu buat turusnya', cats=list(W1_DATA), contoh=True),
            dict(t='isian', judul='Bagian B', rows=[('Buah yang paling banyak disukai:', '', 'mangga'), ('Buah yang paling sedikit disukai:', '', 'semangka'),
                                                    ('Selisih penyuka mangga dan apel:', 'siswa', '5'), ('Jumlah semua data di tabel:', 'siswa', '24')], panjang=110)],
      tips='Ajari anak mencoret setiap nama di kotak data setelah dihitung supaya tidak terhitung dua kali. Setelah selesai, jumlah semua angka di kolom Banyak harus 24, sama dengan banyak siswa. Ini cara memeriksa yang baik.',
      amati='Anak membuat turus dengan kelompok lima dan memeriksa jumlahnya sama dengan banyak data.'),
 dict(code='W2', kind='TABEL', level='Kelas 4', title='Membaca Tabel', sub='Buku yang dipinjam di perpustakaan',
      ayo='Tabel menyajikan data dalam baris dan kolom. Baca judul tabel dulu, lalu cari baris dan kolom yang ditanyakan.',
      blok=[dict(t='tab', judul='Banyak buku yang dipinjam di perpustakaan sekolah', kolom=['Hari', 'Banyak buku'], rows=[[d, v] for d, v in W2_DATA], lebar=[170, 150], rh=26),
            dict(t='isian', judul='Bagian A', rows=[('Hari dengan peminjaman terbanyak:', '', 'Selasa'), ('Hari dengan peminjaman paling sedikit:', '', 'Jumat'),
                                                    ('Banyak buku dipinjam dari Senin sampai Jumat:', 'buku', '60'), ('Selisih buku dipinjam hari Selasa dan Rabu:', 'buku', '9'),
                                                    ('Banyak hari dengan peminjaman lebih dari 10 buku:', 'hari', '3')], panjang=80),
            dict(t='pg', judul='Bagian B', tanya='Urutan hari dari peminjaman paling banyak ke paling sedikit yang benar adalah ...',
                 opsi=['Selasa, Kamis, Senin, Rabu, Jumat', 'Selasa, Senin, Kamis, Rabu, Jumat', 'Jumat, Rabu, Senin, Kamis, Selasa'], ans=0),
            dict(t='bs', judul='Bagian C', rows=[('Buku yang dipinjam hari Kamis lebih banyak daripada hari Senin.', True), ('Hari Rabu dipinjam 2 kali lipat buku hari Jumat.', False)])],
      tips='"Lebih dari 10" berarti 11 ke atas, jadi angka 10 tidak termasuk. Untuk soal "dua kali lipat", minta anak mengalikan: 6 dikali 2 sama dengan 12, bukan 9.',
      amati='Anak mencari data di tabel, membandingkan, menjumlahkan, dan mengurutkan data.'),
 dict(code='W3', kind='PIKTOGRAM', level='Kelas 4', title='Piktogram', sub='Diagram gambar dengan kunci',
      ayo='Piktogram memakai gambar untuk menyajikan data. Lihat kuncinya dulu! Di sini satu gambar buku berarti 2 buku, dan setengah gambar berarti 1 buku.',
      blok=[dict(t='kotak', judul='Buku yang dibaca selama sebulan', tinggi=232, fn=lambda c, x, y, w, h: pictogram(c, x, y, w, h, W3_DATA, 2, [nm for nm, _ in W3_NEW])),
            dict(t='isian', judul='Bagian A', rows=[('Citra membaca', 'buku.', '10'), ('Dodi membaca', 'buku.', '3'), ('Selisih buku yang dibaca Citra dan Budi:', 'buku', '5'),
                                                    ('Jumlah buku yang dibaca Ani, Budi, Citra, Dodi, dan Eka:', 'buku', '32')], panjang=70),
            dict(t='pg', judul='Bagian B', tanya='Fajar membaca 4 buku dan Gita membaca 7 buku. Gambarkan di piktogram. Berapa gambar buku untuk Gita?',
                 opsi=['7 gambar', '3 gambar dan setengah gambar', '3 gambar'], ans=1)],
      tips='Kesalahan yang paling sering adalah menghitung gambar tanpa melihat kunci, sehingga Citra dianggap membaca 5 buku. Untuk menggambar, bagi banyak buku dengan 2: Fajar 4 buku berarti 2 gambar, Gita 7 buku berarti 3 gambar dan setengah gambar.',
      amati='Anak membaca kunci piktogram, termasuk setengah gambar, dan bisa menggambar data baru.'),
 dict(code='W4', kind='DIAGRAM BATANG', level='Kelas 4', title='Membaca Diagram Batang', sub='Skala satu-satu',
      ayo='Pada diagram batang, tinggi batang menunjukkan banyak data. Tarik garis dari ujung batang ke sumbu tegak untuk membaca angkanya.',
      blok=[dict(t='chart', tinggi=230, data=W4_DATA, vmax=10, grid=1, label=1, title='Olahraga kesukaan siswa kelas 4', ylab='banyak siswa'),
            dict(t='isian', judul='Bagian A', rows=[('Olahraga yang paling banyak disukai:', '', 'sepak bola'), ('Banyak siswa yang menyukai renang:', 'siswa', '6'),
                                                    ('Selisih penyuka sepak bola dan voli:', 'siswa', '5'), ('Banyak siswa kelas 4 seluruhnya:', 'siswa', '29'),
                                                    ('Banyak olahraga yang disukai lebih dari 5 siswa:', 'olahraga', '3')], panjang=80),
            dict(t='bs', judul='Bagian B', rows=[('Penyuka bulu tangkis 3 orang lebih banyak daripada penyuka voli.', True), ('Lari adalah olahraga yang paling banyak disukai.', False)]),
            dict(t='pg', judul='Bagian C', tanya='Jika 2 penyuka sepak bola pindah menyukai voli, berapa penyuka voli sekarang?', opsi=['4 siswa', '6 siswa', '7 siswa'], ans=1)],
      tips='Gunakan penggaris yang diletakkan mendatar dari ujung batang ke sumbu tegak, supaya angkanya terbaca tepat. Untuk banyak siswa seluruhnya, semua tinggi batang dijumlahkan: 9 + 7 + 4 + 6 + 3 = 29.',
      amati='Anak membaca tinggi batang dengan tepat dan menjawab pertanyaan perbandingan dan jumlah.'),
 dict(code='W5', kind='DIAGRAM BATANG', level='Kelas 4', title='Membuat Diagram Batang', sub='Dari tabel ke diagram',
      ayo='Buat diagram batang dari tabel. Untuk setiap hewan, warnai kotak dari garis 0 ke atas sampai angka yang sesuai. Beri warna berbeda untuk setiap batang.',
      blok=[dict(t='tab', judul='Hewan peliharaan siswa kelas 4', kolom=['Hewan', 'Banyak siswa'], rows=[[n, v] for n, v in W5_DATA], lebar=[160, 130], rh=22),
            dict(t='chart', judul='Diagramku', sub='warnai batangnya', tinggi=232, data=W5_DATA, vmax=10, grid=1, label=1, title='Hewan peliharaan siswa kelas 4', ylab='banyak siswa', show=False),
            dict(t='isian', judul='Jawab dari diagrammu', rows=[('Batang tertinggi adalah batang', '', 'kucing'), ('Selisih pemelihara kucing dan kelinci:', 'siswa', '6'),
                                                                ('Banyak siswa yang ditanya seluruhnya:', 'siswa', '24')], panjang=90)],
      tips='Diagram batang yang baik punya judul, nama di setiap batang, dan angka di sumbu tegak. Periksa bahwa lebar semua batang sama dan batang dimulai dari garis 0. Kunci: kucing 8, ayam 5, ikan 6, burung 3, kelinci 2.',
      amati='Anak menggambar batang dengan tinggi yang tepat dan lebar yang sama.'),
 dict(code='W6', kind='DIAGRAM BATANG', level='Kelas 5', title='Diagram Batang dengan Skala', sub='Satu garis bantu bernilai 5',
      ayo='Jika datanya besar, angka di sumbu tegak naik dengan loncatan, misalnya 0, 10, 20, 30. Garis tipis di antaranya bernilai 5.',
      blok=[dict(t='chart', tinggi=240, data=W6_DATA, vmax=60, grid=5, label=10, title='Pengunjung perpustakaan desa dalam satu minggu', ylab='banyak pengunjung'),
            dict(t='isian', judul='Bagian A', rows=[('Pengunjung hari Rabu:', 'orang', '45'), ('Hari dengan pengunjung paling sedikit:', '', 'Selasa'),
                                                    ('Pengunjung hari Jumat lebih banyak daripada hari Senin sebanyak', 'orang', '15'),
                                                    ('Jumlah pengunjung dari Senin sampai Sabtu:', 'orang', '205')], panjang=70),
            dict(t='pg', judul='Bagian B', tanya='Hari apa yang pengunjungnya tepat 2 kali pengunjung hari Sabtu?', opsi=['Kamis', 'Jumat', 'Rabu'], ans=1),
            dict(t='bs', judul='Bagian C', rows=[('Pengunjung hari Kamis sama dengan pengunjung hari Selasa ditambah 10.', True),
                                                ('Jumlah pengunjung hari Senin dan Selasa sama dengan pengunjung hari Rabu.', False)])],
      tips='Sebelum membaca, minta anak mencari tahu nilai satu garis bantu: dari 0 ke 10 ada dua loncatan, jadi satu loncatan bernilai 5. Batang Rabu berhenti di garis tipis antara 40 dan 50, jadi nilainya 45.',
      amati='Anak menentukan nilai satu garis bantu dan membaca batang yang berhenti di antara dua angka.'),
 dict(code='W7', kind='DIAGRAM BATANG', level='Kelas 5', title='Diagram Batang Mendatar', sub='Batang tidur, cara membacanya sama',
      ayo='Diagram batang juga bisa mendatar. Panjang batang dibaca pada sumbu mendatar di bawah. Satu garis bantu tipis bernilai 5.',
      blok=[dict(t='chart', tinggi=246, data=W7_DATA, vmax=70, grid=5, label=10, title='Bibit pohon yang ditanam pada program penghijauan', ylab='banyak bibit', horizontal=True),
            dict(t='isian', judul='Bagian A', rows=[('Bibit yang ditanam di Desa Mekarsari:', 'bibit', '65'), ('Selisih bibit Desa Tegalrejo dan Desa Karanganyar:', 'bibit', '25'),
                                                    ('Jumlah bibit yang ditanam keempat desa:', 'bibit', '190'),
                                                    ('Target program 200 bibit. Kekurangannya:', 'bibit', '10')], panjang=70),
            dict(t='urut4', judul='Bagian B', sub='urutkan desa dari yang paling banyak menanam', ans=['Mekarsari', 'Tegalrejo', 'Sukamaju', 'Karanganyar']),
            dict(t='bs', judul='Bagian C', rows=[('Desa Sukamaju menanam 10 bibit lebih banyak daripada Desa Karanganyar.', True), ('Desa Mekarsari menanam lebih dari 70 bibit.', False)])],
      tips='Diagram batang mendatar dibaca seperti diagram tegak, hanya diputar. Tarik garis dari ujung kanan batang lurus ke bawah. Batang Desa Mekarsari berhenti di garis tipis antara 60 dan 70, jadi nilainya 65.',
      amati='Anak membaca diagram batang mendatar dan mengurutkan data dari yang terbesar.'),
 dict(code='W8', kind='DIAGRAM BATANG', level='Kelas 5', title='Dari Diagram ke Tabel', sub='Membaca, mencatat, dan menghitung',
      ayo='Baca diagram penjualan es krim di kantin, lalu salin datanya ke tabel. Satu garis bantu bernilai 2.',
      blok=[dict(t='chart', tinggi=236, data=W8_DATA, vmax=18, grid=2, label=2, title='Es krim yang terjual di kantin sekolah', ylab='banyak es krim'),
            dict(t='tab', judul='Bagian A', sub='salin data ke tabel', kolom=['Hari'] + [d for d, _ in W8_DATA], rows=[['Terjual'] + [''] * len(W8_DATA)], lebar=[90] + [74] * len(W8_DATA), rh=28, isi=(1, 2, 3, 4, 5)),
            dict(t='isian', judul='Bagian B', rows=[('Jumlah es krim terjual dalam lima hari:', 'buah', '60'), ('Selisih penjualan hari Rabu dan Kamis:', 'buah', '8'),
                                                    ('Harga satu es krim ' + rp(W8_HARGA) + '. Uang penjualan hari Rabu:', '', rp(16 * W8_HARGA))], panjang=80),
            dict(t='bs', judul='Bagian C', rows=[('Es krim terjual hari Senin lebih banyak daripada hari Jumat.', True), ('Penjualan hari Rabu 2 kali penjualan hari Kamis.', True),
                                                ('Penjualan paling sedikit terjadi pada hari Selasa.', False)])],
      tips='Di diagram ini angka sumbu naik 2-2 (0, 2, 4, 6, ...), dan setiap garis bantu diberi angka. Pastikan anak tidak mengira loncatannya 1. Untuk uang penjualan, kalikan banyak es krim dengan harganya: 16 dikali Rp3.000.',
      amati='Anak memindahkan data dari diagram ke tabel dengan tepat dan memakai data untuk menghitung.'),
 dict(code='W9', kind='SURVEI', level='Kelas 4-5', title='Survei Kelasku', sub='Mengumpulkan, menyajikan, dan menyimpulkan data',
      ayo='Jadilah peneliti data! Pilih satu pertanyaan, tanyakan kepada 15-20 teman atau anggota keluarga, catat dengan turus, lalu buat diagram batangnya.',
      blok=[dict(t='garis', judul='Langkah 1', sub='tulis pertanyaan survei dan pilihan jawabannya', label=['Pertanyaanku:', 'Pilihan jawaban:'], tinggi=66),
            dict(t='turus', judul='Langkah 2', sub='catat jawaban dengan turus', cats=['', '', '', ''], kosong=True),
            dict(t='chart', judul='Langkah 3', sub='tulis nama pilihan di bawah sumbu, lalu gambar batangnya', tinggi=168, data=[('', 0)] * 4, vmax=20, grid=1, label=5, show=False),
            dict(t='garis', judul='Langkah 4', sub='kesimpulan', label=['Jawaban terbanyak:', 'Yang kupelajari:'])],
      tips='Contoh pertanyaan: "Apa warna kesukaanmu?", "Berapa saudara kandungmu?", atau "Naik apa ke sekolah?". Batasi 3-4 pilihan jawaban supaya diagramnya rapi. Sumbu di Langkah 3 bisa sampai 20; kalau data anak lebih sedikit, batangnya memang pendek dan itu tidak apa-apa.',
      amati='Anak menyusun pertanyaan, mencatat dengan turus, menggambar diagram batang, dan menulis kesimpulan dari datanya sendiri.'),
 dict(code='W10', kind='SOAL CERITA', level='Kelas 5', title='Soal Cerita Data', sub='Tabel dengan beberapa kolom',
      ayo='Tabel di bawah mencatat tabungan tiga anak selama 4 minggu. Baca baris untuk tiap anak dan kolom untuk tiap minggu.',
      blok=[dict(t='tab', kolom=['Nama', 'Minggu 1', 'Minggu 2', 'Minggu 3', 'Minggu 4'], rows=[[n] + [rp(v) for v in vs] for n, vs in W10_TAB], lebar=[96, 96, 96, 96, 96], rh=24),
            dict(t='soal', rows=[])],
      tips='Tabel dengan beberapa kolom dibaca dengan dua arah: baris untuk satu anak, kolom untuk satu minggu. Untuk soal 1 dan 2, jumlahkan satu baris. Untuk soal 5, jumlahkan satu kolom. Soal 6 butuh dua langkah: hitung tabungan Tari, lalu kurangkan dari harga buku.',
      amati='Anak membaca tabel dua arah dan menyelesaikan soal satu langkah maupun dua langkah.'),
]

W10_SOAL = [('Berapa tabungan Rina selama 4 minggu?', rp(sum(W10_TAB[0][1])), ''),
            ('Siapa yang tabungannya paling banyak setelah 4 minggu?', 'Sandi', ''),
            ('Pada minggu ke-3, berapa selisih tabungan Sandi dan Tari?', rp(W10_TAB[1][1][2] - W10_TAB[2][1][2]), ''),
            ('Pada minggu ke berapa Rina menabung paling banyak?', '4', ''),
            ('Berapa jumlah tabungan ketiga anak pada minggu ke-1?', rp(sum(r[1][0] for r in W10_TAB)), ''),
            ('Tari ingin membeli buku seharga Rp30.000. Berapa kekurangan uang Tari setelah 4 minggu?', rp(30000 - sum(W10_TAB[2][1])), '')]
SHEETS[-1]['blok'][1]['rows'] = W10_SOAL

def blk_turus(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    widths = [150, 250, 90]; x = (W - sum(widths)) / 2
    rows = [[nm, '', ''] for nm in b['cats']]
    yb = table(c, x, y, ['Data', 'Turus', 'Banyak'], rows, widths, rh=26, fill_cols=(2,))
    if b.get('contoh'):
        text(c, W - M - 72, y + 8, 'contoh 7:', 10, 'C', MUTED, 'r'); tally(c, W - M - 64, y + 5, 7, h=12, gap=4, col=MUTED)
    return yb - 12

def blk_urut4(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    n = len(b['ans']); bw = 100; gap = (W - 2 * M - 30 - n * bw) / (n - 1)
    for k in range(n):
        x = M + 30 + k * (bw + gap)
        number_bubble(c, x - 14, y - 14, str(k + 1), r=10, size=11)
        abox(c, x, y - 26, bw, 24, dashed=True)
    return y - 36

def sheet_fn(c, sh, y, ybot):
    y = instr(c, y, sh['ayo'])
    for b in sh['blok']:
        t = b['t']
        if t == 'kotak': y = blk_kotak(c, y, b, ybot)
        elif t == 'garis': y = blk_garis(c, y, b, ybot)
        elif t == 'soal': y = blk_soal(c, y, b, ybot)
        elif t == 'chart': y = blk_chart(c, y, b)
        elif t == 'tab': y = blk_tab(c, y, b)
        elif t == 'turus': y = blk_turus(c, y, b)
        elif t == 'urut4': y = blk_urut4(c, y, b)
        elif t == 'isian': y = blk_isian(c, y, b)
        else: y = RENDER[t](c, y, b)
    if y < ybot - 2: print('OVERFLOW', sh['code'], round(y - ybot), file=sys.stderr)
    else: print('sisa', sh['code'], round(y - ybot), file=sys.stderr)

for s in SHEETS: s['fn'] = sheet_fn

# ================================================================ pemeriksaan
def cek():
    from collections import Counter
    cnt = Counter(W1_LIST)
    assert dict(cnt) == W1_DATA and len(W1_LIST) == 24
    assert max(W1_DATA, key=W1_DATA.get) == 'mangga' and min(W1_DATA, key=W1_DATA.get) == 'semangka' and W1_DATA['mangga'] - W1_DATA['apel'] == 5
    d2 = dict(W2_DATA)
    assert max(d2, key=d2.get) == 'Selasa' and min(d2, key=d2.get) == 'Jumat' and sum(d2.values()) == 60 and d2['Selasa'] - d2['Rabu'] == 9
    assert sum(1 for v in d2.values() if v > 10) == 3 and d2['Kamis'] > d2['Senin'] and d2['Rabu'] != 2 * d2['Jumat']
    assert [k for k, _ in sorted(W2_DATA, key=lambda t: -t[1])] == ['Selasa', 'Kamis', 'Senin', 'Rabu', 'Jumat']
    d3 = dict(W3_DATA)
    assert d3['Citra'] == 10 and d3['Dodi'] == 3 and d3['Citra'] - d3['Budi'] == 5 and sum(d3.values()) == 32 and divmod(7, 2) == (3, 1)
    assert max(len(str(v)) for v in d3.values()) and max(v for v in d3.values()) // 2 <= 5    # muat di kotak (paling banyak 5 gambar)
    d4 = dict(W4_DATA)
    assert max(d4, key=d4.get) == 'sepak bola' and d4['renang'] == 6 and d4['sepak bola'] - d4['voli'] == 5 and sum(d4.values()) == 29
    assert sum(1 for v in d4.values() if v > 5) == 3 and d4['bulu tangkis'] - d4['voli'] == 3 and max(d4, key=d4.get) != 'lari'
    d5 = dict(W5_DATA)
    assert max(d5, key=d5.get) == 'kucing' and d5['kucing'] - d5['kelinci'] == 6 and sum(d5.values()) == 24
    d6 = dict(W6_DATA)
    assert d6['Rabu'] == 45 and min(d6, key=d6.get) == 'Selasa' and d6['Jumat'] - d6['Senin'] == 15 and sum(d6.values()) == 205
    assert [k for k, v in d6.items() if v == 2 * d6['Sabtu']] == ['Jumat'] and all(v % 5 == 0 for v in d6.values())
    d7 = dict(W7_DATA)
    assert d7['Desa Mekarsari'] == 65 and d7['Desa Tegalrejo'] - d7['Desa Karanganyar'] == 25 and sum(d7.values()) == 190
    assert [k.replace('Desa ', '') for k, _ in sorted(W7_DATA, key=lambda t: -t[1])] == SHEETS[6]['blok'][2]['ans']
    assert d7['Desa Sukamaju'] - d7['Desa Karanganyar'] == 10 and d7['Desa Mekarsari'] <= 70
    assert d4['voli'] + 2 == 6 and d6['Kamis'] == d6['Selasa'] + 10 and d6['Senin'] + d6['Selasa'] != d6['Rabu'] and 200 - sum(d7.values()) == 10
    d8 = dict(W8_DATA)
    assert d8['Senin'] > d8['Jumat'] and d8['Rabu'] == 2 * d8['Kamis'] and min(d8, key=d8.get) == 'Kamis'
    assert sum(d8.values()) == 60 and d8['Rabu'] - d8['Kamis'] == 8 and rp(d8['Rabu'] * W8_HARGA) == 'Rp48.000' and all(v % 2 == 0 for v in d8.values())
    tot = {n: sum(v) for n, v in W10_TAB}
    assert tot == {'Rina': 26000, 'Sandi': 27000, 'Tari': 24000} and max(tot, key=tot.get) == 'Sandi'
    assert W10_TAB[0][1].index(max(W10_TAB[0][1])) == 3
    assert [a for _, a, _ in W10_SOAL] == ['Rp26.000', 'Sandi', 'Rp3.000', '4', 'Rp19.000', 'Rp6.000']
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    return True

def key_text(code):
    s = next(x for x in SHEETS if x['code'] == code)
    out = []
    for b in s['blok']:
        t = b['t']
        if t == 'isian':
            vals = [a for _, _, a in b['rows'] if a]
            out.append(b['judul'] + ': ' + '; '.join(vals))
        elif t == 'pg': out.append(f"{b['judul']}: {LETTERS[b['ans']]}. {b['opsi'][b['ans']]}")
        elif t == 'bs': out.append(b['judul'] + ': ' + ', '.join('B' if v else 'S' for _, v in b['rows']))
        elif t == 'urut4': out.append(b['judul'] + ': ' + ', '.join(b['ans']))
        elif t == 'soal': out.append('; '.join(f'{i + 1}) {a}' for i, (_, a, _) in enumerate(b['rows'])))
    if code == 'W1': out.insert(0, 'Bagian A: ' + ', '.join(f'{k} {v}' for k, v in W1_DATA.items()))
    if code == 'W3': out.append('Piktogram: Fajar 2 gambar, Gita 3 gambar dan setengah gambar')
    if code == 'W5': out.insert(0, 'Diagram: ' + ', '.join(f'{k} {v}' for k, v in W5_DATA))
    if code == 'W8': out.insert(0, 'Bagian A: ' + ', '.join(f'{k} {v}' for k, v in W8_DATA))
    if code == 'W9': out.append('Sesuai data survei anak. Periksa: jumlah turus sama dengan banyak orang yang ditanya, dan tinggi batang sesuai turus')
    return '. '.join(out) + '.'

def build_cover(c):
    K.T = K.themes['DIAGRAM BATANG']
    band = 320
    c.setFillColor(Color(0.12, 0.25, 0.45)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Diagram Batang', 44, 'CB', white)
    text(c, M + 4, H - 158, 'dan Tabel', 44, 'CB', white)
    text(c, M + 4, H - 190, 'Turus, tabel, piktogram, dan diagram batang', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  kelas 4-5  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.74, 0.86, 1.0))
    c.setFillColor(white); c.roundRect(W - M - 200, H - band + 24, 200, 210, 10, stroke=0, fill=1)
    barchart(c, W - M - 196, H - band + 30, 192, 198, [('A', 5), ('B', 8), ('C', 3), ('D', 6)], 10, 1, 2)
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. W1-W5 untuk kelas 4: turus, tabel, piktogram, dan diagram batang dengan skala satu-satu.<br/>'
            '2. W6-W8 dan W10 untuk kelas 5: diagram batang dengan skala 2 atau 5, diagram mendatar, dan tabel beberapa kolom.<br/>'
            '3. W9 adalah proyek survei kecil. Siapkan pensil warna dan penggaris untuk W5 dan W9.<br/>'
            '4. Satu lembar sekitar 20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi mengikuti Matematika fase B dan C Kurikulum Merdeka (analisis data dan peluang: menyajikan dan membaca data dalam tabel, piktogram, dan diagram batang). '
            'Semua diagram digambar dari data di program, dan semua jawaban diperiksa sebelum lembar ini dibuat.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Diagram Batang dan Tabel SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Diagram-Batang-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
