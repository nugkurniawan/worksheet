# -*- coding: utf-8 -*-
# Seri Mewarnai TK/PAUD (deswara.id/worksheet): 10 lembar mewarnai hitam putih, hemat tinta.
# Semua gambar digambar sendiri dengan path di garis.py (tanpa gambar dari pihak lain).
# Pakai: python3 gen.py <folder keluaran>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gambar import *                 # font Carlito, para, para_h, sty, text, star_pts, W, H, M, URL, INK, MUTED, LINE
from garis import Art, INKL, heart_d, MID
import kucing, buah, bus, sekolah, rumah, kupu_angka, pelangi, simetri, laut, kebun

SERIES = 'MEWARNAI TK/PAUD'
OUTLINE = Color(0.25, 0.26, 0.29)

def dotline(c, x0, x1, y):
    c.saveState(); c.setStrokeColor(MUTED); c.setLineWidth(0.6); c.setDash(1, 2); c.line(x0, y, x1, y); c.restoreState()

def star(c, cx, cy, r, fill=None):
    c.saveState(); c.setStrokeColor(OUTLINE); c.setLineWidth(1)
    p = c.beginPath(); pts = star_pts(cx, cy, r, r * 0.42); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close()
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p, stroke=1, fill=1 if fill is not None else 0); c.restoreState()

def header(c, sh):
    text(c, M, H - 22, SERIES, 10, 'CB', INK); text(c, W - M, H - 22, URL, 10, 'C', INK, 'r')
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(M, H - 30, W - M, H - 30)
    bx, by, bw, bh = W - M - 92, H - 94, 92, 54
    c.setStrokeColor(OUTLINE); c.setLineWidth(1.4); c.roundRect(bx, by, bw, bh, 9, stroke=1, fill=0)
    text(c, bx + bw / 2, by + bh - 14, sh['kind'], 9, 'CB', INK, 'c')
    text(c, bx + bw / 2, by + 10, sh['code'], 25, 'CB', INK, 'c')
    text(c, M, H - 68, sh['title'], 27, 'CB')
    text(c, M, H - 86, sh['sub'], 11.5, 'C', MUTED)
    y = H - 116
    for lab, fx, ln in [('Nama', M, 190), ('Tanggal', M + 240, 70)]:
        text(c, fx, y, lab, 11.5); lw = pdfmetrics.stringWidth(lab, 'C', 11.5)
        dotline(c, fx + lw + 5, fx + lw + 5 + ln, y - 2)
    text(c, W - M - 112, y, 'Bintangku', 11.5, 'CB')
    for k in range(3):
        star(c, W - M - 48 + k * 20, y + 3.5, 8)
    return y - 16

def instr(c, y, msg):
    w = W - 2 * M; st = sty(12.2, 15.5, 'CB')
    h = para_h(msg, w - 82, st) + 12
    c.setStrokeColor(OUTLINE); c.setLineWidth(1.2)
    c.roundRect(M, y - h, w, h, 7, stroke=1, fill=0)
    c.line(M + 62, y - h, M + 62, y)
    text(c, M + 31, y - h / 2 - 5, 'Ayo!', 14, 'CB', INK, 'c')
    para(c, msg, M + 74, y - 6, w - 82, st)
    return y - h - 10

def tips_box(c, sh):
    msg = '<b>Untuk orang tua dan guru:</b> ' + sh['tips']
    st = sty(10.2, 13.3); h = para_h(msg, W - 2 * M - 24, st) + 16; y0 = M + 22
    c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(M, y0, W - 2 * M, h, 7, stroke=1, fill=0)
    para(c, msg, M + 12, y0 + h - 8, W - 2 * M - 24, st)
    return y0 + h

def footer(c, note):
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, M + 12, W - M, M + 12)
    text(c, M, M, URL + '  \u00b7  boleh dicetak dan dibagikan, tidak untuk dijual', 9, 'C', MUTED)
    text(c, W - M, M, note, 9, 'C', MUTED, 'r')

def place(c, x0, y0, w, h, mod, pad=0, **kw):
    """gambar modul di tengah kotak (x0, y0, w, h); kembali ke Art"""
    s = min((w - 2 * pad) / mod.AW, (h - 2 * pad) / mod.AH)
    x = x0 + (w - mod.AW * s) / 2; y = y0 + (h - mod.AH * s) / 2
    return Art(c, x, y, s, mod.AH, **kw)

def legend(c, y, warna, color=False):
    """baris contoh warna: lingkaran berisi angka/huruf dan nama warnanya"""
    n = len(warna); cw = (W - 2 * M - 40) / n
    for k, (lab, nama, col) in enumerate(warna):
        cx = M + 20 + cw * k + 22
        c.setStrokeColor(INKL); c.setLineWidth(1.8); c.setFillColor(col if color else white)
        c.circle(cx, y, 15, stroke=1, fill=1)
        text(c, cx, y - 6, lab, 17, 'CB', INKL, 'c')
        text(c, cx + 22, y - 5, nama, 14, 'CB', INK)

SHEETS = [
 dict(code='WR1', cover='Hewan peliharaan', kind='MEWARNAI', title='Kucing Lucu', sub='Mewarnai hewan peliharaan \u00b7 usia 4-6 tahun', mod=kucing,
      instr='Warnai kucing, bola benang, karpet, dan hatinya. Pilih warna yang kamu suka!', label='kucing',
      tips='Siapkan krayon besar atau pensil warna. Ajak anak menyebut warna yang dipilih untuk tiap bagian, '
           'misalnya telinga, kalung, dan bola benang. Tidak harus rapi; yang penting anak berusaha di dalam garis.'),
 dict(code='WR2', cover='Buah dan sayur', kind='MEWARNAI', title='Buah dan Sayur', sub='Mewarnai semangka, pisang, dan wortel \u00b7 usia 4-6 tahun', mod=buah,
      instr='Warnai semangka, pisang, dan wortel. Apa warna aslinya? Semangka merah dan hijau, pisang kuning, wortel jingga.',
      label='semangka, pisang, wortel',
      tips='Kalau ada, tunjukkan buah atau sayur aslinya sebelum mewarnai. Tanyakan: "Bagian mana yang hijau? Bagian mana yang merah?" '
           'Biji semangka sudah hitam, jadi anak cukup mewarnai di sekitarnya.'),
 dict(code='WR3', cover='Kendaraan', kind='MEWARNAI', title='Bus Sekolah', sub='Mewarnai kendaraan \u00b7 usia 4-6 tahun', mod=bus,
      instr='Warnai bus sekolah, roda, jalan, dan awannya. Jangan lupa baju teman-teman di jendela!', label='bus sekolah',
      tips='Ajak anak bercerita: siapa saja yang naik bus, mau ke mana? Bidang besar seperti badan bus boleh diwarnai dengan '
           'gerakan bolak-balik, bidang kecil seperti jendela dengan gerakan pelan.'),
 dict(code='WR4', cover='Benda di sekolah', kind='MEWARNAI', title='Ke Sekolah', sub='Mewarnai tas, buku, dan pensil \u00b7 usia 4-6 tahun', mod=sekolah,
      instr='Warnai tas, buku, dan pensil. Warnai juga bintang dan hatinya!', label='tas, buku, pensil',
      tips='Sebutkan nama barang sambil menunjuk: tas, buku, pensil, penghapus. Ajak anak menyiapkan tas sekolahnya sendiri '
           'setelah selesai mewarnai.'),
 dict(code='WR5', cover='Rumah dan sekitarnya', kind='MEWARNAI', title='Rumahku', sub='Mewarnai rumah, pohon, dan matahari \u00b7 usia 4-6 tahun', mod=rumah,
      instr='Warnai rumah, pohon, matahari, dan bunganya. Warnai rumah seperti rumahmu sendiri!', label='rumah',
      tips='Tanyakan warna rumah anak, warna pintu, dan apakah ada pohon di dekat rumah. Anak boleh menambah gambar sendiri, '
           'misalnya kucing, kolam, atau anggota keluarga.'),
 dict(code='WR6', cover='Warnai sesuai angka 1-5', kind='SESUAI ANGKA', title='Kupu-kupu Angka', sub='Mewarnai sesuai angka 1-5 \u00b7 usia 5-6 tahun', mod=kupu_angka,
      instr='Lihat angkanya, lalu warnai sesuai contoh warna di bawah. 1 merah, 2 kuning, 3 biru, 4 hijau, 5 cokelat.',
      label='kupu-kupu', legend=kupu_angka.WARNA,
      tips='Warnai dulu lingkaran contoh warna bersama anak supaya anak tidak perlu membaca nama warna. '
           'Ajak anak menyebut angkanya sebelum mewarnai. Hasil yang benar ada di halaman Kunci.'),
 dict(code='WR7', cover='Warnai sesuai huruf a i u e o', kind='SESUAI HURUF', title='Pelangi Huruf', sub='Mewarnai sesuai huruf vokal a i u e o \u00b7 usia 5-6 tahun', mod=pelangi,
      instr='Baca hurufnya, lalu warnai sesuai contoh warna di bawah. Awannya boleh dibiarkan putih.',
      label='pelangi', legend=pelangi.WARNA,
      tips='Warnai dulu lingkaran contoh warna bersama anak. Ajak anak menyebut bunyi huruf a, i, u, e, o setiap kali '
           'pindah warna. Urutan warna pelangi ini sama dengan pelangi sungguhan.'),
 dict(code='WR8', cover='Lengkapi setengah gambar', kind='SIMETRI', title='Burung Hantu Simetri', sub='Melengkapi setengah gambar lalu mewarnai \u00b7 usia 5-6 tahun', mod=simetri,
      instr='Tebalkan garis titik-titik di sebelah kanan supaya burung hantu lengkap. Setelah itu warnai.',
      label='burung hantu',
      tips='Tunjukkan bahwa sisi kanan sama persis dengan sisi kiri, seperti bayangan di cermin. Tebalkan dengan pensil dulu, '
           'baru warnai. Kalau anak mau, kedua sisi boleh diwarnai sama.'),
 dict(code='WR9', cover='Hewan laut', kind='MEWARNAI', title='Di Bawah Laut', sub='Mewarnai hewan laut \u00b7 usia 4-6 tahun', mod=laut,
      instr='Warnai gurita, kura-kura, ikan, dan bintang laut. Warnai juga pasir dan rumput lautnya!',
      label='gurita, kura-kura, ikan badut, bintang laut',
      tips='Sebutkan nama hewannya bersama anak: gurita berkaki panjang, kura-kura punya cangkang, ikan badut punya belang. '
           'Bidang di luar hewan boleh diwarnai biru muda sebagai air laut.'),
 dict(code='WR10', cover='Bunga dan serangga', kind='MEWARNAI', title='Kebun Bunga', sub='Mewarnai bunga, lebah, dan kupu-kupu \u00b7 usia 4-6 tahun', mod=kebun,
      instr='Warnai bunga, daun, lebah, dan kupu-kupu. Setiap bunga boleh berbeda warna!', label='kebun',
      tips='Ajak anak menghitung kelopak bunga besar (ada 10) dan menyebut warna tiap bunga. Jejak titik-titik lebah boleh '
           'ditebalkan dengan pensil.'),
]

def build_sheet(c, sh):
    y = header(c, sh); y = instr(c, y, sh['instr'])
    yb = tips_box(c, sh) + 10
    c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(M, yb, W - 2 * M, y - yb, 12, stroke=1, fill=0)
    bot = yb + 24
    if 'legend' in sh:
        legend(c, yb + 30, sh['legend'])
        c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(M + 14, yb + 56, W - M - 14, yb + 56)
        bot = yb + 62
    a = place(c, M + 16, bot, W - 2 * M - 32, y - bot - 14, sh['mod'])
    if sh['code'] == 'WR1':
        a.shape(heart_d(40, 70, 26), 4.6); a.shape(heart_d(462, 120, 20), 4.6); a.shape(heart_d(470, 60, 13), 4.0)
    sh['mod'].draw(a)
    if 'legend' not in sh:
        text(c, W - M - 16, yb + 10, sh['label'], 11, 'CI', MUTED, 'r')
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

# ---------------------------------------------------------------- sampul dan kunci
def build_cover(c):
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', INK)
    text(c, M + 4, H - 120, 'Mewarnai', 50, 'CB')
    text(c, M + 4, H - 152, 'Gambar lucu bergaris tebal untuk tangan kecil', 16, 'C', INK)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  TK/PAUD usia 4-6 tahun  \u00b7  hitam putih, hemat tinta', 14, 'CB', MUTED)
    a = place(c, W - M - 150, H - 150, 150, 112, pelangi, key=pelangi.KEY); pelangi.draw(a)
    picks = [kucing, buah, bus, laut, kebun]
    bw = (W - 2 * M - 4 * 10) / 5
    for k, mod in enumerate(picks):
        x = M + k * (bw + 10)
        c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(x, H - 345, bw, 130, 8, stroke=1, fill=0)
        mod.draw(place(c, x, H - 345, bw, 130, mod, pad=9))
    # daftar isi
    y = H - 380
    text(c, M, y, 'Isi seri', 16, 'CB'); y -= 30
    colw = (W - 2 * M) / 2
    for k, sh in enumerate(SHEETS):
        x = M + (k // 5) * colw; yy = y - (k % 5) * 44
        c.setStrokeColor(OUTLINE); c.setLineWidth(1.3); c.roundRect(x, yy - 14, 54, 32, 7, stroke=1, fill=0)
        text(c, x + 27, yy - 3, sh['code'], 14, 'CB', INK, 'c')
        text(c, x + 66, yy + 4, sh['title'], 13.5, 'CB')
        text(c, x + 66, yy - 11, sh['cover'], 10, 'C', MUTED)
    y -= 5 * 44 + 4
    st = sty(11, 14.5); bh = 100
    c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=1, fill=0)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Cetak hitam putih di kertas A4. Satu lembar sekali duduk, sekitar 10-20 menit.<br/>'
            '2. Siapkan krayon besar atau pensil warna. Untuk WR6 dan WR7, warnai dulu lingkaran contoh warnanya bersama anak.<br/>'
            '3. Selesai satu lembar, warnai bintang di kepala lembar. Hasil WR6, WR7, dan WR8 ada di halaman Kunci.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Mewarnai melatih otot jari, koordinasi mata dan tangan, mengenal warna, dan kesabaran, sejalan dengan Capaian '
            'Pembelajaran PAUD Kurikulum Merdeka (Jati Diri dan Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni). '
            'Semua gambar dibuat sendiri untuk deswara.id.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_kunci(c):
    text(c, M, H - 22, 'KUNCI DAN PANDUAN', 10, 'CB', INK); text(c, W - M, H - 22, URL, 10, 'C', INK, 'r')
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(M, H - 30, W - M, H - 30)
    text(c, M, H - 64, 'Kunci dan Panduan', 23, 'CB')
    text(c, M, H - 82, 'Contoh hasil lembar sesuai angka, sesuai huruf, dan simetri. Lembar lain bebas warnanya.', 11, 'C', MUTED)
    top = H - 100; bh = 330; gap = 14; bw = (W - 2 * M - gap) / 2
    for k, (sh, mod) in enumerate(((SHEETS[5], kupu_angka), (SHEETS[6], pelangi))):
        x = M + k * (bw + gap)
        c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(x, top - bh, bw, bh, 10, stroke=1, fill=0)
        text(c, x + 12, top - 20, sh['code'] + '  ' + sh['title'], 12.5, 'CB')
        a = place(c, x + 8, top - bh + 46, bw - 16, bh - 76, mod, key=mod.KEY); mod.draw(a)
        cw = (bw - 20) / len(mod.WARNA)
        for j, (lab, nama, col) in enumerate(mod.WARNA):
            cx = x + 10 + cw * j + cw / 2
            c.setStrokeColor(INKL); c.setLineWidth(1); c.setFillColor(col); c.circle(cx, top - bh + 30, 10, stroke=1, fill=1)
            text(c, cx, top - bh + 26, lab, 11, 'CB', INKL, 'c')
            text(c, cx, top - bh + 9, nama, 9.5, 'C', INK, 'c')
    y2 = top - bh - gap
    h2 = 280
    c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(M, y2 - h2, bw, h2, 10, stroke=1, fill=0)
    text(c, M + 12, y2 - 20, 'WR8  Burung Hantu Simetri (lengkap)', 12.5, 'CB')
    a = place(c, M + 8, y2 - h2 + 8, bw - 16, h2 - 36, simetri); simetri.draw_full(a)
    x = M + bw + gap
    st = sty(10.5, 14)
    para(c, '<b>Tanda anak sudah bisa</b><br/>'
            '\u2022 Memegang krayon dengan ujung jari, bukan digenggam.<br/>'
            '\u2022 Warna sebagian besar di dalam garis.<br/>'
            '\u2022 Menyebut nama warna dan nama benda yang diwarnai.<br/>'
            '\u2022 WR6: memasangkan angka 1-5 dengan warnanya.<br/>'
            '\u2022 WR7: menyebut bunyi a, i, u, e, o.<br/>'
            '\u2022 WR8: menebalkan garis sampai bentuknya sama dengan sisi kiri.<br/><br/>'
            '<b>Kalau anak cepat bosan</b><br/>'
            'Bagi lembar menjadi dua kali duduk. Mulai dari bagian yang paling disukai anak. '
            'Pujian untuk usahanya ("kamu sabar sekali mewarnai roda itu") lebih membantu daripada pujian untuk hasilnya.',
         x + 4, y2 - 2, bw - 8, st)
    footer(c, 'Kunci dan panduan')

def make(path, pages, title):
    c = canvas.Canvas(path, pagesize=A4); c.setTitle(title); c.setAuthor('deswara.id')
    for f in pages:
        f(c); c.showPage()
    c.save()

def slug(sh):
    return sh['code'] + '-' + sh['title'].replace(' ', '-')

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'pdf'), exist_ok=True); os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Mewarnai TK'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci]
    make(os.path.join(out, 'pdf', 'Mewarnai-TK-lengkap.pdf'), pages, name + ' - deswara.id')
    make(os.path.join(out, 'pdf', 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    for s in SHEETS:
        make(os.path.join(out, 'per-lembar', slug(s) + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    print('ok')
