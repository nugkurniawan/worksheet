# -*- coding: utf-8 -*-
# Seri 6 deswara.id/worksheet: Huruf Hijaiyah TK/TPQ (10 lembar, usia 4-7 tahun).
# Huruf Arab digambar dari font Noto Naskh Arabic (SIL OFL) lewat arab.py (HarfBuzz + fontTools).
# Gambar lain dibuat sendiri dengan bentuk dasar reportlab (icons.py, disalin dari seri Calistung).
# Pakai: python3 gen.py <folder keluaran>
import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import Color, white
from reportlab.lib.fonts import addMapping

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import arab
from icons import icon, star_pts, RED, BLUE, GREEN, ORANGE, YELLOW, PURPLE, PINK

FD = '/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('C', FD + 'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CB', FD + 'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CI', FD + 'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CBI', FD + 'Carlito-BoldItalic.ttf'))
addMapping('C', 0, 0, 'C'); addMapping('C', 1, 0, 'CB'); addMapping('C', 0, 1, 'CI'); addMapping('C', 1, 1, 'CBI')

W, H = A4
M = 38
URL = 'deswara.id/worksheet'
SERIES = 'HURUF HIJAIYAH \u00b7 TK/TPQ'
INK = Color(0.13, 0.15, 0.19)
MUTED = Color(0.40, 0.42, 0.47)
LINE = Color(0.78, 0.80, 0.83)
GHOST = Color(0.83, 0.85, 0.88)     # huruf abu-abu untuk ditebalkan
GHOSTLINE = Color(0.55, 0.57, 0.62)
GOLD = Color(0.85, 0.65, 0.1)

THEMES = {
 'MENGENAL': dict(main=Color(0.89, 0.42, 0.20), tint=Color(1.0, 0.95, 0.90), mid=Color(0.99, 0.79, 0.63)),
 'MENCARI':  dict(main=Color(0.50, 0.33, 0.80), tint=Color(0.95, 0.93, 1.0), mid=Color(0.80, 0.72, 0.96)),
 'BERMAIN':  dict(main=Color(0.22, 0.47, 0.84), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
 'MEMBACA':  dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
}
T = THEMES['MENGENAL']
LETTERCOLS = [Color(0.89, 0.27, 0.24), Color(0.95, 0.52, 0.12), Color(0.20, 0.58, 0.32), Color(0.22, 0.47, 0.84),
              Color(0.55, 0.33, 0.80), Color(0.85, 0.30, 0.55), Color(0.10, 0.58, 0.62)]

# ================================================================ data huruf
# Nama mengikuti cara baca yang lazim di TPQ/Iqro di Indonesia. Ha (ح) ditulis Ḥa agar beda dari Ha (ه).
HIJ = [('\u0627', 'Alif'), ('\u0628', 'Ba'), ('\u062a', 'Ta'), ('\u062b', 'Tsa'), ('\u062c', 'Jim'),
       ('\u062d', '\u1e24a'), ('\u062e', 'Kho'), ('\u062f', 'Dal'), ('\u0630', 'Dzal'), ('\u0631', 'Ro'),
       ('\u0632', 'Za'), ('\u0633', 'Sin'), ('\u0634', 'Syin'), ('\u0635', 'Shod'), ('\u0636', 'Dhod'),
       ('\u0637', 'Tho'), ('\u0638', 'Zho'), ('\u0639', '\u2018Ain'), ('\u063a', 'Ghoin'), ('\u0641', 'Fa'),
       ('\u0642', 'Qof'), ('\u0643', 'Kaf'), ('\u0644', 'Lam'), ('\u0645', 'Mim'), ('\u0646', 'Nun'),
       ('\u0648', 'Wau'), ('\u0647', 'Ha'), ('\u064a', 'Ya')]
EXTRA = [('\u0644\u0627', 'Lam Alif'), ('\u0621', 'Hamzah')]
NAME = dict(HIJ + EXTRA)
BY = {n: ch for ch, n in HIJ}
ORDER = [ch for ch, _ in HIJ]
assert len(HIJ) == 28 and len(set(ORDER)) == 28
GROUPS = [ORDER[0:7], ORDER[7:14], ORDER[14:21], ORDER[21:28]]

# banyak titik dan letaknya (a = atas, b = bawah); huruf lain tanpa titik
DOTS = {'\u0628': (1, 'b'), '\u062a': (2, 'a'), '\u062b': (3, 'a'), '\u062c': (1, 'm'), '\u062e': (1, 'a'),
        '\u0630': (1, 'a'), '\u0632': (1, 'a'), '\u0634': (3, 'a'), '\u0636': (1, 'a'), '\u0638': (1, 'a'),
        '\u063a': (1, 'a'), '\u0641': (1, 'a'), '\u0642': (2, 'a'), '\u0646': (1, 'a'), '\u064a': (2, 'b')}
FATHAH = '\u064e'

def ndots(ch): return DOTS.get(ch, (0, None))[0]

# ================================================================ teks
def sty(size, lead=None, font='C', color=INK, align=0):
    return ParagraphStyle('x', fontName=font, fontSize=size, leading=lead or size * 1.3, textColor=color, alignment=align)

def para(c, txt, x, y, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 2000); p.drawOn(c, x, y - h); return y - h

def para_h(txt, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 2000); return h

def text(c, x, y, s, size=12, font='C', color=INK, align='l'):
    c.setFillColor(color); c.setFont(font, size)
    {'l': c.drawString, 'c': c.drawCentredString, 'r': c.drawRightString}[align](x, y, s)

def star(c, cx, cy, ro, ri, fill=None, stroke=GOLD, lw=1.2):
    pts = star_pts(cx, cy, ro, ri)
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.setStrokeColor(stroke); c.setLineWidth(lw)
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p, stroke=1, fill=1 if fill is not None else 0)

def moon(c, cx, cy, r, col, bg):
    c.setFillColor(col); c.circle(cx, cy, r, stroke=0, fill=1)
    c.setFillColor(bg); c.circle(cx + r * 0.42, cy + r * 0.22, r * 0.86, stroke=0, fill=1)

def letter(c, ch, cx, cy, size, maxw=None, maxh=None, color=INK, **kw):
    return arab.draw_c(c, ch, cx, cy, size, maxw, maxh, color=color, **kw)

def ghost(c, ch, cx, cy, size, maxw=None, maxh=None):
    return arab.draw_c(c, ch, cx, cy, size, maxw, maxh, color=GHOST, stroke=GHOSTLINE, line_w=0.9, dash=(2.2, 2.2))

def rtl_x(x0, x1, n, i):
    """pusat slot ke-i (urutan baca) dari kanan ke kiri"""
    slot = (x1 - x0) / n
    return x1 - (i + 0.5) * slot

# ================================================================ kerangka halaman
def header(c, sh):
    global T
    T = THEMES[sh['kind']]
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, SERIES, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    bx, by, bw, bh = W - M - 92, H - 94, 92, 54
    c.setFillColor(T['mid']); c.roundRect(bx, by, bw, bh, 9, stroke=0, fill=1)
    text(c, bx + bw / 2, by + bh - 14, sh['kind'], 9, 'CB', INK, 'c')
    text(c, bx + bw / 2, by + 10, sh['code'], 25, 'CB', INK, 'c')
    text(c, M, H - 68, sh['title'], 27, 'CB')
    text(c, M, H - 86, sh['sub'], 11.5, 'C', MUTED)
    y = H - 116
    c.setStrokeColor(MUTED); c.setLineWidth(0.6)
    for lab, fx, ln in [('Nama', M, 190), ('Tanggal', M + 240, 70)]:
        text(c, fx, y, lab, 11.5); lw = pdfmetrics.stringWidth(lab, 'C', 11.5)
        c.setDash(1, 2); c.line(fx + lw + 5, y - 2, fx + lw + 5 + ln, y - 2); c.setDash()
    text(c, W - M - 112, y, 'Bintangku', 11.5, 'CB')
    for k in range(3): star(c, W - M - 48 + k * 20, y + 3.5, 8, 3.4, lw=1)
    return y - 16

def instr(c, y, msg, tag='Ayo!'):
    w = W - 2 * M
    h = para_h(msg, w - 82, sty(13, 16.5, 'CB')) + 12
    c.setFillColor(T['tint']); c.roundRect(M, y - h, w, h, 7, stroke=0, fill=1)
    c.setFillColor(T['main']); c.roundRect(M, y - h, 62, h, 7, stroke=0, fill=1)
    text(c, M + 31, y - h / 2 - 5, tag, 14, 'CB', white, 'c')
    para(c, msg, M + 74, y - 6, w - 82, sty(13, 16.5, 'CB'))
    return y - h - 10

def tips_box(c, sh):
    msg = '<b>Untuk orang tua dan ustadzah:</b> ' + sh['tips']
    st = sty(10.6, 13.8)
    h = para_h(msg, W - 2 * M - 24, st) + 16
    y0 = M + 22
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.setStrokeColor(Color(0.98, 0.80, 0.35)); c.setLineWidth(1)
    c.roundRect(M, y0, W - 2 * M, h, 7, stroke=1, fill=1)
    para(c, msg, M + 12, y0 + h - 8, W - 2 * M - 24, st)
    return y0 + h

def footer(c, note):
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, M + 12, W - M, M + 12)
    text(c, M, M, URL + '  \u00b7  boleh dicetak dan dibagikan, tidak untuk dijual', 9, 'C', MUTED)
    text(c, W - M, M, note, 9, 'C', MUTED, 'r')

def card(c, x, y, w, h, fill=white, stroke=None, lw=1, r=9):
    c.setFillColor(fill); c.setStrokeColor(stroke or LINE); c.setLineWidth(lw)
    c.roundRect(x, y, w, h, r, stroke=1, fill=1)

def dot(c, x, y, r=4.0, col=None):
    c.setFillColor(col or INK); c.circle(x, y, r, stroke=0, fill=1)

def rtl_arrow(c, x, y, label='baca dari kanan ke kiri'):
    """panah kecil ke kiri dengan tulisan, x = ujung kanan"""
    w = pdfmetrics.stringWidth(label, 'CB', 10.5)
    c.setStrokeColor(T['main']); c.setFillColor(T['main']); c.setLineWidth(1.6)
    c.line(x - w - 50, y + 3.5, x - w - 10, y + 3.5)
    p = c.beginPath(); p.moveTo(x - w - 56, y + 3.5); p.lineTo(x - w - 47, y + 8); p.lineTo(x - w - 47, y - 1); p.close()
    c.drawPath(p, stroke=0, fill=1)
    text(c, x, y, label, 10.5, 'CB', T['main'], 'r')

# ================================================================ isi lembar
def p_kenal(c, sh, y, ybot):
    grp = sh['group']
    y = instr(c, y, 'Tunjuk dan sebut nama hurufnya dari kanan ke kiri.')
    gap = 6; n = len(grp); cw = (W - 2 * M - (n - 1) * gap) / n; ch = 80
    for i, L in enumerate(grp):
        x = W - M - (i + 1) * cw - i * gap
        col = LETTERCOLS[i % 7]
        card(c, x, y - ch, cw, ch, fill=white, stroke=T['mid'], lw=1.4)
        letter(c, L, x + cw / 2, y - 32, 40, maxw=cw - 14, maxh=44, color=col)
        text(c, x + cw / 2, y - ch + 9, NAME[L], 13, 'CB', INK, 'c')
    y -= ch + 12
    y = instr(c, y, 'Tebalkan huruf abu-abu. Kotak paling kiri, tulis sendiri.', 'Tulis')
    rows = len(grp); rh = (y - ybot) / rows
    bw = (W - 2 * M - 4 * 8) / 5
    for r, L in enumerate(grp):
        yt = y - r * rh; bh = rh - 6
        for k in range(5):
            x = W - M - (k + 1) * bw - k * 8
            if k == 0:
                card(c, x, yt - bh, bw, bh, fill=T['tint'], stroke=T['mid'], r=7)
                letter(c, L, x + bw / 2 + 16, yt - bh / 2, 50, maxw=bw - 44, maxh=bh - 12, color=LETTERCOLS[r % 7])
                text(c, x + 8, yt - bh / 2 - 4, NAME[L], 11, 'CB', INK)
            else:
                card(c, x, yt - bh, bw, bh, fill=white, stroke=LINE, r=7)
                if k < 4:
                    ghost(c, L, x + bw / 2, yt - bh / 2, 58, maxw=bw - 24, maxh=bh - 12)

def p_titik(c, sh, y, ybot):
    y = instr(c, y, 'Hitung titik pada huruf. Lingkari angkanya.')
    items = sh['a']
    gap = 8; cols = 6; cw = (W - 2 * M - (cols - 1) * gap) / cols; ch = 132
    for i, L in enumerate(items):
        r, q = divmod(i, cols)
        x = W - M - (q + 1) * cw - q * gap; yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, stroke=T['mid'], lw=1.3)
        letter(c, L, x + cw / 2, yt - 50, 52, maxw=cw - 16, maxh=66)
        for k in range(4):
            bx = x + cw / 2 + (k - 1.5) * 17
            c.setStrokeColor(LINE); c.setFillColor(white); c.setLineWidth(1); c.circle(bx, yt - ch + 17, 7.5, stroke=1, fill=1)
            text(c, bx, yt - ch + 13.2, str(k), 11, 'CB', INK, 'c')
    y -= 2 * (ch + gap) + 6
    y = instr(c, y, 'Titiknya di atas atau di bawah huruf? Beri centang.', 'Cek')
    items = sh['b']; cols = len(items)
    cw = (W - 2 * M - (cols - 1) * gap) / cols; ch = 150
    for i, L in enumerate(items):
        x = W - M - (i + 1) * cw - i * gap
        card(c, x, y - ch, cw, ch, stroke=T['mid'], lw=1.3)
        letter(c, L, x + cw / 2, y - 54, 54, maxw=cw - 16, maxh=70)
        for k, lab in enumerate(['atas', 'bawah']):
            yy = y - ch + 30 - k * 18
            c.setStrokeColor(MUTED); c.setFillColor(white); c.setLineWidth(1); c.rect(x + 14, yy - 2, 11, 11, stroke=1, fill=1)
            text(c, x + 31, yy, lab, 11.5, 'C', INK)

def p_kembar(c, sh, y, ybot):
    y = instr(c, y, 'Bentuknya mirip, bedanya di titik! Lingkari huruf yang disebut.')
    rows = sh['rows']; rh = (y - ybot) / len(rows)
    for r, (opts, target) in enumerate(rows):
        yt = y - r * rh; bh = rh - 7
        card(c, M, yt - bh, W - 2 * M, bh, fill=T['tint'] if r % 2 == 0 else white, stroke=T['mid'], r=8)
        text(c, M + 14, yt - bh / 2 - 6, 'Mana huruf', 15, 'C', INK)
        text(c, M + 92, yt - bh / 2 - 6, NAME[target] + '?', 17, 'CB', T['main'])
        x1 = W - M - 12; slot = 78
        for k, L in enumerate(opts):
            cx = x1 - (k + 0.5) * slot
            c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(1)
            c.roundRect(cx - 32, yt - bh + 4, 64, bh - 8, 7, stroke=1, fill=1)
            letter(c, L, cx, yt - bh / 2, 32, maxw=52, maxh=bh - 14)

def p_jodoh(c, sh, y, ybot):
    y = instr(c, y, 'Tarik garis dari huruf ke namanya.')
    gap = 14; bw = (W - 2 * M - gap) / 2; bh = 300
    for b, (letters, names) in enumerate(sh['boxes']):
        x = W - M - (b + 1) * bw - b * gap
        card(c, x, y - bh, bw, bh, stroke=T['mid'], lw=1.3)
        n = len(letters); rh = (bh - 16) / n
        for i in range(n):
            cy = y - 8 - (i + 0.5) * rh
            # nama (kiri) dan huruf (kanan)
            c.setFillColor(T['tint']); c.roundRect(x + 12, cy - 17, 78, 34, 8, stroke=0, fill=1)
            text(c, x + 51, cy - 6, names[i], 15, 'CB', INK, 'c')
            dot(c, x + 100, cy, 4.2, T['main'])
            c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(1)
            c.roundRect(x + bw - 74, cy - rh / 2 + 5, 62, rh - 10, 8, stroke=1, fill=1)
            letter(c, letters[i], x + bw - 43, cy, 34, maxw=48, maxh=rh - 18, color=LETTERCOLS[(i + 2 * b) % 7])
            dot(c, x + bw - 84, cy, 4.2, T['main'])
    y -= bh + 12
    y = instr(c, y, 'Tantangan: tulis nama huruf di bawahnya.', 'Hebat')
    items = sh['tulis']; n = len(items); g = 10; cw = (W - 2 * M - (n - 1) * g) / n; ch = min(96, y - ybot)
    for i, L in enumerate(items):
        x = W - M - (i + 1) * cw - i * g
        card(c, x, y - ch, cw, ch, stroke=T['mid'], lw=1.2)
        letter(c, L, x + cw / 2, y - 36, 38, maxw=cw - 30, maxh=44)
        c.setStrokeColor(MUTED); c.setLineWidth(0.7); c.setDash(1, 2)
        c.line(x + 16, y - ch + 16, x + cw - 16, y - ch + 16); c.setDash()

def p_sama(c, sh, y, ybot):
    y = instr(c, y, 'Warnai huruf yang sama dengan huruf di kotak warna. Ada berapa? Tulis angkanya.')
    rows = sh['rows']; rh = (y - ybot) / len(rows)
    for r, (target, seq) in enumerate(rows):
        yt = y - r * rh; bh = rh - 9
        col = LETTERCOLS[(r * 2) % 7]
        # kotak target di kanan
        c.setFillColor(col); c.roundRect(W - M - 66, yt - bh, 66, bh, 9, stroke=0, fill=1)
        letter(c, target, W - M - 33, yt - bh / 2 + 4, 36, maxw=50, maxh=bh - 26, color=white)
        text(c, W - M - 33, yt - bh + 7, NAME[target], 11, 'CB', white, 'c')
        # deretan huruf
        x0, x1 = M + 70, W - M - 76
        card(c, x0, yt - bh, x1 - x0, bh, stroke=LINE, r=9)
        n = len(seq)
        for k, L in enumerate(seq):
            cx = rtl_x(x0, x1, n, k)
            c.setStrokeColor(LINE); c.setFillColor(white); c.setLineWidth(0.8)
            c.circle(cx, yt - bh / 2, min(23, bh / 2 - 5), stroke=1, fill=1)
            letter(c, L, cx, yt - bh / 2, 30, maxw=34, maxh=min(36, bh - 18))
        # jawaban jumlah di kiri
        text(c, M + 32, yt - 20, 'Ada', 11, 'CB', MUTED, 'c')
        c.setStrokeColor(col); c.setLineWidth(1.4); c.setFillColor(white)
        c.roundRect(M + 8, yt - bh + 4, 48, bh - 32, 7, stroke=1, fill=1)

def train(c, x1, cy, seq, col, cw=60, ch=46):
    """kereta dari kanan ke kiri; lokomotif di kanan menghadap ke kiri"""
    lw = 92
    c.setLineWidth(1.4); c.setStrokeColor(INK)
    # lokomotif
    lx = x1 - lw
    c.setFillColor(col); c.roundRect(lx + 30, cy - ch / 2, lw - 30, ch + 8, 6, stroke=1, fill=1)
    c.roundRect(lx, cy - ch / 2, 46, ch * 0.62, 6, stroke=1, fill=1)
    c.setFillColor(Color(0.85, 0.93, 1.0)); c.roundRect(lx + 42, cy - 2, 32, 18, 4, stroke=1, fill=1)
    c.setFillColor(INK); c.rect(lx + 8, cy - ch / 2 + ch * 0.62, 10, 12, stroke=1, fill=1)
    for wx in (lx + 18, lx + 62):
        c.setFillColor(INK); c.circle(wx, cy - ch / 2 - 4, 8, stroke=0, fill=1)
        c.setFillColor(GHOST); c.circle(wx, cy - ch / 2 - 4, 3, stroke=0, fill=1)
    x = lx - 10
    for k, L in enumerate(seq):
        gx = x - cw
        c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(gx + cw, cy - ch / 2 + 6, gx + cw + 10, cy - ch / 2 + 6)
        c.setFillColor(white if L else Color(1.0, 0.96, 0.80)); c.setStrokeColor(col); c.setLineWidth(1.8)
        c.roundRect(gx, cy - ch / 2, cw, ch, 6, stroke=1, fill=1)
        if L:
            letter(c, L, gx + cw / 2, cy + 1, 30, maxw=cw - 18, maxh=ch - 12)
        else:
            text(c, gx + cw / 2, cy - 9, '?', 26, 'CB', col, 'c')
        for wx in (gx + 14, gx + cw - 14):
            c.setFillColor(INK); c.circle(wx, cy - ch / 2 - 4, 6.5, stroke=0, fill=1)
        x = gx - 10

def p_urutan(c, sh, y, ybot):
    y = instr(c, y, 'Kereta berjalan dari kanan ke kiri, seperti urutan huruf hijaiyah. Huruf apa yang hilang? Lingkari jawabannya.')
    rtl_arrow(c, W - M, y - 4); y -= 20
    rows = sh['rows']; rh = (y - ybot) / len(rows)
    for r, (seq, ans, opts) in enumerate(rows):
        yt = y - r * rh; cy = yt - 28
        col = LETTERCOLS[(r * 3) % 7]
        text(c, M, yt - 14, str(r + 1), 16, 'CB', col)
        train(c, W - M, cy, seq, col)
        # pilihan jawaban, di bawah kereta
        oy = cy - 23 - 12 - 22
        text(c, W - M - 278, oy - 5, 'Pilih satu:', 12, 'CB', MUTED, 'r')
        for k, L in enumerate(opts):
            cx = W - M - 120 - k * 56
            c.setStrokeColor(col); c.setLineWidth(1); c.setFillColor(white)
            c.roundRect(cx - 22, oy - 17, 44, 34, 8, stroke=1, fill=1)
            letter(c, L, cx, oy, 24, maxw=34, maxh=26)

def p_fathah(c, sh, y, ybot):
    y = instr(c, y, 'Garis kecil di atas huruf namanya <font color="#d33">fathah</font>. Huruf berharakat fathah dibaca dengan bunyi a.', 'Kenal')
    # contoh (persamaan dibaca kiri ke kanan seperti tulisan latin)
    bh = 76
    card(c, M, y - bh, W - 2 * M, bh, fill=T['tint'], stroke=T['mid'], r=10)
    cy = y - bh / 2
    letter(c, '\u0628', M + 60, cy, 46, maxh=60)
    text(c, M + 60, y - bh + 8, 'Ba', 11, 'CB', MUTED, 'c')
    text(c, M + 112, cy - 8, '+', 26, 'CB', MUTED, 'c')
    arab.draw_c(c, FATHAH, M + 160, cy + 6, 60, color=Color(0.86, 0.20, 0.20))
    text(c, M + 160, y - bh + 8, 'fathah', 11, 'CB', MUTED, 'c')
    text(c, M + 208, cy - 8, '=', 26, 'CB', MUTED, 'c')
    letter(c, '\u0628' + FATHAH, M + 262, cy, 46, maxh=64)
    text(c, M + 318, cy - 7, 'dibaca', 15, 'C', INK)
    text(c, M + 372, cy - 10, 'ba', 30, 'CB', T['main'])
    y -= bh + 12
    y = instr(c, y, 'Baca bersama Ayah, Bunda, atau Ustadzah dari kanan ke kiri. Warnai bintang setelah dibaca.', 'Baca')
    rows = sh['baca']; gap = 8
    cw = (W - 2 * M - 3 * gap) / 4; ch = 50
    for r, row in enumerate(rows):
        yt = y - r * (ch + gap)
        for k, L in enumerate(row):
            x = W - M - (k + 1) * cw - k * gap
            card(c, x, yt - ch, cw, ch, stroke=T['mid'], lw=1.2)
            letter(c, L + FATHAH, x + cw / 2 + 14, yt - ch / 2, 36, maxw=cw - 48, maxh=ch - 8)
            star(c, x + 20, yt - ch / 2, 11, 4.6, fill=white)
    y -= len(rows) * (ch + gap) + 4
    y = instr(c, y, 'Tarik garis dari huruf ke bacaannya.', 'Jodoh')
    pairs = sh['jodoh']; n = len(pairs)
    x0, x1 = M + 20, W - M - 20
    lh = 54; th = 34; space = max(30, (y - ybot) - lh - th - 24)
    for i, (L, lat) in enumerate(pairs):
        cx = rtl_x(x0, x1, n, i)
        c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(1)
        c.roundRect(cx - 32, y - lh, 64, lh, 8, stroke=1, fill=1)
        letter(c, L + FATHAH, cx, y - lh / 2, 36, maxw=46, maxh=lh - 12, color=LETTERCOLS[i % 7])
        dot(c, cx, y - lh - 9, 4.2, T['main'])
        ly = y - lh - space
        dot(c, cx, ly, 4.2, T['main'])
        c.setFillColor(T['tint']); c.roundRect(cx - 34, ly - 9 - th, 68, th, 8, stroke=0, fill=1)
        text(c, cx, ly - 9 - th / 2 - 6, lat, 18, 'CB', INK, 'c')

# ================================================================ data lembar
G = GROUPS
def names(grp): return ', '.join(NAME[x] for x in grp)

TITIK_A = [BY[n] for n in ['Alif', 'Ba', 'Ta', 'Tsa', 'Dal', 'Dzal', 'Sin', 'Syin', 'Qof', 'Ya', 'Nun', '\u1e24a']]
TITIK_B = [BY[n] for n in ['Ba', 'Ta', 'Ya', 'Nun', 'Fa', 'Za']]
KEMBAR = [(['Tsa', 'Ba', 'Ta'], 'Ta'), (['Kho', 'Jim', '\u1e24a'], 'Jim'), (['Dal', 'Dzal'], 'Dzal'),
          (['Za', 'Ro'], 'Ro'), (['Syin', 'Sin'], 'Syin'), (['Dhod', 'Shod'], 'Shod'), (['Tho', 'Zho'], 'Zho'),
          (['Ghoin', '\u2018Ain'], '\u2018Ain'), (['Fa', 'Qof'], 'Qof')]
KEMBAR = [([BY[o] for o in opts], BY[t]) for opts, t in KEMBAR]
JODOH_BOX = [(['Alif', 'Ro', 'Ba', 'Dal', 'Jim'], ['Ba', 'Jim', 'Alif', 'Dal', 'Ro']),
             (['Mim', 'Sin', 'Ya', '\u2018Ain', 'Fa'], ['Ya', 'Fa', 'Mim', 'Sin', '\u2018Ain'])]
JODOH_BOX = [([BY[a] for a in ls], ns) for ls, ns in JODOH_BOX]
JODOH_TULIS = [BY[n] for n in ['Kaf', 'Lam', 'Nun', 'Wau']]
SAMA = [('Ba', ['Ba', 'Ta', 'Nun', 'Ba', 'Tsa', 'Ya', 'Ba', 'Ta']),
        ('Jim', ['\u1e24a', 'Jim', 'Kho', 'Jim', '\u1e24a', 'Kho', 'Jim', 'Jim']),
        ('Sin', ['Syin', 'Sin', 'Shod', 'Sin', 'Syin', 'Dhod', 'Sin', 'Syin']),
        ('\u2018Ain', ['Ghoin', '\u2018Ain', '\u2018Ain', '\u1e24a', 'Ghoin', '\u2018Ain', 'Ghoin', '\u2018Ain']),
        ('Fa', ['Qof', 'Fa', 'Qof', 'Fa', 'Wau', 'Qof', 'Fa', 'Qof'])]
SAMA = [(BY[t], [BY[s] for s in seq]) for t, seq in SAMA]
URUT = [(['Alif', 'Ba', None, 'Tsa', 'Jim'], ['Nun', 'Ta', 'Ya']),
        (['\u1e24a', None, 'Dal', 'Dzal', 'Ro'], ['Jim', 'Kho', '\u1e24a']),
        (['Ro', 'Za', 'Sin', None, 'Shod'], ['Sin', 'Syin', 'Dhod']),
        (['Tho', 'Zho', '\u2018Ain', None, 'Fa'], ['Ghoin', '\u2018Ain', 'Fa']),
        (['Qof', 'Kaf', None, 'Mim', 'Nun'], ['Alif', 'Lam', 'Kaf'])]
def _urut(seq, opts):
    i = seq.index(None)
    ans = ORDER[ORDER.index(BY[seq[i - 1]]) + 1] if i > 0 else ORDER[ORDER.index(BY[seq[1]]) - 1]
    s = [BY[x] if x else None for x in seq]
    for k in range(len(s) - 1):   # urutan yang tampak harus berurutan di abjad
        a = s[k] or ans; b = s[k + 1] or ans
        assert ORDER.index(b) == ORDER.index(a) + 1, seq
    assert ans in [BY[o] for o in opts]
    return (s, ans, [BY[o] for o in opts])
URUT = [_urut(s, o) for s, o in URUT]
FATHAH_BACA = [[BY[n] for n in r] for r in (['Ba', 'Ta', 'Tsa', 'Jim'], ['Dal', 'Dzal', 'Ro', 'Za'], ['Sin', 'Syin', 'Fa', 'Qof'])]
FATHAH_LAT = {'Ba': 'ba', 'Ta': 'ta', 'Tsa': 'tsa', 'Jim': 'ja', 'Dal': 'da', 'Dzal': 'dza', 'Ro': 'ro', 'Za': 'za',
              'Sin': 'sa', 'Syin': 'sya', 'Fa': 'fa', 'Qof': 'qo', 'Mim': 'ma', 'Nun': 'na', 'Lam': 'la', 'Kaf': 'ka', 'Ya': 'ya'}
FATHAH_JODOH = [(BY['Mim'], 'na'), (BY['Kaf'], 'ya'), (BY['Nun'], 'ma'), (BY['Ya'], 'la'), (BY['Lam'], 'ka')]

def desc_dot(ch):
    n, pos = DOTS.get(ch, (0, None))
    if n == 0: return 'tanpa titik'
    return '%s titik di %s' % (['', 'satu', 'dua', 'tiga'][n], {'a': 'atas', 'b': 'bawah', 'm': 'tengah'}[pos])

def kunci_titik_a(): return ', '.join('%s %d' % (NAME[x], ndots(x)) for x in TITIK_A) + '.'
def kunci_titik_b(): return ', '.join('%s %s' % (NAME[x], 'atas' if DOTS[x][1] == 'a' else 'bawah') for x in TITIK_B) + '.'
def kunci_kembar(): return '; '.join('%s (%s)' % (NAME[t], desc_dot(t)) for _, t in KEMBAR) + '.'
def kunci_jodoh():
    out = []
    for ls, ns in JODOH_BOX:
        assert sorted(NAME[x] for x in ls) == sorted(ns)
        out += [NAME[x] for x in ls]
    return 'Huruf dari atas ke bawah: kotak kanan ' + ', '.join(out[:5]) + '; kotak kiri ' + ', '.join(out[5:]) + \
           '. Tantangan: ' + ', '.join(NAME[x] for x in JODOH_TULIS) + '.'
def kunci_sama(): return ', '.join('%s %d' % (NAME[t], seq.count(t)) for t, seq in SAMA) + '.'
def kunci_urut(): return ', '.join('%d %s' % (i + 1, NAME[a]) for i, (_, a, _) in enumerate(URUT)) + '.'
def kunci_fathah():
    rows = ['  '.join(FATHAH_LAT[NAME[x]] for x in r) for r in FATHAH_BACA]
    for L, _ in FATHAH_JODOH: assert NAME[L] in FATHAH_LAT
    j = ', '.join('%s = %s' % (NAME[L] + ' fathah', FATHAH_LAT[NAME[L]]) for L, _ in FATHAH_JODOH)
    return 'Baris 1: ' + rows[0] + '. Baris 2: ' + rows[1] + '. Baris 3: ' + rows[2] + '. Jodohkan: ' + j + '.'
assert sorted(l for _, l in FATHAH_JODOH) == sorted(FATHAH_LAT[NAME[L]] for L, _ in FATHAH_JODOH)

SHEETS = [
 dict(code='H1', kind='MENGENAL', title='Alif sampai Kho', sub='Mengenal dan menebalkan 7 huruf pertama \u00b7 usia 4-7 tahun', fn=p_kenal, group=G[0],
      tips='Sebut nama huruf sambil menunjuk, mulai dari kanan. Ajak anak menghitung titik pada Ba, Ta, dan Tsa: satu di bawah, dua di atas, tiga di atas. Saat menebalkan, mulai dari ujung kanan atas huruf. Tulisan yang belum rapi tidak apa-apa.',
      kunci='Tidak ada jawaban benar atau salah. Urutan: ' + names(G[0]) + '.',
      amati='Anak bisa menyebut nama huruf saat ditunjuk secara acak, tidak hanya menghafal urutan.'),
 dict(code='H2', kind='MENGENAL', title='Dal sampai Shod', sub='Mengenal dan menebalkan 7 huruf berikutnya \u00b7 usia 4-7 tahun', fn=p_kenal, group=G[1],
      tips='Ada tiga pasangan yang mirip di lembar ini: Dal dan Dzal, Ro dan Za, Sin dan Syin. Bedanya hanya pada titik di atas. Tunjuk pasangan itu berdampingan agar anak melihat bedanya.',
      kunci='Tidak ada jawaban benar atau salah. Urutan: ' + names(G[1]) + '.',
      amati='Anak bisa membedakan Dal dan Dzal, Ro dan Za, serta Sin dan Syin.'),
 dict(code='H3', kind='MENGENAL', title='Dhod sampai Qof', sub='Mengenal dan menebalkan 7 huruf berikutnya \u00b7 usia 4-7 tahun', fn=p_kenal, group=G[2],
      tips='Pasangan mirip di lembar ini: Tho dan Zho, \u2018Ain dan Ghoin, Fa dan Qof. Fa punya satu titik, Qof punya dua titik. Nama huruf mengikuti cara baca yang lazim di TPQ; sebagian buku menulis Dhad, Tha, Ghain, atau Qaf.',
      kunci='Tidak ada jawaban benar atau salah. Urutan: ' + names(G[2]) + '.',
      amati='Anak bisa menunjuk Fa dan Qof dengan benar saat namanya disebut.'),
 dict(code='H4', kind='MENGENAL', title='Kaf sampai Ya', sub='Mengenal dan menebalkan 7 huruf terakhir \u00b7 usia 4-7 tahun', fn=p_kenal, group=G[3],
      tips='Ha di lembar ini (bentuknya bulat) berbeda dengan \u1e24a di lembar H1. Ya punya dua titik di bawah. Urutan Wau lalu Ha mengikuti buku Iqro; sebagian buku menaruh Ha sebelum Wau, keduanya dipakai.',
      kunci='Tidak ada jawaban benar atau salah. Urutan: ' + names(G[3]) + '.',
      amati='Anak hafal urutan Kaf, Lam, Mim, Nun dan mengenali Ya dari dua titik di bawahnya.'),
 dict(code='H5', kind='MENCARI', title='Hitung Titiknya', sub='Mengamati titik pada huruf: berapa banyak dan di mana letaknya \u00b7 usia 5-7 tahun', fn=p_titik, a=TITIK_A, b=TITIK_B,
      tips='Titik adalah kunci membedakan huruf hijaiyah. Minta anak menyentuh setiap titik sambil menghitung. Huruf tanpa titik dijawab 0.',
      kunci='Bagian A: ' + kunci_titik_a() + ' Bagian B: ' + kunci_titik_b(),
      amati='Anak menghitung titik satu per satu dan bisa mengatakan "titiknya di atas" atau "di bawah".'),
 dict(code='H6', kind='MENCARI', title='Huruf Kembar', sub='Membedakan huruf yang bentuknya mirip \u00b7 usia 5-7 tahun', fn=p_kembar, rows=KEMBAR,
      tips='Bacakan pertanyaan di setiap baris. Kalau anak ragu, tanyakan "titiknya berapa?" lalu cocokkan dengan tabel huruf hijaiyah. Lembar ini cocok diulang beberapa kali.',
      kunci=kunci_kembar(),
      amati='Anak memilih dengan melihat titik, bukan menebak.'),
 dict(code='H7', kind='BERMAIN', title='Jodohkan Nama Huruf', sub='Menghubungkan huruf hijaiyah dengan namanya \u00b7 usia 5-7 tahun', fn=p_jodoh, boxes=JODOH_BOX, tulis=JODOH_TULIS,
      tips='Bacakan nama di kotak kiri satu per satu, lalu biarkan anak mencari hurufnya di kanan. Bagian Tantangan cocok untuk anak yang sudah bisa menulis huruf latin; kalau belum, cukup sebutkan namanya.',
      kunci=kunci_jodoh(),
      amati='Anak bisa mencocokkan semua huruf tanpa melihat tabel.'),
 dict(code='H8', kind='MENCARI', title='Cari yang Sama', sub='Menemukan huruf yang sama di antara huruf yang mirip \u00b7 usia 4-7 tahun', fn=p_sama, rows=SAMA,
      tips='Setiap baris memuat huruf yang mirip dengan huruf di kotak warna. Ajak anak membandingkan titiknya sebelum mewarnai. Hitung bersama huruf yang sudah diwarnai, lalu tulis angkanya di kotak Ada.',
      kunci=kunci_sama(),
      amati='Anak tidak ikut mewarnai huruf yang mirip, misalnya Ta saat mencari Ba.'),
 dict(code='H9', kind='BERMAIN', title='Kereta Huruf', sub='Mengenal urutan huruf hijaiyah dari kanan ke kiri \u00b7 usia 5-7 tahun', fn=p_urutan, rows=URUT,
      tips='Mulai dari gerbong paling kanan, dekat lokomotif. Sebut urutannya bersama, lalu berhenti di tanda tanya: "sesudah Ba, huruf apa?" Boleh melihat tabel huruf hijaiyah.',
      kunci=kunci_urut(),
      amati='Anak tahu huruf sebelum dan sesudahnya tanpa mengulang dari Alif.'),
 dict(code='H10', kind='MEMBACA', title='Membaca dengan Fathah', sub='Membaca huruf berharakat fathah seperti di Iqro jilid 1 \u00b7 usia 5-7 tahun', fn=p_fathah,
      baca=FATHAH_BACA, jodoh=FATHAH_JODOH,
      tips='Fathah dibaca a, tetapi huruf tebal dibaca dengan bunyi o seperti di Iqro: Ro dibaca ro dan Qof dibaca qo. Baca pelan dan jelas, lalu minta anak menirukan. Cukup satu baris sekali duduk kalau anak mulai lelah.',
      kunci=kunci_fathah(),
      amati='Anak membaca suku kata yang ditunjuk acak, bukan hanya mengikuti urutan.'),
]

def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

# ================================================================ sampul, tabel, kunci, lembar bintang
def build_cover(c):
    global T; T = THEMES['MENGENAL']
    band = 320
    bg = Color(0.99, 0.97, 0.90)
    c.setFillColor(bg); c.rect(0, H - band, W, band, stroke=0, fill=1)
    for k, key in enumerate(('MENGENAL', 'MENCARI', 'BERMAIN', 'MEMBACA')):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / 4, H - band - 9, W / 4, 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', THEMES['MENGENAL']['main'])
    text(c, M + 4, H - 120, 'Huruf Hijaiyah', 48, 'CB')
    text(c, M + 4, H - 152, 'Mengenal, menebalkan, dan membaca huruf hijaiyah', 16, 'C', INK)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  usia 4-7 tahun  \u00b7  TK dan TPQ  \u00b7  panduan', 14, 'CB', MUTED)
    moon(c, W - M - 70, H - 82, 34, YELLOW, bg)
    star(c, W - M - 125, H - 60, 11, 4.6, fill=YELLOW, stroke=YELLOW)
    star(c, W - M - 30, H - 140, 8, 3.4, fill=YELLOW, stroke=YELLOW)
    show = [BY[n] for n in ['Alif', 'Ba', 'Ta', 'Tsa', 'Jim', 'Mim', 'Ya']]
    for i, L in enumerate(show):
        cx = W - M - 40 - i * 74; cy = H - 258
        col = LETTERCOLS[i % 7]
        c.setFillColor(col); c.circle(cx, cy, 31, stroke=0, fill=1)
        letter(c, L, cx, cy, 36, maxw=40, maxh=40, color=white)
    y = H - band - 40
    text(c, M, y, 'Isi seri', 15, 'CB'); y -= 12
    colx = [M, W / 2 + 6]
    for i, s in enumerate(SHEETS):
        th = THEMES[s['kind']]
        cx = colx[0 if i < 5 else 1]; yy = y - 22 - (i % 5) * 40
        c.setFillColor(th['main']); c.roundRect(cx, yy - 12, 44, 28, 6, stroke=0, fill=1)
        text(c, cx + 22, yy - 4, s['code'], 13, 'CB', white, 'c')
        text(c, cx + 54, yy + 3, s['title'], 12.5, 'CB')
        text(c, cx + 54, yy - 10, s['kind'].capitalize(), 9.5, 'C', th['main'])
    y = y - 22 - 5 * 40 + 4
    st = sty(11, 14.5)
    bh = 100
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Satu lembar sekali duduk, cukup 10-15 menit. Berhenti saat anak mulai bosan.<br/>'
            '2. Huruf hijaiyah dibaca dari <b>kanan ke kiri</b>. Tunjuk dan baca mulai dari kanan.<br/>'
            '3. Tempel <b>Tabel Huruf Hijaiyah</b> di dinding atau buka saat anak ragu.<br/>'
            '4. Selesai satu lembar, warnai bintang di <b>Lembar Bintang</b>. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Lembar ini untuk mengenalkan huruf sambil bermain, bukan untuk tes. Nama huruf mengikuti cara baca yang lazim di TPQ '
            '(Tsa, Kho, Shod, Dhod, Tho, Zho, Ghoin, Qof). \u1e24a (titik di bawah H) adalah huruf ke-6, ditulis begitu agar tidak tertukar dengan Ha, huruf ke-27. '
            'Ikuti cara baca ustadz atau ustadzah di TPQ anak bila berbeda.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_tabel(c):
    global T; T = THEMES['MENGENAL']
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'TABEL HURUF HIJAIYAH', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 68, 'Tabel Huruf Hijaiyah', 27, 'CB')
    text(c, M, H - 86, 'Tempel di dinding. Baca dari kanan ke kiri, baris demi baris.', 11.5, 'C', MUTED)
    rtl_arrow(c, W - M, H - 86)
    cols, gap = 7, 6
    cw = (W - 2 * M - (cols - 1) * gap) / cols; ch = 112
    y = H - 104
    for i, (L, nm) in enumerate(HIJ):
        r, q = divmod(i, cols)
        x = W - M - (q + 1) * cw - q * gap; yt = y - r * (ch + gap)
        col = LETTERCOLS[r * 2 % 7] if False else LETTERCOLS[(i) % 7]
        card(c, x, yt - ch, cw, ch, fill=white, stroke=THEMES['MENGENAL']['mid'], lw=1.3)
        text(c, x + 7, yt - 14, str(i + 1), 9.5, 'CB', MUTED)
        letter(c, L, x + cw / 2, yt - 50, 50, maxw=cw - 14, maxh=58, color=col)
        text(c, x + cw / 2, yt - ch + 11, nm, 14, 'CB', INK, 'c')
    y -= 4 * (ch + gap) + 6
    text(c, M, y - 6, 'Huruf tambahan di buku Iqro', 13, 'CB')
    for k, (L, nm) in enumerate(EXTRA):
        x = W - M - (k + 1) * cw - k * gap
        card(c, x, y - 4 - ch + 20, cw, ch - 20, stroke=THEMES['MEMBACA']['mid'], lw=1.3)
        letter(c, L, x + cw / 2, y - 40, 44, maxw=cw - 14, maxh=48, color=THEMES['MEMBACA']['main'])
        text(c, x + cw / 2, y - ch + 28, nm, 13, 'CB', INK, 'c')
    para(c, 'Di buku Iqro, Lam Alif dan Hamzah ditulis sesudah Ha dan sebelum Ya, sehingga jumlahnya 30. '
            'Sebagian buku menaruh Ha sebelum Wau. Nama huruf mengikuti cara baca yang lazim di TPQ.',
         M, y - 18, W - 2 * M - 2 * cw - 30, sty(10.5, 14, color=MUTED))
    footer(c, 'Tabel huruf hijaiyah')

def build_kunci(c):
    global T; T = THEMES['BERMAIN']
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Kunci dan Panduan', 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, dan tanda bahwa anak sudah bisa.', 11, 'C', MUTED)
    y = H - 100
    st = sty(10.2, 13.1)
    for s in SHEETS:
        th = THEMES[s['kind']]
        body = f"<b>{s['title']}.</b> <b>Kunci:</b> {s['kunci']}<br/><b>Sudah bisa jika:</b> {s['amati']}"
        h = para_h(body, W - 2 * M - 62, st)
        c.setFillColor(th['main']); c.roundRect(M, y - 22, 44, 22, 5, stroke=0, fill=1)
        text(c, M + 22, y - 15.5, s['code'], 11.5, 'CB', white, 'c')
        para(c, body, M + 56, y + 1, W - 2 * M - 64, st)
        y -= max(h, 24) + 8
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(M + 56, y + 4, W - M, y + 4)
    if y < M + 24: print('KUNCI OVERFLOW', y, file=sys.stderr)
    footer(c, 'Kunci dan panduan')

def build_bintang(c):
    global T; T = THEMES['BERMAIN']
    c.setFillColor(GOLD); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'LEMBAR BINTANG', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 66, 'Bintangku', 30, 'CB')
    text(c, M, H - 86, 'Selesai satu lembar, warnai satu bintang besar.', 12, 'C', MUTED)
    text(c, M + 290, H - 66, 'Nama', 12); c.setDash(1, 2); c.setStrokeColor(MUTED); c.line(M + 322, H - 68, W - M, H - 68); c.setDash()
    gap = 12; cw = (W - 2 * M - 4 * gap) / 5; ch = 190
    y = H - 110
    for i, s in enumerate(SHEETS):
        r, q = divmod(i, 5)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        th = THEMES[s['kind']]
        c.setFillColor(white); c.setStrokeColor(th['mid']); c.setLineWidth(1.4); c.roundRect(x, yt - ch, cw, ch, 10, stroke=1, fill=1)
        c.setFillColor(th['main']); c.roundRect(x + cw / 2 - 22, yt - 30, 44, 22, 6, stroke=0, fill=1)
        text(c, x + cw / 2, yt - 23.5, s['code'], 12, 'CB', white, 'c')
        para(c, s['title'], x + 6, yt - 36, cw - 12, sty(10.5, 12.5, 'CB', INK, 1))
        star(c, x + cw / 2, yt - 112, 38, 16, fill=white, lw=1.6)
        text(c, x + 8, yt - ch + 14, 'Tgl', 9.5, 'C', MUTED)
        c.setDash(1, 2); c.setStrokeColor(MUTED); c.setLineWidth(0.6); c.line(x + 26, yt - ch + 12, x + cw - 8, yt - ch + 12); c.setDash()
    y = y - 2 * (ch + gap) - 6
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.roundRect(M, y - 70, W - 2 * M, 70, 8, stroke=0, fill=1)
    star(c, M + 40, y - 35, 22, 9.5, fill=YELLOW, stroke=GOLD)
    para(c, '<b>Hebat!</b> Kalau sepuluh bintang sudah berwarna, kamu siap untuk seri berikutnya di deswara.id/worksheet.',
         M + 76, y - 18, W - 2 * M - 92, sty(13, 17))
    y -= 86
    st = sty(11, 14.5)
    c.setFillColor(THEMES['BERMAIN']['tint']); c.setStrokeColor(THEMES['BERMAIN']['mid']); c.roundRect(M, y - 58, W - 2 * M, 58, 7, stroke=1, fill=1)
    para(c, '<b>Mengelola TPQ atau bimbel?</b> Catat kehadiran dan perkembangan santri, kirim laporan ke orang tua, dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.',
         M + 12, y - 10, W - 2 * M - 24, st)
    footer(c, 'Lembar bintang')

# ================================================================ main
def make(path, pages, title):
    c = canvas.Canvas(path, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in pages:
        p(c); c.showPage()
    c.save()

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    pages = [build_cover, build_tabel] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci, build_bintang]
    make(os.path.join(out, 'Huruf-Hijaiyah-lengkap.pdf'), pages, 'Huruf Hijaiyah TK/TPQ - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Huruf Hijaiyah - deswara.id')
    make(os.path.join(out, 'Tabel-Huruf-Hijaiyah.pdf'), [build_tabel], 'Tabel Huruf Hijaiyah - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - Huruf Hijaiyah - deswara.id')
    make(os.path.join(out, 'Lembar-Bintang.pdf'), [build_bintang], 'Lembar Bintang - Huruf Hijaiyah - deswara.id')
    for s in SHEETS: print(s['code'], s['kunci'])
    print('ok')
