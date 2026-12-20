# -*- coding: utf-8 -*-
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

# ================================================================ huruf konsonan untuk ditebalkan (cetak kecil)
GLYPHS.update({
 'b': (0.98, [[(0.08, 2.0), (0.08, 0.0)], arc_pts(0.52, 0.5, 0.44, 0.5, 160, -200)]),
 'd': (0.98, [arc_pts(0.45, 0.5, 0.45, 0.5, 35, 395), [(0.92, 2.0), (0.92, 0.0)]]),
 'k': (0.86, [[(0.08, 2.0), (0.08, 0.0)], [(0.78, 1.0), (0.1, 0.42), (0.84, 0.0)]]),
 'l': (0.3, [[(0.15, 2.0), (0.15, 0.0)]]),
 't': (0.68, [[(0.26, 1.75), (0.26, 0.3)] + quad_pts((0.26, 0.3), (0.26, 0.0), (0.64, 0.04))[1:], [(0.0, 1.0), (0.62, 1.0)]]),
 'm': (1.04, [[(0.08, 1.0), (0.08, 0.0)], arc_pts(0.3, 0.6, 0.22, 0.38, 180, 0) + [(0.52, 0.0), (0.52, 0.6)] + arc_pts(0.74, 0.6, 0.22, 0.38, 180, 0) + [(0.96, 0.0)]]),
 'n': (0.86, [[(0.08, 1.0), (0.08, 0.0)], arc_pts(0.43, 0.6, 0.35, 0.38, 180, 0) + [(0.78, 0.0)]]),
 'p': (0.98, [[(0.08, 1.0), (0.08, -1.0)], arc_pts(0.52, 0.5, 0.44, 0.5, 160, -200)]),
 'r': (0.72, [[(0.08, 1.0), (0.08, 0.0)], arc_pts(0.4, 0.55, 0.32, 0.42, 180, 45)]),
 's': (0.86, [arc_pts(0.45, 0.75, 0.33, 0.25, 25, 270) + arc_pts(0.45, 0.25, 0.36, 0.25, 90, -155)]),
})

def write_rows(c, y, ybot, items, desc=False):
    avail = y - ybot - 4
    rh = avail / len(items)
    u = min(36, rh / (3.35 if desc else 2.6))
    for i, (ch, nm) in enumerate(items):
        base = y - i * rh - rh + u * (1.3 if desc else 0.45)
        pic(c, nm, M + 20, base + u + 10, 40)
        text(c, M + 20, base + u - 24, nm, 10, 'CB', T['main'], 'c')
        x = M + 50
        guide_lines(c, x - 4, W - M, base, u)
        if desc:
            c.saveState(); c.setStrokeColor(LINE); c.setLineWidth(0.8); c.setDash(3, 3); c.line(x - 4, base - u, W - M, base - u); c.restoreState()
        draw_glyph(c, ch, x + 6, base, u, 'solid', T['main'])
        cell = (glyph_w(ch) + 0.75) * u
        xx = x + 6 + cell + u * 0.4
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(xx - u * 0.35, base - (u if desc else 0) - 4, xx - u * 0.35, base + 2 * u + 4)
        while xx + glyph_w(ch) * u < W - M - 4:
            left = (W - M - xx) / cell
            draw_glyph(c, ch, xx, base, u, 'trace' if left > 2.6 else 'start')
            xx += cell

# ================================================================ data dan pemeriksaan kunci
C11 = [('b', 'balon'), ('d', 'dasi'), ('k', 'kue'), ('l', 'labu'), ('t', 'tomat')]
C13 = [('m', 'meja'), ('n', 'nanas'), ('p', 'pisang'), ('r', 'roda'), ('s', 'sate')]
for ch, nm in C11 + C13: assert nm[0] == ch

C12_L = ['A', 'B', 'D', 'K', 'M']; C12_R = ['k', 'a', 'm', 'd', 'b']
assert sorted(x.lower() for x in C12_L) == sorted(C12_R)
C12_B = [('R', ['n', 'r', 'p']), ('S', ['c', 'z', 's']), ('T', ['t', 'f', 'l']), ('G', ['q', 'g', 'j']), ('N', ['m', 'h', 'n']), ('P', ['p', 'b', 'q'])]
for up, opts in C12_B: assert opts.count(up.lower()) == 1

C14_T = [[k + v for v in 'aiueo'] for k in 'skld']
C14_B = [('sate', ['sa', 'ka', 'la']), ('kado', ['da', 'ka', 'sa']), ('labu', ['lu', 'la', 'le']),
         ('dadu', ['du', 'de', 'da']), ('kopi', ['ku', 'ko', 'ki']), ('susu', ['si', 'su', 'so'])]
def first_syl(w): return w[:2]
for w, opts in C14_B: assert opts.count(first_syl(w)) == 1

C15 = [('dasi', ['si', 'da']), ('meja', ['ja', 'me']), ('palu', ['lu', 'pa']), ('pita', ['ta', 'pi']), ('roda', ['da', 'ro']), ('paku', ['ku', 'pa'])]
for w, parts in C15: assert len(w) == 4 and sorted(parts) == sorted([w[:2], w[2:]])

C16_A = [('kopi', ['kue', 'kado', 'kopi']), ('gigi', ['gigi', 'dadu', 'sate']), ('labu', ['tomat', 'labu', 'nanas']), ('dasi', ['pita', 'topi', 'dasi'])]
for w, opts in C16_A: assert opts.count(w) == 1
C16_B = [('kado', 'kado'), ('palu', 'paku'), ('meja', 'meja'), ('pita', 'peta')]

C17 = [('apel', 2, 3), ('bunga', 4, 2), ('balon', 3, 4), ('ikan', 5, 3), ('bintang', 6, 3), ('tomat', 5, 5)]
C17_T = [(3, 3), (2, 8)]
for _, a, b in C17: assert a + b <= 10
for a, b in C17_T: assert a + b <= 10

C18 = [('apel', 4, 1), ('balon', 5, 1), ('ikan', 6, 4), ('bintang', 7, 2), ('bunga', 8, 1), ('tomat', 10, 4)]
C18_T = [('kue', 7, 3), ('lilin', 9, 6)]
for _, a, b in C18 + C18_T: assert 0 < b < a <= 10

C19_A = [(3, 5), (8, 6), (2, 9), (7, 4), (10, 1), (5, 6)]
C19_B = [(4, 7), (9, 2), (6, 3), (8, 10)]
C19_C = [[4, 1, 3, 2], [7, 5, 8, 6], [10, 7, 9, 8]]

KATA = ['nol', 'satu', 'dua', 'tiga', 'empat', 'lima', 'enam', 'tujuh', 'delapan', 'sembilan', 'sepuluh']
C20_A1 = ['dua', 'lima', 'satu', 'empat', 'tiga']
C20_A2 = ['sembilan', 'enam', 'sepuluh', 'tujuh', 'delapan']
assert sorted(C20_A1) == sorted(KATA[1:6]) and sorted(C20_A2) == sorted(KATA[6:11])
C20_B = [('bintang', 7, ['enam', 'tujuh', 'delapan']), ('apel', 4, ['lima', 'tiga', 'empat']),
         ('balon', 9, ['sembilan', 'delapan', 'sepuluh']), ('bunga', 6, ['tujuh', 'enam', 'lima'])]
for _, n, opts in C20_B: assert opts.count(KATA[n]) == 1
C20_C = ['tiga', 'delapan', 'lima', 'sepuluh']

BAL = [RED, BLUE, YELLOW, GREEN, PURPLE, ORANGE]

# ================================================================ isi lembar
def p_c11(c, sh, y, ybot):
    y = instr(c, y, 'Tebalkan huruf. Mulai dari titik hijau. Huruf b, d, k, l, dan t tinggi sampai garis paling atas.')
    write_rows(c, y, ybot, C11)

def p_c13(c, sh, y, ybot):
    y = instr(c, y, 'Tebalkan huruf. Mulai dari titik hijau. Kaki huruf p turun sampai garis putus-putus di bawah.')
    write_rows(c, y, ybot, C13, desc=True)

def p_c12(c, sh, y, ybot):
    y = instr(c, y, 'Tarik garis dari huruf besar ke pasangan huruf kecilnya.')
    rh = 47
    xl, xr = M + 70, W - M - 70
    for i in range(5):
        cy = y - rh / 2 - i * rh - 2
        for (bx, ch, dx) in ((xl, C12_L[i], 36), (xr, C12_R[i], -36)):
            c.setFillColor(T['tint']); c.setStrokeColor(T['main']); c.setLineWidth(1.6)
            c.roundRect(bx - 20, cy - 20, 40, 40, 8, stroke=1, fill=1)
            text(c, bx, cy - 10, ch, 30, 'CB', INK, 'c'); dot(c, bx + dx, cy)
    y -= 5 * rh + 8
    y = instr(c, y, 'Lihat huruf besarnya. Lingkari pasangan huruf kecilnya.')
    gap = 12
    bw = (W - 2 * M - gap) / 2
    bh = min(84, (y - ybot - 2 * gap - 4) / 3)
    for i, (up, opts) in enumerate(C12_B):
        r, q = divmod(i, 2)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        c.setFillColor(T['main']); c.roundRect(x + 12, yt - bh / 2 - 30, 60, 60, 12, stroke=0, fill=1)
        text(c, x + 42, yt - bh / 2 - 15, up, 42, 'CB', white, 'c')
        x0 = x + 84; span = (x + bw - 8 - x0) / 3
        for k, o in enumerate(opts):
            circle_opt(c, x0 + (k + 0.5) * span, yt - bh / 2, o, 22, 28)

def p_c14(c, sh, y, ybot):
    y = instr(c, y, 'Baca bersama, tunjuk satu per satu dari kiri ke kanan.')
    for r, row in enumerate(C14_T):
        cy = y - 22 - r * 44
        for k, s in enumerate(row):
            syl(c, M + 30 + k * 96, cy, s, T['tint'] if (k + r) % 2 == 0 else white)
    y = y - len(C14_T) * 44 - 6
    y = instr(c, y, 'Sebutkan nama gambar. Lingkari suku kata awalnya.')
    gap = 14
    bw = (W - 2 * M - gap) / 2
    bh = (y - ybot - 2 * gap - 4) / 3
    for i, (nm, opts) in enumerate(C14_B):
        r, q = divmod(i, 2)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        ps = min(70, bh - 22)
        pic(c, nm, x + 14 + ps / 2, yt - bh / 2, ps)
        x0 = x + 28 + ps; span = (x + bw - 10 - x0) / 3
        for k, o in enumerate(opts):
            circle_opt(c, x0 + (k + 0.5) * span, yt - bh / 2, o, 22, 24)

def p_c15(c, sh, y, ybot):
    y = instr(c, y, 'Susun suku kata menjadi nama gambar. Tulis katanya di kotak, satu huruf satu kotak.')
    rh = (y - ybot - 4) / len(C15)
    for i, (w, parts) in enumerate(C15):
        cy = y - rh / 2 - i * rh
        ps = min(62, rh - 16)
        card(c, M + 4, cy - rh / 2 + 6, ps + 18, rh - 12)
        pic(c, w, M + 13 + ps / 2, cy, ps)
        x = M + ps + 44
        for k, p in enumerate(parts):
            x += syl(c, x, cy, p, T['tint'] if k == 0 else white) + 10
        # panah
        ax = x + 10
        c.setStrokeColor(MUTED); c.setLineWidth(2); c.line(ax, cy, ax + 34, cy)
        path(c, [(ax + 40, cy), (ax + 31, cy + 6), (ax + 31, cy - 6)], MUTED, stroke=0)
        bx = W - M - 4 * 46 + 4
        for k in range(4):
            c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(1.4)
            c.roundRect(bx + k * 46, cy - 22, 40, 44, 6, stroke=1, fill=1)
            c.setStrokeColor(Color(0.93, 0.55, 0.55)); c.setLineWidth(0.8); c.line(bx + k * 46 + 5, cy - 12, bx + k * 46 + 35, cy - 12)

def p_c16(c, sh, y, ybot):
    y = instr(c, y, 'Baca katanya. Lingkari gambar yang cocok.')
    rh = 78
    for i, (w, opts) in enumerate(C16_A):
        cy = y - rh / 2 - i * rh
        c.setFillColor(T['tint']); c.setStrokeColor(T['main']); c.setLineWidth(1.4)
        c.roundRect(M + 6, cy - 24, 120, 48, 10, stroke=1, fill=1)
        text(c, M + 66, cy - 11, w, 32, 'CB', INK, 'c')
        for k, o in enumerate(opts):
            x = M + 170 + k * 118
            card(c, x, cy - rh / 2 + 6, 92, rh - 12)
            pic(c, o, x + 46, cy, rh - 26)
    y -= len(C16_A) * rh + 8
    y = instr(c, y, 'Gambar dan tulisannya cocok? Lingkari tanda centang kalau cocok, tanda silang kalau tidak.')
    gap = 12
    bw = (W - 2 * M - 3 * gap) / 4
    bh = y - ybot - 6
    for i, (nm, w) in enumerate(C16_B):
        x = M + i * (bw + gap)
        card(c, x, y - bh, bw, bh, white, T['mid'])
        ps = min(70, bh - 100)
        pic(c, nm, x + bw / 2, y - 12 - ps / 2, ps)
        text(c, x + bw / 2, y - 12 - ps - 30, w, 26, 'CB', INK, 'c')
        tick_sym(c, x + bw / 2 - 24, y - bh + 24, True)
        tick_sym(c, x + bw / 2 + 24, y - bh + 24, False)

def sum_card(c, x, yt, bw, bh, name, a, b, op):
    card(c, x, yt - bh, bw, bh, white, T['mid'])
    area_h = bh - 58
    if op == '+':
        gw = (bw - 50) / 2
        pic_group(c, name, a, x + 8, yt - 8 - area_h, gw, area_h, 3, 30, cols=BAL if name == 'balon' else None)
        text(c, x + bw / 2, yt - 8 - area_h / 2 - 9, '+', 26, 'CB', T['main'], 'c')
        pic_group(c, name, b, x + bw - 8 - gw, yt - 8 - area_h, gw, area_h, 3, 30, cols=BAL if name == 'balon' else None)
    else:
        pic_group(c, name, a, x + 10, yt - 8 - area_h, bw - 20, area_h, 5, 32, crossed=b if op == '-' else 0, cols=BAL if name == 'balon' else None)
    sym = '+' if op == '+' else '\u2212'
    s = f'{a} {sym} {b} ='
    sw = pdfmetrics.stringWidth(s, 'CB', 26)
    x0 = x + (bw - sw - 52) / 2
    text(c, x0, yt - bh + 16, s, 26, 'CB')
    answer_box(c, x0 + sw + 10, yt - bh + 8, 42, 38)

def p_c17(c, sh, y, ybot):
    y = instr(c, y, 'Hitung semua gambarnya. Tulis jumlahnya di kotak.')
    gap = 12
    bw = (W - 2 * M - gap) / 2
    bh = (y - ybot - 3 * gap - 64 - 46) / 3
    for i, (nm, a, b) in enumerate(C17):
        r, q = divmod(i, 2)
        sum_card(c, M + q * (bw + gap), y - r * (bh + gap), bw, bh, nm, a, b, '+')
    y -= 3 * (bh + gap)
    y = instr(c, y, 'Tantangan tanpa gambar. Boleh pakai jari!', 'Coba')
    for q, (a, b) in enumerate(C17_T):
        x = M + q * (bw + gap)
        card(c, x, y - 56, bw, 56, T['tint'], T['mid'])
        s = f'{a} + {b} ='; sw = pdfmetrics.stringWidth(s, 'CB', 28)
        x0 = x + (bw - sw - 52) / 2
        text(c, x0, y - 38, s, 28, 'CB'); answer_box(c, x0 + sw + 10, y - 48, 42, 40)

def p_c18(c, sh, y, ybot):
    y = instr(c, y, 'Gambar yang dicoret sudah pergi. Hitung yang tersisa, tulis di kotak.')
    gap = 12
    bw = (W - 2 * M - gap) / 2
    bh = (y - ybot - 3 * gap - 46 - 14) / 4
    for i, (nm, a, b) in enumerate(C18):
        r, q = divmod(i, 2)
        sum_card(c, M + q * (bw + gap), y - r * (bh + gap), bw, bh, nm, a, b, '-')
    y -= 3 * (bh + gap)
    y = instr(c, y, 'Sekarang kamu yang mencoret! Coret gambar sebanyak angka kedua, lalu hitung sisanya.', 'Coba')
    for q, (nm, a, b) in enumerate(C18_T):
        sum_card(c, M + q * (bw + gap), y, bw, bh, nm, a, b, '-x')

def num_dots(c, cx, cy, n, col):
    """bulatan bantu: 2 baris x 5"""
    for k in range(n):
        rr, qq = divmod(k, 5)
        c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(0.5)
        c.circle(cx - 24 + qq * 12, cy - rr * 11, 4.4, stroke=1, fill=1)

def p_c19(c, sh, y, ybot):
    y = instr(c, y, 'Lingkari angka yang <u>lebih besar</u>. Bulatan kecil boleh dihitung untuk membantu.')
    gap = 12
    bw = (W - 2 * M - 2 * gap) / 3; bh = 92
    for i, (a, b) in enumerate(C19_A):
        r, q = divmod(i, 3)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        for side, n in ((0, a), (1, b)):
            cx = x + bw * (0.27 + 0.46 * side)
            text(c, cx, yt - 50, str(n), 40, 'CB', INK, 'c')
            num_dots(c, cx, yt - bh + 22, n, ORANGE if side == 0 else BLUE)
    y -= 2 * (bh + gap)
    y = instr(c, y, 'Lingkari angka yang <u>lebih kecil</u>.')
    bw4 = (W - 2 * M - 3 * gap) / 4; bh4 = 64
    for i, (a, b) in enumerate(C19_B):
        x = M + i * (bw4 + gap)
        card(c, x, y - bh4, bw4, bh4, white, T['mid'])
        for side, n in ((0, a), (1, b)):
            text(c, x + bw4 * (0.28 + 0.44 * side), y - bh4 / 2 - 13, str(n), 38, 'CB', INK, 'c')
    y -= bh4 + gap
    y = instr(c, y, 'Urutkan angka dari yang <u>terkecil</u>. Tulis di kotak kosong.')
    rh = (y - ybot - 4) / len(C19_C)
    for i, nums in enumerate(C19_C):
        cy = y - rh / 2 - i * rh
        for k, n in enumerate(nums):
            number_bubble(c, M + 30 + k * 50, cy, str(n), 19, 20)
        ax = M + 30 + 4 * 50 - 10
        c.setStrokeColor(MUTED); c.setLineWidth(2); c.line(ax, cy, ax + 34, cy)
        path(c, [(ax + 40, cy), (ax + 31, cy + 6), (ax + 31, cy - 6)], MUTED, stroke=0)
        bx = W - M - 4 * 52 + 6
        for k in range(4):
            answer_box(c, bx + k * 52, cy - 21, 42, 42)

def p_c20(c, sh, y, ybot):
    y = instr(c, y, 'Baca bersama, lalu tarik garis dari angka ke kata yang cocok.')
    gap = 18
    bw = (W - 2 * M - gap) / 2; rh = 36
    for blk, (start, words) in enumerate(((1, C20_A1), (6, C20_A2))):
        x = M + blk * (bw + gap)
        c.setFillColor(T['tint']); c.roundRect(x, y - 5 * rh - 8, bw, 5 * rh + 8, 9, stroke=0, fill=1)
        for k in range(5):
            cy = y - rh / 2 - 4 - k * rh
            number_bubble(c, x + 26, cy, str(start + k), 16, 19)
            dot(c, x + 56, cy, 3.8)
            ww = pdfmetrics.stringWidth(words[k], 'CB', 18) + 20
            c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(1.2)
            c.roundRect(x + bw - 14 - ww, cy - 14, ww, 28, 8, stroke=1, fill=1)
            text(c, x + bw - 14 - ww / 2, cy - 6, words[k], 18, 'CB', INK, 'c')
            dot(c, x + bw - 26 - ww, cy, 3.8)
    y -= 5 * rh + 18
    y = instr(c, y, 'Hitung gambarnya. Lingkari kata bilangan yang tepat.')
    gap2 = 12
    cw = (W - 2 * M - gap2) / 2
    ch = (y - ybot - 92 - 2 * gap2) / 2
    for i, (nm, n, opts) in enumerate(C20_B):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap2); yt = y - r * (ch + gap2)
        card(c, x, yt - ch, cw, ch, white, T['mid'])
        area_h = ch - 50
        pic_group(c, nm, n, x + 10, yt - 6 - area_h, cw - 20, area_h, 5, 34, cols=BAL if nm == 'balon' else None)
        span = (cw - 16) / 3
        for k, o in enumerate(opts):
            word_opt(c, x + 8 + (k + 0.5) * span, yt - ch + 22, o, 15)
    y -= 2 * (ch + gap2)
    y = instr(c, y, 'Tulis angkanya di kotak.', 'Coba')
    span = (W - 2 * M) / 4
    for k, w in enumerate(C20_C):
        x = M + k * span
        tw = pdfmetrics.stringWidth(w, 'CB', 20)
        x0 = x + (span - tw - 56) / 2
        text(c, x0, y - 26, w, 20, 'CB'); text(c, x0 + tw + 6, y - 26, '=', 20, 'CB', MUTED)
        answer_box(c, x0 + tw + 22, y - 36, 34, 34)

# ================================================================ data lembar
SHEETS = [
 dict(code='C11', kind='MENULIS', title='Menebalkan b d k l t', sub='Menulis huruf konsonan yang tinggi mengikuti arah yang benar \u00b7 usia 5-6 tahun', fn=p_c11,
      tips='Nama gambarnya: balon, dasi, kue, labu, tomat. Sebut nama gambar dan bunyi awalnya dulu, "b-b-balon". Huruf b dan d sering tertukar: b dimulai dari garis tegak, d dimulai dari bulatan seperti huruf a.',
      kunci='Tidak ada jawaban benar atau salah. Huruf b, d, k, l, dan t ditulis dari atas ke bawah; bulatan b dan d menempel pada garis tegaknya.',
      amati='Anak mulai dari titik hijau, garis tegaknya sampai garis paling atas, dan b tidak tertukar dengan d.'),
 dict(code='C12', kind='MEMBACA', title='Huruf Besar dan Kecil', sub='Mengenal pasangan huruf kapital dan huruf kecil \u00b7 usia 5-6 tahun', fn=p_c12,
      tips='Huruf besar dipakai di awal nama, misalnya Adi dan Bima. Tunjukkan nama anak sendiri: huruf pertamanya besar. Kalau anak bingung, sebutkan bunyinya; huruf besar dan kecil yang berpasangan bunyinya sama.',
      kunci='A dengan a, B dengan b, D dengan d, K dengan k, M dengan m. Lingkari: R r, S s, T t, G g, N n, P p.',
      amati='Anak menemukan pasangan tanpa menebak, termasuk B dengan b dan D dengan d yang mirip.'),
 dict(code='C13', kind='MENULIS', title='Menebalkan m n p r s', sub='Menulis huruf konsonan berlengkung dan berkaki \u00b7 usia 5-6 tahun', fn=p_c13,
      tips='Nama gambarnya: meja, nanas, pisang, roda, sate. Huruf m dan n dimulai dengan garis tegak, lalu naik dan membuat lengkung. Kaki huruf p turun melewati garis merah. Huruf s dimulai dari atas kanan.',
      kunci='Tidak ada jawaban benar atau salah. Huruf m punya dua lengkung, n satu lengkung, dan kaki p turun sampai garis putus-putus di bawah.',
      amati='Anak membuat lengkung m dan n tanpa mengangkat pensil, dan huruf s tidak terbalik.'),
 dict(code='C14', kind='MEMBACA', title='Suku Kata Baru', sub='Membaca suku kata sa, ka, la, da dan mengenal suku kata awal \u00b7 usia 5-6 tahun (TK B)', fn=p_c14,
      tips='Baca satu baris setiap hari, tidak perlu sekaligus. Nama gambarnya: sate, kado, labu, dadu, kopi, susu. Ucapkan pelan dengan tepukan, "sa-te", lalu tanya: tepukan pertama bunyinya apa?',
      kunci='sate sa, kado ka, labu la, dadu da, kopi ko, susu su.',
      amati='Anak membaca suku kata di tabel tanpa mengeja hurufnya satu per satu, dan membedakan da, de, du.'),
 dict(code='C15', kind='MEMBACA', title='Susun Jadi Kata', sub='Menyusun dua suku kata menjadi kata dan menuliskannya \u00b7 usia 5-6 tahun (TK B)', fn=p_c15,
      tips='Suku kata sengaja diacak. Ajak anak menyebut nama gambar dulu, lalu cari suku kata mana yang dibaca lebih dulu. Satu kotak untuk satu huruf. Kalau menulis masih berat, anak cukup menunjuk urutannya dan orang tua yang menulis.',
      kunci='da + si = dasi, me + ja = meja, pa + lu = palu, pi + ta = pita, ro + da = roda, pa + ku = paku.',
      amati='Anak memilih urutan suku kata yang benar dan bisa membedakan palu dengan paku.'),
 dict(code='C16', kind='MEMBACA', title='Baca Kata Bergambar', sub='Membaca kata dua suku kata dan mencocokkannya dengan gambar \u00b7 usia 5-6 tahun (TK B)', fn=p_c16,
      tips='Tutup gambarnya dengan tangan dulu, biarkan anak membaca katanya, baru buka gambar. Dengan begitu anak benar-benar membaca, tidak menebak dari gambar. Bagian bawah melatih ketelitian: ada kata yang hanya beda satu huruf.',
      kunci='kopi: gambar ketiga (cangkir). gigi: gambar pertama. labu: gambar kedua. dasi: gambar ketiga. Cocok: kado (centang), palu tertulis paku (silang), meja (centang), pita tertulis peta (silang).',
      amati='Anak membaca seluruh kata dan menyadari bahwa paku bukan palu dan peta bukan pita.'),
 dict(code='C17', kind='BERHITUNG', title='Ayo Menambah', sub='Penjumlahan sampai 10 dengan bantuan gambar \u00b7 usia 5-6 tahun (TK B)', fn=p_c17,
      tips='Hitung kelompok kiri, lalu lanjutkan menghitung kelompok kanan tanpa mulai dari satu lagi. Contoh: "tiga..., empat, lima". Kata "tambah" artinya digabung jadi satu. Bagian tantangan boleh dilewati.',
      kunci='2 + 3 = 5, 4 + 2 = 6, 3 + 4 = 7, 5 + 3 = 8, 6 + 3 = 9, 5 + 5 = 10. Tantangan: 3 + 3 = 6, 2 + 8 = 10.',
      amati='Anak menghitung semua gambar dengan tepat dan mulai bisa melanjutkan hitungan dari angka pertama.'),
 dict(code='C18', kind='BERHITUNG', title='Berapa Sisanya?', sub='Pengurangan sederhana sampai 10 dengan mencoret gambar \u00b7 usia 5-6 tahun (TK B)', fn=p_c18,
      tips='Ceritakan sambil menunjuk: "Ada lima balon, satu terbang. Sisa berapa?" Gambar yang dicoret tidak ikut dihitung. Di bagian akhir, anak mencoret sendiri sebanyak angka kedua, mulai dari gambar paling kanan.',
      kunci='4 \u2212 1 = 3, 5 \u2212 1 = 4, 6 \u2212 4 = 2, 7 \u2212 2 = 5, 8 \u2212 1 = 7, 10 \u2212 4 = 6. Coret sendiri: 7 \u2212 3 = 4, 9 \u2212 6 = 3.',
      amati='Anak hanya menghitung gambar yang tidak dicoret, dan bisa menceritakan soalnya dengan kata-katanya sendiri.'),
 dict(code='C19', kind='BERHITUNG', title='Besar atau Kecil', sub='Membandingkan dan mengurutkan bilangan 1-10 \u00b7 usia 5-6 tahun (TK B)', fn=p_c19,
      tips='Angka yang lebih besar artinya bendanya lebih banyak. Kalau ragu, hitung bulatan kecil di bawah angka. Untuk mengurutkan, cari dulu angka paling kecil, coret, lalu cari yang paling kecil berikutnya.',
      kunci='Lebih besar: 5, 8, 9, 7, 10, 6. Lebih kecil: 4, 2, 3, 8. Urutan: 1 2 3 4; 5 6 7 8; 7 8 9 10.',
      amati='Anak tahu 10 lebih besar dari 8 tanpa menghitung dari satu, dan bisa mengurutkan empat angka.'),
 dict(code='C20', kind='BERHITUNG', title='Angka Jadi Kata', sub='Membaca dan mencocokkan kata bilangan satu sampai sepuluh \u00b7 usia 5-6 tahun (TK B)', fn=p_c20,
      tips='Bacakan kata bilangan sambil menunjukkan jari. Perhatikan kata yang mirip awalnya: satu, sembilan, sepuluh semuanya dimulai dengan s. Bagian akhir meminta anak menulis angkanya, bukan katanya.',
      kunci='1 satu, 2 dua, 3 tiga, 4 empat, 5 lima; 6 enam, 7 tujuh, 8 delapan, 9 sembilan, 10 sepuluh. Hitung: 7 bintang tujuh, 4 apel empat, 9 balon sembilan, 6 bunga enam. Tulis: tiga 3, delapan 8, lima 5, sepuluh 10.',
      amati='Anak membaca kata bilangan, bukan hanya menebak dari panjang katanya.'),
]

def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

# ================================================================ sampul, kunci, lembar bintang
def build_cover(c):
    global T; T = THEMES['BERHITUNG']
    band = 310
    c.setFillColor(Color(0.99, 0.97, 0.90)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    k = 0
    for key in ('MEMBACA', 'MENULIS', 'BERHITUNG'):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / 3, H - band - 9, W / 3, 9, stroke=0, fill=1); k += 1
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', THEMES['MEMBACA']['main'])
    text(c, M + 4, H - 120, 'Calistung TK Seri 2', 48, 'CB')
    text(c, M + 4, H - 152, 'Lanjutan: huruf konsonan, suku kata, membaca kata, tambah dan kurang', 16, 'C', INK)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  usia 5-6 tahun (TK B)  \u00b7  panduan orang tua', 14, 'CB', MUTED)
    for (nm, x, y, s, col) in [('matahari', W - M - 70, H - 80, 80, None), ('kue', M + 60, H - 255, 56, None),
                               ('pisang', M + 140, H - 252, 56, None), ('dadu', M + 220, H - 254, 48, None),
                               ('pita', M + 300, H - 252, 54, None), ('tomat', M + 380, H - 254, 52, None),
                               ('kado', W - M - 60, H - 250, 54, None)]:
        pic(c, nm, x, y, s, col)
    y = H - band - 40
    text(c, M, y, 'Isi seri', 15, 'CB'); y -= 12
    colx = [M, W / 2 + 6]
    for i, s in enumerate(SHEETS):
        th = THEMES[s['kind']]
        cx = colx[0 if i < 5 else 1]; yy = y - 22 - (i % 5) * 42
        c.setFillColor(th['main']); c.roundRect(cx, yy - 12, 42, 28, 6, stroke=0, fill=1)
        text(c, cx + 21, yy - 4, s['code'], 13, 'CB', white, 'c')
        text(c, cx + 52, yy + 3, s['title'], 12.5, 'CB')
        text(c, cx + 52, yy - 10, s['kind'].capitalize(), 9.5, 'C', th['main'])
    y = y - 22 - 5 * 42 + 4
    st = sty(11, 14.5)
    bh = 100
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Satu lembar sekali duduk, cukup 10-15 menit. Berhenti saat anak mulai bosan.<br/>'
            '2. Bacakan perintah di kotak <b>Ayo!</b>, lalu biarkan anak mencoba sendiri dulu.<br/>'
            '3. Siapkan pensil dan krayon. Titik hijau menunjukkan tempat mulai menulis.<br/>'
            '4. Selesai satu lembar, warnai bintang di <b>Lembar Bintang</b>. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Seri ini lanjutan Calistung TK seri 1 (C1-C10) di deswara.id/worksheet. Kalau anak belum mengenal huruf vokal, angka 1-10, dan suku kata ba-bi-bu, mulai dari seri 1 dulu. '
            'Anak TK tidak perlu dipaksa lancar membaca, menulis, dan berhitung. Lembar ini untuk mengenalkan sambil bermain, bukan untuk tes. '
            'Materi mengikuti capaian pembelajaran fase fondasi PAUD: mengenal huruf dan bunyinya, motorik halus untuk menulis, serta membilang, membandingkan, dan mengenal lambang bilangan.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_kunci(c):
    global T; T = THEMES['BERHITUNG']
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN ORANG TUA', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Kunci dan Panduan Orang Tua', 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, dan tanda bahwa anak sudah bisa.', 11, 'C', MUTED)
    y = H - 100
    st = sty(10.4, 13.4)
    for s in SHEETS:
        th = THEMES[s['kind']]
        body = f"<b>{s['title']}{'' if s['title'].endswith('?') else '.'}</b> <b>Kunci:</b> {s['kunci']}<br/><b>Sudah bisa jika:</b> {s['amati']}"
        h = para_h(body, W - 2 * M - 62, st)
        c.setFillColor(th['main']); c.roundRect(M, y - 22, 42, 22, 5, stroke=0, fill=1)
        text(c, M + 21, y - 15.5, s['code'], 11.5, 'CB', white, 'c')
        para(c, body, M + 54, y + 1, W - 2 * M - 62, st)
        y -= max(h, 24) + 9
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(M + 54, y + 4, W - M, y + 4)
    if y < M + 24: print('KUNCI OVERFLOW', y, file=sys.stderr)
    footer(c, 'Kunci dan panduan')

def build_bintang(c):
    global T; T = THEMES['BERHITUNG']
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
        c.setFillColor(th['main']); c.roundRect(x + cw / 2 - 20, yt - 30, 40, 22, 6, stroke=0, fill=1)
        text(c, x + cw / 2, yt - 23.5, s['code'], 12, 'CB', white, 'c')
        para(c, s['title'].replace('a i u e o', 'a\u00a0i\u00a0u\u00a0e\u00a0o'), x + 6, yt - 36, cw - 12, sty(10.5, 12.5, 'CB', INK, 1))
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
    para(c, '<b>Hebat!</b> Kalau sepuluh bintang sudah berwarna, kamu sudah menyelesaikan Calistung TK seri 2. Lembar lain ada di deswara.id/worksheet.',
         M + 76, y - 18, W - 2 * M - 92, sty(13, 17))
    y -= 86
    st = sty(11, 14.5)
    c.setFillColor(THEMES['BERHITUNG']['tint']); c.setStrokeColor(THEMES['BERHITUNG']['mid']); c.roundRect(M, y - 58, W - 2 * M, 58, 7, stroke=1, fill=1)
    para(c, '<b>Punya bimbel atau kelas calistung?</b> Catat kehadiran dan perkembangan anak, kirim laporan ke orang tua, dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.',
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
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci, build_bintang]
    make(os.path.join(out, 'Calistung-TK-2-lengkap.pdf'), pages, 'Calistung TK Seri 2 - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-').replace('?', '')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Calistung TK Seri 2 - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - Calistung TK Seri 2 - deswara.id')
    make(os.path.join(out, 'Lembar-Bintang.pdf'), [build_bintang], 'Lembar Bintang - Calistung TK Seri 2 - deswara.id')
    print('ok')
