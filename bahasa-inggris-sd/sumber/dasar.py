# -*- coding: utf-8 -*-
# Dasar gambar dan kerangka halaman, disalin dari calistung-tk-2/sumber/gen.py (baris 1-653) agar seri ini berdiri sendiri.
# deswara.id/worksheet: Calistung TK seri 2 (C11-C20, usia 5-6 tahun). Kerangka dan gambar dasar dari seri 1.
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
SERIES = 'CALISTUNG TK/PAUD'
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


def big_letter(c, cx, cy, s, size=34, color=INK, box=True):
    if box:
        c.setFillColor(T['tint']); c.setStrokeColor(T['main']); c.setLineWidth(1.6)
        c.roundRect(cx - 26, cy - 26, 52, 52, 10, stroke=1, fill=1)
    text(c, cx, cy - size * 0.3, s, size, 'CB', color, 'c')

def tick_box(c, x, y, s=16):
    c.setStrokeColor(T['main']); c.setLineWidth(1.5); c.setFillColor(white); c.roundRect(x, y, s, s, 3, stroke=1, fill=1)

def syl(c, x, cy, s, col):
    w = pdfmetrics.stringWidth(s, 'CB', 24) + 18
    c.setFillColor(col); c.setStrokeColor(T['main']); c.setLineWidth(1.2); c.roundRect(x, cy - 18, w, 36, 8, stroke=1, fill=1)
    text(c, x + w / 2, cy - 8, s, 24, 'CB', INK, 'c')
    return w


# ================================================================ seri 2: gambar baru
SERIES = 'CALISTUNG TK SERI 2'
DRED = Color(0.72, 0.16, 0.14); MEAT = Color(0.55, 0.30, 0.14); DGRAY = Color(0.30, 0.32, 0.35)
MILKGL = Color(0.86, 0.94, 1.0)

def path(c, pts, fill, close=True, stroke=1):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p, stroke=stroke, fill=1 if fill is not None else 0)

def pic(c, name, cx, cy, s, col=None):
    """gambar baru seri 2; nama lain diteruskan ke icon() seri 1"""
    u = s / 2.0
    X = lambda a: cx + a * u
    Y = lambda b: cy + b * u
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(max(0.9, s / 42.0)); c.setLineJoin(1); c.setLineCap(1)
    lw = c._lineWidth
    if name == 'dasi':
        path(c, [(X(-0.2), Y(0.88)), (X(-0.62), Y(0.98)), (X(-0.4), Y(0.5))], white)
        path(c, [(X(0.2), Y(0.88)), (X(0.62), Y(0.98)), (X(0.4), Y(0.5))], white)
        body = [(X(-0.13), Y(0.62)), (X(0.13), Y(0.62)), (X(0.32), Y(-0.52)), (X(0), Y(-0.94)), (X(-0.32), Y(-0.52))]
        path(c, body, col or BLUE)
        c.saveState(); p = c.beginPath(); p.moveTo(*body[0])
        for q in body[1:]: p.lineTo(*q)
        p.close(); c.clipPath(p, stroke=0, fill=0)
        c.setStrokeColor(YELLOW); c.setLineWidth(u * 0.1)
        for k in range(-3, 4): c.line(X(-0.5), Y(0.1 + k * 0.32), X(0.5), Y(0.45 + k * 0.32))
        c.restoreState()
        path(c, body, None)
        path(c, [(X(-0.2), Y(0.9)), (X(0.2), Y(0.9)), (X(0.13), Y(0.6)), (X(-0.13), Y(0.6))], DRED if not col else col)
    elif name == 'kue':
        c.setFillColor(Color(0.88, 0.90, 0.93)); c.ellipse(X(-0.95), Y(-0.98), X(0.95), Y(-0.72), stroke=1, fill=1)
        c.setFillColor(TAN); c.rect(X(-0.72), Y(-0.85), 1.44 * u, 0.5 * u, stroke=1, fill=1)
        c.setFillColor(white); c.rect(X(-0.72), Y(-0.35), 1.44 * u, 0.12 * u, stroke=1, fill=1)
        c.setFillColor(col or PINK); c.rect(X(-0.72), Y(-0.23), 1.44 * u, 0.5 * u, stroke=1, fill=1)
        drip = [(X(-0.74), Y(0.3))]
        for k in range(7):
            x0 = -0.74 + k * 0.211
            drip += [(X(x0 + 0.05), Y(0.12)), (X(x0 + 0.105), Y(0.05)), (X(x0 + 0.16), Y(0.12)), (X(x0 + 0.211), Y(0.3))]
        path(c, drip + [(X(0.74), Y(0.36)), (X(-0.74), Y(0.36))], white)
        c.setStrokeColor(DGREEN); c.line(X(0.02), Y(0.6), X(0.14), Y(0.85)); c.setStrokeColor(INK)
        c.setFillColor(RED); c.circle(X(0), Y(0.52), 0.16 * u, stroke=1, fill=1)
    elif name == 'labu':
        o = col or ORANGE
        c.setFillColor(o)
        c.ellipse(X(-0.92), Y(-0.75), X(0.05), Y(0.45), stroke=1, fill=1)
        c.ellipse(X(-0.05), Y(-0.75), X(0.92), Y(0.45), stroke=1, fill=1)
        c.ellipse(X(-0.45), Y(-0.8), X(0.45), Y(0.5), stroke=1, fill=1)
        c.setFillColor(BROWN); c.rect(X(-0.07), Y(0.45), 0.16 * u, 0.35 * u, stroke=1, fill=1)
        c.saveState(); c.translate(X(0.3), Y(0.62)); c.rotate(20)
        c.setFillColor(GREEN); c.ellipse(-0.26 * u, -0.1 * u, 0.26 * u, 0.1 * u, stroke=1, fill=1); c.restoreState()
    elif name == 'tomat':
        c.setFillColor(col or RED); c.ellipse(X(-0.82), Y(-0.85), X(0.82), Y(0.55), stroke=1, fill=1)
        c.setFillColor(white); c.ellipse(X(-0.55), Y(-0.05), X(-0.35), Y(0.25), stroke=0, fill=1)
        poly(c, star_pts(X(0), Y(0.52), 0.42 * u, 0.15 * u, 5, 90), GREEN)
        c.setStrokeColor(DGREEN); c.setLineWidth(lw * 2); c.line(X(0), Y(0.55), X(0.06), Y(0.85))
    elif name == 'meja':
        c.setFillColor(BROWN)
        for lx in (-0.78, 0.62): c.rect(X(lx), Y(-0.92), 0.16 * u, 0.98 * u, stroke=1, fill=1)
        c.setFillColor(TAN); c.rect(X(-0.66), Y(-0.05), 1.32 * u, 0.2 * u, stroke=1, fill=1)
        c.setFillColor(col or TAN); c.rect(X(-0.95), Y(0.12), 1.9 * u, 0.2 * u, stroke=1, fill=1)
        # vas bunga kecil di atas meja
        c.setFillColor(LBLUE); c.rect(X(-0.12), Y(0.32), 0.24 * u, 0.32 * u, stroke=1, fill=1)
        c.setFillColor(PINK); c.circle(X(0), Y(0.76), 0.13 * u, stroke=1, fill=1)
    elif name == 'nanas':
        for a, h in ((-0.5, 0.85), (-0.25, 0.98), (0, 1.0), (0.25, 0.98), (0.5, 0.85)):
            path(c, [(X(-0.12), Y(0.25)), (X(a), Y(h)), (X(0.12), Y(0.25))], GREEN)
        body = (X(-0.52), Y(-0.95), X(0.52), Y(0.35))
        c.setFillColor(col or Color(0.98, 0.75, 0.2)); c.ellipse(*body, stroke=1, fill=1)
        c.saveState(); p = c.beginPath(); p.ellipse(body[0], body[1], body[2] - body[0], body[3] - body[1]); c.clipPath(p, stroke=0, fill=0)
        c.setStrokeColor(Color(0.75, 0.50, 0.10)); c.setLineWidth(lw)
        for k in range(-4, 5):
            c.line(X(-0.6 + k * 0.28), Y(-1.0), X(0.6 + k * 0.28), Y(0.4))
            c.line(X(0.6 + k * 0.28), Y(-1.0), X(-0.6 + k * 0.28), Y(0.4))
        c.restoreState()
        c.ellipse(*body, stroke=1, fill=0)
    elif name == 'pisang':
        p = c.beginPath(); p.moveTo(X(-0.72), Y(0.55))
        p.curveTo(X(-0.85), Y(-0.7), X(0.5), Y(-0.95), X(0.95), Y(-0.1))
        p.curveTo(X(0.5), Y(-0.25), X(-0.2), Y(-0.2), X(-0.42), Y(0.62))
        p.close(); c.setFillColor(col or YELLOW); c.drawPath(p, stroke=1, fill=1)
        c.setStrokeColor(Color(0.85, 0.65, 0.1)); c.setLineWidth(lw)
        p = c.beginPath(); p.moveTo(X(-0.57), Y(0.4)); p.curveTo(X(-0.6), Y(-0.4), X(0.3), Y(-0.62), X(0.82), Y(-0.14)); c.drawPath(p, stroke=1, fill=0)
        c.setStrokeColor(INK)
        c.setFillColor(BROWN); c.rect(X(-0.66), Y(0.55), 0.2 * u, 0.28 * u, stroke=1, fill=1)
        c.setFillColor(BROWN); c.circle(X(0.93), Y(-0.1), 0.07 * u, stroke=0, fill=1)
    elif name == 'roda':
        c.setFillColor(DGRAY); c.circle(cx, cy, 0.9 * u, stroke=1, fill=1)
        c.setFillColor(col or GRAY); c.circle(cx, cy, 0.58 * u, stroke=1, fill=1)
        c.setStrokeColor(white); c.setLineWidth(lw * 1.6)
        for k in range(6):
            a = math.radians(k * 60 + 15)
            c.line(cx + 0.16 * u * math.cos(a), cy + 0.16 * u * math.sin(a), cx + 0.52 * u * math.cos(a), cy + 0.52 * u * math.sin(a))
        c.setStrokeColor(INK); c.setLineWidth(lw)
        c.setFillColor(RED); c.circle(cx, cy, 0.16 * u, stroke=1, fill=1)
        c.setStrokeColor(Color(0.5, 0.52, 0.55)); c.setDash(2, 3)
        c.circle(cx, cy, 0.76 * u, stroke=1, fill=0); c.setDash()
    elif name == 'sate':
        c.setFillColor(Color(0.88, 0.90, 0.93)); c.ellipse(X(-0.98), Y(-0.98), X(0.98), Y(-0.62), stroke=1, fill=1)
        for off in (-0.3, 0.22):
            c.saveState(); c.translate(X(off), Y(-0.05)); c.rotate(32)
            c.setStrokeColor(BROWN); c.setLineWidth(lw * 1.8); c.line(-0.95 * u, 0, 0.95 * u, 0)
            c.setStrokeColor(INK); c.setLineWidth(lw)
            for k in range(4):
                c.setFillColor(MEAT); c.roundRect(-0.62 * u + k * 0.33 * u, -0.14 * u, 0.28 * u, 0.28 * u, 0.06 * u, stroke=1, fill=1)
            c.restoreState()
    elif name == 'kopi':
        c.setFillColor(Color(0.88, 0.90, 0.93)); c.ellipse(X(-0.95), Y(-0.95), X(0.8), Y(-0.65), stroke=1, fill=1)
        c.setLineWidth(lw * 2.2); c.setStrokeColor(INK); c.arc(X(0.28), Y(-0.45), X(0.88), Y(0.25), -90, 180)
        c.setStrokeColor(col or RED); c.setLineWidth(lw * 0.9); c.arc(X(0.28), Y(-0.45), X(0.88), Y(0.25), -90, 180)
        c.setStrokeColor(INK); c.setLineWidth(lw)
        p = c.beginPath(); p.moveTo(X(-0.7), Y(0.35)); p.lineTo(X(0.5), Y(0.35))
        p.curveTo(X(0.5), Y(-0.5), X(0.3), Y(-0.78), X(-0.1), Y(-0.78))
        p.curveTo(X(-0.5), Y(-0.78), X(-0.7), Y(-0.5), X(-0.7), Y(0.35)); p.close()
        c.setFillColor(col or RED); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(MEAT); c.ellipse(X(-0.7), Y(0.25), X(0.5), Y(0.45), stroke=1, fill=1)
        c.setStrokeColor(GRAY); c.setLineWidth(lw * 1.3)
        for sx in (-0.3, 0.1):
            p = c.beginPath(); p.moveTo(X(sx), Y(0.55)); p.curveTo(X(sx + 0.15), Y(0.68), X(sx - 0.12), Y(0.8), X(sx + 0.03), Y(0.95)); c.drawPath(p, stroke=1, fill=0)
    elif name == 'gigi':
        p = c.beginPath(); p.moveTo(X(-0.62), Y(0.35))
        p.curveTo(X(-0.75), Y(0.95), X(-0.2), Y(0.98), X(0), Y(0.75))
        p.curveTo(X(0.2), Y(0.98), X(0.75), Y(0.95), X(0.62), Y(0.35))
        p.curveTo(X(0.55), Y(-0.05), X(0.5), Y(-0.6), X(0.38), Y(-0.85))
        p.curveTo(X(0.3), Y(-0.98), X(0.18), Y(-0.85), X(0.15), Y(-0.6))
        p.curveTo(X(0.12), Y(-0.35), X(-0.12), Y(-0.35), X(-0.15), Y(-0.6))
        p.curveTo(X(-0.18), Y(-0.85), X(-0.3), Y(-0.98), X(-0.38), Y(-0.85))
        p.curveTo(X(-0.5), Y(-0.6), X(-0.55), Y(-0.05), X(-0.62), Y(0.35)); p.close()
        c.setFillColor(white); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(LBLUE); c.ellipse(X(-0.45), Y(0.35), X(-0.25), Y(0.7), stroke=0, fill=1)
        poly(c, star_pts(X(0.6), Y(0.78), 0.2 * u, 0.07 * u, 4, 90), YELLOW, stroke=False)
    elif name == 'kado':
        c.setFillColor(col or RED); c.rect(X(-0.68), Y(-0.9), 1.36 * u, 1.05 * u, stroke=1, fill=1)
        c.setFillColor(YELLOW); c.rect(X(-0.11), Y(-0.9), 0.22 * u, 1.05 * u, stroke=1, fill=1)
        c.setFillColor(col or RED); c.rect(X(-0.8), Y(0.15), 1.6 * u, 0.32 * u, stroke=1, fill=1)
        c.setFillColor(YELLOW); c.rect(X(-0.11), Y(0.15), 0.22 * u, 0.32 * u, stroke=1, fill=1)
        for sgn in (-1, 1):
            c.saveState(); c.translate(X(sgn * 0.26), Y(0.66)); c.rotate(sgn * -25)
            c.setFillColor(YELLOW); c.ellipse(-0.27 * u, -0.15 * u, 0.27 * u, 0.15 * u, stroke=1, fill=1); c.restoreState()
        c.setFillColor(ORANGE); c.circle(X(0), Y(0.55), 0.1 * u, stroke=1, fill=1)
    elif name == 'palu':
        c.translate(cx, cy); c.rotate(-35)
        c.setFillColor(TAN); c.roundRect(-0.09 * u, -0.98 * u, 0.18 * u, 1.45 * u, 0.06 * u, stroke=1, fill=1)
        c.setFillColor(col or GRAY); c.rect(-0.58 * u, 0.42 * u, 1.0 * u, 0.36 * u, stroke=1, fill=1)
        path(c, [(0.42 * u, 0.42 * u), (0.42 * u, 0.78 * u), (0.72 * u, 0.86 * u), (0.62 * u, 0.6 * u)], col or GRAY)
    elif name == 'pita':
        k = col or PINK
        path(c, [(X(-0.06), Y(0.05)), (X(-0.5), Y(-0.9)), (X(-0.3), Y(-0.78)), (X(-0.16), Y(-0.95)), (X(0.0), Y(0.02))], k)
        path(c, [(X(0.06), Y(0.05)), (X(0.5), Y(-0.9)), (X(0.3), Y(-0.78)), (X(0.16), Y(-0.95)), (X(0.0), Y(0.02))], k)
        for sgn in (-1, 1):
            c.saveState(); c.translate(X(sgn * 0.45), Y(0.28)); c.rotate(sgn * 22)
            c.setFillColor(k); c.ellipse(-0.45 * u, -0.3 * u, 0.45 * u, 0.3 * u, stroke=1, fill=1)
            c.setFillColor(white); c.ellipse(-0.18 * u, -0.08 * u, 0.15 * u, 0.1 * u, stroke=0, fill=1)
            c.restoreState()
        c.setFillColor(k); c.roundRect(X(-0.17), Y(0.08), 0.34 * u, 0.42 * u, 0.08 * u, stroke=1, fill=1)
    elif name == 'dadu':
        c.setFillColor(col or white); c.roundRect(X(-0.75), Y(-0.75), 1.5 * u, 1.5 * u, 0.25 * u, stroke=1, fill=1)
        c.setFillColor(INK)
        for (a, b) in ((-0.38, 0.38), (0.38, 0.38), (0, 0), (-0.38, -0.38), (0.38, -0.38)):
            c.circle(X(a), Y(b), 0.13 * u, stroke=0, fill=1)
    elif name == 'susu':
        glass = [(X(-0.52), Y(0.9)), (X(0.52), Y(0.9)), (X(0.4), Y(-0.9)), (X(-0.4), Y(-0.9))]
        path(c, glass, MILKGL)
        path(c, [(X(-0.48), Y(0.42)), (X(0.48), Y(0.42)), (X(0.4), Y(-0.9)), (X(-0.4), Y(-0.9))], white)
        c.setStrokeColor(LBLUE); c.setLineWidth(lw * 2); c.line(X(-0.3), Y(0.7), X(-0.25), Y(-0.6))
        c.setStrokeColor(INK); c.setLineWidth(lw)
        path(c, glass, None)
        c.setFillColor(LBLUE); c.roundRect(X(-0.28), Y(-0.35), 0.56 * u, 0.36 * u, 0.06 * u, stroke=1, fill=1)
    elif name == 'paku':
        c.translate(cx, cy); c.rotate(-30)
        g = col or GRAY
        path(c, [(-0.09 * u, 0.62 * u), (0.09 * u, 0.62 * u), (0.09 * u, -0.6 * u), (0, -0.98 * u), (-0.09 * u, -0.6 * u)], g)
        c.setFillColor(g); c.roundRect(-0.38 * u, 0.62 * u, 0.76 * u, 0.2 * u, 0.06 * u, stroke=1, fill=1)
        c.setStrokeColor(white); c.setLineWidth(lw * 1.2); c.line(-0.03 * u, 0.5 * u, -0.03 * u, -0.5 * u)
    else:
        c.restoreState(); icon(c, name, cx, cy, s, col); return
    c.restoreState()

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

def answer_box(c, x, y, w=40, h=40):
    c.setStrokeColor(T['main']); c.setLineWidth(1.6); c.setFillColor(white); c.setDash(4, 3)
    c.roundRect(x, y, w, h, 7, stroke=1, fill=1); c.setDash()

def circle_opt(c, cx, cy, s, r=19, size=25):
    c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(T['tint']); c.circle(cx, cy, r, stroke=1, fill=1)
    text(c, cx, cy - size * 0.33, s, size, 'CB', INK, 'c')

def word_opt(c, cx, cy, s, size=20):
    w = pdfmetrics.stringWidth(s, 'CB', size) + 16
    c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(T['tint']); c.roundRect(cx - w / 2, cy - 15, w, 30, 15, stroke=1, fill=1)
    text(c, cx, cy - size * 0.33, s, size, 'CB', INK, 'c')
    return w

def tick_sym(c, cx, cy, ok, r=15):
    c.saveState(); c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(white); c.circle(cx, cy, r, stroke=1, fill=1)
    c.setLineCap(1); c.setLineJoin(1); c.setLineWidth(3)
    if ok:
        c.setStrokeColor(GREEN); p = c.beginPath(); p.moveTo(cx - 7, cy); p.lineTo(cx - 2, cy - 6); p.lineTo(cx + 8, cy + 7); c.drawPath(p, stroke=1, fill=0)
    else:
        c.setStrokeColor(RED); c.line(cx - 6, cy - 6, cx + 6, cy + 6); c.line(cx - 6, cy + 6, cx + 6, cy - 6)
    c.restoreState()

