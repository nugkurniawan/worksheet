# -*- coding: utf-8 -*-
# Kerangka halaman worksheet deswara.id (kepala, kotak perintah, kartu, kotak jawaban, kaki, kunci).
# Gaya sama dengan seri Perkalian dan Pembagian SD.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gambar import *          # warna, font, sty, para, para_h, text, icon, pic, path, star_pts
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import Color, white

W, H = A4
M = 38
URL = 'deswara.id/worksheet'
LIGHT = Color(0.95, 0.96, 0.97)
MINUS = '\u2212'
TIMES = '\u00d7'

class Ctx:
    series = ''
    themes = {}
    T = None

K = Ctx()

def th():
    return K.T

def dotline(c, x0, x1, y, col=None):
    c.saveState(); c.setStrokeColor(col or MUTED); c.setLineWidth(0.6); c.setDash(1, 2); c.line(x0, y, x1, y); c.restoreState()

def header(c, sh, fields=(('Nama', 170), ('Kelas', 50), ('Tanggal', 70))):
    K.T = K.themes[sh['kind']]
    T = K.T
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, K.series, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    bx, by, bw, bh = W - M - 92, H - 94, 92, 54
    c.setFillColor(T['mid']); c.roundRect(bx, by, bw, bh, 9, stroke=0, fill=1)
    text(c, bx + bw / 2, by + bh - 14, sh['kind'], 9, 'CB', INK, 'c')
    text(c, bx + bw / 2, by + 10, sh['code'], 25, 'CB', INK, 'c')
    text(c, M, H - 68, sh['title'], 27, 'CB')
    text(c, M, H - 86, sh['sub'], 11.5, 'C', MUTED)
    y = H - 116
    fx = M
    for lab, ln in fields:
        text(c, fx, y, lab, 11.5); lw = pdfmetrics.stringWidth(lab, 'C', 11.5)
        dotline(c, fx + lw + 5, fx + lw + 5 + ln, y - 2)
        fx += lw + ln + 30
    lv = sh['level']
    pw = pdfmetrics.stringWidth(lv, 'CB', 10) + 18
    c.setFillColor(T['main']); c.roundRect(W - M - pw, y - 5, pw, 18, 9, stroke=0, fill=1)
    text(c, W - M - pw / 2, y, lv, 10, 'CB', white, 'c')
    return y - 16

def instr(c, y, msg, tag='Ayo!', w=None, x=None):
    T = K.T
    x = M if x is None else x
    w = w or W - 2 * M
    h = para_h(msg, w - 82, sty(12.2, 15.5, 'CB')) + 12
    c.setFillColor(T['tint']); c.roundRect(x, y - h, w, h, 7, stroke=0, fill=1)
    c.setFillColor(T['main']); c.roundRect(x, y - h, 62, h, 7, stroke=0, fill=1)
    text(c, x + 31, y - h / 2 - 5, tag, 14, 'CB', white, 'c')
    para(c, msg, x + 74, y - 6, w - 82, sty(12.2, 15.5, 'CB'))
    return y - h - 10

def tips_box(c, sh):
    msg = '<b>Untuk orang tua dan guru:</b> ' + sh['tips']
    st = sty(10.2, 13.3)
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

def card(c, x, y, w, h, fill=white, stroke=None, title=None, tcol=None):
    """kartu dengan kiri bawah (x, y)"""
    c.setFillColor(fill); c.setStrokeColor(stroke or LINE); c.setLineWidth(1)
    c.roundRect(x, y, w, h, 9, stroke=1, fill=1)
    if title:
        tw = pdfmetrics.stringWidth(title, 'CB', 11) + 16
        c.setFillColor(tcol or K.T['main']); c.roundRect(x + w - tw - 10, y + h - 10, tw, 19, 6, stroke=0, fill=1)
        text(c, x + w - 10 - tw / 2, y + h - 4, title, 11, 'CB', white, 'c')

def number_bubble(c, cx, cy, s, r=12, size=14, col=None):
    c.setStrokeColor(col or K.T['main']); c.setLineWidth(1.3); c.setFillColor(white)
    c.circle(cx, cy, r, stroke=1, fill=1)
    text(c, cx, cy - size * 0.35, s, size, 'CB', INK, 'c')

def section_label(c, x, y, s, sub=''):
    text(c, x, y, s, 13, 'CB', K.T['main'])
    if sub: text(c, x + pdfmetrics.stringWidth(s, 'CB', 13) + 8, y, sub, 10.5, 'C', MUTED)

def abox(c, x, y, w=28, h=24, val='', dashed=False, size=15):
    """kotak jawaban, kiri bawah (x, y); val diisi untuk contoh"""
    c.saveState()
    c.setStrokeColor(K.T['main']); c.setLineWidth(1.3); c.setFillColor(white)
    if dashed: c.setDash(3, 2.5)
    c.roundRect(x, y, w, h, 5, stroke=1, fill=1)
    c.restoreState()
    if val != '':
        text(c, x + w / 2, y + h / 2 - size * 0.34, str(val), size, 'CB', K.T['main'], 'c')

def circ_box(c, cx, cy, r=13):
    c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.3); c.setFillColor(white); c.setDash(3, 2.5)
    c.circle(cx, cy, r, stroke=1, fill=1); c.restoreState()

def eq(c, x, cy, toks, size=15, bw=28, bh=24, gap=5):
    """deret token: teks biasa, '[]' kotak kosong, '[12]' kotak berisi contoh, '()' lingkaran tanda. Kembali ke x akhir."""
    for t in toks:
        if t == '()':
            circ_box(c, x + bh / 2 + 1, cy, bh / 2 + 1); x += bh + 2 + gap
        elif t.startswith('(') and t.endswith(')') and len(t) > 2:
            circ_box(c, x + bh / 2 + 1, cy, bh / 2 + 1)
            text(c, x + bh / 2 + 1, cy - size * 0.34, t[1:-1], size, 'CB', K.T['main'], 'c'); x += bh + 2 + gap
        elif t.startswith('[') and t.endswith(']'):
            v = t[1:-1]
            w = max(bw, pdfmetrics.stringWidth(v, 'CB', size) + 12) if v else bw
            abox(c, x, cy - bh / 2, w, bh, v, size=size)
            x += w + gap
        else:
            text(c, x, cy - size * 0.34, t, size, 'CB', INK)
            x += pdfmetrics.stringWidth(t, 'CB', size) + gap
    return x - gap

def eq_w(toks, size=15, bw=28, bh=24, gap=5):
    x = 0
    for t in toks:
        if t.startswith('(') and t.endswith(')'):
            x += bh + 2 + gap
        elif t.startswith('[') and t.endswith(']'):
            v = t[1:-1]
            x += (max(bw, pdfmetrics.stringWidth(v, 'CB', size) + 12) if v else bw) + gap
        else:
            x += pdfmetrics.stringWidth(t, 'CB', size) + gap
    return x - gap

def plate(c, x, y, w, h, fill=None):
    c.setFillColor(fill or K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(1.4)
    c.roundRect(x, y, w, h, min(w, h) * 0.3, stroke=1, fill=1)

def group_layout(n, bw, bh, maxcols=5):
    cols = min(n, maxcols)
    rows = (n + cols - 1) // cols
    s = min(bw / cols, bh / rows) * 0.86
    pts = []
    for i in range(n):
        r, q = divmod(i, cols)
        inrow = cols if r < rows - 1 else n - cols * (rows - 1)
        ox = (bw - inrow * bw / cols) / 2
        pts.append((ox + (q + 0.5) * bw / cols, bh - (r + 0.5) * bh / rows))
    return pts, s

def pic_group(c, name, n, x, y, bw, bh, maxcols=5, smax=40, crossed=0, cols=None):
    """n gambar dalam kotak (x, y = kiri bawah); 'crossed' gambar terakhir dicoret"""
    pts, s = group_layout(n, bw, bh, maxcols)
    s = min(s, smax)
    for j, (px, py) in enumerate(pts):
        pic(c, name, x + px, y + py, s, cols[j % len(cols)] if cols else None)
        if j >= n - crossed:
            c.saveState(); c.setStrokeColor(RED); c.setLineWidth(2.6); c.setLineCap(1)
            d = s * 0.5
            c.line(x + px - d, y + py - d, x + px + d, y + py + d); c.line(x + px - d, y + py + d, x + px + d, y + py - d)
            c.restoreState()

def build_sheet(c, sh, fields=None):
    y = header(c, sh, fields) if fields else header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

def kunci_header(c, cont=False):
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Kunci dan Panduan' + (' (lanjutan)' if cont else ''), 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, dan tanda bahwa anak sudah bisa.', 11, 'C', MUTED)
    return H - 100

def build_kunci(c, sheets, key_text):
    y = kunci_header(c)
    st = sty(9.8, 12.6)
    for s in sheets:
        t = K.themes[s['kind']]
        tt = s['title'] if s['title'][-1] in '?!.' else s['title'] + '.'
        body = f"<b>{tt}</b> <b>Kunci:</b> {key_text(s['code'])}<br/><b>Sudah bisa jika:</b> {s['amati']}"
        h = para_h(body, W - 2 * M - 62, st)
        if y - h < M + 24:
            footer(c, 'Kunci dan panduan'); c.showPage(); y = kunci_header(c, True)
        c.setFillColor(t['main']); c.roundRect(M, y - 20, 44, 20, 5, stroke=0, fill=1)
        text(c, M + 22, y - 14, s['code'], 11, 'CB', white, 'c')
        para(c, body, M + 54, y + 1, W - 2 * M - 62, st)
        y -= max(h, 22) + 7
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(M + 54, y + 3, W - M, y + 3)
    footer(c, 'Kunci dan panduan')

def cover_list(c, sheets, y, kind_label=None):
    text(c, M, y, 'Isi seri', 15, 'CB'); y -= 12
    colx = [M, W / 2 + 6]
    half = (len(sheets) + 1) // 2
    for i, s in enumerate(sheets):
        t = K.themes[s['kind']]
        cx = colx[0 if i < half else 1]; yy = y - 22 - (i % half) * 40
        c.setFillColor(t['main']); c.roundRect(cx, yy - 12, 42, 28, 6, stroke=0, fill=1)
        text(c, cx + 21, yy - 4, s['code'], 13, 'CB', white, 'c')
        text(c, cx + 52, yy + 3, s['title'], 12.5, 'CB')
        lab = kind_label(s) if kind_label else s['kind'].capitalize() + '  \u00b7  ' + s['level'].lower()
        text(c, cx + 52, yy - 10, lab, 9.5, 'C', t['main'])
    return y - 22 - half * 40 + 4

def make(path_, pages, title):
    c = canvas.Canvas(path_, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in pages:
        p(c); c.showPage()
    c.save()
