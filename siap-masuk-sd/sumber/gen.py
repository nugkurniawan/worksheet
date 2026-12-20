# -*- coding: utf-8 -*-
# Seri deswara.id/worksheet: Siap Masuk SD (10 lembar, TK B, usia 5-6 tahun). Bagian awal (gambar, huruf, kerangka) diambil dari seri Calistung TK.
# Semua gambar dibuat sendiri dengan bentuk dasar reportlab (tanpa gambar dari internet).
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

FD = '/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('C', FD + 'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CB', FD + 'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CI', FD + 'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CBI', FD + 'Carlito-BoldItalic.ttf'))
addMapping('C', 0, 0, 'C'); addMapping('C', 1, 0, 'CB'); addMapping('C', 0, 1, 'CI'); addMapping('C', 1, 1, 'CBI')

W, H = A4
M = 38
URL = 'deswara.id/worksheet'
SERIES = 'SIAP MASUK SD'
INK = Color(0.13, 0.15, 0.19)
MUTED = Color(0.40, 0.42, 0.47)
LINE = Color(0.78, 0.80, 0.83)
TRACE = Color(0.55, 0.57, 0.62)
START = Color(0.16, 0.66, 0.36)

RED = Color(0.91, 0.27, 0.24); ORANGE = Color(0.98, 0.60, 0.20); YELLOW = Color(1.0, 0.83, 0.22)
GREEN = Color(0.38, 0.72, 0.30); DGREEN = Color(0.20, 0.50, 0.20); BLUE = Color(0.30, 0.60, 0.93)
LBLUE = Color(0.72, 0.86, 0.98); PINK = Color(0.96, 0.55, 0.72); BROWN = Color(0.58, 0.37, 0.20)
TAN = Color(0.92, 0.72, 0.45); CREAM = Color(1.0, 0.95, 0.82); PURPLE = Color(0.60, 0.42, 0.85)
GRAY = Color(0.70, 0.72, 0.75)

THEMES = {
 'MEMBACA':   dict(main=Color(0.89, 0.38, 0.27), tint=Color(1.0, 0.94, 0.91), mid=Color(0.98, 0.76, 0.68)),
 'MENULIS':   dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'BERHITUNG': dict(main=Color(0.25, 0.45, 0.82), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
}
T = THEMES['MEMBACA']

def sty(size, lead=None, font='C', color=INK, align=0):
    return ParagraphStyle('x', fontName=font, fontSize=size, leading=lead or size * 1.3, textColor=color, alignment=align)

def para(c, text, x, y, w, style):
    p = Paragraph(text, style); _, h = p.wrap(w, 2000); p.drawOn(c, x, y - h); return y - h

def para_h(text, w, style):
    p = Paragraph(text, style); _, h = p.wrap(w, 2000); return h

def text(c, x, y, s, size=12, font='C', color=INK, align='l'):
    c.setFillColor(color); c.setFont(font, size)
    {'l': c.drawString, 'c': c.drawCentredString, 'r': c.drawRightString}[align](x, y, s)

# ================================================================ gambar
def poly(c, pts, fill, stroke=True):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.setFillColor(fill); c.drawPath(p, stroke=1 if stroke else 0, fill=1)

def blob(c, circles, fill):
    """gabungan lingkaran dengan satu garis tepi luar"""
    lw = c._lineWidth
    c.setLineWidth(lw * 2)
    for (x, y, r) in circles: c.setFillColor(fill); c.circle(x, y, r, stroke=1, fill=1)
    for (x, y, r) in circles: c.setFillColor(fill); c.circle(x, y, r, stroke=0, fill=1)
    c.setLineWidth(lw)

def teardrop(c, cx, top, bot, w, fill):
    h = top - bot
    p = c.beginPath(); p.moveTo(cx, top)
    p.curveTo(cx + w * 0.2, top - h * 0.3, cx + w, bot + h * 0.45, cx + w * 0.75, bot + h * 0.12)
    p.curveTo(cx + w * 0.45, bot - h * 0.08, cx - w * 0.45, bot - h * 0.08, cx - w * 0.75, bot + h * 0.12)
    p.curveTo(cx - w, bot + h * 0.45, cx - w * 0.2, top - h * 0.3, cx, top)
    p.close(); c.setFillColor(fill); c.drawPath(p, stroke=1, fill=1)

def star_pts(cx, cy, ro, ri, n=5, rot=90):
    pts = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def icon(c, name, cx, cy, s, col=None):
    u = s / 2.0
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(max(0.9, s / 42.0)); c.setLineJoin(1); c.setLineCap(1)
    lw = c._lineWidth
    if name == 'apel':
        c.setStrokeColor(BROWN); c.setLineWidth(s / 16); c.line(cx, cy + 0.4 * u, cx + 0.1 * u, cy + 0.88 * u)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        c.saveState(); c.translate(cx + 0.32 * u, cy + 0.78 * u); c.rotate(25)
        c.setFillColor(GREEN); c.ellipse(-0.26 * u, -0.11 * u, 0.26 * u, 0.11 * u, stroke=1, fill=1); c.restoreState()
        blob(c, [(cx - 0.24 * u, cy - 0.08 * u, 0.62 * u), (cx + 0.24 * u, cy - 0.08 * u, 0.62 * u)], col or RED)
        c.setFillColor(white); c.ellipse(cx - 0.55 * u, cy + 0.05 * u, cx - 0.35 * u, cy + 0.35 * u, stroke=0, fill=1)
    elif name == 'ikan':
        poly(c, [(cx + 0.3 * u, cy), (cx + 0.92 * u, cy + 0.48 * u), (cx + 0.92 * u, cy - 0.48 * u)], col or ORANGE)
        c.setFillColor(col or ORANGE); c.ellipse(cx - 0.85 * u, cy - 0.48 * u, cx + 0.48 * u, cy + 0.48 * u, stroke=1, fill=1)
        c.setFillColor(white); c.circle(cx - 0.45 * u, cy + 0.12 * u, 0.13 * u, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(cx - 0.47 * u, cy + 0.12 * u, 0.06 * u, stroke=0, fill=1)
        c.arc(cx - 0.15 * u, cy - 0.3 * u, cx + 0.15 * u, cy + 0.3 * u, -70, 140)
    elif name == 'ular':
        pts = [(cx + (-0.9 + 1.45 * t) * u, cy - 0.15 * u + 0.32 * u * math.sin(t * 2 * math.pi * 1.25)) for t in [i / 40 for i in range(41)]]
        p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        c.setLineWidth(0.3 * u); c.setStrokeColor(INK); c.drawPath(p, stroke=1, fill=0)
        c.setLineWidth(0.3 * u - 2 * lw); c.setStrokeColor(col or GREEN); c.drawPath(p, stroke=1, fill=0)
        c.setLineWidth(lw); c.setStrokeColor(INK)
        hx, hy = pts[-1]
        c.setStrokeColor(RED); c.line(hx + 0.32 * u, hy + 0.02 * u, hx + 0.5 * u, hy + 0.02 * u)
        c.line(hx + 0.5 * u, hy + 0.02 * u, hx + 0.58 * u, hy + 0.1 * u); c.line(hx + 0.5 * u, hy + 0.02 * u, hx + 0.58 * u, hy - 0.06 * u)
        c.setStrokeColor(INK)
        c.setFillColor(col or GREEN); c.ellipse(hx - 0.08 * u, hy - 0.2 * u, hx + 0.38 * u, hy + 0.24 * u, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(hx + 0.2 * u, hy + 0.08 * u, 0.05 * u, stroke=0, fill=1)
        c.setFillColor(YELLOW)
        for k in (8, 18, 28):
            c.circle(pts[k][0], pts[k][1], 0.05 * u, stroke=0, fill=1)
    elif name == 'ember':
        c.setLineWidth(lw * 1.6); c.setStrokeColor(GRAY)
        c.arc(cx - 0.6 * u, cy - 0.2 * u, cx + 0.6 * u, cy + 1.0 * u, 0, 180)
        c.setLineWidth(lw); c.setStrokeColor(INK)
        poly(c, [(cx - 0.66 * u, cy + 0.42 * u), (cx + 0.66 * u, cy + 0.42 * u), (cx + 0.48 * u, cy - 0.85 * u), (cx - 0.48 * u, cy - 0.85 * u)], col or BLUE)
        c.setFillColor(LBLUE); c.ellipse(cx - 0.66 * u, cy + 0.3 * u, cx + 0.66 * u, cy + 0.54 * u, stroke=1, fill=1)
        c.setStrokeColor(white); c.setLineWidth(lw * 2); c.line(cx - 0.42 * u, cy + 0.15 * u, cx - 0.32 * u, cy - 0.6 * u)
    elif name == 'obor':
        c.setFillColor(BROWN); c.rect(cx - 0.09 * u, cy - 0.95 * u, 0.18 * u, 1.05 * u, stroke=1, fill=1)
        poly(c, [(cx - 0.34 * u, cy + 0.28 * u), (cx + 0.34 * u, cy + 0.28 * u), (cx + 0.16 * u, cy + 0.02 * u), (cx - 0.16 * u, cy + 0.02 * u)], GRAY)
        teardrop(c, cx, cy + 0.98 * u, cy + 0.3 * u, 0.36 * u, ORANGE)
        c.setLineWidth(0.01); teardrop(c, cx, cy + 0.72 * u, cy + 0.36 * u, 0.17 * u, YELLOW)
    elif name == 'bola':
        r = 0.86 * u
        c.saveState(); p = c.beginPath(); p.circle(cx, cy, r); c.clipPath(p, stroke=0, fill=0)
        c.setFillColor(YELLOW); c.rect(cx - r, cy - r, 2 * r, 2 * r, stroke=0, fill=1)
        c.setFillColor(col or RED); c.ellipse(cx - 1.55 * r, cy - 1.1 * r, cx - 0.35 * r, cy + 1.1 * r, stroke=1, fill=1)
        c.setFillColor(BLUE); c.ellipse(cx + 0.35 * r, cy - 1.1 * r, cx + 1.55 * r, cy + 1.1 * r, stroke=1, fill=1)
        c.restoreState()
        c.circle(cx, cy, r, stroke=1, fill=0)
        c.setFillColor(white); c.ellipse(cx - 0.12 * u, cy + 0.42 * u, cx + 0.12 * u, cy + 0.62 * u, stroke=0, fill=1)
    elif name == 'matahari':
        c.setStrokeColor(ORANGE); c.setLineWidth(s / 15)
        for i in range(12):
            a = math.radians(i * 30)
            c.line(cx + 0.62 * u * math.cos(a), cy + 0.62 * u * math.sin(a), cx + 0.95 * u * math.cos(a), cy + 0.95 * u * math.sin(a))
        c.setStrokeColor(INK); c.setLineWidth(lw)
        c.setFillColor(YELLOW); c.circle(cx, cy, 0.52 * u, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(cx - 0.17 * u, cy + 0.1 * u, 0.06 * u, stroke=0, fill=1); c.circle(cx + 0.17 * u, cy + 0.1 * u, 0.06 * u, stroke=0, fill=1)
        c.arc(cx - 0.22 * u, cy - 0.3 * u, cx + 0.22 * u, cy + 0.05 * u, 200, 140)
    elif name == 'rumah':
        c.setFillColor(CREAM); c.rect(cx - 0.62 * u, cy - 0.88 * u, 1.24 * u, 1.0 * u, stroke=1, fill=1)
        poly(c, [(cx - 0.85 * u, cy + 0.08 * u), (cx + 0.85 * u, cy + 0.08 * u), (cx, cy + 0.88 * u)], col or RED)
        c.setFillColor(BROWN); c.rect(cx - 0.4 * u, cy - 0.88 * u, 0.32 * u, 0.56 * u, stroke=1, fill=1)
        c.setFillColor(LBLUE); c.rect(cx + 0.1 * u, cy - 0.5 * u, 0.34 * u, 0.32 * u, stroke=1, fill=1)
        c.line(cx + 0.27 * u, cy - 0.5 * u, cx + 0.27 * u, cy - 0.18 * u)
    elif name == 'topi':
        c.setFillColor(col or BLUE)
        c.ellipse(cx - 0.05 * u, cy - 0.42 * u, cx + 0.98 * u, cy - 0.1 * u, stroke=1, fill=1)
        p = c.beginPath(); p.moveTo(cx - 0.82 * u, cy - 0.28 * u)
        p.arcTo(cx - 0.82 * u, cy - 0.98 * u, cx + 0.42 * u, cy + 0.46 * u, 180, -180)
        p.close(); c.setFillColor(col or BLUE); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(YELLOW); c.circle(cx - 0.2 * u, cy + 0.48 * u, 0.08 * u, stroke=1, fill=1)
        c.setStrokeColor(white); c.setLineWidth(lw * 1.4)
        c.arc(cx - 0.6 * u, cy - 0.6 * u, cx + 0.2 * u, cy + 0.3 * u, 100, 60)
    elif name == 'daun':
        c.setStrokeColor(DGREEN); c.setLineWidth(lw * 1.5); c.line(cx - 0.95 * u, cy - 0.85 * u, cx - 0.72 * u, cy - 0.58 * u)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        p = c.beginPath(); p.moveTo(cx - 0.75 * u, cy - 0.62 * u)
        p.curveTo(cx - 0.75 * u, cy + 0.35 * u, cx + 0.15 * u, cy + 0.85 * u, cx + 0.85 * u, cy + 0.8 * u)
        p.curveTo(cx + 0.8 * u, cy - 0.1 * u, cx + 0.05 * u, cy - 0.75 * u, cx - 0.75 * u, cy - 0.62 * u)
        p.close(); c.setFillColor(col or GREEN); c.drawPath(p, stroke=1, fill=1)
        c.setStrokeColor(DGREEN); c.line(cx - 0.75 * u, cy - 0.62 * u, cx + 0.6 * u, cy + 0.58 * u)
    elif name == 'lilin':
        c.setFillColor(col or PINK); c.rect(cx - 0.26 * u, cy - 0.92 * u, 0.52 * u, 1.15 * u, stroke=1, fill=1)
        c.setStrokeColor(white); c.setLineWidth(lw * 1.6)
        for k in range(3): c.line(cx - 0.26 * u + lw, cy - 0.7 * u + k * 0.32 * u, cx + 0.26 * u - lw, cy - 0.55 * u + k * 0.32 * u)
        c.setStrokeColor(INK); c.setLineWidth(lw); c.line(cx, cy + 0.23 * u, cx, cy + 0.36 * u)
        teardrop(c, cx, cy + 0.95 * u, cy + 0.36 * u, 0.24 * u, ORANGE)
        c.setLineWidth(0.01); teardrop(c, cx, cy + 0.72 * u, cy + 0.42 * u, 0.11 * u, YELLOW)
    elif name == 'buku':
        c.setFillColor(white); c.rect(cx - 0.52 * u, cy - 0.86 * u, 1.18 * u, 1.62 * u, stroke=1, fill=1)
        c.setFillColor(col or GREEN); c.rect(cx - 0.62 * u, cy - 0.8 * u, 1.18 * u, 1.62 * u, stroke=1, fill=1)
        c.setFillColor(DGREEN); c.rect(cx - 0.62 * u, cy - 0.8 * u, 0.22 * u, 1.62 * u, stroke=1, fill=1)
        c.setFillColor(CREAM); c.roundRect(cx - 0.25 * u, cy + 0.15 * u, 0.66 * u, 0.36 * u, 0.06 * u, stroke=1, fill=1)
    elif name == 'sapu':
        c.setFillColor(BROWN); c.rect(cx - 0.07 * u, cy - 0.3 * u, 0.14 * u, 1.25 * u, stroke=1, fill=1)
        poly(c, [(cx - 0.22 * u, cy - 0.22 * u), (cx + 0.22 * u, cy - 0.22 * u), (cx + 0.62 * u, cy - 0.95 * u), (cx - 0.62 * u, cy - 0.95 * u)], col or YELLOW)
        for k in range(-3, 4):
            c.line(cx + k * 0.06 * u, cy - 0.3 * u, cx + k * 0.17 * u, cy - 0.9 * u)
        c.setFillColor(RED); c.rect(cx - 0.25 * u, cy - 0.3 * u, 0.5 * u, 0.14 * u, stroke=1, fill=1)
    elif name == 'roti':
        p = c.beginPath(); p.moveTo(cx - 0.8 * u, cy - 0.65 * u); p.lineTo(cx + 0.8 * u, cy - 0.65 * u)
        p.lineTo(cx + 0.8 * u, cy + 0.05 * u)
        p.curveTo(cx + 1.0 * u, cy + 0.75 * u, cx - 1.0 * u, cy + 0.75 * u, cx - 0.8 * u, cy + 0.05 * u)
        p.close(); c.setFillColor(col or TAN); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(CREAM)
        p = c.beginPath(); p.moveTo(cx - 0.6 * u, cy - 0.5 * u); p.lineTo(cx + 0.6 * u, cy - 0.5 * u)
        p.lineTo(cx + 0.6 * u, cy + 0.02 * u); p.curveTo(cx + 0.75 * u, cy + 0.5 * u, cx - 0.75 * u, cy + 0.5 * u, cx - 0.6 * u, cy + 0.02 * u)
        p.close(); c.drawPath(p, stroke=0, fill=1)
    elif name == 'mata':
        p = c.beginPath(); p.moveTo(cx - 0.92 * u, cy)
        p.curveTo(cx - 0.4 * u, cy + 0.68 * u, cx + 0.4 * u, cy + 0.68 * u, cx + 0.92 * u, cy)
        p.curveTo(cx + 0.4 * u, cy - 0.68 * u, cx - 0.4 * u, cy - 0.68 * u, cx - 0.92 * u, cy)
        p.close(); c.setFillColor(white); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(col or BROWN); c.circle(cx, cy, 0.32 * u, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(cx, cy, 0.14 * u, stroke=0, fill=1)
        c.setFillColor(white); c.circle(cx + 0.1 * u, cy + 0.1 * u, 0.06 * u, stroke=0, fill=1)
        for k in (-0.45, 0.0, 0.45):
            x0 = cx + k * u; y0 = cy + 0.52 * u - abs(k) * 0.2 * u
            c.line(x0, y0, x0 + k * 0.25 * u, y0 + 0.22 * u)
    elif name == 'bintang':
        poly(c, star_pts(cx, cy - 0.05 * u, 0.95 * u, 0.4 * u), col or YELLOW)
    elif name == 'balon':
        c.setStrokeColor(GRAY)
        p = c.beginPath(); p.moveTo(cx, cy - 0.5 * u)
        p.curveTo(cx - 0.2 * u, cy - 0.65 * u, cx + 0.2 * u, cy - 0.8 * u, cx, cy - 0.98 * u)
        c.drawPath(p, stroke=1, fill=0); c.setStrokeColor(INK)
        poly(c, [(cx, cy - 0.42 * u), (cx - 0.08 * u, cy - 0.52 * u), (cx + 0.08 * u, cy - 0.52 * u)], col or RED)
        c.setFillColor(col or RED); c.ellipse(cx - 0.5 * u, cy - 0.44 * u, cx + 0.5 * u, cy + 0.9 * u, stroke=1, fill=1)
        c.setFillColor(white); c.ellipse(cx - 0.3 * u, cy + 0.35 * u, cx - 0.14 * u, cy + 0.65 * u, stroke=0, fill=1)
    elif name == 'bunga':
        c.setStrokeColor(DGREEN); c.setLineWidth(lw * 1.6); c.line(cx, cy - 0.95 * u, cx, cy + 0.2 * u)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        c.saveState(); c.translate(cx + 0.22 * u, cy - 0.55 * u); c.rotate(30)
        c.setFillColor(GREEN); c.ellipse(-0.22 * u, -0.09 * u, 0.22 * u, 0.09 * u, stroke=1, fill=1); c.restoreState()
        fy = cy + 0.3 * u
        for i in range(5):
            a = math.radians(90 + i * 72)
            c.setFillColor(col or PINK); c.circle(cx + 0.36 * u * math.cos(a), fy + 0.36 * u * math.sin(a), 0.27 * u, stroke=1, fill=1)
        c.setFillColor(YELLOW); c.circle(cx, fy, 0.22 * u, stroke=1, fill=1)
    elif name == 'lebah':
        c.setFillColor(Color(0.88, 0.95, 1.0))
        c.ellipse(cx - 0.42 * u, cy + 0.15 * u, cx + 0.02 * u, cy + 0.85 * u, stroke=1, fill=1)
        c.ellipse(cx - 0.05 * u, cy + 0.15 * u, cx + 0.35 * u, cy + 0.75 * u, stroke=1, fill=1)
        c.saveState(); p = c.beginPath(); p.ellipse(cx - 0.75 * u, cy - 0.45 * u, 1.45 * u, 0.9 * u); c.clipPath(p, stroke=0, fill=0)
        c.setFillColor(YELLOW); c.rect(cx - u, cy - u, 2 * u, 2 * u, stroke=0, fill=1)
        c.setFillColor(INK)
        for k in (-0.4, -0.05): c.rect(cx + k * u, cy - u, 0.17 * u, 2 * u, stroke=0, fill=1)
        c.restoreState()
        c.ellipse(cx - 0.75 * u, cy - 0.45 * u, cx + 0.7 * u, cy + 0.45 * u, stroke=1, fill=0)
        poly(c, [(cx - 0.72 * u, cy + 0.06 * u), (cx - 0.95 * u, cy), (cx - 0.72 * u, cy - 0.06 * u)], INK)
        c.setFillColor(INK); c.circle(cx + 0.45 * u, cy + 0.1 * u, 0.07 * u, stroke=0, fill=1)
        c.arc(cx + 0.3 * u, cy - 0.28 * u, cx + 0.56 * u, cy + 0.0 * u, 220, 100)
    elif name == 'awan':
        blob(c, [(cx - 0.5 * u, cy - 0.1 * u, 0.4 * u), (cx, cy + 0.15 * u, 0.5 * u), (cx + 0.5 * u, cy - 0.1 * u, 0.4 * u),
                 (cx - 0.15 * u, cy - 0.25 * u, 0.35 * u), (cx + 0.2 * u, cy - 0.25 * u, 0.35 * u)], col or Color(0.93, 0.96, 1.0))
    c.restoreState()

ICON_NAME = {'apel': 'apel', 'ikan': 'ikan', 'ular': 'ular', 'ember': 'ember', 'obor': 'obor', 'bola': 'bola',
             'matahari': 'matahari', 'rumah': 'rumah', 'topi': 'topi', 'daun': 'daun', 'lilin': 'lilin', 'buku': 'buku',
             'sapu': 'sapu', 'roti': 'roti', 'mata': 'mata', 'bintang': 'bintang', 'balon': 'balon', 'bunga': 'bunga'}

def shape(c, kind, cx, cy, s, fill, dashed=False):
    """bentuk dasar untuk lembar pola"""
    r = s / 2.0
    c.saveState(); c.setStrokeColor(INK if not dashed else TRACE); c.setLineWidth(1.4 if not dashed else 1.6)
    if dashed: c.setDash(4, 3)
    f = 1 if fill is not None else 0
    if fill is not None: c.setFillColor(fill)
    if kind == 'lingkaran': c.circle(cx, cy, r * 0.88, stroke=1, fill=f)
    elif kind == 'persegi': c.rect(cx - r * 0.8, cy - r * 0.8, r * 1.6, r * 1.6, stroke=1, fill=f)
    elif kind == 'segitiga':
        p = c.beginPath(); p.moveTo(cx - r * 0.92, cy - r * 0.78); p.lineTo(cx + r * 0.92, cy - r * 0.78); p.lineTo(cx, cy + r * 0.9); p.close()
        c.drawPath(p, stroke=1, fill=f)
    c.restoreState()

# ================================================================ huruf dan angka untuk ditebalkan
def arc_pts(cx, cy, rx, ry, a0, a1, n=48):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def quad_pts(p0, p1, p2, n=24):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]

# satuan: garis dasar y=0, tinggi huruf kecil y=1, tinggi angka y=2. ('dot', x, y) = titik huruf i
GLYPHS = {
 'a': (0.95, [arc_pts(0.45, 0.5, 0.45, 0.5, 35, 395), [(0.92, 1.0), (0.92, 0.0)]]),
 'i': (0.3, [[(0.15, 1.0), (0.15, 0.0)], ('dot', 0.15, 1.45)]),
 'u': (0.95, [[(0.0, 1.0)] + arc_pts(0.45, 0.45, 0.45, 0.45, 180, 360) + [(0.9, 1.0)], [(0.92, 1.0), (0.92, 0.0)]]),
 'e': (0.95, [[(0.04, 0.5)] + arc_pts(0.47, 0.5, 0.45, 0.5, 0, 312)]),
 'o': (0.95, [arc_pts(0.47, 0.5, 0.46, 0.5, 90, 450)]),
 '1': (0.65, [[(0.08, 1.55), (0.5, 2.0), (0.5, 0.0)]]),
 '2': (1.0, [arc_pts(0.5, 1.5, 0.45, 0.48, 160, -35) + [(0.04, 0.0), (1.0, 0.0)]]),
 '3': (1.0, [arc_pts(0.5, 1.52, 0.42, 0.48, 150, -90) + arc_pts(0.5, 0.52, 0.48, 0.52, 90, -150)]),
 '4': (1.1, [[(0.78, 2.0), (0.0, 0.62), (1.08, 0.62)], [(0.78, 2.0), (0.78, 0.0)]]),
 '5': (1.0, [[(0.16, 2.0), (0.11, 1.0)] + arc_pts(0.5, 0.62, 0.48, 0.6, 145, -150), [(0.16, 2.0), (0.95, 2.0)]]),
 '6': (1.0, [quad_pts((0.85, 1.95), (0.05, 1.65), (0.0, 0.5)) + arc_pts(0.5, 0.5, 0.5, 0.5, 180, 540)]),
 '7': (1.0, [[(0.0, 2.0), (1.0, 2.0), (0.32, 0.0)]]),
 '8': (1.0, [arc_pts(0.5, 1.53, 0.4, 0.47, 90, 450), arc_pts(0.5, 0.52, 0.5, 0.52, 90, 450)]),
 '9': (1.0, [arc_pts(0.5, 1.5, 0.45, 0.5, 5, 365) + [(0.95, 0.0)]]),
 '0': (1.0, [arc_pts(0.5, 1.0, 0.5, 1.0, 90, 450)]),
}

def glyph_w(ch):
    return sum(GLYPHS[k][0] for k in ch) + 0.28 * (len(ch) - 1)

def draw_glyph(c, ch, x, base, u, mode, color=None):
    """mode: 'solid' contoh, 'trace' titik-titik, 'start' hanya titik awal"""
    for k in ch:
        w, strokes = GLYPHS[k]
        starts = []
        for st in strokes:
            if st[0] == 'dot':
                px, py = x + st[1] * u, base + st[2] * u
                if mode == 'solid': c.setFillColor(color); c.circle(px, py, u * 0.1, stroke=0, fill=1)
                elif mode == 'trace': c.setFillColor(TRACE); c.circle(px, py, u * 0.07, stroke=0, fill=1)
                continue
            pts = [(x + a * u, base + b * u) for a, b in st]
            starts.append(pts[0])
            if mode == 'start': continue
            p = c.beginPath(); p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            c.saveState(); c.setLineCap(1); c.setLineJoin(1)
            if mode == 'solid':
                c.setStrokeColor(color); c.setLineWidth(max(3.2, u * 0.13))
            else:
                c.setStrokeColor(TRACE); c.setLineWidth(max(2.4, u * 0.08)); c.setDash(0.1, max(4.2, u * 0.13))
            c.drawPath(p, stroke=1, fill=0); c.restoreState()
        if mode in ('trace', 'start'):
            seen = []
            for (sx, sy) in starts:
                if any(abs(sx - a) < 1 and abs(sy - b) < 1 for a, b in seen): continue
                seen.append((sx, sy)); c.setFillColor(START); c.circle(sx, sy, max(2.6, u * 0.08), stroke=0, fill=1)
        x += (w + 0.28) * u

def guide_lines(c, x0, x1, base, u, digits=False):
    c.saveState()
    top = base + 2 * u
    c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(x0, top, x1, top)
    c.setDash(3, 3); c.line(x0, base + u, x1, base + u); c.setDash()
    c.setStrokeColor(Color(0.93, 0.55, 0.55)); c.setLineWidth(1.0); c.line(x0, base, x1, base)
    c.restoreState()

def dashed_path(c, pts, width=2.6, color=TRACE, gap=6):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.saveState(); c.setLineCap(1); c.setLineJoin(1); c.setStrokeColor(color); c.setLineWidth(width); c.setDash(0.1, gap)
    c.drawPath(p, stroke=1, fill=0); c.restoreState()
    c.setFillColor(START); c.circle(pts[0][0], pts[0][1], 3.2, stroke=0, fill=1)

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
    for k in range(3):
        c.setStrokeColor(Color(0.85, 0.65, 0.1)); c.setLineWidth(1)
        p = c.beginPath(); pts = star_pts(W - M - 48 + k * 20, y + 3.5, 8, 3.4)
        p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.drawPath(p, stroke=1, fill=0)
    return y - 16

def instr(c, y, msg, tag='Ayo!', w=None):
    w = w or W - 2 * M
    h = para_h(msg, w - 82, sty(13, 16.5, 'CB')) + 12
    c.setFillColor(T['tint']); c.roundRect(M, y - h, w, h, 7, stroke=0, fill=1)
    c.setFillColor(T['main']); c.roundRect(M, y - h, 62, h, 7, stroke=0, fill=1)
    text(c, M + 31, y - h / 2 - 5, tag, 14, 'CB', white, 'c')
    para(c, msg, M + 74, y - 6, w - 82, sty(13, 16.5, 'CB'))
    return y - h - 10

def tips_box(c, sh):
    msg = '<b>Untuk orang tua:</b> ' + sh['tips']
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

def dot(c, x, y, r=4.2, col=None):
    c.setFillColor(col or INK); c.circle(x, y, r, stroke=0, fill=1)

def card(c, x, y, w, h, fill=white, stroke=None):
    c.setFillColor(fill); c.setStrokeColor(stroke or LINE); c.setLineWidth(1)
    c.roundRect(x, y, w, h, 9, stroke=1, fill=1)

def number_bubble(c, cx, cy, s, r=14, size=17):
    c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(white)
    c.circle(cx, cy, r, stroke=1, fill=1)
    text(c, cx, cy - size * 0.35, s, size, 'CB', INK, 'c')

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

def draw_group(c, name, n, x, y, bw, bh, maxcols=5, col=None, smax=40):
    pts, s = group_layout(n, bw, bh, maxcols)
    s = min(s, smax)
    for (px, py) in pts: icon(c, name, x + px, y + py, s, col)

# ================================================================ isi lembar

THEMES['SIAP SEKOLAH'] = dict(main=Color(0.55, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96))
WHITE = Color(1, 1, 1)

# ================================================================ gambar tambahan seri ini
def icon2(c, name, cx, cy, s, col=None):
    u = s / 2.0
    if name not in ('pensil', 'botol', 'bekal', 'bantal', 'gunting'):
        icon(c, name, cx, cy, s, col); return
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(max(0.9, s / 42.0)); c.setLineJoin(1); c.setLineCap(1)
    lw = c._lineWidth
    if name == 'pensil':
        c.translate(cx, cy); c.rotate(35)
        c.setFillColor(PINK); c.rect(-0.95 * u, -0.17 * u, 0.22 * u, 0.34 * u, stroke=1, fill=1)
        c.setFillColor(GRAY); c.rect(-0.73 * u, -0.17 * u, 0.12 * u, 0.34 * u, stroke=1, fill=1)
        c.setFillColor(col or YELLOW); c.rect(-0.61 * u, -0.17 * u, 1.08 * u, 0.34 * u, stroke=1, fill=1)
        poly(c, [(0.47 * u, -0.17 * u), (0.47 * u, 0.17 * u), (0.95 * u, 0)], TAN)
        poly(c, [(0.8 * u, -0.055 * u), (0.8 * u, 0.055 * u), (0.95 * u, 0)], INK)
    elif name == 'botol':
        c.setFillColor(col or LBLUE); c.roundRect(cx - 0.42 * u, cy - 0.95 * u, 0.84 * u, 1.35 * u, 0.16 * u, stroke=1, fill=1)
        c.setFillColor(white); c.rect(cx - 0.42 * u, cy - 0.45 * u, 0.84 * u, 0.36 * u, stroke=1, fill=1)
        c.setFillColor(LBLUE); c.rect(cx - 0.2 * u, cy + 0.4 * u, 0.4 * u, 0.18 * u, stroke=1, fill=1)
        c.setFillColor(BLUE); c.roundRect(cx - 0.28 * u, cy + 0.58 * u, 0.56 * u, 0.32 * u, 0.06 * u, stroke=1, fill=1)
        c.setStrokeColor(BLUE); c.setLineWidth(lw * 1.4); c.line(cx - 0.18 * u, cy - 0.27 * u, cx + 0.18 * u, cy - 0.27 * u)
    elif name == 'bekal':
        c.setFillColor(col or ORANGE); c.roundRect(cx - 0.9 * u, cy - 0.65 * u, 1.8 * u, 1.0 * u, 0.15 * u, stroke=1, fill=1)
        c.setFillColor(Color(0.85, 0.45, 0.12)); c.roundRect(cx - 0.95 * u, cy + 0.22 * u, 1.9 * u, 0.3 * u, 0.1 * u, stroke=1, fill=1)
        c.setFillColor(GRAY)
        for k in (-0.55, 0.45): c.rect(cx + k * u, cy + 0.08 * u, 0.12 * u, 0.24 * u, stroke=1, fill=1)
        c.setFillColor(CREAM); c.roundRect(cx - 0.35 * u, cy - 0.38 * u, 0.7 * u, 0.38 * u, 0.08 * u, stroke=1, fill=1)
    elif name == 'bantal':
        p = c.beginPath(); p.moveTo(cx - 0.95 * u, cy + 0.55 * u)
        p.curveTo(cx - 0.3 * u, cy + 0.4 * u, cx + 0.3 * u, cy + 0.4 * u, cx + 0.95 * u, cy + 0.55 * u)
        p.curveTo(cx + 0.8 * u, cy + 0.2 * u, cx + 0.8 * u, cy - 0.2 * u, cx + 0.95 * u, cy - 0.55 * u)
        p.curveTo(cx + 0.3 * u, cy - 0.4 * u, cx - 0.3 * u, cy - 0.4 * u, cx - 0.95 * u, cy - 0.55 * u)
        p.curveTo(cx - 0.8 * u, cy - 0.2 * u, cx - 0.8 * u, cy + 0.2 * u, cx - 0.95 * u, cy + 0.55 * u)
        p.close(); c.setFillColor(col or Color(0.80, 0.90, 1.0)); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(white)
        for (a, b) in [(-0.4, 0.15), (0.1, -0.1), (0.45, 0.2), (-0.2, -0.22), (0.5, -0.25)]:
            c.circle(cx + a * u, cy + b * u, 0.07 * u, stroke=0, fill=1)
    elif name == 'gunting':
        c.translate(cx, cy)
        c.setStrokeColor(Color(0.45, 0.47, 0.52)); c.setLineWidth(s / 11)
        c.line(-0.35 * u, 0.25 * u, 0.95 * u, -0.1 * u); c.line(-0.35 * u, -0.25 * u, 0.95 * u, 0.1 * u)
        c.setStrokeColor(col or RED); c.setLineWidth(s / 12); c.setFillColor(white)
        c.circle(-0.6 * u, 0.33 * u, 0.25 * u, stroke=1, fill=1); c.circle(-0.6 * u, -0.33 * u, 0.25 * u, stroke=1, fill=1)
        c.setFillColor(INK); c.circle(0.2 * u, 0, 0.06 * u, stroke=0, fill=1)
    c.restoreState()

def clock(c, cx, cy, r, hour=None, minute_hand=True):
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(1.6); c.setFillColor(white); c.circle(cx, cy, r, stroke=1, fill=1)
    c.setStrokeColor(T['main']); c.setLineWidth(2.2); c.circle(cx, cy, r + 3, stroke=1, fill=0)
    fs = max(7.5, r * 0.24)
    c.setLineCap(1)
    if minute_hand:
        c.setStrokeColor(BLUE); c.setLineWidth(max(2, r * 0.05)); c.line(cx, cy, cx, cy + 0.78 * r)
    if hour is not None:
        a = math.radians(90 - (hour % 12) * 30)
        c.setStrokeColor(RED); c.setLineWidth(max(3, r * 0.08)); c.line(cx, cy, cx + 0.48 * r * math.cos(a), cy + 0.48 * r * math.sin(a))
    for h in range(1, 13):
        a = math.radians(90 - h * 30)
        c.setStrokeColor(INK); c.setLineWidth(1)
        c.line(cx + 0.9 * r * math.cos(a), cy + 0.9 * r * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a))
        text(c, cx + 0.72 * r * math.cos(a), cy + 0.72 * r * math.sin(a) - fs * 0.35, str(h), fs, 'CB', INK, 'c')
    c.setFillColor(INK); c.circle(cx, cy, max(2.2, r * 0.05), stroke=0, fill=1)
    c.restoreState()

def face(c, cx, cy, r, mood):
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(max(1, r / 18)); c.setLineCap(1)
    c.setFillColor(Color(1.0, 0.86, 0.45) if mood != 'marah' else Color(1.0, 0.70, 0.52)); c.circle(cx, cy, r, stroke=1, fill=1)
    ex, ey, er = 0.36 * r, 0.18 * r, 0.09 * r
    if mood == 'takut':
        for sgn in (-1, 1):
            c.setFillColor(white); c.circle(cx + sgn * ex, cy + ey, er * 2.0, stroke=1, fill=1)
            c.setFillColor(INK); c.circle(cx + sgn * ex, cy + ey, er * 0.9, stroke=0, fill=1)
            c.arc(cx + sgn * ex - 0.2 * r, cy + 0.42 * r, cx + sgn * ex + 0.2 * r, cy + 0.62 * r, 20, 140)
        c.setFillColor(Color(0.55, 0.25, 0.25)); c.ellipse(cx - 0.14 * r, cy - 0.58 * r, cx + 0.14 * r, cy - 0.2 * r, stroke=1, fill=1)
        teardrop(c, cx + 0.8 * r, cy + 0.62 * r, cy + 0.3 * r, 0.1 * r, LBLUE)
    else:
        c.setFillColor(INK)
        for sgn in (-1, 1): c.circle(cx + sgn * ex, cy + ey, er, stroke=0, fill=1)
        if mood == 'senang':
            c.setLineWidth(max(1.4, r / 12)); c.arc(cx - 0.46 * r, cy - 0.6 * r, cx + 0.46 * r, cy + 0.08 * r, 200, 140)
            c.setFillColor(Color(1.0, 0.62, 0.62))
            for sgn in (-1, 1): c.circle(cx + sgn * 0.6 * r, cy - 0.15 * r, 0.1 * r, stroke=0, fill=1)
        elif mood == 'sedih':
            c.setLineWidth(max(1.4, r / 12)); c.arc(cx - 0.34 * r, cy - 0.72 * r, cx + 0.34 * r, cy - 0.28 * r, 20, 140)
            for sgn in (-1, 1): c.line(cx + sgn * 0.2 * r, cy + 0.46 * r, cx + sgn * 0.5 * r, cy + 0.36 * r)
            c.setLineWidth(max(1, r / 18)); teardrop(c, cx - ex, cy + 0.02 * r, cy - 0.32 * r, 0.09 * r, LBLUE)
        elif mood == 'marah':
            c.setLineWidth(max(1.6, r / 10))
            for sgn in (-1, 1): c.line(cx + sgn * 0.14 * r, cy + 0.32 * r, cx + sgn * 0.52 * r, cy + 0.46 * r)
            c.line(cx - 0.3 * r, cy - 0.45 * r, cx + 0.3 * r, cy - 0.45 * r)
    c.restoreState()

def pill(c, cx, cy, s, size=14, w=None):
    w = w or pdfmetrics.stringWidth(s, 'CB', size) + 22
    c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(1.2)
    c.roundRect(cx - w / 2, cy - size * 0.75, w, size * 1.5, size * 0.75, stroke=1, fill=1)
    text(c, cx, cy - size * 0.33, s, size, 'CB', INK, 'c')
    return w

def box(c, x, y, s=18, col=None):
    c.setFillColor(white); c.setStrokeColor(col or INK); c.setLineWidth(1.2); c.rect(x, y, s, s, stroke=1, fill=1)

def label(c, x, y, s, size=13):
    text(c, x, y, s, size, 'CB')

def write_row(c, x0, x1, top, u):
    """satu baris menulis tiga garis, mengembalikan garis dasar"""
    base = top - 2 * u
    guide_lines(c, x0, x1, base, u)
    return base

def sub(c, y, msg, num):
    """judul bagian kecil dengan nomor"""
    c.setFillColor(T['main']); c.circle(M + 11, y - 7, 11, stroke=0, fill=1)
    text(c, M + 11, y - 12, str(num), 13, 'CB', white, 'c')
    return para(c, msg, M + 30, y + 2, W - 2 * M - 30, sty(13, 16.5, 'CB')) - 8

# ================================================================ S1 Ini Aku
def p_s1(c, sh, y, ybot):
    y = instr(c, y, 'Kenalkan dirimu! Orang tua menulis tipis dengan pensil, lalu kamu tebalkan.')
    fw = 168; rowh = 40
    fields = ['Namaku', 'Nama panggilanku', 'Umurku', 'Nama ayah atau wali', 'Nama ibu atau wali', 'Nama TK-ku']
    fh = len(fields) * rowh + 8
    card(c, M, y - fh, fw, fh, T['tint'], T['mid'])
    text(c, M + fw / 2, y - 22, 'Gambar wajahku', 13, 'CB', INK, 'c')
    c.saveState(); c.setStrokeColor(T['mid']); c.setDash(4, 4); c.setLineWidth(1.2)
    c.ellipse(M + 28, y - fh + 26, M + fw - 28, y - 40, stroke=1, fill=0); c.restoreState()
    x = M + fw + 20; x1 = W - M
    for i, f in enumerate(fields):
        top = y - i * rowh
        text(c, x, top - 13, f, 11.5, 'CB', T['main'])
        if f == 'Umurku':
            for k, n in enumerate(['5', '6', '7']):
                number_bubble(c, x + 140 + k * 44, top - 24, n, r=13, size=15)
            text(c, x + 140 + 3 * 44 - 8, top - 29, 'tahun', 13, 'CB')
            text(c, x, top - 33, 'lingkari', 10, 'CI', MUTED)
        else:
            guide_lines(c, x + 2, x1, top - rowh + 4, 9)
    y -= fh + 14
    y = sub(c, y, 'Latihan menulis namaku. Orang tua menulis contoh di baris pertama, lalu kamu tiru di bawahnya.', 1)
    u = 17
    n = int((y - ybot) // (2 * u + 20))
    for k in range(n):
        top = y - k * (2 * u + 20)
        base = write_row(c, M + 34, W - M, top, u)
        if k == 0:
            c.setFillColor(START); c.circle(M + 16, base + u, 9, stroke=0, fill=1)
            text(c, M + 16, base + u - 4, '\u2605', 11, 'CB', white, 'c')

# ================================================================ S2 Angka 11-20
S2 = [(12, [13, 12, 14]), (15, [15, 16, 19]), (11, [17, 11, 12]), (18, [16, 19, 18]), (14, [14, 13, 17]), (20, [19, 20, 12])]
S2_LINE = [11, 12, None, 14, 15, None, 17, 18, None, 20]

def ten_frame(c, x, ytop, n, cs, col):
    for k in range(10):
        r, q = divmod(k, 5)
        cx = x + q * cs; cy = ytop - (r + 1) * cs
        c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(1.1); c.rect(cx, cy, cs, cs, stroke=1, fill=1)
        if k < n:
            c.setFillColor(col); c.circle(cx + cs / 2, cy + cs / 2, cs * 0.34, stroke=1, fill=1)

def p_s2(c, sh, y, ybot):
    y = instr(c, y, 'Satu kotak penuh berisi 10. Hitung semua bulatan, lalu lingkari angka yang tepat.')
    gap = 12; cols = 3
    bw = (W - 2 * M - (cols - 1) * gap) / cols
    lower = 112
    bh = (y - ybot - lower - gap) / 2
    cs = 21
    for i, (n, opts) in enumerate(S2):
        assert n in opts and len(set(opts)) == 3 and 11 <= n <= 20
        r, q = divmod(i, cols)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        fx = x + (bw - 5 * cs) / 2
        ft = yt - (bh - 4 * cs - 10 - 44) / 2 + 6
        ten_frame(c, fx, ft, 10, cs, BLUE)
        ten_frame(c, fx, ft - 2 * cs - 10, n - 10, cs, ORANGE)
        for k, o in enumerate(opts):
            number_bubble(c, x + bw / 2 + (k - 1) * 44, yt - bh + 24, str(o), r=16, size=16)
    y = y - 2 * bh - gap - 10
    y = instr(c, y, 'Tulis angka yang hilang di kotak kosong.', 'Lagi!')
    span = (W - 2 * M) / 10
    for k, v in enumerate(S2_LINE):
        cx = x0 = M + (k + 0.5) * span
        bwid = span - 8
        c.setFillColor(T['tint'] if v else white); c.setStrokeColor(T['main']); c.setLineWidth(1.3)
        c.roundRect(cx - bwid / 2, y - 50, bwid, 46, 7, stroke=1, fill=1)
        if v: text(c, cx, y - 36, str(v), 21, 'CB', INK, 'c')
    assert [v or 0 for v in S2_LINE] == [11, 12, 0, 14, 15, 0, 17, 18, 0, 20]

# ================================================================ S3 Bentuk
SHAPE_INFO = [('lingkaran', YELLOW, 'kuning'), ('segitiga', RED, 'merah'), ('persegi', BLUE, 'biru'), ('persegi panjang', GREEN, 'hijau')]

def robot_parts(cx, base, k):
    """bagian robot: (bentuk, data). Semua koordinat sudah dalam pt."""
    P = []
    lw_, lh, fs = 30 * k, 66 * k, 38 * k
    for sgn in (-1, 1):
        P.append(('persegi', (cx + sgn * 42 * k - fs / 2, base, fs)))                         # kaki
        P.append(('persegi panjang', (cx + sgn * 42 * k - lw_ / 2, base + fs, lw_, lh)))      # tungkai
    bw_, bh_ = 150 * k, 118 * k
    by = base + fs + lh
    for sgn in (-1, 1):
        P.append(('persegi panjang', (cx + sgn * (bw_ / 2 + 15 * k) - 13 * k, by + 8 * k, 26 * k, 100 * k)))   # lengan
    P.append(('persegi panjang', (cx - bw_ / 2, by, bw_, bh_)))                               # badan
    for j in range(3):
        P.append(('lingkaran', (cx, by + 26 * k + j * 33 * k, 10 * k)))                       # kancing
    hs = 104 * k; hy = by + bh_ + 6 * k
    P.append(('persegi', (cx - hs / 2, hy, hs)))                                            # kepala
    for sgn in (-1, 1):
        ex = cx + sgn * hs / 2
        P.append(('segitiga', [(ex, hy + hs * 0.7), (ex, hy + hs * 0.3), (ex + sgn * 28 * k, hy + hs * 0.5)]))   # telinga
    P.append(('segitiga', [(cx - 40 * k, hy + hs), (cx + 40 * k, hy + hs), (cx, hy + hs + 52 * k)]))             # topi
    for sgn in (-1, 1):
        P.append(('lingkaran', (cx + sgn * 24 * k, hy + hs * 0.62, 13 * k)))                  # mata
    P.append(('persegi panjang', (cx - 26 * k, hy + 18 * k, 52 * k, 15 * k)))                 # mulut
    return P

def draw_part(c, kind, d, fill=white, dashed=False):
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.6); c.setFillColor(fill)
    if dashed: c.setDash(4, 3)
    if kind == 'lingkaran': c.circle(d[0], d[1], d[2], stroke=1, fill=1)
    elif kind == 'persegi': c.rect(d[0], d[1], d[2], d[2], stroke=1, fill=1)
    elif kind == 'persegi panjang': c.rect(d[0], d[1], d[2], d[3], stroke=1, fill=1)
    else:
        p = c.beginPath(); p.moveTo(*d[0])
        for q in d[1:]: p.lineTo(*q)
        p.close(); c.drawPath(p, stroke=1, fill=1)
    c.restoreState()

def legend_shape(c, kind, cx, cy, s, fill):
    if kind == 'lingkaran': draw_part(c, kind, (cx, cy, s * 0.45), fill)
    elif kind == 'persegi': draw_part(c, kind, (cx - s * 0.42, cy - s * 0.42, s * 0.84), fill)
    elif kind == 'persegi panjang': draw_part(c, kind, (cx - s * 0.6, cy - s * 0.3, s * 1.2, s * 0.6), fill)
    else: draw_part(c, kind, [(cx - s * 0.48, cy - s * 0.4), (cx + s * 0.48, cy - s * 0.4), (cx, cy + s * 0.45)], fill)

def s3_counts():
    P = robot_parts(0, 0, 1)
    return {k: sum(1 for p in P if p[0] == k) for k, _, _ in SHAPE_INFO}

def p_s3(c, sh, y, ybot):
    y = instr(c, y, 'Warnai robot sesuai warna bentuknya. Lalu hitung setiap bentuk dan tulis angkanya.')
    lh = 58
    span = (W - 2 * M) / 4
    for i, (k, col, nm) in enumerate(SHAPE_INFO):
        cx = M + (i + 0.5) * span
        legend_shape(c, k, cx - 34, y - 26, 30, col)
        text(c, cx - 12, y - 22, k, 11.5, 'CB')
        text(c, cx - 12, y - 36, 'warna ' + nm, 10.5, 'C', MUTED)
    y -= lh
    area_h = y - ybot
    k = min(1.0, (area_h - 20) / 360.0)
    rx = M + 160
    card(c, M, ybot, 330, area_h - 6, white, T['mid'])
    base = ybot + (area_h - 6 - 352 * k) / 2
    for kind, d in robot_parts(rx + 5, base, k):
        draw_part(c, kind, d)
    tx = M + 346; tw = W - M - tx
    rowh = min(80, (area_h - 6) / 4)
    for i, (kd, col, nm) in enumerate(SHAPE_INFO):
        top = y - 6 - i * rowh
        card(c, tx, top - rowh + 8, tw, rowh - 8, T['tint'], T['mid'])
        legend_shape(c, kd, tx + 32, top - rowh / 2 + 4, 34, white)
        text(c, tx + 64, top - 26, kd, 12, 'CB')
        text(c, tx + 64, top - rowh + 24, 'ada', 12, 'C')
        box(c, tx + 92, top - rowh + 16, 30, T['main'])

# ================================================================ S4 Posisi
S4_Q = [('buku', 'Buku ada di ... meja.', ['atas', 'bawah'], 'atas'),
        ('bola', 'Bola ada di ... meja.', ['atas', 'bawah'], 'bawah'),
        ('apel', 'Apel ada di ... kotak.', ['dalam', 'luar'], 'dalam'),
        ('bunga', 'Bunga ada di ... meja.', ['atas', 'samping'], 'samping')]

def p_s4(c, sh, y, ybot):
    y = sub(c, y, 'Lihat gambarnya. Lingkari kata yang tepat.', 1)
    sh_h = 170
    card(c, M, y - sh_h, W - 2 * M, sh_h, Color(0.99, 0.98, 0.94), T['mid'])
    floor = y - sh_h + 26
    c.setStrokeColor(BROWN); c.setLineWidth(1.4); c.line(M + 14, floor, W - M - 14, floor)
    tx0, tx1, th = M + 150, M + 370, 92
    c.setStrokeColor(INK); c.setLineWidth(1.4)
    c.setFillColor(TAN); c.rect(tx0, floor + th, tx1 - tx0, 12, stroke=1, fill=1)
    c.setFillColor(BROWN)
    for lx in (tx0 + 10, tx1 - 22): c.rect(lx, floor, 12, th, stroke=1, fill=1)
    icon(c, 'buku', (tx0 + tx1) / 2 - 30, floor + th + 12 + 24, 46)
    icon(c, 'bola', (tx0 + tx1) / 2 + 10, floor + 24, 46)
    icon(c, 'bunga', M + 80, floor + 36, 70, PURPLE)
    bx = W - M - 120
    c.setFillColor(Color(0.62, 0.44, 0.26)); c.setStrokeColor(INK); c.setLineWidth(1.4)
    poly(c, [(bx, floor + 44), (bx + 12, floor + 60), (bx + 92, floor + 60), (bx + 80, floor + 44)], Color(0.62, 0.44, 0.26))
    icon(c, 'apel', bx + 44, floor + 46, 38)
    c.setFillColor(Color(0.80, 0.62, 0.40)); c.setStrokeColor(INK); c.setLineWidth(1.4)
    c.rect(bx, floor, 80, 44, stroke=1, fill=1)
    c.setStrokeColor(Color(0.6, 0.42, 0.24)); c.line(bx + 8, floor + 24, bx + 72, floor + 24)
    text(c, bx + 40, floor + 8, 'kotak', 10, 'CI', INK, 'c')
    text(c, (tx0 + tx1) / 2 + 60, floor + th + 22, 'meja', 10, 'CI', MUTED, 'c')
    y -= sh_h + 12
    gap = 12; bw = (W - 2 * M - gap) / 2; bh = 56
    for i, (ic, q, opts, ans) in enumerate(S4_Q):
        assert ans in opts
        r, qq = divmod(i, 2)
        x = M + qq * (bw + gap); yt = y - r * (bh + 8)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        icon(c, ic, x + 26, yt - bh / 2, 32, PURPLE if ic == 'bunga' else None)
        text(c, x + 50, yt - 22, q, 12.5, 'CB')
        for k, o in enumerate(opts):
            pill(c, x + 80 + k * 80, yt - 42, o, 12.5, 66)
    y -= 2 * bh + 8 + 16
    y = sub(c, y, 'Warnai benda di sebelah kiri rumah. Lingkari benda di sebelah kanan rumah.', 2)
    rh = 84
    card(c, M, y - rh, W - 2 * M, rh, white, T['mid'])
    mid = W / 2
    icon(c, 'apel', mid - 150, y - rh / 2, 56, white)
    icon(c, 'rumah', mid, y - rh / 2 + 2, 66)
    icon(c, 'ikan', mid + 150, y - rh / 2, 62, white)
    text(c, M + 12, y - rh + 8, 'kiri', 10, 'CI', MUTED); text(c, W - M - 12, y - rh + 8, 'kanan', 10, 'CI', MUTED, 'r')
    y -= rh + 16
    y = sub(c, y, 'Gambar matahari di atas rumah. Gambar bola di samping rumah.', 3)
    rh = y - ybot
    card(c, M, ybot, W - 2 * M, rh, white, T['mid'])
    c.setStrokeColor(GREEN); c.setLineWidth(2); c.line(M + 10, ybot + 16, W - M - 10, ybot + 16)
    icon(c, 'rumah', W / 2, ybot + 16 + 44, 86)

# ================================================================ S5 Dua petunjuk
S5_BAL = [40, 58, 30, 48, 36]
S5_MIX = ['bintang', 'bunga', 'bintang', 'bintang', 'bunga', 'bintang']

def p_s5(c, sh, y, ybot):
    y = instr(c, y, 'Dengarkan dua petunjuk. Kerjakan petunjuk pertama, lalu petunjuk kedua.', 'Dengar')
    gap = 10
    bh = (y - ybot - 3 * gap) / 4
    tasks = ['Warnai balon yang paling besar. Lalu beri tanda silang pada balon yang paling kecil.',
             'Lingkari ikan yang kedua dari kiri. Lalu warnai ikan yang paling akhir.',
             'Hitung bintangnya. Lalu tulis angkanya di kotak.',
             'Gambar 2 bola di dalam kotak. Lalu gambar 1 garis di bawah kotak.']
    for i, t in enumerate(tasks):
        yt = y - i * (bh + gap)
        card(c, M, yt - bh, W - 2 * M, bh, white, T['mid'])
        number_bubble(c, M + 22, yt - 22, str(i + 1), r=13, size=15)
        para(c, t, M + 44, yt - 9, W - 2 * M - 56, sty(12.5, 15.5, 'CB'))
        area_top = yt - 44; area_bot = yt - bh + 8; ac = (area_top + area_bot) / 2
        if i == 0:
            span = (W - 2 * M - 40) / 5
            for k, sz in enumerate(S5_BAL):
                icon(c, 'balon', M + 20 + (k + 0.5) * span, ac + 2, min(sz, area_top - area_bot), white)
        elif i == 1:
            span = (W - 2 * M - 40) / 5
            for k in range(5):
                icon(c, 'ikan', M + 20 + (k + 0.5) * span, ac, min(56, area_top - area_bot), white)
        elif i == 2:
            span = (W - 2 * M - 140) / 6
            for k, nm in enumerate(S5_MIX):
                icon(c, nm, M + 20 + (k + 0.5) * span, ac, min(42, area_top - area_bot))
            box(c, W - M - 80, ac - 22, 44, T['main'])
        else:
            s = min(110, area_top - area_bot - 20)
            c.setStrokeColor(INK); c.setLineWidth(2); c.setFillColor(T['tint'])
            c.rect(W / 2 - s * 0.75, area_bot + 22, s * 1.5, s, stroke=1, fill=1)

def s5_key():
    big = S5_BAL.index(max(S5_BAL)) + 1; small = S5_BAL.index(min(S5_BAL)) + 1
    return big, small, S5_MIX.count('bintang')

# ================================================================ S6 Gunting
def p_s6(c, sh, y, ybot):
    y = instr(c, y, 'Gunting mengikuti garis putus-putus. Mulai dari gambar gunting, ya!', 'Ayo!')
    gap = 10; lower = 150
    n = 4
    bh = (y - ybot - lower - n * gap) / n
    x0, x1 = M + 58, W - M - 16
    names = ['jalan lurus', 'gigi gergaji', 'ombak', 'tangga']
    for i in range(n):
        yt = y - i * (bh + gap); mid = yt - bh / 2
        card(c, M, yt - bh, W - 2 * M, bh, T['tint'], T['mid'])
        icon2(c, 'gunting', M + 26, mid, 36)
        a = min(bh * 0.3, 22)
        if i == 0: pts = [(x0, mid), (x1, mid)]
        elif i == 1:
            k = 10; pts = [(x0 + j * (x1 - x0) / k, mid + (a if j % 2 else -a)) for j in range(k + 1)]
        elif i == 2:
            pts = [(x0 + t * (x1 - x0), mid + a * math.sin(t * 2 * math.pi * 3)) for t in [j / 160 for j in range(161)]]
        else:
            k = 7; pts = []; w_ = (x1 - x0) / k
            for j in range(k):
                yy = mid - a if j % 2 == 0 else mid + a
                pts += [(x0 + j * w_, yy), (x0 + (j + 1) * w_, yy)]
        dashed_path(c, pts, 2.4, INK, 7)
        text(c, W - M - 10, yt - bh + 6, names[i], 9.5, 'CI', MUTED, 'r')
    y = y - n * (bh + gap) - 4
    y = sub(c, y, 'Gunting bentuk ini mengikuti garisnya.', 2)
    s = min(96, y - ybot - 8)
    span = (W - 2 * M) / 3
    cy = ybot + s / 2 + 4
    for k, kd in enumerate(['lingkaran', 'persegi', 'segitiga']):
        shape(c, kd, M + (k + 0.5) * span, cy, s, None, dashed=True)

# ================================================================ S7 Baca dan pasangkan
S7_WORDS = ['ikan', 'daun', 'lilin', 'bunga', 'balon', 'awan']
S7_PICS = ['lilin', 'awan', 'ikan', 'balon', 'daun', 'bunga']

def p_s7(c, sh, y, ybot):
    y = instr(c, y, 'Baca katanya. Tarik garis dari kata ke gambar yang tepat.')
    assert sorted(S7_WORDS) == sorted(S7_PICS)
    lower = 130
    rh = (y - ybot - lower) / 6
    lx = M + 20; rx = W - M - 150
    for i in range(6):
        cy = y - (i + 0.5) * rh
        card(c, lx, cy - rh * 0.38, 150, rh * 0.76, T['tint'], T['mid'])
        text(c, lx + 75, cy - 11, S7_WORDS[i], 30, 'CB', INK, 'c')
        dot(c, lx + 168, cy, 5, T['main'])
        card(c, rx, cy - rh * 0.42, 130, rh * 0.84, white, T['mid'])
        icon(c, S7_PICS[i], rx + 65, cy, min(rh * 0.7, 60), PURPLE if S7_PICS[i] == 'bunga' else None)
        dot(c, rx - 18, cy, 5, T['main'])
    y = y - 6 * rh - 14
    y = sub(c, y, 'Pilih satu kata di atas. Tulis kata itu, lalu gambar bendanya di kotak.', 2)
    bwid = 120
    card(c, W - M - bwid, ybot, bwid, y - ybot, white, T['mid'])
    u = 16
    write_row(c, M + 4, W - M - bwid - 16, y - 18, u)

# ================================================================ S8 Hari dan jam
S8_DAYS = ['Senin', None, 'Rabu', 'Kamis', None, 'Sabtu', 'Minggu']
S8_CHOICE = {1: ['Jumat', 'Selasa'], 4: ['Jumat', 'Minggu']}
S8_CLOCKS = [7, 12, 3, 9]
S8_LABELS = [3, 9, 7, 12]
S8_DRAW = 6
DAY_ORDER = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']

def p_s8(c, sh, y, ybot):
    y = sub(c, y, 'Nama hari. Lingkari nama hari yang hilang. Orang tua membacakan pilihannya.', 1)
    span = (W - 2 * M) / 7
    for k, d in enumerate(S8_DAYS):
        cx = M + (k + 0.5) * span
        c.setFillColor(T['tint'] if d else white); c.setStrokeColor(T['main']); c.setLineWidth(1.2)
        c.roundRect(cx - span / 2 + 3, y - 40, span - 6, 36, 7, stroke=1, fill=1)
        text(c, cx, y - 27, d if d else '?', 13 if d else 18, 'CB', INK if d else T['main'], 'c')
        if not d:
            for j, o in enumerate(S8_CHOICE[k]):
                pill(c, cx, y - 62 - j * 26, o, 11.5, span - 8)
    y -= 128
    y = sub(c, y, 'Jarum panjang di angka 12 artinya jam tepat. Tarik garis dari jam ke tulisan yang tepat.', 2)
    span = (W - 2 * M) / 4
    r = 44
    for k, h in enumerate(S8_CLOCKS):
        cx = M + (k + 0.5) * span
        clock(c, cx, y - r - 6, r, h)
        dot(c, cx, y - 2 * r - 22, 5, T['main'])
    ly = y - 2 * r - 92
    for k, h in enumerate(S8_LABELS):
        cx = M + (k + 0.5) * span
        dot(c, cx, ly + 26, 5, T['main'])
        pill(c, cx, ly, 'jam ' + str(h), 15, 92)
    y = ly - 34
    y = sub(c, y, 'Gambar jarum pendek supaya jam menunjukkan jam %d.' % S8_DRAW, 3)
    r = min(62, (y - ybot - 16) / 2)
    clock(c, M + 110, y - r - 8, r, None)
    para(c, 'Jarum pendek menunjuk jamnya. Jarum panjang tetap di angka 12.<br/>Jam berapa kamu biasanya bangun tidur? Ceritakan kepada orang tuamu.',
         M + 220, y - r + 20, W - 2 * M - 230, sty(12.5, 17))

# ================================================================ S9 Perasaanku
S9_FACES = ['senang', 'sedih', 'marah', 'takut']
S9_WORDS = ['marah', 'senang', 'takut', 'sedih']
S9_SIT = [('Temanmu meminjamkan pensilnya kepadamu.', 'senang'),
          ('Es krimmu jatuh ke tanah.', 'sedih'),
          ('Tiba-tiba ada suara petir yang keras sekali.', 'takut')]

def p_s9(c, sh, y, ybot):
    y = sub(c, y, 'Tarik garis dari wajah ke nama perasaannya.', 1)
    span = (W - 2 * M) / 4
    r = 32
    for k, m in enumerate(S9_FACES):
        cx = M + (k + 0.5) * span
        face(c, cx, y - r - 4, r, m)
        dot(c, cx, y - 2 * r - 18, 5, T['main'])
        dot(c, cx, y - 2 * r - 66, 5, T['main'])
        pill(c, cx, y - 2 * r - 90, S9_WORDS[k], 15, 96)
    y -= 2 * r + 124
    y = sub(c, y, 'Kalau ini terjadi, bagaimana perasaanmu? Lingkari wajahnya.', 2)
    rh = 64
    for i, (t, _) in enumerate(S9_SIT):
        yt = y - i * (rh + 8)
        card(c, M, yt - rh, W - 2 * M, rh, white, T['mid'])
        para(c, t, M + 14, yt - 12, 210, sty(12.5, 16, 'CB'))
        for k, m in enumerate(S9_FACES):
            face(c, M + 270 + k * 66, yt - rh / 2, 22, m)
    y -= 3 * (rh + 8) + 10
    y = sub(c, y, 'Kalau aku sedih atau takut di sekolah, aku bisa ... (centang yang mau kamu coba)', 3)
    opts = ['bilang ke bu guru atau pak guru', 'tarik napas pelan-pelan, hitung sampai 5', 'peluk boneka atau minta ditemani teman']
    rh = min(34, (y - ybot) / 3)
    for i, o in enumerate(opts):
        yy = y - i * rh
        box(c, M + 30, yy - 20, 18, T['main'])
        text(c, M + 58, yy - 16, o, 13)

# ================================================================ S10 Mandiri
S10_ITEMS = [('buku', True), ('bantal', False), ('pensil', True), ('botol', True),
             ('sapu', False), ('bekal', True), ('ember', False), ('topi', True)]
S10_NAMES = {'buku': 'buku', 'bantal': 'bantal', 'pensil': 'pensil', 'botol': 'botol minum', 'sapu': 'sapu',
             'bekal': 'kotak bekal', 'ember': 'ember', 'topi': 'topi'}
S10_SKILLS = ['Memakai dan melepas sepatu sendiri', 'Membuka kotak bekal dan botol minum', 'Ke toilet, lalu mencuci tangan sendiri',
              'Merapikan tas dan mainan', 'Antre dan menunggu giliran', 'Bilang "tolong", "maaf", dan "terima kasih"']

def p_s10(c, sh, y, ybot):
    y = sub(c, y, 'Apa yang dibawa ke sekolah? Beri tanda centang. Yang tidak perlu dibawa, beri tanda silang.', 1)
    gap = 10; cols = 4
    bw = (W - 2 * M - (cols - 1) * gap) / cols; bh = 112
    for i, (nm, _) in enumerate(S10_ITEMS):
        r, q = divmod(i, cols)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        icon2(c, nm, x + bw / 2, yt - 44, 58)
        text(c, x + 12, yt - bh + 14, S10_NAMES[nm], 11.5, 'CB')
        box(c, x + bw - 34, yt - bh + 9, 22, T['main'])
    y -= 2 * bh + gap + 18
    y = sub(c, y, 'Aku bisa sendiri! Orang tua membacakan, anak mewarnai bintang di kolom yang sesuai.', 2)
    cw1 = W - 2 * M - 200
    c.setFillColor(T['main']); c.roundRect(M, y - 26, W - 2 * M, 26, 6, stroke=0, fill=1)
    text(c, M + 12, y - 18, 'Kegiatan', 12, 'CB', white)
    text(c, M + cw1 + 50, y - 18, 'Sudah bisa', 12, 'CB', white, 'c')
    text(c, M + cw1 + 150, y - 18, 'Masih belajar', 12, 'CB', white, 'c')
    y -= 26
    rh = min(44, (y - ybot) / len(S10_SKILLS))
    for i, s in enumerate(S10_SKILLS):
        yt = y - i * rh
        c.setFillColor(T['tint'] if i % 2 == 0 else white); c.rect(M, yt - rh, W - 2 * M, rh, stroke=0, fill=1)
        text(c, M + 12, yt - rh / 2 - 4.5, s, 12.5)
        for k in range(2):
            c.setStrokeColor(Color(0.85, 0.65, 0.1)); c.setLineWidth(1.2); c.setFillColor(white)
            pts = star_pts(M + cw1 + 50 + k * 100, yt - rh / 2, 13, 5.5)
            p = c.beginPath(); p.moveTo(*pts[0])
            for qq in pts[1:]: p.lineTo(*qq)
            p.close(); c.drawPath(p, stroke=1, fill=1)

# ================================================================ daftar lembar
S3C = s3_counts()
B5, K5, N5 = s5_key()
S7_KEY = ', '.join(w + ' (gambar ' + str(S7_PICS.index(w) + 1) + ')' for w in S7_WORDS)
S8_KEY = ', '.join('jam %d ke tulisan "jam %d"' % (h, h) for h in S8_CLOCKS)
assert [d for d in S8_DAYS] == [d if d is None else DAY_ORDER[i] for i, d in enumerate(S8_DAYS)]
assert all(DAY_ORDER[k] in S8_CHOICE[k] for k in S8_CHOICE)
assert sorted(S8_CLOCKS) == sorted(S8_LABELS) and sorted(S9_FACES) == sorted(S9_WORDS)
ORD = {1: 'pertama', 2: 'kedua', 3: 'ketiga', 4: 'keempat', 5: 'kelima'}

SHEETS = [
 dict(code='S1', kind='MENULIS', title='Ini Aku', sub='Menulis nama sendiri dan mengenal data diri \u00b7 TK B, usia 5-6 tahun', fn=p_s1,
      tips='Tulis contoh nama anak tipis-tipis dengan pensil, satu huruf kapital di depan lalu huruf kecil, seperti di sekolah nanti. Nama lengkap boleh diganti nama panggilan dulu. Lembar ini cukup memuat nama, jadi jangan tuliskan alamat rumah.',
      kunci='Jawaban berbeda untuk setiap anak. Periksa bahwa nama ditulis dari kiri ke kanan dan hurufnya berdiri di garis merah.',
      amati='Anak menulis nama panggilannya tanpa melihat contoh, dan tahu nama ayah, ibu, atau walinya.'),
 dict(code='S2', kind='BERHITUNG', title='Angka 11 sampai 20', sub='Membilang dan mengenal lambang bilangan 11-20 dengan kotak sepuluh \u00b7 TK B', fn=p_s2,
      tips='Tunjuk kotak biru dulu: "Ini sepuluh." Lalu hitung lanjut dari sebelas pada kotak oranye, tanpa mengulang dari satu. Sebelas artinya sepuluh dan satu, dua belas artinya sepuluh dan dua.',
      kunci=', '.join('kartu %d: %d' % (j + 1, n) for j, (n, _) in enumerate(S2)).capitalize() + '. Angka yang hilang: 13, 16, 19.',
      amati='Anak menghitung lanjut dari 10, dan bisa menyebut angka sesudah 15 tanpa menghitung dari 1.'),
 dict(code='S3', kind='BERHITUNG', title='Robot Bentuk', sub='Mengenal lingkaran, segitiga, persegi, dan persegi panjang \u00b7 TK B', fn=p_s3,
      tips='Sebelum mewarnai, ajak anak menunjuk satu bentuk dan menyebut namanya. Persegi punya empat sisi sama panjang, persegi panjang punya dua sisi panjang dan dua sisi pendek. Setelah selesai, cari benda di rumah yang bentuknya sama.',
      kunci='Lingkaran %d (2 mata, 3 kancing), segitiga %d (topi dan 2 telinga), persegi %d (kepala dan 2 kaki), persegi panjang %d (mulut, badan, 2 lengan, 2 tungkai).' % (S3C['lingkaran'], S3C['segitiga'], S3C['persegi'], S3C['persegi panjang']),
      amati='Anak bisa membedakan persegi dan persegi panjang, dan menghitung tanpa ada bentuk yang terlewat.'),
 dict(code='S4', kind='BERHITUNG', title='Di Mana Letaknya?', sub='Mengenal posisi atas, bawah, dalam, samping, kiri, dan kanan \u00b7 TK B', fn=p_s4,
      tips='Bacakan setiap kalimat dan pilihannya. Untuk kiri dan kanan, lihat dari arah anak memandang kertas. Ajak anak berlatih dengan tubuhnya juga: "Angkat tangan kanan. Taruh bola di bawah kursi."',
      kunci='Buku di atas meja, bola di bawah meja, apel di dalam kotak, bunga di samping meja. Kiri rumah: apel (diwarnai). Kanan rumah: ikan (dilingkari). Bagian 3: matahari di atas rumah, bola di samping rumah.',
      amati='Anak memakai kata atas, bawah, dalam, dan samping saat bercerita, dan menunjuk kiri dan kanan dengan benar.'),
 dict(code='S5', kind='SIAP SEKOLAH', title='Ikuti Dua Petunjuk', sub='Mendengarkan dan mengerjakan dua perintah berurutan \u00b7 TK B', fn=p_s5,
      tips='Bacakan kedua petunjuk sekaligus, sekali saja, lalu biarkan anak mengerjakan. Di kelas 1 SD, guru sering memberi perintah seperti ini. Kalau anak lupa, bacakan lagi dengan pelan.',
      kunci='1. Balon %s diwarnai (paling besar), balon %s disilang (paling kecil). 2. Ikan kedua dilingkari, ikan kelima diwarnai. 3. Ada %d bintang. 4. Dua bola di dalam kotak dan satu garis di bawah kotak.' % (ORD[B5], ORD[K5], N5),
      amati='Anak mengerjakan dua perintah sesuai urutan tanpa diulang.'),
 dict(code='S6', kind='MENULIS', title='Gunting Garis', sub='Melatih otot tangan untuk menulis: menggunting garis dan bentuk \u00b7 TK B', fn=p_s6,
      tips='Pakai gunting anak yang ujungnya tumpul dan dampingi selama menggunting. Ibu jari di lubang atas, jari lain di lubang bawah. Tangan yang lain memegang dan memutar kertas, bukan guntingnya.',
      kunci='Tidak ada jawaban benar atau salah. Hasil guntingan cukup dekat dengan garis.',
      amati='Anak memegang gunting dengan benar dan bisa menggunting lingkaran sambil memutar kertas.'),
 dict(code='S7', kind='MEMBACA', title='Baca dan Pasangkan', sub='Membaca kata sederhana dan memasangkannya dengan gambar \u00b7 TK B', fn=p_s7,
      tips='Biarkan anak membaca pelan per suku kata: i-kan, da-un, li-lin. Bantu bila perlu. Kalau belum bisa, bacakan dan minta anak mencari gambarnya. Membaca lancar bukan syarat masuk SD, jadi jangan dipaksa.',
      kunci='Urutan gambar dari atas: 1 lilin, 2 awan, 3 ikan, 4 balon, 5 daun, 6 bunga. Pasangannya: ' + S7_KEY + '.',
      amati='Anak membaca katanya sendiri, tidak hanya menebak dari huruf pertama.'),
 dict(code='S8', kind='MEMBACA', title='Hari dan Jam', sub='Urutan nama hari dan membaca jam tepat \u00b7 TK B', fn=p_s8,
      tips='Nyanyikan nama hari bersama. Untuk jam, pakai jam dinding di rumah: jarum pendek menunjuk jamnya, jarum panjang di angka 12 berarti jam tepat. Kaitkan dengan kegiatan, misalnya "Jam 7 kita berangkat sekolah."',
      kunci='Hari yang hilang: Selasa dan Jumat. Jam: ' + S8_KEY + '. Bagian 3: jarum pendek menunjuk angka %d.' % S8_DRAW,
      amati='Anak menyebut tujuh nama hari berurutan dan membaca jam tepat dari jam dinding.'),
 dict(code='S9', kind='SIAP SEKOLAH', title='Perasaanku', sub='Mengenal perasaan dan cara menenangkan diri \u00b7 TK B', fn=p_s9,
      tips='Di bagian 2 jawaban anak boleh berbeda. Tanyakan alasannya, lalu terima perasaannya. Anak yang bisa menyebut perasaannya lebih mudah minta tolong kepada guru di sekolah baru.',
      kunci='Bagian 1: wajah 1 senang, 2 sedih, 3 marah, 4 takut. Bagian 2 (jawaban umum, boleh berbeda): senang, sedih, takut atau kaget. Bagian 3: semua pilihan baik.',
      amati='Anak bisa menyebut perasaannya dengan kata, misalnya "Aku sedih karena ..."'),
 dict(code='S10', kind='SIAP SEKOLAH', title='Aku Bisa Sendiri', sub='Kemandirian: menyiapkan tas dan mengurus diri sendiri \u00b7 TK B', fn=p_s10,
      tips='Lembar ini bukan nilai. Bagian 2 membantu orang tua melihat kebiasaan yang masih perlu dilatih sebelum masuk SD. Latih satu kebiasaan setiap minggu, misalnya memakai sepatu sendiri sebelum berangkat.',
      kunci='Dicentang: ' + ', '.join(S10_NAMES[n] for n, b in S10_ITEMS if b) + '. Disilang: ' + ', '.join(S10_NAMES[n] for n, b in S10_ITEMS if not b) + '. Bagian 2 tidak ada jawaban benar atau salah.',
      amati='Anak menyiapkan isi tasnya sendiri dan mencoba dulu sebelum minta tolong.'),
]

# ================================================================ sampul, catatan orang tua, kunci, lembar bintang
KINDS = ('MEMBACA', 'MENULIS', 'BERHITUNG', 'SIAP SEKOLAH')

def build_cover(c):
    global T; T = THEMES['SIAP SEKOLAH']
    band = 310
    c.setFillColor(Color(0.97, 0.95, 1.0)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    for k, key in enumerate(KINDS):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / 4, H - band - 9, W / 4, 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', THEMES['SIAP SEKOLAH']['main'])
    text(c, M + 4, H - 120, 'Siap Masuk SD', 48, 'CB')
    text(c, M + 4, H - 152, 'Latihan kesiapan sekolah untuk anak TK B', 16, 'C', INK)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  usia 5-6 tahun  \u00b7  catatan orang tua', 14, 'CB', MUTED)
    icon(c, 'matahari', W - M - 70, H - 80, 80)
    face(c, W - M - 150, H - 170, 30, 'senang')
    T = THEMES['BERHITUNG']; clock(c, W - M - 62, H - 175, 34, 7)
    T = THEMES['SIAP SEKOLAH']
    for (nm, x, yy, s) in [('buku', M + 60, H - 255, 54), ('pensil', M + 140, H - 255, 56), ('botol', M + 220, H - 255, 54),
                           ('bekal', M + 305, H - 258, 60), ('topi', M + 390, H - 255, 56), ('bintang', W - M - 60, H - 250, 46)]:
        icon2(c, nm, x, yy, s)
    y = H - band - 40
    text(c, M, y, 'Isi seri', 15, 'CB'); y -= 12
    colx = [M, W / 2 + 6]
    for i, s in enumerate(SHEETS):
        th = THEMES[s['kind']]
        cx = colx[0 if i < 5 else 1]; yy = y - 22 - (i % 5) * 42
        c.setFillColor(th['main']); c.roundRect(cx, yy - 12, 46, 28, 6, stroke=0, fill=1)
        text(c, cx + 23, yy - 4, s['code'], 13, 'CB', white, 'c')
        text(c, cx + 56, yy + 3, s['title'], 12.5, 'CB')
        text(c, cx + 56, yy - 10, s['kind'].capitalize(), 9.5, 'C', th['main'])
    y = y - 22 - 5 * 42 + 4
    bh = 96
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Bukan tes masuk SD</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, 'Menurut Permendikdasmen Nomor 3 Tahun 2025 tentang Sistem Penerimaan Murid Baru (SPMB), masuk kelas 1 SD '
            '<b>tidak boleh memakai tes membaca, menulis, berhitung, atau tes lain</b>. Lembar ini untuk melatih kesiapan anak '
            'sambil bermain: mandiri, mengikuti petunjuk, mengenal perasaan, otot tangan, juga sedikit calistung. Baca catatan orang tua di halaman berikutnya.',
         M + 14, y - 32, W - 2 * M - 28, sty(11, 14.5))
    footer(c, 'Sampul')

def build_ortu(c):
    global T; T = THEMES['SIAP SEKOLAH']
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'CATATAN UNTUK ORANG TUA', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 66, 'Catatan untuk Orang Tua', 27, 'CB')
    text(c, M, H - 86, 'Yang perlu diketahui sebelum anak masuk kelas 1 SD', 12, 'C', MUTED)
    y = H - 110
    st = sty(11.2, 15)
    blocks = [
     ('Tidak ada tes calistung untuk masuk SD',
      'Permendikdasmen Nomor 3 Tahun 2025 tentang Sistem Penerimaan Murid Baru (SPMB) menyatakan bahwa penerimaan murid baru kelas 1 SD '
      'tidak boleh memakai tes membaca, menulis, berhitung, atau bentuk tes lain. Jadi anak tidak wajib sudah lancar calistung. '
      'Di kelas awal SD, guru masih akan mengajarkan membaca, menulis, dan berhitung dari dasar.'),
     ('Syarat usia masuk SD',
      '&#8226; Anak berusia <b>7 tahun</b> pada 1 Juli tahun masuk sekolah diprioritaskan.<br/>'
      '&#8226; Anak berusia <b>paling rendah 6 tahun</b> pada 1 Juli boleh mendaftar.<br/>'
      '&#8226; Anak berusia <b>paling rendah 5 tahun 6 bulan</b> pada 1 Juli boleh mendaftar jika punya kecerdasan atau bakat istimewa dan '
      'kesiapan psikis, dengan rekomendasi tertulis dari psikolog profesional. Jika tidak ada psikolog, rekomendasi dari dewan guru SD yang dituju.'),
     ('Kesiapan sekolah lebih dari calistung',
      'Anak yang siap sekolah biasanya bisa mengurus diri sendiri (S10), mengikuti petunjuk guru (S5), menyebut dan menenangkan perasaannya (S9), '
      'memakai otot tangan untuk memegang pensil dan gunting (S1, S6), serta mengenal bentuk, posisi, angka, hari, dan jam (S2, S3, S4, S8). '
      'Lembar baca (S7) adalah pengenalan, bukan target.'),
     ('Cara memakai lembar ini',
      '1. Satu lembar sekali duduk, cukup 10-15 menit. Berhenti saat anak mulai bosan.<br/>'
      '2. Bacakan perintahnya, lalu biarkan anak mencoba sendiri dulu. Kotak kuning di bawah setiap lembar berisi tips.<br/>'
      '3. Siapkan pensil, krayon, dan gunting anak yang ujungnya tumpul.<br/>'
      '4. Kunci dan tanda "sudah bisa" ada di halaman akhir. Selesai satu lembar, warnai bintang di Lembar Bintang.'),
    ]
    for head, body in blocks:
        c.setFillColor(T['main']); c.roundRect(M, y - 4, 5, -20, 2, stroke=0, fill=1)
        text(c, M + 14, y - 18, head, 14.5, 'CB')
        y = para(c, body, M + 14, y - 28, W - 2 * M - 14, st) - 16
    h = 62
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.setStrokeColor(Color(0.98, 0.80, 0.35)); c.setLineWidth(1)
    c.roundRect(M, y - h, W - 2 * M, h, 7, stroke=1, fill=1)
    para(c, '<b>Cek aturan di daerah Anda.</b> Jadwal pendaftaran, jalur, dan syarat teknis SPMB diumumkan oleh dinas pendidikan '
            'kabupaten atau kota masing-masing, biasanya beberapa bulan sebelum tahun ajaran baru. Ringkasan aturan di halaman ini '
            'disusun per Desember 2026.', M + 12, y - 9, W - 2 * M - 24, sty(10.6, 14))
    if y - h < M + 24: print('ORTU OVERFLOW', y - h, file=sys.stderr)
    footer(c, 'Catatan orang tua')

def build_kunci(c):
    global T; T = THEMES['BERHITUNG']
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN ORANG TUA', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Kunci dan Panduan Orang Tua', 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, dan tanda bahwa anak sudah bisa.', 11, 'C', MUTED)
    y = H - 100
    st = sty(10.1, 13)
    for s in SHEETS:
        th = THEMES[s['kind']]
        body = f"<b>{s['title']}.</b> <b>Kunci:</b> {s['kunci']}<br/><b>Sudah bisa jika:</b> {s['amati']}"
        h = para_h(body, W - 2 * M - 62, st)
        c.setFillColor(th['main']); c.roundRect(M, y - 22, 46, 22, 5, stroke=0, fill=1)
        text(c, M + 23, y - 15.5, s['code'], 11.5, 'CB', white, 'c')
        para(c, body, M + 58, y + 1, W - 2 * M - 62, st)
        y -= max(h, 24) + 8
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(M + 58, y + 4, W - M, y + 4)
    if y < M + 24: print('KUNCI OVERFLOW', y, file=sys.stderr)
    footer(c, 'Kunci dan panduan')

def build_bintang(c):
    global T; T = THEMES['SIAP SEKOLAH']
    c.setFillColor(Color(0.85, 0.65, 0.1)); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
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
        c.setStrokeColor(Color(0.85, 0.65, 0.1)); c.setLineWidth(1.6); c.setFillColor(white)
        pts = star_pts(x + cw / 2, yt - 112, 38, 16)
        p = c.beginPath(); p.moveTo(*pts[0])
        for qq in pts[1:]: p.lineTo(*qq)
        p.close(); c.drawPath(p, stroke=1, fill=1)
        text(c, x + 8, yt - ch + 14, 'Tgl', 9.5, 'C', MUTED)
        c.setDash(1, 2); c.setStrokeColor(MUTED); c.setLineWidth(0.6); c.line(x + 26, yt - ch + 12, x + cw - 8, yt - ch + 12); c.setDash()
    y = y - 2 * (ch + gap) - 6
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.roundRect(M, y - 70, W - 2 * M, 70, 8, stroke=0, fill=1)
    icon(c, 'bintang', M + 40, y - 35, 46)
    para(c, '<b>Hebat!</b> Kamu sudah berlatih untuk masuk SD. Seri lain ada di deswara.id/worksheet.',
         M + 76, y - 18, W - 2 * M - 92, sty(13, 17))
    y -= 86
    st = sty(11, 14.5)
    c.setFillColor(THEMES['SIAP SEKOLAH']['tint']); c.setStrokeColor(THEMES['SIAP SEKOLAH']['mid']); c.roundRect(M, y - 58, W - 2 * M, 58, 7, stroke=1, fill=1)
    para(c, '<b>Punya bimbel atau kelas persiapan SD?</b> Catat kehadiran dan perkembangan anak, kirim laporan ke orang tua, dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.',
         M + 12, y - 10, W - 2 * M - 24, st)
    footer(c, 'Lembar bintang')

def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

def make(path, pages, title):
    c = canvas.Canvas(path, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in pages:
        p(c); c.showPage()
    c.save()

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    pages = [build_cover, build_ortu] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci, build_bintang]
    make(os.path.join(out, 'Siap-Masuk-SD-lengkap.pdf'), pages, 'Siap Masuk SD - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-').replace('?', '')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Siap Masuk SD - deswara.id')
    make(os.path.join(out, 'Catatan-Orang-Tua.pdf'), [build_ortu], 'Catatan Orang Tua - Siap Masuk SD - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - Siap Masuk SD - deswara.id')
    make(os.path.join(out, 'Lembar-Bintang.pdf'), [build_bintang], 'Lembar Bintang - Siap Masuk SD - deswara.id')
    print('ok')
