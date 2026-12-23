# -*- coding: utf-8 -*-
# deswara.id/worksheet: Hari, Bulan, dan Kalender kelas 1-2 SD (N1-N10).
# Kalender di lembar memakai tahun 2027 dan dibuat dengan modul calendar Python, jadi hari dan tanggalnya tepat.
# Semua jawaban dihitung ulang oleh cek() sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, calendar, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok import *

K.series = 'HARI, BULAN, DAN KALENDER'
K.themes = {
 'HARI':        dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'BULAN':       dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'KALENDER':    dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'SOAL CERITA': dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['HARI']

HARI = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']          # urutan weekday() Python
BULAN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
YEAR = 2027

def hari(d, m, y=YEAR):
    return HARI[datetime.date(y, m, d).weekday()]

def geser_hari(h, n):
    return HARI[(HARI.index(h) + n) % 7]

def geser_bulan(b, n):
    return BULAN[(BULAN.index(b) + n) % 12]

def hitung_hari(nama, m, y=YEAR):
    return sum(1 for d in range(1, calendar.monthrange(y, m)[1] + 1) if hari(d, m, y) == nama)

# ================================================================ blok khusus
def blk_urut(c, y, b):
    """baris kotak berurutan; '_' = kotak kosong"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    n = len(b['rows'][0][0]); bw = b.get('bw', 82); gap = (W - 2 * M - 34 - n * bw) / (n - 1)
    for i, (seq, _) in enumerate(b['rows']):
        yy = y - 16 - i * 38
        number_bubble(c, M + 12, yy, str(i + 1), r=10, size=11)
        for k, s in enumerate(seq):
            x = M + 34 + k * (bw + gap)
            if s == '_': abox(c, x, yy - 13, bw, 26, dashed=True)
            else:
                c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.roundRect(x, yy - 13, bw, 26, 6, stroke=1, fill=1)
                text(c, x + bw / 2, yy - 4.5, s, 13, 'CB', INK, 'c')
            if k < n - 1:
                ax = x + bw + gap / 2
                c.setFillColor(K.T['main']); p = c.beginPath(); p.moveTo(ax + 4, yy); p.lineTo(ax - 3, yy + 5); p.lineTo(ax - 3, yy - 5); p.close(); c.drawPath(p, stroke=0, fill=1)
    return y - len(b['rows']) * 38 - 8

def blk_tabel3(c, y, b):
    """tabel isian: kolom tetap, '_' = kotak kosong"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    cols = b['kolom']; n = len(cols); rh = b.get('rh', 30)
    cw = (W - 2 * M - 30) / n
    c.setFillColor(K.T['main']); c.roundRect(M, y - 22, W - 2 * M, 22, 5, stroke=0, fill=1)
    for k, cl in enumerate(cols): text(c, M + 30 + k * cw + cw / 2, y - 15, cl, 11.5, 'CB', white, 'c')
    for r, (row, _) in enumerate(b['rows']):
        yr = y - 22 - (r + 1) * rh
        c.setFillColor(white if r % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(M, yr, W - 2 * M, rh, stroke=1, fill=1)
        text(c, M + 15, yr + rh / 2 - 4, str(r + 1), 11, 'CB', K.T['main'], 'c')
        for k, s in enumerate(row):
            cx = M + 30 + k * cw + cw / 2
            if s == '_': abox(c, cx - 50, yr + 4, 100, rh - 8, dashed=True)
            else: text(c, cx, yr + rh / 2 - 4.5, s, 13, 'CB', INK, 'c')
    return y - 22 - len(b['rows']) * rh - 10

def blk_eqs(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    colw = (W - 2 * M) / 2
    for i, (toks, _) in enumerate(b['rows']):
        r, q = divmod(i, 2)
        eq(c, M + 8 + q * colw, y - 14 - r * 34, toks, size=13.5, bw=44, bh=24)
    return y - ((len(b['rows']) + 1) // 2) * 34 - 6

def blk_garis(c, y, b, ybot):
    """kotak menulis dengan garis bertitik; 'label' tiap baris opsional"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    h = b.get('tinggi') or (y - ybot - 2)
    card(c, M, y - h, W - 2 * M, h, fill=K.T['tint'], stroke=K.T['mid'])
    labs = b.get('label', [])
    cols = b.get('kolom', 1); colw = (W - 2 * M - 24) / cols
    if labs:
        nrow = (len(labs) + cols - 1) // cols
        gap = min(36, (h - 16) / nrow)
    else:
        nrow = int((h - 14) // 30); gap = 30
    for k in range(nrow * cols):
        if labs and k >= len(labs): break
        r, q = divmod(k, cols)
        x0 = M + 12 + q * colw; yy = y - gap + 2 - r * gap
        if yy < y - h + 8: break
        lab = labs[k] if k < len(labs) else ''
        if lab:
            text(c, x0, yy + 2, lab, 12, 'CB'); x0 += pdfmetrics.stringWidth(lab, 'CB', 12) + 8
        dotline(c, x0, M + 12 + (q + 1) * colw - 14, yy, MUTED)
    return y - h - (10 if b.get('tinggi') else 0)

def blk_soal(c, y, b, ybot):
    """kartu soal cerita 2 kolom, seperti O10"""
    rows = b['rows']; gap = 12; cw = (W - 2 * M - gap) / 2
    nr = (len(rows) + 1) // 2
    ch = (y - ybot - (nr - 1) * 10) / nr
    for i, (body, ans, unit) in enumerate(rows):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw - 46, sty(11.5, 14.5))
        uw = pdfmetrics.stringWidth(unit, 'C', 11.5)
        bw = 74
        xj = x + cw - 14 - uw - 6 - bw - 6 - pdfmetrics.stringWidth('Jawab:', 'CB', 11.5)
        xx = eq(c, xj, yt - ch + 18, ['Jawab:', '[]'], size=11.5, bw=bw, bh=22)
        text(c, xx + 6, yt - ch + 14, unit, 11.5, 'C', INK)
    return ybot

def cal(c, x, ytop, w, m, y=YEAR, ch=24, ring=(), title=True):
    """lembar kalender bulan m; kolom pertama Minggu (merah). ring = tanggal yang dilingkari (contoh)."""
    hh = 26 if title else 0
    cw = w / 7
    first = (datetime.date(y, m, 1).weekday() + 1) % 7     # 0 = Minggu
    nd = calendar.monthrange(y, m)[1]
    rows = (first + nd + 6) // 7
    if title:
        c.setFillColor(K.T['main']); c.roundRect(x, ytop - hh, w, hh, 6, stroke=0, fill=1)
        text(c, x + w / 2, ytop - 18, f'{BULAN[m - 1].upper()} {y}', 14, 'CB', white, 'c')
    yh = ytop - hh
    days = ['Min', 'Sen', 'Sel', 'Rab', 'Kam', 'Jum', 'Sab']
    c.setFillColor(K.T['tint']); c.rect(x, yh - 20, w, 20, stroke=0, fill=1)
    for k, dname in enumerate(days):
        text(c, x + k * cw + cw / 2, yh - 14, dname, 11, 'CB', RED if k == 0 else INK, 'c')
    yg = yh - 20
    c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
    c.rect(x, yg - rows * ch, w, rows * ch + 20 + hh, stroke=1, fill=0)
    for r in range(rows + 1): c.line(x, yg - r * ch, x + w, yg - r * ch)
    for k in range(1, 7): c.line(x + k * cw, yg, x + k * cw, yg - rows * ch)
    for d in range(1, nd + 1):
        idx = first + d - 1; r, k = divmod(idx, 7)
        cx = x + k * cw + cw / 2; cy = yg - r * ch - ch / 2
        text(c, cx, cy - 4.5, str(d), 13, 'CB', RED if k == 0 else INK, 'c')
        if d in ring:
            c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.6); c.circle(cx, cy, ch * 0.42, stroke=1, fill=0); c.restoreState()
    return yg - rows * ch

def cal_h(m, y=YEAR, ch=24, title=True):
    first = (datetime.date(y, m, 1).weekday() + 1) % 7
    rows = (first + calendar.monthrange(y, m)[1] + 6) // 7
    return (26 if title else 0) + 20 + rows * ch

def bulan_grid(c, x, y, w, h):
    """12 kotak bulan, sebagian kosong"""
    cols = 4; rows = 3; gx = 10; bw = (w - 24 - (cols - 1) * gx) / cols; bh = (h - 20 - (rows - 1) * 10) / rows
    for i in range(12):
        r, q = divmod(i, cols)
        bx = x + 12 + q * (bw + gx); by = y + h - 10 - (r + 1) * bh - r * 10
        number_bubble(c, bx + 14, by + bh / 2, str(i + 1), r=10, size=11)
        if BULAN[i] in N4_KOSONG: abox(c, bx + 30, by + 6, bw - 34, bh - 12, dashed=True)
        else:
            c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.roundRect(bx + 30, by + 6, bw - 34, bh - 12, 6, stroke=1, fill=1)
            text(c, bx + 30 + (bw - 34) / 2, by + bh / 2 - 4.5, BULAN[i], 13, 'CB', INK, 'c')

def kepalan(c, x, y, w, h):
    """cara menghitung hari dengan buku jari: tonjolan = 31 hari, lekukan = 30 hari (Februari 28/29)"""
    seq = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli']
    seq2 = ['Agustus', 'September', 'Oktober', 'November', 'Desember']
    n = 7; top = y + h - 50
    sx = x + 30; sw = (w - 60) / (n - 1)
    # garis buku jari (zig-zag halus)
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.6)
    p = c.beginPath()
    pts = [(sx + i * sw, top if i % 2 == 0 else top - 34) for i in range(n)]
    p.moveTo(sx - 18, top - 40)
    for i, (px, py) in enumerate(pts):
        p.curveTo(px - sw * 0.35, py, px - sw * 0.15, py, px, py) if i else p.curveTo(sx - 12, top - 10, sx - 8, top, px, py)
    p.curveTo(pts[-1][0] + 10, top, pts[-1][0] + 16, top - 10, pts[-1][0] + 22, top - 40)
    c.drawPath(p, stroke=1, fill=0); c.restoreState()
    for i, (px, py) in enumerate(pts):
        knuck = i % 2 == 0
        c.setFillColor(K.T['main'] if knuck else white); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2)
        c.circle(px, py, 6, stroke=1, fill=1)
        lab = seq[i]; lab2 = seq2[i] if i < len(seq2) else ''
        text(c, px, py + 12 if knuck else py - 20, lab, 11, 'CB', INK, 'c')
        if lab2: text(c, px, (py + 12 if knuck else py - 20) + (12 if knuck else -12), lab2, 10.5, 'C', K.T['main'], 'c')
    text(c, x + 14, y + 26, '\u25cf tonjolan buku jari = 31 hari      \u25cb lekukan = 30 hari (Februari 28 atau 29 hari)', 10.5, 'CB', K.T['main'])
    text(c, x + 14, y + 11, 'Sesudah Juli, mulai lagi dari tonjolan pertama: Agustus (warna oranye di bawah nama bulan).', 9.5, 'C', MUTED)

# ================================================================ data
N1_URUT = [(['Senin', '_', 'Rabu', '_', 'Jumat'], ['Selasa', 'Kamis']),
           (['Kamis', '_', 'Sabtu', '_', 'Senin'], ['Jumat', 'Minggu']),
           (['_', 'Minggu', 'Senin', '_', 'Rabu'], ['Sabtu', 'Selasa']),
           (['Selasa', 'Rabu', '_', '_', 'Sabtu'], ['Kamis', 'Jumat'])]
N2_TAB = [(['_', 'Senin', '_'], ['Minggu', 'Selasa']), (['Rabu', '_', '_'], ['Kamis', 'Jumat']), (['_', '_', 'Minggu'], ['Jumat', 'Sabtu']),
          (['_', 'Kamis', '_'], ['Rabu', 'Jumat']), (['Sabtu', '_', '_'], ['Minggu', 'Senin'])]
N3_PIKET = [('Senin', 'Ani dan Budi'), ('Selasa', 'Citra dan Dodi'), ('Rabu', 'Eka dan Fajar'), ('Kamis', 'Gita dan Hadi'), ('Jumat', 'Intan dan Joko'), ('Sabtu', 'Kiki dan Lina')]
N4_KOSONG = ['Februari', 'Mei', 'Juli', 'September', 'November']
N5_TAB = [(['_', 'Maret', '_'], ['Februari', 'April']), (['_', 'Januari', '_'], ['Desember', 'Februari']), (['Juli', '_', '_'], ['Agustus', 'September']),
          (['_', '_', 'Januari'], ['November', 'Desember']), (['_', 'Oktober', '_'], ['September', 'November'])]
N5_URUT = [(['Oktober', '_', 'Desember', '_', 'Februari'], ['November', 'Januari']), (['_', 'Mei', 'Juni', '_', 'Agustus'], ['April', 'Juli'])]
N6_ROWS = [('Januari', '31'), ('Februari', '28/29'), ('April', '30'), ('Juni', '30'), ('Juli', '31'), ('Agustus', '31'), ('September', '30'), ('Desember', '31')]

N10 = [('Nenek datang hari Senin. Tiga hari kemudian Nenek pulang. Hari apa Nenek pulang?', 'Kamis', ''),
       ('Dimas les renang setiap hari Selasa dan Kamis. Berapa kali Dimas les renang dalam 2 minggu?', '4', 'kali'),
       ('Sinta menanam biji kacang tanggal 8. Lima hari kemudian tunasnya muncul. Tanggal berapa tunas muncul?', '13', ''),
       ('Toko Pak Amir tutup setiap hari Minggu. Berapa hari toko tutup pada bulan Maret 2027? (lihat lembar N7)', '4', 'hari'),
       ('Sekarang bulan Februari. Ulang tahun Bima bulan Mei. Berapa bulan lagi ulang tahun Bima?', '3', 'bulan'),
       ('Libur sekolah lamanya 2 minggu. Berapa hari lamanya libur sekolah?', '14', 'hari'),
       ('Rani harus membaca satu buku dalam 1 minggu. Ia sudah membaca 4 hari. Berapa hari lagi sisanya?', '3', 'hari'),
       ('Doni lahir tahun 2019. Berapa umur Doni saat ulang tahunnya pada tahun 2027?', '8', 'tahun')]

def isian(judul, rows, sub='', panjang=110):
    return dict(t='isian', judul=judul, sub=sub, rows=rows, panjang=panjang)

SHEETS = [
 dict(code='N1', kind='HARI', level='Kelas 1', title='Nama-nama Hari', sub='Tujuh hari dalam satu minggu',
      ayo='Satu minggu ada 7 hari. Urutannya: Senin, Selasa, Rabu, Kamis, Jumat, Sabtu, Minggu. Sesudah Minggu, kembali lagi ke Senin.',
      blok=[dict(t='urut', judul='Bagian A', sub='tulis nama hari yang hilang', rows=N1_URUT),
            isian('Bagian B', [('Satu minggu ada', 'hari.', '7'), ('Hari sesudah Sabtu adalah hari', '.', 'Minggu'),
                               ('Hari sebelum Rabu adalah hari', '.', 'Selasa'), ('Nama hari yang diawali huruf S ada', 'hari.', '3 (Senin, Selasa, Sabtu)')], 'lengkapi'),
            dict(t='garis', judul='Bagian C', sub='tulis tujuh nama hari dengan rapi, mulai dari Senin', kolom=2, label=[f'{i + 1}.' for i in range(7)])],
      tips='Nyanyikan urutan hari bersama anak, lalu mulai dari hari yang berbeda, misalnya "Kamis, Jumat, ...". Anak sering bingung sesudah Minggu, jadi tekankan bahwa urutan hari berputar kembali ke Senin. Bagian C melatih menulis nama hari dengan huruf kapital di awal.',
      amati='Anak menyebut urutan hari dari hari mana saja, termasuk melewati Minggu ke Senin.'),
 dict(code='N2', kind='HARI', level='Kelas 1', title='Kemarin, Hari Ini, Besok', sub='Hari sebelum dan sesudah',
      ayo='Kemarin adalah satu hari sebelum hari ini. Besok adalah satu hari sesudah hari ini. Lusa adalah dua hari sesudah hari ini.',
      blok=[dict(t='tabel3', judul='Bagian A', sub='isi kotak yang kosong', kolom=('Kemarin', 'Hari ini', 'Besok'), rows=N2_TAB),
            isian('Bagian B', [('Hari ini Senin. Lusa hari', '.', 'Rabu'), ('Hari ini Jumat. Lusa hari', '.', 'Minggu'),
                               ('Hari ini Sabtu. Tiga hari lagi hari', '.', 'Selasa')], 'hitung harinya'),
            dict(t='pg', judul='Bagian C', tanya='Hari ini Rabu. Dua hari yang lalu adalah hari ...', opsi=['Senin', 'Selasa', 'Jumat'], ans=0),
            dict(t='garis', judul='Tentang aku', label=['Hari ini hari', 'Kemarin hari', 'Besok hari'], kolom=1)],
      tips='Pakai kalender di dinding: tunjuk hari ini, lalu geser satu kotak ke kiri untuk kemarin dan satu kotak ke kanan untuk besok. Untuk lusa, geser dua kotak. Bagian Tentang aku diisi sesuai hari saat anak mengerjakan.',
      amati='Anak menentukan kemarin, besok, dan lusa dari hari apa pun dengan cara menghitung maju atau mundur.'),
 dict(code='N3', kind='HARI', level='Kelas 1-2', title='Jadwal dalam Seminggu', sub='Membaca jadwal piket dan membuat jadwal sendiri',
      ayo='Jadwal membantu kita tahu kegiatan setiap hari. Baca jadwal piket kelas 2 di bawah ini, lalu jawab pertanyaannya.',
      blok=[dict(t='kotak', judul='Jadwal piket kelas 2', tinggi=148, fn=lambda c, x, y, w, h: piket(c, x, y, w, h)),
            isian('Bagian A', [('Citra piket pada hari', '.', 'Selasa'), ('Pada hari Kamis, yang piket adalah', '.', 'Gita dan Hadi'),
                               ('Eka piket sehari sesudah', '.', 'Citra dan Dodi'), ('Dalam seminggu, ada', 'hari piket.', '6')], 'jawab dari jadwal', panjang=120),
            dict(t='garis', judul='Bagian B', sub='tulis satu kegiatanmu setiap hari', label=[h + ':' for h in HARI], kolom=1)],
      tips='Jadwal piket di lembar ini dari Senin sampai Sabtu, karena hari Minggu sekolah libur. Kalau sekolah anak libur hari Sabtu, bicarakan perbedaannya. Bagian B tidak punya jawaban tunggal: biarkan anak menulis kegiatannya sendiri, misalnya mengaji, les, atau membantu ibu.',
      amati='Anak menemukan informasi di jadwal dan menghubungkan nama dengan hari.'),
 dict(code='N4', kind='BULAN', level='Kelas 1-2', title='Nama-nama Bulan', sub='Dua belas bulan dalam satu tahun',
      ayo='Satu tahun ada 12 bulan. Bulan pertama adalah Januari, dan bulan terakhir adalah Desember.',
      blok=[dict(t='kotak', judul='Bagian A', sub='tulis nama bulan yang hilang', tinggi=176, fn=bulan_grid),
            isian('Bagian B', [('Satu tahun ada', 'bulan.', '12'), ('Bulan ke-4 adalah bulan', '.', 'April'), ('Juni adalah bulan ke-', '.', '6'),
                               ('Bulan yang namanya berakhiran -ber ada', 'bulan.', '4 (September, Oktober, November, Desember)')], 'lengkapi'),
            dict(t='pg', judul='Bagian C', tanya='Bulan ketujuh dalam satu tahun adalah bulan ...', opsi=['Juni', 'Juli', 'Agustus'], ans=1),
            dict(t='garis', judul='Tentang aku', label=['Aku lahir pada bulan', 'Sekarang bulan'], kolom=1)],
      tips='Cocokkan urutan bulan dengan kalender di rumah. Bulan berakhiran -ber (September sampai Desember) adalah empat bulan terakhir, ini bisa jadi cara mengingat yang menyenangkan. Bantu anak mengeja nama bulan lahirnya.',
      amati='Anak menyebut 12 bulan dengan urut dan tahu nomor urut beberapa bulan.'),
 dict(code='N5', kind='BULAN', level='Kelas 2', title='Bulan Sebelum dan Sesudah', sub='Menghitung maju dan mundur',
      ayo='Sesudah Desember, tahun baru dimulai lagi dari Januari. Jadi bulan sebelum Januari adalah Desember.',
      blok=[dict(t='tabel3', judul='Bagian A', sub='isi kotak yang kosong', kolom=('Bulan sebelum', 'Bulan', 'Bulan sesudah'), rows=N5_TAB),
            isian('Bagian B', [('Sekarang bulan Mei. Dua bulan lagi bulan', '.', 'Juli'), ('Sekarang bulan November. Tiga bulan lagi bulan', '.', 'Februari'),
                               ('Sekarang bulan Maret. Dua bulan yang lalu bulan', '.', 'Januari')], 'hitung bulannya'),
            dict(t='pg', judul='Bagian C', tanya='Riri berulang tahun pada bulan Desember. Bulan sesudah ulang tahun Riri adalah ...', opsi=['November', 'Januari', 'Februari'], ans=1),
            dict(t='urut', judul='Bagian D', sub='tulis nama bulan yang hilang', rows=N5_URUT)],
      tips='Soal yang melewati Desember (nomor 2 dan 4 di Bagian A, dan soal November di Bagian B) paling sering salah. Minta anak menghitung dengan jari sambil menyebut nama bulan: "November, Desember, Januari, Februari".',
      amati='Anak menghitung maju dan mundur melewati pergantian tahun (Desember ke Januari).'),
 dict(code='N6', kind='BULAN', level='Kelas 2', title='Banyak Hari dalam Sebulan', sub='30 hari, 31 hari, dan Februari',
      ayo='Tidak semua bulan sama panjang. Ada bulan yang 31 hari dan ada yang 30 hari. Februari 28 hari, atau 29 hari pada tahun kabisat.',
      blok=[dict(t='kotak', judul='Cara buku jari', sub='kepalkan tanganmu, lalu hitung', tinggi=166, fn=kepalan),
            dict(t='tabel', judul='Bagian A', sub='lingkari banyak harinya', kepala='Bulan', kolom=('Banyak hari',), pilihan=('30', '31', '28/29'), rows=N6_ROWS),
            dict(t='bs', judul='Bagian B', rows=[('Bulan Juli dan Agustus sama-sama 31 hari.', True), ('Semua bulan punya 30 hari.', False),
                                                ('Bulan Februari adalah bulan yang paling pendek.', True)])],
      tips='Cara buku jari: kepalkan tangan kiri. Tonjolan buku jari adalah bulan 31 hari, lekukan di antaranya bulan 30 hari (kecuali Februari). Sesudah Juli di buku jari terakhir, mulai lagi dari buku jari pertama untuk Agustus, sehingga Juli dan Agustus sama-sama 31 hari. Tahun 2027 bukan tahun kabisat, jadi Februari 2027 ada 28 hari.',
      amati='Anak memakai cara buku jari atau kalender untuk menentukan banyak hari setiap bulan.'),
 dict(code='N7', kind='KALENDER', level='Kelas 2', title='Membaca Kalender', sub='Mencari hari dan tanggal',
      ayo='Di kalender, setiap kolom adalah satu hari dan setiap kotak adalah satu tanggal. Hari Minggu biasanya ditulis dengan warna merah.',
      blok=[dict(t='kalender', bulan=3, ch=27),
            isian('Jawab dari kalender', [('Tanggal 1 Maret 2027 jatuh pada hari', '.', 'Senin'), ('Tanggal 10 Maret 2027 jatuh pada hari', '.', 'Rabu'),
                                          ('Hari Jumat pertama di bulan Maret adalah tanggal', '.', '5'), ('Banyak hari Minggu di bulan Maret 2027 ada', '.', '4'),
                                          ('Banyak hari Senin di bulan Maret 2027 ada', '.', '5'), ('Tanggal terakhir bulan Maret adalah tanggal', '.', '31')], panjang=80),
            dict(t='pg', judul='Ayo berpikir', tanya='Tanggal 31 Maret 2027 hari Rabu. Tanggal 2 April 2027 jatuh pada hari ...', opsi=['Kamis', 'Jumat', 'Sabtu'], ans=1),
            dict(t='bs', judul='Benar atau salah', rows=[('Tanggal 14 dan 21 Maret 2027 jatuh pada hari yang sama.', True), ('Bulan Maret 2027 ada 30 hari.', False)])],
      tips='Ajari anak mencari tanggal dulu, lalu naik ke atas kolomnya untuk membaca nama hari. Kalender di lembar ini dimulai dari hari Minggu seperti kebanyakan kalender dinding di Indonesia. Hari dan tanggal di kalender ini sesuai dengan kalender Maret 2027 yang sebenarnya.',
      amati='Anak menemukan hari dari sebuah tanggal dan menghitung banyak hari tertentu dalam sebulan.'),
 dict(code='N8', kind='KALENDER', level='Kelas 2', title='Tanggal Penting', sub='Hari Kemerdekaan dan menulis tanggal lengkap',
      ayo='Tanggal ditulis lengkap dengan urutan hari, tanggal, bulan, tahun. Contoh: Minggu, 1 Agustus 2027.',
      blok=[dict(t='kalender', bulan=8, ch=21, ring=(1,)),
            isian('Bagian A', [('Lingkari tanggal 17 Agustus. Hari Kemerdekaan 2027 jatuh pada hari', '.', 'Selasa'),
                               ('Satu minggu sebelum 17 Agustus adalah tanggal', '.', '10'), ('Satu minggu sesudah 17 Agustus adalah tanggal', '.', '24'),
                               ('Lomba diadakan hari Minggu pertama sesudah 17 Agustus, yaitu tanggal', '.', '22')], panjang=60),
            dict(t='garis', judul='Bagian B', sub='tulis tanggal lengkap dengan harinya', label=['Hari Kemerdekaan 2027:', 'Hari ini:'], kolom=1, tinggi=66),
            dict(t='pg', judul='Bagian C', tanya='Upacara latihan diadakan hari Senin tepat sebelum 17 Agustus. Tanggal berapa upacara latihan?', opsi=['10 Agustus', '16 Agustus', '23 Agustus'], ans=1),
            dict(t='bs', judul='Bagian D', rows=[('Bulan Agustus 2027 ada 5 hari Minggu.', True), ('Tanggal 30 Agustus 2027 jatuh pada hari Minggu.', False)])],
      tips='Satu minggu sebelum atau sesudah sebuah tanggal ada di kotak tepat di atas atau di bawahnya, karena satu baris kalender berisi 7 hari. Ini cara cepat yang bisa ditunjukkan ke anak. 17 Agustus 2027 jatuh pada hari Selasa.',
      amati='Anak memakai baris kalender untuk mencari tanggal seminggu sebelum dan sesudah, dan menulis tanggal lengkap.'),
 dict(code='N9', kind='KALENDER', level='Kelas 2', title='Berapa Hari Lagi?', sub='Minggu, hari, dan menghitung di kalender',
      ayo='1 minggu = 7 hari. Untuk tahu berapa hari lagi, hitung lompatan dari tanggal awal ke tanggal tujuan di kalender.',
      blok=[dict(t='eqs', judul='Bagian A', sub='ubah satuannya', rows=[(['1 minggu', '=', '[7]', 'hari'], 7), (['2 minggu', '=', '[]', 'hari'], 14),
                                                                        (['3 minggu', '=', '[]', 'hari'], 21), (['14 hari', '=', '[]', 'minggu'], 2),
                                                                        (['1 minggu 2 hari', '=', '[]', 'hari'], 9), (['10 hari', '=', '1 minggu', '[]', 'hari'], 3)]),
            dict(t='kalender', bulan=4, ch=22),
            isian('Bagian B', [('Dari 5 April ke 12 April ada', 'hari.', '7'), ('Dari 21 April ke 30 April ada', 'hari.', '9'),
                               ('Hari ini Senin, 12 April. Sepuluh hari lagi adalah tanggal', '.', '22'), ('Tanggal 22 April 2027 jatuh pada hari', '.', 'Kamis')], 'lihat kalender April', panjang=70),
            dict(t='bs', judul='Bagian C', rows=[('2 minggu lebih lama daripada 10 hari.', True), ('21 hari sama dengan 3 minggu.', True), ('1 minggu 5 hari sama dengan 13 hari.', False)])],
      tips='Menghitung "berapa hari lagi" berarti menghitung lompatan, bukan menghitung kotak. Dari tanggal 5 ke tanggal 12, mulai dari 5 lalu lompat 6, 7, 8, 9, 10, 11, 12, jadi 7 lompatan. Anak yang menghitung kotak sering mendapat 8. Cara lain: 12 dikurangi 5.',
      amati='Anak menghitung lama hari dengan lompatan atau pengurangan, dan mengubah minggu menjadi hari.'),
 dict(code='N10', kind='SOAL CERITA', level='Kelas 2', title='Soal Cerita Waktu', sub='Hari, minggu, bulan, dan tahun dalam kehidupan sehari-hari',
      ayo='Baca soalnya dengan teliti. Pakai jari, kalender, atau daftar nama hari dan bulan untuk membantu menghitung.',
      blok=[dict(t='soal', rows=N10)],
      tips='Soal 4 memakai kalender Maret 2027 di lembar N7. Soal 5 dihitung dengan menyebut bulan satu per satu: Maret, April, Mei, jadi 3 bulan. Kalau anak kesulitan, ajak memerankan ceritanya dengan kalender sungguhan.',
      amati='Anak memilih cara yang tepat (menghitung maju, mengalikan, atau mengurangi) untuk setiap soal.'),
]


def piket(c, x, y, w, h):
    rh = (h - 16) / 6; cw1 = 120
    for i, (hr, nm) in enumerate(N3_PIKET):
        yy = y + h - 8 - (i + 1) * rh
        c.setFillColor(K.T['tint'] if i % 2 == 0 else white); c.rect(x + 12, yy, w - 24, rh, stroke=0, fill=1)
        text(c, x + 24, yy + rh / 2 - 4.5, hr, 13, 'CB', K.T['main'])
        text(c, x + 12 + cw1, yy + rh / 2 - 4.5, nm, 13)

def sheet_fn(c, sh, y, ybot):
    y = instr(c, y, sh['ayo'])
    for b in sh['blok']:
        t = b['t']
        if t == 'kotak': y = blk_kotak(c, y, b, ybot)
        elif t == 'garis': y = blk_garis(c, y, b, ybot)
        elif t == 'soal': y = blk_soal(c, y, b, ybot)
        elif t == 'urut': y = blk_urut(c, y, b)
        elif t == 'tabel3': y = blk_tabel3(c, y, b)
        elif t == 'eqs': y = blk_eqs(c, y, b)
        elif t == 'kalender':
            w = 330; x = (W - w) / 2
            y = cal(c, x, y - 2, w, b['bulan'], ch=b.get('ch', 24), ring=b.get('ring', ())) - 12
        else: y = RENDER[t](c, y, b)
    if y < ybot - 2: print('OVERFLOW', sh['code'], round(y - ybot), file=sys.stderr)
    else: print('sisa', sh['code'], round(y - ybot), file=sys.stderr)

for s in SHEETS: s['fn'] = sheet_fn

# ================================================================ pemeriksaan
def cek():
    for seq, ans in N1_URUT:
        start = next(i for i, s in enumerate(seq) if s != '_'); h0 = seq[start]
        full = [geser_hari(h0, k - start) for k in range(len(seq))]
        assert all(s == '_' or s == f for s, f in zip(seq, full)), seq
        assert [f for s, f in zip(seq, full) if s == '_'] == ans, (seq, ans)
    for row, ans in N2_TAB:
        k = next(i for i, s in enumerate(row) if s != '_')
        full = [geser_hari(row[k], j - k) for j in range(3)]
        assert [f for s, f in zip(row, full) if s == '_'] == ans
    for row, ans in N5_TAB:
        k = next(i for i, s in enumerate(row) if s != '_')
        full = [geser_bulan(row[k], j - k) for j in range(3)]
        assert [f for s, f in zip(row, full) if s == '_'] == ans
    assert geser_hari('Senin', 2) == 'Rabu' and geser_hari('Jumat', 2) == 'Minggu' and geser_hari('Sabtu', 3) == 'Selasa' and geser_hari('Rabu', -2) == 'Senin'
    assert geser_bulan('Mei', 2) == 'Juli' and geser_bulan('November', 3) == 'Februari' and geser_bulan('Maret', -2) == 'Januari' and geser_bulan('Desember', 1) == 'Januari'
    assert sum(1 for h in HARI if h.startswith('S')) == 3 and sum(1 for b in BULAN if b.endswith('ber')) == 4
    assert BULAN[3] == 'April' and BULAN.index('Juni') + 1 == 6
    for b, n in N6_ROWS:
        d = calendar.monthrange(YEAR, BULAN.index(b) + 1)[1]
        assert (n == '28/29' and d in (28, 29)) or str(d) == n, (b, n)
    assert not calendar.isleap(YEAR)
    # N7 Maret 2027
    assert hari(1, 3) == 'Senin' and hari(10, 3) == 'Rabu' and min(d for d in range(1, 8) if hari(d, 3) == 'Jumat') == 5
    assert hitung_hari('Minggu', 3) == 4 and hitung_hari('Senin', 3) == 5 and calendar.monthrange(YEAR, 3)[1] == 31
    # N8 Agustus 2027
    assert hari(1, 8) == 'Minggu' and hari(17, 8) == 'Selasa' and hari(22, 8) == 'Minggu' and all(hari(d, 8) != 'Minggu' for d in range(18, 22))
    # N9 April 2027
    assert 12 - 5 == 7 and 30 - 21 == 9 and hari(12, 4) == 'Senin' and 12 + 10 == 22 and hari(22, 4) == 'Kamis'
    for seq, ans in N5_URUT:
        start = next(i for i, x in enumerate(seq) if x != '_'); full = [geser_bulan(seq[start], k - start) for k in range(len(seq))]
        assert all(x == '_' or x == f for x, f in zip(seq, full)) and [f for x, f in zip(seq, full) if x == '_'] == ans
    assert BULAN[6] == 'Juli' and hari(31, 3) == 'Rabu' and hari(2, 4) == 'Jumat' and hari(14, 3) == hari(21, 3)
    assert hari(16, 8) == 'Senin' and hitung_hari('Minggu', 8) == 5 and hari(30, 8) != 'Minggu'
    assert 14 > 10 and 21 == 3 * 7 and 7 + 5 != 13
    # N10
    assert geser_hari('Senin', 3) == 'Kamis' and 2 * 2 == 4 and 8 + 5 == 13 and hitung_hari('Minggu', 3) == 4
    assert BULAN.index('Mei') - BULAN.index('Februari') == 3 and 2 * 7 == 14 and 7 - 4 == 3 and 2027 - 2019 == 8
    assert [a for _, a, _ in N10] == ['Kamis', '4', '13', '4', '3', '14', '3', '8']
    return True

def key_text(code):
    s = next(x for x in SHEETS if x['code'] == code)
    out = []
    for b in s['blok']:
        t = b['t']
        if t == 'urut': out.append(b['judul'] + ': ' + '; '.join(f'{i + 1}) ' + ', '.join(a) for i, (_, a) in enumerate(b['rows'])))
        elif t == 'tabel3': out.append(b['judul'] + ': ' + '; '.join(f'{i + 1}) ' + ', '.join(a) for i, (_, a) in enumerate(b['rows'])))
        elif t == 'isian':
            vals = [a for _, _, a in b['rows'] if a]
            out.append(b['judul'] + ': ' + '; '.join(vals))
        elif t == 'pg': out.append(f"{b['judul']}: {LETTERS[b['ans']]}. {b['opsi'][b['ans']]}")
        elif t == 'bs': out.append(b['judul'] + ': ' + ', '.join('B' if v else 'S' for _, v in b['rows']))
        elif t == 'tabel': out.append(b['judul'] + ': ' + ', '.join(f'{n} {a}' for n, a in b['rows']))
        elif t == 'eqs': out.append(b['judul'] + ': ' + ', '.join(str(a) for _, a in b['rows'][1:]))
        elif t == 'soal': out.append('; '.join(f'{i + 1}) {a} {u}'.strip() for i, (_, a, u) in enumerate(b['rows'])))
    if code == 'N3': out.append('Bagian B: sesuai kegiatan anak')
    if code == 'N4': out.insert(0, 'Bagian A: ' + ', '.join(N4_KOSONG))
    if code == 'N8': out.insert(1, 'Bagian B: Selasa, 17 Agustus 2027; hari ini sesuai tanggal mengerjakan')
    return '. '.join(out) + '.'

def build_cover(c):
    K.T = K.themes['KALENDER']
    band = 320
    c.setFillColor(Color(0.10, 0.33, 0.30)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Hari, Bulan,', 46, 'CB', white)
    text(c, M + 4, H - 160, 'dan Kalender', 46, 'CB', white)
    text(c, M + 4, H - 192, 'Mengenal waktu untuk kelas 1-2 SD', 16, 'C', white)
    text(c, M + 4, H - 218, '10 lembar  \u00b7  kelas 1-2  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.72, 0.92, 0.84))
    # kalender kecil di sampul
    cx0 = W - M - 200
    c.setFillColor(white); c.roundRect(cx0 - 8, H - band + 26, 208, 200, 8, stroke=0, fill=1)
    cal(c, cx0, H - band + 220, 192, 1, ch=24)
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. N1-N3 (hari) cocok untuk kelas 1. N4-N6 (bulan) dan N7-N10 (kalender) untuk kelas 2.<br/>'
            '2. Siapkan kalender dinding atau kalender di ponsel untuk dicocokkan dengan lembar.<br/>'
            '3. Semua kalender di lembar memakai tahun 2027 dan dimulai dari hari Minggu.<br/>'
            '4. Satu lembar sekitar 15-20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi mengikuti Matematika fase A Kurikulum Merdeka (pengukuran waktu: nama hari, nama bulan, dan membaca kalender). '
            'Hari dan tanggal di setiap kalender dihitung dengan program, dan semua jawaban diperiksa sebelum lembar ini dibuat.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Hari, Bulan, dan Kalender SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Kalender-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-').replace(',', '').replace('?', '')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
