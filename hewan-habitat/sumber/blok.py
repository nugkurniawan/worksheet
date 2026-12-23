# -*- coding: utf-8 -*-
# Blok isi lembar (tabel, pilih, pilihan ganda, isian, benar-salah, kotak). Sama dengan seri Percobaan Sains.
from kerangka import *
LETTERS = 'abc'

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
    if b.get('judul'): y = blk_head(c, y, b['judul'])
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

