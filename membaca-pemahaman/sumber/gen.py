# -*- coding: utf-8 -*-
# deswara.id/worksheet: Membaca Pemahaman kelas 1-2 SD (P1-P10).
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
SERIES = 'MEMBACA PEMAHAMAN KELAS 1-2 SD'
THEMES = {
 'CERITA':    dict(main=Color(0.88, 0.40, 0.25), tint=Color(1.0, 0.95, 0.91), mid=Color(0.98, 0.78, 0.68)),
 'INFORMASI': dict(main=Color(0.13, 0.55, 0.62), tint=Color(0.91, 0.97, 0.98), mid=Color(0.62, 0.85, 0.88)),
}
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
 dict(code='P1', kelas=1, kind='CERITA', title='Kucing Ani', sub='Teks cerita pendek \u00b7 tokoh, ciri, dan tempat \u00b7 kelas 1 SD',
      teks=['Ani punya kucing. Namanya Mimi.', 'Bulu Mimi putih dan hitam. Mimi suka makan ikan.', 'Siang hari, Mimi tidur di bawah meja.'],
      art=[('kucing', 0.5, 0.52, 0.86, None)],
      soal=[('pg', 'Siapa nama kucing Ani?', ['Ani', 'Momo', 'Mimi'], 2, True),
            ('pgpic', 'Mimi suka makan apa? Lingkari gambarnya.', ['roti', 'ikan', 'apel'], ['roti', 'ikan', 'apel'], 1),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Bulu Mimi putih dan hitam.', True), ('Mimi tidur di atas kursi.', False), ('Mimi adalah kucing Ani.', True)]),
            ('isian', 'Lengkapi kalimat ini.', [('Siang hari, Mimi tidur di bawah', '.', 'meja')]),
            ('gambar', 'Gambarlah Mimi sedang tidur di bawah meja, lalu warnai.', 'gambar bebas, ada kucing di bawah meja')],
      tips='Bacakan dulu satu kali sambil menunjuk kata. Lalu minta anak membaca sendiri. Untuk soal benar atau salah, ajak anak mencari kalimatnya di bacaan.',
      amati='Anak bisa menemukan nama tokoh dan tempat Mimi tidur dengan melihat kembali bacaan.'),
 dict(code='P2', kelas=1, kind='CERITA', title='Ke Pasar', sub='Teks cerita pendek \u00b7 kapan, dengan siapa, dan apa yang terjadi \u00b7 kelas 1 SD',
      teks=['Hari Minggu, Dodi ikut Ibu ke pasar.', 'Pasar ramai sekali.', 'Ibu membeli tomat dan telur. Dodi membawa keranjang kecil.', 'Mereka pulang berjalan kaki.'],
      art=[('keranjang', 0.5, 0.5, 0.84, None)],
      soal=[('pg', 'Kapan Dodi pergi ke pasar?', ['hari Sabtu', 'hari Minggu', 'hari Senin'], 1, True),
            ('pg', 'Dodi pergi ke pasar bersama siapa?', ['Ayah', 'Kakak', 'Ibu'], 2, True),
            ('centang', 'Apa yang dibeli Ibu? Beri centang pada dua gambar.', ['tomat', 'pisang', 'telur', 'kue'], [0, 2], True),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Pasar ramai sekali.', True), ('Dodi membawa tas besar.', False), ('Mereka pulang naik sepeda.', False)]),
            ('isian', 'Lengkapi kalimat ini.', [('Dodi membawa', 'kecil.', 'keranjang')]),
            ('gambar', 'Gambarlah satu benda lain yang bisa dibeli di pasar.', 'gambar bebas, misalnya sayur, buah, atau ikan')],
      tips='Pertanyaan kapan, siapa, dan apa melatih anak mencari informasi di bacaan. Kalau anak menjawab dari ingatan, ajak ia menunjuk kalimat yang memuat jawabannya.',
      amati='Anak bisa menjawab pertanyaan kapan, siapa, dan apa dengan tepat.'),
 dict(code='P3', kelas=1, kind='CERITA', title='Layang-layang Rudi', sub='Teks cerita pendek \u00b7 urutan kejadian dan perasaan tokoh \u00b7 kelas 1 SD',
      teks=['Sore itu angin bertiup kencang. Rudi dan Ayah pergi ke lapangan.', 'Mereka menerbangkan layang-layang. Layang-layang Rudi berwarna merah.', 'Layang-layang itu terbang tinggi sekali. Rudi tertawa senang.'],
      art=[('awan', 0.24, 0.8, 0.34, None), ('layang', 0.6, 0.5, 0.8, None)],
      soal=[('pg', 'Rudi bermain layang-layang bersama siapa?', ['Ayah', 'Ibu', 'Adik'], 0, True),
            ('pg', 'Di mana mereka bermain?', ['di sawah', 'di lapangan', 'di pantai'], 1, True),
            ('urut', 'Urutkan ceritanya. Tulis angka 1, 2, 3 di kotak.', ['Layang-layang terbang tinggi sekali.', 'Angin bertiup kencang.', 'Rudi dan Ayah pergi ke lapangan.'], [3, 1, 2]),
            ('pg', 'Bagaimana perasaan Rudi?', ['sedih', 'takut', 'senang'], 2, True),
            ('warnai', 'Warnai layang-layang di gambar sesuai warna dalam cerita.', 'layang-layang diwarnai merah'),
            ('gambar', 'Gambarlah Rudi dan Ayah bermain layang-layang di lapangan.', 'gambar bebas sesuai cerita')],
      tips='Soal urutan melatih anak memahami jalan cerita. Kalau anak bingung, bacakan cerita lagi dan tanya: mana yang terjadi lebih dulu?',
      amati='Anak bisa mengurutkan tiga kejadian dan tahu warna layang-layang dari bacaan, bukan dari tebakan.'),
 dict(code='P4', kelas=1, kind='INFORMASI', title='Kupu-kupu', sub='Teks informasi pendek \u00b7 menemukan fakta di bacaan \u00b7 kelas 1 SD',
      teks=['Kupu-kupu adalah serangga. Kupu-kupu punya empat sayap. Sayapnya berwarna-warni.', 'Kupu-kupu suka hinggap di bunga. Ia mengisap sari bunga.', 'Dulu, kupu-kupu adalah seekor ulat.'],
      art=[('bunga', 0.32, 0.32, 0.5, None), ('kupu', 0.62, 0.66, 0.56, None)],
      soal=[('pg', 'Kupu-kupu suka hinggap di mana?', ['di bunga', 'di batu', 'di air'], 0, True),
            ('pg', 'Berapa banyak sayap kupu-kupu?', ['dua', 'enam', 'empat'], 2, True),
            ('pgpic', 'Dulu, kupu-kupu adalah seekor apa? Lingkari gambarnya.', ['ikan', 'lebah', 'ulat'], ['ikan', 'lebah', 'ulat'], 2),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Kupu-kupu adalah serangga.', True), ('Sayap kupu-kupu hanya berwarna hitam.', False), ('Kupu-kupu mengisap sari bunga.', True)]),
            ('isian', 'Lengkapi kalimat ini.', [('Kupu-kupu mengisap', 'bunga.', 'sari')]),
            ('gambar', 'Gambarlah kupu-kupu dengan empat sayap, lalu warnai.', 'kupu-kupu dengan empat sayap')],
      tips='Teks ini berisi fakta, bukan cerita. Ajak anak membedakan: cerita punya tokoh dan kejadian, teks informasi menjelaskan sesuatu. Kalau ada, tunjukkan kupu-kupu atau ulat di halaman rumah.',
      amati='Anak bisa menemukan fakta di bacaan, misalnya jumlah sayap dan asal kupu-kupu.'),
 dict(code='P5', kelas=1, kind='CERITA', title='Pagi Hari Bayu', sub='Teks cerita \u00b7 urutan kegiatan dan informasi rinci \u00b7 kelas 1 SD',
      teks=['Bayu bangun pukul enam pagi. Ia merapikan tempat tidur. Setelah itu, Bayu mandi dan memakai seragam.',
            'Ibu sudah menyiapkan nasi goreng dan segelas susu. Bayu makan sampai habis. Lalu, Bayu berangkat ke sekolah naik sepeda.'],
      art=[('matahari', 0.78, 0.82, 0.3, None), ('nasi', 0.34, 0.7, 0.42, None), ('sepeda', 0.5, 0.25, 0.6, None)],
      soal=[('pg', 'Pukul berapa Bayu bangun?', ['pukul enam', 'pukul lima', 'pukul tujuh'], 0, True),
            ('urut', 'Urutkan kegiatan Bayu. Tulis angka 1 sampai 4 di kotak.', ['Bayu makan nasi goreng.', 'Bayu bangun tidur.', 'Bayu naik sepeda ke sekolah.', 'Bayu mandi.'], [3, 1, 4, 2]),
            ('centang', 'Apa yang disiapkan Ibu? Beri centang pada dua gambar.', ['nasi', 'roti', 'susu', 'pisang'], [0, 2], True),
            ('isian', 'Lengkapi kalimat ini.', [('Bayu berangkat ke sekolah naik', '.', 'sepeda')]),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Bayu merapikan tempat tidur.', True), ('Bayu tidak menghabiskan makanannya.', False)])],
      tips='Ajak anak menceritakan pagi harinya sendiri dengan urutan yang sama: bangun, mandi, makan, berangkat. Kata "setelah itu" dan "lalu" adalah petunjuk urutan.',
      amati='Anak bisa mengurutkan empat kegiatan dan memakai petunjuk waktu di bacaan.'),
 dict(code='P6', kelas=2, kind='CERITA', title='Kebun Kakek', sub='Teks cerita \u00b7 informasi rinci, alasan, dan sifat tokoh \u00b7 kelas 2 SD',
      teks=['Kakek punya kebun kecil di belakang rumah. Di kebun itu ada pohon mangga, pohon pisang, dan tanaman cabai. Setiap pagi, Rani membantu Kakek menyiram tanaman dengan ember kecil.',
            'Bulan ini pohon mangga berbuah lebat. Kakek memetik mangga yang sudah kuning. \u201cMangganya banyak sekali, Kek,\u201d kata Rani.',
            '\u201cAyo kita berikan sebagian kepada Bu Siti,\u201d jawab Kakek. Rani membawa lima buah mangga ke rumah Bu Siti. Bu Siti tersenyum dan berkata, \u201cTerima kasih, Rani.\u201d'],
      art=[('pohon', 0.5, 0.62, 0.72, None), ('ember', 0.78, 0.18, 0.3, None)],
      soal=[('pg', 'Di mana letak kebun Kakek?', ['di depan rumah', 'di belakang rumah', 'di samping sekolah'], 1, True),
            ('centang', 'Tanaman apa saja yang ada di kebun Kakek? Beri centang pada tiga gambar.', ['mangga', 'tomat', 'pisang', 'cabai', 'apel'], [0, 2, 3], True),
            ('isian', 'Lengkapi kalimat ini.', [('Rani menyiram tanaman dengan', 'kecil.', 'ember'), ('Kakek memetik mangga yang sudah berwarna', '.', 'kuning')]),
            ('pg', 'Berapa buah mangga yang dibawa Rani ke rumah Bu Siti?', ['tiga', 'empat', 'lima'], 2, True),
            ('tanya', 'Mengapa Bu Siti berkata \u201cTerima kasih\u201d kepada Rani?', 1, 'Karena Rani membawakan (memberi) mangga untuk Bu Siti.', ['mangga', 'Bu Siti']),
            ('pg', 'Sifat Kakek dalam cerita ini adalah ...', ['pemarah', 'suka berbagi', 'pemalas'], 1, False)],
      tips='Soal "mengapa" dan sifat tokoh jawabannya tidak tertulis persis di bacaan. Anak perlu menyimpulkan dari kejadian. Terima jawaban dengan kata-kata anak sendiri asal maksudnya benar.',
      amati='Anak bisa menjawab "mengapa" dengan alasan dari cerita dan menyebut sifat tokoh beserta buktinya.'),
 dict(code='P7', kelas=2, kind='INFORMASI', title='Gigi Sehat', sub='Teks informasi \u00b7 fakta, alasan, dan isi pokok bacaan \u00b7 kelas 2 SD',
      teks=['Gigi membantu kita mengunyah makanan. Gigi yang sehat membuat kita nyaman saat makan dan berbicara.',
            'Agar gigi tetap sehat, sikatlah gigi dua kali sehari, yaitu pagi setelah sarapan dan malam sebelum tidur. Gosok semua bagian gigi dengan pelan, termasuk bagian dalam.',
            'Permen dan minuman manis dapat membuat gigi berlubang. Karena itu, kurangi makanan dan minuman yang manis. Jangan lupa, periksakan gigi ke dokter gigi setiap enam bulan.'],
      art=[('gigi', 0.38, 0.62, 0.52, None), ('sikat', 0.62, 0.3, 0.56, None)],
      soal=[('pg', 'Menurut bacaan, gigi membantu kita untuk ...', ['mengunyah makanan', 'melihat benda', 'mencium bau'], 0, True),
            ('centang', 'Kapan sebaiknya kita menyikat gigi? Beri centang pada dua jawaban.', ['pagi setelah sarapan', 'siang saat bermain', 'malam sebelum tidur', 'sore sebelum mandi'], [0, 2], False),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Kita menggosok gigi dengan keras dan cepat.', False), ('Minuman manis dapat membuat gigi berlubang.', True), ('Gigi diperiksakan ke dokter gigi setiap enam bulan.', True)]),
            ('isian', 'Lengkapi kalimat ini.', [('Kita menyikat gigi', 'kali sehari.', 'dua')]),
            ('tanya', 'Mengapa kita perlu mengurangi permen dan minuman manis?', 2, 'Karena permen dan minuman manis dapat membuat gigi berlubang.', ['berlubang']),
            ('pg', 'Bacaan ini terutama tentang ...', ['cara membuat permen', 'pekerjaan dokter', 'cara merawat gigi'], 2, False)],
      tips='Soal terakhir menanyakan isi pokok bacaan. Ajak anak menjawab dengan satu kalimat: "Bacaan ini tentang ...". Lembar ini cocok dikerjakan setelah anak menyikat gigi.',
      amati='Anak bisa menemukan fakta di bacaan dan menyebut isi pokok bacaan dengan kata-katanya sendiri.'),
 dict(code='P8', kelas=2, kind='INFORMASI', title='Jadwal Piket Kelas', sub='Membaca tabel \u00b7 mencari dan membandingkan informasi \u00b7 kelas 2 SD',
      teks=['Siswa kelas 2 membuat jadwal piket. Anak yang piket datang lebih pagi untuk membersihkan kelas. Tugas piket adalah menyapu lantai, menghapus papan tulis, dan menyiram bunga.'],
      tabel=[('Senin', ['Ani', 'Beni', 'Citra']), ('Selasa', ['Dodi', 'Eka', 'Fajar']), ('Rabu', ['Gita', 'Hadi', 'Intan']),
             ('Kamis', ['Joko', 'Kiki', 'Lina']), ('Jumat', ['Maya', 'Nanda', 'Oki', 'Putri'])],
      art=[('papan', 0.5, 0.66, 0.6, None), ('sapu', 0.24, 0.24, 0.34, None), ('bunga', 0.74, 0.24, 0.34, None)],
      soal=[('pg', 'Lina piket pada hari ...', ['Selasa', 'Kamis', 'Jumat'], 1, False),
            ('tanya', 'Siapa saja yang piket pada hari Rabu?', 1, 'Gita, Hadi, dan Intan.', ['Gita', 'Hadi', 'Intan']),
            ('pg', 'Hari apa yang petugas piketnya paling banyak?', ['Senin', 'Rabu', 'Jumat'], 2, False),
            ('centang', 'Apa saja tugas piket? Beri centang pada tiga jawaban.', ['menyapu lantai', 'menghapus papan tulis', 'membeli jajan', 'menyiram bunga', 'mengerjakan PR'], [0, 1, 3], False),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Anak yang piket datang lebih siang.', False), ('Dodi dan Eka piket pada hari yang sama.', True), ('Setiap hari ada tiga anak yang piket.', False)]),
            ('isian', 'Hitung dari tabel.', [('Jumlah anak yang piket dalam satu minggu ada', 'anak.', '16')])],
      tips='Tabel dibaca dengan dua arah: cari hari di kolom kiri, lalu lihat nama di sebelah kanannya. Ajak anak membuat jadwal piket di rumah, misalnya siapa yang menyiram tanaman.',
      amati='Anak bisa mencari nama dan hari di tabel, serta membandingkan jumlah anak tiap hari.'),
 dict(code='P9', kelas=2, kind='CERITA', title='Payung Daun Talas', sub='Teks fabel \u00b7 urutan kejadian, sebab, sifat tokoh, dan pesan cerita \u00b7 kelas 2 SD',
      teks=['Siang itu, Kelinci bermain jauh dari rumahnya. Tiba-tiba, langit menjadi gelap dan hujan turun dengan deras. Kelinci berlari mencari tempat berteduh, tetapi tidak menemukannya. Tubuhnya basah dan kedinginan.',
            'Katak melihat Kelinci dari tepi kolam. Katak memetik selembar daun talas yang lebar. \u201cKelinci, pakailah daun ini sebagai payung,\u201d kata Katak.',
            'Kelinci memakai daun talas itu dan bisa pulang ke rumah. Keesokan harinya, Kelinci datang ke kolam. Ia membantu Katak membersihkan sampah di tepi kolam. \u201cTerima kasih sudah menolongku kemarin,\u201d kata Kelinci.'],
      art=[('tetes', 0.12, 0.88, 0.1, None), ('tetes', 0.88, 0.9, 0.1, None), ('tetes', 0.1, 0.55, 0.1, None), ('tetes', 0.9, 0.55, 0.1, None),
           ('talas', 0.42, 0.74, 0.62, None), ('kelinci', 0.43, 0.4, 0.5, None), ('katak', 0.78, 0.15, 0.32, None)],
      soal=[('pg', 'Siapa saja tokoh dalam cerita ini?', ['Kelinci dan Kura-kura', 'Kelinci dan Katak', 'Katak dan Ikan'], 1, True),
            ('urut', 'Urutkan kejadian dalam cerita. Tulis angka 1 sampai 4 di kotak.', ['Katak memberikan daun talas.', 'Kelinci bermain jauh dari rumah.', 'Kelinci membantu Katak membersihkan kolam.', 'Hujan turun dengan deras.'], [3, 1, 4, 2]),
            ('tanya', 'Mengapa tubuh Kelinci basah dan kedinginan?', 2, 'Karena hujan turun dengan deras dan Kelinci tidak menemukan tempat berteduh.', ['hujan', 'berteduh']),
            ('pg', 'Sifat Katak dalam cerita ini adalah ...', ['suka menolong', 'sombong', 'penakut'], 0, False),
            ('pg', 'Pesan cerita ini adalah ...', ['jangan bermain jauh', 'hujan itu menakutkan', 'saling menolong'], 2, False)],
      tips='Fabel adalah cerita dengan tokoh hewan yang berperilaku seperti manusia. Setelah selesai, tanyakan: pernahkah kamu ditolong teman? Apa yang kamu lakukan sesudahnya?',
      amati='Anak bisa mengurutkan empat kejadian, menjelaskan sebab, dan menyebut pesan cerita.'),
 dict(code='P10', kelas=2, kind='INFORMASI', title='Membuat Es Buah', sub='Teks prosedur \u00b7 bahan, alat, dan urutan langkah \u00b7 kelas 2 SD',
      teks=['Es buah enak diminum saat cuaca panas. Yuk, buat bersama orang tua!',
            '<b>Bahan:</b> semangka, melon, sirup, air matang dingin, es batu.<br/><b>Alat:</b> pisau, talenan, mangkuk, sendok.',
            '<b>Cara membuat:</b><br/>1. Cuci tangan dengan sabun.<br/>2. Minta orang dewasa memotong semangka dan melon kecil-kecil, karena pisau itu tajam.<br/>'
            '3. Masukkan potongan buah ke dalam mangkuk.<br/>4. Tuangkan sirup dan air dingin, lalu aduk.<br/>5. Tambahkan es batu. Es buah siap dinikmati.'],
      art=[('semangka', 0.5, 0.78, 0.46, None), ('esbuah', 0.5, 0.3, 0.62, None)],
      soal=[('pg', 'Bacaan ini menjelaskan cara ...', ['membuat es buah', 'menanam semangka', 'mencuci tangan'], 0, False),
            ('centang', 'Bahan apa saja yang dipakai? Beri centang pada tiga jawaban.', ['semangka', 'pisang', 'sirup', 'tepung', 'es batu'], [0, 2, 4], False),
            ('pg', 'Langkah pertama membuat es buah adalah ...', ['menuangkan sirup', 'mencuci tangan', 'memotong buah'], 1, False),
            ('tanya', 'Mengapa yang memotong buah harus orang dewasa?', 1, 'Karena pisau itu tajam.', ['tajam']),
            ('bs', 'Lingkari B jika benar, S jika salah.', [('Es buah enak diminum saat cuaca dingin.', False), ('Es batu ditambahkan pada langkah terakhir.', True)])],
      tips='Teks prosedur berisi langkah yang harus diikuti berurutan. Kalau sempat, buat es buah bersama anak sambil membaca langkahnya satu per satu. Pisau tetap dipegang orang dewasa.',
      amati='Anak bisa membedakan bahan dan alat, serta tahu langkah pertama dan terakhir.'),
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

# P8: hitungan dari tabel
_t = dict(SHEETS[7]['tabel'])
assert sum(len(v) for v in _t.values()) == 16
assert max(_t, key=lambda d: len(_t[d])) == 'Jumat' and 'Lina' in _t['Kamis'] and set(_t['Rabu']) == {'Gita', 'Hadi', 'Intan'}
assert any('Dodi' in v and 'Eka' in v for v in _t.values()) and len(_t['Jumat']) != 3
# P10: langkah pertama dan terakhir
assert '1. Cuci tangan' in SHEETS[9]['teks'][2] and '5. Tambahkan es batu' in SHEETS[9]['teks'][2]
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
    return sty(15.5, 23) if sh['kelas'] == 1 else sty(13, 17.6)

def draw_art(c, sh, x, y, w, h):
    for (nm, fx, fy, fs, col) in sh['art']:
        art(c, nm, x + fx * w, y + fy * h, fs * min(w, h), col)

def reading_card(c, sh, y):
    st = body_style(sh)
    artw = 150 if sh['kelas'] == 1 else 124
    pad = 14
    tx = M + pad; tw = W - 2 * M - 2 * pad - artw - 10
    paras = sh['teks']
    gap = 6 if sh['kelas'] == 1 else 4
    th = 26 + sum(para_h(p, tw, st) for p in paras) + gap * (len(paras) - 1)
    tab_h = 0
    if 'tabel' in sh:
        th += 21 * (len(sh['tabel']) + 1) + 24
    h = max(th, artw if sh['kelas'] == 1 else 120) + tab_h + 2 * pad - 4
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
    if 'tabel' in sh:
        draw_table(c, sh, tx, yy - 14, tw)
    return y - h - 12

def draw_table(c, sh, x, ytop, w):
    rows = sh['tabel']; rh = 21; c1 = 78
    text(c, x, ytop + 4, 'Jadwal Piket Kelas 2', 12.5, 'CB', T['main'])
    ytop -= 4
    c.setFillColor(T['main']); c.rect(x, ytop - rh, w, rh, stroke=0, fill=1)
    text(c, x + 10, ytop - rh + 7, 'Hari', 12.5, 'CB', white); text(c, x + c1 + 10, ytop - rh + 7, 'Nama petugas piket', 12.5, 'CB', white)
    for i, (d, names) in enumerate(rows):
        yy = ytop - (i + 2) * rh
        c.setFillColor(white if i % 2 == 0 else T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(0.8)
        c.rect(x, yy, w, rh, stroke=1, fill=1)
        text(c, x + 10, yy + 7, d, 12.5, 'CB')
        text(c, x + c1 + 10, yy + 7, ', '.join(names), 12.5)
    c.setStrokeColor(T['mid']); c.line(x + c1, ytop - rh * (len(rows) + 1), x + c1, ytop - rh)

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

def q_isian(c, y, q):
    fs = 14
    for (a, b, ans) in q[2]:
        wa = pdfmetrics.stringWidth(a, 'C', fs)
        text(c, QX, y - 16, a, fs)
        bl = 120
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

RENDER = {'pg': q_pg, 'pgpic': q_pgpic, 'centang': q_centang, 'bs': q_bs, 'isian': q_isian, 'urut': q_urut, 'tanya': q_tanya}

def build_sheet(c, sh):
    y = header(c, sh)
    y = reading_card(c, sh, y)
    ybot = M + 22
    text(c, M, y - 11, 'Ayo jawab!', 14, 'CB', T['main']); y -= 19
    for n, q in enumerate(sh['soal'], 1):
        if q[0] == 'pg' and pg_inline(c, n, y, q):
            y -= 30; continue
        y = qhead(c, n, y, q[1])
        if q[0] == 'gambar': y = q_gambar(c, y, q, ybot) + 4
        elif q[0] == 'warnai': y -= 4
        else: y = RENDER[q[0]](c, y, q)
        y -= 4
    if y < ybot - 2: print('OVERFLOW', sh['code'], round(y - ybot), file=sys.stderr)
    else: print('sisa', sh['code'], round(y - ybot), file=sys.stderr)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

# ================================================================ kunci
def kunci_items(sh):
    out = []
    for n, q in enumerate(sh['soal'], 1):
        k = q[0]
        if k == 'pg': a = '%s. %s' % (LETTERS[q[3]], q[2][q[3]])
        elif k == 'pgpic': a = q[3][q[4]]
        elif k == 'centang': a = ', '.join({'nasi': 'nasi goreng'}.get(q[2][i], q[2][i]) for i in q[3])
        elif k == 'bs': a = ', '.join('B' if t else 'S' for _, t in q[2])
        elif k == 'isian': a = '; '.join(x[2] for x in q[2])
        elif k == 'urut': a = ' '.join(str(v) for v in q[3]) + ' (dari atas ke bawah)'
        elif k == 'tanya': a = 'Contoh jawaban: ' + q[3]
        else: a = q[2][0].upper() + q[2][1:]
        out.append('<b>%d.</b> %s' % (n, a))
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
    c.setFillColor(Color(0.99, 0.96, 0.90)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    c.setFillColor(THEMES['CERITA']['main']); c.rect(0, H - band - 9, W / 2, 9, stroke=0, fill=1)
    c.setFillColor(THEMES['INFORMASI']['main']); c.rect(W / 2, H - band - 9, W / 2, 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', THEMES['CERITA']['main'])
    text(c, M + 4, H - 118, 'Membaca Pemahaman', 46, 'CB')
    text(c, M + 4, H - 150, 'Teks pendek bergambar dan pertanyaannya untuk kelas 1 dan 2 SD', 16, 'C', INK)
    text(c, M + 4, H - 178, '10 lembar  \u00b7  cerita, teks informasi, tabel, fabel, prosedur  \u00b7  kunci jawaban', 13, 'CB', MUTED)
    for (nm, x, y, s) in [('kucing', M + 52, H - 248, 64), ('layang', M + 140, H - 244, 62),
                          ('kupu', M + 228, H - 246, 58), ('sepeda', M + 318, H - 252, 66), ('kelinci', M + 404, H - 248, 60),
                          ('esbuah', W - M - 48, H - 252, 58)]:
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
        text(c, cx + 52, yy - 10, 'Kelas %d \u00b7 %s' % (s['kelas'], 'teks cerita' if s['kind'] == 'CERITA' else 'teks informasi'), 9.5, 'C', th['main'])
    y = y - 22 - 5 * 40 + 6
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Satu lembar sekali duduk, sekitar 15-20 menit. Lembar P1-P5 untuk kelas 1, P6-P10 untuk kelas 2.<br/>'
            '2. Anak membaca teks di kotak <b>Bacalah!</b> lebih dulu. Untuk kelas 1, boleh dibacakan dulu sekali.<br/>'
            '3. Saat menjawab, anak boleh melihat kembali bacaan. Justru itu yang dilatih: mencari jawaban di teks.<br/>'
            '4. Selesai satu lembar, warnai bintang di <b>Lembar Bintang</b>. Kunci dan tips ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Semua bacaan ditulis khusus untuk seri ini. Pertanyaannya bertingkat: mulai dari mencari informasi yang tertulis (siapa, kapan, di mana), '
            'mengurutkan kejadian, sampai menjelaskan alasan, sifat tokoh, dan pesan cerita. Materi mengikuti capaian pembelajaran Bahasa Indonesia fase A (kelas 1-2): '
            'memahami informasi dari bacaan tentang diri dan lingkungan serta cerita imajinatif. Seri ini lanjutan alami setelah Calistung TK di deswara.id/worksheet.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_bintang(c):
    c.setFillColor(Color(0.85, 0.65, 0.1)); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'LEMBAR BINTANG', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 66, 'Bacaanku', 30, 'CB')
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
    name = 'Membaca Pemahaman Kelas 1-2 SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci, build_bintang]
    make(os.path.join(out, 'Membaca-Pemahaman-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Lembar-Bintang.pdf'), [build_bintang], 'Lembar Bintang - ' + name + ' - deswara.id')
    print('ok')
