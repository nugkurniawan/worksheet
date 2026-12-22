# -*- coding: utf-8 -*-
# deswara.id/worksheet: Membaca Pemahaman 2, kelas 3-4 SD (R1-R10).
# Lanjutan seri Membaca Pemahaman kelas 1-2. Fakta di teks informasi dan biografi sudah dicek ke sumber umum;
# hitungan diagram, tanggal dan hari, serta jawaban yang harus tertulis di bacaan diperiksa otomatis di bawah.
# Semua teks bacaan ditulis sendiri. Semua gambar digambar sendiri dengan bentuk dasar reportlab.
# Pakai: python3 gen.py <folder keluaran>
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gambar import *          # warna, font, icon(), pic(), path(), blob(), teardrop(), star_pts()
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics

W, H = A4
M = 38
URL = 'deswara.id/worksheet'
SERIES = 'MEMBACA PEMAHAMAN KELAS 3-4 SD'
THEMES = {
 'CERITA':    dict(main=Color(0.88, 0.40, 0.25), tint=Color(1.0, 0.95, 0.91), mid=Color(0.98, 0.78, 0.68)),
 'INFORMASI': dict(main=Color(0.13, 0.55, 0.62), tint=Color(0.91, 0.97, 0.98), mid=Color(0.62, 0.85, 0.88)),
 'KESEHARIAN': dict(main=Color(0.50, 0.36, 0.78), tint=Color(0.95, 0.93, 1.0), mid=Color(0.80, 0.73, 0.95)),
}
KIND_LABEL = {'CERITA': 'teks cerita', 'INFORMASI': 'teks informasi', 'KESEHARIAN': 'teks sehari-hari'}
T = THEMES['CERITA']

def sty(size, lead=None, font='C', color=INK, align=0):
    return ParagraphStyle('x', fontName=font, fontSize=size, leading=lead or size * 1.3, textColor=color, alignment=align)

def para(c, txt, x, y, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 3000); p.drawOn(c, x, y - h); return y - h

def para_h(txt, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 3000); return h

def text(c, x, y, s, size=12, font='C', color=INK, align='l'):
    c.setFillColor(color); c.setFont(font, size)
    {'l': c.drawString, 'c': c.drawCentredString, 'r': c.drawRightString}[align](x, y, s)

# ================================================================ gambar baru seri ini
SKIN_W = Color(0.97, 0.97, 0.98); PATCH = Color(0.22, 0.22, 0.25); EGG = Color(0.96, 0.86, 0.70)
MANGO = Color(0.99, 0.76, 0.22); LGREEN = Color(0.80, 0.93, 0.62); NASI = Color(0.88, 0.62, 0.32)
RABBIT = Color(0.93, 0.93, 0.95); FROG = Color(0.45, 0.76, 0.32); FROGL = Color(0.82, 0.93, 0.62)
GLASS = Color(0.86, 0.94, 1.0); SYRUP = Color(0.98, 0.62, 0.66); MELON = Color(0.62, 0.86, 0.45)
WMRED = Color(0.94, 0.32, 0.36)

def ell(c, x1, y1, x2, y2, fill, stroke=1):
    c.setFillColor(fill); c.ellipse(x1, y1, x2, y2, stroke=stroke, fill=1)

def rot_ell(c, x, y, rx, ry, ang, fill):
    c.saveState(); c.translate(x, y); c.rotate(ang); ell(c, -rx, -ry, rx, ry, fill); c.restoreState()

def fat_line(c, pts, width, fill, lw):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.saveState(); c.setLineCap(1); c.setLineJoin(1)
    c.setStrokeColor(INK); c.setLineWidth(width + 2 * lw); c.drawPath(p, stroke=1, fill=0)
    c.setStrokeColor(fill); c.setLineWidth(width); c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

def bez(p0, p1, p2, p3, n=30):
    out = []
    for i in range(n + 1):
        t = i / n; a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; d = 3 * (1 - t) * t * t; e = t ** 3
        out.append((a * p0[0] + b * p1[0] + d * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + d * p2[1] + e * p3[1]))
    return out

def art(c, name, cx, cy, s, col=None):
    """gambar baru; nama lain diteruskan ke pic() dan icon() dari gambar.py"""
    u = s / 2.0
    X = lambda a: cx + a * u
    Y = lambda b: cy + b * u
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(max(0.9, s / 42.0)); c.setLineJoin(1); c.setLineCap(1)
    lw = c._lineWidth
    if name == 'kucing':
        fat_line(c, bez((X(0.35), Y(-0.75)), (X(1.0), Y(-0.85)), (X(1.0), Y(-0.2)), (X(0.78), Y(0.05))), 0.16 * u, PATCH, lw)
        ell(c, X(-0.52), Y(-0.92), X(0.52), Y(0.18), SKIN_W)
        c.saveState(); p = c.beginPath(); p.ellipse(X(-0.52), Y(-0.92), 1.04 * u, 1.1 * u); c.clipPath(p, stroke=0, fill=0)
        c.setFillColor(PATCH); c.circle(X(0.32), Y(-0.3), 0.34 * u, stroke=0, fill=1); c.restoreState()
        c.ellipse(X(-0.52), Y(-0.92), X(0.52), Y(0.18), stroke=1, fill=0)
        ell(c, X(-0.34), Y(-1.0), X(-0.06), Y(-0.82), SKIN_W); ell(c, X(0.06), Y(-1.0), X(0.34), Y(-0.82), SKIN_W)
        path(c, [(X(-0.44), Y(0.55)), (X(-0.4), Y(1.0)), (X(-0.08), Y(0.8))], SKIN_W)
        path(c, [(X(-0.38), Y(0.65)), (X(-0.36), Y(0.88)), (X(-0.2), Y(0.77))], PINK, stroke=0)
        path(c, [(X(0.44), Y(0.55)), (X(0.4), Y(1.0)), (X(0.08), Y(0.8))], PATCH)
        c.setFillColor(SKIN_W); c.circle(cx, Y(0.4), 0.47 * u, stroke=1, fill=1)
        c.saveState(); p = c.beginPath(); p.circle(cx, Y(0.4), 0.47 * u); c.clipPath(p, stroke=0, fill=0)
        c.setFillColor(PATCH); c.ellipse(X(0.04), Y(0.42), X(0.7), Y(1.0), stroke=0, fill=1); c.restoreState()
        c.circle(cx, Y(0.4), 0.47 * u, stroke=1, fill=0)
        for ex in (-0.18, 0.18):
            ell(c, X(ex - 0.08), Y(0.38), X(ex + 0.08), Y(0.56), Color(0.62, 0.80, 0.32))
            c.setFillColor(INK); c.ellipse(X(ex - 0.025), Y(0.4), X(ex + 0.025), Y(0.54), stroke=0, fill=1)
        path(c, [(X(-0.06), Y(0.31)), (X(0.06), Y(0.31)), (cx, Y(0.24))], PINK)
        c.arc(X(-0.12), Y(0.12), X(0.0), Y(0.26), 200, 140); c.arc(X(0.0), Y(0.12), X(0.12), Y(0.26), 200, 140)
        c.setLineWidth(lw * 0.7)
        for k in (-0.06, 0.04, 0.14):
            c.line(X(-0.16), Y(0.24), X(-0.66), Y(0.24 + k)); c.line(X(0.16), Y(0.24), X(0.66), Y(0.24 + k))
    elif name == 'telur':
        p = c.beginPath(); p.moveTo(cx, Y(0.82))
        p.curveTo(X(0.42), Y(0.82), X(0.62), Y(0.05), X(0.58), Y(-0.3))
        p.curveTo(X(0.52), Y(-0.85), X(-0.52), Y(-0.85), X(-0.58), Y(-0.3))
        p.curveTo(X(-0.62), Y(0.05), X(-0.42), Y(0.82), cx, Y(0.82))
        p.close(); c.setFillColor(col or EGG); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(white); c.ellipse(X(-0.32), Y(0.05), X(-0.15), Y(0.42), stroke=0, fill=1)
    elif name == 'keranjang':
        c.setStrokeColor(BROWN); c.setLineWidth(0.1 * u); c.arc(X(-0.62), Y(-0.45), X(0.62), Y(1.0), 0, 180)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        art(c, 'telur', X(-0.12), Y(0.32), 0.4 * s); art(c, 'telur', X(0.18), Y(0.34), 0.38 * s)
        pic(c, 'tomat', X(-0.48), Y(0.2), 0.42 * s); pic(c, 'tomat', X(0.5), Y(0.2), 0.42 * s)
        pts = [(X(-0.88), Y(0.12)), (X(0.88), Y(0.12)), (X(0.64), Y(-0.88)), (X(-0.64), Y(-0.88))]
        path(c, pts, TAN)
        c.saveState(); p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.clipPath(p, stroke=0, fill=0)
        c.setStrokeColor(BROWN); c.setLineWidth(lw * 0.9)
        for k in range(1, 5): yy = Y(0.12 - k * 0.2); c.line(X(-1), yy, X(1), yy)
        for k in range(-5, 6): c.line(X(k * 0.18), Y(0.12), X(k * 0.14), Y(-0.88))
        c.restoreState()
        c.setFillColor(BROWN); c.roundRect(X(-0.92), Y(0.04), 1.84 * u, 0.16 * u, 0.05 * u, stroke=1, fill=1)
    elif name == 'layang':
        pts = [(cx, Y(0.95)), (X(0.62), Y(0.22)), (cx, Y(-0.7)), (X(-0.62), Y(0.22))]
        c.setStrokeColor(INK); c.setLineWidth(lw * 0.8)
        tail = bez((cx, Y(-0.7)), (X(-0.25), Y(-0.85)), (X(0.1), Y(-1.0)), (X(-0.35), Y(-1.15)))
        p = c.beginPath(); p.moveTo(*tail[0])
        for q in tail[1:]: p.lineTo(*q)
        c.drawPath(p, stroke=1, fill=0)
        for k in (10, 20, 30):
            bx, by = tail[k]
            path(c, [(bx, by), (bx - 0.12 * u, by + 0.07 * u), (bx - 0.12 * u, by - 0.07 * u)], col or white)
            path(c, [(bx, by), (bx + 0.12 * u, by + 0.07 * u), (bx + 0.12 * u, by - 0.07 * u)], col or white)
        c.setLineWidth(lw * 1.2)
        path(c, pts, col or white)
        c.setStrokeColor(BROWN); c.setLineWidth(lw * 1.4)
        c.line(cx, Y(0.95), cx, Y(-0.7)); c.line(X(-0.62), Y(0.22), X(0.62), Y(0.22))
    elif name == 'kupu':
        for sx in (-1, 1):
            rot_ell(c, X(sx * 0.42), Y(0.28), 0.44 * u, 0.32 * u, sx * 28, col or ORANGE)
            rot_ell(c, X(sx * 0.32), Y(-0.32), 0.3 * u, 0.22 * u, -sx * 30, YELLOW)
            c.setFillColor(white); c.circle(X(sx * 0.55), Y(0.38), 0.09 * u, stroke=1, fill=1)
            c.setFillColor(PURPLE); c.circle(X(sx * 0.3), Y(0.18), 0.07 * u, stroke=0, fill=1)
            c.setFillColor(RED); c.circle(X(sx * 0.36), Y(-0.36), 0.07 * u, stroke=0, fill=1)
        ell(c, X(-0.08), Y(-0.62), X(0.08), Y(0.5), BROWN)
        c.setFillColor(BROWN); c.circle(cx, Y(0.58), 0.12 * u, stroke=1, fill=1)
        c.line(X(-0.05), Y(0.68), X(-0.26), Y(0.96)); c.line(X(0.05), Y(0.68), X(0.26), Y(0.96))
        c.setFillColor(INK); c.circle(X(-0.26), Y(0.96), 0.04 * u, stroke=0, fill=1); c.circle(X(0.26), Y(0.96), 0.04 * u, stroke=0, fill=1)
    elif name == 'ulat':
        segs = [(-0.78 + 0.26 * k, -0.15 + 0.13 * math.sin(k * 1.3)) for k in range(6)]
        for (ax, ay) in segs:
            c.line(X(ax), Y(ay - 0.18), X(ax), Y(ay - 0.3))
        for k, (ax, ay) in enumerate(segs):
            c.setFillColor(col or GREEN if k % 2 == 0 else LGREEN); c.circle(X(ax), Y(ay), 0.22 * u, stroke=1, fill=1)
        hx, hy = 0.78, 0.05
        c.line(X(hx - 0.06), Y(hy + 0.22), X(hx - 0.16), Y(hy + 0.48)); c.line(X(hx + 0.08), Y(hy + 0.22), X(hx + 0.16), Y(hy + 0.48))
        c.setFillColor(col or GREEN); c.circle(X(hx), Y(hy), 0.27 * u, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(X(hx + 0.08), Y(hy + 0.06), 0.05 * u, stroke=0, fill=1)
        c.arc(X(hx - 0.02), Y(hy - 0.16), X(hx + 0.16), Y(hy - 0.02), 200, 140)
    elif name == 'nasi':
        ell(c, X(-0.95), Y(-0.62), X(0.95), Y(0.12), white)
        c.setStrokeColor(LINE); c.ellipse(X(-0.75), Y(-0.5), X(0.75), Y(0.0), stroke=1, fill=0); c.setStrokeColor(INK)
        blob(c, [(X(-0.3), Y(-0.12), 0.32 * u), (X(0.08), Y(0.02), 0.38 * u), (X(0.42), Y(-0.14), 0.28 * u)], col or NASI)
        c.setFillColor(BROWN)
        for (a, b) in [(-0.4, -0.05), (-0.1, 0.1), (0.2, -0.05), (0.45, -0.15), (-0.2, -0.25), (0.1, -0.2)]:
            c.circle(X(a), Y(b), 0.03 * u, stroke=0, fill=1)
        blob(c, [(X(0.05), Y(0.28), 0.2 * u), (X(0.25), Y(0.25), 0.16 * u), (X(-0.12), Y(0.24), 0.14 * u)], white)
        c.setFillColor(YELLOW); c.circle(X(0.08), Y(0.28), 0.1 * u, stroke=1, fill=1)
        for k in range(2):
            c.setFillColor(LGREEN); c.circle(X(-0.62 + k * 0.2), Y(-0.38), 0.11 * u, stroke=1, fill=1)
    elif name == 'sepeda':
        for wx in (-0.55, 0.55):
            c.setLineWidth(lw * 2.2); c.setFillColor(white); c.circle(X(wx), Y(-0.32), 0.4 * u, stroke=1, fill=1)
            c.setLineWidth(lw * 0.6); c.setStrokeColor(GRAY)
            for k in range(6):
                a = math.radians(k * 30); c.line(X(wx - 0.36 * math.cos(a)), Y(-0.32 - 0.36 * math.sin(a)), X(wx + 0.36 * math.cos(a)), Y(-0.32 + 0.36 * math.sin(a)))
            c.setStrokeColor(INK); c.setLineWidth(lw)
        fr = [[(-0.55, -0.32), (0.0, -0.32), (-0.18, 0.22), (-0.55, -0.32)], [(-0.18, 0.22), (0.38, 0.22), (0.55, -0.32)], [(0.0, -0.32), (0.38, 0.22)]]
        for seg in fr:
            fat_line(c, [(X(a), Y(b)) for a, b in seg], 0.09 * u, col or RED, lw * 0.8)
        fat_line(c, [(X(0.38), Y(0.22)), (X(0.44), Y(0.48))], 0.07 * u, DGRAY, lw * 0.8)
        fat_line(c, [(X(0.32), Y(0.5)), (X(0.6), Y(0.46))], 0.07 * u, DGRAY, lw * 0.8)
        c.setFillColor(DGRAY); c.ellipse(X(-0.32), Y(0.24), X(-0.04), Y(0.34), stroke=1, fill=1)
        c.setFillColor(GRAY); c.circle(X(0.0), Y(-0.32), 0.08 * u, stroke=1, fill=1)
    elif name == 'mangga':
        c.saveState(); c.translate(cx, cy); c.rotate(-25)
        p = c.beginPath(); p.moveTo(0, 0.62 * u)
        p.curveTo(0.55 * u, 0.62 * u, 0.62 * u, -0.2 * u, 0.32 * u, -0.6 * u)
        p.curveTo(0.1 * u, -0.85 * u, -0.5 * u, -0.7 * u, -0.55 * u, -0.1 * u)
        p.curveTo(-0.6 * u, 0.3 * u, -0.4 * u, 0.62 * u, 0, 0.62 * u)
        p.close(); c.setFillColor(col or MANGO); c.drawPath(p, stroke=1, fill=1)
        c.saveState(); c.clipPath(p, stroke=0, fill=0); c.setFillColor(Color(0.55, 0.78, 0.30))
        c.circle(-0.1 * u, 0.7 * u, 0.4 * u, stroke=0, fill=1); c.restoreState()
        c.drawPath(p, stroke=1, fill=0)
        c.setStrokeColor(BROWN); c.setLineWidth(lw * 1.5); c.line(0, 0.6 * u, 0.05 * u, 0.85 * u)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        rot_ell(c, 0.28 * u, 0.82 * u, 0.24 * u, 0.09 * u, 15, GREEN)
        c.restoreState()
    elif name == 'cabai':
        p = c.beginPath(); p.moveTo(X(-0.48), Y(0.42))
        p.curveTo(X(-0.55), Y(-0.3), X(0.0), Y(-0.75), X(0.7), Y(-0.85))
        p.curveTo(X(0.15), Y(-0.5), X(-0.08), Y(-0.1), X(-0.12), Y(0.45))
        p.close(); c.setFillColor(col or RED); c.drawPath(p, stroke=1, fill=1)
        c.setStrokeColor(white); c.setLineWidth(lw * 1.4)
        hl = bez((X(-0.38), Y(0.25)), (X(-0.4), Y(-0.15)), (X(-0.2), Y(-0.4)), (X(0.0), Y(-0.5)), 12)
        p2 = c.beginPath(); p2.moveTo(*hl[0])
        for q in hl[1:]: p2.lineTo(*q)
        c.drawPath(p2, stroke=1, fill=0)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        ell(c, X(-0.52), Y(0.36), X(-0.08), Y(0.56), GREEN)
        c.setStrokeColor(DGREEN); c.setLineWidth(lw * 2.2)
        p3 = c.beginPath(); p3.moveTo(X(-0.3), Y(0.55)); p3.curveTo(X(-0.3), Y(0.8), X(-0.1), Y(0.9), X(0.05), Y(0.92))
        c.drawPath(p3, stroke=1, fill=0)
    elif name == 'pohon':
        c.setFillColor(BROWN); c.rect(X(-0.11), Y(-0.98), 0.22 * u, 0.95 * u, stroke=1, fill=1)
        blob(c, [(X(-0.48), Y(0.22), 0.38 * u), (X(0.0), Y(0.5), 0.46 * u), (X(0.48), Y(0.22), 0.38 * u),
                 (X(-0.22), Y(-0.02), 0.36 * u), (X(0.25), Y(0.0), 0.36 * u)], col or GREEN)
        for (a, b) in [(-0.42, 0.0), (0.32, -0.08), (-0.05, 0.22), (0.5, 0.32), (-0.55, 0.4)]:
            art(c, 'mangga', X(a), Y(b), 0.2 * s)
    elif name == 'sikat':
        c.saveState(); c.translate(cx, cy); c.rotate(30)
        c.setFillColor(col or BLUE); c.roundRect(-0.95 * u, -0.1 * u, 1.35 * u, 0.2 * u, 0.1 * u, stroke=1, fill=1)
        c.roundRect(0.32 * u, -0.09 * u, 0.62 * u, 0.18 * u, 0.06 * u, stroke=1, fill=1)
        c.setFillColor(white); c.rect(0.38 * u, 0.09 * u, 0.52 * u, 0.24 * u, stroke=1, fill=1)
        for k in range(1, 6): c.line((0.38 + k * 0.087) * u, 0.09 * u, (0.38 + k * 0.087) * u, 0.33 * u)
        blob(c, [(0.5 * u, 0.4 * u, 0.09 * u), (0.64 * u, 0.42 * u, 0.1 * u), (0.78 * u, 0.4 * u, 0.09 * u)], Color(0.85, 0.95, 1.0))
        c.restoreState()
    elif name == 'kelinci':
        for sx in (-1, 1):
            rot_ell(c, X(sx * 0.18), Y(0.72), 0.12 * u, 0.33 * u, -sx * 8, col or RABBIT)
            c.saveState(); c.translate(X(sx * 0.18), Y(0.72)); c.rotate(-sx * 8)
            c.setFillColor(PINK); c.ellipse(-0.05 * u, -0.22 * u, 0.05 * u, 0.22 * u, stroke=0, fill=1); c.restoreState()
        ell(c, X(-0.48), Y(-0.95), X(0.48), Y(0.05), col or RABBIT)
        ell(c, X(-0.22), Y(-0.75), X(0.22), Y(-0.15), white, stroke=0)
        ell(c, X(-0.46), Y(-1.0), X(-0.12), Y(-0.84), col or RABBIT); ell(c, X(0.12), Y(-1.0), X(0.46), Y(-0.84), col or RABBIT)
        c.setFillColor(col or RABBIT); c.circle(cx, Y(0.2), 0.36 * u, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(X(-0.13), Y(0.26), 0.05 * u, stroke=0, fill=1); c.circle(X(0.13), Y(0.26), 0.05 * u, stroke=0, fill=1)
        c.setFillColor(Color(1.0, 0.8, 0.85)); c.circle(X(-0.22), Y(0.1), 0.06 * u, stroke=0, fill=1); c.circle(X(0.22), Y(0.1), 0.06 * u, stroke=0, fill=1)
        path(c, [(X(-0.05), Y(0.15)), (X(0.05), Y(0.15)), (cx, Y(0.09))], PINK)
        c.arc(X(-0.09), Y(-0.02), X(0.0), Y(0.1), 200, 140); c.arc(X(0.0), Y(-0.02), X(0.09), Y(0.1), 200, 140)
    elif name == 'katak':
        ell(c, X(-0.82), Y(-0.9), X(-0.3), Y(-0.45), col or FROG); ell(c, X(0.3), Y(-0.9), X(0.82), Y(-0.45), col or FROG)
        ell(c, X(-0.6), Y(-0.8), X(0.6), Y(0.15), col or FROG)
        ell(c, X(-0.32), Y(-0.7), X(0.32), Y(-0.1), FROGL, stroke=0)
        ell(c, X(-0.4), Y(-0.92), X(-0.12), Y(-0.78), col or FROG); ell(c, X(0.12), Y(-0.92), X(0.4), Y(-0.78), col or FROG)
        ell(c, X(-0.56), Y(-0.12), X(0.56), Y(0.5), col or FROG)
        for sx in (-1, 1):
            c.setFillColor(col or FROG); c.circle(X(sx * 0.3), Y(0.5), 0.21 * u, stroke=1, fill=1)
            c.setFillColor(white); c.circle(X(sx * 0.3), Y(0.52), 0.14 * u, stroke=0, fill=1)
            c.setFillColor(INK); c.circle(X(sx * 0.3 + 0.03), Y(0.52), 0.07 * u, stroke=0, fill=1)
        c.arc(X(-0.3), Y(-0.02), X(0.3), Y(0.3), 200, 140)
        c.setFillColor(Color(1.0, 0.75, 0.75)); c.circle(X(-0.38), Y(0.12), 0.06 * u, stroke=0, fill=1); c.circle(X(0.38), Y(0.12), 0.06 * u, stroke=0, fill=1)
    elif name == 'talas':
        c.setStrokeColor(DGREEN); c.setLineWidth(0.08 * u); c.line(cx, Y(0.05), X(0.05), Y(-0.95))
        c.setStrokeColor(INK); c.setLineWidth(lw)
        p = c.beginPath(); p.moveTo(X(-1.0), Y(0.0))
        p.curveTo(X(-0.9), Y(0.95), X(0.9), Y(0.95), X(1.0), Y(0.0))
        p.curveTo(X(0.7), Y(0.12), X(0.35), Y(-0.06), cx, Y(0.08))
        p.curveTo(X(-0.35), Y(-0.06), X(-0.7), Y(0.12), X(-1.0), Y(0.0))
        p.close(); c.setFillColor(col or GREEN); c.drawPath(p, stroke=1, fill=1)
        c.setStrokeColor(DGREEN); c.setLineWidth(lw * 1.1)
        for a in (20, 50, 90, 130, 160):
            r = math.radians(a); c.line(cx, Y(0.08), X(0.85 * math.cos(r)), Y(0.08 + 0.6 * math.sin(r)))
    elif name == 'tetes':
        teardrop(c, cx, Y(0.9), Y(-0.7), 0.5 * u, col or LBLUE)
    elif name == 'esbuah':
        ell(c, X(-0.3), Y(-0.95), X(0.3), Y(-0.75), GLASS)
        bowl = c.beginPath(); bowl.moveTo(X(-0.92), Y(0.12))
        bowl.curveTo(X(-0.88), Y(-0.9), X(0.88), Y(-0.9), X(0.92), Y(0.12)); bowl.close()
        c.setFillColor(GLASS); c.drawPath(bowl, stroke=1, fill=1)
        c.saveState(); c.clipPath(bowl, stroke=0, fill=0)
        c.setFillColor(SYRUP); c.rect(X(-1), Y(-1), 2 * u, 1.02 * u, stroke=0, fill=1)
        for (a, b, f) in [(-0.55, -0.25, WMRED), (-0.2, -0.45, MELON), (0.15, -0.3, WMRED), (0.48, -0.2, MELON), (-0.05, -0.12, white), (0.35, -0.5, WMRED)]:
            c.setFillColor(f); c.setStrokeColor(INK if f != white else LBLUE); c.rect(X(a), Y(b), 0.2 * u, 0.2 * u, stroke=1, fill=1)
        c.restoreState()
        c.setStrokeColor(INK); c.drawPath(bowl, stroke=1, fill=0)
        ell(c, X(-0.92), Y(0.02), X(0.92), Y(0.24), SYRUP)
        c.setStrokeColor(GRAY); c.setLineWidth(0.08 * u); c.line(X(0.35), Y(0.12), X(0.75), Y(0.85)); c.setLineWidth(lw)
        for (a, b, f) in [(-0.6, 0.1, WMRED), (-0.25, 0.14, MELON), (0.1, 0.08, white), (-0.05, 0.2, WMRED), (0.42, 0.12, MELON)]:
            c.setFillColor(f); c.setStrokeColor(INK if f != white else LBLUE); c.rect(X(a), Y(b), 0.2 * u, 0.2 * u, stroke=1, fill=1)
    elif name == 'semangka':
        oy = Y(0.3)
        for r, f in [(0.95, DGREEN), (0.85, LGREEN), (0.76, WMRED)]:
            c.setFillColor(f); c.wedge(cx - r * u, oy - r * u, cx + r * u, oy + r * u, 180, 180, stroke=1 if r == 0.95 else 0, fill=1)
        c.line(X(-0.95), oy, X(0.95), oy)
        c.setFillColor(INK)
        for (a, b) in [(-0.4, -0.15), (0.0, -0.3), (0.4, -0.15), (-0.2, -0.05), (0.2, -0.05), (0.0, -0.1)]:
            rot_ell(c, X(a), oy + b * u, 0.04 * u, 0.07 * u, 0, INK)
    elif name == 'papan':
        c.setFillColor(BROWN); c.rect(X(-0.95), Y(-0.6), 1.9 * u, 1.3 * u, stroke=1, fill=1)
        c.setFillColor(Color(0.20, 0.42, 0.33)); c.rect(X(-0.85), Y(-0.5), 1.7 * u, 1.1 * u, stroke=1, fill=1)
        c.setStrokeColor(white); c.setLineWidth(lw * 1.2)
        for k, ln in enumerate([1.0, 0.7, 1.2]): c.line(X(-0.7), Y(0.35 - k * 0.28), X(-0.7 + ln), Y(0.35 - k * 0.28))
        c.setStrokeColor(INK); c.setLineWidth(lw)
        c.setFillColor(white); c.rect(X(0.4), Y(-0.6), 0.3 * u, 0.1 * u, stroke=1, fill=1)
    else:
        c.restoreState(); pic(c, name, cx, cy, s, col); return
    c.restoreState()

_art_lama = art
def art(c, name, cx, cy, s, col=None):
    """gambar tambahan seri ini: amplop, kecambah dalam gelas, laut"""
    u = s / 2.0
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(max(0.9, s / 42.0)); c.setLineJoin(1); c.setLineCap(1)
    if name == 'amplop':
        w, h = 1.6 * u, 1.0 * u
        c.setFillColor(Color(1.0, 0.97, 0.88)); c.rect(cx - w / 2, cy - h / 2, w, h, stroke=1, fill=1)
        p = c.beginPath(); p.moveTo(cx - w / 2, cy + h / 2); p.lineTo(cx, cy - h * 0.05); p.lineTo(cx + w / 2, cy + h / 2)
        c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(Color(0.98, 0.55, 0.55)); c.rect(cx + w / 2 - 0.42 * u, cy + h / 2 - 0.46 * u, 0.3 * u, 0.34 * u, stroke=1, fill=1)
    elif name == 'kecambah':
        gw, gh = 0.9 * u, 0.9 * u; yb = cy - 0.95 * u
        c.setFillColor(Color(0.90, 0.95, 1.0)); p = c.beginPath()
        p.moveTo(cx - gw / 2, yb + gh); p.lineTo(cx - gw * 0.4, yb); p.lineTo(cx + gw * 0.4, yb); p.lineTo(cx + gw / 2, yb + gh); p.close()
        c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(white); c.rect(cx - gw * 0.42, yb + 0.06 * u, gw * 0.84, 0.22 * u, stroke=0, fill=1)
        c.setStrokeColor(Color(0.35, 0.65, 0.25)); c.setLineWidth(s / 30)
        for dx, hh, bend in ((-0.18, 1.25, -0.25), (0.16, 1.05, 0.25)):
            x0 = cx + dx * u; y0 = yb + 0.3 * u
            p = c.beginPath(); p.moveTo(x0, y0); p.curveTo(x0, y0 + hh * u * 0.5, x0 + bend * u, y0 + hh * u * 0.7, x0 + bend * u * 0.6, y0 + hh * u)
            c.drawPath(p, stroke=1, fill=0)
            c.setFillColor(Color(0.55, 0.82, 0.35)); c.setStrokeColor(INK); c.setLineWidth(max(0.9, s / 42.0))
            ex, ey = x0 + bend * u * 0.6, y0 + hh * u
            c.ellipse(ex - 0.2 * u, ey - 0.07 * u, ex + 0.04 * u, ey + 0.1 * u, stroke=1, fill=1)
            c.ellipse(ex - 0.02 * u, ey - 0.05 * u, ex + 0.22 * u, ey + 0.12 * u, stroke=1, fill=1)
            c.setStrokeColor(Color(0.35, 0.65, 0.25)); c.setLineWidth(s / 30)
        c.setFillColor(Color(0.55, 0.75, 0.35)); c.setStrokeColor(INK); c.setLineWidth(0.8)
        for k in range(-2, 3):
            c.circle(cx + k * 0.15 * u, yb + 0.32 * u, 0.06 * u, stroke=1, fill=1)
    elif name == 'laut':
        w = 2 * u; h = 0.42 * u
        c.setFillColor(Color(0.55, 0.78, 0.95)); c.rect(cx - w / 2, cy - h / 2, w, h, stroke=0, fill=1)
        c.setStrokeColor(Color(0.25, 0.5, 0.8)); c.setLineWidth(1.4)
        for row in (0.12, -0.08):
            p = c.beginPath(); x = cx - w / 2; p.moveTo(x, cy + row * u)
            while x < cx + w / 2 - 1:
                p.curveTo(x + 0.08 * u, cy + (row + 0.07) * u, x + 0.16 * u, cy + (row + 0.07) * u, x + 0.24 * u, cy + row * u); x += 0.24 * u
            c.drawPath(p, stroke=1, fill=0)
    else:
        c.restoreState(); _art_lama(c, name, cx, cy, s, col); return
    c.restoreState()

# ================================================================ teks bacaan dan pertanyaan
# Jenis pertanyaan:
#  ('pg', tanya, [pilihan], indeks benar, cek)        cek=True: jawaban harus tertulis di bacaan
#  ('pgpic', tanya, [nama gambar], [label], indeks)
#  ('centang', tanya, [pilihan], [indeks benar], gambar?)
#  ('bs', tanya, [(pernyataan, benar?)])
#  ('isian', tanya, [(depan, belakang, jawaban)])
#  ('urut', tanya, [kalimat acak], [nomor urut tiap kalimat])
#  ('tanya', tanya, jumlah baris, contoh jawaban, kata kunci yang harus ada di bacaan)
#  ('gambar', tanya, harapan)        kotak menggambar, mengisi sisa halaman
#  ('warnai', tanya, harapan)        mewarnai gambar di bacaan

SHEETS = [
 dict(code='R1', tugas=('Menulis', 'Pernahkah kamu memberi hadiah buatan sendiri? Ceritakan dalam beberapa kalimat: hadiah apa, untuk siapa, dan bagaimana perasaannya.', 'cerita bebas tentang pengalaman memberi hadiah'), kelas=3, kind='CERITA', title='Hadiah untuk Nenek', sub='Teks cerita \u00b7 masalah tokoh, urutan kejadian, makna kata, dan pesan \u00b7 kelas 3 SD',
      teks=['Hari Minggu nanti, Nenek berulang tahun. Sinta ingin memberi hadiah, tetapi uang di celengannya hanya sedikit. Ia duduk termenung di teras sambil memegang celengan ayamnya.',
            'Ibu menghampiri Sinta. \u201cHadiah tidak harus mahal,\u201d kata Ibu. \u201cNenek pasti senang menerima sesuatu yang kamu buat sendiri.\u201d Wajah Sinta langsung cerah. Ia mendapat ide.',
            'Sore itu, Sinta membuat kartu ucapan bergambar bunga. Ia menulis, \u201cSelamat ulang tahun, Nek. Semoga Nenek selalu sehat.\u201d Lalu, ia membantu Ibu membuat kue pisang kesukaan Nenek.',
            'Pada hari Minggu, Sinta memberikan kartu dan kue itu. Nenek memeluk Sinta erat-erat. \u201cIni hadiah terindah untuk Nenek,\u201d katanya sambil tersenyum.'],
      art=[('kado', 0.5, 0.78, 0.42, None), ('kue', 0.5, 0.45, 0.42, None), ('bunga', 0.5, 0.15, 0.32, None)],
      soal=[('pg', 'Mengapa Sinta duduk termenung di teras?', ['ia sedang sakit', 'uang di celengannya hanya sedikit', 'ia dimarahi Ibu'], 1, True),
            ('pg', 'Kata \u201ctermenung\u201d pada paragraf 1 artinya ...', ['diam sambil berpikir', 'tertidur lelap', 'menangis keras'], 0, False),
            ('urut', 'Urutkan kejadian dalam cerita. Tulis angka 1 sampai 5 di kotak.', ['Sinta membuat kartu ucapan.', 'Ibu memberi saran kepada Sinta.', 'Nenek memeluk Sinta.', 'Sinta duduk termenung di teras.', 'Sinta membantu Ibu membuat kue.'], [3, 2, 5, 1, 4]),
            ('tanya', 'Apa saja hadiah yang diberikan Sinta kepada Nenek?', 1, 'Kartu ucapan bergambar bunga dan kue pisang.', ['kartu', 'kue pisang']),
            ('pg', 'Bagaimana perasaan Nenek saat menerima hadiah dari Sinta?', ['kecewa', 'bahagia', 'marah'], 1, False),
            ('tanya', 'Apa pesan yang dapat kamu ambil dari cerita ini?', 2, 'Hadiah tidak harus mahal. Hadiah buatan sendiri yang diberikan dengan tulus juga berharga.', ['tidak harus mahal'])],
      tips='Soal makna kata (nomor 2) dijawab dengan melihat kalimat di sekitarnya. Ajak anak mengganti kata itu dengan pilihan jawaban, lalu cek apakah kalimatnya tetap masuk akal.',
      amati='Anak bisa menyebut masalah tokoh, cara tokoh menyelesaikannya, dan pesan cerita dengan kalimatnya sendiri.'),
 dict(code='R2', tugas=('Menulis', 'Tulis kembali isi bacaan dengan kata-katamu sendiri. Pakai paling sedikit tiga kalimat.', 'ringkasan bebas, memuat sarang, madu dari nektar, dan peran lebah bagi tumbuhan'), kelas=3, kind='INFORMASI', title='Lebah Madu', sub='Teks informasi \u00b7 fakta, arti kata dari konteks, dan ide pokok paragraf \u00b7 kelas 3 SD',
      teks=['Lebah madu adalah serangga kecil yang hidup berkelompok di dalam sarang. Satu sarang dapat dihuni ribuan lebah. Di dalamnya ada seekor ratu lebah, banyak lebah pekerja, dan sejumlah lebah jantan.',
            'Lebah pekerja terbang dari bunga ke bunga untuk mengisap nektar, yaitu cairan manis di dalam bunga. Nektar itu dibawa ke sarang dan diolah menjadi madu. Madu disimpan di dalam sel-sel sarang yang berbentuk segi enam.',
            'Saat lebah hinggap di bunga, serbuk sari menempel di tubuhnya. Serbuk sari itu terbawa ke bunga lain sehingga bunga dapat menghasilkan buah dan biji. Jadi, lebah tidak hanya membuat madu, tetapi juga membantu tumbuhan.',
            'Lebah dapat menyengat jika merasa terganggu. Karena itu, jangan mengganggu sarang lebah.'],
      art=[('bunga', 0.38, 0.3, 0.5, None), ('lebah', 0.62, 0.72, 0.5, None)],
      soal=[('pg', 'Lebah pekerja mengisap nektar dari ...', ['daun', 'bunga', 'batang'], 1, True),
            ('pg', 'Menurut bacaan, apa arti kata \u201cnektar\u201d?', ['cairan manis di dalam bunga', 'serbuk di tubuh lebah', 'rumah lebah'], 0, True),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Di dalam satu sarang ada banyak ratu lebah.', False), ('Sel sarang lebah berbentuk segi enam.', True), ('Lebah membantu tumbuhan menghasilkan buah.', True)]),
            ('isian', 'Lengkapi kalimat ini.', [('Lebah dapat menyengat jika merasa', '.', 'terganggu')]),
            ('tanya', 'Mengapa lebah penting bagi tumbuhan?', 2, 'Karena lebah membawa serbuk sari dari satu bunga ke bunga lain sehingga bunga dapat menghasilkan buah dan biji.', ['serbuk sari', 'buah']),
            ('pg', 'Ide pokok paragraf 2 adalah ...', ['lebah pekerja membuat madu dari nektar', 'lebah dapat menyengat', 'ratu lebah tinggal di sarang'], 0, False)],
      tips='Ide pokok adalah hal utama yang dibicarakan dalam satu paragraf, biasanya ada di kalimat pertama. Ajak anak bertanya: paragraf ini terutama membicarakan apa?',
      amati='Anak bisa menemukan arti kata yang dijelaskan di bacaan dan menyebut ide pokok satu paragraf.'),
 dict(code='R3', tugas=('Menulis', 'Bayangkan kamu adalah Lebah. Tulis kalimat permintaan maaf yang lain kepada Kupu-kupu.', 'kalimat maaf bebas yang sopan'), kelas=3, kind='CERITA', title='Ulat yang Sabar', sub='Teks fabel \u00b7 tokoh, sifat, urutan kejadian, dan pesan cerita \u00b7 kelas 3 SD',
      teks=['Di sebuah kebun, hiduplah seekor ulat hijau. Setiap hari ia merayap pelan di batang dan memakan daun. Lebah sering terbang di dekatnya. \u201cHai Ulat, jalanmu lambat sekali. Kamu juga tidak bisa membuat madu seperti aku,\u201d ejek Lebah.',
            'Ulat sedih mendengarnya, tetapi ia tidak membalas. Ia terus makan dengan rajin. Suatu hari, Ulat menggantung di bawah daun dan berubah menjadi kepompong. Ia diam di sana berhari-hari.',
            'Ketika kepompong itu terbuka, keluarlah seekor kupu-kupu bersayap indah. Kupu-kupu itu terbang dari bunga ke bunga. Lebah terkejut. \u201cMaafkan aku. Ternyata kamu juga bisa terbang dan hinggap di bunga,\u201d kata Lebah.',
            '\u201cTidak apa-apa. Setiap makhluk punya kelebihan masing-masing,\u201d jawab Kupu-kupu sambil tersenyum. Sejak hari itu, Lebah dan Kupu-kupu berteman baik.'],
      art=[('daun', 0.3, 0.18, 0.4, None), ('ulat', 0.35, 0.42, 0.42, None), ('kupu', 0.64, 0.7, 0.5, None), ('lebah', 0.72, 0.28, 0.32, None)],
      soal=[('pg', 'Siapa saja tokoh dalam cerita ini?', ['Ulat dan Lebah', 'Ulat dan Semut', 'Lebah dan Burung'], 0, True),
            ('pg', 'Mengapa Ulat merasa sedih?', ['ia lapar', 'ia diejek oleh Lebah', 'daunnya habis'], 1, False),
            ('urut', 'Urutkan kejadian dalam cerita. Tulis angka 1 sampai 4 di kotak.', ['Ulat berubah menjadi kepompong.', 'Lebah meminta maaf.', 'Lebah mengejek Ulat.', 'Kupu-kupu keluar dari kepompong.'], [2, 4, 1, 3]),
            ('pg', 'Sifat Ulat dalam cerita ini adalah ...', ['sabar', 'sombong', 'pemarah'], 0, False),
            ('pg', 'Sifat Lebah di awal cerita adalah ...', ['suka menolong', 'suka mengejek', 'pemalu'], 1, False),
            ('tanya', 'Apa pesan cerita ini?', 2, 'Jangan mengejek orang lain, karena setiap makhluk punya kelebihan masing-masing.', ['kelebihan masing-masing'])],
      tips='Dalam cerita ini, ulat berubah menjadi kupu-kupu melalui kepompong. Ini sesuai dengan kehidupan kupu-kupu yang sebenarnya, walaupun hewannya bisa berbicara seperti manusia. Tanyakan: bukti apa yang menunjukkan Ulat itu sabar?',
      amati='Anak bisa menyebut sifat tokoh beserta buktinya di cerita, misalnya Ulat tidak membalas ejekan.'),
 dict(code='R4', tugas=('Menulis', 'Buat pengumuman singkat untuk acara di kelasmu. Tulis nama acara, hari dan tanggal, waktu, dan tempat.', 'pengumuman bebas yang memuat acara, waktu, dan tempat'), kelas=3, kind='KESEHARIAN', title='Pengumuman Lomba', sub='Teks pengumuman \u00b7 mencari informasi penting: apa, kapan, di mana, siapa \u00b7 kelas 3 SD',
      teks=['<b>PENGUMUMAN</b><br/>Dalam rangka memperingati Hari Lingkungan Hidup Sedunia, sekolah akan mengadakan <b>Lomba Kebersihan Kelas</b> untuk kelas 1 sampai kelas 6.',
            '<b>Hari, tanggal:</b> Sabtu, 5 Juni 2027<br/><b>Waktu:</b> pukul 07.00 sampai 10.00<br/><b>Tempat:</b> ruang kelas masing-masing',
            '<b>Yang dinilai:</b> kebersihan lantai dan jendela, kerapian meja dan kursi, tanaman hias di kelas, serta tempat sampah yang terpisah untuk sampah organik dan anorganik.',
            'Setiap siswa diminta membawa satu alat kebersihan dari rumah, misalnya sapu, kain lap, atau ember. Pemenang akan diumumkan pada hari Senin, 7 Juni 2027, saat upacara bendera.',
            'Kepala Sekolah'],
      art=[('papan', 0.5, 0.74, 0.6, None), ('sapu', 0.28, 0.24, 0.36, None), ('ember', 0.72, 0.22, 0.32, None)],
      soal=[('pg', 'Pengumuman ini berisi tentang ...', ['lomba kebersihan kelas', 'upacara bendera', 'libur sekolah'], 0, True),
            ('pg', 'Lomba diadakan dalam rangka memperingati ...', ['Hari Pendidikan Nasional', 'Hari Lingkungan Hidup Sedunia', 'Hari Anak Nasional'], 1, True),
            ('isian', 'Lengkapi kalimat ini.', [('Lomba dimulai pukul', 'pagi.', '07.00'), ('Pemenang diumumkan saat', 'bendera.', 'upacara')]),
            ('centang', 'Apa saja yang dinilai? Beri centang pada tiga jawaban.', ['kebersihan lantai', 'hiasan dinding', 'kerapian meja', 'tanaman hias', 'jumlah buku'], [0, 2, 3], False),
            ('tanya', 'Apa yang harus dibawa setiap siswa dari rumah?', 1, 'Satu alat kebersihan, misalnya sapu, kain lap, atau ember.', ['alat kebersihan']),
            ('pg', 'Siapa yang membuat pengumuman ini?', ['wali kelas', 'ketua kelas', 'kepala sekolah'], 2, True)],
      tips='Pengumuman dibaca untuk mencari informasi penting: acara apa, kapan, di mana, dan apa yang harus disiapkan. Ajak anak menandai informasi itu dengan stabilo sebelum menjawab.',
      amati='Anak bisa menemukan hari, tanggal, waktu, dan tempat acara dengan cepat dari pengumuman.'),
 dict(code='R5', tugas=('Pengamatan', 'Coba tanam kacang hijau di rumah. Catat tinggi tanamanmu setiap hari.', 'tabel pengamatan diisi sesuai hasil anak'), kelas=3, kind='INFORMASI', title='Menanam Kacang Hijau', sub='Teks prosedur \u00b7 tujuan, bahan, urutan langkah, dan alasan \u00b7 kelas 3 SD',
      teks=['Kacang hijau mudah ditanam dan cepat tumbuh. Kamu bisa mengamati pertumbuhannya sendiri di rumah.',
            '<b>Bahan dan alat:</b> 10 butir biji kacang hijau, kapas, gelas plastik bekas, air, dan penggaris.',
            '<b>Langkah-langkah:</b><br/>1. Rendam biji kacang hijau di dalam air selama beberapa jam.<br/>2. Letakkan kapas di dasar gelas plastik, lalu basahi dengan air secukupnya.<br/>'
            '3. Taruh biji kacang hijau di atas kapas. Beri jarak antara biji.<br/>4. Letakkan gelas di dekat jendela yang terkena cahaya matahari.<br/>'
            '5. Setiap hari, teteskan sedikit air agar kapas tetap lembap, tetapi jangan sampai tergenang.<br/>6. Ukur tinggi tanaman dengan penggaris dan catat setiap hari.',
            'Dalam satu sampai dua hari, biji akan mulai berkecambah. Akar kecil muncul lebih dulu, lalu batang dan daun.'],
      art=[('matahari', 0.76, 0.84, 0.28, None), ('kecambah', 0.45, 0.38, 0.62, None)],
      soal=[('pg', 'Tujuan bacaan ini adalah ...', ['menjelaskan cara menanam kacang hijau', 'menceritakan pengalaman berkebun', 'mengajak membeli kacang hijau'], 0, False),
            ('centang', 'Bahan dan alat apa saja yang dibutuhkan? Beri centang pada tiga jawaban.', ['kapas', 'tanah liat', 'gelas plastik', 'pupuk', 'penggaris'], [0, 2, 4], False),
            ('pg', 'Apa yang dilakukan setelah meletakkan kapas di dasar gelas?', ['merendam biji', 'membasahi kapas dengan air', 'mengukur tinggi tanaman'], 1, False),
            ('tanya', 'Mengapa gelas diletakkan di dekat jendela?', 1, 'Agar tanaman terkena cahaya matahari.', ['cahaya matahari']),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Kapas dibuat lembap, tetapi tidak tergenang air.', True), ('Batang muncul lebih dulu daripada akar.', False), ('Tinggi tanaman diukur dengan penggaris.', True)]),
            ('pg', 'Kata \u201cberkecambah\u201d artinya ...', ['mulai tumbuh dari biji', 'menjadi busuk', 'mulai berbuah'], 0, False)],
      tips='Lembar ini paling seru kalau benar-benar dipraktikkan. Buat tabel kecil berisi hari ke-1 sampai ke-7 dan tinggi tanaman. Biji yang ditaruh di tempat gelap biasanya tumbuh pucat dan kurus, coba bandingkan.',
      amati='Anak bisa menyebut tujuan teks prosedur, bahan yang dibutuhkan, dan alasan di balik sebuah langkah.'),
 dict(code='R6', tugas=('Menulis', 'Ki Hajar Dewantara ingin semua anak bisa bersekolah. Tulis satu alasan mengapa sekolah penting bagimu.', 'pendapat bebas'), kelas=4, kind='INFORMASI', title='Ki Hajar Dewantara', sub='Teks biografi \u00b7 informasi rinci, alasan, serta fakta dan opini \u00b7 kelas 4 SD',
      teks=['Ki Hajar Dewantara lahir di Yogyakarta pada tanggal 2 Mei 1889. Nama aslinya Raden Mas Soewardi Soerjaningrat. Sejak muda, ia senang menulis. Melalui tulisannya di surat kabar, ia berani mengkritik penjajah Belanda yang berlaku tidak adil kepada rakyat.',
            'Pada masa itu, hanya sedikit anak Indonesia yang bisa bersekolah. Ki Hajar Dewantara ingin semua anak mendapat pendidikan. Karena itu, pada tanggal 3 Juli 1922, ia mendirikan sekolah bernama Taman Siswa di Yogyakarta.',
            'Ki Hajar Dewantara mempunyai semboyan terkenal, yaitu <i>tut wuri handayani</i>. Artinya, guru memberi dorongan dari belakang agar murid berani maju sendiri. Semboyan ini dipakai pada lambang kementerian yang mengurus pendidikan di Indonesia.',
            'Setelah Indonesia merdeka, Ki Hajar Dewantara menjadi Menteri Pengajaran yang pertama. Ia wafat pada tanggal 26 April 1959. Untuk menghormati jasanya, hari lahirnya, 2 Mei, diperingati sebagai Hari Pendidikan Nasional.'],
      art=[('buku', 0.5, 0.7, 0.5, None), ('rumah', 0.5, 0.26, 0.5, None)],
      soal=[('pg', 'Siapa nama asli Ki Hajar Dewantara?', ['Raden Mas Soewardi Soerjaningrat', 'Raden Ajeng Kartini', 'Raden Mas Said'], 0, True),
            ('isian', 'Lengkapi kalimat ini.', [('Ki Hajar Dewantara lahir di kota', '.', 'Yogyakarta'), ('Sekolah yang ia dirikan bernama', '.', 'Taman Siswa')]),
            ('pg', 'Mengapa Ki Hajar Dewantara mendirikan Taman Siswa?', ['ingin menjadi kaya', 'ingin semua anak mendapat pendidikan', 'disuruh oleh penjajah'], 1, True),
            ('pg', 'Arti semboyan tut wuri handayani adalah ...', ['guru berjalan paling depan', 'guru memberi dorongan dari belakang', 'murid belajar tanpa guru'], 1, True),
            ('fo', 'Lingkari F jika kalimat itu fakta, O jika opini (pendapat).', [('Ki Hajar Dewantara wafat pada tahun 1959.', True), ('Menurutku, Ki Hajar Dewantara adalah tokoh paling hebat.', False),
                                                                                   ('Taman Siswa didirikan di Yogyakarta.', True), ('Menulis di surat kabar pasti menyenangkan.', False)]),
            ('tanya', 'Mengapa tanggal 2 Mei diperingati sebagai Hari Pendidikan Nasional?', 2, 'Karena 2 Mei adalah hari lahir Ki Hajar Dewantara. Peringatan itu untuk menghormati jasanya di bidang pendidikan.', ['hari lahirnya', 'jasanya'])],
      tips='Fakta adalah hal yang bisa dibuktikan kebenarannya, misalnya tanggal dan tempat. Opini adalah pendapat seseorang, sering ditandai kata menurutku, paling, atau pasti. Semua tanggal di bacaan ini adalah fakta sejarah.',
      amati='Anak bisa membedakan fakta dan opini, serta menjelaskan hubungan antara Ki Hajar Dewantara dan Hari Pendidikan Nasional.'),
 dict(code='R7', tugas=('Menulis', 'Tulis berita pendek tentang kegiatan di sekolahmu. Jawab: apa, siapa, kapan, dan di mana.', 'berita bebas yang menjawab apa, siapa, kapan, di mana'), kelas=4, kind='KESEHARIAN', title='Panen di Kebun Sekolah', sub='Teks berita \u00b7 menjawab apa, siapa, kapan, di mana, mengapa, dan bagaimana \u00b7 kelas 4 SD',
      teks=['Siswa kelas 4 SD Negeri Harapan Jaya memanen sayuran di kebun sekolah pada hari Senin, 14 Juni 2027. Kegiatan ini dimulai pukul 08.00 dan didampingi oleh wali kelas, Ibu Ratna.',
            'Sayuran yang dipanen adalah terong, tomat, dan cabai. Semua sayuran itu ditanam sendiri oleh para siswa sejak tiga bulan yang lalu. Setiap hari, siswa bergantian menyiram tanaman dan mencabut rumput liar.',
            'Hasil panen dijual kepada orang tua siswa. Uangnya dipakai untuk membeli bibit baru. \u201cKami ingin anak-anak belajar bahwa makanan kita berasal dari kerja keras petani,\u201d kata Ibu Ratna.',
            'Dimas, salah satu siswa, merasa bangga. \u201cTernyata menanam sayur itu seru. Aku mau menanam cabai di rumah,\u201d ujarnya.'],
      art=[('tomat', 0.32, 0.74, 0.36, None), ('cabai', 0.7, 0.74, 0.36, None), ('keranjang', 0.5, 0.3, 0.6, None)],
      soal=[('pg', 'Apa yang dilakukan siswa kelas 4 dalam berita ini?', ['memanen sayuran', 'membeli sayuran', 'memasak sayuran'], 0, True),
            ('isian', 'Lengkapi kalimat ini.', [('Kegiatan itu terjadi pada hari', ', 14 Juni 2027.', 'Senin'), ('Wali kelas yang mendampingi bernama', '.', 'Ibu Ratna')]),
            ('centang', 'Sayuran apa saja yang dipanen? Beri centang pada tiga jawaban.', ['terong', 'wortel', 'tomat', 'cabai', 'bayam'], [0, 2, 3], False),
            ('pg', 'Uang hasil penjualan dipakai untuk ...', ['jalan-jalan', 'membeli bibit baru', 'membeli buku'], 1, True),
            ('pg', 'Di mana peristiwa dalam berita ini terjadi?', ['di pasar', 'di kebun sekolah', 'di rumah Dimas'], 1, True),
            ('tanya', 'Bagaimana cara siswa merawat tanaman di kebun sekolah?', 2, 'Setiap hari siswa bergantian menyiram tanaman dan mencabut rumput liar.', ['menyiram', 'rumput liar'])],
      tips='Berita yang baik menjawab enam pertanyaan: apa, siapa, kapan, di mana, mengapa, dan bagaimana. Setelah selesai, minta anak menceritakan ulang berita ini dalam tiga kalimat.',
      amati='Anak bisa menjawab pertanyaan apa, siapa, kapan, di mana, dan bagaimana dari teks berita.'),
 dict(code='R8', tugas=('Menulis', 'Tulis dua kalimat kesimpulan dari diagram batang di halaman depan.', 'contoh: Pisang paling banyak disukai. Semangka paling sedikit disukai.'), kelas=4, kind='INFORMASI', title='Buah Kesukaan Kelas 4', sub='Membaca diagram batang \u00b7 membandingkan dan menghitung data \u00b7 kelas 4 SD',
      teks=['Siswa kelas 4 melakukan survei tentang buah kesukaan. Setiap siswa memilih satu buah saja. Hasil survei disajikan dalam diagram batang di bawah ini. Tinggi batang menunjukkan banyak siswa yang memilih buah itu.'],
      diagram=[('apel', 6), ('pisang', 9), ('mangga', 8), ('semangka', 5)],
      art=[('apel', 0.3, 0.78, 0.34, None), ('pisang', 0.7, 0.78, 0.34, None), ('mangga', 0.3, 0.3, 0.34, None), ('semangka', 0.7, 0.3, 0.36, None)],
      soal=[('pg', 'Buah apa yang paling banyak disukai?', ['apel', 'pisang', 'mangga'], 1, False),
            ('pg', 'Buah apa yang paling sedikit disukai?', ['semangka', 'apel', 'mangga'], 0, False),
            ('isian', 'Lihat diagram, lalu isi titik-titiknya.', [('Banyak siswa yang menyukai mangga ada', 'anak.', '8'), ('Selisih penyuka pisang dan penyuka semangka ada', 'anak.', '4'),
                                                              ('Jumlah seluruh siswa kelas 4 ada', 'anak.', '28')]),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Penyuka apel lebih banyak daripada penyuka mangga.', False), ('Penyuka mangga 2 anak lebih banyak daripada penyuka apel.', True), ('Setiap siswa memilih dua buah.', False)]),
            ('tanya', 'Kelas 4 akan membeli buah untuk acara kelas. Buah apa yang sebaiknya dibeli paling banyak? Jelaskan alasanmu.', 2, 'Pisang, karena pisang paling banyak disukai, yaitu oleh 9 anak.', [])],
      tips='Ajak anak menelusuri puncak batang ke kiri sampai angka di sumbu tegak, dengan jari atau penggaris. Jumlah seluruh siswa didapat dengan menjumlahkan semua batang.',
      amati='Anak bisa membaca nilai setiap batang dengan tepat, lalu membandingkan dan menjumlahkan data.'),
 dict(code='R9', tugas=('Menulis', 'Jadilah Raka! Tulis surat balasan singkat untuk Nadia. Ceritakan tentang belajar gitar.', 'surat bebas dengan sapaan, isi, salam penutup, dan nama pengirim'), kelas=4, kind='KESEHARIAN', title='Surat untuk Raka', sub='Teks surat pribadi \u00b7 pengirim, penerima, tujuan, dan bagian surat \u00b7 kelas 4 SD',
      teks=['<para alignment="right">Bandung, 20 Desember 2026</para>',
            'Untuk Raka yang baik,<br/>Apa kabar? Semoga kamu dan keluarga di Medan sehat selalu. Aku di sini baik-baik saja.',
            'Raka, aku mau bercerita. Bulan ini aku ikut latihan menari jaipong di sanggar dekat rumah. Awalnya gerakanku kaku, tetapi pelatih mengajariku dengan sabar. Minggu lalu, aku tampil di acara pentas seni sekolah. Aku sempat gugup, tetapi akhirnya bisa menari sampai selesai.',
            'Bagaimana dengan kamu? Kata Bibi, kamu sedang belajar bermain gitar. Ceritakan pengalamanmu di surat balasan, ya. Aku tunggu.',
            'Salam sayang,<br/>Nadia'],
      art=[('amplop', 0.5, 0.7, 0.66, None), ('bunga', 0.5, 0.26, 0.34, None)],
      soal=[('pg', 'Siapa yang menulis surat ini?', ['Raka', 'Nadia', 'Bibi'], 1, True),
            ('pg', 'Surat ini ditulis di kota ...', ['Bandung', 'Medan', 'Jakarta'], 0, True),
            ('pg', 'Apa tujuan Nadia menulis surat ini?', ['meminta hadiah', 'bercerita dan menanyakan kabar Raka', 'mengundang Raka ke pesta'], 1, False),
            ('isian', 'Lengkapi kalimat ini.', [('Nadia belajar menari', 'di sanggar.', 'jaipong')]),
            ('pg', 'Kata \u201cgugup\u201d pada paragraf 3 artinya ...', ['sangat gembira', 'cemas dan tidak tenang', 'lapar sekali'], 1, False),
            ('pg', 'Kalimat \u201cSalam sayang\u201d adalah bagian ... surat.', ['salam pembuka', 'isi', 'salam penutup'], 2, False),
            ('tanya', 'Bagaimana perasaan Nadia sebelum dan sesudah tampil?', 1, 'Sebelum tampil Nadia gugup, tetapi akhirnya ia bisa menari sampai selesai (lega dan senang).', ['gugup'])],
      tips='Surat pribadi punya bagian: tempat dan tanggal, sapaan, salam pembuka, isi, salam penutup, dan nama pengirim. Ajak anak membalas surat ini sebagai Raka, misalnya bercerita tentang belajar gitar.',
      amati='Anak bisa menyebut pengirim, penerima, tujuan surat, dan menunjuk bagian-bagian surat.'),
 dict(code='R10', tugas=('Menggambar', 'Gambar daur air dengan panah. Beri label: penguapan, pengembunan, hujan.', 'gambar memuat laut, matahari, awan, hujan, dan panah melingkar'), kelas=4, kind='INFORMASI', title='Daur Air', sub='Teks eksplanasi \u00b7 urutan proses, istilah penting, dan sebab-akibat \u00b7 kelas 4 SD',
      teks=['Air hujan yang turun hari ini mungkin dulu adalah air laut. Air di bumi terus bergerak dan berputar. Perjalanan air yang terus berulang ini disebut daur air atau siklus air.',
            'Daur air dimulai dari panas matahari. Panas matahari membuat air di laut, sungai, dan danau berubah menjadi uap air. Peristiwa ini disebut penguapan. Uap air tidak dapat kita lihat. Uap air itu naik ke udara.',
            'Makin tinggi, udara makin dingin. Uap air pun berubah menjadi titik-titik air yang sangat kecil. Peristiwa ini disebut pengembunan. Kumpulan titik-titik air itulah yang kita lihat sebagai awan.',
            'Titik-titik air di awan bergabung menjadi lebih besar dan berat. Akhirnya, air jatuh ke bumi sebagai hujan. Air hujan mengalir ke sungai dan laut, atau meresap ke dalam tanah. Kemudian, daur air berulang lagi.'],
      art=[('matahari', 0.26, 0.84, 0.3, None), ('awan', 0.66, 0.8, 0.44, None), ('tetes', 0.56, 0.56, 0.1, None), ('tetes', 0.7, 0.5, 0.1, None), ('tetes', 0.82, 0.56, 0.1, None),
           ('laut', 0.5, 0.14, 0.9, None)],
      soal=[('pg', 'Apa yang dimaksud dengan daur air?', ['perjalanan air yang terus berulang', 'air yang mengalir di sungai', 'hujan yang turun deras'], 0, True),
            ('urut', 'Urutkan daur air. Tulis angka 1 sampai 4 di kotak.', ['Air jatuh ke bumi sebagai hujan.', 'Air laut menguap karena panas matahari.', 'Uap air berubah menjadi titik-titik air dan membentuk awan.', 'Uap air naik ke udara.'], [4, 1, 3, 2]),
            ('isian', 'Lengkapi kalimat ini.', [('Air berubah menjadi uap air disebut', '.', 'penguapan'), ('Uap air berubah menjadi titik-titik air disebut', '.', 'pengembunan')]),
            ('pg', 'Apa yang menyebabkan air laut menguap?', ['angin', 'panas matahari', 'ikan'], 1, True),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Uap air dapat kita lihat dengan jelas.', False), ('Awan adalah kumpulan titik-titik air yang sangat kecil.', True), ('Air hujan bisa meresap ke dalam tanah.', True)]),
            ('tanya', 'Mengapa air hujan bisa jatuh dari awan?', 1, 'Karena titik-titik air di awan bergabung menjadi lebih besar dan berat.', ['berat'])],
      tips='Peragakan pengembunan: letakkan es batu di atas tutup panci berisi air hangat. Titik air akan muncul di bawah tutup, seperti awan yang terbentuk dari uap air. Uap panas hanya dipegang orang dewasa.',
      amati='Anak bisa mengurutkan tahap daur air dan menyebut istilah penguapan dan pengembunan dengan tepat.'),
]

# ================================================================ pemeriksaan isi
def plain(s):
    import re
    return re.sub(r'<[^>]+>', ' ', s).replace('\u201c', '"').replace('\u201d', '"')

LETTERS = 'abc'
for sh in SHEETS:
    full = plain(' '.join(sh['teks'])).lower()
    if 'tabel' in sh: full += ' ' + ' '.join(d + ' ' + ' '.join(n) for d, n in sh['tabel']).lower()
    for q in sh['soal']:
        k = q[0]
        if k == 'pg':
            assert 0 <= q[3] < len(q[2]) and len(set(q[2])) == len(q[2])
            if q[4]:
                words = [w for w in q[2][q[3]].lower().split() if w not in ('di', 'dan', 'ke')]
                assert all(w in full for w in words), (sh['code'], q[2][q[3]])
        elif k == 'pgpic':
            assert q[3][q[4]].lower() in full, (sh['code'], q[3][q[4]])
        elif k == 'centang':
            if q[4]:
                for i, o in enumerate(q[2]):
                    lab = {'nasi': 'nasi goreng'}.get(o, o)
                    assert (lab in full) == (i in q[3]), (sh['code'], o)
            else:
                for i in q[3]: assert all(w in full for w in q[2][i].split()), (sh['code'], q[2][i])
        elif k == 'isian':
            for (a, b, ans) in q[2]:
                if ans.isdigit(): continue
                assert ans.lower() in full, (sh['code'], ans)
        elif k == 'urut':
            assert sorted(q[3]) == list(range(1, len(q[2]) + 1))
        elif k == 'tanya':
            for w in q[4]: assert w.lower() in full, (sh['code'], w)

# R4: hari dan tanggal pengumuman; R7: tanggal berita
import datetime as _dt
assert _dt.date(2027, 6, 5).weekday() == 5 and _dt.date(2027, 6, 7).weekday() == 0 and _dt.date(2027, 6, 14).weekday() == 0
# R8: hitungan dari diagram
_d = dict(SHEETS[7]['diagram'])
assert max(_d, key=_d.get) == 'pisang' and min(_d, key=_d.get) == 'semangka'
assert _d['mangga'] == 8 and _d['pisang'] - _d['semangka'] == 4 and sum(_d.values()) == 28 and _d['mangga'] - _d['apel'] == 2
assert len(set(_d.values())) == len(_d)
# R5, R10: urutan di bacaan
assert SHEETS[4]['teks'][3].index('Akar') < SHEETS[4]['teks'][3].index('batang')
_t10 = ' '.join(SHEETS[9]['teks'])
assert _t10.index('penguapan') < _t10.index('naik ke udara') < _t10.index('pengembunan') < _t10.index('hujan. Air')
# R6: tanggal sejarah tertulis persis
_t6 = ' '.join(SHEETS[5]['teks'])
for _s in ('2 Mei 1889', '3 Juli 1922', '26 April 1959', 'Raden Mas Soewardi Soerjaningrat', 'Menteri Pengajaran yang pertama', 'Hari Pendidikan Nasional'): assert _s in _t6
for sh in SHEETS:
    for q in sh['soal']:
        if q[0] == 'fo': assert any(q[2][k][1] for k in range(len(q[2]))) and not all(t for _, t in q[2])
# sebaran jawaban pilihan ganda
_cnt = {'a': 0, 'b': 0, 'c': 0}
for sh in SHEETS:
    for q in sh['soal']:
        if q[0] == 'pg': _cnt[LETTERS[q[3]]] += 1
print('sebaran kunci pg', _cnt, file=sys.stderr)

# ================================================================ kerangka halaman
def header(c, sh):
    global T
    T = THEMES[sh['kind']]
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, SERIES, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    bx, by, bw, bh = W - M - 92, H - 94, 92, 54
    c.setFillColor(T['mid']); c.roundRect(bx, by, bw, bh, 9, stroke=0, fill=1)
    text(c, bx + bw / 2, by + bh - 14, 'KELAS %d' % sh['kelas'], 9, 'CB', INK, 'c')
    text(c, bx + bw / 2, by + 10, sh['code'], 25, 'CB', INK, 'c')
    text(c, M, H - 68, sh['title'], 27, 'CB')
    text(c, M, H - 86, sh['sub'], 11.5, 'C', MUTED)
    y = H - 114
    c.setStrokeColor(MUTED); c.setLineWidth(0.6)
    for lab, fx, ln in [('Nama', M, 190), ('Tanggal', M + 240, 70)]:
        text(c, fx, y, lab, 11.5); lw = pdfmetrics.stringWidth(lab, 'C', 11.5)
        c.setDash(1, 2); c.line(fx + lw + 5, y - 2, fx + lw + 5 + ln, y - 2); c.setDash()
    text(c, W - M - 112, y, 'Bintangku', 11.5, 'CB')
    for k in range(3):
        c.setStrokeColor(Color(0.85, 0.65, 0.1)); c.setLineWidth(1)
        p = c.beginPath(); pts = star_pts(W - M - 48 + k * 20, y + 3.5, 8, 3.4)
        p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.drawPath(p, stroke=1, fill=0)
    return y - 10

def footer(c, note):
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, M + 12, W - M, M + 12)
    text(c, M, M, URL + '  \u00b7  boleh dicetak dan dibagikan, tidak untuk dijual', 9, 'C', MUTED)
    text(c, W - M, M, note, 9, 'C', MUTED, 'r')

def body_style(sh):
    return sty(12.8, 17) if sh['kelas'] == 3 else sty(12.2, 16)

def draw_art(c, sh, x, y, w, h):
    for (nm, fx, fy, fs, col) in sh['art']:
        art(c, nm, x + fx * w, y + fy * h, fs * min(w, h), col)

def reading_card(c, sh, y):
    st = body_style(sh)
    artw = 112
    pad = 14
    tx = M + pad; tw = W - 2 * M - 2 * pad - artw - 10
    paras = sh['teks']
    gap = 4
    th = 26 + sum(para_h(p, tw, st) for p in paras) + gap * (len(paras) - 1)
    tab_h = 0
    if 'diagram' in sh:
        th += CH_H + 12
    h = max(th, 120) + tab_h + 2 * pad - 4
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1.2)
    c.roundRect(M, y - h, W - 2 * M, h, 10, stroke=1, fill=1)
    tag = 'Bacalah!'
    tg = pdfmetrics.stringWidth(tag, 'CB', 11) + 18
    c.setFillColor(T['main']); c.roundRect(M + pad, y - 6 - 18 + 9, tg, 18, 9, stroke=0, fill=1)
    text(c, M + pad + tg / 2, y - 6 - 18 + 14.5, tag, 11, 'CB', white, 'c')
    text(c, M + pad + tg + 10, y - 21, sh['title'], 15, 'CB', T['main'])
    yy = y - pad - 22
    for i, p in enumerate(paras):
        yy = para(c, p, tx, yy, tw, st) - gap
    ah = h - tab_h - 2 * pad + 4
    c.setFillColor(white); c.setStrokeColor(T['mid']); c.setLineWidth(1)
    ax = W - M - pad - artw
    c.roundRect(ax, y - pad + 2 - ah, artw, ah - 4, 8, stroke=1, fill=1)
    draw_art(c, sh, ax + 6, y - pad + 2 - ah + 6, artw - 12, ah - 16)
    if 'diagram' in sh:
        draw_chart(c, sh, tx, yy - 4, tw)
    return y - h - 12

CH_H = 176
def draw_chart(c, sh, x, ytop, w):
    data = sh['diagram']; vmax = 10
    text(c, x + w / 2, ytop - 12, 'Buah Kesukaan Siswa Kelas 4', 12.5, 'CB', T['main'], 'c')
    ax = x + 46; ay = ytop - CH_H + 30; aw = w - 60; ah = CH_H - 58
    c.saveState(); c.translate(x + 12, ay + ah / 2); c.rotate(90)
    text(c, 0, 0, 'banyak siswa', 10, 'C', MUTED, 'c'); c.restoreState()
    for v in range(vmax + 1):
        yy = ay + v * ah / vmax
        c.setStrokeColor(LINE if v else INK); c.setLineWidth(0.6 if v else 1.2); c.line(ax, yy, ax + aw, yy)
        text(c, ax - 6, yy - 3.5, str(v), 10, 'C', INK, 'r')
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(ax, ay, ax, ay + ah + 4)
    slot = aw / len(data); bw = slot * 0.5
    cols = [Color(0.94, 0.36, 0.36), Color(0.99, 0.82, 0.30), Color(0.99, 0.66, 0.25), Color(0.45, 0.78, 0.40)]
    for i, (lab, v) in enumerate(data):
        bx = ax + slot * i + (slot - bw) / 2
        c.setFillColor(cols[i % len(cols)]); c.setStrokeColor(INK); c.setLineWidth(1)
        c.rect(bx, ay, bw, v * ah / vmax, stroke=1, fill=1)
        text(c, bx + bw / 2, ay - 14, lab, 11.5, 'CB', INK, 'c')

QX = M + 30          # awal teks soal
def qhead(c, n, y, prompt):
    c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(white)
    c.circle(M + 11, y - 8, 11, stroke=1, fill=1)
    text(c, M + 11, y - 12.5, str(n), 13, 'CB', INK, 'c')
    return para(c, prompt, QX, y, W - M - QX, sty(13, 16.5, 'CB')) - 4

def letter_bubble(c, cx, cy, ch):
    c.setStrokeColor(T['main']); c.setLineWidth(1.2); c.setFillColor(T['tint']); c.circle(cx, cy, 10, stroke=1, fill=1)
    text(c, cx, cy - 4.3, ch, 12.5, 'CB', INK, 'c')

def tick_box(c, x, y, s=16):
    c.setStrokeColor(T['main']); c.setLineWidth(1.4); c.setFillColor(white); c.roundRect(x, y, s, s, 3, stroke=1, fill=1)

def q_pg(c, y, q):
    opts = q[2]; fs = 13.5
    widths = [pdfmetrics.stringWidth(o, 'C', fs) + 40 for o in opts]
    avail = W - M - QX
    if sum(widths) + 20 * (len(opts) - 1) <= avail:
        x = QX
        span = max(avail / len(opts), max(widths) + 12)
        for i, o in enumerate(opts):
            letter_bubble(c, x + 10, y - 9, LETTERS[i]); text(c, x + 26, y - 13.5, o, fs)
            x += span
        return y - 28
    for i, o in enumerate(opts):
        letter_bubble(c, QX + 10, y - 9, LETTERS[i]); text(c, QX + 26, y - 13.5, o, fs)
        y -= 24
    return y - 4

def pg_inline(c, n, y, q):
    fs = 13.5
    pw = pdfmetrics.stringWidth(q[1], 'CB', 13)
    ow = [pdfmetrics.stringWidth(o, 'C', fs) + 34 for o in q[2]]
    if QX + pw + 18 + sum(ow) + 14 * (len(ow) - 1) > W - M: return False
    c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(white)
    c.circle(M + 11, y - 8, 11, stroke=1, fill=1)
    text(c, M + 11, y - 12.5, str(n), 13, 'CB', INK, 'c')
    text(c, QX, y - 12.5, q[1], 13, 'CB')
    x = QX + pw + 18
    span = max(ow) + 14
    if x + span * len(ow) - 14 > W - M: span = (W - M - x + 14) / len(ow)
    for i, o in enumerate(q[2]):
        letter_bubble(c, x + 10, y - 8, LETTERS[i]); text(c, x + 25, y - 12.5, o, fs)
        x += span
    return True

def q_pgpic(c, y, q, cw=82, ch=68):
    x = QX
    for nm, lab in zip(q[2], q[3]):
        c.setFillColor(white); c.setStrokeColor(T['mid']); c.setLineWidth(1.1); c.roundRect(x, y - ch, cw, ch, 9, stroke=1, fill=1)
        art(c, nm, x + cw / 2, y - ch / 2 + 7, 38)
        text(c, x + cw / 2, y - ch + 7, lab, 12, 'CB', T['main'], 'c')
        x += cw + 16
    return y - ch - 10

def q_centang(c, y, q):
    opts, pics = q[2], q[4]
    if pics:
        cw, ch = 82, 70; x = QX
        for o in opts:
            c.setFillColor(white); c.setStrokeColor(T['mid']); c.setLineWidth(1.1); c.roundRect(x, y - ch, cw, ch, 9, stroke=1, fill=1)
            art(c, o, x + cw / 2, y - 27, 36)
            lab = {'nasi': 'nasi goreng'}.get(o, o)
            tick_box(c, x + 8, y - ch + 6, 15)
            text(c, x + 28, y - ch + 10, lab, 11.5 if len(lab) < 9 else 10.5, 'CB', INK)
            x += cw + 12
        return y - ch - 10
    ncol = 3 if len(opts) > 4 and max(pdfmetrics.stringWidth(o, 'C', 13.5) for o in opts) < 130 else 2
    colw = (W - M - QX) / ncol; rows = (len(opts) + ncol - 1) // ncol
    for i, o in enumerate(opts):
        r, k = i % rows, i // rows
        xx = QX + k * colw; yy = y - r * 24
        tick_box(c, xx, yy - 16, 15); text(c, xx + 24, yy - 13, o, 13.5)
    return y - rows * 24 - 4

def q_bs(c, y, q):
    for (s, _) in q[2]:
        text(c, QX, y - 13, '\u2022  ' + s, 13.5)
        for k, ch in enumerate('BS'):
            letter_bubble(c, W - M - 52 + k * 30, y - 9, ch)
        y -= 23
    return y - 4

def q_fo(c, y, q):
    for (s, _) in q[2]:
        text(c, QX, y - 13, '\u2022  ' + s, 13.5)
        for k, ch in enumerate('FO'):
            letter_bubble(c, W - M - 52 + k * 30, y - 9, ch)
        y -= 23
    return y - 4

def q_isian(c, y, q):
    fs = 14
    for (a, b, ans) in q[2]:
        wa = pdfmetrics.stringWidth(a, 'C', fs)
        text(c, QX, y - 16, a, fs)
        bl = min(120, W - M - QX - wa - 24 - pdfmetrics.stringWidth(b, 'C', fs))
        c.setStrokeColor(MUTED); c.setLineWidth(0.8); c.setDash(1, 2.5); c.line(QX + wa + 6, y - 18, QX + wa + 6 + bl, y - 18); c.setDash()
        text(c, QX + wa + 12 + bl, y - 16, b, fs)
        y -= 27
    return y - 2

def q_urut(c, y, q):
    for s in q[2]:
        c.setStrokeColor(T['main']); c.setLineWidth(1.4); c.setFillColor(white); c.setDash(3, 2.5)
        c.roundRect(QX, y - 23, 22, 21, 5, stroke=1, fill=1); c.setDash()
        text(c, QX + 36, y - 16.5, s, 13.5)
        y -= 26
    return y - 2

def write_lines(c, y, n, x0=None):
    x0 = x0 or QX
    for k in range(n):
        y -= 25
        c.setStrokeColor(LINE); c.setLineWidth(0.9); c.line(x0, y, W - M, y)
    return y - 10

def q_tanya(c, y, q):
    return write_lines(c, y, q[2])

def q_gambar(c, y, q, ybot):
    h = y - ybot - 4
    c.setStrokeColor(T['mid']); c.setLineWidth(1.4); c.setDash(5, 4); c.setFillColor(white)
    c.roundRect(QX, ybot + 4, W - M - QX, h, 10, stroke=1, fill=1); c.setDash()
    return ybot

RENDER = {'fo': q_fo, 'pg': q_pg, 'pgpic': q_pgpic, 'centang': q_centang, 'bs': q_bs, 'isian': q_isian, 'urut': q_urut, 'tanya': q_tanya}

import io
def q_height(n, q, y0=700):
    """tinggi satu soal, diukur dengan menggambar di kanvas sementara"""
    d = canvas.Canvas(io.BytesIO(), pagesize=A4)
    y = y0
    if q[0] == 'pg' and pg_inline(d, n, y, q): return 30
    y = qhead(d, n, y, q[1])
    if q[0] == 'warnai': y -= 4
    else: y = RENDER[q[0]](d, y, q)
    return y0 - y + 4

def draw_q(c, n, y, q):
    if q[0] == 'pg' and pg_inline(c, n, y, q): return y - 30
    y = qhead(c, n, y, q[1])
    if q[0] == 'warnai': y -= 4
    else: y = RENDER[q[0]](c, y, q)
    return y - 4

def header_lanjut(c, sh):
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, SERIES, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    c.setFillColor(T['mid']); c.roundRect(W - M - 60, H - 76, 60, 34, 8, stroke=0, fill=1)
    text(c, W - M - 30, H - 66, sh['code'], 18, 'CB', INK, 'c')
    text(c, M, H - 62, sh['title'], 20, 'CB')
    text(c, M, H - 78, 'Halaman belakang \u00b7 lihat kembali bacaan di halaman depan', 11, 'C', MUTED)
    return H - 96

def kata_baru(c, y, ybot):
    h = y - ybot
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1.1)
    c.roundRect(M, ybot, W - 2 * M, h, 9, stroke=1, fill=1)
    text(c, M + 14, y - 20, 'Kata baru dari bacaan ini', 13, 'CB', T['main'])
    text(c, M + 14, y - 36, 'Tulis kata yang baru kamu kenal, lalu artinya. Boleh bertanya atau melihat kamus.', 11, 'C', MUTED)
    yy = y - 44
    while yy - 26 > ybot + 6:
        yy -= 26
        c.setStrokeColor(LINE); c.setLineWidth(0.9); c.line(M + 14, yy, M + 200, yy); c.line(M + 214, yy, W - M - 14, yy)
        text(c, M + 204, yy + 3, ':', 12, 'C', MUTED)

def tugas_box(c, sh, y, ybot):
    jud, tx, _ = sh['tugas']
    c.setFillColor(white); c.setStrokeColor(T['mid']); c.setLineWidth(1.3)
    c.roundRect(M, ybot, W - 2 * M, y - ybot, 9, stroke=1, fill=1)
    tg = pdfmetrics.stringWidth(jud, 'CB', 11) + 18
    c.setFillColor(T['main']); c.roundRect(M + 14, y - 26, tg, 18, 9, stroke=0, fill=1)
    text(c, M + 14 + tg / 2, y - 20.5, jud, 11, 'CB', white, 'c')
    yy = para(c, tx, M + 14, y - 34, W - 2 * M - 28, sty(12.5, 16)) - 6
    if jud == 'Pengamatan':
        cols = ['Hari ke-', 'Tinggi (cm)', 'Yang aku lihat']; cw = [80, 100, W - 2 * M - 28 - 180]
        rh = min(26, (yy - ybot - 14) / 8)
        x0 = M + 14
        c.setFillColor(T['main']); c.rect(x0, yy - rh, sum(cw), rh, stroke=0, fill=1)
        x = x0
        for lab, w in zip(cols, cw):
            text(c, x + 8, yy - rh + 8, lab, 11.5, 'CB', white); x += w
        for r in range(1, 8):
            yr = yy - (r + 1) * rh
            c.setFillColor(white if r % 2 else T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(0.8)
            c.rect(x0, yr, sum(cw), rh, stroke=1, fill=1)
            text(c, x0 + 8, yr + 8, str(r), 11.5, 'CB')
        x = x0
        for w in cw[:-1]:
            x += w; c.line(x, yy - rh, x, yy - 8 * rh)
    elif jud == 'Menggambar':
        pass
    else:
        while yy - 26 > ybot + 10:
            yy -= 26; c.setStrokeColor(LINE); c.setLineWidth(0.9); c.line(M + 14, yy, W - M - 14, yy)

def build_sheet(c, sh):
    y = header(c, sh)
    y = reading_card(c, sh, y)
    ybot = M + 22
    text(c, M, y - 11, 'Ayo jawab!', 14, 'CB', T['main']); y -= 19
    soal = list(enumerate(sh['soal'], 1))
    k = 0
    while k < len(soal) and y - q_height(*soal[k]) >= ybot:
        y = draw_q(c, soal[k][0], y, soal[k][1]); k += 1
    sisa1 = round(y - ybot)
    if k == len(soal):
        print('satu halaman', sh['code'], 'sisa', sisa1, file=sys.stderr)
        footer(c, sh['code'] + ' \u00b7 ' + sh['title']); return
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'] + ' \u00b7 halaman depan')
    c.showPage()
    y = header_lanjut(c, sh) - 6
    for n, q in soal[k:]:
        y = draw_q(c, n, y, q)
    room = y - 6 - ybot
    if room >= 330:
        kb = 44 + 4 * 26 + 14
        tugas_box(c, sh, y - 6, ybot + kb + 10); kata_baru(c, ybot + kb, ybot)
    elif room >= 150: tugas_box(c, sh, y - 6, ybot)
    if y < ybot - 2: print('OVERFLOW', sh['code'], round(y - ybot), file=sys.stderr)
    else: print('dua halaman', sh['code'], 'soal depan', k, 'sisa depan', sisa1, 'sisa belakang', round(y - ybot), file=sys.stderr)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'] + ' \u00b7 halaman belakang')

# ================================================================ kunci
def kunci_items(sh):
    out = []
    for n, q in enumerate(sh['soal'], 1):
        k = q[0]
        if k == 'pg': a = '%s. %s' % (LETTERS[q[3]], q[2][q[3]])
        elif k == 'pgpic': a = q[3][q[4]]
        elif k == 'centang': a = ', '.join({'nasi': 'nasi goreng'}.get(q[2][i], q[2][i]) for i in q[3])
        elif k == 'bs': a = ', '.join('B' if t else 'S' for _, t in q[2])
        elif k == 'fo': a = ', '.join('F' if t else 'O' for _, t in q[2])
        elif k == 'isian': a = '; '.join(x[2] for x in q[2])
        elif k == 'urut': a = ' '.join(str(v) for v in q[3]) + ' (dari atas ke bawah)'
        elif k == 'tanya': a = 'Contoh jawaban: ' + q[3]
        else: a = q[2][0].upper() + q[2][1:]
        out.append('<b>%d.</b> %s' % (n, a))
    if 'tugas' in sh: out.append('<b>%s:</b> %s' % (sh['tugas'][0], sh['tugas'][2]))
    return '  \u00b7  '.join(out)

def kunci_head(c, cont=False):
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN ORANG TUA', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    if cont:
        text(c, M, H - 60, 'Kunci dan Panduan (lanjutan)', 20, 'CB'); return H - 78
    text(c, M, H - 64, 'Kunci dan Panduan Orang Tua', 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, tips mendampingi, dan tanda bahwa anak sudah bisa.', 11, 'C', MUTED)
    return H - 100

def build_kunci(c):
    y = kunci_head(c); st = sty(10.4, 13.6); pages = 1
    for s in SHEETS:
        th = THEMES[s['kind']]
        body = (f"<b>{s['title']}.</b> {kunci_items(s)}<br/><b>Tips:</b> {s['tips']}<br/>"
                f"<b>Sudah bisa jika:</b> {s['amati']}")
        h = para_h(body, W - 2 * M - 62, st)
        if y - h < M + 26:
            footer(c, 'Kunci dan panduan %d' % pages); c.showPage(); pages += 1; y = kunci_head(c, True)
        c.setFillColor(th['main']); c.roundRect(M, y - 22, 46, 22, 5, stroke=0, fill=1)
        text(c, M + 23, y - 15.5, s['code'], 11.5, 'CB', white, 'c')
        para(c, body, M + 58, y + 1, W - 2 * M - 62, st)
        y -= max(h, 24) + 9
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(M + 58, y + 4, W - M, y + 4)
    footer(c, 'Kunci dan panduan %d' % pages)
    return pages

# ================================================================ sampul dan lembar bintang
def build_cover(c):
    band = 300
    c.setFillColor(Color(0.95, 0.96, 0.99)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(THEMES)
    for k, key in enumerate(keys):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', THEMES['INFORMASI']['main'])
    text(c, M + 4, H - 118, 'Membaca Pemahaman 2', 46, 'CB')
    text(c, M + 4, H - 150, 'Bacaan lebih panjang dan pertanyaannya untuk kelas 3 dan 4 SD', 16, 'C', INK)
    text(c, M + 4, H - 178, '10 lembar  \u00b7  cerita, fabel, informasi, biografi, berita, surat, diagram  \u00b7  kunci jawaban', 12.5, 'CB', MUTED)
    for (nm, x, y, s) in [('lebah', M + 52, H - 246, 60), ('kupu', M + 140, H - 246, 58), ('amplop', M + 232, H - 248, 62),
                          ('kecambah', M + 322, H - 248, 66), ('awan', M + 410, H - 240, 64), ('buku', W - M - 48, H - 248, 56)]:
        art(c, nm, x, y, s)
    y = H - band - 38
    text(c, M, y, 'Isi seri', 15, 'CB'); y -= 12
    colx = [M, W / 2 + 6]
    for i, s in enumerate(SHEETS):
        th = THEMES[s['kind']]
        cx = colx[0 if i < 5 else 1]; yy = y - 22 - (i % 5) * 40
        c.setFillColor(th['main']); c.roundRect(cx, yy - 12, 42, 28, 6, stroke=0, fill=1)
        text(c, cx + 21, yy - 4, s['code'], 13, 'CB', white, 'c')
        text(c, cx + 52, yy + 3, s['title'], 12.5, 'CB')
        text(c, cx + 52, yy - 10, 'Kelas %d \u00b7 %s' % (s['kelas'], s['sub'].split(' \u00b7 ')[0].lower()), 9.5, 'C', th['main'])
    y = y - 22 - 5 * 40 + 6
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Satu lembar sekali duduk, sekitar 20-25 menit. Lembar R1-R5 untuk kelas 3, R6-R10 untuk kelas 4.<br/>'
            '2. Anak membaca sendiri teks di kotak <b>Bacalah!</b> sampai selesai, lalu menjawab pertanyaan.<br/>'
            '3. Anak boleh membaca ulang bacaan saat menjawab. Untuk soal uraian, terima jawaban dengan kata-kata anak sendiri.<br/>'
            '4. Selesai satu lembar, warnai bintang di <b>Lembar Bintang</b>. Kunci dan tips ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Semua bacaan ditulis khusus untuk seri ini. Tokoh, sekolah, dan berita di R1, R3, R4, R7, dan R9 adalah rekaan. Fakta di R2, R5, R6, dan R10 '
            '(lebah madu, kacang hijau, Ki Hajar Dewantara, daur air) sudah dicek ke sumber umum. Pertanyaannya mengikuti capaian Bahasa Indonesia fase B (kelas 3-4): '
            'ide pokok, makna kata dari konteks, fakta dan opini, sebab-akibat, serta membaca diagram. Lanjutan dari seri Membaca Pemahaman kelas 1-2.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_bintang(c):
    c.setFillColor(Color(0.85, 0.65, 0.1)); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'LEMBAR BINTANG', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 66, 'Bacaanku 2', 30, 'CB')
    text(c, M, H - 86, 'Selesai satu lembar, warnai satu bintang.', 12, 'C', MUTED)
    text(c, M + 290, H - 66, 'Nama', 12); c.setDash(1, 2); c.setStrokeColor(MUTED); c.line(M + 322, H - 68, W - M, H - 68); c.setDash()
    gap = 12; cw = (W - 2 * M - 4 * gap) / 5; ch = 190
    y = H - 110
    for i, s in enumerate(SHEETS):
        r, q = divmod(i, 5)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        th = THEMES[s['kind']]
        c.setFillColor(white); c.setStrokeColor(th['mid']); c.setLineWidth(1.4); c.roundRect(x, yt - ch, cw, ch, 10, stroke=1, fill=1)
        c.setFillColor(th['main']); c.roundRect(x + cw / 2 - 20, yt - 30, 40, 22, 6, stroke=0, fill=1)
        text(c, x + cw / 2, yt - 23.5, s['code'], 12, 'CB', white, 'c')
        para(c, s['title'], x + 6, yt - 36, cw - 12, sty(10.5, 12.5, 'CB', INK, 1))
        c.setStrokeColor(Color(0.85, 0.65, 0.1)); c.setLineWidth(1.6); c.setFillColor(white)
        pts = star_pts(x + cw / 2, yt - 112, 38, 16)
        p = c.beginPath(); p.moveTo(*pts[0])
        for qq in pts[1:]: p.lineTo(*qq)
        p.close(); c.drawPath(p, stroke=1, fill=1)
        text(c, x + 8, yt - ch + 14, 'Tgl', 9.5, 'C', MUTED)
        c.setDash(1, 2); c.setStrokeColor(MUTED); c.setLineWidth(0.6); c.line(x + 26, yt - ch + 12, x + cw - 8, yt - ch + 12); c.setDash()
    y = y - 2 * (ch + gap) - 6
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.roundRect(M, y - 70, W - 2 * M, 70, 8, stroke=0, fill=1)
    art(c, 'buku', M + 40, y - 35, 46)
    para(c, '<b>Hebat!</b> Kalau sepuluh bintang sudah berwarna, kamu sudah membaca sepuluh bacaan. Lembar lain ada di deswara.id/worksheet.',
         M + 76, y - 18, W - 2 * M - 92, sty(13, 17))
    y -= 86
    st = sty(11, 14.5)
    c.setFillColor(THEMES['INFORMASI']['tint']); c.setStrokeColor(THEMES['INFORMASI']['mid']); c.roundRect(M, y - 58, W - 2 * M, 58, 7, stroke=1, fill=1)
    para(c, '<b>Punya bimbel atau kelas membaca?</b> Catat kehadiran dan perkembangan anak, kirim laporan ke orang tua, dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.',
         M + 12, y - 10, W - 2 * M - 24, st)
    footer(c, 'Lembar bintang')

# ================================================================ main
def make(path_, pages, title):
    c = canvas.Canvas(path_, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in pages:
        p(c); c.showPage()
    c.save()

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Membaca Pemahaman Kelas 3-4 SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci, build_bintang]
    make(os.path.join(out, 'Membaca-Pemahaman-2-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Lembar-Bintang.pdf'), [build_bintang], 'Lembar Bintang - ' + name + ' - deswara.id')
    print('ok')
