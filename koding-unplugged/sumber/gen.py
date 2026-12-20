# -*- coding: utf-8 -*-
# Seri 4 deswara.id/worksheet: Koding Tanpa Komputer (unplugged) kelas 5-6 SD/MI.
# Mengikuti elemen mapel pilihan Koding dan Kecerdasan Artifisial (KKA) fase C:
# berpikir komputasional, algoritma pemrograman, literasi digital, literasi dan etika KA.
# Semua gambar dibuat sendiri dengan bentuk dasar reportlab. Kunci dihitung di logika.py.
# Pakai: python3 gen.py <folder keluaran>
import io, math, os, sys
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import Color, white
from reportlab.lib.fonts import addMapping

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import logika as L

FD = '/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('C', FD + 'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CB', FD + 'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CI', FD + 'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CBI', FD + 'Carlito-BoldItalic.ttf'))
addMapping('C', 0, 0, 'C'); addMapping('C', 1, 0, 'CB'); addMapping('C', 0, 1, 'CI'); addMapping('C', 1, 1, 'CBI')

W, H = A4
M = 38
URL = 'deswara.id/worksheet'
SERIES = 'KODING TANPA KOMPUTER \u00b7 KELAS 5-6'
INK = Color(0.13, 0.15, 0.19)
MUTED = Color(0.38, 0.40, 0.45)
LINE = Color(0.75, 0.77, 0.80)
SOFT = Color(0.96, 0.96, 0.97)
RED = Color(0.90, 0.26, 0.27); BLUE = Color(0.25, 0.52, 0.90); YELLOW = Color(1.0, 0.80, 0.20)
GREEN = Color(0.30, 0.68, 0.38); STONE = Color(0.60, 0.58, 0.55); BROWN = Color(0.60, 0.40, 0.22)
ORANGE = Color(0.97, 0.58, 0.20)

THEMES = {
 'BERPIKIR KOMPUTASIONAL': dict(main=Color(0.42, 0.30, 0.74), tint=Color(0.95, 0.93, 1.0), mid=Color(0.80, 0.74, 0.97),
                               acc=Color(1.0, 0.80, 0.25), acc_t=Color(1.0, 0.96, 0.84)),
 'ALGORITMA':                 dict(main=Color(0.05, 0.53, 0.53), tint=Color(0.90, 0.97, 0.97), mid=Color(0.60, 0.86, 0.85),
                               acc=Color(0.98, 0.62, 0.30), acc_t=Color(1.0, 0.94, 0.88)),
 'DATA DAN KA':               dict(main=Color(0.84, 0.33, 0.20), tint=Color(1.0, 0.94, 0.91), mid=Color(0.98, 0.76, 0.66),
                               acc=Color(0.30, 0.62, 0.90), acc_t=Color(0.90, 0.95, 1.0)),
}
SHORT = {'BERPIKIR KOMPUTASIONAL': 'BERPIKIR', 'ALGORITMA': 'ALGORITMA', 'DATA DAN KA': 'DATA & KA'}
T = THEMES['ALGORITMA']

def sty(size, lead=None, font='C', color=INK, align=0):
    return ParagraphStyle('x', fontName=font, fontSize=size, leading=lead or size * 1.28, textColor=color, alignment=align)

def para(c, txt, x, y, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 2000); p.drawOn(c, x, y - h); return y - h

def para_h(txt, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 2000); return h

def text(c, x, y, s, size=11, font='C', color=INK, align='l'):
    c.setFillColor(color); c.setFont(font, size)
    {'l': c.drawString, 'c': c.drawCentredString, 'r': c.drawRightString}[align](x, y, s)

def blank(c, x, y, w, label=None):
    """garis titik untuk jawaban"""
    if label: text(c, x, y, label, 11); x += pdfmetrics.stringWidth(label, 'C', 11) + 4; w -= pdfmetrics.stringWidth(label, 'C', 11) + 4
    c.setStrokeColor(MUTED); c.setLineWidth(0.6); c.setDash(1, 2); c.line(x, y - 2, x + w, y - 2); c.setDash()

def inline(c, x, y, parts, size=11, font='C'):
    """teks, ('blank', lebar), ('box', sisi) sebaris; y = garis dasar teks"""
    for p in parts:
        if isinstance(p, str):
            text(c, x, y, p, size, font); x += pdfmetrics.stringWidth(p, font, size) + 4
        elif p[0] == 'blank':
            blank(c, x, y, p[1]); x += p[1] + 4
        else:
            box(c, x, y - 5, p[1]); x += p[1] + 4
    return x

def box(c, x, y, s=16, fill=white, r=3):
    c.setStrokeColor(MUTED); c.setLineWidth(0.8); c.setFillColor(fill); c.roundRect(x, y, s, s, r, stroke=1, fill=1)

def card(c, x, y, w, h, fill=SOFT, stroke=None, r=7):
    c.setFillColor(fill)
    if stroke: c.setStrokeColor(stroke); c.setLineWidth(0.9)
    c.roundRect(x, y, w, h, r, stroke=1 if stroke else 0, fill=1)

# ================================================================ kerangka halaman
def header(c, sh):
    global T
    T = THEMES[sh['kind']]
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, SERIES, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    bx, by, bw, bh = W - M - 84, H - 92, 84, 52
    c.setFillColor(T['acc']); c.roundRect(bx, by, bw, bh, 8, stroke=0, fill=1)
    text(c, bx + bw / 2, by + bh - 13, SHORT[sh['kind']], 9, 'CB', INK, 'c')
    text(c, bx + bw / 2, by + 10, sh['code'], 24, 'CB', INK, 'c')
    text(c, M, H - 66, sh['title'], 25, 'CB')
    ym = para(c, 'Materi: ' + sh['materi'], M, H - 74, W - 2 * M - 100, sty(10.5, 12.5, color=MUTED))
    y = min(H - 110, ym - 14)
    c.setStrokeColor(MUTED); c.setLineWidth(0.6)
    for lab, fx, ln in [('Nama', M, 180), ('Kelas', M + 228, 36), ('Tanggal', M + 306, 50)]:
        text(c, fx, y, lab, 11); lw = pdfmetrics.stringWidth(lab, 'C', 11)
        c.setDash(1, 2); c.line(fx + lw + 5, y - 2, fx + lw + 5 + ln, y - 2); c.setDash()
    text(c, W - M - 100, y, 'Skor:', 11, 'CB')
    c.setDash(1, 2); c.line(W - M - 68, y - 2, W - M - 34, y - 2); c.setDash(); text(c, W - M - 30, y, '/ 10', 11)
    y -= 12
    # kotak "Tahukah kamu"
    st = sty(10.4, 13.2)
    h = para_h(sh['intro'], W - 2 * M - 24, st) + 12
    c.setFillColor(T['tint']); c.roundRect(M, y - h, W - 2 * M, h, 6, stroke=0, fill=1)
    c.setFillColor(T['main']); c.roundRect(M, y - h, 5, h, 2, stroke=0, fill=1)
    para(c, sh['intro'], M + 14, y - 6, W - 2 * M - 24, st)
    return y - h - 12

def footer(c, note):
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, M + 12, W - M, M + 12)
    text(c, M, M, URL + '  \u00b7  boleh dicetak dan dibagikan, tidak untuk dijual', 9, 'C', MUTED)
    text(c, W - M, M, note, 9, 'C', MUTED, 'r')

EXTRA = 0; ADJ = {}
def task(c, y, n, html, x=M, w=None, pts=2):
    """judul tugas bernomor; kembalikan y di bawahnya. EXTRA = jarak tambahan agar halaman terisi rata"""
    if x == M and n > 1:
        ny = y - EXTRA; ADJ[round(y, 2)] = ny; y = ny
    elif round(y, 2) in ADJ:
        y = ADJ[round(y, 2)]
    w = w or W - 2 * M
    c.setFillColor(T['main']); c.circle(x + 10, y - 9, 10, stroke=0, fill=1)
    text(c, x + 10, y - 13, str(n), 12, 'CB', white, 'c')
    st = sty(11.2, 14, 'CB')
    yy = para(c, html + f'  <font name="C" size="9.5" color="#6b6f78">({pts} poin)</font>', x + 26, y - 2, w - 26, st)
    return yy - 6

# ================================================================ gambar kecil
def arrow_shape(c, cx, cy, s, d, col=white):
    a = {'R': 0, 'U': 90, 'L': 180, 'D': 270}[d]
    c.saveState(); c.translate(cx, cy); c.rotate(a)
    u = s / 2
    p = c.beginPath()
    pts = [(-0.62 * u, 0.17 * u), (0.12 * u, 0.17 * u), (0.12 * u, 0.48 * u), (0.66 * u, 0), (0.12 * u, -0.48 * u),
           (0.12 * u, -0.17 * u), (-0.62 * u, -0.17 * u)]
    p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.setFillColor(col); c.drawPath(p, stroke=0, fill=1); c.restoreState()

def tile(c, x, y, s, d, fill=None):
    """kotak perintah panah; x,y kiri bawah"""
    if d == '?':
        box(c, x, y, s, white, 3); return
    c.setFillColor(fill or T['main']); c.roundRect(x, y, s, s, 3, stroke=0, fill=1)
    arrow_shape(c, x + s / 2, y + s / 2, s * 0.92, d)

def prog(c, x, y, toks, s=18, gap=3, fill=None):
    """deret perintah. toks: 'U','D','L','R','?' atau ('ulangi', n, [toks]) atau teks. kembalikan x akhir"""
    for t in toks:
        if isinstance(t, tuple) and t[0] == 'ulangi':
            n, isi = t[1], t[2]
            lab = f'ulangi {n} kali'
            lw = pdfmetrics.stringWidth(lab, 'CB', 10.5)
            inner = sum(s + gap for _ in isi) + 8
            bw = lw + 12 + inner
            c.setFillColor(T['acc']); c.roundRect(x, y - 4, bw, s + 8, 5, stroke=0, fill=1)
            text(c, x + 6, y + s / 2 - 3.6, lab, 10.5, 'CB')
            xx = x + lw + 12
            c.setFillColor(white); c.roundRect(xx - 2, y - 1, inner - 4, s + 2, 3, stroke=0, fill=1)
            for k in isi:
                tile(c, xx, y, s, k, fill); xx += s + gap
            x += bw + gap + 2
        elif isinstance(t, str) and len(t) == 1:
            tile(c, x, y, s, t, fill); x += s + gap
        else:
            text(c, x, y + s / 2 - 4, t, 11); x += pdfmetrics.stringWidth(t, 'C', 11) + gap
    return x

def robot(c, cx, cy, s):
    u = s / 2
    c.setStrokeColor(INK); c.setLineWidth(max(0.8, s / 30))
    c.line(cx, cy + 0.55 * u, cx, cy + 0.82 * u)
    c.setFillColor(RED); c.circle(cx, cy + 0.86 * u, 0.1 * u, stroke=1, fill=1)
    c.setFillColor(Color(0.55, 0.75, 0.95)); c.roundRect(cx - 0.62 * u, cy - 0.62 * u, 1.24 * u, 1.17 * u, 0.22 * u, stroke=1, fill=1)
    c.setFillColor(white); c.circle(cx - 0.27 * u, cy + 0.08 * u, 0.17 * u, stroke=1, fill=1); c.circle(cx + 0.27 * u, cy + 0.08 * u, 0.17 * u, stroke=1, fill=1)
    c.setFillColor(INK); c.circle(cx - 0.27 * u, cy + 0.08 * u, 0.07 * u, stroke=0, fill=1); c.circle(cx + 0.27 * u, cy + 0.08 * u, 0.07 * u, stroke=0, fill=1)
    c.line(cx - 0.25 * u, cy - 0.32 * u, cx + 0.25 * u, cy - 0.32 * u)

def star(c, cx, cy, s, col=YELLOW):
    pts = []
    for i in range(10):
        r = s * 0.48 if i % 2 == 0 else s * 0.2
        a = math.radians(90 + i * 36); pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(0.8); c.drawPath(p, stroke=1, fill=1)

def stone(c, cx, cy, s):
    u = s / 2
    p = c.beginPath(); p.moveTo(cx - 0.7 * u, cy - 0.55 * u)
    p.curveTo(cx - 0.9 * u, cy + 0.1 * u, cx - 0.4 * u, cy + 0.7 * u, cx + 0.05 * u, cy + 0.6 * u)
    p.curveTo(cx + 0.6 * u, cy + 0.7 * u, cx + 0.9 * u, cy + 0.1 * u, cx + 0.72 * u, cy - 0.55 * u)
    p.close(); c.setFillColor(STONE); c.setStrokeColor(INK); c.setLineWidth(0.8); c.drawPath(p, stroke=1, fill=1)
    c.setStrokeColor(Color(0.45, 0.43, 0.40)); c.line(cx - 0.2 * u, cy + 0.1 * u, cx + 0.15 * u, cy - 0.15 * u)

def key(c, cx, cy, s):
    u = s / 2
    c.setStrokeColor(INK); c.setLineWidth(0.8); c.setFillColor(YELLOW)
    c.rect(cx - 0.15 * u, cy - 0.1 * u, 0.85 * u, 0.2 * u, stroke=1, fill=1)
    c.rect(cx + 0.45 * u, cy - 0.38 * u, 0.13 * u, 0.28 * u, stroke=1, fill=1)
    c.circle(cx - 0.38 * u, cy, 0.3 * u, stroke=1, fill=1)
    c.setFillColor(white); c.circle(cx - 0.38 * u, cy, 0.12 * u, stroke=1, fill=1)

def door(c, cx, cy, s):
    u = s / 2
    c.setStrokeColor(INK); c.setLineWidth(0.8); c.setFillColor(BROWN)
    c.roundRect(cx - 0.45 * u, cy - 0.7 * u, 0.9 * u, 1.4 * u, 0.15 * u, stroke=1, fill=1)
    c.setFillColor(YELLOW); c.circle(cx + 0.25 * u, cy - 0.05 * u, 0.08 * u, stroke=0, fill=1)

def grid(c, x, ytop, cols, rows, cs, items, coords=True):
    """items: {(kol, baris): 'robot'|'bintang'|'batu'|'kunci'|'pintu'|'A'..}; baris 0 di atas"""
    for r in range(rows):
        for q in range(cols):
            c.setFillColor(white if (r + q) % 2 == 0 else Color(0.965, 0.975, 0.985))
            c.setStrokeColor(LINE); c.setLineWidth(0.7)
            c.rect(x + q * cs, ytop - (r + 1) * cs, cs, cs, stroke=1, fill=1)
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.rect(x, ytop - rows * cs, cols * cs, rows * cs, stroke=1, fill=0)
    for (q, r), k in items.items():
        cx, cy = x + (q + 0.5) * cs, ytop - (r + 0.5) * cs
        if k == 'robot': robot(c, cx, cy, cs * 0.78)
        elif k == 'bintang': star(c, cx, cy, cs * 0.8)
        elif k == 'batu': stone(c, cx, cy, cs * 0.75)
        elif k == 'kunci': key(c, cx, cy, cs * 0.8)
        elif k == 'pintu': door(c, cx, cy, cs * 0.8)
        else:
            c.setFillColor(T['acc']); c.circle(cx, cy, cs * 0.28, stroke=0, fill=1)
            text(c, cx, cy - 4.5, k, 13, 'CB', INK, 'c')
    return ytop - rows * cs

def cell_c(x, ytop, cs, p): return (x + (p[0] + 0.5) * cs, ytop - (p[1] + 0.5) * cs)

def path_line(c, x, ytop, cs, path, col=None):
    c.saveState(); c.setStrokeColor(col or T['main']); c.setLineWidth(3); c.setLineCap(1); c.setLineJoin(1)
    p = c.beginPath(); p.moveTo(*cell_c(x, ytop, cs, path[0]))
    for q in path[1:]: p.lineTo(*cell_c(x, ytop, cs, q))
    c.drawPath(p, stroke=1, fill=0)
    ex, ey = cell_c(x, ytop, cs, path[-1]); c.setFillColor(col or T['main']); c.circle(ex, ey, 4, stroke=0, fill=1)
    c.restoreState()

def checkbox_list(c, x, y, items, w, cols=2, size=11, rowh=17, marks=None):
    cw = w / cols
    rows = (len(items) + cols - 1) // cols
    for i, it in enumerate(items):
        q, r = i // rows, i % rows
        xx, yy = x + q * cw, y - r * rowh
        box(c, xx, yy - 11, 12, white, 2)
        if marks and i in marks:
            c.setStrokeColor(GREEN); c.setLineWidth(2); c.line(xx + 2.5, yy - 5, xx + 5, yy - 9); c.line(xx + 5, yy - 9, xx + 10, yy - 1)
        text(c, xx + 18, yy - 9.5, it, size)
    return y - rows * rowh

def options(c, x, y, opts, w, cols=1, size=10.8, rowh=16):
    """pilihan ganda, dibaca baris demi baris (A B / C D)"""
    cw = w / cols; rows = (len(opts) + cols - 1) // cols
    for r in range(rows):
        hs = [para_h(o, cw - 22, sty(size, size * 1.2)) for o in opts[r * cols:(r + 1) * cols]]
        for q, o in enumerate(opts[r * cols:(r + 1) * cols]):
            i = r * cols + q; xx = x + q * cw
            c.setStrokeColor(MUTED); c.setLineWidth(0.8); c.setFillColor(white); c.circle(xx + 7, y - 6, 7, stroke=1, fill=1)
            text(c, xx + 7, y - 9.5, 'ABCD'[i], 9.5, 'CB', INK, 'c')
            para(c, o, xx + 19, y + 1, cw - 22, sty(size, size * 1.2))
        y -= max(rowh, max(hs) + 4)
    return y

# ================================================================ lembar
SHEETS = []
def sheet(**kw):
    def deco(f):
        kw['draw'] = f; SHEETS.append(kw); return f
    return deco

# ---------------------------------------------------------------- K1
@sheet(code='K1', title='Pecah Jadi Kecil', kind='BERPIKIR KOMPUTASIONAL',
       materi='berpikir komputasional, dekomposisi (memecah masalah besar menjadi bagian kecil).',
       intro='<b>Tahukah kamu?</b> Programmer tidak membuat aplikasi sekaligus. Masalah besar dipecah dulu menjadi bagian kecil yang mudah dikerjakan. Cara ini disebut <b>dekomposisi</b>.',
       kunci=[('1', 'Membuat kue bolu: <b>A</b>. Meminjam meja: <b>B</b>. Membuat poster: <b>C</b>. Menghitung uang kembalian: <b>A</b>. Menyapu halaman sekolah: <b>B</b>. Mengumumkan lewat grup kelas: <b>C</b>.', 'Nilai 2 jika 5-6 benar, 1 jika 3-4 benar.'),
              ('2', 'Urutan: <b>Siapkan pot berisi tanah (1), Buat lubang kecil (2), Masukkan biji (3), Tutup dengan tanah (4), Siram dengan air (5)</b>.', 'Nilai 2 jika semua urut, 1 jika hanya satu pasangan tertukar.'),
              ('3', 'Jawaban bebas. Contoh: <b>membereskan tempat tidur, menyusun buku dan mainan, menyapu lantai</b>.', 'Nilai 2 jika ada 3 bagian yang masuk akal dan berbeda.'),
              ('4', '<b>B</b>. Masalah kecil lebih mudah diselesaikan dan bisa dibagi ke beberapa orang.', ''),
              ('5', 'Dikerjakan 4 anak bersamaan: <b>15 menit</b> (tugas terlama). Dikerjakan 1 anak: 10 + 15 + 8 + 5 = <b>38 menit</b>.', 'Masing-masing 1 poin.')],
       tips='Ajak anak memecah kegiatan sehari-hari, misalnya bersiap sekolah atau membuat mi, menjadi langkah kecil. Kemampuan ini sama dengan langkah pertama membuat program.')
def k1(c, y):
    y = task(c, y, 1, 'Kelas 6 akan membuat bazar. Masalah besar ini dipecah menjadi tiga bagian: <b>A. Dagangan</b>, <b>B. Tempat</b>, <b>C. Promosi</b>. Tulis huruf A, B, atau C di kotak.')
    items = ['Membuat kue bolu', 'Meminjam meja', 'Membuat poster', 'Menghitung uang kembalian', 'Menyapu halaman sekolah', 'Mengumumkan lewat grup kelas']
    cw = (W - 2 * M - 26) / 2
    for i, it in enumerate(items):
        q, r = i % 2, i // 2
        xx, yy = M + 26 + q * cw, y - r * 22
        box(c, xx, yy - 15, 17); text(c, xx + 26, yy - 11, it, 11)
    y -= 3 * 22 + 10
    y = task(c, y, 2, 'Langkah menanam biji cabai ini teracak. Tulis nomor urut 1 sampai 5 di kotak.')
    langkah = ['Tutup dengan tanah', 'Siapkan pot berisi tanah', 'Siram dengan air', 'Masukkan biji', 'Buat lubang kecil']
    bw = (W - 2 * M - 26) / 5
    for i, it in enumerate(langkah):
        xx = M + 26 + i * bw
        card(c, xx, y - 46, bw - 8, 46, T['tint'])
        box(c, xx + (bw - 8) / 2 - 9, y - 22, 18)
        para(c, it, xx + 4, y - 24, bw - 16, sty(9.8, 11.5, align=1))
    y -= 58
    y = task(c, y, 3, 'Pecah masalah <i>"merapikan kamar"</i> menjadi tiga bagian kecil.')
    for i in range(3):
        blank(c, M + 26, y - 12 - i * 20, W - 2 * M - 26, f'{i + 1}.')
    y -= 3 * 20 + 6
    y = task(c, y, 4, 'Mengapa masalah besar sebaiknya dipecah menjadi bagian kecil?')
    y = options(c, M + 26, y, ['Supaya pekerjaan terlihat lebih banyak.', 'Supaya tiap bagian lebih mudah diselesaikan dan bisa dibagi ke beberapa orang.',
                               'Supaya tidak perlu membuat rencana.', 'Supaya pekerjaan selesai lebih lama.'], W - 2 * M - 26, cols=2, rowh=26) - 4
    y = task(c, y, 5, 'Piket kelas dipecah menjadi empat tugas. Lihat lama setiap tugas.')
    tugas = [('Menyapu', 10), ('Mengepel', 15), ('Mengelap jendela', 8), ('Membuang sampah', 5)]
    bw = (W - 2 * M - 26) / 4
    for i, (t_, m) in enumerate(tugas):
        xx = M + 26 + i * bw
        card(c, xx, y - 34, bw - 8, 34, T['tint'])
        text(c, xx + (bw - 8) / 2, y - 14, t_, 10.5, 'CB', INK, 'c'); text(c, xx + (bw - 8) / 2, y - 28, f'{m} menit', 10.5, 'C', INK, 'c')
    y -= 48
    blank(c, M + 26, y, W - 2 * M - 26, 'a. Jika 4 anak mengerjakan bersamaan, piket selesai dalam berapa menit?')
    blank(c, M + 26, y - 20, W - 2 * M - 26, 'b. Jika 1 anak mengerjakan semuanya sendiri, butuh berapa menit?')
    return y - 26

# ---------------------------------------------------------------- K2
@sheet(code='K2', title='Temukan Polanya', kind='BERPIKIR KOMPUTASIONAL',
       materi='berpikir komputasional, pengenalan pola pada gambar, bilangan, warna, dan sandi.',
       intro='<b>Tahukah kamu?</b> Komputer sangat pandai mengulang pola. Kalau kita menemukan pola, kita cukup menulis aturannya sekali. Ini disebut <b>pengenalan pola</b>.',
       kunci=[('1', 'Dua gambar berikutnya: <b>lingkaran merah, lalu segitiga biru</b>. Polanya: lingkaran, segitiga, segitiga.', 'Nilai 1 per gambar.'),
              ('2', f'a. <b>{L.K2_SEQ1_N[4]}, {L.K2_SEQ1_N[5]}</b> (selalu tambah 4).  b. <b>{L.K2_SEQ2[4]}</b> (selalu kali 2).', 'Nilai 1 per baris.'),
              ('3', 'Baris 5: warnai <b>kotak ke-2 dan ke-5</b>. Setiap baris turun, kotak berwarna bergeser satu ke kanan.', ''),
              ('4', f'a. KODE menjadi <b>{L.K2_SANDI_ENC[1]}</b>.  b. {L.K2_SANDI_DEC[0]} artinya <b>{L.K2_SANDI_DEC[1]}</b>.', 'Nilai 1 per bagian.'),
              ('5', f'Gambar ke-4 butuh <b>{L.K2_TANGGA[3]} kotak</b>, gambar ke-5 butuh <b>{L.K2_TANGGA[4]} kotak</b>. Setiap gambar menambah satu tingkat.', 'Nilai 1 per jawaban.')],
       tips='Ajak anak mencari pola di sekitar rumah, misalnya motif batik, ubin lantai, atau jadwal sampah. Tanyakan: "Kalau begitu, berikutnya apa?"')
def k2(c, y):
    y = task(c, y, 1, 'Gambar dua bentuk berikutnya di kotak kosong.')
    seq = ['o', 't', 't', 'o', 't', 't', 'o', 't', 't', '?', '?']
    s = 28; x = M + 26
    for k in seq:
        if k == '?': box(c, x, y - s - 2, s)
        elif k == 'o': c.setFillColor(RED); c.setStrokeColor(INK); c.setLineWidth(0.8); c.circle(x + s / 2, y - s / 2 - 2, s * 0.4, stroke=1, fill=1)
        else:
            p = c.beginPath(); p.moveTo(x + s / 2, y - 4); p.lineTo(x + s * 0.92, y - s); p.lineTo(x + s * 0.08, y - s); p.close()
            c.setFillColor(BLUE); c.setStrokeColor(INK); c.drawPath(p, stroke=1, fill=1)
        x += s + 8
    y -= s + 14
    y = task(c, y, 2, 'Lanjutkan pola bilangan.')
    a = ', '.join(str(n) for n in L.K2_SEQ1_N[:4]); b = ', '.join(str(n) for n in L.K2_SEQ2[:4])
    text(c, M + 26, y - 10, f'a.   {a},', 12.5, 'CB'); w_ = pdfmetrics.stringWidth(f'a.   {a},', 'CB', 12.5)
    blank(c, M + 32 + w_, y - 10, 40); text(c, M + 76 + w_, y - 10, ',', 12.5, 'CB'); blank(c, M + 84 + w_, y - 10, 40)
    text(c, M + 300, y - 10, f'b.   {b},', 12.5, 'CB'); w_ = pdfmetrics.stringWidth(f'b.   {b},', 'CB', 12.5)
    blank(c, M + 306 + w_, y - 10, 46)
    y -= 26
    y = task(c, y, 3, 'Perhatikan pola warna pada baris 1 sampai 4. Warnai kotak yang tepat pada baris 5.', w=W - 2 * M)
    cs = 22; gx = M + 60
    for r in range(5):
        text(c, gx - 10, y - (r + 0.5) * cs - 4, f'{r + 1}', 10.5, 'C', MUTED, 'r')
        for q in range(7):
            filled = L.K2_GRID[r][q] and r < 4
            c.setFillColor(Color(0.42, 0.30, 0.74) if filled else white); c.setStrokeColor(LINE if r < 4 else MUTED); c.setLineWidth(0.8)
            c.rect(gx + q * cs, y - (r + 1) * cs, cs, cs, stroke=1, fill=1)
    # tugas 4 di sebelah kanan grid
    x4 = gx + 7 * cs + 40; w4 = W - M - x4
    yy = task(c, y, 4, 'Sandi geser 2: setiap huruf diganti huruf dua langkah sesudahnya.', x=x4, w=w4)
    text(c, x4 + 26, yy - 10, 'A \u2192 C,   B \u2192 D,   C \u2192 E, ...', 11, 'C', MUTED)
    blank(c, x4 + 26, yy - 32, w4 - 26, 'a. KODE menjadi')
    text(c, x4 + 26, yy - 54, f'b. {L.K2_SANDI_DEC[0]} artinya', 11); blank(c, x4 + 26, yy - 74, w4 - 26)
    y -= 5 * cs + 14
    y = task(c, y, 5, 'Bangunan tangga dari kotak. Berapa kotak untuk gambar ke-4 dan ke-5?')
    s = 13; x = M + 30
    for n in range(1, 4):
        for col in range(n):
            for h in range(col + 1):
                c.setFillColor(Color(1.0, 0.80, 0.25)); c.setStrokeColor(INK); c.setLineWidth(0.7)
                c.rect(x + col * s, y - 52 + h * s, s, s, stroke=1, fill=1)
        text(c, x + n * s / 2, y - 66, f'gambar ke-{n}', 9.5, 'C', MUTED, 'c')
        x += n * s + 40
    blank(c, x + 10, y - 26, W - M - x - 10, 'Gambar ke-4:')
    blank(c, x + 10, y - 50, W - M - x - 10, 'Gambar ke-5:')
    return y - 72

# ---------------------------------------------------------------- K3
@sheet(code='K3', title='Ambil yang Penting', kind='BERPIKIR KOMPUTASIONAL',
       materi='berpikir komputasional, abstraksi (memilih informasi penting dan membuang yang tidak perlu), membaca peta sederhana.',
       intro='<b>Tahukah kamu?</b> Peta di HP tidak menggambar setiap pohon dan genteng rumah. Peta hanya memuat yang penting untuk mencari jalan. Memilih yang penting disebut <b>abstraksi</b>.',
       kunci=[('1', 'Centang: <b>belok kiri di masjid; perpustakaan ada di kanan, sesudah balai desa; jaraknya sekitar 500 meter</b>.', 'Nilai 2 jika ketiganya dicentang tanpa yang lain, 1 jika ada satu salah.'),
              ('2', 'Centang: <b>punya dua roda, punya pedal, punya setang</b>. Warna dan ukuran berbeda-beda, jadi bukan ciri umum.', 'Nilai 2 jika ketiganya benar tanpa yang lain.'),
              ('3', 'Rute terpendek: <b>Rumah - Masjid - Balai desa - Sekolah = 2 + 2 + 2 = 6 km</b>. Rute lain lebih jauh (Rumah - Pasar - Sekolah 7 km).', 'Nilai 1 rute, 1 jarak.'),
              ('4', '<b>C</b>. Abstraksi.', ''),
              ('5', '<b>B</b>. Ukuran kaki dan jenis olahraga.', '')],
       tips='Saat bepergian, minta anak menggambar denah sederhana dari rumah ke sekolah dengan simbol buatannya sendiri. Bahas apa saja yang tidak perlu digambar.')
def k3(c, y):
    y = task(c, y, 1, 'Raka menjelaskan jalan ke perpustakaan desa kepada temannya. Centang informasi yang <b>penting</b> untuk menunjukkan jalan.')
    items = ['Belok kiri di masjid', 'Rumah Pak RT bercat hijau', 'Perpustakaan ada di kanan, sesudah balai desa',
             'Kemarin di jalan itu hujan deras', 'Jaraknya sekitar 500 meter', 'Raka suka membaca komik']
    y = checkbox_list(c, M + 26, y, items, W - 2 * M - 26, cols=2) - 8
    y = task(c, y, 2, 'Sepeda ada yang merah, biru, besar, dan kecil. Centang <b>ciri yang dimiliki semua sepeda</b>.')
    items = ['Punya dua roda', 'Berwarna merah', 'Punya pedal', 'Tingginya 1 meter', 'Punya setang', 'Ada keranjang di depan']
    y = checkbox_list(c, M + 26, y, items, W - 2 * M - 26, cols=3) - 8
    y = task(c, y, 3, 'Peta ini hanya memuat tempat dan jarak (km). Cari rute <b>terpendek</b> dari Rumah ke Sekolah.')
    gx, gy, sx, sy = M + 50, y - 132, 104, 54
    pos = {k: (gx + v[0] * sx, gy + v[1] * sy) for k, v in L.K3_NODES.items()}
    c.setStrokeColor(MUTED); c.setLineWidth(2)
    for (a, b, d) in L.K3_EDGES:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        c.setStrokeColor(MUTED); c.line(x1, y1, x2, y2)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(1); c.circle(mx, my, 8, stroke=1, fill=1)
        text(c, mx, my - 3.8, str(d), 10.5, 'CB', INK, 'c'); c.setLineWidth(2)
    for k, (px, py) in pos.items():
        tw = pdfmetrics.stringWidth(k, 'CB', 10.5) + 14
        c.setFillColor(T['mid'] if k not in ('Rumah', 'Sekolah') else T['acc']); c.setStrokeColor(INK); c.setLineWidth(0.8)
        c.roundRect(px - tw / 2, py - 10, tw, 20, 9, stroke=1, fill=1); text(c, px, py - 3.8, k, 10.5, 'CB', INK, 'c')
    x3 = gx + 3.3 * sx + 10
    blank(c, x3, y - 40, W - M - x3, 'Rute:'); blank(c, x3, y - 62, W - M - x3)
    blank(c, x3, y - 90, W - M - x3, 'Jaraknya:')
    y -= 150
    y = task(c, y, 4, 'Membuat peta yang hanya berisi jalan dan tempat penting, tanpa pohon dan warna genteng, disebut ...')
    y = options(c, M + 26, y, ['dekomposisi', 'perulangan', 'abstraksi', 'debugging'], W - 2 * M - 26, cols=4) - 6
    y = task(c, y, 5, 'Dina akan membeli sepatu olahraga di toko daring. Informasi apa yang <b>paling penting</b> ia pilih?')
    y = options(c, M + 26, y, ['Warna kotak sepatu dan nama penjualnya', 'Ukuran kaki dan jenis olahraga', 'Foto model yang memakai sepatu', 'Jumlah lampu di toko'], W - 2 * M - 26, cols=2)
    return y

# ---------------------------------------------------------------- K4
@sheet(code='K4', title='Robot Mencari Jalan', kind='ALGORITMA',
       materi='algoritma pemrograman, menyusun dan menjalankan urutan perintah (instruksi) secara tepat.',
       intro='<b>Tahukah kamu?</b> <b>Algoritma</b> adalah urutan langkah yang jelas untuk menyelesaikan masalah. Robot di lembar ini hanya mengerti empat perintah: '
             'satu kotak ke atas \u2191, ke bawah \u2193, ke kiri \u2190, dan ke kanan \u2192. Robot tidak bisa melewati batu.',
       kunci=[('1', '<b>A</b>. Jejak robot: naik 2, kanan 3, naik 2, kiri 1.', ''),
              ('2', 'Terpendek <b>7 langkah</b>, contoh: <b>\u2193 \u2193 \u2192 \u2192 \u2192 \u2191 \u2192</b>.', 'Nilai 2 untuk program 7 langkah yang sampai ke kunci tanpa menabrak batu. Nilai 1 jika sampai tapi lebih dari 7 langkah.'),
              ('3', 'Terpendek <b>5 langkah</b>: <b>\u2193 \u2193 \u2193 \u2193 \u2192</b>.', 'Nilai 2 untuk 5 langkah yang benar. Nilai 1 jika sampai tapi lebih panjang.'),
              ('4', 'a. <b>gelas C</b>.  b. <b>gelas A</b>.  c. <b>gelas B</b>.', 'Kuncinya memakai gelas kosong C sebagai tempat sementara.'),
              ('5', '<b>D</b>. Langkahnya jelas, urut, dan ada akhirnya.', '')],
       tips='Mainkan "robot manusia": anak memberi perintah langkah demi langkah, orang tua menjalankannya persis sesuai kata-kata. Perintah yang kurang jelas akan cepat ketahuan.',
       kunci_draw='k4')
def k4(c, y):
    cs = 26
    g = L.K4G1; y0 = y
    y = task(c, y, 1, 'Jalankan program ini dari posisi robot. Robot berhenti di huruf apa?', w=W / 2 - M - 6)
    prog(c, M + 26, y - 20, list(g['prog']), 18)
    items = {p: 'batu' for p in g['batu']}; items[g['start']] = 'robot'
    for k, v in g['labels'].items(): items[v] = k
    gb = grid(c, M + 26, y - 30, 6, 6, cs, items)
    blank(c, M + 26, gb - 18, 150, 'Robot berhenti di huruf')
    g2 = L.K4G2; x2 = W / 2 + 6
    y2 = task(c, y0, 2, 'Tulis program <b>terpendek</b> agar robot mengambil kunci.', x=x2, w=W - M - x2)
    items = {p: 'batu' for p in g2['batu']}; items[g2['start']] = 'robot'; items[g2['kunci']] = 'kunci'; items[g2['pintu']] = 'pintu'
    gb2 = grid(c, x2 + 26, y2 - 4, 6, 6, cs, items)
    s = 17
    for i in range(9): box(c, x2 + 26 + i * (s + 3), gb2 - 24, s)
    y = min(gb - 30, gb2 - 30)
    y = task(c, y, 3, 'Dari kunci, robot menuju pintu. Tulis program terpendeknya.')
    for i in range(9): box(c, M + 26 + i * (s + 3), y - 20, s)
    y -= 32
    y = task(c, y, 4, 'Gelas A berisi teh dan gelas B berisi susu. Kita ingin menukar isinya. Ada gelas C yang kosong. Lengkapi algoritmanya.')
    cols = [('A', Color(0.75, 0.45, 0.20)), ('B', Color(1.0, 0.97, 0.88)), ('C', None)]
    for i, (n, col) in enumerate(cols):
        gx = M + 34 + i * 46
        c.setStrokeColor(INK); c.setLineWidth(1)
        p = c.beginPath(); p.moveTo(gx, y - 6); p.lineTo(gx + 4, y - 50); p.lineTo(gx + 26, y - 50); p.lineTo(gx + 30, y - 6)
        if col:
            c.setFillColor(col); q = c.beginPath(); q.moveTo(gx + 1.4, y - 20); q.lineTo(gx + 4, y - 50); q.lineTo(gx + 26, y - 50); q.lineTo(gx + 28.6, y - 20); q.close(); c.drawPath(q, stroke=0, fill=1)
        c.drawPath(p, stroke=1, fill=0)
        text(c, gx + 15, y - 64, n, 11, 'CB', INK, 'c')
    lx = M + 190
    for i, (a, b) in enumerate([('teh di gelas A', None), ('susu di gelas B', None), ('teh di gelas C', None)]):
        yy = y - 12 - i * 22
        t_ = f'{i + 1}. Tuang {a} ke'
        text(c, lx, yy, t_, 11); blank(c, lx + pdfmetrics.stringWidth(t_, 'C', 11) + 6, yy, 90)
    y -= 78
    y = task(c, y, 5, 'Algoritma yang baik memiliki ciri ...')
    y = options(c, M + 26, y, ['langkahnya boleh diacak', 'langkahnya sangat panjang', 'hanya bisa dipahami pembuatnya', 'langkahnya jelas, urut, dan ada akhirnya'], W - 2 * M - 26, cols=2)
    return y

# ---------------------------------------------------------------- K5
@sheet(code='K5', title='Ulangi Saja!', kind='ALGORITMA',
       materi='algoritma pemrograman, perulangan (loop), termasuk perulangan di dalam perulangan.',
       intro='<b>Tahukah kamu?</b> Daripada menulis perintah yang sama berkali-kali, programmer memakai <b>perulangan</b>. '
             'Contoh: <i>ulangi 3 kali [\u2192]</i> sama dengan \u2192 \u2192 \u2192.',
       kunci=[('1', 'a. <b>ulangi 4 kali [\u2192]</b>, lalu <b>ulangi 3 kali [\u2191]</b>.  b. <b>ulangi 3 kali [\u2192 \u2193]</b>.', 'Nilai 1 per bagian.'),
              ('2', '<b>B</b>. Robot bergerak kanan-atas sebanyak 3 kali.', ''),
              ('3', 'a. <b>persegi</b>.  b. <b>120\u00b0</b> (360\u00b0 dibagi 3).', 'Nilai 1 per bagian.'),
              ('4', f'Biru <b>8 manik</b>, semuanya <b>12 manik</b>.', 'Nilai 1 per jawaban.'),
              ('5', 'Tepuk <b>6 kali</b>, hentak <b>2 kali</b>. Urutannya: tepuk tepuk tepuk hentak, tepuk tepuk tepuk hentak.', 'Nilai 1 per jawaban.')],
       tips='Cari perulangan dalam lagu atau senam: bagian mana yang diulang dan berapa kali? Coba tulis gerakan senam sebagai "ulangi ... kali".',
       kunci_draw='k5')
def k5(c, y):
    y = task(c, y, 1, 'Ringkas program panjang ini memakai perulangan. Isi angka dan panahnya.')
    x = prog(c, M + 26, y - 20, list('RRRRUUU'), 17)
    inline(c, x + 6, y - 15, ['=   ulangi', ('blank', 24), 'kali [\u2192],   lalu ulangi', ('blank', 24), 'kali [', ('box', 17), ']'])
    x = prog(c, M + 26, y - 46, list('RDRDRD'), 17)
    inline(c, x + 6, y - 41, ['=   ulangi', ('blank', 24), 'kali [', ('box', 17), ('box', 17), ']'])
    text(c, M + 14, y - 15, 'a.', 11, 'CB'); text(c, M + 14, y - 41, 'b.', 11, 'CB')
    y -= 62
    cs = 24; g = L.K5G
    y2 = task(c, y, 2, 'Robot menjalankan program di bawah. Robot berhenti di huruf apa?', w=W / 2 - M)
    prog(c, M + 26, y2 - 20, [('ulangi', 3, ['R', 'U'])], 17)
    items = {g['start']: 'robot'}
    for k, v in g['labels'].items(): items[v] = k
    gb = grid(c, M + 26, y2 - 30, 6, 6, cs, items)
    blank(c, M + 26, gb - 16, 140, 'Jawaban:')
    x3 = W / 2 + 10; w3 = W - M - x3
    y3 = task(c, y, 3, 'Pensil robot menggambar sambil berjalan (maju 5 artinya maju 5 cm).', x=x3, w=w3)
    card(c, x3 + 26, y3 - 40, w3 - 26, 38, T['tint'])
    text(c, x3 + 34, y3 - 16, 'ulangi 4 kali [maju 5, belok kanan 90\u00b0]', 10.5, 'CB')
    blank(c, x3 + 34, y3 - 32, w3 - 46, 'a. Gambarnya berbentuk')
    card(c, x3 + 26, y3 - 86, w3 - 26, 38, T['tint'])
    text(c, x3 + 34, y3 - 62, 'Segitiga sama sisi:', 10.5, 'CB')
    inline(c, x3 + 34, y3 - 78, ['ulangi 3 kali [maju 5, belok kanan', ('blank', 24), '\u00b0]'], 10.5)
    text(c, x3 + 26, y3 - 102, 'b. Isi titik-titik pada program segitiga.', 10, 'C', MUTED)
    # pensil gambar kecil
    y = gb - 30
    y = task(c, y, 4, 'Gelang manik dibuat dengan program: ulangi 4 kali [merah, biru, biru].')
    x = M + 30
    for k in range(4):
        for col in (RED, BLUE, BLUE):
            c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(0.7); c.circle(x + 7, y - 8, 6.5, stroke=1, fill=1); x += 15
        x += 4
    blank(c, x + 14, y - 12, 150, 'Manik biru:'); blank(c, x + 180, y - 12, W - M - x - 180, 'Semua manik:')
    y -= 28
    y = task(c, y, 5, 'Ini perulangan di dalam perulangan. Lakukan gerakannya, lalu hitung.')
    card(c, M + 26, y - 30, 300, 28, T['tint'])
    xx = M + 34
    text(c, xx, y - 20, 'ulangi 2 kali [  ulangi 3 kali [ tepuk ],  hentak  ]', 11.5, 'CB')
    blank(c, M + 26, y - 50, 140, 'Tepuk:'); blank(c, M + 190, y - 50, 140, 'Hentak:')
    return y - 56

# ---------------------------------------------------------------- K6
@sheet(code='K6', title='Kalau Begini, Maka Begitu', kind='ALGORITMA',
       materi='algoritma pemrograman, percabangan (jika-maka-jika tidak), diagram alir, dan syarat ganda "dan".',
       intro='<b>Tahukah kamu?</b> Program bisa memilih. Bentuknya: <b>jika</b> syarat benar <b>maka</b> lakukan ini, <b>jika tidak</b> lakukan itu. Ini disebut <b>percabangan</b>. '
             'Di diagram alir, pertanyaan digambar dengan bentuk belah ketupat.',
       kunci=[('1', 'Kotak A: <b>72, 91</b>. Kotak B: <b>18, 50, 44</b>. Kotak C: <b>35, 27</b>. Ingat: 50 tidak lebih dari 50, jadi masuk pertanyaan genap.', 'Nilai 2 jika semua benar, 1 jika ada 1-2 salah.'),
              ('2', 'Tuntas: <b>Ani (80), Citra (75), Dodi (90)</b>. Remedial: <b>Budi (74), Eka (60)</b>. Citra tuntas karena 75 \u2265 75.', 'Nilai 2 jika semua benar.'),
              ('3', 'Boleh masuk: <b>Fikri dan Indra</b>. Gita terlalu tinggi, Hana sudah 12 tahun.', 'Kedua syarat harus terpenuhi.'),
              ('4', '<b>C</b>. Berhenti.', ''),
              ('5', 'Jawaban bebas. Contoh: <b>Jika hari ini Senin, maka aku piket menyapu. Jika tidak, maka aku merapikan meja.</b>', 'Nilai 2 jika memuat jika, maka, dan jika tidak dengan masuk akal.')],
       tips='Bermain "jika-maka" di rumah: "Jika lampu merah, maka berhenti." Minta anak membuat aturan permainan sendiri dengan syarat "dan".')
def k6(c, y):
    y = task(c, y, 1, 'Mesin sortir memeriksa setiap angka dengan diagram alir ini. Tulis angka ke kotak A, B, atau C.')
    # diagram alir
    def diamond(cx, cy, w_, h_, t_):
        p = c.beginPath(); p.moveTo(cx, cy + h_ / 2); p.lineTo(cx + w_ / 2, cy); p.lineTo(cx, cy - h_ / 2); p.lineTo(cx - w_ / 2, cy); p.close()
        c.setFillColor(T['acc_t']); c.setStrokeColor(INK); c.setLineWidth(0.9); c.drawPath(p, stroke=1, fill=1)
        text(c, cx, cy - 4, t_, 10.5, 'CB', INK, 'c')
    def arr(x1, y1, x2, y2, lab=None):
        c.setStrokeColor(INK); c.setLineWidth(1); c.line(x1, y1, x2, y2)
        a = math.atan2(y2 - y1, x2 - x1)
        p = c.beginPath(); p.moveTo(x2, y2); p.lineTo(x2 - 7 * math.cos(a - 0.4), y2 - 7 * math.sin(a - 0.4)); p.lineTo(x2 - 7 * math.cos(a + 0.4), y2 - 7 * math.sin(a + 0.4)); p.close()
        c.setFillColor(INK); c.drawPath(p, stroke=0, fill=1)
        if lab: text(c, (x1 + x2) / 2 + 4, (y1 + y2) / 2 + 4, lab, 9.5, 'CB', T['main'])
    def outbox(cx, cy, t_):
        c.setFillColor(T['mid']); c.setStrokeColor(INK); c.roundRect(cx - 28, cy - 13, 56, 26, 6, stroke=1, fill=1)
        text(c, cx, cy - 4, t_, 11, 'CB', INK, 'c')
    fx = M + 40
    c.setFillColor(T['main']); c.roundRect(fx, y - 20, 62, 20, 10, stroke=0, fill=1); text(c, fx + 31, y - 14, 'Angka', 10.5, 'CB', white, 'c')
    d1 = (fx + 31, y - 56); diamond(d1[0], d1[1], 112, 44, 'Lebih dari 50?')
    arr(fx + 31, y - 20, d1[0], d1[1] + 22)
    outbox(d1[0] + 130, d1[1], 'Kotak A'); arr(d1[0] + 56, d1[1], d1[0] + 102, d1[1], 'ya')
    d2 = (d1[0], d1[1] - 62); diamond(d2[0], d2[1], 100, 44, 'Genap?')
    arr(d1[0], d1[1] - 22, d2[0], d2[1] + 22, 'tidak')
    outbox(d2[0] + 130, d2[1], 'Kotak B'); arr(d2[0] + 50, d2[1], d2[0] + 102, d2[1], 'ya')
    outbox(d2[0], d2[1] - 52, 'Kotak C'); arr(d2[0], d2[1] - 22, d2[0], d2[1] - 39, 'tidak')
    rx = M + 260; rw = W - M - rx
    card(c, rx, y - 30, rw, 26, T['tint'])
    text(c, rx + rw / 2, y - 21, 'Angka:   ' + '    '.join(str(n) for n in L.K6_ANGKA), 12, 'CB', INK, 'c')
    for i, k in enumerate('ABC'):
        yy = y - 62 - i * 34
        text(c, rx, yy, f'Kotak {k}:', 11, 'CB'); blank(c, rx + 50, yy, rw - 50)
    y = d2[1] - 52 - 24
    nx = M; nw = (W - 2 * M) / 2 - 8
    y2 = task(c, y, 2, 'Aturan: <b>jika</b> nilai \u2265 75 <b>maka</b> "Tuntas", <b>jika tidak</b> "Remedial". Lingkari hasilnya.', x=nx, w=nw)
    for i, (n, v) in enumerate(L.K6_NILAI):
        yy = y2 - 2 - i * 19
        text(c, nx + 30, yy - 10, f'{n}', 11); text(c, nx + 80, yy - 10, f'{v}', 11, 'CB')
        text(c, nx + 118, yy - 10, 'Tuntas  /  Remedial', 11)
    x3 = W / 2 + 8; w3 = W - M - x3
    y3 = task(c, y, 3, 'Kolam anak: boleh masuk <b>jika</b> tinggi di bawah 140 cm <b>dan</b> umur di bawah 12 tahun. Centang yang boleh.', x=x3, w=w3)
    for i, (n, t_, u) in enumerate(L.K6_KOLAM):
        yy = y3 - 2 - i * 19
        box(c, x3 + 28, yy - 12, 12); text(c, x3 + 46, yy - 10, n, 11, 'CB'); text(c, x3 + 96, yy - 10, f'{t_} cm, {u} tahun', 11)
    y = min(y2 - 5 * 19, y3 - 4 * 19) - 12
    y = task(c, y, 4, 'Aturan lampu lalu lintas: jika hijau maka jalan, jika kuning maka hati-hati, jika merah maka ...')
    y = options(c, M + 26, y, ['jalan lebih cepat', 'membunyikan klakson', 'berhenti', 'putar balik'], W - 2 * M - 26, cols=2) - 6
    y = task(c, y, 5, 'Buat satu aturan jika-maka-jika tidak untuk jadwal piketmu.')
    blank(c, M + 26, y - 12, W - 2 * M - 26, 'Jika'); blank(c, M + 26, y - 34, W - 2 * M - 26, 'maka'); blank(c, M + 26, y - 56, W - 2 * M - 26, 'jika tidak,')
    return y - 62

# ---------------------------------------------------------------- K7
@sheet(code='K7', title='Cari dan Perbaiki Bug', kind='ALGORITMA',
       materi='algoritma pemrograman, debugging (menemukan dan memperbaiki kesalahan langkah dalam program).',
       intro='<b>Tahukah kamu?</b> Kesalahan dalam program disebut <b>bug</b>. Mencari dan memperbaikinya disebut <b>debugging</b>. '
             'Caranya: jalankan program langkah demi langkah, lalu cari di langkah mana hasilnya mulai berbeda dari harapan.',
       kunci=[('1', 'Langkah ke-<b>5</b> salah. Robot menabrak batu. Seharusnya <b>\u2191</b>. Program benar: \u2192 \u2192 \u2191 \u2191 \u2191 \u2191 \u2192 \u2192.', 'Nilai 1 nomor langkah, 1 panah pengganti.'),
              ('2', 'Langkah yang salah tempat: <b>"Masukkan sikat gigi ke mulut dan sikat"</b> harus sesudah "Oleskan pasta gigi". Urutan benar: ambil sikat, oleskan pasta, sikat gigi, kumur, cuci sikat.', 'Nilai 2 jika langkah yang salah ditemukan dan dipindah dengan benar.'),
              ('3', 'a. Keluar angka <b>8</b> (4 \u00d7 2).  b. Ganti <b>ulangi 4 kali</b> menjadi <b>ulangi 5 kali</b>.', 'Nilai 1 per bagian.'),
              ('4', 'a. Program mencetak <b>"sejuk"</b> untuk 30 \u00b0C.  b. Ganti syarat menjadi <b>suhu \u2265 30</b> (lebih dari atau sama dengan 30).', 'Nilai 1 per bagian.'),
              ('5', '<b>A</b>. Menjalankan program langkah demi langkah.', '')],
       tips='Saat anak salah mengerjakan soal, ajak "debugging": baca ulang langkahnya satu per satu sampai ketemu langkah yang salah. Salah itu wajar, yang penting tahu cara mencarinya.',
       kunci_draw='k7')
def k7(c, y):
    g = L.K7G; cs = 24
    y1 = task(c, y, 1, 'Program ini seharusnya membawa robot ke bintang, tetapi ada satu langkah yang salah. Langkah ke berapa, dan seharusnya panah apa?', w=W / 2 - M + 30)
    x = M + 26
    for i, t_ in enumerate(g['prog_bug']):
        tile(c, x, y1 - 22, 18, t_); text(c, x + 9, y1 - 34, str(i + 1), 9, 'C', MUTED, 'c'); x += 22
    items = {p: 'batu' for p in g['batu']}; items[g['start']] = 'robot'; items[g['bintang']] = 'bintang'
    gb = grid(c, M + 26, y1 - 44, 6, 6, cs, items)
    blank(c, M + 26 + 6 * cs + 12, y1 - 80, W / 2 - (M + 26 + 6 * cs + 12) + 30, 'Langkah ke-')
    text(c, M + 26 + 6 * cs + 12, y1 - 112, 'Seharusnya:', 11); box(c, M + 26 + 6 * cs + 80, y1 - 118, 20)
    x2 = W / 2 + 46; w2 = W - M - x2
    y2 = task(c, y, 2, 'Ada satu langkah di tempat yang salah. Lingkari, lalu beri panah ke tempat yang benar.', x=x2, w=w2)
    steps = ['Ambil sikat gigi', 'Masukkan sikat gigi ke mulut dan sikat', 'Oleskan pasta gigi', 'Berkumur dengan air', 'Cuci sikat gigi']
    for i, s_ in enumerate(steps):
        yy = y2 - 4 - i * 28
        card(c, x2 + 26, yy - 22, w2 - 26, 22, T['tint'])
        para(c, f'{i + 1}. {s_}', x2 + 32, yy - 4, w2 - 36, sty(10.2, 11.5))
    y = gb - 18
    y = task(c, y, 3, 'Program ini seharusnya menampilkan angka 10.')
    card(c, M + 26, y - 58, 220, 56, T['tint'])
    for i, l in enumerate(['nilai = 0', 'ulangi 4 kali [ nilai = nilai + 2 ]', 'tampilkan nilai']):
        text(c, M + 36, y - 16 - i * 16, l, 11, 'CB')
    blank(c, M + 270, y - 18, W - 2 * M - 244, 'a. Angka yang keluar:')
    blank(c, M + 270, y - 46, W - 2 * M - 244, 'b. Perbaikannya:')
    y -= 72
    y = task(c, y, 4, 'Program cuaca ini seharusnya mencetak "panas" untuk suhu 30 \u00b0C atau lebih.')
    card(c, M + 26, y - 58, 220, 56, T['tint'])
    for i, l in enumerate(['jika suhu > 30', '     maka cetak "panas"', 'jika tidak, cetak "sejuk"']):
        text(c, M + 36, y - 16 - i * 16, l, 11, 'CB')
    blank(c, M + 270, y - 18, W - 2 * M - 244, 'a. Untuk 30 \u00b0C tercetak:')
    blank(c, M + 270, y - 46, W - 2 * M - 244, 'b. Perbaikannya:')
    y -= 72
    y = task(c, y, 5, 'Cara terbaik untuk mencari bug adalah ...')
    y = options(c, M + 26, y, ['menjalankan program langkah demi langkah', 'menghapus semua program lalu menyerah', 'menebak-nebak tanpa membaca', 'menyalahkan komputer'], W - 2 * M - 26, cols=2)
    return y

# ---------------------------------------------------------------- K8
@sheet(code='K8', title='Lukis dengan Kode', kind='DATA DAN KA',
       materi='literasi digital, gambar digital sebagai piksel, menyimpan gambar sebagai kode (data).',
       intro='<b>Tahukah kamu?</b> Gambar di layar tersusun dari kotak kecil bernama <b>piksel</b>. Komputer menyimpan gambar sebagai kode. '
             'Di lembar ini, <b>3M</b> berarti "3 kotak merah" dan <b>2P</b> berarti "2 kotak putih (kosong)". Baca setiap baris dari kiri ke kanan.',
       kunci=[('1', 'Gambarnya <b>hati</b> berwarna merah dengan satu titik putih berkilau. Lihat gambar di bawah.', 'Nilai 2 jika semua baris benar, 1 jika ada 1-2 baris salah.'),
              ('2', f'Ada <b>{sum(r.count("M") for r in L.K8_HATI)}</b> kotak merah dan <b>{100 - sum(r.count("M") for r in L.K8_HATI)}</b> kotak putih. Seluruhnya 10 \u00d7 10 = 100 piksel.', 'Nilai 1 per jawaban.'),
              ('3', 'Kode panah: ' + ',  '.join(f'baris {i + 1}: <b>{L.rle(r)}</b>' for i, r in enumerate(L.K8_PANAH)) + '.', 'Nilai 2 jika 5 baris benar, 1 jika 3-4 benar.'),
              ('4', '<b>B</b>. Kodenya lebih pendek, jadi lebih hemat tempat.', ''),
              ('5', 'Jawaban bebas. Periksa: setiap baris berjumlah 5 kotak dan kodenya cocok dengan gambar.', 'Nilai 2 jika gambar dan kode cocok.')],
       tips='Gambar di HP juga tersusun dari piksel. Coba perbesar sebuah foto sampai kotak-kotaknya terlihat, lalu tunjukkan kepada anak.',
       kunci_draw='k8')
def k8(c, y):
    cs = 23
    y1 = task(c, y, 1, 'Warnai kotak sesuai kode di setiap baris. Pakai pensil warna merah.', w=W - 2 * M)
    gx = M + 26
    for r in range(10):
        text(c, gx + 10 * cs + 14, y1 - (r + 0.5) * cs - 4, L.rle(L.K8_HATI[r]), 11.5, 'CB')
        text(c, gx - 6, y1 - (r + 0.5) * cs - 4, str(r + 1), 9.5, 'C', MUTED, 'r')
        for q in range(10):
            c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(0.7); c.rect(gx + q * cs, y1 - (r + 1) * cs, cs, cs, stroke=1, fill=1)
    c.setStrokeColor(INK); c.setLineWidth(1.1); c.rect(gx, y1 - 10 * cs, 10 * cs, 10 * cs, stroke=1, fill=0)
    x2 = gx + 10 * cs + 120; w2 = W - M - x2
    yy = task(c, y1 + 4, 2, 'Setelah diwarnai, hitung kotaknya.', x=x2, w=w2)
    blank(c, x2 + 26, yy - 12, w2 - 26, 'Kotak merah:'); blank(c, x2 + 26, yy - 36, w2 - 26, 'Kotak putih:')
    yy -= 54
    yy = task(c, yy, 4, 'Mengapa kode "10M" lebih baik daripada menulis M sepuluh kali?', x=x2, w=w2)
    options(c, x2 + 26, yy, ['Lebih berwarna', 'Lebih pendek, jadi hemat tempat', 'Lebih sulit dibaca', 'Tidak ada bedanya'], w2 - 26, cols=1, rowh=15)
    y = y1 - 10 * cs - 16
    cs2 = 22
    y3 = task(c, y, 3, 'Tulis kode untuk gambar panah ini. H = hitam, P = putih.', w=W / 2 - M)
    for r, row in enumerate(L.K8_PANAH):
        for q, ch in enumerate(row):
            c.setFillColor(INK if ch == 'H' else white); c.setStrokeColor(LINE); c.setLineWidth(0.7)
            c.rect(M + 26 + q * cs2, y3 - (r + 1) * cs2, cs2, cs2, stroke=1, fill=1)
        text(c, M + 26 + 5 * cs2 + 10, y3 - (r + 0.5) * cs2 - 4, f'{r + 1}.', 10.5, 'C', MUTED)
        blank(c, M + 26 + 5 * cs2 + 24, y3 - (r + 0.5) * cs2 - 4, W / 2 - (M + 26 + 5 * cs2 + 24) - 14)
    x5 = W / 2 + 6; w5 = W - M - x5
    y5 = task(c, y, 5, 'Buat gambarmu sendiri di kotak 5 \u00d7 5, lalu tulis kodenya.', x=x5, w=w5)
    for r in range(5):
        for q in range(5):
            c.setFillColor(white); c.setStrokeColor(LINE); c.rect(x5 + 26 + q * cs2, y5 - (r + 1) * cs2, cs2, cs2, stroke=1, fill=1)
        blank(c, x5 + 26 + 5 * cs2 + 10, y5 - (r + 0.5) * cs2 - 4, w5 - 26 - 5 * cs2 - 12)
    return min(y3, y5) - 5 * cs2 - 8

# ---------------------------------------------------------------- K9
@sheet(code='K9', title='Rahasia Angka Biner', kind='DATA DAN KA',
       materi='literasi digital, bilangan biner (angka 0 dan 1) sebagai cara komputer menyimpan data.',
       intro='<b>Tahukah kamu?</b> Komputer hanya mengenal dua keadaan: menyala (<b>1</b>) dan mati (<b>0</b>). Dengan kartu titik 8, 4, 2, 1, '
             'angka biasa bisa ditulis sebagai <b>bilangan biner</b>. Kartu terbuka = 1, kartu tertutup = 0. Contoh: 6 = 4 + 2 = <b>0110</b>.',
       kunci=[('1', ';  '.join(f'{n} = <b>{L.biner(n)}</b>' for n in L.K9_KE_BINER) + '.', 'Nilai 2 jika 4 benar, 1 jika 2-3 benar.'),
              ('2', ';  '.join(f'{b} = <b>{int(b, 2)}</b>' for b in L.K9_KE_DES) + '.', 'Nilai 2 jika 3 benar, 1 jika 2 benar.'),
              ('3', 'a. <b>15</b> (8 + 4 + 2 + 1).  b. Kartu kelima berisi <b>16</b> titik, angka terbesar <b>31</b>.', 'Nilai 1 per bagian.'),
              ('4', 'Kata rahasianya <b>' + L.K9_KATA + '</b>  (' + ', '.join(f'{format(ord(ch) - 64, "05b")} = {ord(ch) - 64} = {ch}' for ch in L.K9_KATA) + ').', 'Nilai 2 jika kata benar, 1 jika 4-5 huruf benar.'),
              ('5', f'Lampu {L.K9_LAMPU} = 8 + 2 + 1 = <b>{int(L.K9_LAMPU, 2)}</b>.', '')],
       tips='Buat 5 kartu dari kertas bekas berisi 1, 2, 4, 8, dan 16 titik. Tebak-tebakan angka dengan membalik kartu sangat seru dimainkan berdua.',
       kunci_draw=None)
def k9(c, y):
    # kartu titik
    xs = M + 40; cw, ch = 86, 64
    for i, n in enumerate([8, 4, 2, 1]):
        x = xs + i * (cw + 30)
        c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(1); c.roundRect(x, y - ch, cw, ch, 6, stroke=1, fill=1)
        cols = {8: 4, 4: 2, 2: 2, 1: 1}[n]; rows = (n + cols - 1) // cols
        for k in range(n):
            q, r = k % cols, k // cols
            dx = x + cw / 2 + (q - (cols - 1) / 2) * 15; dy = y - ch / 2 - 6 + ((rows - 1) / 2 - r) * 15
            c.setFillColor(T['main']); c.circle(dx, dy + 6, 5, stroke=0, fill=1)
        text(c, x + cw / 2, y - ch - 14, f'{n} titik', 10, 'CB', MUTED, 'c')
    y -= ch + 26
    y = task(c, y, 1, 'Tulis angka ini dalam bilangan biner 4 angka.')
    bw = (W - 2 * M - 26) / 4
    for i, n in enumerate(L.K9_KE_BINER):
        x = M + 26 + i * bw
        text(c, x, y - 12, f'{n}  =', 13, 'CB')
        for k in range(4): box(c, x + 34 + k * 20, y - 17, 17)
    y -= 34
    y = task(c, y, 2, 'Ubah bilangan biner menjadi angka biasa.')
    bw = (W - 2 * M - 26) / 3
    for i, b in enumerate(L.K9_KE_DES):
        x = M + 26 + i * bw
        text(c, x, y - 12, f'{b}  =', 13, 'CB'); blank(c, x + 56, y - 12, 50)
    y -= 30
    y = task(c, y, 3, 'Kartu titik dan angka terbesar.')
    blank(c, M + 26, y - 12, W - 2 * M - 26, 'a. Dengan 4 kartu (8, 4, 2, 1), angka terbesar yang bisa dibuat adalah')
    inline(c, M + 26, y - 36, ['b. Kartu kelima di sebelah kiri kartu 8 berisi', ('blank', 40), 'titik.  Angka terbesar dengan 5 kartu:', ('blank', 50)])
    y -= 52
    y = task(c, y, 4, 'Pesan rahasia! Setiap kode 5 angka adalah urutan huruf dalam abjad (A = 1, B = 2, ..., Z = 26). Pakai kartu 16, 8, 4, 2, 1.')
    codes = [format(ord(ch) - 64, '05b') for ch in L.K9_KATA]
    bw = (W - 2 * M - 26) / len(codes)
    for i, cd in enumerate(codes):
        x = M + 26 + i * bw
        card(c, x, y - 24, bw - 8, 22, T['tint']); text(c, x + (bw - 8) / 2, y - 17, cd, 12.5, 'CB', INK, 'c')
        box(c, x + (bw - 8) / 2 - 20, y - 54, 18); box(c, x + (bw - 8) / 2 + 2, y - 54, 18)
        text(c, x + (bw - 8) / 2 - 11, y - 66, 'angka', 8, 'C', MUTED, 'c'); text(c, x + (bw - 8) / 2 + 11, y - 66, 'huruf', 8, 'C', MUTED, 'c')
    y -= 80
    y = task(c, y, 5, 'Empat lampu mewakili kartu 8, 4, 2, 1. Lampu menyala = 1. Angka berapa yang ditunjukkan?')
    x = M + 40
    for i, b in enumerate(L.K9_LAMPU):
        cx = x + i * 46
        c.setFillColor(YELLOW if b == '1' else Color(0.85, 0.86, 0.88)); c.setStrokeColor(INK); c.setLineWidth(0.9)
        c.circle(cx, y - 18, 13, stroke=1, fill=1)
        if b == '1':
            c.setStrokeColor(ORANGE); c.setLineWidth(1.3)
            for a in range(0, 360, 45):
                r1, r2 = 16, 21; c.line(cx + r1 * math.cos(math.radians(a)), y - 18 + r1 * math.sin(math.radians(a)), cx + r2 * math.cos(math.radians(a)), y - 18 + r2 * math.sin(math.radians(a)))
        c.setFillColor(STONE); c.setStrokeColor(INK); c.setLineWidth(0.8); c.rect(cx - 6, y - 38, 12, 7, stroke=1, fill=1)
        text(c, cx, y - 52, str([8, 4, 2, 1][i]), 10, 'CB', MUTED, 'c')
    blank(c, x + 4 * 46 + 20, y - 22, 160, 'Angkanya:')
    return y - 58

# ---------------------------------------------------------------- K10
@sheet(code='K10', title='Kenalan dengan KA', kind='DATA DAN KA',
       materi='literasi dan etika kecerdasan artifisial (KA): contoh KA, belajar dari data, beda KA dan manusia, keamanan data pribadi.',
       intro='<b>Tahukah kamu?</b> <b>Kecerdasan artifisial (KA)</b> adalah program yang belajar dari banyak contoh (data) untuk mengenali, menebak, atau membuat sesuatu. '
             'KA bisa membantu, tetapi KA juga bisa salah.',
       kunci=[('1', 'Centang: <b>rekomendasi video, buka kunci HP dengan wajah, penerjemah otomatis, filter wajah kamera</b>. Kalkulator dan saklar lampu hanya mengikuti aturan tetap.', 'Nilai 2 jika 4 benar tanpa yang salah, 1 jika ada satu salah.'),
              ('2', 'a. Mesin menebak <b>burung</b>.  b. Tebakan itu <b>salah</b>, kelelawar adalah mamalia. Mesin hanya belajar "punya sayap = burung" karena contoh datanya kurang beragam.', 'Nilai 1 per bagian.'),
              ('3', 'a. <b>Salah</b>.  b. <b>Benar</b>.  c. <b>Benar</b>.  d. <b>Salah</b>.', 'Nilai 2 jika 4 benar, 1 jika 3 benar.'),
              ('4', 'Jangan dibagikan: <b>alamat rumah, kata sandi, foto kartu keluarga, nomor HP orang tua</b>. Hobi menggambar aman.', 'Nilai 2 jika 4 benar tanpa yang salah.'),
              ('5', '<b>C</b>. Memakai KA untuk mencari ide, lalu menulis sendiri dan memberi tahu guru.', '')],
       tips='Jika anak memakai aplikasi chat KA, dampingi dan ingatkan: jangan menulis data pribadi, periksa lagi jawabannya, dan tetap kerjakan tugas dengan pikiran sendiri.')
def k10(c, y):
    y = task(c, y, 1, 'Centang benda atau aplikasi yang <b>memakai KA</b>.')
    items = ['Rekomendasi video di aplikasi', 'Kalkulator', 'Buka kunci HP dengan wajah', 'Saklar lampu', 'Penerjemah bahasa otomatis', 'Filter wajah di kamera']
    y = checkbox_list(c, M + 26, y, items, W - 2 * M - 26, cols=2) - 6
    y = task(c, y, 2, 'Mesin belajar dari contoh ini. Semua hewan bersayap di contoh diberi label "burung".')
    data = [('ayam', 'burung'), ('bebek', 'burung'), ('merpati', 'burung'), ('kucing', 'bukan burung'), ('ikan', 'bukan burung')]
    bw = (W - 2 * M - 26) / 6
    for i, (h_, lab) in enumerate(data):
        x = M + 26 + i * bw
        card(c, x, y - 40, bw - 6, 38, T['tint'])
        text(c, x + (bw - 6) / 2, y - 16, h_, 11, 'CB', INK, 'c'); text(c, x + (bw - 6) / 2, y - 32, lab, 9.5, 'C', MUTED, 'c')
    x = M + 26 + 5 * bw
    card(c, x, y - 40, bw - 6, 38, T['acc_t'], T['acc']); text(c, x + (bw - 6) / 2, y - 16, 'kelelawar', 11, 'CB', INK, 'c')
    text(c, x + (bw - 6) / 2, y - 32, 'bersayap, ?', 9.5, 'C', MUTED, 'c')
    y -= 50
    blank(c, M + 26, y - 6, W - 2 * M - 26, 'a. Mesin akan menebak kelelawar sebagai')
    blank(c, M + 26, y - 28, W - 2 * M - 26, 'b. Benarkah tebakannya? Mengapa?')
    y -= 40
    y = task(c, y, 3, 'Tulis B (benar) atau S (salah).')
    st_ = ['a. KA punya perasaan sedih dan senang seperti manusia.', 'b. KA bisa membuat kesalahan.', 'c. KA belajar dari banyak contoh (data).', 'd. Jawaban KA selalu benar, jadi tidak perlu diperiksa.']
    for i, s_ in enumerate(st_):
        q, r = i % 2, i // 2
        x = M + 26 + q * (W - 2 * M - 26) / 2; yy = y - r * 32
        box(c, x, yy - 15, 17); para(c, s_, x + 24, yy - 1, (W - 2 * M - 26) / 2 - 30, sty(10.6, 12))
    y -= 66
    y = task(c, y, 4, 'Kamu mengobrol dengan aplikasi KA. Centang data yang <b>tidak boleh</b> kamu bagikan.')
    items = ['Alamat rumah', 'Kata sandi akun', 'Hobi menggambar', 'Foto kartu keluarga', 'Nomor HP orang tua']
    y = checkbox_list(c, M + 26, y, items, W - 2 * M - 26, cols=3) - 6
    y = task(c, y, 5, 'Bu guru memberi tugas menulis cerita. Cara memakai KA yang paling jujur adalah ...')
    y = options(c, M + 26, y, ['Menyuruh KA menulis semuanya, lalu mengaku buatan sendiri', 'Tidak mengerjakan tugas sama sekali',
                               'Memakai KA untuk mencari ide, lalu menulis sendiri dan memberi tahu guru', 'Menyalin cerita teman'], W - 2 * M - 26, cols=2, rowh=26)
    return y

# ================================================================ halaman
def build_sheet(c, sh):
    global EXTRA, ADJ
    dummy = canvas.Canvas(io.BytesIO(), pagesize=A4)
    EXTRA = 0; ADJ = {}
    yb = sh['draw'](dummy, header(dummy, sh))
    EXTRA = max(0, min(40, (yb - (M + 34)) / 4)); ADJ = {}
    y = header(c, sh)
    yb = sh['draw'](c, y)
    EXTRA = 0; ADJ = {}
    if yb < M + 20: print('OVERFLOW', sh['code'], round(yb), file=sys.stderr)
    footer(c, f"{sh['code']} \u00b7 {sh['title']}")

def kunci_draw(c, kind, x, ytop):
    """gambar solusi kecil di halaman kunci; kembalikan y bawah"""
    if kind == 'k4':
        cs = 18; g = L.K4G1
        items = {p: 'batu' for p in g['batu']}; items[g['start']] = 'robot'
        for k, v in g['labels'].items(): items[v] = k
        gb = grid(c, x, ytop, 6, 6, cs, items); path_line(c, x, ytop, cs, L.jalan(g['start'], g['prog'], g['batu']))
        text(c, x + 3 * cs, gb - 12, 'Soal 1', 9.5, 'C', MUTED, 'c')
        g2 = L.K4G2; x2 = x + 6 * cs + 30
        items = {p: 'batu' for p in g2['batu']}; items[g2['start']] = 'robot'; items[g2['kunci']] = 'kunci'; items[g2['pintu']] = 'pintu'
        grid(c, x2, ytop, 6, 6, cs, items)
        path_line(c, x2, ytop, cs, L.jalan(g2['start'], L.bfs(g2['start'], g2['kunci'], g2['batu']), g2['batu']))
        path_line(c, x2, ytop, cs, L.jalan(g2['kunci'], L.bfs(g2['kunci'], g2['pintu'], g2['batu']), g2['batu']), ORANGE)
        text(c, x2 + 3 * cs, gb - 12, 'Soal 2 (hijau) dan 3 (oranye)', 9.5, 'C', MUTED, 'c')
        return gb - 18
    if kind == 'k5':
        cs = 18; g = L.K5G
        items = {g['start']: 'robot'}
        for k, v in g['labels'].items(): items[v] = k
        gb = grid(c, x, ytop, 6, 6, cs, items); path_line(c, x, ytop, cs, L.jalan(g['start'], g['prog']))
        text(c, x + 3 * cs, gb - 12, 'Soal 2', 9.5, 'C', MUTED, 'c')
        return gb - 18
    if kind == 'k7':
        cs = 18; g = L.K7G
        items = {p: 'batu' for p in g['batu']}; items[g['start']] = 'robot'; items[g['bintang']] = 'bintang'
        gb = grid(c, x, ytop, 6, 6, cs, items); path_line(c, x, ytop, cs, L.jalan(g['start'], g['prog_benar'], g['batu']))
        text(c, x + 3 * cs, gb - 12, 'Soal 1, program yang benar', 9.5, 'C', MUTED, 'c')
        return gb - 18
    if kind == 'k8':
        cs = 13
        for r, row in enumerate(L.K8_HATI):
            for q, ch in enumerate(row):
                c.setFillColor(RED if ch == 'M' else white); c.setStrokeColor(LINE); c.setLineWidth(0.5)
                c.rect(x + q * cs, ytop - (r + 1) * cs, cs, cs, stroke=1, fill=1)
        x2 = x + 10 * cs + 30
        for r, row in enumerate(L.K8_PANAH):
            for q, ch in enumerate(row):
                c.setFillColor(INK if ch == 'H' else white); c.setStrokeColor(LINE); c.rect(x2 + q * cs, ytop - (r + 1) * cs, cs, cs, stroke=1, fill=1)
        text(c, x + 5 * cs, ytop - 10 * cs - 12, 'Soal 1', 9.5, 'C', MUTED, 'c')
        text(c, x2 + 2.5 * cs, ytop - 5 * cs - 12, 'Soal 3', 9.5, 'C', MUTED, 'c')
        return ytop - 10 * cs - 18
    return ytop

def build_kunci(c, sh):
    global T
    T = THEMES[sh['kind']]
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PEMBAHASAN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 62, f"{sh['code']}  {sh['title']}", 21, 'CB')
    text(c, M, H - 78, 'Untuk guru dan orang tua. Lima tugas, masing-masing 2 poin, skor maksimal 10.', 10.5, 'C', MUTED)
    y = H - 96
    sa = sty(10.6, 13.6)
    for n, ans, note in sh['kunci']:
        c.setFillColor(T['main']); c.circle(M + 10, y - 8, 10, stroke=0, fill=1); text(c, M + 10, y - 12, n, 11, 'CB', white, 'c')
        yy = para(c, ans, M + 28, y - 1, W - 2 * M - 28, sty(11, 14))
        if note: yy = para(c, note, M + 28, yy - 1, W - 2 * M - 28, sty(10, 12.5, color=MUTED))
        y = min(yy, y - 20) - 9
    if sh.get('kunci_draw'):
        y = kunci_draw(c, sh['kunci_draw'], M + 28, y - 4) - 8
    th = para_h('<b>Tips untuk orang tua:</b> ' + sh['tips'], W - 2 * M - 24, sa) + 16
    c.setFillColor(T['acc_t']); c.setStrokeColor(T['acc']); c.setLineWidth(1); c.roundRect(M, y - th, W - 2 * M, th, 6, stroke=1, fill=1)
    para(c, '<b>Tips untuk orang tua:</b> ' + sh['tips'], M + 12, y - 8, W - 2 * M - 24, sa)
    y -= th + 8
    sh_ = para_h('x', 100, sa) * 2 + 16
    c.setFillColor(T['tint']); c.roundRect(M, y - sh_, W - 2 * M, sh_, 6, stroke=0, fill=1)
    para(c, '<b>Skor 9-10:</b> lanjut ke lembar berikutnya. <b>Skor 6-8:</b> bahas lagi tugas yang salah. <b>Skor 0-5:</b> baca lagi kotak "Tahukah kamu?", lalu ulangi lembar ini minggu depan.', M + 12, y - 8, W - 2 * M - 24, sa)
    if y - sh_ < M + 20: print('KUNCI OVERFLOW', sh['code'], file=sys.stderr)
    footer(c, f"Kunci {sh['code']}")

def build_cover(c):
    th = THEMES['ALGORITMA']
    c.setFillColor(th['main']); c.rect(0, H - 300, W, 300, stroke=0, fill=1)
    c.setFillColor(THEMES['BERPIKIR KOMPUTASIONAL']['main']); c.rect(0, H - 308, W / 3, 8, stroke=0, fill=1)
    c.setFillColor(THEMES['ALGORITMA']['acc']); c.rect(W / 3, H - 308, W / 3, 8, stroke=0, fill=1)
    c.setFillColor(THEMES['DATA DAN KA']['main']); c.rect(2 * W / 3, H - 308, W / 3, 8, stroke=0, fill=1)
    text(c, M + 6, H - 60, URL.upper(), 13, 'CB', white)
    text(c, M + 6, H - 130, 'Koding Tanpa', 40, 'CB', white); text(c, M + 6, H - 176, 'Komputer', 40, 'CB', white)
    text(c, M + 6, H - 214, '10 lembar  \u00b7  50 tugas  \u00b7  kunci dan pembahasan', 17, 'C', white)
    text(c, M + 6, H - 240, 'Berpikir komputasional untuk kelas 5-6 SD/MI, cukup pensil dan kertas.', 12.5, 'C', white)
    # robot dan program hiasan
    c.setFillColor(white); c.roundRect(W - M - 150, H - 190, 150, 120, 12, stroke=0, fill=1)
    robot(c, W - M - 75, H - 118, 64)
    global T; T = th
    prog(c, W - M - 138, H - 180, ['U', 'R', 'R', 'D', 'R', 'U'], 18, 3)
    y = H - 345
    text(c, M, y, 'Isi paket', 15, 'CB'); y -= 10
    colx = [M, W / 2 + 6]
    for i, s in enumerate(SHEETS):
        t_ = THEMES[s['kind']]
        cx = colx[0 if i < 5 else 1]; yy = y - 22 - (i % 5) * 40
        c.setFillColor(t_['main']); c.roundRect(cx, yy - 12, 40, 26, 5, stroke=0, fill=1)
        text(c, cx + 20, yy - 4, s['code'], 13, 'CB', white, 'c')
        text(c, cx + 48, yy + 2, s['title'], 12, 'CB')
        m = s['materi'].split(', ', 1)[-1]
        m = m[0].upper() + m[1:]
        lim = W / 2 - M - 62
        if pdfmetrics.stringWidth(m, 'C', 9.5) > lim:
            while pdfmetrics.stringWidth(m + ' ...', 'C', 9.5) > lim: m = m.rsplit(' ', 1)[0]
            m = m.rstrip(',(') + ' ...'
        text(c, cx + 48, yy - 10, m, 9.5, 'C', MUTED)
    y = y - 22 - 5 * 40 + 6
    st = sty(11, 14.5)
    bh = 106
    c.setFillColor(SOFT); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Cetak satu lembar, kerjakan sekitar 20-30 menit. Tidak perlu komputer atau HP.<br/>'
            '2. Urutan yang disarankan: K1-K3 (berpikir komputasional), K4-K7 (algoritma), K8-K10 (data dan KA).<br/>'
            '3. Setiap lembar punya 5 tugas bernilai 2 poin. Cocokkan dengan kunci di bagian akhir paket.<br/>'
            '4. Lembar robot (K4, K5, K7) seru dimainkan di lantai: buat petak dari ubin, satu anak jadi robot.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Disusun deswara.id mengikuti elemen mapel pilihan Koding dan Kecerdasan Artifisial (KKA) fase C: berpikir komputasional, '
            'algoritma pemrograman, literasi digital, serta literasi dan etika KA. Ini lembar latihan, bukan bahan resmi Kemendikdasmen.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def make(path, parts, title='Koding Tanpa Komputer Kelas 5-6 - deswara.id'):
    c = canvas.Canvas(path, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in parts:
        p(c); c.showPage()
    c.save()

def slug(s): return s['code'] + '-' + s['title'].replace(' ', '-').replace('!', '').replace(',', '')

if __name__ == '__main__':
    L.periksa()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c, s=s: build_kunci(c, s) for s in SHEETS]
    make(os.path.join(out, 'Koding-Tanpa-Komputer-lengkap.pdf'), pages)
    for s in SHEETS:
        make(os.path.join(out, 'per-lembar', slug(s) + '.pdf'), [lambda c, s=s: build_sheet(c, s), lambda c, s=s: build_kunci(c, s)],
             f"{s['code']} {s['title']} - deswara.id")
    make(os.path.join(out, 'Kunci-dan-Pembahasan.pdf'), [lambda c, s=s: build_kunci(c, s) for s in SHEETS])
    print('ok', len(SHEETS), 'lembar')
