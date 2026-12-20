# -*- coding: utf-8 -*-
# Seri 2 deswara.id/worksheet: Calistung TK/PAUD (10 lembar, usia 4-6 tahun).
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

# ================================================================ isi lembar
def p_c1(c, sh, y, ybot):
    # garis pra-menulis
    y = instr(c, y, 'Tebalkan garis titik-titik. Mulai dari titik hijau, ya!')
    avail = y - ybot - 6
    rows = 5; rh = avail / rows
    x0, x1 = M + 10, W - M - 10
    for i in range(rows):
        top = y - i * rh; mid = top - rh / 2
        c.setStrokeColor(LINE); c.setLineWidth(0.5)
        if i: c.setDash(2, 3); c.line(M, top, W - M, top); c.setDash()
        if i == 0:  # hujan: garis tegak
            icon(c, 'awan', x0 + 30, top - 22, 46); icon(c, 'awan', x0 + 260, top - 20, 52); icon(c, 'awan', x1 - 60, top - 22, 46)
            for k in range(9):
                xx = x0 + 20 + k * (x1 - x0 - 40) / 8
                dashed_path(c, [(xx, top - 40), (xx, top - rh + 22)])
            text(c, x1, top - rh + 6, 'hujan turun', 10, 'CI', MUTED, 'r')
        elif i == 1:  # lebah ke bunga: mendatar
            for k, yy in enumerate((mid + 13, mid - 15)):
                icon(c, 'lebah', x0 + 24, yy, 30); icon(c, 'bunga', x1 - 18, yy, 30, PINK if k == 0 else PURPLE)
                dashed_path(c, [(x0 + 48, yy), (x1 - 42, yy)])
            text(c, (x0 + x1) / 2, top - rh + 6, 'lebah terbang ke bunga', 10, 'CI', MUTED, 'c')
        elif i == 2:  # gunung: zig-zag
            n = 8; span = (x1 - x0 - 40) / n
            pts = []
            for k in range(n + 1):
                pts.append((x0 + 20 + k * span, mid - 22 if k % 2 == 0 else mid + 24))
            c.setFillColor(Color(0.88, 0.95, 0.86))
            p = c.beginPath(); p.moveTo(pts[0][0], mid - 26)
            for q in pts: p.lineTo(*q)
            p.lineTo(pts[-1][0], mid - 26); p.close(); c.drawPath(p, stroke=0, fill=1)
            dashed_path(c, pts)
            text(c, x1, top - rh + 6, 'gunung tinggi', 10, 'CI', MUTED, 'r')
        elif i == 3:  # ombak: gelombang
            icon(c, 'ikan', x0 + 18, mid + 2, 30)
            pts = [(x0 + 42 + t * (x1 - x0 - 52), mid + 14 * math.sin(t * 2 * math.pi * 4)) for t in [j / 200 for j in range(201)]]
            dashed_path(c, pts)
            text(c, x1, top - rh + 6, 'ombak di laut', 10, 'CI', MUTED, 'r')
        else:  # balon: lingkaran
            n = 6; span = (x1 - x0) / n
            for k in range(n):
                bx = x0 + (k + 0.5) * span; r = min(20, rh * 0.25)
                cy = mid + 8
                c.setStrokeColor(GRAY); c.setLineWidth(1); c.line(bx, cy - r, bx, top - rh + 8)
                pts = arc_pts(bx, cy, r, r * 1.15, 90, 450, 60)
                dashed_path(c, pts)
            text(c, x1, top - rh + 6, 'balon warna-warni (lalu warnai)', 10, 'CI', MUTED, 'r')

C2_PICS = ['apel', 'ikan', 'ular', 'ember', 'obor']
C2_LET = ['e', 'a', 'o', 'i', 'u']

def big_letter(c, cx, cy, s, size=34, color=INK, box=True):
    if box:
        c.setFillColor(T['tint']); c.setStrokeColor(T['main']); c.setLineWidth(1.6)
        c.roundRect(cx - 26, cy - 26, 52, 52, 10, stroke=1, fill=1)
    text(c, cx, cy - size * 0.3, s, size, 'CB', color, 'c')

def p_c2(c, sh, y, ybot):
    y = instr(c, y, 'Sebutkan nama gambar. Tarik garis dari gambar ke huruf awalnya.')
    rh = min(82, (y - ybot - 110) / 5)
    xl, xr = M + 64, W - M - 70
    for i, (pic, let) in enumerate(zip(C2_PICS, C2_LET)):
        cy = y - rh / 2 - i * rh
        card(c, xl - 46, cy - rh / 2 + 6, 92, rh - 12)
        icon(c, pic, xl, cy, rh - 22)
        dot(c, xl + 60, cy)
        big_letter(c, xr, cy, let, 38)
        dot(c, xr - 42, cy)
    y = y - 5 * rh - 6
    y = instr(c, y, 'Warnai lingkaran yang berisi huruf <font color="#d9534f">a i u e o</font>.')
    row = ['a', 'b', 'i', 'k', 'u', 'm', 'e', 's', 'o', 't']
    span = (W - 2 * M) / len(row)
    for k, ch in enumerate(row):
        cx = M + (k + 0.5) * span; cy = y - 28
        c.setStrokeColor(T['main']); c.setLineWidth(1.6); c.setFillColor(white); c.circle(cx, cy - 2, 23, stroke=1, fill=1)
        text(c, cx, cy - 12, ch, 30, 'CB', INK, 'c')

def p_c3(c, sh, y, ybot):
    y = instr(c, y, 'Tebalkan huruf. Mulai dari titik hijau, ikuti titik-titiknya.')
    letters = [('a', 'apel'), ('i', 'ikan'), ('u', 'ular'), ('e', 'ember'), ('o', 'obor')]
    avail = y - ybot - 4
    rh = avail / 5
    u = min(38, rh / 2.6)
    for i, (ch, pic) in enumerate(letters):
        base = y - i * rh - rh + u * 0.45
        icon(c, pic, M + 20, base + u, 34)
        x = M + 50
        guide_lines(c, x - 4, W - M, base, u)
        draw_glyph(c, ch, x + 6, base, u, 'solid', T['main'])
        cell = (glyph_w(ch) + 0.75) * u
        xx = x + 6 + cell + u * 0.4
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(xx - u * 0.35, base - 4, xx - u * 0.35, base + 2 * u + 4)
        while xx + glyph_w(ch) * u < W - M - 4:
            left = (W - M - xx) / cell
            draw_glyph(c, ch, xx, base, u, 'trace' if left > 2.6 else 'start')
            xx += cell

C4 = [('apel', 3, [2, 3, 4]), ('ikan', 5, [5, 6, 4]), ('bintang', 7, [8, 6, 7]),
      ('bola', 4, [4, 3, 5]), ('balon', 6, [7, 6, 5]), ('bunga', 9, [9, 8, 10])]

def p_c4(c, sh, y, ybot):
    y = instr(c, y, 'Hitung gambarnya. Lingkari angka yang tepat.')
    gap = 14
    bw = (W - 2 * M - gap) / 2
    bh = (y - ybot - 2 * gap) / 3
    balloon_cols = [RED, BLUE, YELLOW, GREEN, PURPLE, ORANGE]
    for i, (name, n, opts) in enumerate(C4):
        r, q = divmod(i, 2)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        area_h = bh - 58
        pts, s = group_layout(n, bw - 30, area_h, 5)
        s = min(s, 40)
        for j, (px, py) in enumerate(pts):
            icon(c, name, x + 15 + px, yt - 8 - area_h + py, s, balloon_cols[j % 6] if name == 'balon' else None)
        span = (bw - 40) / 3
        for k, o in enumerate(opts):
            number_bubble(c, x + 20 + (k + 0.5) * span, yt - bh + 24, str(o), 17, 20)

def p_c5(c, sh, y, ybot):
    y = instr(c, y, 'Hitung bulatannya, lalu tebalkan angkanya mulai dari titik hijau.')
    gapc = 18
    colw = (W - 2 * M - gapc) / 2
    avail = y - ybot - 4
    rh = avail / 5
    u = min(25, rh / 2.7)
    cols_dot = [RED, ORANGE, YELLOW, GREEN, BLUE]
    for n in range(1, 11):
        col = 0 if n <= 5 else 1; r = (n - 1) % 5
        x0 = M + col * (colw + gapc); base = y - r * rh - rh + u * 0.5
        # bulatan: 2 kolom x 5 baris, dibaca dari atas
        for k in range(10):
            rr, qq = divmod(k, 2)
            cx = x0 + 5 + qq * 10; cy = base + 2 * u - 4 - rr * (2 * u - 8) / 4
            c.setStrokeColor(LINE); c.setLineWidth(0.6)
            c.setFillColor(cols_dot[(n - 1) % 5] if k < n else white); c.circle(cx, cy, 4.2, stroke=1, fill=1)
        x = x0 + 26
        guide_lines(c, x - 2, x0 + colw, base, u)
        ch = str(n)
        draw_glyph(c, ch, x + 2, base, u, 'solid', T['main'])
        cell = (glyph_w(ch) + 0.65) * u
        xx = x + 2 + cell + u * 0.35
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(xx - u * 0.35, base - 3, xx - u * 0.35, base + 2 * u + 3)
        while xx + glyph_w(ch) * u < x0 + colw - 2:
            left = (x0 + colw - xx) / cell
            draw_glyph(c, ch, xx, base, u, 'trace' if left > 1.9 else 'start')
            xx += cell

C6 = [('more', 'bintang', 2, 5), ('more', 'ikan', 6, 3), ('less', 'bunga', 2, 6), ('less', 'bola', 7, 4)]

def tick_box(c, x, y, s=16):
    c.setStrokeColor(T['main']); c.setLineWidth(1.5); c.setFillColor(white); c.roundRect(x, y, s, s, 3, stroke=1, fill=1)

def p_c6(c, sh, y, ybot):
    bw = (W - 2 * M - 70) / 2; bh = 74
    for part in ('more', 'less'):
        msg = 'Mana yang <u>lebih banyak</u>? Beri tanda centang di kotaknya.' if part == 'more' else \
              'Mana yang <u>lebih sedikit</u>? Beri tanda centang di kotaknya.'
        y = instr(c, y, msg)
        for kind, name, a, b in [r for r in C6 if r[0] == part]:
            for side, n in ((0, a), (1, b)):
                x = M + 20 + side * (bw + 30)
                card(c, x, y - bh, bw, bh, white, T['mid'])
                draw_group(c, name, n, x + 6, y - bh + 4, bw - 34, bh - 8, 4 if n <= 4 else 4, None, 28)
                tick_box(c, x + bw - 24, y - bh + 8)
            y -= bh + 12
        y -= 2
    y = instr(c, y, 'Tantangan: gambar bulatan di kotak B sampai <u>sama banyak</u> dengan kotak A.', 'Coba')
    bh2 = y - ybot - 6
    for side in (0, 1):
        x = M + 20 + side * (bw + 30)
        card(c, x, y - bh2, bw, bh2, white, T['mid'])
        text(c, x + 12, y - 20, 'Kotak ' + 'AB'[side], 12, 'CB', T['main'])
        n = 5 if side == 0 else 2
        for k in range(n):
            cx = x + 34 + k * 40; cy = y - bh2 / 2 - 6
            c.setFillColor(ORANGE); c.setStrokeColor(INK); c.setLineWidth(1); c.circle(cx, cy, 13, stroke=1, fill=1)

def p_c7(c, sh, y, ybot):
    y = instr(c, y, 'Lihat polanya. Lingkari gambar yang datang berikutnya.')
    s = 38; step = 52
    rows = [
        ([('s', 'lingkaran', RED), ('s', 'persegi', BLUE)] * 2 + [('s', 'lingkaran', RED)],
         [('s', 'persegi', BLUE), ('s', 'lingkaran', RED), ('s', 'segitiga', YELLOW)]),
        ([('i', 'bintang', None), ('i', 'bintang', None), ('i', 'bunga', None), ('i', 'bintang', None), ('i', 'bintang', None)],
         [('i', 'bintang', None), ('i', 'bunga', None), ('i', 'apel', None)]),
        ([('i', 'apel', None), ('i', 'ikan', None), ('i', 'bola', None), ('i', 'apel', None), ('i', 'ikan', None)],
         [('i', 'apel', None), ('i', 'ikan', None), ('i', 'bola', None)]),
    ]
    def drawit(item, cx, cy):
        if item[0] == 's': shape(c, item[1], cx, cy, s, item[2])
        else: icon(c, item[1], cx, cy, s - 2)
    for seq, opts in rows:
        cy = y - 30
        c.setFillColor(T['tint']); c.roundRect(M, cy - 28, W - 2 * M, 56, 9, stroke=0, fill=1)
        for k, it in enumerate(seq): drawit(it, M + 30 + k * step, cy)
        qx = M + 30 + len(seq) * step
        c.setStrokeColor(T['main']); c.setDash(3, 3); c.setLineWidth(1.4); c.setFillColor(white)
        c.roundRect(qx - 22, cy - 22, 44, 44, 6, stroke=1, fill=1); c.setDash()
        text(c, qx, cy - 9, '?', 26, 'CB', T['main'], 'c')
        ox = W - M - 3 * 54 - 6
        c.setStrokeColor(LINE); c.line(ox - 14, cy - 22, ox - 14, cy + 22)
        for k, it in enumerate(opts):
            c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(1)
            c.roundRect(ox + k * 54, cy - 24, 48, 48, 8, stroke=1, fill=1)
            drawit(it, ox + 24 + k * 54, cy)
        y -= 68
    y -= 2
    y = instr(c, y, 'Lanjutkan polanya. Warnai bentuk yang masih kosong dengan warna yang tepat.')
    rows2 = [
        [('lingkaran', RED), ('lingkaran', YELLOW)] * 2 + [('lingkaran', RED), ('lingkaran', None), ('lingkaran', None)],
        [('persegi', GREEN), ('persegi', GREEN), ('persegi', BLUE), ('persegi', GREEN), ('persegi', GREEN), ('persegi', None), ('persegi', None)],
        [('segitiga', RED), ('segitiga', YELLOW), ('segitiga', BLUE), ('segitiga', RED), ('segitiga', YELLOW), ('segitiga', None), ('segitiga', None)],
    ]
    for seq in rows2:
        cy = y - 32
        c.setFillColor(T['tint']); c.roundRect(M, cy - 30, W - 2 * M, 60, 9, stroke=0, fill=1)
        for k, (kind, col) in enumerate(seq):
            shape(c, kind, M + 40 + k * 66, cy, 44, col if col else white, dashed=col is None)
        y -= 72

C8 = [('bola', ['d', 'b', 'p']), ('matahari', ['m', 'n', 'w']), ('rumah', ['k', 'n', 'r']),
      ('topi', ['f', 't', 'l']), ('daun', ['d', 'b', 'g']), ('lilin', ['i', 't', 'l'])]

def p_c8(c, sh, y, ybot):
    y = instr(c, y, 'Sebutkan nama gambar. Lingkari huruf awalnya.')
    gap = 14
    bw = (W - 2 * M - gap) / 2
    bh = (y - ybot - 2 * gap) / 3
    for i, (name, opts) in enumerate(C8):
        r, q = divmod(i, 2)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        icon(c, name, x + bw / 2, yt - (bh - 56) / 2 - 6, min(84, bh - 74))
        span = (bw - 40) / 3
        for k, o in enumerate(opts):
            cx = x + 20 + (k + 0.5) * span; cy = yt - bh + 26
            c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(T['tint']); c.circle(cx, cy, 19, stroke=1, fill=1)
            text(c, cx, cy - 9, o, 27, 'CB', INK, 'c')

C9 = [([1, 2, None, 4, 5], [3]), ([3, None, 5, 6, None], [4, 7]), ([None, 7, 8, 9, None], [6, 10]), ([11, 12, None, 14, 15], [13])]

def train(c, x, cy, nums, col):
    # lokomotif
    c.setStrokeColor(INK); c.setLineWidth(1.1)
    c.setFillColor(col); c.rect(x, cy - 14, 54, 30, stroke=1, fill=1)
    c.rect(x + 26, cy + 16, 26, 16, stroke=1, fill=1)
    c.setFillColor(LBLUE); c.rect(x + 31, cy + 19, 16, 10, stroke=1, fill=1)
    c.setFillColor(INK); c.rect(x + 6, cy + 16, 9, 12, stroke=1, fill=1)
    c.setFillColor(Color(0.85, 0.87, 0.9)); c.circle(x + 10, cy + 34, 4, stroke=0, fill=1)
    for wx in (x + 12, x + 42):
        c.setFillColor(INK); c.circle(wx, cy - 17, 7, stroke=0, fill=1); c.setFillColor(GRAY); c.circle(wx, cy - 17, 2.5, stroke=0, fill=1)
    gx = x + 62
    for n in nums:
        c.setStrokeColor(INK); c.line(gx - 8, cy - 6, gx, cy - 6)
        c.setFillColor(white if n is None else T['tint']); c.setStrokeColor(INK if n is not None else T['main'])
        if n is None: c.setDash(3, 3)
        c.roundRect(gx, cy - 14, 62, 40, 5, stroke=1, fill=1); c.setDash()
        if n is not None: text(c, gx + 31, cy - 4, str(n), 22, 'CB', INK, 'c')
        for wx in (gx + 14, gx + 48):
            c.setFillColor(INK); c.circle(wx, cy - 17, 6, stroke=0, fill=1); c.setFillColor(GRAY); c.circle(wx, cy - 17, 2.2, stroke=0, fill=1)
        gx += 70

def p_c9(c, sh, y, ybot):
    y = instr(c, y, 'Tulis angka yang hilang di gerbong kereta.')
    tcol = [RED, ORANGE, GREEN, PURPLE]
    for i, (nums, _) in enumerate(C9):
        cy = y - 36 - i * 64
        train(c, M + 10, cy, nums, tcol[i])
        if i == 3:
            c.setFillColor(YELLOW); c.roundRect(W - M - 66, cy - 6, 66, 22, 6, stroke=0, fill=1)
            text(c, W - M - 33, cy + 1, 'Tantangan', 10.5, 'CB', INK, 'c')
    y = y - 4 * 64 - 6
    y = instr(c, y, 'Hubungkan titik dari 1 sampai 10, lalu kembali ke 1. Gambar apa yang muncul? Warnai!')
    avail = y - ybot - 6
    cx = W / 2; R = min((avail - 50) / 1.75, 140); cy = y - 34 - 0.92 * R
    pts = star_pts(cx, cy - R * 0.08, R, R * 0.42, 5, 90)  # mulai dari ujung atas, searah jarum jam dibalik
    order = [pts[0]] + pts[1:][::-1]  # searah jarum jam
    for k, (px, py) in enumerate(order):
        dot(c, px, py, 4.2)
        dx, dy = px - cx, py - (cy - R * 0.08)
        d = math.hypot(dx, dy) or 1
        text(c, px + dx / d * 15, py + dy / d * 15 - 5, str(k + 1), 15, 'CB', T['main'], 'c')
    c.setFillColor(START); c.circle(order[0][0], order[0][1], 5.5, stroke=0, fill=1)

C10_L = [('bo', 'la'), ('bu', 'ku'), ('to', 'pi'), ('sa', 'pu'), ('ro', 'ti'), ('ma', 'ta')]
C10_R = ['buku', 'roti', 'bola', 'mata', 'topi', 'sapu']

def syl(c, x, cy, s, col):
    w = pdfmetrics.stringWidth(s, 'CB', 24) + 18
    c.setFillColor(col); c.setStrokeColor(T['main']); c.setLineWidth(1.2); c.roundRect(x, cy - 18, w, 36, 8, stroke=1, fill=1)
    text(c, x + w / 2, cy - 8, s, 24, 'CB', INK, 'c')
    return w

def p_c10(c, sh, y, ybot):
    y = instr(c, y, 'Baca bersama, tunjuk satu per satu.')
    rows = [['ba', 'bi', 'bu', 'be', 'bo'], ['ma', 'mi', 'mu', 'me', 'mo']]
    for r, row in enumerate(rows):
        cy = y - 22 - r * 44
        for k, s in enumerate(row):
            x = M + 30 + k * 96
            syl(c, x, cy, s, T['tint'] if (k + r) % 2 == 0 else Color(1, 1, 1))
    y = y - 2 * 44 - 8
    y = instr(c, y, 'Baca suku katanya. Tarik garis ke gambar yang cocok.')
    rh = (y - ybot - 4) / 6
    xr = W - M - 60
    for i, ((a, b), pic) in enumerate(zip(C10_L, C10_R)):
        cy = y - rh / 2 - i * rh
        x = M + 30
        w1 = syl(c, x, cy, a, T['tint']); text(c, x + w1 + 9, cy - 6, '+', 18, 'CB', MUTED, 'c')
        w2 = syl(c, x + w1 + 18, cy, b, T['tint'])
        dot(c, x + w1 + w2 + 38, cy)
        card(c, xr - 36, cy - rh / 2 + 4, 72, rh - 8)
        icon(c, pic, xr, cy, min(48, rh - 14))
        dot(c, xr - 50, cy)

# ================================================================ data lembar
SHEETS = [
 dict(code='C1', kind='MENULIS', title='Garis Menyenangkan', sub='Pra-menulis: garis tegak, mendatar, zig-zag, gelombang, dan lingkaran \u00b7 usia 4-5 tahun', fn=p_c1,
      tips='Pastikan anak memegang pensil dengan tiga jari (jempol, telunjuk, jari tengah). Mulai dari titik hijau dan ikuti arah ke kanan atau ke bawah. Garis yang belum rapi tidak apa-apa, puji usahanya.',
      kunci='Tidak ada jawaban benar atau salah.',
      amati='Anak menarik garis dari titik awal sampai ujung tanpa banyak berhenti, dan mulai mengikuti titik-titiknya.'),
 dict(code='C2', kind='MEMBACA', title='Huruf Vokal', sub='Mengenal huruf a i u e o dan bunyi awal kata \u00b7 usia 4-5 tahun', fn=p_c2,
      tips='Nama gambarnya: apel, ikan, ular, ember, obor. Ucapkan pelan dan tekan bunyi awalnya, "a-a-apel", lalu minta anak menirukan sebelum mencari hurufnya.',
      kunci='apel ke a, ikan ke i, ular ke u, ember ke e, obor ke o. Lingkaran yang diwarnai: a, i, u, e, o (5 lingkaran).',
      amati='Anak bisa menyebut bunyi a, i, u, e, o dan menunjuk hurufnya.'),
 dict(code='C3', kind='MENULIS', title='Menebalkan a i u e o', sub='Menulis huruf vokal mengikuti arah yang benar \u00b7 usia 4-6 tahun', fn=p_c3,
      tips='Tunjukkan dulu arah menulis dengan jari di udara atau di punggung tangan anak. Huruf pertama di setiap baris adalah contoh. Dua kotak terakhir hanya diberi titik hijau, untuk ditulis sendiri.',
      kunci='Tidak ada jawaban benar atau salah. Huruf a, u, dan e ditulis tanpa mengangkat pensil sampai lengkungnya selesai.',
      amati='Anak mulai dari titik hijau dan hurufnya duduk di garis merah.'),
 dict(code='C4', kind='BERHITUNG', title='Ayo Berhitung', sub='Membilang benda 1-10 dan mengenal lambang bilangan \u00b7 usia 4-5 tahun', fn=p_c4,
      tips='Ajak anak menyentuh setiap gambar sambil menghitung keras-keras. Kalau ada yang terlewat atau terhitung dua kali, beri titik kecil pada gambar yang sudah dihitung.',
      kunci='apel 3, ikan 5, bintang 7, bola 4, balon 6, bunga 9.',
      amati='Anak menyebut satu angka untuk satu benda, dan angka terakhir yang ia sebut adalah jawabannya.'),
 dict(code='C5', kind='MENULIS', title='Menebalkan Angka 1-10', sub='Menulis lambang bilangan dan menghubungkannya dengan banyak benda \u00b7 usia 5-6 tahun', fn=p_c5,
      tips='Sebelum menebalkan, hitung bulatan berwarna di samping angka bersama anak. Dengan begitu anak tahu angka 3 artinya tiga benda, bukan sekadar bentuk.',
      kunci='Tidak ada jawaban benar atau salah. Banyak bulatan berwarna sama dengan angkanya.',
      amati='Anak bisa menyebut angka 1-10 tanpa melihat urutan, dan arah tulisannya mengikuti titik hijau.'),
 dict(code='C6', kind='BERHITUNG', title='Banyak atau Sedikit', sub='Membandingkan banyak benda: lebih banyak, lebih sedikit, sama banyak \u00b7 usia 4-5 tahun', fn=p_c6,
      tips='Cara mudah mengecek: tarik garis dari satu gambar kiri ke satu gambar kanan. Kotak yang masih punya gambar tersisa berarti lebih banyak.',
      kunci='Lebih banyak: 5 bintang (kanan), 6 ikan (kiri). Lebih sedikit: 2 bunga (kiri), 4 bola (kanan). Tantangan: tambah 3 bulatan di kotak B sehingga jadi 5.',
      amati='Anak menjawab dengan menjodohkan atau menghitung, bukan menebak dari ukuran kotak.'),
 dict(code='C7', kind='BERHITUNG', title='Pola Warna-warni', sub='Mengenal dan melanjutkan pola AB, AAB, dan ABC \u00b7 usia 4-6 tahun', fn=p_c7,
      tips='Bacakan polanya dengan suara berirama, misalnya "merah, biru, merah, biru, ...". Irama membantu anak menebak yang datang berikutnya. Siapkan krayon merah, kuning, hijau, dan biru. Bentuk bergaris putus-putus diwarnai anak.',
      kunci='Baris 1: persegi biru. Baris 2: bunga. Baris 3: bola. Warnai: kuning lalu merah; biru lalu hijau; biru lalu merah.',
      amati='Anak bisa mengucapkan polanya sendiri dan menjelaskan, "habis merah pasti kuning".'),
 dict(code='C8', kind='MEMBACA', title='Bunyi Huruf Awal', sub='Mengenal bunyi awal kata dan huruf konsonan \u00b7 usia 5-6 tahun', fn=p_c8,
      tips='Nama gambarnya: bola, matahari, rumah, topi, daun, lilin. Ucapkan dengan menekan bunyi awal, "b-b-bola". Beri waktu anak menebak sebelum memberi tahu hurufnya.',
      kunci='bola b, matahari m, rumah r, topi t, daun d, lilin l.',
      amati='Anak membedakan huruf yang mirip, seperti b dan d, atau l dan t.'),
 dict(code='C9', kind='BERHITUNG', title='Kereta Angka', sub='Urutan bilangan 1-15 dan menghubungkan titik 1-10 \u00b7 usia 5-6 tahun', fn=p_c9,
      tips='Baca angka di gerbong bersama sambil menunjuk. Gerbong bertanda Tantangan memakai angka 11-15 dan boleh dilewati. Saat menghubungkan titik, cari dulu angka berikutnya sebelum menarik garis.',
      kunci='Kereta 1: 3. Kereta 2: 4 dan 7. Kereta 3: 6 dan 10. Tantangan: 13. Gambar yang muncul: bintang.',
      amati='Anak tahu angka sebelum dan sesudah sebuah angka tanpa menghitung dari 1.'),
 dict(code='C10', kind='MEMBACA', title='Suku Kata Seru', sub='Membaca suku kata ba-bi-bu-be-bo dan menggabungkannya jadi kata \u00b7 usia 5-6 tahun (TK B)', fn=p_c10,
      tips='Lembar ini cocok untuk TK B. Baca suku kata satu per satu, lalu gabungkan pelan: bo... la... bola! Kalau anak belum siap, cukup baca bersama dan biarkan ia menebak dari gambar.',
      kunci='bo + la = bola, bu + ku = buku, to + pi = topi, sa + pu = sapu, ro + ti = roti, ma + ta = mata.',
      amati='Anak membaca dua suku kata lalu menyebut katanya, tidak hanya menebak dari gambar.'),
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
    text(c, M + 4, H - 120, 'Calistung TK', 48, 'CB')
    text(c, M + 4, H - 152, 'Bermain sambil belajar membaca, menulis, dan berhitung', 16, 'C', INK)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  usia 4-6 tahun  \u00b7  panduan orang tua', 14, 'CB', MUTED)
    for (nm, x, y, s, col) in [('matahari', W - M - 70, H - 80, 80, None), ('balon', W - M - 110, H - 178, 54, RED),
                               ('balon', W - M - 64, H - 170, 50, BLUE), ('apel', M + 60, H - 255, 54, None),
                               ('bintang', M + 140, H - 250, 46, None), ('ikan', M + 225, H - 258, 56, None),
                               ('bola', M + 310, H - 252, 52, None), ('bunga', M + 395, H - 252, 54, None),
                               ('lebah', W - M - 60, H - 245, 52, None)]:
        icon(c, nm, x, y, s, col)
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
    para(c, '<i>Anak TK tidak perlu dipaksa lancar membaca, menulis, dan berhitung. Lembar ini untuk mengenalkan sambil bermain, bukan untuk tes. '
            'Materi mengikuti capaian pembelajaran fase fondasi PAUD: mengenal huruf dan bunyinya, motorik halus untuk menulis, serta membilang, membandingkan, dan pola. '
            'Lembar C9 bagian tantangan dan C10 lebih cocok untuk TK B.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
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
        body = f"<b>{s['title']}.</b> <b>Kunci:</b> {s['kunci']}<br/><b>Sudah bisa jika:</b> {s['amati']}"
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
    para(c, '<b>Hebat!</b> Kalau sepuluh bintang sudah berwarna, kamu sudah siap untuk seri berikutnya di deswara.id/worksheet.',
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
    make(os.path.join(out, 'Calistung-TK-lengkap.pdf'), pages, 'Calistung TK - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Calistung TK - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - Calistung TK - deswara.id')
    make(os.path.join(out, 'Lembar-Bintang.pdf'), [build_bintang], 'Lembar Bintang - Calistung TK - deswara.id')
    print('ok')
