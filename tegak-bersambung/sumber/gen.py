# -*- coding: utf-8 -*-
# deswara.id/worksheet: Menulis Tegak Bersambung kelas 1-3 SD (T1-T10).
# Huruf tegak bersambung memakai font Playwrite Indonesia (TypeTogether, lisensi SIL OFL, lihat font/OFL.txt),
# yang dirancang mengikuti model huruf tegak bersambung Kemendikbud 1983. Huruf disambung dengan HarfBuzz
# (uharfbuzz) lalu digambar sebagai garis tepi vektor (fontTools), jadi sambungan antarhuruf tetap benar.
# Pola garis di T1 dan gambar dibuat sendiri dengan bentuk dasar reportlab.
# Pakai: python3 gen.py <folder keluaran>   (butuh: reportlab, uharfbuzz, fonttools)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kerangka import *
import uharfbuzz as hb
from fontTools.ttLib import TTFont as FTFont
from fontTools.pens.basePen import BasePen

K.series = 'MENULIS TEGAK BERSAMBUNG SD'
K.themes = {
 'POLA':    dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'HURUF':   dict(main=Color(0.25, 0.45, 0.82), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
 'KATA':    dict(main=Color(0.89, 0.42, 0.25), tint=Color(1.0, 0.94, 0.91), mid=Color(0.98, 0.77, 0.68)),
 'KALIMAT': dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
}
K.T = K.themes['POLA']
TRACEC = Color(0.70, 0.72, 0.76)
GUIDE = Color(0.80, 0.82, 0.86)

# ================================================================ huruf tegak bersambung
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'font', 'PlaywriteID.ttf')
_tt = FTFont(FONT)
_gs = _tt.getGlyphSet(location={'wght': 400})
_order = _tt.getGlyphOrder()
_hbfont = hb.Font(hb.Face(hb.Blob.from_file_path(FONT)))
_hbfont.set_variations({'wght': 400})
UPM = _tt['head'].unitsPerEm
ASC, XH, DESC = 1457, 519, -957         # garis atas, garis tengah (tinggi huruf kecil), garis bawah, dalam satuan font

class _Pen(BasePen):
    def __init__(self, gs, p):
        super().__init__(gs); self.p = p; self.ox = 0; self.oy = 0; self.sc = 1
    def T(self, pt): return (self.ox + pt[0] * self.sc, self.oy + pt[1] * self.sc)
    def _moveTo(self, pt): self.p.moveTo(*self.T(pt))
    def _lineTo(self, pt): self.p.lineTo(*self.T(pt))
    def _curveToOne(self, a, b, d): self.p.curveTo(*self.T(a), *self.T(b), *self.T(d))
    def _qCurveToOne(self, a, b):
        p0 = self._getCurrentPoint()
        c1 = (p0[0] + 2 / 3 * (a[0] - p0[0]), p0[1] + 2 / 3 * (a[1] - p0[1]))
        c2 = (b[0] + 2 / 3 * (a[0] - b[0]), b[1] + 2 / 3 * (a[1] - b[1]))
        self.p.curveTo(*self.T(c1), *self.T(c2), *self.T(b))
    def _closePath(self): self.p.close()

def shape(txt):
    buf = hb.Buffer(); buf.add_str(txt); buf.guess_segment_properties()
    hb.shape(_hbfont, buf, {})
    return list(zip(buf.glyph_infos, buf.glyph_positions))

def cw(txt, size):
    """lebar tulisan tegak bersambung"""
    return sum(p.x_advance for _, p in shape(txt)) * size / UPM

def cursive(c, txt, x, yb, size, col=INK, outline=False):
    """tulis txt dengan huruf tegak bersambung, garis dasar yb. Kembali ke x akhir."""
    sc = size / UPM
    p = c.beginPath(); pen = _Pen(_gs, p); pen.sc = sc
    for info, pos in shape(txt):
        pen.ox = x + pos.x_offset * sc; pen.oy = yb + pos.y_offset * sc
        _gs[_order[info.codepoint]].draw(pen)
        x += pos.x_advance * sc
    c.saveState()
    if outline:
        c.setStrokeColor(col); c.setLineWidth(0.6); c.setDash(1.2, 1.6); c.drawPath(p, stroke=1, fill=0, fillMode=1)
    else:
        c.setFillColor(col); c.drawPath(p, stroke=0, fill=1, fillMode=1)
    c.restoreState()
    return x

def row_h(size): return (ASC - DESC) * size / UPM

def guides(c, x0, x1, yb, size):
    """garis bantu empat: atas, tengah, dasar, bawah. Daerah huruf kecil diberi warna muda."""
    sc = size / UPM
    c.saveState()
    c.setFillColor(K.T['tint']); c.rect(x0, yb, x1 - x0, XH * sc, stroke=0, fill=1)
    c.setLineWidth(0.6); c.setStrokeColor(GUIDE)
    c.line(x0, yb + ASC * sc, x1, yb + ASC * sc); c.line(x0, yb + DESC * sc, x1, yb + DESC * sc)
    c.setStrokeColor(K.T['mid']); c.setDash(3, 2); c.line(x0, yb + XH * sc, x1, yb + XH * sc); c.setDash()
    c.setStrokeColor(K.T['main']); c.setLineWidth(0.9); c.line(x0, yb, x1, yb)
    c.restoreState()

def start_dot(c, x, y):
    c.setFillColor(START); c.circle(x, y, 2.6, stroke=0, fill=1)

# ================================================================ data
T2_LETTERS = 'cadgoq'
T3_LETTERS = 'iutwyj'
T4_LETTERS = 'elbhkf'
T5_LETTERS = 'nmvxzprs'
T2_WORDS = ['dada', 'gado-gado']
T3_WORDS = ['tiga', 'cuaca']
T4_WORDS = ['bola', 'hijau']
T5_WORDS = ['rumah', 'sepeda', 'zebra']
T7_SYL = [['ba', 'bi', 'bu', 'be', 'bo'], ['ma', 'mi', 'mu', 'me', 'mo'], ['sa', 'si', 'su', 'se', 'so'], ['ka', 'ki', 'ku', 'ke', 'ko']]
T8_WORDS = [('bola', 'bola'), ('buku', 'buku'), ('ikan', 'ikan'), ('rumah', 'rumah'), ('topi', 'topi'), ('bunga', 'bunga'), ('balon', 'balon'), ('pisang', 'pisang')]
T9_DAYS = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']
T10_PANTUN = ['Burung pipit terbang ke taman,', 'Hinggap sebentar di pohon jati.', 'Mari menulis bersama teman,', 'Tulisan rapi menyenangkan hati.']

def suku(s):
    """hitung suku kata sederhana: banyak kelompok vokal"""
    import re
    return len(re.findall(r'[aiueo]+', s.lower().replace('au', 'a')))

def cek():
    alfabet = T2_LETTERS + T3_LETTERS + T4_LETTERS + T5_LETTERS
    assert sorted(alfabet) == list('abcdefghijklmnopqrstuvwxyz'), sorted(alfabet)
    # kata latihan hanya memakai huruf yang sudah dipelajari sampai lembar itu
    sudah = ''
    for letters, words in [(T2_LETTERS, T2_WORDS), (T3_LETTERS, T3_WORDS), (T4_LETTERS, T4_WORDS), (T5_LETTERS, T5_WORDS)]:
        sudah += letters
        for w in words:
            assert all(ch in sudah or ch == '-' for ch in w), (w, sudah)
    # gambar T8 tersedia
    for w, ic in T8_WORDS:
        assert ic in ('bola', 'buku', 'ikan', 'rumah', 'topi', 'bunga', 'balon', 'pisang')
    # pantun: rima a-b-a-b dan 8-12 suku kata tiap baris
    ends = [l.rstrip('.,').split()[-1] for l in T10_PANTUN]
    assert ends[0][-3:] == ends[2][-3:] and ends[1][-2:] == ends[3][-2:], ends
    for l in T10_PANTUN:
        assert 8 <= suku(l) <= 12, (l, suku(l))
    # semua huruf ada di font
    cmap = _tt.getBestCmap()
    for s in [alfabet, alfabet.upper(), ''.join(T9_DAYS), ''.join(T10_PANTUN)]:
        for ch in s:
            if ch != ' ': assert ord(ch) in cmap, ch
    return True

# ================================================================ pola garis (T1)
def pattern_path(c, kind, x0, x1, yb, size):
    sc = size / UPM
    xh = XH * sc; asc = ASC * sc; desc = DESC * sc
    pts = []
    n = 400
    if kind == 'bawah':      # lengkung bawah: u u u
        w = xh * 1.7
        for i in range(n + 1):
            t = i / n; x = x0 + t * (x1 - x0); ph = (x - x0) / w
            pts.append((x, yb + xh * (1 - abs(math.sin(math.pi * ph)))))
    elif kind == 'atas':     # lengkung atas: n n n
        w = xh * 1.7
        for i in range(n + 1):
            t = i / n; x = x0 + t * (x1 - x0); ph = (x - x0) / w
            pts.append((x, yb + xh * abs(math.sin(math.pi * ph))))
    elif kind == 'gelombang':
        w = xh * 3.0
        for i in range(n + 1):
            t = i / n; x = x0 + t * (x1 - x0)
            pts.append((x, yb + xh / 2 + xh / 2 * math.sin(2 * math.pi * (x - x0) / w)))
    elif kind in ('loop', 'looptinggi', 'loopbawah'):
        h = {'loop': xh, 'looptinggi': asc, 'loopbawah': -desc}[kind]
        period = xh * (1.5 if kind == 'loop' else 1.7)
        a = period / (2 * math.pi)
        b = a * (1.45 if kind == 'loop' else 1.6)
        tmax = (x1 - x0 - b) / a
        m = 1600
        for i in range(m + 1):
            t = tmax * i / m
            x = x0 + a * t + b * math.sin(t)
            y = yb + h / 2 * (1 - math.cos(t)) if kind != 'loopbawah' else yb - h / 2 * (1 - math.cos(t))
            pts.append((x, y))
    return pts

def draw_pattern(c, pts, col, dashed=True, lw=1.8):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.saveState(); c.setStrokeColor(col); c.setLineWidth(lw); c.setLineCap(1); c.setLineJoin(1)
    if dashed: c.setDash(4, 3)
    c.drawPath(p, stroke=1, fill=0); c.restoreState()

T1_PATTERNS = [('bawah', 'Lengkung bawah', 'seperti huruf u'), ('atas', 'Lengkung atas', 'seperti huruf n'),
               ('loop', 'Ikal kecil', 'seperti huruf e'), ('looptinggi', 'Ikal tinggi', 'seperti huruf l')]

def p_t1(c, sh, y, ybot):
    y = instr(c, y, 'Mulai dari titik hijau. Tebalkan garis putus-putus tanpa mengangkat pensil, lalu teruskan sendiri di baris kosong.')
    S = 22
    rh = row_h(S)
    for i, (kind, name, hint) in enumerate(T1_PATTERNS):
        text(c, M, y - 12, name, 12.5, 'CB', K.T['main']); text(c, M + pdfmetrics.stringWidth(name, 'CB', 12.5) + 8, y - 12, hint, 10.5, 'C', MUTED)
        y -= 16
        for r in range(2):
            yb = y + DESC * S / UPM - 4 - (ASC * S / UPM)
            yb = y - ASC * S / UPM - 3
            guides(c, M, W - M, yb, S)
            if r == 0:
                pts = pattern_path(c, kind, M + 10, W - M - 10, yb, S)
                draw_pattern(c, pts, TRACEC, lw=2.2)
                start_dot(c, *pts[0])
            else:
                pts = pattern_path(c, kind, M + 10, M + 100, yb, S)
                draw_pattern(c, pts, K.T['main'], dashed=False, lw=1.6)
                start_dot(c, *pts[0])
            y -= rh + 4
        y -= 4

# ================================================================ baris huruf (T2-T6)
def letter_row(c, ch, x0, x1, y, S, traces=3):
    """satu baris: contoh huruf berwarna, beberapa huruf untuk ditebalkan, sisanya kosong. y = atas baris"""
    yb = y - ASC * S / UPM - 2
    guides(c, x0, x1, yb, S)
    x = x0 + 8
    x = cursive(c, ch, x, yb, S, K.T['main']) + S * 0.9
    for k in range(traces):
        cursive(c, ch, x, yb, S, TRACEC)
        x += cw(ch, S) + S * 0.9
    return y - row_h(S) - 6

def word_row(c, word, x0, x1, y, S, gap_after=True):
    yb = y - ASC * S / UPM - 2
    guides(c, x0, x1, yb, S)
    x = cursive(c, word, x0 + 8, yb, S, K.T['main']) + S * 1.0
    if x + cw(word, S) < x1: cursive(c, word, x, yb, S, TRACEC)
    return y - row_h(S) - 6

def trace_write_rows(c, txt, x0, x1, y, S, model=False):
    """baris pertama: tulisan abu-abu untuk ditebalkan; baris kedua kosong untuk menyalin"""
    yb = y - ASC * S / UPM - 2
    guides(c, x0, x1, yb, S)
    cursive(c, txt, x0 + 8, yb, S, K.T['main'] if model else TRACEC)
    y -= row_h(S) + 3
    yb = y - ASC * S / UPM - 2
    guides(c, x0, x1, yb, S)
    return y - row_h(S) - 8

def lower_sheet(letters, words):
    def fn(c, sh, y, ybot):
        y = instr(c, y, 'Lihat huruf berwarna. Tebalkan huruf abu-abu, lalu tulis sendiri di sisa baris. Ikuti garis bantu: huruf kecil duduk di antara garis dasar dan garis putus-putus.')
        rows = (len(letters) + 1) // 2 + len(words)
        S = 30 if rows <= 5 else 26.5
        half = (W - 2 * M - 14) / 2
        for k in range(0, len(letters), 2):
            letter_row(c, letters[k], M, M + half, y, S, traces=2)
            y = letter_row(c, letters[k + 1], M + half + 14, W - M, y, S, traces=2)
        section_label(c, M, y - 11, 'Kata', 'tebalkan, lalu tulis lagi di sisa baris')
        y -= 16
        for w in words:
            y = word_row(c, w, M, W - M, y, S)
        if y - ybot > row_h(S) + 22:
            section_label(c, M, y - 11, 'Latihan bebas', 'tulis huruf atau kata yang paling kamu sukai')
            y -= 16
            yb = y - ASC * S / UPM - 2
            guides(c, M, W - M, yb, S)
            y -= row_h(S) + 6
        sh['_sisa'] = y - ybot
    return fn

def p_t6(c, sh, y, ybot):
    y = instr(c, y, 'Huruf kapital dipakai di awal kalimat dan nama. Lihat contoh berwarna, tebalkan huruf abu-abu, lalu tulis sendiri.')
    S = 20.5
    cols = 3; gap = 10; cwid = (W - 2 * M - (cols - 1) * gap) / cols
    letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    rows = (len(letters) + cols - 1) // cols
    for r in range(rows):
        for q in range(cols):
            i = r * cols + q
            if i >= len(letters): continue
            x0 = M + q * (cwid + gap)
            yb = y - ASC * S / UPM - 2
            guides(c, x0, x0 + cwid, yb, S)
            ch = letters[i]
            x = cursive(c, ch, x0 + 6, yb, S, K.T['main']) + 8
            if x + cw(ch, S) < x0 + cwid: cursive(c, ch, x, yb, S, TRACEC)
        y -= row_h(S) + 8
    sh['_sisa'] = y - ybot

def p_t7(c, sh, y, ybot):
    y = instr(c, y, 'Huruf konsonan disambung dengan huruf vokal menjadi suku kata. Tebalkan baris abu-abu, lalu salin di baris kosong di bawahnya.')
    S = 25
    for fam in T7_SYL:
        y = trace_write_rows(c, '   '.join(fam), M, W - M, y, S)
    sh['_sisa'] = y - ybot

def p_t8(c, sh, y, ybot):
    y = instr(c, y, 'Baca kata di samping gambar. Tebalkan kata abu-abu, lalu tulis sendiri di sisa baris.')
    S = 24.5
    for w, ic in T8_WORDS:
        rh = row_h(S)
        c.setFillColor(white); c.setStrokeColor(K.T['mid']); c.setLineWidth(1)
        c.roundRect(M, y - rh, 54, rh, 8, stroke=1, fill=1)
        pic(c, ic, M + 27, y - rh / 2, 38)
        yb = y - ASC * S / UPM - 2
        guides(c, M + 58, W - M, yb, S)
        x = cursive(c, w, M + 66, yb, S, TRACEC) + S
        y -= rh + 6
    sh['_sisa'] = y - ybot

def p_t9(c, sh, y, ybot):
    y = instr(c, y, 'Nama hari selalu diawali huruf kapital. Tebalkan nama hari, lalu tulis sendiri di sisa baris.')
    S = 23.5
    for d in T9_DAYS:
        yb = y - ASC * S / UPM - 2
        guides(c, M, W - M, yb, S)
        cursive(c, d, M + 8, yb, S, TRACEC)
        y -= row_h(S) + 6
    section_label(c, M, y - 11, 'Ayo menulis', 'lengkapi kalimat ini dengan tulisan tegak bersambung')
    y -= 16
    yb = y - ASC * S / UPM - 2
    guides(c, M, W - M, yb, S)
    cursive(c, 'Hari ini hari', M + 8, yb, S, TRACEC)
    y -= row_h(S) + 6
    sh['_sisa'] = y - ybot

def p_t10(c, sh, y, ybot):
    y = instr(c, y, 'Baca pantun ini bersama-sama. Tebalkan setiap baris, lalu salin di baris kosong di bawahnya. Jangan lupa koma dan titik.')
    S = min(24.5, min((W - 2 * M - 24) / cw(l, 1) for l in T10_PANTUN))
    for line in T10_PANTUN:
        y = trace_write_rows(c, line, M, W - M, y, S)
    sh['_sisa'] = y - ybot

# ================================================================ data lembar
SHEETS = [
 dict(code='T1', kind='POLA', level='Kelas 1', title='Garis dan Lengkung', sub='Pemanasan sebelum menulis huruf sambung', fn=p_t1,
      tips='Tulisan tegak bersambung dibentuk dari lengkung dan ikal seperti ini. Minta anak menulis pelan tanpa mengangkat pensil sampai ujung garis. '
           'Perhatikan cara memegang pensil: dijepit ibu jari dan telunjuk, bertumpu pada jari tengah.',
      amati='Anak bisa membuat lengkung dan ikal yang tingginya sama tanpa mengangkat pensil.'),
 dict(code='T2', kind='HURUF', level='Kelas 1', title='Huruf c a d g o q', sub='Huruf yang berawal dari lengkung seperti huruf c', fn=lower_sheet(T2_LETTERS, T2_WORDS),
      tips='Keenam huruf ini dimulai dengan gerakan yang sama, yaitu lengkung ke kiri seperti huruf c. Ekor huruf g dan q turun sampai garis paling bawah. '
           'Kalau perlu, tuntun tangan anak untuk huruf pertama.',
      amati='Anak memulai huruf a, d, g, o, dan q dengan lengkung c dan bagian bulatnya duduk di garis dasar.'),
 dict(code='T3', kind='HURUF', level='Kelas 1', title='Huruf i u t w y j', sub='Huruf yang berawal dari garis naik', fn=lower_sheet(T3_LETTERS, T3_WORDS),
      tips='Huruf-huruf ini dimulai dengan garis naik dari garis dasar. Titik huruf i dan j serta garis melintang huruf t dibuat paling akhir, setelah kata selesai ditulis. '
           'Huruf t lebih tinggi dari huruf kecil lain, tetapi tidak setinggi huruf l.',
      amati='Anak membuat titik i dan j serta palang t setelah hurufnya selesai, bukan di tengah jalan.'),
 dict(code='T4', kind='HURUF', level='Kelas 1', title='Huruf e l b h k f', sub='Huruf dengan ikal ke atas', fn=lower_sheet(T4_LETTERS, T4_WORDS),
      tips='Ikal huruf l, b, h, k, dan f naik sampai garis paling atas, sedangkan ikal huruf e kecil saja. Huruf f punya dua ikal: ke atas dan ke bawah. '
           'Ingatkan anak bahwa badan huruf tetap duduk di garis dasar.',
      amati='Anak membedakan tinggi ikal e yang kecil dengan ikal l, b, h, k, dan f yang tinggi.'),
 dict(code='T5', kind='HURUF', level='Kelas 1', title='Huruf n m v x z p r s', sub='Huruf yang berawal dari lengkung atas', fn=lower_sheet(T5_LETTERS, T5_WORDS),
      tips='Huruf n dan m diawali lengkung atas. Ekor huruf p turun sampai garis paling bawah. Sampai lembar ini, anak sudah mengenal 26 huruf kecil. '
           'Kata "sepeda" dan "zebra" bisa dipakai untuk mengulang huruf yang sudah dipelajari.',
      amati='Anak bisa menulis kata rumah, sepeda, dan zebra dengan huruf tersambung.'),
 dict(code='T6', kind='HURUF', level='Kelas 1-2', title='Huruf Kapital A sampai Z', sub='Huruf besar untuk awal kalimat dan nama', fn=p_t6,
      tips='Bentuk huruf kapital tegak bersambung berbeda dengan huruf cetak, misalnya G, H, J, dan K. Tidak semua huruf kapital disambung dengan huruf sesudahnya. '
           'Kerjakan setengah lembar dulu kalau anak mulai lelah.',
      amati='Anak mengenali huruf kapital tegak bersambung dan menulisnya setinggi garis paling atas.'),
 dict(code='T7', kind='KATA', level='Kelas 1', title='Menyambung Suku Kata', sub='Konsonan disambung dengan vokal a i u e o', fn=p_t7,
      tips='Bacakan suku kata sambil anak menebalkan: ba, bi, bu, be, bo. Setiap suku kata ditulis tersambung tanpa mengangkat pensil, '
           'lalu beri jarak sebelum suku kata berikutnya.',
      amati='Anak menyambung konsonan dan vokal tanpa mengangkat pensil dan memberi jarak antarsuku kata.'),
 dict(code='T8', kind='KATA', level='Kelas 1-2', title='Menulis Kata Bergambar', sub='Benda di sekitar kita dalam tulisan sambung', fn=p_t8,
      tips='Minta anak membaca kata dulu, baru menulis. Setiap kata ditulis tersambung dari huruf pertama sampai terakhir. '
           'Setelah selesai, anak bisa menulis kata lain yang ia sukai di buku halus.',
      amati='Anak menulis satu kata utuh tanpa putus dan ukuran hurufnya rata.'),
 dict(code='T9', kind='KATA', level='Kelas 2', title='Nama Hari', sub='Huruf kapital di awal nama hari', fn=p_t9,
      tips='Nama hari termasuk nama, jadi selalu diawali huruf kapital. Ajak anak menyebut urutan hari sambil menulis. '
           'Kalimat terakhir bisa dikerjakan setiap hari dengan nama hari yang berbeda.',
      amati='Anak menulis nama hari dengan huruf kapital di depan dan urutannya benar.'),
 dict(code='T10', kind='KALIMAT', level='Kelas 2-3', title='Menyalin Pantun', sub='Menyalin kalimat lengkap dengan tanda baca', fn=p_t10,
      tips='Pantun punya empat baris. Bunyi akhir baris pertama sama dengan baris ketiga (taman, teman), dan baris kedua sama dengan baris keempat (jati, hati). '
           'Ajak anak membaca pantun dengan lantang setelah menyalin. Beri jarak selebar satu huruf o di antara kata.',
      amati='Anak menyalin setiap baris lengkap dengan huruf kapital, jarak antarkata, koma, dan titik.'),
]

def key_text(code):
    if code == 'T1': return 'Tidak ada jawaban benar atau salah. Periksa bahwa garis dimulai dari titik hijau dan tingginya sesuai garis bantu.'
    if code in ('T2', 'T3', 'T4', 'T5'):
        L = {'T2': T2_LETTERS, 'T3': T3_LETTERS, 'T4': T4_LETTERS, 'T5': T5_LETTERS}[code]
        Wd = {'T2': T2_WORDS, 'T3': T3_WORDS, 'T4': T4_WORDS, 'T5': T5_WORDS}[code]
        return 'Huruf ' + ', '.join(L) + '. Kata: ' + ', '.join(Wd) + '. Bandingkan tulisan anak dengan huruf berwarna di awal baris.'
    if code == 'T6': return 'Huruf kapital A sampai Z. Bandingkan dengan contoh berwarna di setiap kotak.'
    if code == 'T7': return '; '.join(' '.join(f) for f in T7_SYL) + '.'
    if code == 'T8': return ', '.join(w for w, _ in T8_WORDS) + '.'
    if code == 'T9': return ', '.join(T9_DAYS) + '. Kalimat terakhir diisi nama hari saat anak mengerjakan, diawali huruf kapital, diakhiri titik.'
    if code == 'T10': return ' / '.join(T10_PANTUN)

# ================================================================ sampul
def build_cover(c):
    K.T = K.themes['HURUF']
    band = 320
    c.setFillColor(Color(0.95, 0.97, 0.99)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', K.themes['POLA']['main'])
    text(c, M + 4, H - 112, 'Menulis Tegak', 44, 'CB')
    text(c, M + 4, H - 158, 'Bersambung', 44, 'CB')
    text(c, M + 4, H - 190, 'Lembar latihan huruf sambung untuk anak SD', 15.5, 'C', INK)
    text(c, M + 4, H - 214, '10 lembar  \u00b7  kelas 1-3  \u00b7  pola, huruf, kata, kalimat', 13.5, 'CB', MUTED)
    S = 34
    yb = H - band + 46
    guides(c, M, W - M, yb, S)
    x = cursive(c, 'Aku rajin menulis', M + 12, yb, S, K.themes['HURUF']['main'])
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 116
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Mulai dari T1 untuk melemaskan tangan, lalu T2 sampai T5 untuk 26 huruf kecil.<br/>'
            '2. Huruf berwarna adalah contoh, huruf abu-abu untuk ditebalkan, sisa baris untuk menulis sendiri.<br/>'
            '3. T6 sampai T10 untuk huruf kapital, suku kata, kata, nama hari, dan pantun. Satu lembar cukup 15-20 menit.<br/>'
            '4. Cetak ulang lembar yang perlu dilatih lagi. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Huruf tegak bersambung memakai font Playwrite Indonesia (TypeTogether, lisensi SIL Open Font License) yang dirancang mengikuti model '
            'huruf tegak bersambung dari Kemendikbud. Bentuk beberapa huruf bisa sedikit berbeda dengan buku halus yang dipakai di sekolah; ikuti contoh dari guru bila berbeda. '
            'Boleh dicetak untuk dipakai di rumah, sekolah, atau bimbel.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

# ================================================================ main
if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Menulis Tegak Bersambung SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Tegak-Bersambung-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        print('sisa', s['code'], round(s.get('_sisa', 0)), file=sys.stderr)
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
