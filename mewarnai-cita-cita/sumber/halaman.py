# -*- coding: utf-8 -*-
# Kerangka halaman bersama seri mewarnai (deswara.id/worksheet), disalin dari mewarnai-tk/sumber/gen.py:
# kepala lembar, kotak "Ayo!", kotak catatan orang tua dan guru, kaki lembar, penempatan gambar, gunting, garis gunting.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gambar import *                 # font Carlito, para, para_h, sty, text, star_pts, W, H, M, URL, INK, MUTED, LINE
from garis import Art, INKL, OUT, MID, THIN

OUTLINE = Color(0.25, 0.26, 0.29)
CFG = {'series': 'MEWARNAI'}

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
    text(c, M, H - 22, CFG['series'], 10, 'CB', INK); text(c, W - M, H - 22, URL, 10, 'C', INK, 'r')
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(M, H - 30, W - M, H - 30)
    bx, by, bw, bh = W - M - 92, H - 94, 92, 54
    c.setStrokeColor(OUTLINE); c.setLineWidth(1.4); c.roundRect(bx, by, bw, bh, 9, stroke=1, fill=0)
    ks = 9 if len(sh['kind']) < 14 else 7.6
    text(c, bx + bw / 2, by + bh - 14, sh['kind'], ks, 'CB', INK, 'c')
    text(c, bx + bw / 2, by + 10, sh['code'], 25 if len(sh['code']) < 4 else 22, 'CB', INK, 'c')
    ts = 27
    while pdfmetrics.stringWidth(sh['title'], 'CB', ts) > W - 2 * M - 108 and ts > 16: ts -= 0.5
    text(c, M, H - 68, sh['title'], ts, 'CB')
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

def frame(c, sh):
    """kepala, Ayo!, catatan, bingkai gambar. Kembali ke (x0, y0, x1, y1) bagian dalam bingkai."""
    y = header(c, sh); y = instr(c, y, sh['instr'])
    yb = tips_box(c, sh) + 10
    c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(M, yb, W - 2 * M, y - yb, 12, stroke=1, fill=0)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])
    return M, yb, W - M, y

def place(c, x0, y0, w, h, mod, pad=0, **kw):
    """gambar modul (punya AW, AH) di tengah kotak (x0, y0, w, h); kembali ke Art"""
    s = min((w - 2 * pad) / mod.AW, (h - 2 * pad) / mod.AH)
    x = x0 + (w - mod.AW * s) / 2; y = y0 + (h - mod.AH * s) / 2
    return Art(c, x, y, s, mod.AH, **kw)

class Obj:
    """pembungkus gambar kecil: AW, AH, draw(a)"""
    def __init__(self, aw, ah, f):
        self.AW, self.AH, self.draw = aw, ah, f

def put(c, obj, x0, y0, w, h, pad=0, **kw):
    a = place(c, x0, y0, w, h, obj, pad, **kw); obj.draw(a); return a

def box(c, x, y, w, h, r=8, lw=1, col=None, dash=None):
    c.saveState(); c.setStrokeColor(col or LINE); c.setLineWidth(lw)
    if dash: c.setDash(*dash)
    c.roundRect(x, y, w, h, r, stroke=1, fill=0); c.restoreState()

def answer_box(c, x, y, s=40):
    c.saveState(); c.setStrokeColor(OUTLINE); c.setLineWidth(1.6); c.setFillColor(white)
    c.roundRect(x, y, s, s, 7, stroke=1, fill=1); c.restoreState()

def tick(c, x, y, s=15):
    c.saveState(); c.setStrokeColor(OUTLINE); c.setLineWidth(1.3); c.roundRect(x, y, s, s, 3, stroke=1, fill=0); c.restoreState()

# ---------------------------------------------------------------- gunting dan garis gunting
def scissors(c, cx, cy, s=12, rot=0):
    """ikon gunting kecil (s = panjang setengah)"""
    c.saveState(); c.translate(cx, cy); c.rotate(rot)
    c.setStrokeColor(INKL); c.setLineWidth(max(1.0, s * 0.11)); c.setFillColor(white)
    c.circle(-s * 0.72, s * 0.32, s * 0.28, stroke=1, fill=1)
    c.circle(-s * 0.72, -s * 0.32, s * 0.28, stroke=1, fill=1)
    p = c.beginPath(); p.moveTo(-s * 0.48, s * 0.2); p.lineTo(s, -s * 0.18); p.moveTo(-s * 0.48, -s * 0.2); p.lineTo(s, s * 0.18)
    c.setLineCap(1); c.drawPath(p, stroke=1, fill=0)
    c.setFillColor(INKL); c.circle(-s * 0.05, 0, s * 0.07, stroke=0, fill=1)
    c.restoreState()

def cut_style(c, lw=1.4):
    c.setStrokeColor(INKL); c.setLineWidth(lw); c.setDash(7, 4); c.setLineCap(0)

def fold_style(c, lw=1.0):
    c.setStrokeColor(MUTED); c.setLineWidth(lw); c.setDash(2, 2.5)

def glue_area(c, x, y, w, h, label='LEM'):
    """bidang lem: arsir tipis abu-abu dan tulisan"""
    c.saveState()
    p = c.beginPath(); p.rect(x, y, w, h); c.clipPath(p, stroke=0, fill=0)
    c.setStrokeColor(Color(0.72, 0.74, 0.78)); c.setLineWidth(0.7)
    k = -h
    while k < w:
        c.line(x + k, y, x + k + h, y + h); k += 6
    c.restoreState()
    c.saveState(); c.setFillColor(white); tw = pdfmetrics.stringWidth(label, 'CB', 9) + 6
    if w > tw + 4 and h > 12:
        c.rect(x + w / 2 - tw / 2, y + h / 2 - 6, tw, 12, stroke=0, fill=1)
        text(c, x + w / 2, y + h / 2 - 3, label, 9, 'CB', INK, 'c')
    c.restoreState()

# ---------------------------------------------------------------- sampul, kunci, file
def cover(c, title, tagline, meta, picks, sheets, howto, note, corner=None):
    """sampul seri: judul, deretan 5 gambar, daftar isi 10 lembar, cara memakai, catatan kurikulum"""
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', INK)
    text(c, M + 4, H - 120, title, 46 if len(title) < 18 else 38, 'CB')
    text(c, M + 4, H - 152, tagline, 16, 'C', INK)
    text(c, M + 4, H - 182, meta, 13.5, 'CB', MUTED)
    if corner: put(c, corner, W - M - 140, H - 150, 140, 112)
    bw = (W - 2 * M - 4 * 10) / 5
    for k, o in enumerate(picks):
        x = M + k * (bw + 10)
        c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(x, H - 345, bw, 130, 8, stroke=1, fill=0)
        put(c, o, x, H - 345, bw, 130, pad=10)
    y = H - 380
    text(c, M, y, 'Isi seri', 16, 'CB'); y -= 30
    colw = (W - 2 * M) / 2
    for k, sh in enumerate(sheets):
        x = M + (k // 5) * colw; yy = y - (k % 5) * 42
        c.setStrokeColor(OUTLINE); c.setLineWidth(1.3); c.roundRect(x, yy - 14, 54, 32, 7, stroke=1, fill=0)
        text(c, x + 27, yy - 3, sh['code'], 14 if len(sh['code']) < 4 else 12.5, 'CB', INK, 'c')
        t = sh['title']
        text(c, x + 66, yy + 4, t, 13.5 if len(t) < 26 else 12, 'CB')
        text(c, x + 66, yy - 11, sh['cover'], 10, 'C', MUTED)
    y -= 5 * 42 + 4
    st = sty(11, 14.5); bh = para_h(howto, W - 2 * M - 28, st) + 44
    c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=1, fill=0)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, howto, M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>' + note + '</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def kunci_head(c, title, sub):
    text(c, M, H - 22, 'KUNCI DAN PANDUAN', 10, 'CB', INK); text(c, W - M, H - 22, URL, 10, 'C', INK, 'r')
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(M, H - 30, W - M, H - 30)
    text(c, M, H - 64, title, 23, 'CB')
    text(c, M, H - 82, sub, 11, 'C', MUTED)
    return H - 100

def make(path, pages, title):
    c = canvas.Canvas(path, pagesize=A4); c.setTitle(title); c.setAuthor('deswara.id')
    for f in pages:
        f(c); c.showPage()
    c.save()

def slug(sh):
    import re
    t = re.sub(r'[^A-Za-z0-9 \-]', '', sh['title']).strip()
    return sh['code'] + '-' + re.sub(r'\s+', '-', t)

def build_all(out, name, fname, cover_f, sheet_f, sheets, kunci_f=None):
    os.makedirs(os.path.join(out, 'pdf'), exist_ok=True); os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    pages = [cover_f] + [lambda c, s=s: sheet_f(c, s) for s in sheets] + ([kunci_f] if kunci_f else [])
    make(os.path.join(out, 'pdf', fname + '-lengkap.pdf'), pages, name + ' - deswara.id')
    if kunci_f:
        make(os.path.join(out, 'pdf', 'Kunci-dan-Panduan.pdf'), [kunci_f], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    for s in sheets:
        make(os.path.join(out, 'per-lembar', slug(s) + '.pdf'), [lambda c, s=s: sheet_f(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
