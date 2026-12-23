# -*- coding: utf-8 -*-
# Seri Hitung lalu Warnai (deswara.id/worksheet): mewarnai sejumlah benda, menghitung, dan menulis angka 1-10.
# Semua gambar digambar sendiri dengan path (ikon.py), angka dari garis tengah buatan sendiri (huruf.py).
# Pakai: python3 gen.py <folder keluaran>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from halaman import *
import huruf
from ikon import IKON

CFG['series'] = 'HITUNG LALU WARNAI'

def objs_grid(c, name, total, x0, y0, w, h):
    per = total if total <= 5 else (total + 1) // 2
    nrow = 1 if total <= 5 else 2
    s = min(w / per, h / nrow, 74)
    gx = (w - per * s) / max(per, 1)
    for k in range(total):
        r, col = k // per, k % per
        n_in = per if r < nrow - 1 else total - per * (nrow - 1)
        off = (w - n_in * s - (n_in - 1) * gx) / 2
        x = x0 + off + col * (s + gx); y = y0 + h / 2 + (nrow / 2 - r - 1) * s
        put(c, IKON[name], x, y, s, s, pad=s * 0.06)

def task_row(c, x0, y0, w, h, t):
    kind, name, n = t[0], t[1], t[2]
    lw = 104; rw = 84
    box(c, x0, y0, w, h, 10)
    c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(x0 + lw, y0 + 8, x0 + lw, y0 + h - 8)
    c.line(x0 + w - rw, y0 + 8, x0 + w - rw, y0 + h - 8)
    if kind == 'warnai':
        text(c, x0 + lw / 2, y0 + h - 24, 'Warnai', 16, 'CB', INK, 'c')
        u = min((h - 62) / 2, 30)
        ww = huruf.width(str(n)) * u
        huruf.draw(c, str(n), x0 + lw / 2 - ww / 2, y0 + 30, u, 'hollow')
        text(c, x0 + lw / 2, y0 + 12, name, 14, 'CB', INK, 'c')
        # tebalkan angka
        text(c, x0 + w - rw / 2, y0 + h - 22, 'Tebalkan', 11, 'C', MUTED, 'c')
        ut = min((h - 56) / 2.2, 30)
        s = str(n); ww = huruf.width(s) * ut; base = y0 + (h - 2 * ut) / 2 - 8
        huruf.guide(c, x0 + w - rw + 8, x0 + w - 8, base, ut, lower=False)
        huruf.draw(c, s, x0 + w - rw / 2 - ww / 2, base, ut, 'trace')
        objs_grid(c, name, t[3], x0 + lw + 10, y0 + 8, w - lw - rw - 20, h - 16)
    else:
        text(c, x0 + lw / 2, y0 + h - 24, 'Hitung', 16, 'CB', INK, 'c')
        put(c, IKON[name], x0 + lw / 2 - 26, y0 + h / 2 - 30, 52, 52)
        text(c, x0 + lw / 2, y0 + 12, 'Ada berapa ' + name + '?' if len(name) < 8 else 'Ada berapa?', 11.5, 'C', INK, 'c')
        text(c, x0 + w - rw / 2, y0 + h - 22, 'Tulis angkanya', 11, 'C', MUTED, 'c')
        bs = min(h - 50, 60)
        c.saveState(); c.setStrokeColor(OUTLINE); c.setLineWidth(1.8); c.setDash(5, 4)
        c.roundRect(x0 + w - rw / 2 - bs / 2, y0 + (h - 30) / 2 - bs / 2 + 4, bs, bs, 8, stroke=1, fill=0); c.restoreState()
        objs_grid(c, name, n, x0 + lw + 10, y0 + 8, w - lw - rw - 20, h - 16)

def sheet_rows(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    n = len(sh['rows']); pad, gap = 12, 10
    rh = (y1 - y0 - 2 * pad - gap * (n - 1)) / n
    for k, t in enumerate(sh['rows']):
        task_row(c, x0 + 12, y1 - pad - (k + 1) * rh - k * gap, x1 - x0 - 24, rh, t)

MIX = [('apel', 3), ('ikan', 7), ('balon', 1), ('bintang', 10), ('kupu-kupu', 5), ('telur', 8), ('bebek', 2), ('kerang', 6), ('bunga', 9), ('mobil', 4)]

def sheet_mix(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    cols, rows = 2, 5; gx, gy = 10, 8
    cw = (x1 - x0 - 24 - gx) / 2; ch = (y1 - y0 - 24 - gy * 4) / 5
    for k, (name, n) in enumerate(MIX):
        cx = x0 + 12 + (k % 2) * (cw + gx); cy = y1 - 12 - (k // 2 + 1) * ch - (k // 2) * gy
        box(c, cx, cy, cw, ch, 9)
        bs = min(ch - 18, 46)
        c.saveState(); c.setStrokeColor(OUTLINE); c.setLineWidth(1.6); c.setDash(4, 3)
        c.roundRect(cx + cw - bs - 10, cy + (ch - bs) / 2, bs, bs, 7, stroke=1, fill=0); c.restoreState()
        objs_grid(c, name, n, cx + 8, cy + 4, cw - bs - 30, ch - 8)

SHEETS = [
 dict(code='HT1', title='Kebun Buah', cover='Angka 1, 2, 3', rows=[('warnai', 'apel', 1, 3), ('warnai', 'jeruk', 2, 4), ('hitung', 'stroberi', 3)],
      tips='Bacakan perintah setiap baris. Untuk "Warnai 2", anak cukup mewarnai dua benda, sisanya dibiarkan putih. Hitung bersama sambil menyentuh setiap gambar.'),
 dict(code='HT2', title='Di Kolam', cover='Angka 2, 3, 4', rows=[('warnai', 'ikan', 3, 5), ('hitung', 'bebek', 2), ('warnai', 'daun', 4, 6)],
      tips='Ajak anak menunjuk satu per satu sambil berhitung keras. Setelah mewarnai, tanyakan: "Berapa yang tidak diwarnai?"'),
 dict(code='HT3', title='Di Langit', cover='Angka 3, 4, 5', rows=[('warnai', 'bintang', 5, 7), ('hitung', 'awan', 3), ('warnai', 'balon', 4, 6)],
      tips='Angka ditebalkan mulai dari titik hitam. Kalau anak belum bisa menulis, cukup tebalkan angkanya dan tunjuk jawaban dengan jari.'),
 dict(code='HT4', title='Di Taman', cover='Angka 4, 5, 6', rows=[('warnai', 'bunga', 6, 8), ('hitung', 'kupu-kupu', 4), ('hitung', 'lebah', 5)],
      tips='Untuk menghitung benda yang tersebar, ajak anak memberi centang kecil pada gambar yang sudah dihitung supaya tidak terhitung dua kali.'),
 dict(code='HT5', title='Pesta Ulang Tahun', cover='Angka 3, 5, 6', rows=[('warnai', 'lilin', 5, 8), ('hitung', 'balon', 6), ('warnai', 'hati', 3, 6)],
      tips='Tanyakan umur anak, lalu hitung lilin sebanyak umurnya. Anak boleh menggambar kue sendiri di balik kertas.'),
 dict(code='HT6', title='Di Kandang', cover='Angka 6 dan 7', rows=[('hitung', 'anak ayam', 6), ('warnai', 'telur', 7, 9), ('warnai', 'wortel', 6, 8)],
      tips='Angka 6 dan 7 sering tertukar saat ditulis. Tunjukkan bahwa 6 punya perut bulat di bawah, sedangkan 7 berupa garis lurus.'),
 dict(code='HT7', title='Di Laut', cover='Angka 6, 7, 8', rows=[('warnai', 'ikan', 8, 10), ('hitung', 'kerang', 7), ('warnai', 'bintang laut', 6, 8)],
      tips='Benda disusun dua baris. Ajak anak menghitung baris atas dulu, lalu lanjutkan ke baris bawah tanpa mulai dari satu lagi.'),
 dict(code='HT8', title='Mainanku', cover='Angka 7, 8, 9', rows=[('hitung', 'bola', 8), ('warnai', 'mobil', 9, 10), ('hitung', 'balok', 7)],
      tips='Hitung juga mainan sungguhan di rumah. Untuk "Warnai 9 dari 10", tanyakan berapa yang tersisa putih (satu).'),
 dict(code='HT9', title='Di Pasar', cover='Angka 8, 9, 10', rows=[('warnai', 'pisang', 9, 10), ('hitung', 'wortel', 10), ('warnai', 'jeruk', 8, 10)],
      tips='Angka 10 ditulis dengan dua angka: 1 dan 0. Ajak anak bermain jual beli dengan 10 benda kecil sebagai uang.'),
 dict(code='HT10', title='Hitung Semua', cover='Angka 1 sampai 10', kind='CAMPURAN',
      instr='Hitung gambar di setiap kotak, tulis angkanya, lalu warnai semua gambarnya.',
      tips='Lembar ini mengulang angka 1 sampai 10 dengan urutan acak. Jawaban ada di halaman Kunci. Kalau anak lelah, kerjakan lima kotak dulu.'),
]
for sh in SHEETS:
    sh.setdefault('kind', 'BERHITUNG')
    sh.setdefault('instr', 'Baca angkanya. Warnai sebanyak angka itu, atau hitung lalu tulis angkanya di kotak.')
    sh['sub'] = 'Mewarnai, menghitung, dan menulis angka \u00b7 usia 4-6 tahun'

def build_sheet(c, sh):
    (sheet_mix if sh['code'] == 'HT10' else sheet_rows)(c, sh)

def build_cover(c):
    cover(c, 'Hitung lalu Warnai', 'Mewarnai sambil berhitung dan menulis angka 1-10',
          '10 lembar  \u00b7  TK/PAUD usia 4-6 tahun  \u00b7  hitam putih, hemat tinta',
          [IKON['apel'], IKON['bintang'], IKON['ikan'], IKON['bunga'], IKON['balon']], SHEETS,
          '1. Cetak hitam putih di kertas A4. Satu lembar sekali duduk, sekitar 15 menit.<br/>'
          '2. Baris "Warnai": warnai sebanyak angka, lalu tebalkan angkanya. Baris "Hitung": hitung lalu tulis angkanya di kotak.<br/>'
          '3. Angka naik pelan dari 1 (HT1) sampai 10 (HT9). HT10 mengulang semuanya. Jawaban ada di halaman Kunci.',
          'Membilang, mengenal lambang bilangan 1-10, dan menghubungkan banyak benda dengan angkanya sejalan dengan Capaian Pembelajaran '
          'PAUD Kurikulum Merdeka (Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni). Semua gambar dibuat sendiri untuk deswara.id.')

def build_kunci(c):
    top = kunci_head(c, 'Kunci dan Panduan', 'Jawaban baris "Hitung" (HT1-HT9) dan HT10.')
    y = top - 14
    text(c, M, y, 'Baris "Hitung"', 14, 'CB'); y -= 24
    items = [(sh['code'], t[1], t[2]) for sh in SHEETS[:9] for t in sh['rows'] if t[0] == 'hitung']
    cw = (W - 2 * M) / 3
    for k, (code, name, n) in enumerate(items):
        x = M + (k % 3) * cw; yy = y - (k // 3) * 46
        box(c, x, yy - 30, cw - 10, 40, 8)
        put(c, IKON[name], x + 6, yy - 26, 32, 32)
        text(c, x + 46, yy - 15, code + '  ' + name, 12, 'C', INK)
        huruf.draw(c, str(n), x + cw - 20 - huruf.width(str(n)) * 12, yy - 23, 12, 'solid')
    y -= ((len(items) + 2) // 3) * 46 + 14
    text(c, M, y, 'HT10 Hitung Semua', 14, 'CB'); y -= 24
    for k, (name, n) in enumerate(MIX):
        x = M + (k % 5) * ((W - 2 * M) / 5); yy = y - (k // 5) * 50
        box(c, x, yy - 34, (W - 2 * M) / 5 - 8, 44, 8)
        put(c, IKON[name], x + 6, yy - 30, 34, 34)
        huruf.draw(c, str(n), x + 52, yy - 26, 14, 'solid')
    y -= 2 * 50 + 16
    para(c, '<b>Tanda anak sudah bisa</b><br/>'
            '\u2022 Menghitung benda satu per satu, satu sentuhan untuk satu benda.<br/>'
            '\u2022 Tahu bahwa angka terakhir yang disebut adalah banyaknya benda.<br/>'
            '\u2022 Mewarnai tepat sebanyak angka yang diminta, tidak lebih.<br/>'
            '\u2022 Menebalkan dan menulis angka 1-10 dari titik mulai.<br/><br/>'
            '<b>Kalau anak kesulitan</b><br/>'
            'Pakai benda nyata dulu (kancing, batu kecil, kacang) sebelum lembar kerja. Mulai dari angka kecil, '
            'dan biarkan anak menghitung dengan jari. Pujilah usahanya.',
         M, y, W - 2 * M, sty(11, 14.5))
    footer(c, 'Kunci dan panduan')

if __name__ == '__main__':
    build_all(sys.argv[1], 'Hitung lalu Warnai', 'Hitung-lalu-Warnai', build_cover, build_sheet, SHEETS, build_kunci)
    print('ok')
