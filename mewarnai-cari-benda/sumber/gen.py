# -*- coding: utf-8 -*-
# Seri Cari dan Warnai (deswara.id/worksheet): menemukan benda tersembunyi di gambar ramai, mewarnai, dan mencentang.
# Semua gambar digambar sendiri (adegan.py, ikon.py, orang.py, hewan.py). Pakai: python3 gen.py <folder keluaran>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from halaman import *
import adegan
from adegan import ADEGAN, AW, AH
from ikon import IKON

CFG['series'] = 'CARI DAN WARNAI'

def hidden_list(key):
    """jalankan adegan pada kanvas kosong untuk mendapat daftar benda tersembunyi"""
    import io
    c = canvas.Canvas(io.BytesIO())
    return ADEGAN[key](Art(c, 0, 0, 1, AH))

def sheet(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    items = hidden_list(sh['scene'])
    lh = 74
    # adegan
    sw = x1 - x0 - 24; shh = y1 - y0 - 24 - lh - 8
    s = min(sw / AW, shh / AH)
    ax = x0 + 12 + (sw - AW * s) / 2; ay = y0 + 12 + lh + 8 + (shh - AH * s) / 2
    c.saveState(); p = c.beginPath(); p.roundRect(ax, ay, AW * s, AH * s, 8); c.clipPath(p, stroke=0, fill=0)
    ADEGAN[sh['scene']](Art(c, ax, ay, s, AH)); c.restoreState()
    box(c, ax, ay, AW * s, AH * s, 8, lw=1.2, col=OUTLINE)
    # daftar benda yang dicari
    names = [n for n, *_ in items]
    n = len(names); cw = (x1 - x0 - 24) / n
    text(c, x0 + 14, y0 + 12 + lh - 2, 'Temukan:', 10, 'CB', MUTED)
    for k, name in enumerate(names):
        cx = x0 + 12 + k * cw
        box(c, cx + 3, y0 + 12, cw - 6, lh - 14, 8)
        put(c, IKON[name], cx + 8, y0 + 20, 40, 40)
        text(c, cx + 52, y0 + 40, name, 11.5 if len(name) < 8 else 9.5, 'CB', INK)
        tick(c, cx + 52, y0 + 18, 14)

SHEETS = [
 dict(code='CW1', scene='taman', title='Taman Bermain', cover='Perosotan, pohon, dan bunga',
      tips='Biarkan anak mencari sendiri dulu. Kalau sulit, beri petunjuk arah: "Coba lihat di dekat pohon." Setelah semua ketemu, warnai seluruh gambar.'),
 dict(code='CW2', scene='kamar', title='Kamar Tidurku', cover='Tempat tidur, rak buku, lampu',
      tips='Sebutkan nama benda di kamar bersama anak: jendela, gorden, rak, lampu, karpet. Ajak anak merapikan kamarnya sendiri setelah selesai.'),
 dict(code='CW3', scene='dapur', title='Di Dapur', cover='Kompor, kulkas, meja makan',
      tips='Ingatkan bahwa kompor itu panas dan hanya dipakai orang dewasa. Tanyakan benda mana yang dipakai untuk makan dan minum.'),
 dict(code='CW4', scene='kebun', title='Kebun Sayur', cover='Pagar, sayur, dan kelinci',
      tips='Hitung juga tanaman di setiap baris. Ceritakan bahwa wortel tumbuh di dalam tanah dan kelinci suka makan wortel.'),
 dict(code='CW5', scene='pantai', title='Di Pantai', cover='Payung, istana pasir, perahu',
      tips='Ajak anak bercerita tentang pengalaman ke pantai atau sungai. Laut boleh diwarnai biru dan pasir kuning atau cokelat muda.'),
 dict(code='CW6', scene='laut', title='Di Bawah Laut', cover='Ikan, rumput laut, peti harta',
      tips='Beberapa benda bersembunyi di dekat batu dan karang. Ajak anak menyebut warna yang cocok untuk ikan dan rumput laut.'),
 dict(code='CW7', scene='hutan', title='Di Hutan', cover='Pohon, sungai, jamur',
      tips='Ingatkan anak bahwa jamur di hutan tidak boleh dipetik atau dimakan sembarangan. Hewan apa lagi yang mungkin tinggal di hutan?'),
 dict(code='CW8', scene='kelas', title='Kelasku', cover='Papan tulis, jam, meja',
      tips='Ajak anak menyebut benda yang ada di kelasnya sendiri. Gunting juga disembunyikan di lembar ini; ingatkan cara memakai gunting dengan aman.'),
 dict(code='CW9', scene='malam', title='Langit Malam', cover='Bulan, bintang, rumah-rumah',
      tips='Gambar malam boleh diwarnai gelap di bagian langit, tetapi warnai benda yang ditemukan dengan warna terang supaya tetap terlihat.'),
 dict(code='CW10', scene='pasar', title='Di Pasar', cover='Kios buah dan sayur',
      tips='Ajak anak bermain jual beli: sebutkan buah dan sayur yang dijual di pasar dekat rumah. Jawaban semua lembar ada di halaman Kunci.'),
]
for s in SHEETS:
    s['kind'] = 'CARI BENDA'
    s['sub'] = 'Mencari benda tersembunyi dan mewarnai \u00b7 usia 4-6 tahun'
    s['instr'] = 'Temukan benda di kotak bawah yang bersembunyi di gambar. Warnai yang kamu temukan, lalu centang kotaknya.'

def build_sheet(c, sh): sheet(c, sh)

class SceneObj:
    def __init__(self, key): self.AW, self.AH, self.key = AW, AH, key
    def draw(self, a): ADEGAN[self.key](a)

def build_cover(c):
    cover(c, 'Cari dan Warnai', 'Temukan benda yang bersembunyi, lalu warnai gambarnya',
          '10 lembar  \u00b7  TK/PAUD usia 4-6 tahun  \u00b7  hitam putih, hemat tinta',
          [SceneObj(k) for k in ('taman', 'kebun', 'pantai', 'laut', 'pasar')], SHEETS,
          '1. Cetak hitam putih di kertas A4. Satu lembar sekali duduk, sekitar 15-20 menit.<br/>'
          '2. Lihat lima benda di kotak bawah. Cari di gambar, warnai benda yang ditemukan, lalu centang kotaknya.<br/>'
          '3. Setelah semua ketemu, warnai seluruh gambar. Letak semua benda ada di halaman Kunci.',
          'Mencari benda melatih ketelitian, perhatian, dan membedakan bentuk (persepsi visual), sejalan dengan Capaian Pembelajaran PAUD '
          'Kurikulum Merdeka (Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni). Semua gambar dibuat sendiri untuk deswara.id.')

def build_kunci(c):
    top = kunci_head(c, 'Kunci', 'Letak benda tersembunyi ditandai dengan lingkaran.')
    cols, rows = 2, 5; gx, gy = 14, 10
    cw = (W - 2 * M - gx) / 2; ch = (top - M - 30 - gy * 4) / 5
    for k, sh in enumerate(SHEETS):
        x = M + (k % 2) * (cw + gx); y = top - (k // 2 + 1) * ch - (k // 2) * gy
        box(c, x, y, cw, ch, 8)
        s = (ch - 10) / AH; ax = x + 6; ay = y + 5
        c.saveState(); p = c.beginPath(); p.rect(ax, ay, AW * s, AH * s); c.clipPath(p, stroke=0, fill=0)
        found = ADEGAN[sh['scene']](Art(c, ax, ay, s, AH)); c.restoreState()
        c.setStrokeColor(LINE); c.setLineWidth(0.8); c.rect(ax, ay, AW * s, AH * s)
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(2.2)
        for (name, cx, cy, size) in found:
            c.circle(ax + cx * s, ay + (AH - cy) * s, size * s * 0.75 + 3, stroke=1, fill=0)
        c.restoreState()
        tx = ax + AW * s + 10
        text(c, tx, y + ch - 20, sh['code'] + '  ' + sh['title'], 12, 'CB', INK)
        for j, (name, *_) in enumerate(found):
            text(c, tx, y + ch - 38 - j * 14, '\u2713 ' + name, 10.5, 'C', INK)
    footer(c, 'Kunci')

if __name__ == '__main__':
    build_all(sys.argv[1], 'Cari dan Warnai', 'Cari-dan-Warnai', build_cover, build_sheet, SHEETS, build_kunci)
    print('ok')
