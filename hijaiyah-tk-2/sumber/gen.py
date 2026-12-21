# -*- coding: utf-8 -*-
# Seri 16 deswara.id/worksheet: Huruf Hijaiyah 2 TK/TPQ (10 lembar H11-H20, usia 5-7 tahun).
# Lanjutan seri Huruf Hijaiyah (H1-H10, berhenti di fathah): kasrah, dhommah, tanwin, dan kata pendek.
# Huruf Arab digambar dari font Noto Naskh Arabic (SIL OFL) lewat arab.py (HarfBuzz + fontTools).
# Kerangka halaman disalin dari sumber seri Huruf Hijaiyah; gambar dibuat sendiri (icons.py, gambar.py).
# Pakai: python3 gen.py <folder keluaran>    (butuh: pip install reportlab uharfbuzz fonttools)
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
from gambar import gambar

FD = '/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('C', FD + 'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CB', FD + 'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CI', FD + 'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CBI', FD + 'Carlito-BoldItalic.ttf'))
addMapping('C', 0, 0, 'C'); addMapping('C', 1, 0, 'CB'); addMapping('C', 0, 1, 'CI'); addMapping('C', 1, 1, 'CBI')

W, H = A4
M = 38
URL = 'deswara.id/worksheet'
SERIES = 'HURUF HIJAIYAH 2 \u00b7 TK/TPQ'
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


# ================================================================ harakat, tanwin, cara baca
KASRAH, DHOMMAH = '\u0650', '\u064f'
FATHATAIN, KASRATAIN, DHOMMATAIN = '\u064b', '\u064d', '\u064c'
F, K, D, FT, KT, DT = FATHAH, KASRAH, DHOMMAH, FATHATAIN, KASRATAIN, DHOMMATAIN
MARKNAME = {F: 'fathah', K: 'kasrah', D: 'dhommah', FT: 'fathatain', KT: 'kasratain', DT: 'dhommatain'}
VOW = {F: 'a', K: 'i', D: 'u', FT: 'an', KT: 'in', DT: 'un'}
MARKCOL = {F: Color(0.86, 0.20, 0.20), K: Color(0.15, 0.42, 0.85), D: Color(0.13, 0.58, 0.30),
           FT: Color(0.86, 0.20, 0.20), KT: Color(0.15, 0.42, 0.85), DT: Color(0.13, 0.58, 0.30)}
# huruf Latin pengganti bunyi konsonan, gaya TPQ/Iqro
CONS = {'Alif': '', 'Ba': 'b', 'Ta': 't', 'Tsa': 'ts', 'Jim': 'j', '\u1e24a': '\u1e25', 'Kho': 'kh', 'Dal': 'd',
        'Dzal': 'dz', 'Ro': 'r', 'Za': 'z', 'Sin': 's', 'Syin': 'sy', 'Shod': 'sh', 'Dhod': 'dh', 'Tho': 'th',
        'Zho': 'zh', '\u2018Ain': '\u2018', 'Ghoin': 'gh', 'Fa': 'f', 'Qof': 'q', 'Kaf': 'k', 'Lam': 'l', 'Mim': 'm',
        'Nun': 'n', 'Wau': 'w', 'Ha': 'h', 'Ya': 'y'}
# huruf tebal: berharakat fathah dibaca dengan bunyi o seperti di Iqro (ro, qo); kasrah dan dhommah tetap i dan u
HEAVY = {'Kho', 'Ro', 'Shod', 'Dhod', 'Tho', 'Zho', 'Ghoin', 'Qof'}
ALIF_H = {F: '\u0623', K: '\u0625', D: '\u0623'}   # alif berharakat ditulis dengan hamzah: أَ إِ أُ

def syl(L, m):
    """teks Arab satu suku kata"""
    if L == BY['Alif']: return ALIF_H[m] + m
    return L + m

def baca(L, m):
    n = NAME[L]; v = VOW[m]
    if n in HEAVY and v[0] == 'a': v = 'o' + v[1:]
    return CONS[n] + v

def S(name, m): return (BY[name], m)

# ================================================================ gambar huruf berharakat
def letter_mark(c, s, base, cx, cy, size, maxw=None, maxh=None, col=None, mcol=None):
    """s = teks lengkap (huruf + harakat); harakat diberi warna mcol, huruf warna col"""
    if maxw or maxh: size = arab.fit(s, size, maxw or 1e9, maxh or 1e9)
    x0, y0, x1, y1 = arab.bbox(s, size)
    ox, oy = cx - (x0 + x1) / 2, cy - (y0 + y1) / 2
    arab.draw(c, ox, oy, s, size, color=mcol or INK)
    arab.draw(c, ox, oy, base, size, color=col or INK)
    return size

def sy_draw(c, L, m, cx, cy, size, maxw=None, maxh=None, col=None, colored=False):
    s = syl(L, m); base = s[:-1]
    return letter_mark(c, s, base, cx, cy, size, maxw, maxh, col=col, mcol=MARKCOL[m] if colored else col)

def ghost_mark(c, L, m, cx, cy, size, maxw=None, maxh=None):
    s = syl(L, m)
    if maxw or maxh: size = arab.fit(s, size, maxw or 1e9, maxh or 1e9)
    x0, y0, x1, y1 = arab.bbox(s, size)
    ox, oy = cx - (x0 + x1) / 2, cy - (y0 + y1) / 2
    arab.draw(c, ox, oy, s, size, color=Color(0.72, 0.74, 0.78))
    arab.draw(c, ox, oy, s[:-1], size, color=INK)

def word_draw(c, w, cx, cy, size, maxw=None, maxh=None, col=INK):
    return arab.draw_c(c, w, cx, cy, size, maxw, maxh, color=col)

def star_cell(c, x, y, r=10):
    star(c, x, y, r, r * 0.42, fill=white)

# ================================================================ isi lembar
def p_harakat(c, sh, y, ybot):
    m = sh['mark']; mc = MARKCOL[m]
    hexc = '#%02x%02x%02x' % tuple(int(v * 255) for v in (mc.red, mc.green, mc.blue))
    y = instr(c, y, sh['intro'].replace('{N}', '<font color="%s">%s</font>' % (hexc, MARKNAME[m])), 'Kenal')
    bh = 80
    card(c, M, y - bh, W - 2 * M, bh, fill=T['tint'], stroke=T['mid'], r=10)
    cy = y - bh / 2 + 4
    letter(c, BY['Ba'], M + 60, cy, 46, maxh=50)
    text(c, M + 60, y - bh + 8, 'Ba', 11, 'CB', MUTED, 'c')
    text(c, M + 112, cy - 8, '+', 26, 'CB', MUTED, 'c')
    arab.draw_c(c, m, M + 160, cy, 60, color=mc)
    text(c, M + 160, y - bh + 8, MARKNAME[m], 11, 'CB', MUTED, 'c')
    text(c, M + 208, cy - 8, '=', 26, 'CB', MUTED, 'c')
    sy_draw(c, BY['Ba'], m, M + 262, cy, 46, maxh=66, colored=True)
    text(c, M + 318, cy - 7, 'dibaca', 15, 'C', INK)
    text(c, M + 372, cy - 10, baca(BY['Ba'], m), 30, 'CB', T['main'])
    y -= bh + 12
    y = instr(c, y, 'Baca bersama Ayah, Bunda, atau Ustadzah dari kanan ke kiri. Warnai bintang setelah dibaca.', 'Baca')
    rows = sh['baca']; gap = 8
    cw = (W - 2 * M - 3 * gap) / 4; ch = 52
    for r, row in enumerate(rows):
        yt = y - r * (ch + gap)
        for k, L in enumerate(row):
            x = W - M - (k + 1) * cw - k * gap
            card(c, x, yt - ch, cw, ch, stroke=T['mid'], lw=1.2)
            sy_draw(c, L, m, x + cw / 2 + 14, yt - ch / 2, 36, maxw=cw - 48, maxh=ch - 8)
            star_cell(c, x + 20, yt - ch / 2, 11)
    y -= len(rows) * (ch + gap) + 4
    y = instr(c, y, 'Tarik garis dari huruf ke bacaannya.', 'Jodoh')
    pairs = sh['jodoh']; n = len(pairs)
    x0, x1 = M + 20, W - M - 20
    lh = 58; th = 34; space = max(30, (y - ybot) - lh - th - 24)
    for i, (L, lat) in enumerate(pairs):
        cx = rtl_x(x0, x1, n, i)
        c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(1)
        c.roundRect(cx - 32, y - lh, 64, lh, 8, stroke=1, fill=1)
        sy_draw(c, L, m, cx, y - lh / 2, 36, maxw=46, maxh=lh - 10, col=LETTERCOLS[i % 7])
        dot(c, cx, y - lh - 9, 4.2, T['main'])
        ly = y - lh - space
        dot(c, cx, ly, 4.2, T['main'])
        c.setFillColor(T['tint']); c.roundRect(cx - 34, ly - 9 - th, 68, th, 8, stroke=0, fill=1)
        text(c, cx, ly - 9 - th / 2 - 6, lat, 18, 'CB', INK, 'c')

def p_tebal(c, sh, y, ybot):
    y = instr(c, y, 'Tebalkan harakat yang abu-abu, lalu baca dari kanan ke kiri.', 'Tulis')
    rows = sh['rows']; rh = 104; gap = 8
    lw_ = 112; n = len(rows[0][1]); cw = (W - 2 * M - lw_ - gap * n) / n
    for r, (m, letters) in enumerate(rows):
        yt = y - r * (rh + gap)
        mc = MARKCOL[m]
        card(c, W - M - lw_, yt - rh, lw_, rh, fill=T['tint'], stroke=T['mid'], r=9)
        arab.draw_c(c, m, W - M - lw_ / 2, yt - 34, 70, color=mc)
        text(c, W - M - lw_ / 2, yt - rh + 26, MARKNAME[m], 14, 'CB', INK, 'c')
        text(c, W - M - lw_ / 2, yt - rh + 10, 'bunyi ' + VOW[m], 11, 'C', MUTED, 'c')
        for k, L in enumerate(letters):
            x = W - M - lw_ - gap - (k + 1) * cw - k * gap
            card(c, x, yt - rh, cw, rh, stroke=LINE, r=8)
            ghost_mark(c, L, m, x + cw / 2, yt - rh / 2, 72, maxw=cw - 16, maxh=rh - 12)
    y -= len(rows) * (rh + gap) + 4
    y = instr(c, y, 'Tulis sendiri! Beri harakat sesuai perintah di bawah huruf, lalu baca.', 'Hebat')
    items = sh['tulis']; n = len(items); g = 8; cw = (W - 2 * M - (n - 1) * g) / n; ch = min(190, y - ybot)
    for i, (L, m) in enumerate(items):
        x = W - M - (i + 1) * cw - i * g
        card(c, x, y - ch, cw, ch, stroke=T['mid'], lw=1.2)
        letter(c, L, x + cw / 2, y - ch / 2 + 10, 56, maxw=cw - 30, maxh=54, color=LETTERCOLS[i % 7])
        c.setFillColor(T['tint']); c.roundRect(x + 6, y - ch + 6, cw - 12, 22, 6, stroke=0, fill=1)
        text(c, x + cw / 2, y - ch + 13, 'beri ' + MARKNAME[m], 11, 'CB', MARKCOL[m], 'c')

def p_tebak(c, sh, y, ybot):
    y = instr(c, y, 'Lihat harakatnya. Lingkari bunyinya: a, i, atau u.')
    items = sh['items']; cols = 6; gap = 8
    cw = (W - 2 * M - (cols - 1) * gap) / cols; ch = 134
    for i, (L, m) in enumerate(items):
        r, q = divmod(i, cols)
        x = W - M - (q + 1) * cw - q * gap; yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, stroke=T['mid'], lw=1.3)
        text(c, x + 7, yt - 13, str(i + 1), 9.5, 'CB', MUTED)
        sy_draw(c, L, m, x + cw / 2, yt - 56, 56, maxw=cw - 24, maxh=78)
        for k, v in enumerate('aiu'):
            bx = x + cw / 2 + (k - 1) * 22
            c.setStrokeColor(LINE); c.setFillColor(white); c.setLineWidth(1); c.circle(bx, yt - ch + 17, 9, stroke=1, fill=1)
            text(c, bx, yt - ch + 12.5, v, 13, 'CB', INK, 'c')
    rows = (len(items) + cols - 1) // cols
    y -= rows * (ch + gap) + 6
    y = instr(c, y, 'Hitung! Ada berapa fathah, kasrah, dan dhommah di kereta ini? Tulis angkanya.', 'Hitung')
    seq = sh['hitung']; n = len(seq)
    bh = 64
    card(c, M, y - bh, W - 2 * M, bh, stroke=LINE, r=9)
    for k, (L, m) in enumerate(seq):
        cx = rtl_x(M + 6, W - M - 6, n, k)
        c.setStrokeColor(T['mid']); c.setFillColor(white); c.setLineWidth(1.2); c.circle(cx, y - bh / 2, 24, stroke=1, fill=1)
        sy_draw(c, L, m, cx, y - bh / 2, 32, maxw=30, maxh=40)
    y -= bh + 14
    bw = (W - 2 * M - 2 * 16) / 3; bh2 = min(100, y - ybot)
    for k, m in enumerate((F, K, D)):
        x = W - M - (k + 1) * bw - k * 16
        card(c, x, y - bh2, bw, bh2, fill=T['tint'], stroke=MARKCOL[m], lw=1.4)
        arab.draw_c(c, m, x + bw - 34, y - bh2 / 2 + 10, 64, color=MARKCOL[m])
        text(c, x + bw - 34, y - bh2 + 12, MARKNAME[m], 12, 'CB', INK, 'c')
        c.setFillColor(white); c.setStrokeColor(MARKCOL[m]); c.setLineWidth(1.4)
        c.roundRect(x + 16, y - bh2 + 12, 64, bh2 - 24, 8, stroke=1, fill=1)
        text(c, x + 90, y - bh2 / 2 - 4, 'ada', 12, 'C', MUTED)

def p_babibu(c, sh, y, ybot):
    y = instr(c, y, 'Baca dari kanan ke kiri: fathah, kasrah, dhommah. Warnai bintang setelah satu baris dibaca.', 'Baca')
    rows = sh['rows']; gap = 6
    nw = 78; sw = 40; cw = (W - 2 * M - nw - sw - 4 * gap) / 3; rh = 42
    # judul kolom
    for k, m in enumerate((F, K, D)):
        x = W - M - nw - gap - (k + 1) * cw - k * gap
        c.setFillColor(MARKCOL[m]); c.roundRect(x, y - 20, cw, 20, 6, stroke=0, fill=1)
        text(c, x + cw / 2, y - 14, MARKNAME[m] + '  \u00b7  bunyi ' + VOW[m], 11, 'CB', white, 'c')
    y -= 26
    for r, L in enumerate(rows):
        yt = y - r * (rh + gap)
        c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1)
        c.roundRect(W - M - nw, yt - rh, nw, rh, 8, stroke=1, fill=1)
        letter(c, L, W - M - 22, yt - rh / 2, 28, maxw=28, maxh=rh - 10, color=LETTERCOLS[r % 7])
        text(c, W - M - nw + 6, yt - rh / 2 - 4, NAME[L], 11.5, 'CB', INK)
        for k, m in enumerate((F, K, D)):
            x = W - M - nw - gap - (k + 1) * cw - k * gap
            card(c, x, yt - rh, cw, rh, stroke=LINE, r=7)
            sy_draw(c, L, m, x + cw / 2, yt - rh / 2, 32, maxw=cw - 20, maxh=rh - 6)
        star_cell(c, M + sw / 2, yt - rh / 2, 12)
    y -= len(rows) * (rh + gap) + 6
    y = instr(c, y, 'Baca campur! Harakatnya acak, perhatikan baik-baik.', 'Hebat')
    mix = sh['campur']; per = 6; g = 8; cw = (W - 2 * M - (per - 1) * g) / per
    ch = min(52, (y - ybot - g) / 2)
    for i, (L, m) in enumerate(mix):
        r, q = divmod(i, per)
        x = W - M - (q + 1) * cw - q * g; yt = y - r * (ch + g)
        card(c, x, yt - ch, cw, ch, stroke=T['mid'], lw=1.2)
        sy_draw(c, L, m, x + cw / 2, yt - ch / 2, 34, maxw=cw - 20, maxh=ch - 8)

def p_dengar(c, sh, y, ybot):
    y = instr(c, y, 'Ayah atau Bunda membaca bunyi di kotak kuning. Dengarkan, lalu lingkari yang dibaca.', 'Dengar')
    rows = sh['rows']; per = len(rows) // 2; gap = 14
    colw = (W - 2 * M - gap) / 2; rh = (y - ybot) / per
    for i, (lat, opts) in enumerate(rows):
        col, r = divmod(i, per)
        x0 = W - M - (col + 1) * colw - col * gap; yt = y - r * rh; bh = rh - 8
        card(c, x0, yt - bh, colw, bh, fill=T['tint'] if r % 2 == 0 else white, stroke=T['mid'], r=8)
        text(c, x0 + 10, yt - 16, str(i + 1), 11, 'CB', MUTED)
        c.setFillColor(Color(1.0, 0.93, 0.62)); c.roundRect(x0 + 10, yt - bh + 8, 56, bh - 30, 7, stroke=0, fill=1)
        text(c, x0 + 38, yt - bh / 2 - 10, lat, 17, 'CB', INK, 'c')
        slot = (colw - 84) / len(opts)
        for k, (L, m) in enumerate(opts):
            cx = x0 + colw - 8 - (k + 0.5) * slot
            c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(1)
            c.roundRect(cx - slot / 2 + 4, yt - bh + 6, slot - 8, bh - 12, 7, stroke=1, fill=1)
            sy_draw(c, L, m, cx, yt - bh / 2, 36, maxw=slot - 22, maxh=bh - 22)

def p_tanwin(c, sh, y, ybot):
    y = instr(c, y, 'Harakat yang ditulis dua kali namanya <font color="#d33">tanwin</font>. Bunyinya ditambah n: an, in, un.', 'Kenal')
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3; ch = 118
    for k, m in enumerate((FT, KT, DT)):
        x = W - M - (k + 1) * cw - k * gap
        card(c, x, y - ch, cw, ch, fill=T['tint'], stroke=MARKCOL[m], lw=1.5)
        text(c, x + cw / 2, y - 18, MARKNAME[m], 14, 'CB', MARKCOL[m], 'c')
        sy_draw(c, BY['Ba'], m, x + cw / 2 + 34, y - 64, 50, maxh=62, colored=True)
        text(c, x + cw / 2 - 30, y - 64, 'dibaca', 11, 'C', MUTED, 'c')
        text(c, x + cw / 2 - 30, y - 84, baca(BY['Ba'], m), 24, 'CB', INK, 'c')
        single = {FT: F, KT: K, DT: D}[m]
        text(c, x + cw / 2, y - ch + 10, 'bukan ' + baca(BY['Ba'], single) + ', tetapi ' + baca(BY['Ba'], m), 10.5, 'C', MUTED, 'c')
    y -= ch + 12
    y = instr(c, y, 'Baca dari kanan ke kiri. Warnai bintang setelah dibaca.', 'Baca')
    rows = sh['baca']; g = 8; cw = (W - 2 * M - 3 * g) / 4; ch = 52
    for r, row in enumerate(rows):
        yt = y - r * (ch + g)
        for k, (L, m) in enumerate(row):
            x = W - M - (k + 1) * cw - k * g
            card(c, x, yt - ch, cw, ch, stroke=T['mid'], lw=1.2)
            sy_draw(c, L, m, x + cw / 2 + 14, yt - ch / 2, 36, maxw=cw - 48, maxh=ch - 8)
            star_cell(c, x + 20, yt - ch / 2, 11)
    y -= len(rows) * (ch + g) + 4
    y = instr(c, y, 'Di dalam kata, fathatain biasanya diikuti alif. Alif itu tidak dibaca.', 'Ingat')
    bh = min(96, y - ybot)
    card(c, M, y - bh, W - 2 * M, bh, fill=white, stroke=T['mid'], lw=1.3, r=10)
    w, lat, arti = sh['contoh']
    word_draw(c, w, W - M - 110, y - bh / 2, 48, maxw=170, maxh=bh - 16)
    text(c, W - M - 230, y - bh / 2 - 7, '=', 22, 'CB', MUTED, 'c')
    text(c, W - M - 256, y - bh / 2 + 2, lat, 24, 'CB', T['main'], 'r')
    text(c, W - M - 256, y - bh / 2 - 18, 'artinya: ' + arti, 11.5, 'C', MUTED, 'r')

def p_jtanwin(c, sh, y, ybot):
    y = instr(c, y, 'Tarik garis dari huruf bertanwin ke bacaannya.', 'Jodoh')
    gap = 14; bw = (W - 2 * M - gap) / 2; bh = 262
    for b, (items, labels) in enumerate(sh['boxes']):
        x = W - M - (b + 1) * bw - b * gap
        card(c, x, y - bh, bw, bh, stroke=T['mid'], lw=1.3)
        n = len(items); rh = (bh - 16) / n
        for i in range(n):
            cy = y - 8 - (i + 0.5) * rh
            c.setFillColor(T['tint']); c.roundRect(x + 12, cy - 17, 78, 34, 8, stroke=0, fill=1)
            text(c, x + 51, cy - 6, labels[i], 17, 'CB', INK, 'c')
            dot(c, x + 100, cy, 4.2, T['main'])
            c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(1)
            c.roundRect(x + bw - 74, cy - rh / 2 + 4, 62, rh - 8, 8, stroke=1, fill=1)
            L, m = items[i]
            sy_draw(c, L, m, x + bw - 43, cy, 34, maxw=48, maxh=rh - 14, col=LETTERCOLS[(i + 2 * b) % 7])
            dot(c, x + bw - 84, cy, 4.2, T['main'])
    y -= bh + 12
    y = instr(c, y, 'Warnai kotak yang bertanwin (harakatnya dua). Ada berapa? Tulis angkanya.', 'Cari')
    seq = sh['cari']; per = 6; g = 8; aw = 70
    cw = (W - 2 * M - aw - 10 - (per - 1) * g) / per; ch = min(62, (y - ybot - g) / 2)
    for i, (L, m) in enumerate(seq):
        r, q = divmod(i, per)
        x = W - M - (q + 1) * cw - q * g; yt = y - r * (ch + g)
        card(c, x, yt - ch, cw, ch, stroke=LINE, lw=1.2)
        text(c, x + cw - 6, yt - 12, str(i + 1), 9, 'CB', MUTED, 'r')
        sy_draw(c, L, m, x + cw / 2, yt - ch / 2, 38, maxw=cw - 24, maxh=ch - 12)
    tot = 2 * ch + g
    text(c, M + aw / 2, y - 16, 'Ada', 12, 'CB', MUTED, 'c')
    c.setStrokeColor(T['main']); c.setLineWidth(1.4); c.setFillColor(white)
    c.roundRect(M + 6, y - tot + 4, aw - 12, tot - 30, 8, stroke=1, fill=1)

def p_gabung(c, sh, y, ybot):
    y = instr(c, y, 'Baca suku katanya satu per satu, lalu baca kata yang sudah disambung. Warnai bintangnya.', 'Gabung')
    rows = sh['words']; gap = 7; rh = (y - ybot) / len(rows) - gap
    sw, sg = 52, 6
    for r, (w, parts, lat, arti) in enumerate(rows):
        yt = y - r * (rh + gap)
        card(c, M, yt - rh, W - 2 * M, rh, fill=T['tint'] if r % 2 == 0 else white, stroke=T['mid'], r=9)
        # suku kata terpisah, dari kanan
        for k, s in enumerate(parts):
            x = W - M - 10 - (k + 1) * sw - k * sg
            c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(1)
            c.roundRect(x, yt - rh + 6, sw, rh - 12, 7, stroke=1, fill=1)
            arab.draw_c(c, s, x + sw / 2, yt - rh / 2, 30, sw - 12, rh - 18, color=LETTERCOLS[(r + k) % 7])
        xa = W - M - 10 - len(parts) * (sw + sg) - 6
        c.setStrokeColor(T['main']); c.setFillColor(T['main']); c.setLineWidth(2)
        c.line(xa - 30, yt - rh / 2, xa, yt - rh / 2)
        p = c.beginPath(); p.moveTo(xa - 36, yt - rh / 2); p.lineTo(xa - 27, yt - rh / 2 + 5); p.lineTo(xa - 27, yt - rh / 2 - 5); p.close()
        c.drawPath(p, stroke=0, fill=1)
        wx1 = xa - 44; ww = 150
        c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(1.6)
        c.roundRect(wx1 - ww, yt - rh + 5, ww, rh - 10, 9, stroke=1, fill=1)
        word_draw(c, w, wx1 - ww / 2, yt - rh / 2, 38, maxw=ww - 20, maxh=rh - 16)
        text(c, M + 14, yt - rh / 2 + 3, 'artinya:', 10.5, 'C', MUTED)
        text(c, M + 14, yt - rh / 2 - 11, arti, 12, 'CB', INK)
        star_cell(c, wx1 - ww - 22, yt - rh / 2, 11)

def p_kata(c, sh, y, ybot):
    y = instr(c, y, 'Baca katanya bersama Ayah atau Bunda, lalu tarik garis ke gambarnya.', 'Jodoh')
    words, pics = sh['kata'], sh['gambar']; n = len(words)
    bh = 360; rh = bh / n
    wx = W - M - 170; px = M + 30
    for i in range(n):
        cy = y - (i + 0.5) * rh
        w = words[i][0]
        c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1.2)
        c.roundRect(wx, cy - rh / 2 + 5, 170, rh - 10, 9, stroke=1, fill=1)
        word_draw(c, w, wx + 85, cy, 34, maxw=140, maxh=rh - 18)
        dot(c, wx - 12, cy, 4.4, T['main'])
        c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(1)
        c.roundRect(px, cy - rh / 2 + 4, 110, rh - 8, 9, stroke=1, fill=1)
        gambar(c, pics[i], px + 55, cy, rh - 18)
        dot(c, px + 122, cy, 4.4, T['main'])
    y -= bh + 12
    y = instr(c, y, 'Baca lagi! Warnai bintang setelah dibaca.', 'Baca')
    more = sh['lagi']; per = len(more); g = 8; cw = (W - 2 * M - (per - 1) * g) / per; ch = min(96, y - ybot)
    for i, (w, lat, arti) in enumerate(more):
        x = W - M - (i + 1) * cw - i * g
        card(c, x, y - ch, cw, ch, stroke=T['mid'], lw=1.2)
        word_draw(c, w, x + cw / 2, y - ch / 2 + 8, 36, maxw=cw - 24, maxh=ch - 40, col=LETTERCOLS[(i * 2) % 7])
        star_cell(c, x + 16, y - 16, 9)
        text(c, x + cw / 2, y - ch + 10, 'artinya: ' + arti, 10.5, 'C', MUTED, 'c')

# ================================================================ data lembar
def L_(n): return BY[n]
def ss(m, names): return [L_(n) for n in names]

KASRAH_BACA = [ss(K, r) for r in (['Ba', 'Ta', 'Tsa', 'Jim'], ['Dal', 'Dzal', 'Ro', 'Za'], ['Kaf', 'Lam', 'Mim', 'Nun'])]
DHOMMAH_BACA = [ss(D, r) for r in (['Ba', 'Ta', 'Tsa', 'Jim'], ['Dal', 'Dzal', 'Ro', 'Za'], ['Sin', 'Syin', 'Fa', 'Qof'])]

def jodoh_pairs(m, names, labels):
    letters = [L_(n) for n in names]
    assert sorted(labels) == sorted(baca(L, m) for L in letters), (labels, names)
    return list(zip(letters, labels))
KASRAH_JODOH = jodoh_pairs(K, ['Sin', 'Fa', 'Ya', 'Qof', 'Wau'], ['fi', 'wi', 'si', 'yi', 'qi'])
DHOMMAH_JODOH = jodoh_pairs(D, ['Kaf', 'Lam', 'Mim', 'Nun', 'Ya'], ['nu', 'yu', 'ku', 'mu', 'lu'])

TEBAL_ROWS = [(m, ss(m, ['Ba', 'Ta', 'Nun', 'Mim', 'Lam'])) for m in (F, K, D)]
TEBAL_TULIS = [S('Dal', K), S('Sin', D), S('Ya', F), S('Fa', K), S('Jim', D), S('Wau', F)]

TEBAK = [S('Mim', F), S('Ta', K), S('Dal', D), S('Ya', K), S('Ba', D), S('Nun', F),
         S('Kaf', K), S('Lam', D), S('Sin', F), S('Jim', K), S('Fa', D), S('Wau', F)]
HITUNG = [S('Ba', F), S('Ta', K), S('Ba', D), S('Mim', K), S('Nun', K), S('Lam', F), S('Dal', D), S('Kaf', K), S('Ya', F), S('Sin', D)]

BABIBU = ss(None, ['Ba', 'Ta', 'Jim', 'Dal', 'Ro', 'Sin', 'Mim'])
CAMPUR = [S('Ba', K), S('Jim', F), S('Ta', D), S('Ro', K), S('Dal', F), S('Sin', D),
          S('Mim', K), S('Ba', D), S('Ro', F), S('Jim', D), S('Ta', F), S('Dal', K)]

# dengar: (bunyi yang dibacakan, pilihan dari kanan)
DENGAR_SPEC = [('bi', [S('Ba', F), S('Ba', K), S('Ba', D)]),
               ('tu', [S('Ta', K), S('Ta', F), S('Ta', D)]),
               ('ma', [S('Mim', D), S('Mim', K), S('Mim', F)]),
               ('ki', [S('Kaf', K), S('Kaf', D), S('Kaf', F)]),
               ('du', [S('Dal', F), S('Dal', D), S('Dal', K)]),
               ('ji', [S('Jim', D), S('Jim', F), S('Jim', K)]),
               ('su', [S('Syin', D), S('Sin', D), S('Tsa', D)]),
               ('fi', [S('Qof', K), S('Tsa', K), S('Fa', K)]),
               ('nu', [S('Nun', D), S('Ba', D), S('Ta', D)]),
               ('ri', [S('Za', K), S('Dal', K), S('Ro', K)])]
def _dengar(lat, opts):
    reads = [baca(L, m) for L, m in opts]
    assert len(set(reads)) == len(reads) and reads.count(lat) == 1, (lat, reads)
    return reads.index(lat)
DENGAR_ANS = [_dengar(lat, o) for lat, o in DENGAR_SPEC]

TANWIN_BACA = [[S('Ba', FT), S('Ta', KT), S('Jim', DT), S('Dal', FT)],
               [S('Sin', KT), S('Mim', DT), S('Nun', FT), S('Lam', KT)],
               [S('Kaf', DT), S('Ya', FT), S('Fa', KT), S('Wau', DT)]]
TANWIN_CONTOH = ('\u0648\u064e\u0644\u064e\u062f\u064b\u0627', 'waladan', 'seorang anak')   # وَلَدًا

def jt_box(names_marks, labels):
    items = [S(n, m) for n, m in names_marks]
    assert sorted(labels) == sorted(baca(L, m) for L, m in items), labels
    return (items, labels)
JT_BOXES = [jt_box([('Kaf', DT), ('Mim', FT), ('Nun', KT), ('Lam', DT), ('Sin', FT)], ['man', 'lun', 'san', 'kun', 'nin']),
            jt_box([('Dal', KT), ('Ro', DT), ('Fa', FT), ('Ta', KT), ('Jim', DT)], ['tin', 'fan', 'jun', 'din', 'run'])]
JT_CARI = [S('Ba', F), S('Ba', FT), S('Mim', KT), S('Mim', K), S('Dal', DT), S('Nun', F),
           S('Dal', D), S('Lam', DT), S('Ya', K), S('Sin', FT), S('Kaf', D), S('Ya', KT)]

# kata: hanya fathah, kasrah, dhommah, tanwin (tanpa sukun, mad, atau tasydid)
def W_(s): return s
GABUNG = [('\u0643\u064e\u062a\u064e\u0628\u064e', 'menulis'),     # كَتَبَ
          ('\u062c\u064e\u0644\u064e\u0633\u064e', 'duduk'),       # جَلَسَ
          ('\u0623\u064e\u0643\u064e\u0644\u064e', 'makan'),       # أَكَلَ
          ('\u0634\u064e\u0631\u0650\u0628\u064e', 'minum'),       # شَرِبَ
          ('\u0644\u064e\u0639\u0650\u0628\u064e', 'bermain'),     # لَعِبَ
          ('\u0630\u064e\u0647\u064e\u0628\u064e', 'pergi'),       # ذَهَبَ
          ('\u0633\u064e\u0645\u0650\u0639\u064e', 'mendengar')]   # سَمِعَ
ALIFH = {'\u0623': BY['Alif'], '\u0625': BY['Alif']}

def split_syl(w):
    """pisah kata menjadi suku kata (huruf + harakat) dan bacaannya"""
    out, lat = [], []
    i = 0
    while i < len(w):
        ch = w[i]; m = w[i + 1]
        assert m in VOW, (w, i)
        base = ALIFH.get(ch, ch)
        assert base in NAME, ch
        out.append(ch + m); lat.append(baca(base, m))
        i += 2
        if m == FT and i < len(w) and w[i] == '\u0627': i += 1   # alif sesudah fathatain tidak dibaca
    return out, lat

GABUNG = [(w, *split_syl(w), arti) for w, arti in GABUNG]
GABUNG = [(w, parts, ''.join(lat), arti) for w, parts, lat, arti in GABUNG]
assert [g[2] for g in GABUNG] == ['kataba', 'jalasa', 'akala', 'syariba', 'la\u2018iba', 'dzahaba', 'sami\u2018a'], [g[2] for g in GABUNG]

KATA = [('\u0642\u064e\u0645\u064e\u0631\u064c', 'bulan'),    # قَمَرٌ
        ('\u0633\u064e\u0645\u064e\u0643\u064c', 'ikan'),     # سَمَكٌ
        ('\u0648\u064e\u0631\u064e\u0642\u064c', 'daun'),     # وَرَقٌ
        ('\u0644\u064e\u0628\u064e\u0646\u064c', 'susu'),     # لَبَنٌ
        ('\u0639\u0650\u0646\u064e\u0628\u064c', 'anggur'),   # عِنَبٌ
        ('\u0634\u064e\u062c\u064e\u0631\u064c', 'pohon')]    # شَجَرٌ
KATA = [(w, ''.join(split_syl(w)[1]), arti) for w, arti in KATA]
assert [k[1] for k in KATA] == ['qomarun', 'samakun', 'waroqun', 'labanun', '\u2018inabun', 'syajarun'], [k[1] for k in KATA]
KATA_GAMBAR = ['daun', 'anggur', 'bulan', 'pohon', 'ikan', 'susu']   # urutan gambar di kiri, dari atas
assert sorted(KATA_GAMBAR) == sorted(k[2] for k in KATA)
LAGI = [('\u0648\u064e\u0644\u064e\u062f\u064c', 'anak'),      # وَلَدٌ
        ('\u0623\u064e\u0633\u064e\u062f\u064c', 'singa'),     # أَسَدٌ
        ('\u0642\u064e\u0644\u064e\u0645\u064c', 'pena'),      # قَلَمٌ
        ('\u062c\u064e\u0645\u064e\u0644\u064c', 'unta')]      # جَمَلٌ
LAGI = [(w, ''.join(split_syl(w)[1]), arti) for w, arti in LAGI]
assert [k[1] for k in LAGI] == ['waladun', 'asadun', 'qolamun', 'jamalun']
assert split_syl(TANWIN_CONTOH[0])[1] == ['wa', 'la', 'dan']

# ---------------------------------------------------------------- kunci
def rows_txt(rows, m=None):
    return '; '.join('baris %d: %s' % (i + 1, ' '.join(baca(L, m) if m else baca(*L) for L in r)) for i, r in enumerate(rows))
def jodoh_txt(pairs, m): return ', '.join('%s = %s' % (NAME[L] + ' ' + MARKNAME[m], baca(L, m)) for L, _ in pairs)
def kunci_tebal():
    a = '; '.join('%s: %s' % (MARKNAME[m], ' '.join(baca(L, m) for L in ls)) for m, ls in TEBAL_ROWS)
    b = ', '.join('%s %s = %s' % (NAME[L], MARKNAME[m], baca(L, m)) for L, m in TEBAL_TULIS)
    return 'Baris tebal: ' + a + '. Tulis sendiri: ' + b + '.'
def kunci_tebak():
    a = ', '.join('%d %s' % (i + 1, VOW[m]) for i, (_, m) in enumerate(TEBAK))
    cnt = {m: sum(1 for _, x in HITUNG if x == m) for m in (F, K, D)}
    assert sum(cnt.values()) == len(HITUNG)
    return 'Bagian 1: ' + a + '. Hitung: fathah %d, kasrah %d, dhommah %d (bacaan dari kanan: %s).' % (
        cnt[F], cnt[K], cnt[D], ' '.join(baca(L, m) for L, m in HITUNG))
def kunci_babibu():
    a = '; '.join('%s: %s' % (NAME[L], ' '.join(baca(L, m) for m in (F, K, D))) for L in BABIBU)
    b = ' '.join(baca(L, m) for L, m in CAMPUR)
    return a + '. Baca campur, dari kanan: ' + b + '.'
def kunci_dengar():
    pos = ['kanan', 'tengah', 'kiri']
    return ', '.join('%d %s (%s)' % (i + 1, lat, pos[a]) for i, ((lat, _), a) in enumerate(zip(DENGAR_SPEC, DENGAR_ANS))) + '.'
def kunci_tanwin():
    return rows_txt(TANWIN_BACA).capitalize() + '. Contoh: waladan, alifnya tidak dibaca.'
def kunci_jtanwin():
    out = []
    for items, _ in JT_BOXES: out.append(', '.join(baca(L, m) for L, m in items))
    tw = [i + 1 for i, (_, m) in enumerate(JT_CARI) if m in (FT, KT, DT)]
    return ('Huruf dari atas ke bawah: kotak kanan %s; kotak kiri %s. Warnai: kotak nomor %s, ada %d.'
            % (out[0], out[1], ', '.join(map(str, tw)), len(tw)))
def kunci_gabung(): return '; '.join('%s (%s)' % ('-'.join(split_syl(w)[1]), arti) for w, _, _, arti in GABUNG) + '.'
def kunci_kata():
    a = ', '.join('%s = %s' % (lat, arti) for _, lat, arti in KATA)
    b = ', '.join('%s (%s)' % (lat, arti) for _, lat, arti in LAGI)
    return 'Jodohkan: ' + a + '. Baca lagi: ' + b + '.'

TIP_TEBAL = 'Huruf tebal berharakat fathah dibaca dengan bunyi o seperti di Iqro: ro, qo. Dengan kasrah dan dhommah bunyinya tetap i dan u: ri, ru, qi, qu.'

SHEETS = [
 dict(code='H11', kind='MENGENAL', title='Mengenal Kasrah', sub='Harakat kasrah dibaca i \u00b7 usia 5-7 tahun', fn=p_harakat, mark=K,
      intro='Garis kecil di bawah huruf namanya {N}. Huruf berharakat kasrah dibaca dengan bunyi i.',
      baca=KASRAH_BACA, jodoh=KASRAH_JODOH,
      tips='Bedakan dengan fathah: fathah di atas huruf (a), kasrah di bawah huruf (i). Saat membaca, ajak anak menunjuk garis kecil di bawah huruf. ' + TIP_TEBAL,
      kunci=rows_txt(KASRAH_BACA, K).capitalize() + '. Jodohkan: ' + jodoh_txt(KASRAH_JODOH, K) + '.',
      amati='Anak membaca i, bukan a, saat melihat garis di bawah huruf.'),
 dict(code='H12', kind='MENGENAL', title='Mengenal Dhommah', sub='Harakat dhommah dibaca u \u00b7 usia 5-7 tahun', fn=p_harakat, mark=D,
      intro='Tanda seperti wau kecil di atas huruf namanya {N}. Huruf berharakat dhommah dibaca dengan bunyi u.',
      baca=DHOMMAH_BACA, jodoh=DHOMMAH_JODOH,
      tips='Dhommah bentuknya seperti huruf wau kecil. Bibir dibulatkan saat membaca u. Bacakan dulu satu baris, lalu minta anak menirukan, lalu anak membaca sendiri.',
      kunci=rows_txt(DHOMMAH_BACA, D).capitalize() + '. Jodohkan: ' + jodoh_txt(DHOMMAH_JODOH, D) + '.',
      amati='Anak bisa menyebut nama harakat dhommah dan membaca bunyinya u.'),
 dict(code='H13', kind='MENGENAL', title='Tebalkan Harakat', sub='Menulis fathah, kasrah, dan dhommah \u00b7 usia 5-7 tahun', fn=p_tebal,
      rows=TEBAL_ROWS, tulis=TEBAL_TULIS,
      tips='Huruf di setiap baris sama, hanya harakatnya yang berbeda. Setelah menebalkan, baca satu baris bersama. Di bagian Tulis sendiri, bacakan perintahnya: fathah di atas, kasrah di bawah, dhommah di atas.',
      kunci=kunci_tebal(),
      amati='Anak menaruh kasrah di bawah huruf, serta fathah dan dhommah di atas huruf.'),
 dict(code='H14', kind='MENCARI', title='Apa Harakatnya?', sub='Membedakan fathah, kasrah, dan dhommah \u00b7 usia 5-7 tahun', fn=p_tebak,
      items=TEBAK, hitung=HITUNG,
      tips='Tanyakan dulu "garisnya di atas atau di bawah?" lalu "garis atau wau kecil?". Untuk bagian Hitung, beri tanda pada harakat yang sudah dihitung agar tidak terhitung dua kali.',
      kunci=kunci_tebak(),
      amati='Anak menjawab dengan melihat bentuk dan letak harakat, tidak menebak.'),
 dict(code='H15', kind='MEMBACA', title='Ba Bi Bu', sub='Membaca satu huruf dengan tiga harakat \u00b7 usia 5-7 tahun', fn=p_babibu,
      rows=BABIBU, campur=CAMPUR,
      tips='Baca berirama seperti di TPQ: ba bi bu, ta ti tu. Kalau anak sudah lancar, tunjuk kotak secara acak. ' + TIP_TEBAL,
      kunci=kunci_babibu(),
      amati='Anak tetap benar saat kotak ditunjuk acak, tidak hanya hafal irama ba bi bu.'),
 dict(code='H16', kind='BERMAIN', title='Dengar dan Lingkari', sub='Mencocokkan bunyi dengan huruf berharakat \u00b7 usia 5-7 tahun', fn=p_dengar,
      rows=DENGAR_SPEC,
      tips='Bacakan bunyi di kotak kuning dengan jelas, dua kali bila perlu. Kotak kuning untuk orang tua; tutup dengan jari bila anak sudah bisa membaca huruf latin. Nomor 7 sampai 10 melatih huruf yang mirip.',
      kunci=kunci_dengar(),
      amati='Anak memilih dengan benar walau hurufnya mirip, misalnya Sin dan Syin.'),
 dict(code='H17', kind='MENGENAL', title='Mengenal Tanwin', sub='Fathatain, kasratain, dan dhommatain \u00b7 usia 5-7 tahun', fn=p_tanwin,
      baca=TANWIN_BACA, contoh=TANWIN_CONTOH,
      tips='Tanwin adalah harakat yang ditulis dua kali. Bunyinya sama dengan harakatnya ditambah n: an, in, un. Bandingkan bersama: ba lalu ban, bi lalu bin, bu lalu bun.',
      kunci=kunci_tanwin(),
      amati='Anak menambahkan bunyi n saat melihat harakat dobel.'),
 dict(code='H18', kind='BERMAIN', title='Jodohkan Tanwin', sub='Mencocokkan huruf bertanwin dengan bacaannya \u00b7 usia 5-7 tahun', fn=p_jtanwin,
      boxes=JT_BOXES, cari=JT_CARI,
      tips='Bacakan bacaan di kotak kiri satu per satu, lalu biarkan anak mencari hurufnya di kanan. Di bagian Cari, ingatkan: harakat satu bukan tanwin, harakat dua adalah tanwin.',
      kunci=kunci_jtanwin(),
      amati='Anak bisa membedakan ba dan ban, bi dan bin, bu dan bun.'),
 dict(code='H19', kind='MEMBACA', title='Gabung Jadi Kata', sub='Membaca suku kata lalu kata yang disambung \u00b7 usia 6-7 tahun', fn=p_gabung,
      words=GABUNG,
      tips='Huruf yang disambung bentuknya berubah sedikit, tetapi harakatnya tetap sama. Tunjuk suku kata di kanan satu per satu, lalu tunjuk huruf yang sama di dalam kata. Arti kata untuk dibacakan orang tua.',
      kunci=kunci_gabung(),
      amati='Anak menemukan suku kata yang sama di dalam kata yang disambung.'),
 dict(code='H20', kind='MEMBACA', title='Kata Bertanwin', sub='Membaca kata pendek berakhiran tanwin \u00b7 usia 6-7 tahun', fn=p_kata,
      kata=KATA, gambar=KATA_GAMBAR, lagi=LAGI,
      tips='Semua kata di lembar ini berakhir dengan dhommatain (un). Baca per suku kata dulu, misalnya sa-ma-kun, lalu sambung. ' + 'Qof dan Ro berharakat fathah dibaca qo dan ro, seperti di Iqro.',
      kunci=kunci_kata(),
      amati='Anak membaca kata dengan benar dan menyebut bunyi un di akhir kata.'),
]

def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

# ================================================================ sampul, tabel, kunci, lembar bintang
# ================================================================ sampul, tabel, kunci, lembar bintang
def build_cover(c):
    global T; T = THEMES['MENGENAL']
    band = 320
    bg = Color(0.99, 0.97, 0.90)
    c.setFillColor(bg); c.rect(0, H - band, W, band, stroke=0, fill=1)
    for k, key in enumerate(('MENGENAL', 'MENCARI', 'BERMAIN', 'MEMBACA')):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / 4, H - band - 9, W / 4, 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', THEMES['MENGENAL']['main'])
    text(c, M + 4, H - 120, 'Huruf Hijaiyah 2', 48, 'CB')
    text(c, M + 4, H - 152, 'Kasrah, dhommah, tanwin, dan kata pendek', 16, 'C', INK)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  usia 5-7 tahun  \u00b7  TK dan TPQ  \u00b7  panduan', 14, 'CB', MUTED)
    moon(c, W - M - 70, H - 82, 34, YELLOW, bg)
    star(c, W - M - 125, H - 60, 11, 4.6, fill=YELLOW, stroke=YELLOW)
    star(c, W - M - 30, H - 140, 8, 3.4, fill=YELLOW, stroke=YELLOW)
    show = [F, K, D, FT, KT, DT]
    for i, m in enumerate(show):
        cx = W - M - 44 - i * 86; cy = H - 258
        col = LETTERCOLS[i % 7]
        c.setFillColor(col); c.circle(cx, cy, 36, stroke=0, fill=1)
        sy_draw(c, BY['Ba'], m, cx, cy, 40, maxw=44, maxh=52, col=white)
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
    para(c, '1. Mulai setelah anak mengenal huruf hijaiyah dan fathah (seri 1, lembar H1-H10). Satu lembar sekali duduk, 10-15 menit.<br/>'
            '2. Huruf hijaiyah dibaca dari <b>kanan ke kiri</b>. Tunjuk dan baca mulai dari kanan.<br/>'
            '3. Tempel <b>Tabel Harakat dan Tanwin</b> di dinding atau buka saat anak ragu.<br/>'
            '4. Selesai satu lembar, warnai bintang di <b>Lembar Bintang</b>. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Lembar ini untuk belajar sambil bermain, bukan untuk tes. Cara baca mengikuti yang lazim di TPQ dan buku Iqro: '
            'huruf tebal berharakat fathah dibaca dengan bunyi o (ro, qo). Ikuti cara baca ustadz atau ustadzah di TPQ anak bila berbeda. '
            'Kata-kata di lembar H19 dan H20 adalah kata sehari-hari, bukan kutipan ayat.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_tabel(c):
    global T; T = THEMES['MENGENAL']
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'TABEL HARAKAT DAN TANWIN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 68, 'Tabel Harakat dan Tanwin', 27, 'CB')
    text(c, M, H - 86, 'Tempel di dinding. Baca dari kanan ke kiri.', 11.5, 'C', MUTED)
    rtl_arrow(c, W - M, H - 86)
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3; ch = 112
    y = H - 104
    for i, m in enumerate((F, K, D, FT, KT, DT)):
        r, q = divmod(i, 3)
        x = W - M - (q + 1) * cw - q * gap; yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, fill=white, stroke=MARKCOL[m], lw=1.5)
        text(c, x + 12, yt - 22, MARKNAME[m], 15, 'CB', MARKCOL[m])
        pos = {F: 'di atas', K: 'di bawah', D: 'di atas', FT: 'dua di atas', KT: 'dua di bawah', DT: 'dua di atas'}[m]
        text(c, x + 12, yt - 38, pos, 10.5, 'C', MUTED)
        text(c, x + 12, yt - ch + 18, 'bunyi ' + VOW[m], 13, 'CB', INK)
        sy_draw(c, BY['Ba'], m, x + cw - 48, yt - ch / 2 - 4, 54, maxh=78, colored=True)
        text(c, x + cw - 100, yt - ch / 2 - 10, baca(BY['Ba'], m), 22, 'CB', T['main'], 'c')
    y -= 2 * (ch + gap) + 4
    text(c, M, y - 10, 'Baca berirama: a, i, u', 14, 'CB')
    y -= 22
    rows = TABEL_ROWS; per = len(rows) // 2; bg = 14
    bw = (W - 2 * M - bg) / 2; nw = 62; cw = (bw - nw - 3 * 5) / 3; rh = (y - M - 34) / per - 6
    for i, L in enumerate(rows):
        b, r = divmod(i, per)
        x0 = W - M - (b + 1) * bw - b * bg; yt = y - r * (rh + 6)
        c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1)
        c.roundRect(x0 + bw - nw, yt - rh, nw, rh, 7, stroke=1, fill=1)
        text(c, x0 + bw - nw / 2, yt - rh / 2 - 5, NAME[L], 13, 'CB', INK, 'c')
        for k, m in enumerate((F, K, D)):
            x = x0 + bw - nw - 5 - (k + 1) * cw - k * 5
            card(c, x, yt - rh, cw, rh, stroke=LINE, r=7)
            sy_draw(c, L, m, x + cw / 2, yt - rh / 2 + 7, 30, maxw=cw - 14, maxh=rh - 22)
            text(c, x + cw / 2, yt - rh + 5, baca(L, m), 10, 'C', MUTED, 'c')
    footer(c, 'Tabel harakat dan tanwin')

TABEL_ROWS = [BY[n] for n in ['Alif', 'Ba', 'Ta', 'Tsa', 'Jim', 'Dal', 'Ro', 'Sin', 'Kaf', 'Mim']]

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
        body = f"<b>{s['title'] + ('' if s['title'].endswith('?') else '.')}</b> <b>Kunci:</b> {s['kunci']}<br/><b>Sudah bisa jika:</b> {s['amati']}"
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
    para(c, '<b>Hebat!</b> Kalau sepuluh bintang sudah berwarna, kamu sudah bisa membaca kasrah, dhommah, dan tanwin. Lanjutkan belajar bersama ustadz atau ustadzah di TPQ.',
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
    make(os.path.join(out, 'Huruf-Hijaiyah-2-lengkap.pdf'), pages, 'Huruf Hijaiyah 2 TK/TPQ - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-').replace('?', '')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Huruf Hijaiyah 2 - deswara.id')
    make(os.path.join(out, 'Tabel-Harakat-dan-Tanwin.pdf'), [build_tabel], 'Tabel Harakat dan Tanwin - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - Huruf Hijaiyah 2 - deswara.id')
    make(os.path.join(out, 'Lembar-Bintang.pdf'), [build_bintang], 'Lembar Bintang - Huruf Hijaiyah 2 - deswara.id')
    for s in SHEETS: print(s['code'], s['kunci'])
    print('ok')
