# -*- coding: utf-8 -*-
# Seri deswara.id/worksheet: Ramadan TK/PAUD (10 lembar, usia 4-6 tahun).
# Semua gambar dibuat sendiri dengan bentuk dasar reportlab (tanpa gambar dari internet). Tanpa teks Arab.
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
SERIES = 'RAMADAN TK/PAUD'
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

GOLD = Color(0.90, 0.68, 0.15); NAVY = Color(0.16, 0.22, 0.45); TEAL = Color(0.20, 0.65, 0.62)
SIL = Color(0.30, 0.32, 0.38)

THEMES = {
 'BERHITUNG': dict(main=Color(0.25, 0.45, 0.82), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
 'MENGAMATI': dict(main=Color(0.93, 0.50, 0.16), tint=Color(1.0, 0.95, 0.89), mid=Color(0.99, 0.79, 0.58)),
 'MENULIS':   dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'IBADAH':    dict(main=Color(0.11, 0.55, 0.55), tint=Color(0.89, 0.97, 0.96), mid=Color(0.60, 0.85, 0.83)),
 'SENI':      dict(main=Color(0.58, 0.38, 0.80), tint=Color(0.96, 0.93, 1.0), mid=Color(0.82, 0.74, 0.96)),
}
T = THEMES['BERHITUNG']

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

# ================================================================ ikon Ramadan (dari seri Ramadan SD)
def crescent_pts(cx, cy, R, dx=0.42, dy=0.20, rr=0.86, n=60):
    """bulan sabit: lingkaran besar dikurangi lingkaran kecil yang bergeser ke kanan atas"""
    ox, oy, r2 = cx + dx * R, cy + dy * R, rr * R
    d = math.hypot(ox - cx, oy - cy)
    a = (R * R - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(R * R - a * a, 0))
    bx, by = cx + a * (ox - cx) / d, cy + a * (oy - cy) / d
    p1 = (bx + h * (oy - cy) / d, by - h * (ox - cx) / d)
    p2 = (bx - h * (oy - cy) / d, by + h * (ox - cx) / d)
    ang = lambda p, x, y: math.atan2(p[1] - y, p[0] - x)
    a1, a2 = ang(p1, cx, cy), ang(p2, cx, cy)
    # busur luar: dari p1 ke p2 melewati sisi yang jauh dari lingkaran kecil
    mid = math.atan2(-(oy - cy), -(ox - cx))
    def span(s, e, through):
        e1 = e
        while e1 <= s: e1 += 2 * math.pi
        t = through
        while t <= s: t += 2 * math.pi
        return (s, e1) if t < e1 else (s, e1 - 2 * math.pi)
    s, e = span(a1, a2, mid)
    pts = [(cx + R * math.cos(s + (e - s) * i / n), cy + R * math.sin(s + (e - s) * i / n)) for i in range(n + 1)]
    b1, b2 = ang(p2, ox, oy), ang(p1, ox, oy)
    mid2 = math.atan2(cy - oy, cx - ox)
    s, e = span(b1, b2, mid2)
    pts += [(ox + r2 * math.cos(s + (e - s) * i / n), oy + r2 * math.sin(s + (e - s) * i / n)) for i in range(1, n)]
    return pts

def heart(c, cx, cy, s, fill, stroke=True):
    u = s / 2.0
    p = c.beginPath(); p.moveTo(cx, cy - 0.85 * u)
    p.curveTo(cx - 0.35 * u, cy - 0.45 * u, cx - 1.0 * u, cy - 0.05 * u, cx - 0.95 * u, cy + 0.42 * u)
    p.curveTo(cx - 0.9 * u, cy + 0.9 * u, cx - 0.2 * u, cy + 1.0 * u, cx, cy + 0.52 * u)
    p.curveTo(cx + 0.2 * u, cy + 1.0 * u, cx + 0.9 * u, cy + 0.9 * u, cx + 0.95 * u, cy + 0.42 * u)
    p.curveTo(cx + 1.0 * u, cy - 0.05 * u, cx + 0.35 * u, cy - 0.45 * u, cx, cy - 0.85 * u)
    p.close(); c.setFillColor(fill); c.drawPath(p, stroke=1 if stroke else 0, fill=1)

def dome(c, cx, base, w, h, fill):
    """kubah bawang"""
    p = c.beginPath(); p.moveTo(cx - w / 2, base)
    p.curveTo(cx - w * 0.62, base + h * 0.55, cx - w * 0.12, base + h * 0.72, cx, base + h)
    p.curveTo(cx + w * 0.12, base + h * 0.72, cx + w * 0.62, base + h * 0.55, cx + w / 2, base)
    p.close(); c.setFillColor(fill); c.drawPath(p, stroke=1, fill=1)

def arch(c, cx, base, w, h, fill):
    p = c.beginPath(); p.moveTo(cx - w / 2, base); p.lineTo(cx - w / 2, base + h - w / 2)
    p.arcTo(cx - w / 2, base + h - w, cx + w / 2, base + h, 180, -180)
    p.lineTo(cx + w / 2, base); p.close(); c.setFillColor(fill); c.drawPath(p, stroke=1, fill=1)

def ricon(c, name, cx, cy, s, col=None, outline=False):
    """outline=True: semua isian putih, untuk lembar mewarnai"""
    u = s / 2.0
    F = (lambda k: white) if outline else (lambda k: k)
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(min(max(0.9, s / 42.0) * 1.5, 2.0) if outline else max(0.9, s / 42.0)); c.setLineJoin(1); c.setLineCap(1)
    lw = c._lineWidth
    if name == 'bulan':
        poly(c, crescent_pts(cx - 0.12 * u, cy, 0.9 * u), F(col or YELLOW))
    elif name == 'bintang':
        poly(c, star_pts(cx, cy - 0.05 * u, 0.95 * u, 0.4 * u), F(col or YELLOW))
    elif name == 'bulanbintang':
        poly(c, crescent_pts(cx - 0.25 * u, cy, 0.85 * u), F(col or YELLOW))
        poly(c, star_pts(cx + 0.45 * u, cy + 0.18 * u, 0.32 * u, 0.13 * u), F(col or YELLOW))
    elif name == 'masjid':
        wall = F(col or CREAM); dm = F(DGREEN); acc = F(GOLD)
        # menara
        for sx in (-1, 1):
            mx = cx + sx * 0.82 * u
            c.setFillColor(wall); c.rect(mx - 0.09 * u, cy - 0.9 * u, 0.18 * u, 1.25 * u, stroke=1, fill=1)
            c.setFillColor(acc); c.rect(mx - 0.13 * u, cy + 0.12 * u, 0.26 * u, 0.07 * u, stroke=1, fill=1)
            dome(c, mx, cy + 0.35 * u, 0.22 * u, 0.3 * u, dm)
        c.setFillColor(wall); c.rect(cx - 0.6 * u, cy - 0.9 * u, 1.2 * u, 0.82 * u, stroke=1, fill=1)
        c.setFillColor(acc); c.rect(cx - 0.66 * u, cy - 0.12 * u, 1.32 * u, 0.08 * u, stroke=1, fill=1)
        dome(c, cx, cy - 0.04 * u, 0.9 * u, 0.78 * u, dm)
        c.setLineWidth(lw); poly(c, crescent_pts(cx, cy + 0.86 * u, 0.09 * u), acc)
        arch(c, cx, cy - 0.9 * u, 0.3 * u, 0.52 * u, F(BROWN))
        for sx in (-1, 1):
            arch(c, cx + sx * 0.36 * u, cy - 0.55 * u, 0.16 * u, 0.28 * u, F(LBLUE))
    elif name == 'ketupat':
        g = F(col or GREEN)
        c.setFillColor(g)
        # ekor janur
        for sx, ang in ((-1, -1), (1, 1)):
            poly(c, [(cx + sx * 0.06 * u, cy - 0.7 * u), (cx + sx * 0.18 * u, cy - 0.72 * u), (cx + sx * 0.42 * u, cy - 1.0 * u), (cx + sx * 0.3 * u, cy - 1.02 * u)], g)
        pts = [(cx, cy + 0.82 * u), (cx + 0.78 * u, cy), (cx, cy - 0.78 * u), (cx - 0.78 * u, cy)]
        poly(c, pts, g)
        c.saveState(); p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.clipPath(p, stroke=0, fill=0)
        c.setStrokeColor(INK if outline else DGREEN); c.setLineWidth(lw * 0.8)
        step = 0.4 if outline else 0.26
        for k in range(-int(1.1 / step) - 1, int(1.1 / step) + 2):
            o = k * step * u
            c.line(cx - u + o, cy - u, cx + u + o, cy + u)
            c.line(cx - u + o, cy + u, cx + u + o, cy - u)
        c.restoreState()
        poly(c, pts, white, stroke=True) if False else None
        p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.drawPath(p, stroke=1, fill=0)
        c.line(cx, cy + 0.82 * u, cx, cy + 1.0 * u)
    elif name == 'lentera':
        body = F(col or RED); cap = F(GOLD)
        c.line(cx, cy + 0.72 * u, cx, cy + 1.0 * u)
        c.setFillColor(cap); c.rect(cx - 0.28 * u, cy + 0.56 * u, 0.56 * u, 0.16 * u, stroke=1, fill=1)
        c.setFillColor(body); c.roundRect(cx - 0.45 * u, cy - 0.56 * u, 0.9 * u, 1.12 * u, 0.3 * u, stroke=1, fill=1)
        if not outline:
            c.setFillColor(Color(1, 0.9, 0.5)); c.ellipse(cx - 0.18 * u, cy - 0.3 * u, cx + 0.18 * u, cy + 0.3 * u, stroke=0, fill=1)
        for k in (-0.22, 0, 0.22):
            c.setLineWidth(lw * 0.8); c.line(cx + k * u, cy - 0.5 * u, cx + k * u, cy + 0.5 * u)
        c.setLineWidth(lw)
        c.setFillColor(cap); c.rect(cx - 0.28 * u, cy - 0.72 * u, 0.56 * u, 0.16 * u, stroke=1, fill=1)
        c.line(cx, cy - 0.72 * u, cx, cy - 0.92 * u)
        c.setFillColor(cap); c.circle(cx, cy - 0.95 * u, 0.05 * u, stroke=1, fill=1)
    elif name == 'kurma':
        c.saveState(); c.translate(cx, cy); c.rotate(-30)
        c.setFillColor(F(col or BROWN)); c.ellipse(-0.42 * u, -0.85 * u, 0.42 * u, 0.85 * u, stroke=1, fill=1)
        if not outline:
            c.setStrokeColor(Color(0.33, 0.18, 0.08)); c.setLineWidth(lw * 0.8)
            c.arc(-0.2 * u, -0.6 * u, 0.25 * u, 0.6 * u, 100, 90)
            c.setFillColor(Color(0.78, 0.55, 0.35)); c.ellipse(-0.25 * u, 0.25 * u, -0.1 * u, 0.6 * u, stroke=0, fill=1)
        c.restoreState()
    elif name == 'gelas':
        poly(c, [(cx - 0.55 * u, cy + 0.85 * u), (cx + 0.55 * u, cy + 0.85 * u), (cx + 0.42 * u, cy - 0.85 * u), (cx - 0.42 * u, cy - 0.85 * u)], F(Color(0.92, 0.96, 1.0)))
        poly(c, [(cx - 0.5 * u, cy + 0.3 * u), (cx + 0.5 * u, cy + 0.3 * u), (cx + 0.43 * u, cy - 0.78 * u), (cx - 0.43 * u, cy - 0.78 * u)], F(col or ORANGE), stroke=False)
        c.setLineWidth(lw * 1.3); c.setStrokeColor(RED if not outline else INK); c.line(cx + 0.1 * u, cy + 0.2 * u, cx + 0.35 * u, cy + 1.1 * u)
    elif name == 'karung':
        p = c.beginPath(); p.moveTo(cx - 0.55 * u, cy + 0.55 * u)
        p.curveTo(cx - 0.85 * u, cy + 0.1 * u, cx - 0.8 * u, cy - 0.85 * u, cx - 0.5 * u, cy - 0.9 * u)
        p.lineTo(cx + 0.5 * u, cy - 0.9 * u)
        p.curveTo(cx + 0.8 * u, cy - 0.85 * u, cx + 0.85 * u, cy + 0.1 * u, cx + 0.55 * u, cy + 0.55 * u)
        p.close(); c.setFillColor(F(col or TAN)); c.drawPath(p, stroke=1, fill=1)
        poly(c, [(cx - 0.55 * u, cy + 0.55 * u), (cx + 0.55 * u, cy + 0.55 * u), (cx + 0.35 * u, cy + 0.9 * u), (cx - 0.35 * u, cy + 0.9 * u)], F(col or TAN))
        c.setFillColor(F(BROWN)); c.rect(cx - 0.58 * u, cy + 0.5 * u, 1.16 * u, 0.1 * u, stroke=1, fill=1)
        text(c, cx, cy - 0.35 * u, 'BERAS', max(6, s * 0.17), 'CB', INK, 'c')
    elif name == 'rumah':
        c.setFillColor(F(col or CREAM)); c.rect(cx - 0.65 * u, cy - 0.85 * u, 1.3 * u, 0.95 * u, stroke=1, fill=1)
        poly(c, [(cx - 0.85 * u, cy + 0.05 * u), (cx + 0.85 * u, cy + 0.05 * u), (cx, cy + 0.85 * u)], F(RED))
        c.setFillColor(F(BROWN)); c.rect(cx - 0.18 * u, cy - 0.85 * u, 0.36 * u, 0.58 * u, stroke=1, fill=1)
        c.setFillColor(F(LBLUE)); c.rect(cx + 0.28 * u, cy - 0.4 * u, 0.25 * u, 0.25 * u, stroke=1, fill=1)
    elif name == 'kitab':
        c.setFillColor(F(col or DGREEN)); c.roundRect(cx - 0.6 * u, cy - 0.85 * u, 1.2 * u, 1.7 * u, 0.08 * u, stroke=1, fill=1)
        c.setStrokeColor(GOLD if not outline else INK); c.setLineWidth(lw * 0.9)
        c.roundRect(cx - 0.48 * u, cy - 0.73 * u, 0.96 * u, 1.46 * u, 0.05 * u, stroke=1, fill=0)
        poly(c, [(cx, cy + 0.32 * u), (cx + 0.26 * u, cy), (cx, cy - 0.32 * u), (cx - 0.26 * u, cy)], F(GOLD))
    elif name == 'matahari':
        c.setStrokeColor(ORANGE if not outline else INK); c.setLineWidth(s / 15)
        for i in range(12):
            a = math.radians(i * 30)
            c.line(cx + 0.62 * u * math.cos(a), cy + 0.62 * u * math.sin(a), cx + 0.95 * u * math.cos(a), cy + 0.95 * u * math.sin(a))
        c.setStrokeColor(INK); c.setLineWidth(lw)
        c.setFillColor(F(col or YELLOW)); c.circle(cx, cy, 0.52 * u, stroke=1, fill=1)
    elif name in ('senang', 'biasa', 'capek'):
        c.setFillColor(F(col or YELLOW)); c.circle(cx, cy, 0.9 * u, stroke=1, fill=1)
        c.setFillColor(INK)
        if name == 'capek':
            c.setLineWidth(lw * 1.4)
            c.line(cx - 0.45 * u, cy + 0.2 * u, cx - 0.18 * u, cy + 0.2 * u); c.line(cx + 0.18 * u, cy + 0.2 * u, cx + 0.45 * u, cy + 0.2 * u)
        else:
            c.circle(cx - 0.3 * u, cy + 0.2 * u, 0.09 * u, stroke=0, fill=1); c.circle(cx + 0.3 * u, cy + 0.2 * u, 0.09 * u, stroke=0, fill=1)
        c.setLineWidth(lw * 1.4)
        if name == 'senang': c.arc(cx - 0.42 * u, cy - 0.6 * u, cx + 0.42 * u, cy + 0.05 * u, 200, 140)
        elif name == 'biasa': c.line(cx - 0.3 * u, cy - 0.32 * u, cx + 0.3 * u, cy - 0.32 * u)
        else: c.arc(cx - 0.32 * u, cy - 0.62 * u, cx + 0.32 * u, cy - 0.2 * u, 20, 140)
    c.restoreState()

def sky_icon(c, k, cx, cy, s):
    """penanda waktu salat: matahari terbit, tinggi, condong, terbenam, malam"""
    u = s / 2.0
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1)
    bg = [Color(0.99, 0.86, 0.72), LBLUE, Color(0.86, 0.92, 0.99), Color(0.99, 0.72, 0.52), NAVY][k]
    c.setFillColor(bg); c.circle(cx, cy, u, stroke=1, fill=1)
    p = c.beginPath(); p.circle(cx, cy, u); c.clipPath(p, stroke=0, fill=0)
    if k == 4:
        poly(c, crescent_pts(cx - 0.1 * u, cy + 0.05 * u, 0.48 * u), YELLOW)
        c.setFillColor(white)
        for (dx, dy) in ((0.45, 0.4), (0.55, -0.25), (-0.5, -0.5)): c.circle(cx + dx * u, cy + dy * u, 0.05 * u, stroke=0, fill=1)
    else:
        sy = [-0.35, 0.35, 0.05, -0.45][k]; sx = [0, 0, 0.35, 0][k]
        c.setFillColor(YELLOW if k < 3 else ORANGE); c.circle(cx + sx * u, cy + sy * u, 0.32 * u, stroke=1, fill=1)
        if k in (0, 3):
            c.setFillColor(DGREEN); c.rect(cx - u, cy - u, 2 * u, 0.55 * u, stroke=1, fill=1)
    c.restoreState()
    c.setStrokeColor(INK); c.setLineWidth(1); c.circle(cx, cy, u, stroke=1, fill=0)



# ================================================================ alat tambahan
class SilCanvas:
    """membungkus kanvas: semua warna jadi warna bayangan (untuk lembar cari bayangan)"""
    def __init__(s, c): s.__dict__['_c'] = c
    def __getattr__(s, n): return getattr(s._c, n)
    def setFillColor(s, *a, **k): s._c.setFillColor(SIL)
    def setStrokeColor(s, *a, **k): s._c.setStrokeColor(SIL)

def piring(c, cx, cy, w, isi=None, n=0, col=None):
    """piring dilihat dari samping atas; isi: 'nasi', 'kurma' (n buah) atau None"""
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(max(0.9, w / 60))
    c.setFillColor(white); c.ellipse(cx - w / 2, cy - w * 0.17, cx + w / 2, cy + w * 0.17, stroke=1, fill=1)
    c.setFillColor(Color(0.92, 0.93, 0.95)); c.ellipse(cx - w * 0.36, cy - w * 0.11, cx + w * 0.36, cy + w * 0.11, stroke=1, fill=1)
    if isi == 'nasi':
        p = c.beginPath(); p.moveTo(cx - w * 0.3, cy - w * 0.02)
        p.curveTo(cx - w * 0.28, cy + w * 0.3, cx + w * 0.28, cy + w * 0.3, cx + w * 0.3, cy - w * 0.02)
        p.close(); c.setFillColor(white); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(GREEN); c.ellipse(cx + w * 0.12, cy + w * 0.0, cx + w * 0.3, cy + w * 0.08, stroke=1, fill=1)
    elif isi == 'kurma' and n:
        s = min(w * 0.22, w * 0.62 / max(n, 1) * 1.3)
        for k in range(n):
            px = cx + (k - (n - 1) / 2) * min(s * 0.75, w * 0.62 / max(n - 1, 1) if n > 1 else 0)
            ricon(c, 'kurma', px, cy + s * 0.25, s, col)
    c.restoreState()

def speech(c, x, y, w, h, msg, size=13):
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1); c.setFillColor(white)
    c.roundRect(x, y, w, h, 8, stroke=1, fill=1)
    p = c.beginPath(); p.moveTo(x + 14, y + 1); p.lineTo(x + 8, y - 10); p.lineTo(x + 26, y + 1)
    c.drawPath(p, stroke=1, fill=1)
    c.setStrokeColor(white); c.setLineWidth(1.6); c.line(x + 15, y + 0.6, x + 25, y + 0.6)
    c.restoreState()
    text(c, x + w / 2, y + h / 2 - size * 0.35, msg, size, 'CB', INK, 'c')

def face(c, kind, cx, cy, r, col=None):
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.3)
    c.setFillColor(col or white); c.circle(cx, cy, r, stroke=1, fill=1)
    c.setFillColor(INK); c.circle(cx - 0.33 * r, cy + 0.22 * r, 0.1 * r, stroke=0, fill=1); c.circle(cx + 0.33 * r, cy + 0.22 * r, 0.1 * r, stroke=0, fill=1)
    c.setLineWidth(1.6)
    if kind == 'senang': c.arc(cx - 0.45 * r, cy - 0.62 * r, cx + 0.45 * r, cy + 0.1 * r, 200, 140)
    else: c.arc(cx - 0.42 * r, cy - 0.62 * r, cx + 0.42 * r, cy - 0.12 * r, 25, 130)
    c.restoreState()

def item(c, sp, cx, cy, s):
    """sp: nama ikon, atau dict(name, col, mirror, scale, sil, piring=n)"""
    if isinstance(sp, str): sp = dict(name=sp)
    s = s * sp.get('scale', 1.0)
    if sp.get('piring') is not None:
        piring(c, cx, cy - s * 0.15, s * 1.15, 'kurma', sp['piring']); return
    cc = SilCanvas(c) if sp.get('sil') else c
    if sp.get('mirror'):
        c.saveState(); c.translate(cx, 0); c.scale(-1, 1); ricon(cc, sp['name'], 0, cy, s, sp.get('col')); c.restoreState()
    else:
        ricon(cc, sp['name'], cx, cy, s, sp.get('col'))

def line_dot(c, x, y):
    c.setFillColor(T['main']); c.setStrokeColor(white); c.setLineWidth(1.2); c.circle(x, y, 5, stroke=1, fill=1)

# huruf tambahan untuk menebalkan kata (satuan sama: garis dasar 0, huruf kecil 1, huruf tinggi 2, ekor p sampai -1)
GLYPHS.update({
 'b': (0.95, [[(0.02, 2.0), (0.02, 0.0)], arc_pts(0.49, 0.5, 0.47, 0.5, 180, 540)]),
 'd': (0.95, [arc_pts(0.45, 0.5, 0.45, 0.5, 0, 360), [(0.92, 2.0), (0.92, 0.0)]]),
 'p': (0.95, [[(0.02, 1.0), (0.02, -1.0)], arc_pts(0.49, 0.5, 0.47, 0.5, 180, 540)]),
 'h': (0.9, [[(0.02, 2.0), (0.02, 0.0)], [(0.02, 0.55)] + arc_pts(0.46, 0.55, 0.44, 0.45, 180, 0) + [(0.9, 0.0)]]),
 'k': (0.78, [[(0.02, 2.0), (0.02, 0.0)], [(0.72, 1.0), (0.02, 0.36)], [(0.26, 0.58), (0.76, 0.0)]]),
 'm': (1.3, [[(0.02, 1.0), (0.02, 0.0)], [(0.02, 0.6)] + arc_pts(0.34, 0.6, 0.32, 0.4, 180, 0) + [(0.66, 0.0)],
             [(0.66, 0.6)] + arc_pts(0.98, 0.6, 0.32, 0.4, 180, 0) + [(1.3, 0.0)]]),
 'r': (0.66, [[(0.02, 1.0), (0.02, 0.0)], [(0.02, 0.5)] + arc_pts(0.42, 0.5, 0.4, 0.5, 180, 55)]),
 's': (0.8, [arc_pts(0.4, 0.75, 0.36, 0.25, 25, 270) + arc_pts(0.4, 0.25, 0.38, 0.25, 90, -155)]),
})

# ================================================================ T1 hitung
T1 = [('kurma', 4, [3, 4, 5]), ('lentera', 3, [3, 2, 4]), ('bintang', 6, [5, 7, 6]),
      ('bulan', 2, [2, 1, 3]), ('gelas', 5, [4, 6, 5]), ('ketupat', 7, [8, 7, 6])]

def p_t1(c, sh, y, ybot):
    y = instr(c, y, 'Ada berapa? Hitung sambil menunjuk, lalu lingkari angkanya.')
    chal_h = 92; gap = 12
    bw = (W - 2 * M - gap) / 2; bh = (y - ybot - chal_h - 3 * gap) / 3
    for i, (name, n, opts) in enumerate(T1):
        r, q = divmod(i, 2); x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        area_h = bh - 54
        pts, s = group_layout(n, bw - 30, area_h, 4)
        s = min(s, 40)
        for (px, py) in pts: ricon(c, name, x + 15 + px, yt - 6 - area_h + py, s)
        span = (bw - 40) / 3
        for k, o in enumerate(opts): number_bubble(c, x + 20 + (k + 0.5) * span, yt - bh + 22, str(o), 16, 19)
    yt = y - 3 * (bh + gap)
    card(c, M, yt - chal_h, W - 2 * M, chal_h, T['tint'], T['mid'])
    text(c, M + 16, yt - 28, 'Tantangan', 15, 'CB', T['main'])
    para(c, 'Di piring ada 2 kurma. Gambar kurma lagi sampai jumlahnya <b>5</b>.', M + 16, yt - 38, 250, sty(13, 17))
    piring(c, W - M - 130, yt - chal_h / 2 - 2, 200, 'kurma', 0)
    for k in range(2): ricon(c, 'kurma', W - M - 175 + k * 26, yt - chal_h / 2 + 8, 26)

# ================================================================ T2 bayangan
T2_L = ['masjid', 'lentera', 'ketupat', 'bulanbintang', 'gelas']
T2_R = ['ketupat', 'gelas', 'masjid', 'lentera', 'bulanbintang']

def p_t2(c, sh, y, ybot):
    y = instr(c, y, 'Gambar ini punya bayangan. Tarik garis dari gambar ke bayangannya.')
    rh = (y - ybot - 6) / 5
    cw = 120
    xl = M + 30; xr = W - M - 30 - cw
    for i in range(5):
        yt = y - i * rh; cy = yt - rh / 2
        card(c, xl, cy - rh / 2 + 6, cw, rh - 12, white, T['mid'])
        card(c, xr, cy - rh / 2 + 6, cw, rh - 12, Color(0.97, 0.97, 0.98), LINE)
        s = min(rh - 30, 84)
        item(c, T2_L[i], xl + cw / 2, cy, s)
        item(c, dict(name=T2_R[i], sil=True), xr + cw / 2, cy, s)
        line_dot(c, xl + cw + 12, cy); line_dot(c, xr - 12, cy)
        text(c, xr + cw + 12, cy - 5, str(i + 1), 13, 'CB', MUTED)

# ================================================================ T3 urutan
def scene(c, kind, x, y, w, h):
    c.saveState()
    p = c.beginPath(); p.roundRect(x, y, w, h, 8); c.clipPath(p, stroke=0, fill=0)
    bg = {'sahur': NAVY, 'siang': LBLUE, 'azan': Color(0.99, 0.72, 0.50), 'buka': Color(0.99, 0.90, 0.76)}[kind]
    c.setFillColor(bg); c.rect(x, y, w, h, stroke=0, fill=1)
    gy = y + h * 0.28
    if kind == 'sahur':
        ricon(c, 'bulan', x + w * 0.8, y + h * 0.76, h * 0.3)
        c.setFillColor(white)
        for (dx, dy) in ((0.15, 0.85), (0.32, 0.7), (0.55, 0.88), (0.6, 0.62), (0.22, 0.55)): c.circle(x + dx * w, y + dy * h, 1.8, stroke=0, fill=1)
        c.setFillColor(BROWN); c.setStrokeColor(INK); c.setLineWidth(1); c.rect(x - 2, y - 2, w + 4, gy - y + 2, stroke=1, fill=1)
        piring(c, x + w * 0.38, gy + 6, w * 0.4, 'nasi')
        ricon(c, 'gelas', x + w * 0.74, gy + h * 0.1, h * 0.22, LBLUE)
    elif kind == 'siang':
        ricon(c, 'matahari', x + w * 0.78, y + h * 0.75, h * 0.32)
        c.setFillColor(Color(0.60, 0.83, 0.48)); c.setStrokeColor(INK); c.setLineWidth(1); c.rect(x - 2, y - 2, w + 4, gy - y + 2, stroke=1, fill=1)
        icon(c, 'buku', x + w * 0.32, gy + h * 0.12, h * 0.28)
        icon(c, 'bola', x + w * 0.66, gy + h * 0.1, h * 0.22)
    elif kind == 'azan':
        c.setFillColor(ORANGE); c.setStrokeColor(INK); c.setLineWidth(1); c.circle(x + w * 0.22, gy, h * 0.14, stroke=1, fill=1)
        c.setFillColor(Color(0.38, 0.62, 0.36)); c.rect(x - 2, y - 2, w + 4, gy - y + 2, stroke=1, fill=1)
        ricon(c, 'masjid', x + w * 0.62, gy + h * 0.26, h * 0.56)
    else:
        c.setFillColor(BROWN); c.setStrokeColor(INK); c.setLineWidth(1); c.rect(x - 2, y - 2, w + 4, gy - y + 2, stroke=1, fill=1)
        ricon(c, 'lentera', x + w * 0.84, y + h * 0.74, h * 0.3)
        piring(c, x + w * 0.46, gy + 6, w * 0.42, 'kurma', 3)
        ricon(c, 'gelas', x + w * 0.8, gy + h * 0.1, h * 0.22, ORANGE)
    c.restoreState()
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.roundRect(x, y, w, h, 8, stroke=1, fill=0)

T3_ORDER = [('buka', 'Berbuka puasa'), ('sahur', 'Makan sahur'), ('azan', 'Azan magrib'), ('siang', 'Belajar dan bermain')]
T3_KEY = {'sahur': 1, 'siang': 2, 'azan': 3, 'buka': 4}

def p_t3(c, sh, y, ybot):
    y = instr(c, y, 'Mana yang lebih dulu? Tulis angka 1, 2, 3, 4 di kotak. Boleh juga ditunjuk saja.')
    gap = 14
    bw = (W - 2 * M - gap) / 2; bh = 150
    for i, (k, cap) in enumerate(T3_ORDER):
        r, q = divmod(i, 2); x = M + q * (bw + gap); yt = y - r * (bh + 30 + gap)
        scene(c, k, x, yt - bh, bw, bh)
        c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(2); c.roundRect(x + 10, yt - 44, 34, 34, 6, stroke=1, fill=1)
        text(c, x + bw / 2, yt - bh - 20, cap, 13.5, 'CB', INK, 'c')
    y = y - 2 * (bh + 30 + gap) + 4
    y = instr(c, y, 'Kapan waktunya? Tarik garis ke gambar langit yang tepat.', 'Ayo!')
    rows = 3; rh = (y - ybot - 4) / rows
    left = [('Sahur', 'nasi'), ('Berbuka', 'kurma')]
    sky = [1, 4, 3]
    ss = min(rh - 10, 62)
    for i, (lab, isi) in enumerate(left):
        cy = y - rh * (i + 0.5) - rh * 0.5
        card(c, M + 30, cy - rh / 2 + 6, 170, rh - 12, white, T['mid'])
        piring(c, M + 80, cy - 4, 70, isi, 3 if isi == 'kurma' else 0)
        text(c, M + 130, cy - 6, lab, 15, 'CB')
        line_dot(c, M + 212, cy)
    for i, k in enumerate(sky):
        cy = y - rh * (i + 0.5)
        sky_icon(c, k, W - M - 80, cy, ss)
        line_dot(c, W - M - 80 - ss / 2 - 14, cy)

# ================================================================ T4 tabel puasa
def star_shape(c, cx, cy, ro, fill=None, half=False, dash=True):
    pts = star_pts(cx, cy, ro, ro * 0.42)
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close()
    c.saveState(); c.setStrokeColor(Color(0.80, 0.58, 0.08)); c.setLineWidth(1.5)
    c.setFillColor(white); c.drawPath(p, stroke=0, fill=1)
    if fill is not None:
        c.saveState(); c.clipPath(p, stroke=0, fill=0)
        c.setFillColor(fill)
        if half: c.rect(cx - ro, cy - ro, ro, 2 * ro, stroke=0, fill=1)
        else: c.rect(cx - ro, cy - ro, 2 * ro, 2 * ro, stroke=0, fill=1)
        c.restoreState()
    c.drawPath(p, stroke=1, fill=0)
    if dash:
        c.setDash(2, 3); c.setLineWidth(0.8); c.setStrokeColor(GRAY); c.line(cx, cy - ro * 0.8, cx, cy + ro); c.setDash()
    c.restoreState()

def p_t4(c, sh, y, ybot):
    y = instr(c, y, 'Setiap hari berlatih puasa, warnai satu bintang.')
    lh = 58
    card(c, M, y - lh, W - 2 * M, lh, T['tint'], T['mid'])
    leg = [(YELLOW, False, 'Puasa sampai magrib:', 'warnai semua'), (YELLOW, True, 'Puasa setengah hari:', 'warnai separuh'), (None, False, 'Belum puasa:', 'tidak apa-apa')]
    cw = (W - 2 * M) / 3
    for i, (f, hf, a, b) in enumerate(leg):
        x = M + i * cw
        star_shape(c, x + 30, y - lh / 2, 20, f, hf, dash=(f is None or hf))
        text(c, x + 58, y - lh / 2 + 3, a, 11, 'CB'); text(c, x + 58, y - lh / 2 - 11, b, 11, 'C', MUTED)
    y -= lh + 10
    foot = 40
    cols, rows = 6, 5
    gx = 7
    cwid = (W - 2 * M - (cols - 1) * gx) / cols
    chh = (y - ybot - foot - (rows - 1) * gx) / rows
    for d in range(30):
        r, q = divmod(d, cols)
        x = M + q * (cwid + gx); yt = y - r * (chh + gx)
        card(c, x, yt - chh, cwid, chh, white, T['mid'])
        c.setFillColor(T['main']); c.circle(x + 15, yt - 15, 10.5, stroke=0, fill=1)
        text(c, x + 15, yt - 19.5, str(d + 1), 11.5, 'CB', white, 'c')
        star_shape(c, x + cwid / 2, yt - chh / 2 - 4, min(cwid, chh) * 0.34)
    y = y - rows * (chh + gx) + gx - 12
    text(c, M, y - 18, 'Bintang yang sudah kuwarnai:', 13, 'CB')
    c.setStrokeColor(MUTED); c.setDash(1, 2); c.line(M + 182, y - 20, M + 250, y - 20); c.setDash()
    text(c, W - M, y - 18, 'Ramadan ada 29 atau 30 hari.', 11, 'CI', MUTED, 'r')

# ================================================================ T5 tebalkan kata
T5 = [('buka', ('piring', 'kurma')), ('puasa', ('ricon', 'bulanbintang')), ('sahur', ('piring', 'nasi')),
      ('kurma', ('ricon', 'kurma')), ('doa', ('ricon', 'kitab'))]

def p_t5(c, sh, y, ybot):
    y = instr(c, y, 'Kita baca bersama, lalu tebalkan katanya. Mulai dari titik hijau, ya!')
    avail = y - ybot - 4
    rh = avail / len(T5)
    x0 = M + 70
    wmax = max(glyph_w(w) for w, _ in T5)
    u = min(24, (W - M - x0 - 12) / (3 * wmax + 2 * 0.9 + 0.6), rh / 3.5)
    for i, (word, (kind, nm)) in enumerate(T5):
        yt = y - i * rh
        base = yt - rh + u * 1.15
        cyi = base + u * 1.1
        if kind == 'piring': piring(c, M + 30, cyi - 6, 52, nm, 3 if nm == 'kurma' else 0)
        else: ricon(c, nm, M + 30, cyi + 4, 38)
        text(c, M + 30, base - u * 0.85, word, 12, 'CB', T['main'], 'c')
        guide_lines(c, x0 - 4, W - M, base, u)
        c.saveState(); c.setStrokeColor(LINE); c.setLineWidth(0.5); c.setDash(2, 3); c.line(x0 - 4, base - u, W - M, base - u); c.restoreState()
        draw_glyph(c, word, x0 + 4, base, u, 'solid', T['main'])
        cell = (glyph_w(word) + 0.9) * u
        xx = x0 + 4 + cell
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(xx - u * 0.45, base - u, xx - u * 0.45, base + 2 * u + 4)
        while xx + glyph_w(word) * u < W - M - 2:
            draw_glyph(c, word, xx, base, u, 'trace')
            xx += cell

# ================================================================ T6 pola
T6 = [
    (['bulan', 'bintang', 'bulan', 'bintang', 'bulan'], ['bulan', 'lentera', 'bintang'], 2),
    (['kurma', 'kurma', 'gelas', 'kurma', 'kurma'], ['gelas', 'kurma', 'ketupat'], 0),
    (['lentera', 'ketupat', 'bintang', 'lentera', 'ketupat'], ['lentera', 'bintang', 'ketupat'], 1),
    ([dict(name='lentera', col=RED), dict(name='lentera', col=YELLOW)] * 2 + [dict(name='lentera', col=RED)],
     [dict(name='lentera', col=RED), dict(name='lentera', col=GREEN), dict(name='lentera', col=YELLOW)], 2),
    (['masjid', 'bulan', 'bulan', 'masjid', 'bulan'], ['bulan', 'masjid', 'bintang'], 0),
]

def p_t6(c, sh, y, ybot):
    y = instr(c, y, 'Lihat polanya. Lingkari gambar yang datang berikutnya.')
    chal = 120
    rh = (y - ybot - chal - 10) / len(T6)
    for i, (seq, opts, ans) in enumerate(T6):
        yt = y - i * rh; cy = yt - rh / 2
        card(c, M, yt - rh + 5, W - 2 * M, rh - 10, white, T['mid'])
        s = min(rh - 30, 44)
        x = M + 30
        for sp in seq:
            item(c, sp, x, cy, s); x += s + 13
        c.setFillColor(T['tint']); c.setStrokeColor(T['main']); c.setLineWidth(1.6); c.setDash(4, 3)
        c.roundRect(x - s / 2 - 4, cy - s / 2 - 6, s + 8, s + 12, 6, stroke=1, fill=1); c.setDash()
        text(c, x, cy - 10, '?', 28, 'CB', T['main'], 'c')
        c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(x + s / 2 + 16, yt - rh + 14, x + s / 2 + 16, yt - 14)
        ox = x + s / 2 + 44
        for k, sp in enumerate(opts):
            item(c, sp, ox + k * (s + 18), cy, s * 0.9)
    y = y - len(T6) * rh - 4
    card(c, M, y - chal, W - 2 * M, chal, T['tint'], T['mid'])
    text(c, M + 16, y - 24, 'Tantangan: buat polamu sendiri! Gambar atau warnai bulatannya.', 13, 'CB', T['main'])
    for k in range(8):
        cx = M + 50 + k * (W - 2 * M - 60) / 8
        c.setStrokeColor(GRAY); c.setFillColor(white); c.setLineWidth(1.4); c.circle(cx, y - chal / 2 - 14, 22, stroke=1, fill=1)

# ================================================================ T7 mana yang beda
T7 = [
    ([dict(name='lentera', col=RED)] * 4, 2, dict(name='lentera', col=GREEN), 'warnanya'),
    ([dict(name='bulan')] * 4, 0, dict(name='bulan', mirror=True), 'arahnya'),
    ([dict(name='ketupat')] * 4, 3, dict(name='ketupat', scale=0.62), 'besarnya'),
    ([dict(name='gelas', col=ORANGE)] * 4, 1, dict(name='gelas', col=white), 'gelasnya kosong'),
    ([dict(name='kurma', piring=3)] * 4, 2, dict(name='kurma', piring=2), 'jumlah kurmanya'),
]

def p_t7(c, sh, y, ybot):
    y = instr(c, y, 'Satu gambar berbeda dari yang lain. Lingkari yang berbeda!')
    rh = (y - ybot - 4) / len(T7)
    gap = 12
    bw = (W - 2 * M - 40 - 3 * gap) / 4
    for i, (base, pos, odd, _) in enumerate(T7):
        yt = y - i * rh; cy = yt - rh / 2
        number_bubble(c, M + 14, cy, str(i + 1), 13, 15)
        for k in range(4):
            x = M + 40 + k * (bw + gap)
            card(c, x, yt - rh + 6, bw, rh - 12, white, T['mid'])
            sp = odd if k == pos else base[k]
            item(c, sp, x + bw / 2, cy, min(rh - 34, 70))

# ================================================================ T8 adab
T8 = [
    ('bismillah', 'Sebelum makan sahur dan berbuka, berdoa dulu: <b>Bismillah</b>.', 'baik'),
    ('kurma_air', 'Berbuka dengan kurma dan minum air putih.', 'baik'),
    ('buang', 'Mengambil makanan banyak-banyak, lalu dibuang.', 'kurang'),
    ('berbagi', 'Berbagi takjil dengan teman dan tetangga.', 'baik'),
    ('rebut', 'Berebut makanan dengan adik.', 'kurang'),
    ('alhamdulillah', 'Sesudah makan, ucapkan <b>Alhamdulillah</b>.', 'baik'),
]

def adab_icon(c, k, cx, cy, s):
    if k == 'bismillah':
        piring(c, cx, cy - s * 0.3, s * 0.85, 'nasi'); speech(c, cx - s * 0.55, cy + s * 0.05, s * 1.1, s * 0.34, 'Bismillah', 11)
    elif k == 'alhamdulillah':
        piring(c, cx, cy - s * 0.3, s * 0.85, None); speech(c, cx - s * 0.62, cy + s * 0.05, s * 1.24, s * 0.34, 'Alhamdulillah', 11)
    elif k == 'kurma_air':
        piring(c, cx - s * 0.18, cy - s * 0.2, s * 0.7, 'kurma', 2); ricon(c, 'gelas', cx + s * 0.38, cy - s * 0.05, s * 0.42, LBLUE)
    elif k == 'berbagi':
        ricon(c, 'gelas', cx - s * 0.3, cy - s * 0.12, s * 0.42, ORANGE); ricon(c, 'gelas', cx + s * 0.3, cy - s * 0.12, s * 0.42, ORANGE)
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1); heart(c, cx, cy + s * 0.3, s * 0.28, PINK); c.restoreState()
    elif k == 'buang':
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1)
        poly(c, [(cx + s * 0.05, cy + s * 0.15), (cx + s * 0.55, cy + s * 0.15), (cx + s * 0.48, cy - s * 0.45), (cx + s * 0.12, cy - s * 0.45)], GRAY)
        c.setFillColor(GRAY); c.rect(cx + s * 0.0, cy + s * 0.15, s * 0.6, s * 0.08, stroke=1, fill=1)
        for xx in (0.22, 0.3, 0.38): c.line(cx + s * xx, cy + s * 0.05, cx + s * xx, cy - s * 0.35)
        c.restoreState()
        piring(c, cx - s * 0.32, cy - s * 0.05, s * 0.6, 'nasi')
    elif k == 'rebut':
        piring(c, cx, cy - s * 0.15, s * 0.75, 'kurma', 3)
        c.saveState(); c.setStrokeColor(RED); c.setLineWidth(2)
        for sx in (-1, 1):
            c.line(cx + sx * s * 0.5, cy + s * 0.35, cx + sx * s * 0.42, cy + s * 0.18)
            c.line(cx + sx * s * 0.42, cy + s * 0.18, cx + sx * s * 0.55, cy + s * 0.12)
            c.line(cx + sx * s * 0.55, cy + s * 0.12, cx + sx * s * 0.46, cy - s * 0.02)
        c.restoreState()

def p_t8(c, sh, y, ybot):
    y = instr(c, y, 'Kita dengarkan ceritanya. Kalau baik, lingkari wajah senyum. Kalau kurang baik, lingkari wajah sedih.')
    gap = 12
    bw = (W - 2 * M - gap) / 2; bh = (y - ybot - 2 * gap) / 3
    for i, (k, msg, _) in enumerate(T8):
        r, q = divmod(i, 2); x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T['mid'])
        number_bubble(c, x + 18, yt - 18, str(i + 1), 11, 13)
        st = sty(12, 15, align=1); th = para_h(msg, bw - 28, st)
        ty = yt - bh + 52 + th
        adab_icon(c, k, x + bw / 2, (yt - 8 + ty) / 2 - 4, min(yt - ty - 22, 92))
        para(c, msg, x + 14, ty, bw - 28, st)
        face(c, 'senang', x + bw / 2 - 34, yt - bh + 26, 17, YELLOW)
        face(c, 'sedih', x + bw / 2 + 34, yt - bh + 26, 17, LBLUE)

# ================================================================ T9 warnai sesuai angka
T9_KEY = [(1, 'merah', RED), (2, 'kuning', YELLOW), (3, 'hijau', GREEN), (4, 'biru', BLUE), (5, 'cokelat', BROWN)]

def num(c, x, y, n, size=15):
    text(c, x, y - size * 0.35, str(n), size, 'CB', INK, 'c')

def p_t9(c, sh, y, ybot):
    y = instr(c, y, 'Warnai sesuai angkanya. Angka 1 merah, 2 kuning, 3 hijau, 4 biru, 5 cokelat.')
    kh = 40
    cw = (W - 2 * M) / 5
    for i, (n, nm, col) in enumerate(T9_KEY):
        x = M + i * cw
        c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(1); c.roundRect(x + 6, y - kh + 4, 30, 30, 6, stroke=1, fill=1)
        text(c, x + 21, y - kh + 13, str(n), 15, 'CB', white if n in (1, 4, 5) else INK, 'c')
        text(c, x + 42, y - kh + 14, nm, 13, 'CB')
    y -= kh + 6
    x0, x1, y0, y1 = M, W - M, ybot + 2, y
    lw = 2.0
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(lw); c.setLineJoin(1); c.setFillColor(white)
    c.roundRect(x0, y0, x1 - x0, y1 - y0, 10, stroke=1, fill=1)
    hh = y1 - y0; ww = x1 - x0
    gy = y0 + hh * 0.22
    # tanah
    p = c.beginPath(); p.moveTo(x0, gy); p.curveTo(x0 + ww * 0.3, gy + 18, x0 + ww * 0.7, gy - 14, x1, gy + 6)
    c.drawPath(p, stroke=1, fill=0)
    num(c, x0 + 40, y0 + 30, 3); num(c, x1 - 40, y0 + 30, 3)
    # bulan dan bintang
    poly(c, crescent_pts(x0 + ww * 0.16, y1 - hh * 0.17, hh * 0.1), white)
    num(c, x0 + ww * 0.16 - hh * 0.065, y1 - hh * 0.17, 2)
    for (fx, fy, r) in ((0.42, 0.88, 0.04), (0.6, 0.8, 0.03), (0.84, 0.9, 0.045)):
        poly(c, star_pts(x0 + fx * ww, y0 + fy * hh, r * hh, r * hh * 0.45), white)
        num(c, x0 + fx * ww, y0 + fy * hh - (1 if r > 0.035 else 0), 2, 12 if r > 0.035 else 9)
    num(c, x0 + ww * 0.32, y1 - hh * 0.1, 4); num(c, x0 + ww * 0.7, y1 - hh * 0.2, 4); num(c, x0 + ww * 0.5, y1 - hh * 0.32, 4)
    # beduk: kaki penyangga
    bx0, bx1 = x0 + ww * 0.2, x0 + ww * 0.74
    by = y0 + hh * 0.5; br = hh * 0.17
    legs = [(bx0 + 20, gy - 4, bx0 + 70, by - br + 4), (bx0 + 130, gy - 6, bx0 + 80, by - br + 4),
            (bx1 - 120, gy - 6, bx1 - 80, by - br + 4), (bx1 - 20, gy + 2, bx1 - 70, by - br + 4)]
    for (ax, ay, bxx, byy) in legs:
        dx, dy = bxx - ax, byy - ay; L = math.hypot(dx, dy); nx, ny = -dy / L * 7, dx / L * 7
        poly(c, [(ax - nx, ay - ny), (ax + nx, ay + ny), (bxx + nx, byy + ny), (bxx - nx, byy - ny)], white)
    c.setFillColor(white); c.rect(bx0 + 20, by - br - 6, bx1 - bx0 - 40, 14, stroke=1, fill=1)
    num(c, bx0 + 24, gy + 28, 1, 12); num(c, bx1 - 24, gy + 30, 1, 12); num(c, (bx0 + bx1) / 2, by - br + 1, 1, 11)
    # badan beduk
    hw = br * 0.38
    p = c.beginPath(); p.moveTo(bx0, by + br)
    p.curveTo(bx0 + (bx1 - bx0) * 0.3, by + br * 1.18, bx0 + (bx1 - bx0) * 0.7, by + br * 1.18, bx1, by + br)
    p.lineTo(bx1, by - br)
    p.curveTo(bx0 + (bx1 - bx0) * 0.7, by - br * 1.18, bx0 + (bx1 - bx0) * 0.3, by - br * 1.18, bx0, by - br)
    p.close(); c.setFillColor(white); c.drawPath(p, stroke=1, fill=1)
    c.setLineWidth(1.2)
    for t in (0.33, 0.66):
        xx = bx0 + (bx1 - bx0) * t
        c.line(xx, by + br * 1.13, xx, by - br * 1.13)
    c.setLineWidth(lw)
    num(c, bx0 + (bx1 - bx0) * 0.17, by, 5); num(c, bx0 + (bx1 - bx0) * 0.5, by, 5); num(c, bx0 + (bx1 - bx0) * 0.83 - 12, by, 5)
    # kulit beduk (kanan)
    c.setFillColor(white); c.ellipse(bx1 - hw, by - br, bx1 + hw, by + br, stroke=1, fill=1)
    c.setLineWidth(1.0)
    for k in range(12):
        a = math.radians(k * 30); c.circle(bx1 + hw * 0.82 * math.cos(a), by + br * 0.88 * math.sin(a), 2, stroke=1, fill=0)
    c.setLineWidth(lw)
    num(c, bx1, by, 2)
    # pemukul
    c.saveState(); c.translate(bx1 + hw + 20, by + br * 0.3); c.rotate(-35)
    c.setFillColor(white); c.roundRect(-4, -br * 0.9, 8, br * 1.1, 3, stroke=1, fill=1); c.circle(0, br * 0.25, 11, stroke=1, fill=1)
    c.restoreState()
    num(c, bx1 + hw + 20 + br * 0.15, by + br * 0.3 + br * 0.2 - 4, 5, 10)
    c.restoreState()

# ================================================================ T10 hubungkan titik
MASJID_PTS = [(-1.0, 0.0), (-1.0, 1.6), (-0.9, 1.95), (-0.8, 1.6), (-0.8, 0.9), (-0.55, 0.9), (-0.45, 1.4), (0.0, 1.78),
              (0.45, 1.4), (0.55, 0.9), (0.8, 0.9), (0.8, 1.6), (0.9, 1.95), (1.0, 1.6), (1.0, 0.0)]

def dots(c, pts, offs, size=13):
    for i, ((x, y), (ox, oy)) in enumerate(zip(pts, offs)):
        c.setFillColor(INK); c.circle(x, y, 3.6, stroke=0, fill=1)
        if i == 0: c.setFillColor(START); c.circle(x, y, 5, stroke=0, fill=1)
        text(c, x + ox, y + oy - size * 0.35, str(i + 1), size, 'CB', T['main'], 'c')

def p_t10(c, sh, y, ybot):
    y = instr(c, y, 'Sambungkan titiknya mulai dari angka 1, urut sampai habis. Gambar apa yang muncul? Lalu warnai.')
    # bintang 1-10 (TK A) dan masjid 1-15 (TK B)
    ph = (y - ybot) * 0.36
    card(c, M, y - ph, W - 2 * M, ph, T['tint'], T['mid'])
    text(c, M + 14, y - 22, 'Mulai: angka 1 sampai 10', 12.5, 'CB', T['main'])
    scx, scy, ro = M + (W - 2 * M) * 0.42, y - ph / 2 - 6, ph * 0.4
    spts = star_pts(scx, scy, ro, ro * 0.45)
    offs = []
    for (x, yy) in spts:
        dx, dy = x - scx, yy - scy; L = math.hypot(dx, dy) or 1
        offs.append((dx / L * 15, dy / L * 15))
    dots(c, spts, offs, 12)
    ricon(c, 'bulan', W - M - 70, y - ph / 2, ph * 0.42, None, outline=True)
    y -= ph + 12
    ph2 = y - ybot
    card(c, M, y - ph2, W - 2 * M, ph2, white, T['mid'])
    text(c, M + 14, y - 22, 'Lebih seru: angka 1 sampai 15', 12.5, 'CB', T['main'])
    sc = min((W - 2 * M) * 0.36, (ph2 - 70) / 2.15)
    mx, base = W / 2, y - ph2 + 40
    pts = [(mx + a * sc, base + b * sc) for a, b in MASJID_PTS]
    offs = [(-14, 4), (-14, 0), (0, 13), (14, 2), (6, 12), (-6, 12), (-14, 6), (16, 4), (14, 6), (6, 12), (-6, 12), (-14, 2), (0, 13), (14, 0), (14, 4)]
    c.setStrokeColor(DGREEN); c.setLineWidth(2.2); c.line(M + 20, base, W - M - 20, base)
    # hiasan yang sudah ada: pintu, jendela, bulan di puncak kubah
    c.setStrokeColor(GRAY); c.setLineWidth(1.2); c.setFillColor(white)
    for (cxx, w2, h2) in ((0, 0.3, 0.6), (-0.45, 0.16, 0.32), (0.45, 0.16, 0.32)):
        p = c.beginPath(); x2 = mx + cxx * sc - w2 * sc / 2; bb = base + (0 if cxx == 0 else 0.25 * sc)
        p.moveTo(x2, bb); p.lineTo(x2, bb + h2 * sc - w2 * sc / 2)
        p.arcTo(x2, bb + h2 * sc - w2 * sc, x2 + w2 * sc, bb + h2 * sc, 180, -180); p.lineTo(x2 + w2 * sc, bb)
        c.drawPath(p, stroke=1, fill=0)
    c.setStrokeColor(GRAY); c.line(mx, base + 1.78 * sc, mx, base + 1.95 * sc)
    c.saveState(); c.setStrokeColor(GRAY); c.setLineWidth(1.2); poly(c, crescent_pts(mx, base + 2.03 * sc, 0.08 * sc), white); c.restoreState()
    dots(c, pts, offs, 13)
    text(c, W - M - 16, y - ph2 + 14, 'Dari 15, tarik garis ke titik 1 untuk menutup gambar.', 10.5, 'CI', MUTED, 'r')

# ================================================================ daftar lembar
SHEETS = [
 dict(code='T1', kind='BERHITUNG', title='Hitung Kurma', sub='Membilang benda 1-8 dan mengenal lambang bilangan', fn=p_t1,
      tips='Minta anak menunjuk satu per satu sambil menyebut angkanya. Untuk TK A cukup kotak yang jumlahnya sampai 5; bintang dan ketupat untuk TK B.',
      kunci='kurma 4, lentera 3, bintang 6, bulan 2, gelas 5, ketupat 7. Tantangan: anak menggambar 3 kurma lagi.',
      amati='anak menunjuk satu benda untuk satu sebutan angka, dan tahu angka terakhir adalah jumlahnya.'),
 dict(code='T2', kind='MENGAMATI', title='Cari Bayangannya', sub='Mencocokkan gambar dengan bentuk bayangannya', fn=p_t2,
      tips='Tanyakan bagian mana yang membuat anak yakin, misalnya kubah masjid atau ekor ketupat. Garis tidak harus lurus.',
      kunci='masjid ke bayangan 3, lentera ke 4, ketupat ke 1, bulan dan bintang ke 5, gelas ke 2 (bayangan dihitung dari atas).',
      amati='anak bisa menyebut ciri bentuk yang sama, bukan hanya menebak.'),
 dict(code='T3', kind='IBADAH', title='Satu Hari Puasa', sub='Mengurutkan kegiatan dari sahur sampai berbuka', fn=p_t3,
      tips='Ceritakan urutan hari puasa di rumah Anda. Anak usia ini belum wajib berpuasa, jadi cukup dikenalkan bahwa orang yang berpuasa makan sahur sebelum subuh dan berbuka saat magrib.',
      kunci='Berbuka puasa 4, Makan sahur 1, Azan magrib 3, Belajar dan bermain 2. Sahur ke langit malam, berbuka ke langit senja.',
      amati='anak bisa menceritakan urutannya dengan kata sendiri: pertama, lalu, terakhir.'),
 dict(code='T4', kind='IBADAH', title='Bintang Puasaku', sub='Tabel latihan puasa bergambar untuk satu bulan', fn=p_t4,
      tips='Latihan puasa boleh bertahap, misalnya sampai zuhur dulu. Pastikan anak cukup minum saat sahur dan berbuka, dan hentikan bila anak lemas atau sakit. Tempel lembar ini di dinding.',
      kunci='tidak ada jawaban benar atau salah. Hitung bersama bintang yang sudah diwarnai di akhir bulan.',
      amati='anak mau berlatih dengan senang, berapa pun bintangnya. Pujilah usahanya, bukan jumlahnya.'),
 dict(code='T5', kind='MENULIS', title='Tebalkan Kata', sub='Menebalkan kata pendek: buka, puasa, sahur, kurma, doa', fn=p_t5,
      tips='Bacakan katanya dulu, lalu ajak anak menyebut bunyi hurufnya sambil menebalkan. Cukup satu atau dua kata sekali duduk bila anak cepat lelah.',
      kunci='tidak ada kunci. Perhatikan arah menulis: mulai dari titik hijau, dari atas ke bawah.',
      amati='garis anak mengikuti titik-titik dan pensil dipegang dengan tiga jari.'),
 dict(code='T6', kind='BERHITUNG', title='Pola Ramadan', sub='Melanjutkan pola AB, AAB, ABC, dan pola warna', fn=p_t6,
      tips='Ajak anak menyebut polanya dengan suara, misalnya bulan, bintang, bulan, bintang. Lalu minta anak membuat pola sendiri dengan krayon.',
      kunci='1 bintang, 2 gelas, 3 bintang, 4 lentera kuning, 5 bulan.',
      amati='anak bisa menjelaskan mengapa gambar itu yang datang berikutnya.'),
 dict(code='T7', kind='MENGAMATI', title='Mana yang Beda?', sub='Melihat beda warna, arah, besar, isi, dan jumlah', fn=p_t7,
      tips='Biarkan anak menjelaskan bedanya dengan kata sendiri: warnanya, besarnya, arahnya, atau jumlahnya.',
      kunci='1 lentera ketiga (warnanya), 2 bulan pertama (arahnya), 3 ketupat keempat (besarnya), 4 gelas kedua (kosong), 5 piring ketiga (kurmanya 2, yang lain 3).',
      amati='anak menemukan bedanya dan bisa menyebut apa yang berbeda.'),
 dict(code='T8', kind='IBADAH', title='Adab Makan dan Berbuka', sub='Mengenal perbuatan baik saat sahur dan berbuka', fn=p_t8,
      tips='Bacakan tiap kalimat, lalu tanyakan alasannya. Bismillah dan Alhamdulillah bisa dipraktikkan bersama setiap makan sahur dan berbuka.',
      kunci='wajah senyum: 1, 2, 4, 6. Wajah sedih: 3 dan 5.',
      amati='anak bisa memberi alasan sederhana, misalnya makanan jangan dibuang karena sayang.'),
 dict(code='T9', kind='SENI', title='Warnai Beduk', sub='Mewarnai sesuai angka', fn=p_t9,
      tips='Di banyak masjid di Indonesia, beduk dipukul sebagai tanda masuk waktu salat, termasuk magrib saat orang berbuka. Siapkan krayon lima warna.',
      kunci='1 merah (penyangga), 2 kuning (bulan, bintang, kulit beduk), 3 hijau (tanah), 4 biru (langit), 5 cokelat (badan beduk dan pemukul).',
      amati='anak mencocokkan angka dengan warna dan mewarnai di dalam garis.'),
 dict(code='T10', kind='BERHITUNG', title='Hubungkan Titik', sub='Mengurutkan angka 1-10 dan 1-15', fn=p_t10,
      tips='TK A boleh mulai dari bintang 1 sampai 10. Masjid 1 sampai 15 untuk anak yang sudah mengenal angka belasan. Bantu tunjukkan angka berikutnya bila anak bingung.',
      kunci='gambar atas bintang, gambar bawah masjid berkubah dengan dua menara.',
      amati='anak bisa mencari angka berikutnya sendiri dan menyebutnya.'),
]

# ================================================================ halaman
def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

def build_cover(c):
    global T; T = THEMES['IBADAH']
    band = 310
    c.setFillColor(Color(0.13, 0.20, 0.40)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(THEMES)
    for k, key in enumerate(keys):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    c.setFillColor(white)
    for (fx, fy) in ((0.55, 0.9), (0.62, 0.72), (0.48, 0.66), (0.9, 0.62), (0.7, 0.95), (0.35, 0.93)):
        c.circle(fx * W, H - band + fy * band, 2, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', YELLOW)
    text(c, M + 4, H - 120, 'Ramadan TK/PAUD', 46, 'CB', white)
    text(c, M + 4, H - 152, 'Bermain dan belajar menyambut bulan puasa', 16, 'C', white)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  usia 4-6 tahun  \u00b7  panduan orang tua', 14, 'CB', Color(0.78, 0.84, 0.95))
    ricon(c, 'bulanbintang', W - M - 70, H - 85, 100)
    for (nm, x, s, col) in [('masjid', M + 70, 96, None), ('lentera', M + 160, 52, YELLOW), ('ketupat', M + 235, 56, None),
                            ('kurma', M + 300, 46, None), ('gelas', M + 360, 50, ORANGE), ('bintang', M + 420, 44, None)]:
        ricon(c, nm, x, H - 258, s, col)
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
            '3. Siapkan pensil dan krayon. Titik hijau menunjukkan tempat mulai.<br/>'
            '4. Lembar T4 dipakai sebulan penuh, tempel di dinding. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Anak usia TK belum wajib berpuasa. Lembar ini mengenalkan suasana Ramadan sambil berlatih membilang, mengamati, dan menulis, bukan untuk tes. '
            'Ramadan 1448 H diperkirakan mulai sekitar 8 Februari 2027; tanggal pastinya menunggu penetapan pemerintah. '
            'Untuk anak SD, tersedia seri Kegiatan Ramadan SD di deswara.id/worksheet.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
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
    y -= 4
    st2 = sty(10.4, 13.6)
    msg = ('<b>Punya bimbel, TPQ, atau kelas PAUD?</b> Catat kehadiran dan perkembangan anak, kirim laporan ke orang tua, '
           'dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.')
    h = para_h(msg, W - 2 * M - 24, st2) + 16
    c.setFillColor(THEMES['IBADAH']['tint']); c.setStrokeColor(THEMES['IBADAH']['mid']); c.roundRect(M, y - h, W - 2 * M, h, 7, stroke=1, fill=1)
    para(c, msg, M + 12, y - 8, W - 2 * M - 24, st2)
    if y - h < M + 20: print('KUNCI OVERFLOW', y - h, file=sys.stderr)
    footer(c, 'Kunci dan panduan')

def make(path, pages, title):
    c = canvas.Canvas(path, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in pages:
        p(c); c.showPage()
    c.save()

if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci]
    make(os.path.join(out, 'Ramadan-TK-PAUD-lengkap.pdf'), pages, 'Ramadan TK/PAUD - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-').replace('?', '')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Ramadan TK/PAUD - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - Ramadan TK/PAUD - deswara.id')
    print('ok')
