# -*- coding: utf-8 -*-
# deswara.id/worksheet: Percobaan Sains Sederhana kelas 3-5 SD (I1-I10).
# Setiap percobaan memakai barang rumah yang aman. Hasil yang ditulis di kunci adalah hasil yang memang terjadi
# bila percobaan dilakukan sesuai langkah (lihat catatan di tips). Kerangka halaman sama dengan seri lain.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kerangka import *

K.series = 'PERCOBAAN SAINS SD'
K.themes = {
 'BENDA':     dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'ENERGI':    dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'MAKHLUK HIDUP': dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'GAYA':      dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
}
K.T = K.themes['BENDA']
LETTERS = 'abc'

# ================================================================ blok isi
def pill(c, x, y, lab, size=11):
    w = pdfmetrics.stringWidth(lab, 'CB', size) + 14
    c.setStrokeColor(K.T['main']); c.setLineWidth(1.1); c.setFillColor(white); c.roundRect(x, y - 5, w, 18, 9, stroke=1, fill=1)
    text(c, x + w / 2, y + 0.5, lab, size, 'CB', INK, 'c')
    return x + w + 5

def pills_w(choices, size=11):
    return sum(pdfmetrics.stringWidth(o, 'CB', size) + 14 for o in choices) + 5 * (len(choices) - 1)

def bahan_langkah(c, y, bahan, langkah):
    st = sty(11, 14)
    lw = 168; rw = W - 2 * M - lw - 30
    btxt = ', '.join(bahan[:1] + bahan[1:]) + '.'
    btxt = btxt[0].upper() + btxt[1:]
    lh = para_h(btxt, lw - 14, st) + 26
    rh = sum(para_h(s, rw - 22, st) + 4 for s in langkah) + 26
    h = max(lh, rh) + 10
    card(c, M, y - h, W - 2 * M, h, fill=K.T['tint'], stroke=K.T['mid'])
    text(c, M + 12, y - 18, 'Alat dan bahan', 12, 'CB', K.T['main'])
    yy = y - 26
    para(c, btxt, M + 12, yy, lw - 14, st)
    c.setStrokeColor(K.T['mid']); c.setLineWidth(1); c.line(M + lw, y - 10, M + lw, y - h + 10)
    x2 = M + lw + 14
    text(c, x2, y - 18, 'Langkah', 12, 'CB', K.T['main'])
    yy = y - 26
    for i, s in enumerate(langkah):
        number_bubble(c, x2 + 7, yy - 6, str(i + 1), r=7, size=9)
        yy = para(c, s, x2 + 20, yy, rw - 22, st) - 4
    return y - h - 10

def blk_head(c, y, judul, sub=''):
    section_label(c, M, y - 12, judul, sub); return y - 20

def blk_tabel(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    rows = b['rows']; ch = b['pilihan']; cols = b.get('kolom', ('Tebakanku', 'Hasil'))
    rh = 21; c1 = 176
    pw = pills_w(ch, 10.5)
    cw = (W - 2 * M - c1) / len(cols)
    c.setFillColor(K.T['main']); c.rect(M, y - 22, W - 2 * M, 22, stroke=0, fill=1)
    text(c, M + 10, y - 15, b.get('kepala', 'Benda'), 11.5, 'CB', white)
    for k, cl in enumerate(cols): text(c, M + c1 + k * cw + cw / 2, y - 15, cl, 11.5, 'CB', white, 'c')
    for r, (nm, _) in enumerate(rows):
        yr = y - 22 - (r + 1) * rh
        c.setFillColor(white if r % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(M, yr, W - 2 * M, rh, stroke=1, fill=1)
        text(c, M + 10, yr + 6.5, nm, 12)
        for k in range(len(cols)):
            x = M + c1 + k * cw + (cw - pw) / 2
            for o in ch: x = pill(c, x, yr + 6.5, o, 10.5)
    c.setStrokeColor(K.T['mid'])
    for k in range(len(cols)): c.line(M + c1 + k * cw, y - 22, M + c1 + k * cw, y - 22 - len(rows) * rh)
    return y - 22 - len(rows) * rh - 10

def blk_pilih(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    pw = pills_w(b['pilihan'], 10.5)
    for s, _ in b['rows']:
        h = para_h('\u2022  ' + s, W - 2 * M - pw - 30, sty(12, 15))
        para(c, '\u2022  ' + s, M + 6, y - 1, W - 2 * M - pw - 30, sty(12, 15))
        x = W - M - pw
        for o in b['pilihan']: x = pill(c, x, y - 12, o, 10.5)
        y -= max(h, 18) + 5
    return y - 4

def blk_pg(c, y, b):
    y = blk_head(c, y, b['judul'])
    y = para(c, b['tanya'], M + 6, y, W - 2 * M - 12, sty(12, 15, 'CB')) - 4
    opts = b['opsi']
    fits = sum(pdfmetrics.stringWidth(o, 'C', 12) + 34 for o in opts) < W - 2 * M - 20
    if fits:
        x = M + 10; span = (W - 2 * M - 20) / len(opts)
        for i, o in enumerate(opts):
            c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.circle(x + 9, y - 8, 9, stroke=1, fill=1)
            text(c, x + 9, y - 12, LETTERS[i], 11.5, 'CB', INK, 'c'); text(c, x + 24, y - 12, o, 12)
            x += max(span, pdfmetrics.stringWidth(o, 'C', 12) + 40)
        return y - 30
    for i, o in enumerate(opts):
        c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.circle(M + 19, y - 8, 9, stroke=1, fill=1)
        text(c, M + 19, y - 12, LETTERS[i], 11.5, 'CB', INK, 'c'); text(c, M + 34, y - 12, o, 12)
        y -= 21
    return y - 6

def blk_isian(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    for pre, post, _ in b['rows']:
        w1 = pdfmetrics.stringWidth(pre, 'C', 12.5)
        text(c, M + 6, y - 14, pre, 12.5)
        bl = b.get('panjang', 110)
        dotline(c, M + 12 + w1, M + 12 + w1 + bl, y - 16)
        text(c, M + 18 + w1 + bl, y - 14, post, 12.5)
        y -= 25
    return y - 4

def blk_bs(c, y, b):
    b2 = dict(b, pilihan=('B', 'S'))
    b2.setdefault('sub', 'lingkari B jika benar, S jika salah')
    return blk_pilih(c, y, b2)

def blk_kotak(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    h = b.get('tinggi') or (y - ybot - 2)
    card(c, M, y - h, W - 2 * M, h)
    if b.get('garis'):
        yy = y - 8
        while yy - 24 > y - h + 6:
            yy -= 24; c.setStrokeColor(LINE); c.setLineWidth(0.9); c.line(M + 12, yy, W - M - 12, yy)
    if b.get('fn'): b['fn'](c, M, y - h, W - 2 * M, h)
    return y - h - (10 if b.get('tinggi') else 0)

RENDER = {'tabel': blk_tabel, 'pilih': blk_pilih, 'pg': blk_pg, 'isian': blk_isian, 'bs': blk_bs}

def sheet_fn(c, sh, y, ybot):
    y = instr(c, y, sh['tanya'], tag='Tanya')
    y = bahan_langkah(c, y, sh['bahan'], sh['langkah'])
    for b in sh['blok']:
        if b['t'] == 'kotak': y = blk_kotak(c, y, b, ybot)
        else: y = RENDER[b['t']](c, y, b)
    if y < ybot - 2: print('OVERFLOW', sh['code'], round(y - ybot), file=sys.stderr)
    else: print('sisa', sh['code'], round(y - ybot), file=sys.stderr)

# ================================================================ gambar khusus
def two_glasses(c, x, y, w, h):
    for k, lab in enumerate(('Gelas A: air biasa', 'Gelas B: air garam')):
        cx = x + w * (0.25 + 0.5 * k); gw = 70; gh = h - 46
        c.setFillColor(Color(0.85, 0.93, 1.0)); c.rect(cx - gw / 2, y + 26, gw, gh * 0.8, stroke=0, fill=1)
        c.setStrokeColor(INK); c.setLineWidth(1.5)
        c.line(cx - gw / 2, y + 26 + gh, cx - gw / 2, y + 26); c.line(cx - gw / 2, y + 26, cx + gw / 2, y + 26); c.line(cx + gw / 2, y + 26, cx + gw / 2, y + 26 + gh)
        text(c, cx, y + 10, lab, 11, 'CB', K.T['main'], 'c')

def wujud_diagram(c, x, y, w, h):
    names = ['PADAT', 'CAIR', 'GAS']
    ex = ['es batu', 'air', 'uap air']
    bw = 78; gap = (w - 3 * bw) / 4
    xs = [x + gap + i * (bw + gap) for i in range(3)]
    yb = y + h / 2 - 20
    for i, nm in enumerate(names):
        c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['main']); c.setLineWidth(1.4); c.roundRect(xs[i], yb, bw, 40, 8, stroke=1, fill=1)
        text(c, xs[i] + bw / 2, yb + 22, nm, 13, 'CB', K.T['main'], 'c'); text(c, xs[i] + bw / 2, yb + 8, ex[i], 10, 'C', MUTED, 'c')
    def arr(x0, x1, yy, up):
        c.setStrokeColor(INK); c.setFillColor(INK); c.setLineWidth(1.4); c.line(x0, yy, x1, yy)
        d = 6 if x1 > x0 else -6
        p = c.beginPath(); p.moveTo(x1, yy); p.lineTo(x1 - d, yy + 4); p.lineTo(x1 - d, yy - 4); p.close(); c.drawPath(p, stroke=0, fill=1)
        abox(c, (x0 + x1) / 2 - 38, yy + (12 if up else -34), 76, 22, dashed=True)
    for i in range(2):
        arr(xs[i] + bw + 4, xs[i + 1] - 4, yb + 30, True)
        arr(xs[i + 1] - 4, xs[i] + bw + 4, yb + 10, False)

def rantai(c, x, y, w, h):
    chains = [['padi', '[ ]', 'ular', 'elang'], ['rumput', 'belalang', '[ ]', 'ular'], ['tumbuhan air', '[ ]', 'ikan besar', 'bangau']]
    rh = (h - 10) / 3; bw = 92
    for r, ch in enumerate(chains):
        yy = y + h - 10 - (r + 0.5) * rh
        number_bubble(c, x + 16, yy, str(r + 1), r=10, size=11)
        gap = (w - 40 - 4 * bw) / 3
        for i, nm in enumerate(ch):
            bx = x + 34 + i * (bw + gap)
            if nm == '[ ]': abox(c, bx, yy - 12, bw, 24, dashed=True)
            else:
                c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.roundRect(bx, yy - 12, bw, 24, 6, stroke=1, fill=1)
                text(c, bx + bw / 2, yy - 4, nm, 11.5, 'CB', INK, 'c')
            if i < 3:
                x0 = bx + bw + 4; x1 = bx + bw + gap - 4
                c.setStrokeColor(INK); c.setFillColor(INK); c.setLineWidth(1.4); c.line(x0, yy, x1, yy)
                p = c.beginPath(); p.moveTo(x1, yy); p.lineTo(x1 - 6, yy + 4); p.lineTo(x1 - 6, yy - 4); p.close(); c.drawPath(p, stroke=0, fill=1)

def rantai_sendiri(c, x, y, w, h):
    bw = 92; gap = (w - 40 - 4 * bw) / 3; yy = y + h / 2 - 10
    for i in range(4):
        bx = x + 20 + i * (bw + gap)
        abox(c, bx, yy - 12, bw, 26, dashed=True)
        if i < 3:
            x0 = bx + bw + 4; x1 = bx + bw + gap - 4
            c.setStrokeColor(INK); c.setFillColor(INK); c.setLineWidth(1.4); c.line(x0, yy, x1, yy)
            p = c.beginPath(); p.moveTo(x1, yy); p.lineTo(x1 - 6, yy + 4); p.lineTo(x1 - 6, yy - 4); p.close(); c.drawPath(p, stroke=0, fill=1)
    text(c, x + w - 14, y + h - 14, 'Kotak pertama: tumbuhan (produsen)', 9.5, 'C', MUTED, 'r')

# ================================================================ data percobaan
SHEETS = [
 dict(code='I1', kind='BENDA', level='Kelas 3', title='Tenggelam atau Terapung', sub='Menebak lalu membuktikan dengan percobaan',
      tanya='Benda apa saja yang tenggelam dan benda apa saja yang terapung di air? Apakah benda besar pasti tenggelam?',
      bahan=['baskom berisi air', 'batu kecil', 'daun kering', 'paku', 'gabus (styrofoam)', 'apel', 'kelereng', 'tutup botol plastik', 'koin'],
      langkah=['Isi baskom dengan air sampai setengahnya.', 'Tulis tebakanmu di kolom Tebakanku sebelum mencoba.', 'Masukkan benda satu per satu dengan pelan.', 'Amati apakah benda tenggelam ke dasar atau terapung, lalu lingkari hasilnya.', 'Keringkan semua benda setelah selesai.'],
      blok=[dict(t='tabel', judul='Tebak dan buktikan', sub='lingkari jawabanmu', pilihan=('tenggelam', 'terapung'),
                 rows=[('batu kecil', 'tenggelam'), ('daun kering', 'terapung'), ('paku', 'tenggelam'), ('gabus', 'terapung'), ('apel', 'terapung'),
                       ('kelereng', 'tenggelam'), ('tutup botol plastik', 'terapung'), ('koin', 'tenggelam')]),
            dict(t='pg', judul='Kesimpulan', tanya='Apel lebih besar daripada kelereng, tetapi apel terapung dan kelereng tenggelam. Jadi, ...',
                 opsi=['benda besar selalu tenggelam', 'tenggelam atau terapung tidak ditentukan oleh besar benda saja', 'benda kecil selalu terapung'], ans=1),
            ],
      tips='Biarkan anak menebak dulu, walaupun tebakannya salah. Membandingkan tebakan dengan hasil adalah inti percobaan. Apel memang terapung karena di dalamnya ada banyak rongga udara. Tutup botol plastik yang kecil biasanya terapung.',
      amati='Anak menulis tebakan sebelum mencoba dan bisa menjelaskan bahwa besar benda saja tidak menentukan tenggelam atau terapung.'),
 dict(code='I2', kind='BENDA', level='Kelas 3-4', title='Telur Terapung', sub='Air tawar dan air garam',
      tanya='Telur tenggelam di air biasa. Apa yang terjadi kalau airnya diberi banyak garam?',
      bahan=['1 butir telur ayam mentah yang masih segar', '2 gelas bening yang sama', 'air', 'garam dapur', 'sendok makan'],
      langkah=['Isi kedua gelas dengan air sama banyak. Gelas A hanya berisi air.', 'Masukkan garam ke gelas B sesendok demi sesendok sambil diaduk sampai larut. Mulai dengan 3 sendok.',
               'Masukkan telur pelan-pelan dengan sendok ke gelas A. Amati.', 'Pindahkan telur ke gelas B. Kalau masih tenggelam, angkat telur, tambah garam, aduk, lalu coba lagi.'],
      blok=[dict(t='tabel', judul='Tebak dan buktikan', pilihan=('tenggelam', 'terapung'), kepala='Gelas',
                 rows=[('Gelas A: air biasa', 'tenggelam'), ('Gelas B: air garam', 'terapung')]),
            dict(t='kotak', judul='Gambar hasilnya', sub='gambar letak telur di setiap gelas', tinggi=92, fn=two_glasses),
            dict(t='isian', judul='Kesimpulan', rows=[('Telur tenggelam di air', '.', 'tawar (biasa)'), ('Telur terapung di air', '.', 'garam')]),
            dict(t='pg', judul='Ayo berpikir', tanya='Di laut yang airnya sangat asin, orang mudah mengapung. Mengapa?',
                 opsi=['karena airnya hangat', 'karena air yang sangat asin membuat benda lebih mudah terapung', 'karena ada banyak ombak'], ans=1)],
      tips='Pakai telur segar, karena telur yang sudah lama bisa terapung walaupun di air biasa. Banyak garam yang dibutuhkan berbeda-beda, jadi tambahkan sedikit demi sedikit. Setelah percobaan, telur bisa dicuci dan tetap dimasak.',
      amati='Anak bisa menjelaskan bahwa air garam membuat telur terapung, dan menghubungkannya dengan laut yang sangat asin.'),
 dict(code='I3', kind='BENDA', level='Kelas 3', title='Larut atau Tidak Larut', sub='Mencampur benda dengan air',
      tanya='Kalau dicampur dengan air dan diaduk, benda apa saja yang larut, dan apa yang tidak larut?',
      bahan=['5 gelas bening berisi air', 'gula pasir', 'garam dapur', 'pasir', 'minyak goreng', 'tepung terigu', 'sendok', 'air hangat (disiapkan orang dewasa)'],
      langkah=['Masukkan satu sendok benda ke setiap gelas.', 'Aduk setiap gelas selama 10 hitungan.', 'Diamkan sebentar, lalu amati. Larut berarti benda tercampur rata dan tidak terlihat lagi.', 'Coba juga: masukkan satu sendok gula ke air dingin dan ke air hangat. Aduk bersamaan. Mana yang lebih cepat larut?'],
      blok=[dict(t='tabel', judul='Tebak dan buktikan', pilihan=('larut', 'tidak larut'),
                 rows=[('gula pasir', 'larut'), ('garam dapur', 'larut'), ('pasir', 'tidak larut'), ('minyak goreng', 'tidak larut'), ('tepung terigu', 'tidak larut')]),
            dict(t='pilih', judul='Gula di air dingin dan air hangat', pilihan=('air dingin', 'air hangat'),
                 rows=[('Gula lebih cepat larut di ...', 'air hangat')]),
            dict(t='bs', judul='Kesimpulan', rows=[('Gula yang larut masih ada di dalam air. Buktinya, airnya terasa manis.', True),
                                                 ('Minyak goreng bercampur rata dengan air.', False), ('Pasir mengendap di dasar gelas.', True)])],
      tips='Tepung terigu membuat air keruh, tetapi tidak larut. Kalau didiamkan lama, tepung akan mengendap. Minyak tidak larut dan mengapung di atas air. Air hangat cukup hangat suam-suam kuku, jangan air mendidih.',
      amati='Anak bisa membedakan larut (tercampur rata dan tidak terlihat) dengan sekadar keruh atau mengendap.'),
 dict(code='I4', kind='GAYA', level='Kelas 3-4', title='Daya Tarik Magnet', sub='Benda apa saja yang ditarik magnet?',
      tanya='Magnet bisa menarik benda tertentu. Benda apa saja yang ditarik magnet? Apakah semua logam ditarik magnet?',
      bahan=['magnet (misalnya magnet hiasan kulkas)', 'paku', 'peniti', 'klip kertas dari logam', 'pensil', 'penghapus', 'kertas', 'aluminium foil', 'tutup botol plastik'],
      langkah=['Tulis tebakanmu dulu.', 'Dekatkan magnet ke setiap benda. Jangan ditekan.', 'Amati apakah benda menempel atau tertarik ke magnet, lalu lingkari hasilnya.', 'Coba juga: letakkan klip di atas kertas, lalu gerakkan magnet di bawah kertas.'],
      blok=[dict(t='tabel', judul='Tebak dan buktikan', pilihan=('ditarik', 'tidak'),
                 rows=[('paku', 'ditarik'), ('peniti', 'ditarik'), ('klip kertas logam', 'ditarik'), ('pensil', 'tidak'), ('penghapus', 'tidak'),
                       ('kertas', 'tidak'), ('aluminium foil', 'tidak'), ('tutup botol plastik', 'tidak')]),
            dict(t='pg', judul='Kesimpulan', tanya='Benda yang ditarik magnet di percobaan ini terbuat dari ...', opsi=['besi atau baja', 'plastik', 'kayu'], ans=0),
            dict(t='bs', judul='Benar atau salah', rows=[('Semua benda logam ditarik magnet.', False), ('Klip di atas kertas ikut bergerak saat magnet digerakkan di bawah kertas.', True)])],
      tips='Paku, peniti, dan klip kertas terbuat dari besi atau baja, jadi ditarik magnet. Aluminium foil juga logam, tetapi tidak ditarik magnet. Ini bukti bahwa tidak semua logam ditarik magnet. Jauhkan magnet dari ponsel, kartu, dan layar.',
      amati='Anak tahu bahwa magnet menarik benda dari besi atau baja, dan bahwa tidak semua logam ditarik magnet.'),
 dict(code='I5', kind='ENERGI', level='Kelas 4', title='Bayangan', sub='Cahaya, benda, dan bayangan',
      tanya='Bagaimana bayangan terbentuk? Apa yang terjadi pada bayangan kalau benda didekatkan ke senter?',
      bahan=['senter', 'mainan kecil (boneka atau mobil-mobilan)', 'dinding polos atau kertas putih', 'buku', 'gelas kaca bening'],
      langkah=['Redupkan lampu ruangan. Arahkan senter ke dinding.', 'Letakkan mainan di antara senter dan dinding. Amati bayangannya.', 'Gerakkan mainan mendekati senter, lalu menjauhi senter. Amati besar bayangannya.', 'Ganti mainan dengan buku, lalu dengan gelas bening. Bandingkan bayangannya.'],
      blok=[dict(t='pilih', judul='Besar bayangan', pilihan=('besar', 'kecil'),
                 rows=[('Saat mainan dekat dengan senter, bayangannya ...', 'besar'), ('Saat mainan jauh dari senter (dekat dinding), bayangannya ...', 'kecil')]),
            dict(t='tabel', judul='Jenis benda', pilihan=('gelap', 'samar'), kolom=('Bayangannya',),
                 rows=[('mainan', 'gelap'), ('buku', 'gelap'), ('gelas kaca bening', 'samar')]),
            dict(t='isian', judul='Kesimpulan', rows=[('Bayangan terbentuk karena cahaya', 'oleh benda.', 'terhalang')]),
            dict(t='pg', judul='Ayo berpikir', tanya='Kapan bayanganmu paling pendek saat berdiri di bawah sinar matahari?', opsi=['pagi hari', 'siang hari', 'sore hari'], ans=1)],
      tips='Benda yang tidak tembus cahaya (mainan, buku) membuat bayangan gelap. Benda bening seperti gelas kaca meneruskan sebagian besar cahaya, jadi bayangannya samar. Ingatkan anak untuk tidak menatap langsung senter atau matahari.',
      amati='Anak bisa menjelaskan bahwa bayangan terjadi karena cahaya terhalang, dan bahwa jarak ke sumber cahaya mengubah besar bayangan.'),
 dict(code='I6', kind='BENDA', level='Kelas 4', title='Wujud Benda Berubah', sub='Mencair, membeku, menguap, dan mengembun',
      tanya='Air bisa berwujud padat, cair, dan gas. Bagaimana air berubah dari satu wujud ke wujud lain?',
      bahan=['es batu', 'piring', 'gelas berisi air dingin dan es', 'cetakan es dan freezer (lemari pembeku)', 'jam'],
      langkah=['Letakkan es batu di piring. Amati setiap 10 menit.', 'Isi cetakan es dengan air, masukkan ke freezer, lalu periksa besok pagi.', 'Amati bagian luar gelas berisi air dan es setelah beberapa menit.'],
      blok=[dict(t='kotak', judul='Peta perubahan wujud', sub='tulis: mencair, membeku, menguap, atau mengembun', tinggi=110, fn=wujud_diagram),
            dict(t='pilih', judul='Peristiwa sehari-hari', sub='lingkari nama perubahan wujudnya', pilihan=('mencair', 'membeku', 'menguap', 'mengembun'),
                 rows=[('Es batu di piring berubah menjadi air.', 'mencair'), ('Air di cetakan menjadi es di dalam freezer.', 'membeku'),
                       ('Baju basah yang dijemur menjadi kering.', 'menguap'), ('Bagian luar gelas berisi es menjadi basah.', 'mengembun'),
                       ('Cokelat di tangan yang hangat meleleh.', 'mencair'), ('Cermin kamar mandi berembun setelah mandi air hangat.', 'mengembun')])],
      tips='Bagian luar gelas berisi es menjadi basah bukan karena air merembes dari dalam, tetapi karena uap air di udara mengembun saat menyentuh gelas yang dingin. Ini sering membuat anak heran. Kaitkan dengan daur air: penguapan dan pengembunan juga terjadi di alam.',
      amati='Anak bisa menyebut empat perubahan wujud dan memberi contoh sehari-hari untuk masing-masing.'),
 dict(code='I7', kind='MAKHLUK HIDUP', level='Kelas 4-5', title='Tumbuhan Butuh Cahaya', sub='Kecambah di tempat terang dan gelap',
      tanya='Apa yang terjadi pada kecambah kalau tumbuh di tempat gelap? Apakah tumbuhan butuh cahaya?',
      bahan=['2 gelas plastik bekas', 'kapas', 'air', '10 biji kacang hijau', 'kardus atau lemari yang gelap', 'penggaris'],
      langkah=['Letakkan kapas basah di kedua gelas. Taruh 5 biji kacang hijau di setiap gelas.', 'Letakkan gelas A di dekat jendela yang terkena cahaya. Letakkan gelas B di dalam kardus tertutup.',
               'Siram kedua gelas dengan air sama banyak setiap hari agar kapas tetap lembap.', 'Setelah 7 hari, bandingkan warna dan tinggi kecambah.'],
      blok=[dict(t='tabel', judul='Hasil hari ke-7', pilihan=('hijau', 'pucat kekuningan'), kepala='Gelas', kolom=('Warna daun dan batang',),
                 rows=[('Gelas A: tempat terang', 'hijau'), ('Gelas B: tempat gelap', 'pucat kekuningan')]),
            dict(t='isian', judul='Tinggi kecambah', rows=[('Kecambah tertinggi di gelas A:', 'cm', None), ('Kecambah tertinggi di gelas B:', 'cm', None)], panjang=60),
            dict(t='pg', judul='Kesimpulan', tanya='Tumbuhan membutuhkan cahaya matahari untuk ...', opsi=['membuat makanannya sendiri', 'tidur', 'berpindah tempat'], ans=0),
            dict(t='bs', judul='Benar atau salah', rows=[('Tauge yang kita makan ditumbuhkan di tempat gelap, karena itu warnanya pucat.', True),
                                                       ('Tumbuhan di tempat gelap selalu tumbuh lebih pendek.', False)])],
      tips='Kecambah di tempat gelap biasanya pucat kekuningan, batangnya kurus, dan sering malah lebih panjang karena "mencari" cahaya. Di tempat terang, kecambah menjadi hijau karena membentuk zat hijau daun (klorofil) untuk membuat makanan. Proses membuat makanan dengan bantuan cahaya ini disebut fotosintesis.',
      amati='Anak membandingkan dua gelas yang hanya berbeda satu hal (cahaya) dan menarik kesimpulan dari perbedaan itu.'),
 dict(code='I8', kind='MAKHLUK HIDUP', level='Kelas 4-5', title='Rantai Makanan', sub='Siapa memakan siapa',
      tanya='Makhluk hidup saling membutuhkan makanan. Bagaimana urutan makan-dimakan di alam?',
      bahan=['lembar ini', 'pensil warna', 'pengamatan di kebun, sawah, atau taman (jika bisa)'],
      langkah=['Panah pada rantai makanan berarti "dimakan oleh". Contoh: padi \u2192 tikus artinya padi dimakan oleh tikus.', 'Tumbuhan membuat makanannya sendiri, jadi disebut produsen. Hewan disebut konsumen.', 'Lengkapi rantai di bawah. Pilih dari: tikus, katak, ikan kecil.'],
      blok=[dict(t='kotak', judul='Lengkapi rantai makanan', tinggi=120, fn=rantai),
            dict(t='pg', judul='Ayo berpikir', tanya='Kalau semua ular di sawah diburu sampai habis, apa yang mungkin terjadi?',
                 opsi=['tikus menjadi sangat banyak dan merusak padi', 'padi tumbuh lebih subur', 'elang menjadi lebih banyak'], ans=0),
            dict(t='bs', judul='Benar atau salah', rows=[('Pada rantai makanan nomor 1, padi adalah produsen.', True), ('Ular adalah produsen.', False)]),
            dict(t='kotak', judul='Buat rantai makananmu sendiri', fn=rantai_sendiri)],
      tips='Banyak anak membalik arah panah. Ingatkan bahwa panah menunjuk ke pemakan, seperti arah makanan berpindah. Soal ular menunjukkan pentingnya keseimbangan alam: ular dan elang membantu mengendalikan jumlah tikus di sawah.',
      amati='Anak menuliskan rantai dengan arah panah yang benar dan bisa menjelaskan akibat hilangnya satu makhluk hidup.'),
 dict(code='I9', kind='GAYA', level='Kelas 3-4', title='Gaya Dorong dan Tarik', sub='Gaya dan permukaan benda',
      tanya='Gaya adalah dorongan atau tarikan. Apa saja yang bisa dilakukan gaya? Mengapa mobil-mobilan lebih cepat berhenti di karpet?',
      bahan=['mobil-mobilan', 'lantai keramik', 'karpet atau keset', 'plastisin', 'bola', 'penggaris atau meteran'],
      langkah=['Dorong mobil-mobilan di lantai keramik dengan dorongan sekuat yang sama setiap kali.', 'Ukur seberapa jauh mobil berjalan.', 'Ulangi di atas karpet atau keset dengan dorongan yang sama.', 'Tekan plastisin dengan telapak tangan. Amati bentuknya.'],
      blok=[dict(t='pilih', judul='Dorong atau tarik?', pilihan=('dorong', 'tarik'),
                 rows=[('Mendorong troli belanja', 'dorong'), ('Menimba air dari sumur', 'tarik'), ('Menendang bola', 'dorong'), ('Membuka laci', 'tarik')]),
            dict(t='isian', judul='Hasil percobaan', rows=[('Jarak di lantai keramik:', 'cm', None), ('Jarak di karpet:', 'cm', None)], panjang=60),
            dict(t='pg', judul='Kesimpulan', tanya='Mobil-mobilan berhenti lebih cepat di karpet karena ...', opsi=['karpet lebih kasar sehingga gaya geseknya lebih besar', 'karpet lebih dingin', 'mobilnya lelah'], ans=0),
            dict(t='pilih', judul='Gaya dapat ...', pilihan=('bentuk', 'bergerak', 'arah'),
                 rows=[('Plastisin ditekan menjadi pipih. Gaya mengubah ...', 'bentuk'), ('Bola yang diam ditendang. Gaya membuat benda ...', 'bergerak'), ('Bola yang menggelinding ditendang ke samping. Gaya mengubah ...', 'arah')])],
      tips='Gaya gesek adalah gaya yang menghambat gerak benda saat dua permukaan bergesekan. Permukaan kasar seperti karpet membuat gaya gesek lebih besar daripada keramik yang licin. Supaya adil, dorongan harus sama kuat, misalnya mobil dilepas dari papan miring yang sama.',
      amati='Anak bisa menggolongkan dorong dan tarik, dan menjelaskan bahwa permukaan kasar membuat benda lebih cepat berhenti.'),
 dict(code='I10', kind='ENERGI', level='Kelas 4', title='Telepon Gelas dan Bunyi', sub='Bunyi berasal dari getaran',
      tanya='Bagaimana bunyi bisa terdengar? Bisakah bunyi merambat melalui benang?',
      bahan=['2 gelas plastik', 'benang kasur 3-5 meter', '2 klip kertas', 'karet gelang', 'beberapa gelas kaca berisi air berbeda banyaknya', 'sendok'],
      langkah=['Minta orang dewasa melubangi dasar kedua gelas plastik. Masukkan ujung benang, lalu ikat pada klip di dalam gelas.', 'Tarik benang sampai tegang. Satu orang berbicara pelan di gelas, satu orang mendengar.',
               'Ulangi saat benang kendur.', 'Petik karet gelang yang diregangkan. Ketuk pelan gelas-gelas kaca dengan sendok.'],
      blok=[dict(t='pilih', judul='Telepon gelas', pilihan=('jelas', 'tidak jelas'),
                 rows=[('Saat benang tegang, suara terdengar ...', 'jelas'), ('Saat benang kendur, suara terdengar ...', 'tidak jelas')]),
            dict(t='pilih', judul='Gelas berisi air', pilihan=('tinggi', 'rendah'), rows=[('Gelas yang airnya paling banyak, bunyinya paling ...', 'rendah')]),
            dict(t='isian', judul='Kesimpulan', rows=[('Bunyi dihasilkan oleh benda yang', '.', 'bergetar'), ('Pada telepon gelas, bunyi merambat melalui', '.', 'benang')]),
            dict(t='bs', judul='Benar atau salah', rows=[('Bunyi bisa merambat melalui benda padat, cair, dan gas.', True), ('Bunyi bisa merambat di ruang hampa udara.', False)])],
      tips='Saat karet gelang dipetik, getarannya terlihat dan bunyinya terdengar. Benang yang tegang meneruskan getaran dengan baik, benang yang kendur tidak. Pada gelas kaca yang diketuk, makin banyak air, makin rendah bunyinya. Ketuk pelan supaya gelas tidak pecah.',
      amati='Anak bisa menjelaskan bahwa bunyi berasal dari getaran dan bisa merambat melalui benda padat seperti benang.'),
]
for s in SHEETS: s['fn'] = sheet_fn

def cek():
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] in ('tabel', 'pilih'):
                for _, a in b['rows']: assert a in b['pilihan'], (s['code'], a)
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    # konsistensi dengan fakta yang disebut di tips
    i4 = dict(SHEETS[3]['blok'][0]['rows'])
    assert i4['aluminium foil'] == 'tidak' and i4['paku'] == 'ditarik'
    return True

def key_text(code):
    s = next(x for x in SHEETS if x['code'] == code)
    out = []
    for b in s['blok']:
        t = b['t']
        if t == 'tabel': out.append(b['judul'] + ': ' + ', '.join(f'{n} {a}' for n, a in b['rows']))
        elif t == 'pilih': out.append(b['judul'] + ': ' + ', '.join(a for _, a in b['rows']))
        elif t == 'pg': out.append(f"{b['judul']}: {LETTERS[b['ans']]}. {b['opsi'][b['ans']]}")
        elif t == 'bs': out.append(b['judul'] + ': ' + ', '.join('B' if v else 'S' for _, v in b['rows']))
        elif t == 'isian':
            vals = [a for _, _, a in b['rows'] if a]
            out.append(b['judul'] + ': ' + ('; '.join(vals) if vals else 'sesuai hasil anak'))
    if code == 'I2': out.insert(2, 'Gambar: telur di dasar gelas A, telur mengapung di gelas B')
    if code == 'I6': out.insert(0, 'Peta: padat ke cair mencair, cair ke padat membeku, cair ke gas menguap, gas ke cair mengembun')
    if code == 'I8': out.insert(0, 'Rantai: 1) tikus, 2) katak, 3) ikan kecil')
    return '. '.join(out) + '. Tebakan anak boleh berbeda; yang dinilai adalah hasil pengamatan.'

def build_cover(c):
    K.T = K.themes['BENDA']
    band = 320
    c.setFillColor(Color(0.09, 0.27, 0.36)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Percobaan Sains', 48, 'CB', white)
    text(c, M + 4, H - 160, 'Sederhana', 48, 'CB', white)
    text(c, M + 4, H - 192, 'Bertanya, menebak, mencoba, dan menyimpulkan', 16, 'C', white)
    text(c, M + 4, H - 218, '10 percobaan  \u00b7  kelas 3-5  \u00b7  barang di rumah  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.72, 0.90, 0.95))
    for k, nm in enumerate(['matahari', 'apel', 'daun', 'bola', 'ember', 'paku', 'lilin']):
        pic(c, nm, M + 40 + k * 76, H - band + 50, 46)
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 116
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Setiap lembar adalah satu percobaan: baca pertanyaan, siapkan alat, ikuti langkah, lalu catat hasilnya.<br/>'
            '2. Minta anak menulis <b>tebakan</b> sebelum mencoba. Tebakan yang salah tidak apa-apa, justru dari situ anak belajar.<br/>'
            '3. Semua alat dan bahan ada di rumah. Langkah yang memakai air hangat, gunting, atau lubang dikerjakan orang dewasa.<br/>'
            '4. Satu percobaan sekitar 20-30 menit. I7 butuh 7 hari pengamatan. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi mengikuti IPAS fase B dan C (kelas 3-6): sifat benda, perubahan wujud, magnet, cahaya, bunyi, gaya, tumbuhan, dan rantai makanan. '
            'Hasil di kunci adalah hasil yang terjadi bila langkah diikuti. Catatan untuk keadaan khusus (misalnya telur yang sudah lama) ada di tips setiap lembar.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Percobaan Sains Sederhana SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Percobaan-Sains-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
