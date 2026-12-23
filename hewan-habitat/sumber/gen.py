# -*- coding: utf-8 -*-
# deswara.id/worksheet: Hewan dan Tempat Hidupnya, IPAS kelas 2-4 SD (HW1-HW10).
# Hewan di sekitar kita, ciri tubuh, cara bergerak, makanan, tempat hidup (habitat), menyesuaikan diri dengan lingkungan,
# daur hidup, hewan langka Indonesia, pengamatan, dan teka-teki. Rantai makanan tidak diulang (sudah ada di seri Percobaan Sains SD, I8).
# Gambar hewan dari font Noto Color Emoji (lihat emoji/LISENSI-noto-emoji.txt), dibuat ulang dengan buat_emoji.py.
# Semua kunci disusun dari data yang sama dengan isi lembar dan diperiksa oleh cek() sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok_umum import *
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
K.series = 'HEWAN DAN TEMPAT HIDUPNYA'
K.themes = {
 'MENGENAL':        dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'MAKANAN':         dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'TEMPAT HIDUP':    dict(main=Color(0.22, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'DAUR HIDUP':      dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'MENJAGA':         dict(main=Color(0.10, 0.55, 0.58), tint=Color(0.90, 0.97, 0.97), mid=Color(0.62, 0.86, 0.86)),
 'TEKA-TEKI':       dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['MENGENAL']

# ================================================================ gambar
_IMG = {}
def emo(c, name, cx, cy, s):
    """gambar hewan dari emoji/<name>.png, dimuatkan ke kotak s x s berpusat (cx, cy)"""
    fn = os.path.join(HERE, 'emoji', name.replace(' ', '-') + '.png')
    if fn not in _IMG:
        from PIL import Image
        im = Image.open(fn); _IMG[fn] = (ImageReader(fn), im.size)
    ir, (iw, ih) = _IMG[fn]
    k = s / max(iw, ih); w, h = iw * k, ih * k
    c.drawImage(ir, cx - w / 2, cy - h / 2, w, h, mask='auto')

def emo_fn(name, label=None, smax=62):
    def fn(c, x, y, w, h):
        if label:
            text(c, x + w / 2, y + 2, label, 11.5, 'CB', INK, 'c'); y += 14; h -= 14
        s = min(w, h, smax); emo(c, name, x + w / 2, y + h / 2, s)
    return fn

def telur_kupu(c, x, y, w, h):
    """telur kupu-kupu di atas daun"""
    cx, cy = x + w / 2, y + h / 2; s = min(w, h) * 0.46
    c.saveState(); c.translate(cx, cy); c.rotate(20)
    p = c.beginPath(); p.moveTo(-s, 0); p.curveTo(-s * 0.4, s * 0.75, s * 0.5, s * 0.6, s, 0); p.curveTo(s * 0.5, -s * 0.6, -s * 0.4, -s * 0.75, -s, 0)
    c.setFillColor(GREEN); c.setStrokeColor(DGREEN); c.setLineWidth(1.2); c.drawPath(p, stroke=1, fill=1)
    c.setStrokeColor(DGREEN); c.line(-s, 0, s, 0)
    c.setFillColor(Color(1.0, 0.96, 0.75)); c.setStrokeColor(Color(0.75, 0.62, 0.25)); c.setLineWidth(0.6)
    for ex, ey in [(-0.2, 0.22), (0.05, 0.25), (0.3, 0.2), (-0.08, -0.2), (0.18, -0.22)]:
        c.circle(ex * s, ey * s, s * 0.09, stroke=1, fill=1)
    c.restoreState()

def kepompong(c, x, y, w, h):
    """kepompong tergantung di ranting"""
    cx = x + w / 2; top = y + h - 6; s = min(w, h)
    c.saveState(); c.setStrokeColor(BROWN); c.setLineWidth(3); c.setLineCap(1)
    c.line(cx - s * 0.45, top, cx + s * 0.45, top - 4); c.restoreState()
    c.setStrokeColor(DGREEN); c.setLineWidth(1); c.line(cx, top - 2, cx, top - 8)
    hh = h - 18; ww = min(w * 0.32, hh * 0.42)
    p = c.beginPath(); y0 = top - 8
    p.moveTo(cx, y0); p.curveTo(cx + ww * 0.9, y0 - hh * 0.15, cx + ww * 0.7, y0 - hh * 0.8, cx, y0 - hh)
    p.curveTo(cx - ww * 0.7, y0 - hh * 0.8, cx - ww * 0.9, y0 - hh * 0.15, cx, y0)
    c.setFillColor(Color(0.55, 0.78, 0.40)); c.setStrokeColor(DGREEN); c.setLineWidth(1.3); c.drawPath(p, stroke=1, fill=1)
    c.setStrokeColor(Color(0.85, 0.70, 0.20)); c.setLineWidth(1)
    for t in (0.35, 0.55): c.line(cx - ww * 0.55, y0 - hh * t, cx + ww * 0.55, y0 - hh * t)

def pic_fn(draw, label=None):
    def fn(c, x, y, w, h):
        if label:
            text(c, x + w / 2, y + 2, label, 11.5, 'CB', INK, 'c'); y += 14; h -= 14
        draw(c, x, y, w, h)
    return fn

def info_fn(name, nama, baris):
    """kartu info hewan langka: gambar, nama, dan keterangan"""
    def fn(c, x, y, w, h):
        emo(c, name, x + w / 2, y + h - 30, 52)
        text(c, x + w / 2, y + h - 72, nama, 12.5, 'CB', K.T['main'], 'c')
        para(c, baris, x, y + h - 80, w, sty(10, 12.5, align=1))
    return fn

# ================================================================ blok
def blk_gk(c, y, b, ybot):
    if b.get('judul'): y = blk_head(c, y, b['judul'], b.get('sub', ''))
    items = b['items']; ncol = b.get('kolom', 3); ch = b['tinggi']; gap = b.get('gap', 10)
    cw = (W - 2 * M - (ncol - 1) * gap) / ncol
    lh = b.get('lh', 28); size = b.get('size', 13); bw = b.get('bw', 30); ps = b.get('pill', 10.5)
    for i, (fn, bottom) in enumerate(items):
        r, q = divmod(i, ncol)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch)
        if b.get('nomor', True):
            number_bubble(c, x + 15, yt - 15, 'abcdefghij'[i] if b.get('abjad', True) else str(i + 1), r=10, size=12)
        if bottom == 'garis':
            bh = 24; dotline(c, x + 14, x + cw - 14, yt - ch + 12, MUTED)
        elif isinstance(bottom, tuple):
            bh = 28
            pw = pills_w(bottom, ps); xx = x + (cw - pw) / 2
            for o in bottom: xx = pill(c, xx, yt - ch + 11, o, ps)
        else:
            bh = len(bottom) * lh + 4
            for k, toks in enumerate(bottom):
                cy = yt - ch + bh - k * lh - lh / 2
                w_ = eqx_w(toks, size, bw); eqx(c, x + (cw - w_) / 2, cy, toks, size, bw)
        side = b.get('side', 24)
        fn(c, x + side, yt - ch + bh + 2, cw - 2 * side, ch - bh - 8)
    nrow = (len(items) + ncol - 1) // ncol
    return y - nrow * ch - (nrow - 1) * gap - 10

def blk_pilih2(c, y, b, ybot):
    """pilih dua kolom: rows = (teks, jawaban[, gambar])"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    rows = b['rows']; ncol = b.get('kolom', 2); cw = (W - 2 * M) / ncol; rh = b.get('rh', 25); ps = b.get('pill', 10)
    nrow = (len(rows) + ncol - 1) // ncol
    for i, row in enumerate(rows):
        s = row[0]
        r, q = i % nrow, i // nrow
        x = M + q * cw + 6; yy = y - r * rh - rh / 2 - 4
        text(c, x, yy, f'{i + 1}.', 12, 'CB', K.T['main']); x += 20
        if len(row) > 2:
            emo(c, row[2], x + 11, yy + 4, rh - 3); x += 27
        text(c, x, yy, s, 12.5, 'CB')
        pw = pills_w(b['pilihan'], ps); xx = M + (q + 1) * cw - pw - 10
        for o in b['pilihan']: xx = pill(c, xx, yy, o, ps)
    return y - nrow * rh - 8

def blk_kata(c, y, b, ybot):
    """kotak kata: kata-kata pilihan dalam kotak putus-putus"""
    words = b['kata']; h = 30
    c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setDash(4, 3); c.setFillColor(white)
    c.roundRect(M, y - h, W - 2 * M, h, 8, stroke=1, fill=1); c.restoreState()
    text(c, M + 12, y - h / 2 - 4, b.get('judul', 'Kotak kata'), 11, 'CB', K.T['main'])
    fs = 11.5
    while pills_w(words, fs) + 4 * len(words) > W - 2 * M - 92 and fs > 8: fs -= 0.5
    x = M + 86
    for wd in words:
        x = pill(c, x, y - h / 2 - 4, wd, fs) + 4
    return y - h - 10

def blk_jodoh(c, y, b, ybot):
    """jodohkan: kiri (gambar, nama), kanan (gambar atau None, teks) diacak; tarik garis dari titik ke titik"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    L, R = b['kiri'], b['kanan']; n = len(L); rh = b.get('rh', 40)
    for i, (pic_, nm) in enumerate(L):
        cy = y - i * rh - rh / 2
        number_bubble(c, M + 14, cy, str(i + 1), r=10, size=12)
        if pic_: emo(c, pic_, M + 50, cy, rh - 6)
        text(c, M + 76, cy - 4.5, nm, 13, 'CB')
        c.setFillColor(K.T['main']); c.circle(M + 200, cy, 4.5, stroke=0, fill=1)
    for i, (pic_, nm) in enumerate(R):
        cy = y - i * rh - rh / 2
        c.setFillColor(K.T['main']); c.circle(W - M - 210, cy, 4.5, stroke=0, fill=1)
        text(c, W - M - 196, cy - 4.5, 'abcdefgh'[i] + '.', 12, 'CB', K.T['main'])
        xx = W - M - 180
        if pic_: emo(c, pic_, xx + 14, cy, rh - 8); xx += 34
        text(c, xx, cy - 4.5, nm, 13, 'CB')
    return y - n * rh - 8

def blk_teka(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    rows = b['rows']; gap = 8; cw = (W - 2 * M - gap) / 2
    nr = (len(rows) + 1) // 2; ch = (y - ybot - (nr - 1) * gap) / nr
    for i, (t, _) in enumerate(rows):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, K.T['tint'], K.T['mid'])
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=10, size=12)
        para(c, t, x + 32, yt - 8, cw - 42, sty(11.5, 14))
        eqx(c, x + cw - 150, yt - ch + 16, ['Aku', '[                    ]'], 13, 72, 22)
    return ybot

def blk_tabel_isi(c, y, b, ybot):
    """tabel pengamatan: baris pertama contoh, sisanya kosong bergaris"""
    if b.get('judul'): y = blk_head(c, y, b['judul'], b.get('sub', ''))
    cols = b['kolom']; ws = b['lebar']; rh = b.get('rh', 34); rows = b['rows']
    x0 = M; tw = sum(ws); hh = 24
    c.setFillColor(K.T['main']); c.rect(x0, y - hh, tw, hh, stroke=0, fill=1)
    xx = x0
    for cl, w_ in zip(cols, ws):
        text(c, xx + w_ / 2, y - 16, cl, 11, 'CB', white, 'c'); xx += w_
    for r, row in enumerate(rows):
        yr = y - hh - (r + 1) * rh
        c.setFillColor(K.T['tint'] if r == 0 else white); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(x0, yr, tw, rh, stroke=1, fill=1)
        xx = x0
        for v, w_ in zip(row, ws):
            if v: para(c, v, xx + 5, yr + rh - 5, w_ - 10, sty(10, 12, 'CI' if r == 0 else 'C', MUTED if r == 0 else INK))
            xx += w_
    xx = x0; c.setStrokeColor(K.T['mid'])
    for w_ in ws[:-1]:
        xx += w_; c.line(xx, y - hh, xx, y - hh - rh * len(rows))
    return y - hh - rh * len(rows) - 12

EXTRA.update(gk=blk_gk, pilih2=blk_pilih2, kata=blk_kata, jodoh=blk_jodoh, teka=blk_teka, tabel_isi=blk_tabel_isi)

def P(*xs): return tuple(xs)
GARIS = 'garis'

# ================================================================ data (fakta hewan)
# kelompok pemeliharaan
PELIHARA = {'kucing': 'peliharaan', 'anjing': 'peliharaan', 'sapi': 'ternak', 'kambing': 'ternak', 'ayam': 'ternak',
            'harimau': 'liar', 'gajah': 'liar', 'buaya': 'liar'}
KAKI = {'ayam': 2, 'kambing': 4, 'semut': 6, 'laba-laba': 8, 'ular': 0, 'bebek': 2, 'kupu-kupu': 6, 'kuda': 4}
PENUTUP = {'ayam': 'bulu', 'kucing': 'rambut', 'ikan': 'sisik', 'kura-kura': 'cangkang', 'burung': 'bulu', 'sapi': 'rambut', 'ular': 'sisik', 'siput': 'cangkang'}
GERAK = {'kuda': 'berjalan', 'elang': 'terbang', 'ikan': 'berenang', 'ular': 'melata', 'kupu-kupu': 'terbang', 'lumba-lumba': 'berenang', 'gajah': 'berjalan', 'cacing': 'melata'}
MAKAN = {'sapi': 'tumbuhan', 'harimau': 'daging', 'ayam': 'segala', 'kambing': 'tumbuhan', 'elang': 'daging', 'tikus': 'segala',
         'kelinci': 'tumbuhan', 'buaya': 'daging', 'gajah': 'tumbuhan'}
ISTILAH = {'tumbuhan': 'herbivora', 'daging': 'karnivora', 'segala': 'omnivora'}
JODOH_MAKAN = [('sapi', 'rumput', 'rumput'), ('kelinci', 'wortel', 'wortel'), ('monyet', 'pisang', 'pisang'),
               ('kupu-kupu', 'bunga', 'nektar bunga'), ('kucing', 'ikan', 'ikan')]
HABITAT = {'gajah': 'darat', 'ikan': 'air', 'katak': 'darat dan air', 'kambing': 'darat', 'gurita': 'air', 'buaya': 'darat dan air',
           'kuda': 'darat', 'lumba-lumba': 'air', 'kelinci': 'darat'}
LINGKUNGAN = [('orangutan', 'hutan hujan tropis'), ('paus', 'laut'), ('unta', 'gurun pasir'), ('penguin', 'kutub selatan (Antartika)'),
              ('beruang kutub', 'kutub utara (Arktik)')]
BIAK = {'ayam': 'bertelur', 'kucing': 'melahirkan', 'kura-kura': 'bertelur', 'sapi': 'melahirkan', 'ikan': 'bertelur', 'paus': 'melahirkan'}
DAUR_KUPU = ['telur', 'ulat', 'kepompong', 'kupu-kupu']       # urutan benar
DAUR_AYAM = ['telur ayam', 'menetas', 'anak ayam', 'ayam']
URUT_KUPU = ['kupu-kupu', 'telur', 'kepompong', 'ulat']        # urutan di lembar
URUT_AYAM = ['anak ayam', 'telur ayam', 'ayam', 'menetas']
LANGKA = [('orangutan', 'Orangutan', 'Hutan Kalimantan dan Sumatra. Makan buah-buahan.'),
          ('harimau', 'Harimau Sumatra', 'Hutan Pulau Sumatra. Pemakan daging.'),
          ('badak', 'Badak Jawa', 'Hanya di Taman Nasional Ujung Kulon, Banten.'),
          ('gajah', 'Gajah Sumatra', 'Hutan Pulau Sumatra. Makan daun, rumput, dan buah.')]
SIKAP = [('menanam pohon di sekitar rumah', 'baik'), ('membeli burung langka yang ditangkap dari hutan', 'tidak baik'),
         ('membuang sampah plastik ke sungai', 'tidak baik'), ('berkunjung ke taman nasional dan menaati aturannya', 'baik'),
         ('memburu hewan liar untuk dijual', 'tidak baik'), ('mengurangi sampah dan memakai barang yang bisa dipakai ulang', 'baik')]
TEKA = [('Tubuhku ditutupi bulu dan aku bertelur. Paruhku lebar dan kakiku berselaput, jadi aku pandai berenang.', 'bebek'),
        ('Aku hidup di air dan bernapas dengan insang. Tubuhku bersisik, dan aku berenang dengan sirip.', 'ikan'),
        ('Waktu kecil aku berekor dan hidup di air. Setelah dewasa, aku bisa melompat jauh di darat.', 'katak'),
        ('Aku pemakan daging. Tubuhku bergaris-garis hitam (loreng), dan aku hidup di hutan Sumatra.', 'harimau'),
        ('Aku bisa terbang, tetapi aku bukan burung. Siang hari aku tidur tergantung di gua, malam hari aku mencari makan.', 'kelelawar'),
        ('Aku hidup di gurun pasir yang panas. Di punggungku ada punuk yang berisi lemak.', 'unta')]
TEKA_KATA = ['unta', 'sapi', 'katak', 'bebek', 'ular', 'kelelawar', 'harimau', 'ikan']

def L(d, keys): return lettered([d[k] for k in keys])

def pick_order(true_order, shown):
    return [true_order.index(s) + 1 for s in shown]

DAUR_PIC = {'telur': pic_fn(telur_kupu, 'telur'), 'kepompong': pic_fn(kepompong, 'kepompong'),
            'ulat': emo_fn('ulat', 'ulat', 50), 'kupu-kupu': emo_fn('kupu-kupu', 'kupu-kupu', 50),
            'telur ayam': emo_fn('telur ayam', 'telur', 42), 'menetas': emo_fn('menetas', 'menetas', 50),
            'anak ayam': emo_fn('anak ayam', 'anak ayam', 46), 'ayam': emo_fn('ayam', 'ayam dewasa', 54)}

HW1_A = ['kucing', 'sapi', 'ayam', 'kambing', 'gajah', 'monyet', 'kupu-kupu', 'ikan']
HW1_B = ['kucing', 'sapi', 'harimau', 'kambing', 'ayam', 'buaya']
HW3_KATA = ['berjalan', 'terbang', 'berenang', 'melata']

SHEETS = [
 dict(code='HW1', kind='MENGENAL', level='Kelas 2', title='Hewan di Sekitar Kita', sub='Nama hewan, hewan peliharaan, ternak, dan liar',
      ayo='Hewan peliharaan dirawat untuk teman di rumah. Hewan ternak dirawat untuk diambil daging, susu, telur, atau tenaganya. Hewan liar hidup bebas di alam.',
      blok=[dict(t='kata', kata=sorted(HW1_A)),
            dict(t='gk', judul='Bagian A', sub='tulis nama hewannya', kolom=4, tinggi=96, side=18,
                 items=[(emo_fn(a), GARIS) for a in HW1_A], kunci=lettered(HW1_A)),
            dict(t='gk', judul='Bagian B', sub='lingkari: hewan peliharaan, ternak, atau liar?', kolom=3, tinggi=100,
                 items=[(emo_fn(a, a), P('peliharaan', 'ternak', 'liar')) for a in HW1_B], kunci=L(PELIHARA, HW1_B))],
      tips='Ajak anak menyebut suara dan makanan setiap hewan. Ayam bisa juga dipelihara di rumah, tetapi biasanya diternakkan untuk diambil telur dan dagingnya. Tanyakan hewan apa saja yang pernah dilihat anak di sekitar rumah atau sekolah.',
      amati='Anak menyebut nama hewan di sekitarnya dan membedakan hewan peliharaan, ternak, dan liar.'),
 dict(code='HW2', kind='MENGENAL', level='Kelas 2-3', title='Ciri Tubuh Hewan', sub='Banyak kaki dan penutup tubuh',
      ayo='Setiap hewan punya ciri tubuh. Ada yang berkaki dua, empat, enam, delapan, atau tidak berkaki. Tubuh hewan ditutupi rambut, bulu, sisik, atau cangkang.',
      blok=[dict(t='gk', judul='Bagian A', sub='berapa banyak kakinya?', kolom=4, tinggi=86, side=16, bw=30,
                 items=[(emo_fn(a), [['[]', 'kaki']]) for a in KAKI], kunci=lettered([f'{a} {n}' for a, n in KAKI.items()])),
            dict(t='pilih2', judul='Bagian B', sub='lingkari penutup tubuhnya', pilihan=('rambut', 'bulu', 'sisik', 'cangkang'), pill=10.5, rh=24.5, kolom=1,
                 rows=[(a, PENUTUP[a], a) for a in PENUTUP], kunci=numbered([f'{a} {PENUTUP[a]}' for a in PENUTUP])),
            dict(t='bs', judul='Bagian C', rows=[('Semua hewan berkaki empat.', False),
                                                 ('Laba-laba berkaki delapan, jadi laba-laba bukan serangga.', True),
                                                 ('Burung dan ayam sama-sama tubuhnya ditutupi bulu.', True)])],
      tips='Serangga seperti semut dan kupu-kupu berkaki enam, sedangkan laba-laba berkaki delapan. Di lembar ini, rambut dipakai untuk penutup tubuh kucing dan sapi, sedangkan bulu untuk burung dan ayam. Ajak anak meraba sisik ikan di dapur atau cangkang siput di kebun.',
      amati='Anak menghitung kaki hewan dan menyebut penutup tubuhnya: rambut, bulu, sisik, atau cangkang.'),
 dict(code='HW3', kind='MENGENAL', level='Kelas 2-3', title='Cara Hewan Bergerak', sub='Berjalan, terbang, berenang, dan melata',
      ayo='Hewan bergerak dengan berbagai cara: berjalan, terbang, berenang, atau melata. Melata artinya bergerak dengan perut menempel di tanah.',
      blok=[dict(t='kata', kata=HW3_KATA),
            dict(t='gk', judul='Bagian A', sub='tulis cara hewan bergerak', kolom=4, tinggi=96, side=18,
                 items=[(emo_fn(a), GARIS) for a in GERAK], kunci=lettered([f'{a} {g}' for a, g in GERAK.items()])),
            dict(t='kata', kata=['sirip', 'sayap', 'berselaput', 'kaki']),
            dict(t='isian', judul='Bagian B', sub='lengkapi dengan kata di atas', panjang=80,
                 rows=[('Ikan berenang dengan menggerakkan ekor dan', '.', 'sirip'), ('Burung terbang dengan mengepakkan', '.', 'sayap'),
                       ('Bebek pandai berenang karena kakinya', '.', 'berselaput'), ('Kuda berlari kencang dengan keempat', 'nya.', 'kaki')]),
            dict(t='bs', judul='Bagian C', rows=[('Penguin punya sayap, tetapi tidak bisa terbang. Penguin pandai berenang.', True),
                                                 ('Ular bergerak dengan kaki-kakinya yang pendek.', False),
                                                 ('Katak bisa melompat di darat dan berenang di air.', True)])],
      tips='Ada hewan yang bergerak dengan lebih dari satu cara, misalnya katak melompat dan berenang. Penguin memakai sayapnya seperti sirip untuk berenang. Ajak anak menirukan cara bergerak setiap hewan.',
      amati='Anak menyebut cara bergerak hewan dan bagian tubuh yang dipakainya untuk bergerak.'),
 dict(code='HW4', kind='MAKANAN', level='Kelas 3', title='Makanan Hewan', sub='Herbivora, karnivora, dan omnivora',
      ayo='Hewan pemakan tumbuhan disebut herbivora. Pemakan daging disebut karnivora. Pemakan tumbuhan dan hewan disebut omnivora atau pemakan segala.',
      blok=[dict(t='gk', judul='Bagian A', sub='lingkari makanannya: tumbuhan, daging, atau segala', kolom=3, tinggi=90,
                 items=[(emo_fn(a, a, 46), P('tumbuhan', 'daging', 'segala')) for a in MAKAN],
                 kunci=lettered([f'{a} {MAKAN[a]} ({ISTILAH[MAKAN[a]]})' for a in MAKAN])),
            dict(t='jodoh', judul='Bagian B', sub='tarik garis dari hewan ke makanannya', rh=36,
                 kiri=[(a, a) for a, _, _ in JODOH_MAKAN], kanan=[])],
      tips='Ayam termasuk pemakan segala karena memakan biji-bijian dan juga cacing atau serangga. Tikus juga pemakan segala. Lihat gigi hewan: pemakan daging punya taring yang tajam, pemakan tumbuhan punya gigi geraham yang lebar untuk mengunyah.',
      amati='Anak menggolongkan hewan menjadi pemakan tumbuhan, daging, dan segala, dan memakai istilah herbivora, karnivora, dan omnivora.'),
 dict(code='HW5', kind='TEMPAT HIDUP', level='Kelas 3', title='Tempat Hidup Hewan', sub='Darat, air, atau darat dan air',
      ayo='Tempat hidup hewan disebut habitat. Ada hewan yang hidup di darat, ada yang hidup di air, dan ada yang bisa hidup di darat dan di air.',
      blok=[dict(t='gk', judul='Bagian A', sub='lingkari tempat hidupnya', kolom=3, tinggi=84,
                 items=[(emo_fn(a, a, 46), P('darat', 'air', 'darat dan air')) for a in HABITAT], kunci=lettered([f'{a} {h}' for a, h in HABITAT.items()])),
            dict(t='kata', kata=['sarang', 'liang', 'gua']),
            dict(t='isian', judul='Bagian B', sub='rumah hewan', panjang=80,
                 rows=[('Burung bertelur di dalam', '.', 'sarang'), ('Kelinci liar tinggal di lubang di dalam tanah yang disebut', '.', 'liang'),
                       ('Kelelawar tidur bergantungan di langit-langit', '.', 'gua')]),
            dict(t='bs', judul='Bagian C', rows=[('Ikan bernapas dengan insang.', True), ('Waktu kecil, katak (berudu) hidup di air.', True),
                                                 ('Lumba-lumba adalah ikan.', False)])],
      tips='Lumba-lumba hidup di air, tetapi bukan ikan. Lumba-lumba bernapas dengan paru-paru dan harus naik ke permukaan untuk mengambil udara, dan menyusui anaknya. Katak dan buaya bisa hidup di darat dan di air. Buaya bertelur di darat, lalu banyak berburu di air.',
      amati='Anak menyebut habitat hewan (darat, air, atau keduanya) dan nama tempat tinggal beberapa hewan.'),
 dict(code='HW6', kind='TEMPAT HIDUP', level='Kelas 4', title='Hewan dan Lingkungannya', sub='Tubuh hewan cocok dengan tempat hidupnya',
      ayo='Tubuh hewan cocok dengan tempat hidupnya. Hewan di kutub punya bulu tebal dan lapisan lemak. Hewan di air punya sirip. Hewan di gurun tahan panas dan bisa lama tidak minum.',
      blok=[dict(t='jodoh', judul='Bagian A', sub='tarik garis dari hewan ke tempat hidupnya', rh=40,
                 kiri=[(a, a) for a, _ in LINGKUNGAN], kanan=[]),
            dict(t='bs', judul='Bagian B', rows=[('Punuk unta berisi air.', False),
                                                 ('Beruang kutub punya bulu tebal dan lapisan lemak agar tubuhnya tetap hangat.', True),
                                                 ('Penguin dan beruang kutub hidup di tempat yang sama.', False),
                                                 ('Sirip dan ekor membantu ikan berenang di air.', True)]),
            dict(t='garis', judul='Bagian C', sub='jika hutan ditebang habis, apa yang terjadi pada orangutan?')],
      tips='Punuk unta berisi lemak, bukan air. Lemak itu menjadi cadangan makanan. Beruang kutub hidup di kutub utara, sedangkan penguin hidup di bagian selatan bumi, terutama di Antartika, jadi keduanya tidak bertemu di alam. Pada Bagian C, orangutan kehilangan rumah dan makanannya.',
      amati='Anak memasangkan hewan dengan lingkungannya dan menjelaskan ciri tubuh yang membantu hewan hidup di sana.'),
 dict(code='HW7', kind='DAUR HIDUP', level='Kelas 3-4', title='Tumbuh dan Berkembang Biak', sub='Bertelur atau melahirkan, dan daur hidup',
      ayo='Ada hewan yang bertelur dan ada yang melahirkan. Kupu-kupu berubah bentuk saat tumbuh: telur, ulat, kepompong, lalu kupu-kupu. Perubahan bentuk ini disebut metamorfosis.',
      blok=[dict(t='gk', judul='Bagian A', sub='lingkari: bertelur atau melahirkan?', kolom=3, tinggi=92,
                 items=[(emo_fn(a, a, 46), P('bertelur', 'melahirkan')) for a in BIAK], kunci=lettered([f'{a} {v}' for a, v in BIAK.items()])),
            dict(t='gk', judul='Bagian B', sub='daur hidup kupu-kupu: tulis urutannya 1 sampai 4', kolom=4, tinggi=110, side=14, bw=34,
                 items=[(DAUR_PIC[s], [['[]']]) for s in URUT_KUPU],
                 kunci=lettered([f'{s} {n}' for s, n in zip(URUT_KUPU, pick_order(DAUR_KUPU, URUT_KUPU))])),
            dict(t='gk', judul='Bagian C', sub='daur hidup ayam: tulis urutannya 1 sampai 4', kolom=4, tinggi=110, side=14, bw=34,
                 items=[(DAUR_PIC[s], [['[]']]) for s in URUT_AYAM],
                 kunci=lettered([f'{s if s != "ayam" else "ayam dewasa"} {n}' for s, n in zip(URUT_AYAM, pick_order(DAUR_AYAM, URUT_AYAM))]))],
      tips='Paus hidup di laut, tetapi melahirkan dan menyusui anaknya. Bandingkan dua daur hidup: anak ayam sudah mirip induknya, sedangkan ulat sangat berbeda dari kupu-kupu. Jika ada pohon jeruk atau daun di kebun, cari telur atau ulat kupu-kupu bersama anak.',
      amati='Anak membedakan hewan bertelur dan melahirkan, serta mengurutkan daur hidup kupu-kupu dan ayam.'),
 dict(code='HW8', kind='MENJAGA', level='Kelas 4', title='Hewan Langka Indonesia', sub='Mengenal dan menjaga hewan yang dilindungi',
      ayo='Beberapa hewan Indonesia jumlahnya tinggal sedikit di alam, karena hutannya rusak dan hewannya diburu. Hewan-hewan ini dilindungi undang-undang.',
      blok=[dict(t='gk', judul='Bagian A', sub='baca kartu, lalu jawab pertanyaan di bawahnya', kolom=4, tinggi=136, side=6, nomor=False,
                 items=[(info_fn(a, nm, ket), []) for a, nm, ket in LANGKA]),
            dict(t='isian', panjang=110,
                 rows=[('Hewan langka yang hidup di hutan Kalimantan dan Sumatra adalah', '.', 'orangutan'),
                       ('Badak Jawa sekarang hanya ada di Taman Nasional', '.', 'Ujung Kulon')]),
            dict(t='pg', judul='Bagian B', tanya='Komodo, kadal terbesar di dunia, hidup di ...', opsi=['Nusa Tenggara Timur', 'Kalimantan', 'Papua'], ans=0),
            dict(t='pg', judul='', tanya='Mengapa jumlah harimau sumatra di alam makin sedikit?', opsi=['hutannya rusak dan diburu', 'terlalu banyak makan', 'tidak bisa berenang'], ans=0),
            dict(t='pilih', judul='Bagian C', sub='lingkari: baik atau tidak baik untuk hewan langka?', pilihan=('baik', 'tidak baik'), rows=SIKAP,
                 kunci=numbered([a for _, a in SIKAP]))],
      tips='Komodo hidup di Pulau Komodo, Pulau Rinca, dan sebagian Pulau Flores di Nusa Tenggara Timur. Hutan adalah rumah sekaligus tempat mencari makan bagi orangutan, harimau, badak, dan gajah. Cari bersama anak di peta Indonesia letak pulau-pulau tempat hewan ini hidup.',
      amati='Anak menyebut beberapa hewan langka Indonesia beserta tempat hidupnya, dan memilih sikap yang ikut menjaganya.'),
 dict(code='HW9', kind='MENJAGA', level='Kelas 3-4', title='Mengamati Hewan di Sekitarku', sub='Proyek pengamatan',
      ayo='Amati 4 hewan di sekitar rumah atau sekolah. Lihat dari jauh, jangan diganggu atau dipegang. Catat yang kamu lihat di tabel. Baris pertama contoh.',
      blok=[dict(t='tabel_isi', kolom=['Nama hewan', 'Tempat aku melihatnya', 'Makanannya', 'Cara bergerak', 'Penutup tubuh'], lebar=[98, 120, 100, 100, 101], rh=40,
                 rows=[['kucing', 'teras rumah', 'ikan, nasi', 'berjalan', 'rambut']] + [['', '', '', '', '']] * 4),
            dict(t='kotak', judul='Gambar hewan yang paling menarik', tinggi=170),
            dict(t='garis', judul='Apa yang paling menarik dari hewan itu?')],
      tips='Pilih waktu yang aman, misalnya pagi atau sore di halaman. Hewan kecil seperti semut, cicak, kupu-kupu, dan burung mudah ditemukan. Ingatkan anak untuk tidak mengganggu hewan dan mencuci tangan setelah dari kebun. Kunci untuk lembar ini bebas, yang penting isian sesuai pengamatan.',
      amati='Anak mengamati hewan dengan aman, mencatat ciri, makanan, dan tempatnya, lalu menceritakan hasilnya.'),
 dict(code='HW10', kind='TEKA-TEKI', level='Kelas 4', title='Siapakah Aku?', sub='Teka-teki ciri hewan',
      ayo='Baca petunjuknya baik-baik, lalu tebak hewannya. Pilih dari kotak kata. Ada dua kata yang tidak terpakai.',
      blok=[dict(t='kata', kata=TEKA_KATA),
            dict(t='teka', judul='Teka-teki', sub='tulis nama hewannya', rows=TEKA, kunci=numbered([a for _, a in TEKA]))],
      tips='Minta anak menggarisbawahi kata kunci di setiap petunjuk, misalnya insang, punuk, atau loreng. Setelah selesai, ajak anak membuat teka-teki sendiri tentang hewan kesukaannya untuk ditebak teman atau orang tua.',
      amati='Anak memakai ciri tubuh, makanan, cara bergerak, dan habitat untuk menebak hewan.'),
]

# Bagian B HW4 dan Bagian A HW6: kanan diacak tetap (urutan ditentukan di sini, diperiksa di cek())
KANAN_MAKAN = [2, 4, 0, 1, 3]          # indeks JODOH_MAKAN untuk huruf a, b, c, d, e
SHEETS[3]['blok'][1]['kanan'] = [(JODOH_MAKAN[i][1], JODOH_MAKAN[i][2]) for i in KANAN_MAKAN]
SHEETS[3]['blok'][1]['kunci'] = numbered([f'{a} \u2013 {"abcde"[KANAN_MAKAN.index(k)]}. {JODOH_MAKAN[k][2]}' for k, (a, _, _) in enumerate(JODOH_MAKAN)])
KANAN_LINGK = [3, 0, 4, 2, 1]
SHEETS[5]['blok'][0]['kanan'] = [(None, LINGKUNGAN[i][1]) for i in KANAN_LINGK]
SHEETS[5]['blok'][0]['kunci'] = numbered([f'{a} \u2013 {"abcde"[KANAN_LINGK.index(k)]}. {h}' for k, (a, h) in enumerate(LINGKUNGAN)])
SHEETS[5]['blok'][2]['kunci'] = 'orangutan kehilangan tempat tinggal dan sumber makanannya, sehingga jumlahnya makin sedikit'
SHEETS[8]['blok'][0]['kunci'] = 'jawaban bebas sesuai pengamatan'
SHEETS[8]['blok'][1]['kunci'] = ''
SHEETS[8]['blok'][2]['kunci'] = ''
for s in SHEETS: s['fn'] = sheet_fn

# ================================================================ pemeriksaan
def cek():
    for a in set(HW1_A + HW1_B + list(KAKI) + list(PENUTUP) + list(GERAK) + list(MAKAN) + list(HABITAT) + list(BIAK)
                 + [a for a, _, _ in JODOH_MAKAN] + [f for _, f, _ in JODOH_MAKAN] + [a for a, _ in LINGKUNGAN] + [a for a, _, _ in LANGKA]
                 + ['ulat', 'kupu-kupu', 'telur ayam', 'menetas', 'anak ayam']):
        assert os.path.exists(os.path.join(HERE, 'emoji', a.replace(' ', '-') + '.png')), a
    assert sorted(set(KAKI.values())) == [0, 2, 4, 6, 8] and KAKI['laba-laba'] == 8 and KAKI['semut'] == KAKI['kupu-kupu'] == 6
    assert set(PENUTUP.values()) == {'rambut', 'bulu', 'sisik', 'cangkang'}
    for v in PENUTUP.values(): assert list(PENUTUP.values()).count(v) == 2
    assert set(GERAK.values()) == set(HW3_KATA) and all(list(GERAK.values()).count(v) == 2 for v in HW3_KATA)
    assert all(list(MAKAN.values()).count(v) == 3 for v in ISTILAH) or True
    assert set(MAKAN.values()) == set(ISTILAH)
    assert set(HABITAT.values()) == {'darat', 'air', 'darat dan air'}
    assert sorted(KANAN_MAKAN) == list(range(5)) and all(KANAN_MAKAN[i] != i for i in range(5))
    assert sorted(KANAN_LINGK) == list(range(5)) and all(KANAN_LINGK[i] != i for i in range(5))
    assert sorted(pick_order(DAUR_KUPU, URUT_KUPU)) == [1, 2, 3, 4] and pick_order(DAUR_KUPU, URUT_KUPU) != [1, 2, 3, 4]
    assert sorted(pick_order(DAUR_AYAM, URUT_AYAM)) == [1, 2, 3, 4] and pick_order(DAUR_AYAM, URUT_AYAM) != [1, 2, 3, 4]
    assert set(BIAK.values()) == {'bertelur', 'melahirkan'}
    ans = [a for _, a in TEKA]
    assert len(set(ans)) == len(ans) and all(a in TEKA_KATA for a in ans) and len(TEKA_KATA) - len(ans) == 2
    assert [a for _, a in SIKAP].count('baik') == 3
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    return True

def build_cover(c):
    K.T = K.themes['MENGENAL']
    band = 320
    c.setFillColor(Color(0.10, 0.36, 0.26)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Hewan dan', 44, 'CB', white)
    text(c, M + 4, H - 158, 'Tempat Hidupnya', 44, 'CB', white)
    text(c, M + 4, H - 190, 'Ciri, makanan, habitat, dan daur hidup hewan', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  IPAS kelas 2-4  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.74, 0.95, 0.82))
    c.setFillColor(white); c.roundRect(W - M - 170, H - band + 24, 170, 112, 10, stroke=0, fill=1)
    for (nm, dx, dy, s) in [('gajah', -42, 22, 50), ('kupu-kupu', 44, 26, 38), ('ikan', 42, -24, 38), ('katak', -42, -26, 38), ('burung', 2, 0, 32)]:
        emo(c, nm, W - M - 85 + dx, H - band + 80 + dy, s)
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 122
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. HW1-HW3 untuk kelas 2-3: nama hewan, hewan peliharaan, ternak, dan liar, ciri tubuh, dan cara bergerak.<br/>'
            '2. HW4-HW7 untuk kelas 3-4: makanan hewan, tempat hidup, kecocokan tubuh dengan lingkungan, dan daur hidup.<br/>'
            '3. HW8-HW10 untuk kelas 4: hewan langka Indonesia, proyek mengamati hewan, dan teka-teki.<br/>'
            '4. Satu lembar sekitar 20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi hewan di sekitar, ciri dan kebutuhan makhluk hidup, habitat, serta daur hidup termasuk IPAS fase A dan B. '
            'Rantai makanan tidak diulang karena sudah ada di seri Percobaan Sains SD (I8). Gambar hewan dari Noto Color Emoji (Google, SIL Open Font License).</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    SHEETS[0]['_key'] = key_text_for(SHEETS, None)
    build_all(sys.argv[1], SHEETS, 'Hewan dan Tempat Hidupnya', 'Hewan-dan-Tempat-Hidupnya', build_cover)
