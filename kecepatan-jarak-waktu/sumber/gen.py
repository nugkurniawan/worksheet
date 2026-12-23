# -*- coding: utf-8 -*-
# deswara.id/worksheet: Kecepatan, Jarak, dan Waktu kelas 5-6 SD (X1-X10).
# Materi pengukuran kelas 5-6: satuan waktu dan lama perjalanan, satuan jarak, kecepatan, menghitung jarak dan waktu, jadwal perjalanan.
# Semua jawaban dihitung ulang oleh cek() (waktu dihitung dalam menit, bilangan dengan Fraction) sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok_umum import *

K.series = 'KECEPATAN, JARAK, DAN WAKTU'
K.themes = {
 'WAKTU':       dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'JARAK':       dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'KECEPATAN':   dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'PROYEK':      dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'SOAL CERITA': dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['WAKTU']
KMJ = 'km/jam'

# ================================================================ waktu dan bilangan
def mnt(s):
    """'07.15' -> menit sejak 00.00"""
    h, m = s.split('.'); return int(h) * 60 + int(m)

def pukul(m):
    return f'{m // 60:02d}.{m % 60:02d}'

def dur(m):
    """lama dalam menit (boleh Fraction) -> '2 jam 30 menit'"""
    m = Fr(m); assert m.denominator == 1; m = int(m)
    j, r = divmod(m, 60)
    if j and r: return f'{j} jam {r} menit'
    if j: return f'{j} jam'
    return f'{r} menit'

def num(x):
    return angka(Fr(x)) if Fr(x).denominator == 1 else angka(float(Fr(x)))

# ================================================================ gambar
def car(c, cx, cy, s, col):
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1)
    c.setFillColor(col); c.roundRect(cx - s, cy - s * 0.15, 2 * s, s * 0.55, s * 0.12, stroke=1, fill=1)
    p = c.beginPath(); p.moveTo(cx - s * 0.55, cy + s * 0.4); p.lineTo(cx - s * 0.3, cy + s * 0.78); p.lineTo(cx + s * 0.35, cy + s * 0.78)
    p.lineTo(cx + s * 0.65, cy + s * 0.4); p.close(); c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(LBLUE)
    c.rect(cx - s * 0.38, cy + s * 0.45, s * 0.33, s * 0.26, stroke=1, fill=1); c.rect(cx + s * 0.03, cy + s * 0.45, s * 0.36, s * 0.26, stroke=1, fill=1)
    c.setFillColor(DGRAY)
    for dx in (-0.55, 0.55): c.circle(cx + dx * s, cy - s * 0.15, s * 0.27, stroke=1, fill=1)
    c.setFillColor(GRAY)
    for dx in (-0.55, 0.55): c.circle(cx + dx * s, cy - s * 0.15, s * 0.11, stroke=0, fill=1)
    c.setFillColor(YELLOW); c.circle(cx + s * 0.93, cy + s * 0.15, s * 0.07, stroke=0, fill=1)
    c.restoreState()

def place(c, x, y, lab, col):
    c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(1.1); c.circle(x, y, 8, stroke=1, fill=1)
    w = pdfmetrics.stringWidth(lab, 'CB', 12) + 14
    c.setFillColor(white); c.setStrokeColor(K.T['mid']); c.roundRect(x - w / 2, y + 12, w, 20, 6, stroke=1, fill=1)
    text(c, x, y + 18, lab, 12, 'CB', INK, 'c')

def road(c, a, b, lab, off=(0, 0)):
    c.saveState(); c.setStrokeColor(Color(0.55, 0.57, 0.62)); c.setLineWidth(7); c.setLineCap(1); c.line(*a, *b)
    c.setStrokeColor(white); c.setLineWidth(1.2); c.setDash(5, 5); c.line(*a, *b); c.restoreState()
    mx, my = (a[0] + b[0]) / 2 + off[0], (a[1] + b[1]) / 2 + off[1]
    w = pdfmetrics.stringWidth(lab, 'CB', 12) + 12
    c.setFillColor(K.T['main']); c.roundRect(mx - w / 2, my - 9, w, 18, 8, stroke=0, fill=1)
    text(c, mx, my - 4, lab, 12, 'CB', white, 'c')

def peta(c, x, y, w, h):
    R = (x + 70, y + h / 2); S = (x + w / 2, y + h - 40); P = (x + w - 70, y + h / 2); Mq = (x + w / 2, y + 30)
    road(c, R, S, '1,2 km', (-26, 10)); road(c, S, P, '800 m', (26, 10)); road(c, R, Mq, '900 m', (-26, -8)); road(c, Mq, P, '1,4 km', (26, -8))
    place(c, *R, 'Rumah', ORANGE); place(c, *S, 'Sekolah', BLUE); place(c, *P, 'Pasar', GREEN); place(c, *Mq, 'Masjid', PURPLE)

def segitiga(c, x, y, w, h):
    cx = x + 110; s = 150; base = y + 18; top = base + s * 0.85
    c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['main']); c.setLineWidth(2)
    p = c.beginPath(); p.moveTo(cx - s / 2 - 10, base); p.lineTo(cx + s / 2 + 10, base); p.lineTo(cx, top); p.close(); c.drawPath(p, stroke=1, fill=1)
    my = base + s * 0.36
    c.line(cx - s * 0.32, my, cx + s * 0.32, my); c.line(cx, base, cx, my)
    text(c, cx, my + 18, 'J', 26, 'CB', K.T['main'], 'c')
    text(c, cx - s * 0.2, base + 14, 'K', 22, 'CB', K.T['main'], 'c'); text(c, cx + s * 0.2, base + 14, 'W', 22, 'CB', K.T['main'], 'c')
    text(c, cx, base + 16, TIMES, 15, 'CB', INK, 'c')
    lines = ['<b>J</b> = jarak, <b>K</b> = kecepatan, <b>W</b> = waktu', '<b>K = J : W</b> (jarak dibagi waktu)', '<b>J = K \u00d7 W</b> (kecepatan dikali waktu)',
             '<b>W = J : K</b> (jarak dibagi kecepatan)', 'Tutup huruf yang dicari dengan jari. Huruf yang tersisa menunjukkan cara menghitungnya.']
    yy = y + h - 12
    for ln in lines: yy = para(c, ln, x + 240, yy, w - 252, sty(12, 15.5)) - 5

def lintasan(c, x, y, w, h):
    A = (x + 60, y + h / 2 - 8); B = (x + w - 60, y + h / 2 - 8)
    road(c, A, B, '360 km', (0, 26))
    place(c, *A, 'Kota A', ORANGE); place(c, *B, 'Kota B', GREEN)
    car(c, A[0] + (B[0] - A[0]) * 0.75, A[1] + 22, 16, RED)
    c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setDash(3, 3)
    xm = A[0] + (B[0] - A[0]) * 0.75; c.line(A[0], A[1] - 18, xm, A[1] - 18); c.restoreState()
    text(c, (A[0] + xm) / 2, A[1] - 34, 'setelah 3 jam', 11.5, 'CB', K.T['main'], 'c')

# ================================================================ data
X1_A = [('2 jam =', ['[]', 'menit'], '120 menit'), ('1 jam 15 menit =', ['[]', 'menit'], '75 menit'), ('3 menit =', ['[]', 'detik'], '180 detik'),
        ('150 menit =', ['[]', 'jam', '[]', 'menit'], '2 jam 30 menit'), ('30 menit =', ['[]', 'jam'], '1/2 jam atau 0,5 jam'), ('90 detik =', ['[]', 'menit', '[]', 'detik'], '1 menit 30 detik')]
X1_DUR = [('07.15', '09.45'), ('13.40', '15.10'), ('06.50', '08.05'), ('10.25', '12.00')]
X1_TIBA = [('08.20', 110), ('14.45', 150), ('06.30', 45)]
X2_A = [('3 km =', ['[]', 'm'], '3.000 m'), ('2,5 km =', ['[]', 'm'], '2.500 m'), ('4.200 m =', ['[]', 'km'], '4,2 km'),
        ('750 m =', ['[]', 'km'], '0,75 km'), ('1 km 300 m =', ['[]', 'm'], '1.300 m'), ('6.050 m =', ['[]', 'km', '[]', 'm'], '6 km 50 m')]
X2_JALAN = {('Rumah', 'Sekolah'): 1200, ('Sekolah', 'Pasar'): 800, ('Rumah', 'Masjid'): 900, ('Masjid', 'Pasar'): 1400}
X3_TAB = [('Sepeda', 30, 2), ('Motor', 120, 3), ('Mobil', 240, 4), ('Kereta', 450, 5)]
X3_LARI = [('Ali', 100, 20), ('Beni', 150, 25), ('Cita', 120, 30)]
X4_TAB = [(180, 'km', 180, 'km/jam'), (75, 'km', 300, 'km/jam'), (2400, 'm', 8, 'm/menit'), (100, 'm', 20, 'm/detik'), (12, 'km', 30, 'km/jam'), (135, 'km', 90, 'km/jam')]
# (jarak, satuan jarak, waktu dalam satuan dasar, satuan kecepatan): waktu km/jam disimpan dalam menit, m/menit dalam menit, m/detik dalam detik
X5_TAB = [(60, KMJ, 120), (45, KMJ, 240), (80, KMJ, 150), (15, KMJ, 30), (5, 'm/detik', 60), (70, KMJ, 90)]   # waktu dalam menit, m/detik dalam detik
X6_TAB = [(120, 'km', 40, KMJ), (150, 'km', 60, KMJ), (9, 'km', 18, KMJ), (600, 'm', 120, 'm/menit'), (400, 'km', 80, KMJ), (30, 'km', 20, KMJ)]
X6_TIBA = [('07.00', 180, 60), ('13.30', 100, 40), ('09.15', 45, 30)]
X7_SPD = {'Sepeda': 15, 'Motor': 40}
X7_INV = [20, 30, 40, 60]
X8_JADWAL = [('Mawar', 0, None, '06.00'), ('Melati', 50, '06.40', '06.45'), ('Kenanga', 110, '07.35', '07.40'), ('Anggrek', 190, '08.40', None)]

def wtxt(v, unit):
    """waktu tersimpan -> tulisan"""
    if unit in ('m/detik',): return f'{v} detik' if v < 60 else dur(v // 60) if v % 60 == 0 else f'{v} detik'
    if unit == 'm/menit': return f'{v} menit'
    return dur(v)

def speed(j, unit_j, t, unit_k):
    if unit_k == KMJ: return Fr(j) / Fr(t, 60)
    return Fr(j) / t

# ================================================================ blok
def blk_kartu_fn(c, y, b, ybot):
    if b.get('judul'): y = blk_head(c, y, b['judul'], b.get('sub', ''))
    h = b['tinggi']
    card(c, M, y - h, W - 2 * M, h, fill=b.get('fill', white), stroke=K.T['mid'])
    b['fn'](c, M, y - h, W - 2 * M, h)
    return y - h - 10

EXTRA.update(gambar=blk_kartu_fn)

def deret_items(rows):
    return [[a] + t for a, t, _ in rows]

SHEETS = [
 dict(code='X1', kind='WAKTU', level='Kelas 5', title='Satuan Waktu dan Lama Perjalanan', sub='Jam, menit, dan detik',
      ayo='1 jam = 60 menit dan 1 menit = 60 detik. Lama perjalanan dihitung dari waktu berangkat sampai waktu tiba.',
      blok=[dict(t='deret', judul='Bagian A', sub='ubah satuannya', kolom=2, tinggi_baris=36, bw=46, size=14, items=deret_items(X1_A), kunci=numbered([a for *_, a in X1_A])),
            dict(t='tab', judul='Bagian B', sub='hitung lama perjalanan', kolom=['Berangkat', 'Tiba', 'Lama perjalanan'], lebar=[130, 130, 200], rh=30,
                 rows=[[a, b, None] for a, b in X1_DUR], kunci=numbered([dur(mnt(b) - mnt(a)) for a, b in X1_DUR])),
            dict(t='tab', judul='Bagian C', sub='pukul berapa tiba?', kolom=['Berangkat', 'Lama perjalanan', 'Tiba'], lebar=[130, 200, 130], rh=30,
                 rows=[[a, dur(m), None] for a, m in X1_TIBA], kunci=numbered([pukul(mnt(a) + m) for a, m in X1_TIBA]))],
      tips='Untuk lama perjalanan, hitung dengan loncatan: dari 07.15 ke 09.15 adalah 2 jam, lalu ke 09.45 tambah 30 menit. Jika menitnya lebih dari 60, ubah menjadi jam: 13.40 + 1 jam 30 menit = 14.70 = 15.10. Jawaban 30 menit = 1/2 jam atau 0,5 jam sama-sama benar.',
      amati='Anak mengubah jam, menit, dan detik, serta menghitung lama dan waktu tiba.'),
 dict(code='X2', kind='JARAK', level='Kelas 5', title='Jarak dan Kilometer', sub='Kilometer dan meter',
      ayo='Jarak yang jauh diukur dengan kilometer (km). 1 km = 1.000 m. Jadi 0,5 km = 500 m dan 2.500 m = 2,5 km.',
      blok=[dict(t='deret', judul='Bagian A', sub='ubah satuannya', kolom=2, tinggi_baris=36, bw=60, size=14, items=deret_items(X2_A), kunci=numbered([a for *_, a in X2_A])),
            dict(t='gambar', judul='Bagian B', sub='peta jalan di kampung Dodi', tinggi=200, fn=peta),
            dict(t='isian', judul='', rows=[('Jarak dari rumah ke pasar lewat sekolah:', 'km', '2'), ('Jarak dari rumah ke pasar lewat masjid:', 'km', '2,3'),
                                            ('Jalan yang lebih pendek adalah jalan lewat', '', 'sekolah'), ('Selisih kedua jalan:', 'm', '300'),
                                            ('Dodi pergi ke sekolah lalu pulang lagi ke rumah. Jaraknya:', 'km', '2,4')], panjang=80)],
      tips='Sebelum menjumlahkan, samakan satuannya dulu. Jalan lewat sekolah: 1,2 km + 800 m = 1.200 m + 800 m = 2.000 m = 2 km. Jalan lewat masjid: 900 m + 1.400 m = 2.300 m = 2,3 km. Selisihnya 300 m.',
      amati='Anak mengubah km dan m, menyamakan satuan sebelum menjumlah, dan membandingkan dua rute.'),
 dict(code='X3', kind='KECEPATAN', level='Kelas 5', title='Mengenal Kecepatan', sub='Jarak yang ditempuh dalam satu satuan waktu',
      ayo='Kecepatan adalah jarak yang ditempuh dalam satu satuan waktu. 60 km/jam artinya dalam 1 jam menempuh 60 km.',
      blok=[dict(t='tab', judul='Bagian A', sub='berapa km ditempuh dalam 1 jam?', kolom=['Kendaraan', 'Jarak', 'Waktu', 'Kecepatan'], lebar=[120, 110, 110, 150], rh=30,
                 rows=[[n, f'{j} km', f'{t} jam', None] for n, j, t in X3_TAB], kunci=numbered([f'{num(Fr(j, t))} km/jam' for _, j, t in X3_TAB])),
            dict(t='isian', judul='Bagian B', rows=[('Kendaraan yang paling cepat:', '', 'kereta'), ('Selisih kecepatan mobil dan motor:', KMJ, '20')], panjang=90),
            dict(t='pg', judul='Bagian C', tanya='Ali berlari 100 m dalam 20 detik, Beni 150 m dalam 25 detik, dan Cita 120 m dalam 30 detik. Siapa yang paling cepat?',
                 opsi=['Ali', 'Beni', 'Cita'], ans=1),
            dict(t='bs', judul='Bagian D', rows=[('Mobil 60 km/jam lebih cepat daripada motor 45 km/jam.', True), ('Kecepatan 50 km/jam artinya menempuh 50 km dalam 1 menit.', False),
                                                ('Sepeda 15 km/jam menempuh 30 km dalam 2 jam.', True)])],
      tips='Untuk membandingkan kecepatan, hitung jarak dalam satu satuan waktu yang sama. Ali 100 : 20 = 5 meter tiap detik, Beni 150 : 25 = 6 meter tiap detik, Cita 120 : 30 = 4 meter tiap detik. Beni paling cepat walaupun Ali paling cepat waktunya.',
      amati='Anak memaknai satuan km/jam dan m/detik, dan membandingkan kecepatan dengan menghitung.'),
 dict(code='X4', kind='KECEPATAN', level='Kelas 6', title='Menghitung Kecepatan', sub='K = J : W',
      ayo='Kecepatan = jarak : waktu. Jika waktunya dalam menit tetapi kecepatan diminta dalam km/jam, ubah waktunya menjadi jam dulu.',
      blok=[dict(t='gambar', tinggi=150, fill=Color(0.96, 0.99, 0.97), fn=segitiga),
            dict(t='tab', judul='Bagian A', sub='hitung kecepatannya', kolom=['No', 'Jarak', 'Waktu', 'Kecepatan'], lebar=[40, 120, 150, 180], rh=30,
                 rows=[[str(i + 1), f'{angka(j)} {u}', wtxt(t, k), None] for i, (j, u, t, k) in enumerate(X4_TAB)],
                 kunci=numbered([f'{num(speed(j, u, t, k))} {k}' for j, u, t, k in X4_TAB])),
            dict(t='isian', judul='Bagian B', rows=[('Bus menempuh 240 km dalam 4 jam. Kecepatan rata-rata bus:', KMJ, '60'),
                                                    ('Siput merayap 36 cm dalam 6 menit. Kecepatannya:', 'cm/menit', '6')], panjang=60)],
      tips='Waktu pada nomor 5 dan 6 tidak dalam jam penuh. Nomor 5: 30 menit = 1/2 jam, jadi 12 km : 1/2 jam = 24 km/jam (dalam 1 jam menempuh 2 kali lipat). Nomor 6: 1 jam 30 menit = 1,5 jam, jadi 135 : 1,5 = 90 km/jam.',
      amati='Anak memakai rumus K = J : W dan mengubah menit menjadi jam bila perlu.'),
 dict(code='X5', kind='KECEPATAN', level='Kelas 6', title='Menghitung Jarak', sub='J = K \u00d7 W',
      ayo='Jarak = kecepatan \u00d7 waktu. Kendaraan 60 km/jam yang berjalan 2 jam menempuh 60 \u00d7 2 = 120 km.',
      blok=[dict(t='tab', judul='Bagian A', sub='hitung jaraknya', kolom=['No', 'Kecepatan', 'Waktu', 'Jarak'], lebar=[40, 150, 150, 150], rh=30,
                 rows=[[str(i + 1), f'{v} {k}', (f'{t} detik' if k == 'm/detik' else dur(t)), None] for i, (v, k, t) in enumerate(X5_TAB)],
                 kunci=numbered([(f'{num(Fr(v) * t)} m' if k == 'm/detik' else f'{num(Fr(v) * Fr(t, 60))} km') for v, k, t in X5_TAB])),
            dict(t='gambar', judul='Bagian B', sub='mobil berangkat dari Kota A ke Kota B dengan kecepatan 90 km/jam', tinggi=104, fn=lintasan),
            dict(t='isian', judul='', rows=[('Setelah 3 jam, mobil sudah menempuh', 'km', '270'), ('Sisa jarak ke Kota B:', 'km', '90'),
                                            ('Lama perjalanan seluruhnya dari Kota A ke Kota B:', 'jam', '4')], panjang=70),
            dict(t='bs', judul='Bagian C', rows=[('Motor 40 km/jam selama 1,5 jam menempuh 60 km.', True), ('Pejalan kaki 4 km/jam selama 30 menit menempuh 4 km.', False)])],
      tips='Jika waktunya 30 menit atau 1 jam 30 menit, ubah dulu menjadi jam: 30 menit = 1/2 jam, jadi 15 km/jam \u00d7 1/2 jam = 7,5 km. Untuk nomor 5, 1 menit = 60 detik, jadi 5 \u00d7 60 = 300 m.',
      amati='Anak memakai rumus J = K \u00d7 W dengan satuan waktu yang sesuai.'),
 dict(code='X6', kind='KECEPATAN', level='Kelas 6', title='Menghitung Waktu', sub='W = J : K',
      ayo='Waktu = jarak : kecepatan. Mobil 60 km/jam yang menempuh 180 km membutuhkan 180 : 60 = 3 jam. Jika hasilnya pecahan, ubah ke jam dan menit.',
      blok=[dict(t='tab', judul='Bagian A', sub='hitung lama perjalanan', kolom=['No', 'Jarak', 'Kecepatan', 'Waktu'], lebar=[40, 130, 150, 170], rh=30,
                 rows=[[str(i + 1), f'{j} {u}', f'{v} {k}', None] for i, (j, u, v, k) in enumerate(X6_TAB)],
                 kunci=numbered([(f'{j // v} menit' if k == 'm/menit' else dur(Fr(j, v) * 60)) for j, u, v, k in X6_TAB])),
            dict(t='tab', judul='Bagian B', sub='pukul berapa tiba?', kolom=['Berangkat', 'Jarak', 'Kecepatan', 'Tiba'], lebar=[110, 110, 130, 130], rh=30,
                 rows=[[a, f'{j} km', f'{v} km/jam', None] for a, j, v in X6_TIBA], kunci=numbered([pukul(mnt(a) + int(Fr(j, v) * 60)) for a, j, v in X6_TIBA])),
            dict(t='pg', judul='Bagian C', tanya='Rina bersepeda 6 km dengan kecepatan 12 km/jam. Berapa lama Rina bersepeda?', opsi=['2 jam', '30 menit', '20 menit'], ans=1)],
      tips='150 : 60 = 2,5 jam. Ingatkan bahwa 2,5 jam bukan 2 jam 5 menit, melainkan 2 jam 30 menit, karena 0,5 jam = 30 menit. Pada Bagian B, hitung lama perjalanan dulu, lalu tambahkan ke waktu berangkat.',
      amati='Anak memakai rumus W = J : K, mengubah hasil pecahan menjadi jam dan menit, dan menentukan waktu tiba.'),
 dict(code='X7', kind='KECEPATAN', level='Kelas 5-6', title='Pola Jarak dan Waktu', sub='Kecepatan tetap, jarak bertambah sama',
      ayo='Jika kecepatannya tetap, jarak bertambah sama banyak setiap jam. Lengkapi tabelnya dengan melihat polanya.',
      blok=[dict(t='tab', judul='Bagian A', sub='lengkapi tabel jarak (km)', kolom=['Waktu', '1 jam', '2 jam', '3 jam', '4 jam', '5 jam'], lebar=[110, 80, 80, 80, 80, 80], rh=34,
                 rows=[['Sepeda', '15', '30', None, None, None], ['Motor', '40', None, '120', None, None]],
                 kunci='sepeda 45, 60, 75; motor 80, 160, 200'),
            dict(t='isian', judul='Bagian B', rows=[('Setelah 3 jam, selisih jarak motor dan sepeda:', 'km', '75'), ('Sepeda menempuh 60 km setelah', 'jam', '4'),
                                                    ('Motor menempuh 100 km setelah', 'jam', '2,5 atau 2 jam 30 menit')], panjang=70),
            dict(t='tab', judul='Bagian C', sub='jarak tetap 120 km, kecepatan berbeda', kolom=['Kecepatan', '20 km/jam', '30 km/jam', '40 km/jam', '60 km/jam'], lebar=[110, 100, 100, 100, 100], rh=34,
                 rows=[['Waktu', None, None, None, None]], kunci=', '.join(f'{v} km/jam {num(Fr(120, v))} jam' for v in X7_INV)),
            dict(t='pg', judul='Bagian D', tanya='Pada jarak yang sama, jika kecepatan dijadikan 2 kali lipat, waktunya menjadi ...', opsi=['2 kali lipat', 'tetap', 'setengahnya'], ans=2)],
      tips='Pada Bagian A, setiap jam sepeda bertambah 15 km dan motor bertambah 40 km. Bagian C menunjukkan pola kebalikan: makin cepat, makin sebentar. Dari 20 km/jam ke 40 km/jam kecepatannya 2 kali, waktunya menjadi setengah (6 jam menjadi 3 jam).',
      amati='Anak melengkapi pola jarak-waktu dan menjelaskan hubungan kecepatan dengan lama perjalanan.'),
 dict(code='X8', kind='WAKTU', level='Kelas 6', title='Jadwal Perjalanan Kereta', sub='Membaca jadwal, menghitung lama dan kecepatan',
      ayo='Jadwal kereta di bawah menunjukkan jarak setiap stasiun dari Stasiun Mawar, waktu tiba, dan waktu berangkat. Baca baris dan kolomnya dengan teliti.',
      blok=[dict(t='tab', judul='Jadwal Kereta Lintas Bunga', kolom=['Stasiun', 'Jarak dari Mawar', 'Tiba', 'Berangkat'], lebar=[120, 150, 100, 100], rh=28,
                 rows=[[n, f'{d} km', a or '-', b or '-'] for n, d, a, b in X8_JADWAL]),
            dict(t='isian', judul='Bagian A', rows=[('Lama perjalanan dari Stasiun Mawar sampai Stasiun Anggrek:', '', '2 jam 40 menit'), ('Kereta berhenti di Stasiun Melati selama', 'menit', '5'),
                                                    ('Lama perjalanan dari Stasiun Melati ke Stasiun Kenanga:', 'menit', '50'), ('Jarak Stasiun Kenanga ke Stasiun Anggrek:', 'km', '80'),
                                                    ('Kecepatan kereta dari Stasiun Kenanga ke Stasiun Anggrek:', KMJ, '80')], panjang=100),
            dict(t='pg', judul='Bagian B', tanya='Kereta menempuh 50 km dari Stasiun Mawar ke Stasiun Melati dalam 40 menit. Berapa kecepatannya?',
                 opsi=['50 km/jam', '75 km/jam', '80 km/jam'], ans=1),
            dict(t='bs', judul='Bagian C', rows=[('Kereta berangkat dari Stasiun Kenanga pukul 07.35.', False), ('Jarak Stasiun Melati ke Stasiun Kenanga 60 km.', True)])],
      tips='Bedakan kolom Tiba dan Berangkat. Kecepatan untuk waktu kurang dari 1 jam bisa dicari lewat 20 menit: 40 menit menempuh 50 km, jadi 20 menit menempuh 25 km, dan 60 menit menempuh 75 km. Nama kereta dan stasiun di lembar ini rekaan.',
      amati='Anak membaca jadwal, menghitung lama perjalanan dan lama berhenti, serta kecepatan antarstasiun.'),
 dict(code='X9', kind='PROYEK', level='Kelas 5-6', title='Kecepatan Langkahku', sub='Mengukur kecepatan sendiri',
      ayo='Ukur lintasan lurus sepanjang 10 meter di halaman. Minta orang dewasa mencatat waktumu dengan stopwatch di HP, lalu hitung kecepatanmu.',
      blok=[dict(t='tab', judul='Langkah 1', sub='catat waktu (bulatkan ke detik terdekat), lalu hitung kecepatan = jarak : waktu', kolom=['Cara bergerak', 'Jarak', 'Waktu (detik)', 'Kecepatan (m/detik)'],
                 lebar=[150, 80, 120, 160], rh=36, rows=[['Berjalan biasa', '10 m', '', ''], ['Berjalan cepat', '10 m', '', ''], ['Berlari', '10 m', '', ''], ['Berjalan mundur', '10 m', '', '']]),
            dict(t='garis', judul='Langkah 2', sub='kesimpulan', label=['Cara bergerak yang paling cepat:', 'Waktu yang kubutuhkan untuk berjalan biasa sejauh 100 m:', 'Yang kupelajari:'])],
      tips='Pilih tempat yang datar dan aman, jauh dari jalan raya. Jika hasil bagi tidak bulat, boleh dibulatkan ke satu angka di belakang koma, misalnya 10 : 6 = 1,7 m/detik. Untuk 100 m, kalikan waktu 10 m dengan 10.',
      amati='Anak mengukur jarak dan waktu sendiri, menghitung kecepatan, dan menarik kesimpulan dari datanya.'),
 dict(code='X10', kind='SOAL CERITA', level='Kelas 6', title='Soal Cerita Kecepatan', sub='Sepeda, mobil, bus, dan lari',
      ayo='Tulis dulu apa yang diketahui (jarak, kecepatan, atau waktu) dan apa yang ditanyakan. Samakan satuannya sebelum menghitung.',
      blok=[dict(t='soal', rows=[])],
      tips='Soal 2 butuh dua langkah: hitung lama perjalanan (150 : 60 = 2,5 jam = 2 jam 30 menit), lalu tambahkan ke 08.15. Pada soal 4, kedua anak menjauh dari tempat yang sama, jadi jarak mereka dijumlahkan: (4 + 5) \u00d7 2 = 18 km.',
      amati='Anak memilih rumus yang tepat, menyamakan satuan, dan menyelesaikan soal dua langkah.'),
]

X10_SOAL = [('Andi bersepeda ke sekolah sejauh 3 km dengan kecepatan 12 km/jam. Berapa menit Andi di jalan?', str(int(Fr(3, 12) * 60)), 'menit'),
            ('Mobil berangkat pukul 08.15 dari Kota A ke Kota B yang berjarak 150 km dengan kecepatan 60 km/jam. Pukul berapa mobil tiba?', pukul(mnt('08.15') + int(Fr(150, 60) * 60)), ''),
            ('Bus menempuh 210 km dalam 3 jam 30 menit. Berapa kecepatan rata-rata bus?', num(Fr(210) / Fr(7, 2)), KMJ),
            ('Dua anak berjalan dari tempat yang sama ke arah berlawanan dengan kecepatan 4 km/jam dan 5 km/jam. Berapa jarak mereka setelah 2 jam?', num((4 + 5) * 2), 'km'),
            ('Seekor siput merayap 12 cm setiap menit. Berapa cm yang ditempuh siput dalam 1 jam?', num(12 * 60), 'cm'),
            ('Rani berlari 100 m dalam 20 detik. Dewi berlari 60 m dalam 15 detik. Siapa yang lebih cepat?', 'Rani' if Fr(100, 20) > Fr(60, 15) else 'Dewi', '')]
SHEETS[-1]['blok'][0]['rows'] = X10_SOAL
for s in SHEETS: s['fn'] = sheet_fn

# ================================================================ pemeriksaan
def cek():
    assert [2 * 60, 75, 3 * 60, 150, 30, 90] == [120, 60 + 15, 180, 2 * 60 + 30, Fr(1, 2) * 60, 60 + 30]
    assert [dur(mnt(b) - mnt(a)) for a, b in X1_DUR] == ['2 jam 30 menit', '1 jam 30 menit', '1 jam 15 menit', '1 jam 35 menit']
    assert [pukul(mnt(a) + m) for a, m in X1_TIBA] == ['10.10', '17.15', '07.15']
    assert [3000, 2500, Fr(42, 10), Fr(75, 100), 1300] == [3 * 1000, Fr(25, 10) * 1000, Fr(4200, 1000), Fr(750, 1000), 1000 + 300] and divmod(6050, 1000) == (6, 50)
    J = X2_JALAN
    lewat_s = J[('Rumah', 'Sekolah')] + J[('Sekolah', 'Pasar')]; lewat_m = J[('Rumah', 'Masjid')] + J[('Masjid', 'Pasar')]
    assert (lewat_s, lewat_m) == (2000, 2300) and lewat_m - lewat_s == 300 and 2 * J[('Rumah', 'Sekolah')] == 2400
    isi2 = SHEETS[1]['blok'][2]['rows']
    assert [a for *_, a in isi2] == [num(Fr(lewat_s, 1000)), num(Fr(lewat_m, 1000)), 'sekolah', str(lewat_m - lewat_s), num(Fr(2 * J[('Rumah', 'Sekolah')], 1000))]
    k3 = {n: Fr(j, t) for n, j, t in X3_TAB}
    assert k3 == {'Sepeda': 15, 'Motor': 40, 'Mobil': 60, 'Kereta': 90} and max(k3, key=k3.get) == 'Kereta' and k3['Mobil'] - k3['Motor'] == 20
    lari = {n: Fr(j, t) for n, j, t in X3_LARI}
    assert max(lari, key=lari.get) == 'Beni' and min(X3_LARI, key=lambda r: r[2])[0] == 'Ali' and 15 * 2 == 30 and 60 > 45
    assert [speed(j, u, t, k) for j, u, t, k in X4_TAB] == [60, 15, 300, 5, 24, 90] and 240 // 4 == 60 and 36 // 6 == 6
    assert [wtxt(t, k) for j, u, t, k in X4_TAB] == ['3 jam', '5 jam', '8 menit', '20 detik', '30 menit', '1 jam 30 menit']
    assert [Fr(v) * t if k == 'm/detik' else Fr(v) * Fr(t, 60) for v, k, t in X5_TAB] == [120, 180, 200, Fr(15, 2), 300, 105]
    assert 90 * 3 == 270 and 360 - 270 == 90 and 360 // 90 == 4 and 40 * Fr(3, 2) == 60 and 4 * Fr(1, 2) != 4
    assert [Fr(j, v) * 60 for j, u, v, k in X6_TAB if k == KMJ] == [180, 150, 30, 300, 90] and Fr(600, 120) == 5
    assert [pukul(mnt(a) + int(Fr(j, v) * 60)) for a, j, v in X6_TIBA] == ['10.00', '16.00', '10.45'] and Fr(6, 12) * 60 == 30
    sp = [X7_SPD['Sepeda'] * t for t in range(1, 6)]; mo = [X7_SPD['Motor'] * t for t in range(1, 6)]
    assert sp == [15, 30, 45, 60, 75] and mo == [40, 80, 120, 160, 200] and mo[2] - sp[2] == 75 and Fr(60, 15) == 4 and Fr(100, 40) == Fr(5, 2)
    assert [Fr(120, v) for v in X7_INV] == [6, 4, 3, 2]
    jd = {n: (d, a, b) for n, d, a, b in X8_JADWAL}
    assert dur(mnt(jd['Anggrek'][1]) - mnt(jd['Mawar'][2])) == '2 jam 40 menit' and mnt(jd['Melati'][2]) - mnt(jd['Melati'][1]) == 5
    assert mnt(jd['Kenanga'][1]) - mnt(jd['Melati'][2]) == 50 and jd['Anggrek'][0] - jd['Kenanga'][0] == 80
    assert Fr(jd['Anggrek'][0] - jd['Kenanga'][0]) / Fr(mnt(jd['Anggrek'][1]) - mnt(jd['Kenanga'][2]), 60) == 80
    assert Fr(jd['Melati'][0]) / Fr(mnt(jd['Melati'][1]) - mnt(jd['Mawar'][2]), 60) == 75
    assert jd['Kenanga'][2] != '07.35' and jd['Kenanga'][0] - jd['Melati'][0] == 60
    assert [a for _, a, _ in X10_SOAL] == ['15', '10.45', '60', '18', '720', 'Rani']
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    return True

def build_cover(c):
    K.T = K.themes['KECEPATAN']
    band = 320
    c.setFillColor(Color(0.12, 0.25, 0.45)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Kecepatan,', 40, 'CB', white)
    text(c, M + 4, H - 156, 'Jarak, dan Waktu', 38, 'CB', white)
    text(c, M + 4, H - 190, 'km/jam, jadwal, dan soal perjalanan', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  kelas 5-6  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.74, 0.86, 1.0))
    bx, by = W - M - 200, H - band + 24
    c.setFillColor(white); c.roundRect(bx, by, 200, 230, 10, stroke=0, fill=1)
    c.setFillColor(Color(0.55, 0.57, 0.62)); c.rect(bx + 10, by + 50, 180, 34, stroke=0, fill=1)
    c.saveState(); c.setStrokeColor(white); c.setLineWidth(2); c.setDash(10, 8); c.line(bx + 10, by + 67, bx + 190, by + 67); c.restoreState()
    car(c, bx + 80, by + 92, 30, RED)
    c.setFillColor(white); c.setStrokeColor(RED); c.setLineWidth(7); c.circle(bx + 150, by + 170, 34, stroke=1, fill=1)
    text(c, bx + 150, by + 170, '60', 24, 'CB', INK, 'c'); text(c, bx + 150, by + 154, 'km/jam', 10, 'CB', INK, 'c')
    text(c, bx + 100, by + 22, 'J = K \u00d7 W', 15, 'CB', INK, 'c')
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. X1-X3 untuk kelas 5: satuan waktu, lama perjalanan, kilometer dan meter, serta arti kecepatan.<br/>'
            '2. X4-X8 untuk kelas 6: menghitung kecepatan, jarak, dan waktu, pola jarak-waktu, dan jadwal kereta.<br/>'
            '3. X9 adalah proyek mengukur kecepatan sendiri (siapkan meteran dan stopwatch). X10 berisi soal cerita.<br/>'
            '4. Satu lembar sekitar 20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi pengukuran untuk kelas 5-6: satuan waktu dan jarak, kecepatan, serta hubungan jarak, kecepatan, dan waktu dalam perjalanan sehari-hari. '
            'Nama tempat, kereta, dan stasiun di lembar ini rekaan. Semua jawaban diperiksa dengan program sebelum lembar ini dibuat.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    SHEETS[0]['_key'] = key_text_for(SHEETS, {'X9': 'Sesuai data anak. Periksa: kecepatan = 10 m dibagi waktu (detik); waktu 100 m = 10 kali waktu 10 m'})
    build_all(sys.argv[1], SHEETS, 'Kecepatan Jarak dan Waktu SD', 'Kecepatan-Jarak-dan-Waktu', build_cover)
