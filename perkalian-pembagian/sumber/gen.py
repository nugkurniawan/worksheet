# -*- coding: utf-8 -*-
# deswara.id/worksheet: Perkalian dan Pembagian kelas 2-3 SD (P1-P10). Gambar dasar diambil dari sumber seri Calistung TK.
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


# ================================================================ seri perkalian dan pembagian
SERIES = 'PERKALIAN DAN PEMBAGIAN SD'
LIGHT = Color(0.95, 0.96, 0.97)
NAVY = Color(0.16, 0.22, 0.45)
GOLD = Color(0.90, 0.68, 0.15)
TIMES = '\u00d7'
DIV = ':'
MINUS = '\u2212'

THEMES = {
 'PERKALIAN': dict(main=Color(0.25, 0.45, 0.82), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
 'PEMBAGIAN': dict(main=Color(0.13, 0.55, 0.40), tint=Color(0.90, 0.97, 0.93), mid=Color(0.62, 0.86, 0.73)),
 'CAMPURAN':  dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'TANTANGAN': dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
}
T = THEMES['PERKALIAN']

def dotline(c, x0, x1, y, col=None):
    c.saveState(); c.setStrokeColor(col or MUTED); c.setLineWidth(0.6); c.setDash(1, 2); c.line(x0, y, x1, y); c.restoreState()

# ---------------------------------------------------------------- kerangka halaman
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
    for lab, fx, ln in [('Nama', M, 170), ('Kelas', M + 222, 50), ('Tanggal', M + 312, 70)]:
        text(c, fx, y, lab, 11.5); lw = pdfmetrics.stringWidth(lab, 'C', 11.5)
        dotline(c, fx + lw + 5, fx + lw + 5 + ln, y - 2)
    lv = sh['level']
    pw = pdfmetrics.stringWidth(lv, 'CB', 10) + 18
    c.setFillColor(T['main']); c.roundRect(W - M - pw, y - 5, pw, 18, 9, stroke=0, fill=1)
    text(c, W - M - pw / 2, y, lv, 10, 'CB', white, 'c')
    return y - 16

def instr(c, y, msg, tag='Ayo!', w=None, x=None):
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
        c.setFillColor(tcol or T['main']); c.roundRect(x + w - tw - 10, y + h - 10, tw, 19, 6, stroke=0, fill=1)
        text(c, x + w - 10 - tw / 2, y + h - 4, title, 11, 'CB', white, 'c')

def number_bubble(c, cx, cy, s, r=12, size=14, col=None):
    c.setStrokeColor(col or T['main']); c.setLineWidth(1.3); c.setFillColor(white)
    c.circle(cx, cy, r, stroke=1, fill=1)
    text(c, cx, cy - size * 0.35, s, size, 'CB', INK, 'c')

def section_label(c, x, y, s, sub=''):
    text(c, x, y, s, 13, 'CB', T['main'])
    if sub: text(c, x + pdfmetrics.stringWidth(s, 'CB', 13) + 8, y, sub, 10.5, 'C', MUTED)

def abox(c, x, y, w=28, h=24, val='', dashed=False, size=15):
    """kotak jawaban, kiri bawah (x, y); val diisi untuk contoh"""
    c.saveState()
    c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(white)
    if dashed: c.setDash(3, 2.5)
    c.roundRect(x, y, w, h, 5, stroke=1, fill=1)
    c.restoreState()
    if val != '':
        text(c, x + w / 2, y + h / 2 - size * 0.34, str(val), size, 'CB', T['main'], 'c')

def eq(c, x, cy, toks, size=15, bw=28, bh=24, gap=5):
    """deret token: teks biasa, '[]' kotak kosong, '[12]' kotak berisi contoh. Kembali ke x akhir."""
    for t in toks:
        if t.startswith('[') and t.endswith(']'):
            v = t[1:-1]
            w = max(bw, pdfmetrics.stringWidth(v, 'CB', size) + 12) if v else bw
            abox(c, x, cy - bh / 2, w, bh, v, size=size)
            x += w + gap
        else:
            text(c, x, cy - size * 0.34, t, size, 'CB', INK)
            x += pdfmetrics.stringWidth(t, 'CB', size) + gap
    return x - gap

def eq_w(toks, size=15, bw=28, gap=5):
    x = 0
    for t in toks:
        if t.startswith('[') and t.endswith(']'):
            v = t[1:-1]
            x += (max(bw, pdfmetrics.stringWidth(v, 'CB', size) + 12) if v else bw) + gap
        else:
            x += pdfmetrics.stringWidth(t, 'CB', size) + gap
    return x - gap

def plate(c, x, y, w, h, fill=None):
    c.setFillColor(fill or T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1.4)
    c.roundRect(x, y, w, h, min(w, h) * 0.3, stroke=1, fill=1)

def dish(c, cx, cy, rx, ry):
    """piring kosong dilihat dari atas"""
    c.setStrokeColor(INK); c.setLineWidth(1); c.setFillColor(white)
    c.ellipse(cx - rx, cy - ry, cx + rx, cy + ry, stroke=1, fill=1)
    c.setStrokeColor(LINE); c.ellipse(cx - rx * 0.72, cy - ry * 0.72, cx + rx * 0.72, cy + ry * 0.72, stroke=1, fill=0)

MAXCOLS = {1: 1, 2: 2, 3: 3, 4: 2, 5: 3, 6: 3}

# ================================================================ data dan kunci (dicek dengan assert di cek())
P1_EX = (2, 4, 'apel')
P1 = [(3, 2, 'ikan'), (4, 3, 'kue'), (5, 2, 'pisang'), (2, 5, 'bunga'), (3, 5, 'tomat')]
P1_COBA = [(4, 3), (3, 5), (6, 2), (2, 7)]          # (banyak suku, angka yang dijumlah)

P2_EX = (3, 4, 'bintang')
P2 = [(2, 5, 'bola'), (4, 3, 'apel'), (5, 4, 'balon')]
P2_GRID = [(2, 6), (4, 5)]                         # (baris, isi tiap baris)

P3_EX = (4, 3)
P3 = [(3, 5), (5, 4), (7, 2)]                       # (banyak lompatan, panjang lompatan)
P3_POLA = [2, 5, 3, 4, 10]

P4_EASY = {1, 2, 5, 10}
P4_FIND = [12, 24, 36, 7]

P5_A = [(6, 7), (8, 3), (9, 4), (7, 7), (6, 8), (4, 9), (7, 5), (8, 8),
        (9, 6), (3, 7), (6, 6), (9, 9), (7, 8), (5, 9), (8, 6), (4, 7),
        (9, 3), (6, 4), (8, 9), (7, 6), (3, 8), (9, 7), (6, 9), (8, 7)]
P5_B = [('?', 8, 56), (6, '?', 60), ('?', 9, 54), (7, '?', 35), ('?', 6, 48), (4, '?', 36), ('?', 7, 28), (8, '?', 24)]
P5_C = [((3, 8), (4, 6)), ((7, 5), (6, 6)), ((9, 4), (5, 7)), ((8, 8), (9, 7))]

P6_A = [(12, 3, 'kue', 'kue', 'piring'), (10, 2, 'apel', 'apel', 'keranjang'), (15, 5, 'tomat', 'tomat', 'piring'), (8, 4, 'pisang', 'pisang', 'piring')]
P6_B = [(12, 4, 'tomat'), (18, 3, 'bunga')]

P7_EX = (2, 6)
P7 = [(4, 5), (3, 7), (6, 8)]
P7_B = [(24, 6), (35, 7), (54, 9), (56, 8), (64, 8), (27, 3)]
P7_C = [(8, 2, 16), (8, 2, 4), (20, 5, 4), (3, 9, 27)]

P8_EX = (24, 3)
P8_A = [(23, 3), (32, 3), (41, 2), (12, 4)]
P8_B = [(16, 3), (27, 2), (15, 5), (14, 6), (29, 3), (13, 7), (45, 3), (36, 5)]

P9 = [
 ('Di kandang ada 6 ekor ayam. Setiap ayam punya 2 kaki. Berapa banyak kaki ayam semuanya?', 6 * 2, '6 \u00d7 2 = 12', 'kaki'),
 ('Ibu membeli 4 bungkus roti. Setiap bungkus berisi 5 roti. Berapa roti semuanya?', 4 * 5, '4 \u00d7 5 = 20', 'roti'),
 ('Ada 24 kursi di kelas. Kursi itu disusun menjadi 4 baris sama banyak. Berapa kursi di setiap baris?', 24 // 4, '24 : 4 = 6', 'kursi'),
 ('Dimas punya 30 kelereng. Kelereng itu dibagikan sama banyak kepada 5 temannya. Berapa kelereng yang didapat setiap teman?', 30 // 5, '30 : 5 = 6', 'kelereng'),
 ('Satu sepeda motor punya 2 roda. Di parkiran sekolah ada 9 sepeda motor. Berapa roda semuanya?', 9 * 2, '9 \u00d7 2 = 18', 'roda'),
 ('Bu guru punya 28 buku tulis. Setiap anak mendapat 4 buku. Ada berapa anak yang mendapat buku?', 28 // 4, '28 : 4 = 7', 'anak'),
 ('Harga satu pensil Rp2.000. Sinta membeli 4 pensil. Berapa rupiah yang harus Sinta bayar?', 2000 * 4, '4 \u00d7 2.000 = 8.000', 'rupiah'),
 ('Ada 3 kotak telur. Setiap kotak berisi 10 telur. Ibu memakai 8 telur untuk membuat kue. Berapa telur yang tersisa?', 3 * 10 - 8, '3 \u00d7 10 = 30, lalu 30 \u2212 8 = 22', 'telur'),
]
P9_ICON = [None, 'roti', None, None, 'roda', 'buku', None, 'kue']

P10_CODE = [('K', 4, TIMES, 6), ('A', 3, TIMES, 6), ('M', 35, DIV, 5), ('U', 9, TIMES, 5), ('H', 8, TIMES, 4), ('E', 54, DIV, 6),
            ('B', 7, TIMES, 7), ('T', 40, DIV, 4), ('I', 6, TIMES, 6), ('O', 48, DIV, 8), ('S', 8, TIMES, 5), ('R', 3, TIMES, 9)]
P10_MSG = ['KAMU', 'HEBAT']
P10_RIDDLE = [
 ('Kalau aku dikali 3, hasilnya 27. Siapakah aku?', 9),
 ('Kalau aku dibagi 4, hasilnya 5. Siapakah aku?', 20),
 ('Aku hasil perkalian dua bilangan yang sama. Aku lebih dari 40 dan kurang dari 50. Siapakah aku?', 49),
 ('Aku kelipatan 4 dan juga kelipatan 6. Aku lebih dari 0 dan kurang dari 20. Siapakah aku?', 12),
]

def calc(a, op, b):
    return a * b if op == TIMES else a // b

def p10_value(letter):
    for (L, a, op, b) in P10_CODE:
        if L == letter: return calc(a, op, b)
    raise KeyError(letter)

def p4_count(v):
    return sum(1 for i in range(1, 11) for j in range(1, 11) if i * j == v)

def p5_missing(t):
    a, b, p = t
    return p // b if a == '?' else p // a

def p5_sign(pair):
    l = pair[0][0] * pair[0][1]; r = pair[1][0] * pair[1][1]
    return '=' if l == r else ('>' if l > r else '<')

def p7_sign(t):
    a, b, r = t
    ok = [s for s, f in ((TIMES, a * b), (DIV, a / b)) if f == r]
    assert len(ok) == 1, t
    return ok[0]

def has_carry(a, b):
    return (a % 10) * b >= 10

def cek():
    # P1 dan P2: hasil perkalian = penjumlahan berulang
    for k, n, _ in [P1_EX] + P1:
        assert k <= 5 and n <= 5 and sum([n] * k) == k * n
    for k, n in P1_COBA: assert sum([n] * k) == k * n
    for r, n, _ in [P2_EX] + P2: assert r * n <= 20
    assert (P2_EX[0], P2_EX[1]) == (P2[1][1], P2[1][0])   # contoh 3x4 dan soal 2 4x3 diputar
    for r, n in P2_GRID: assert r <= 5 and n <= 8
    # P3: semua lompatan muat di garis 0-20
    for k, s in [P3_EX] + P3: assert k * s <= 20
    # P4
    assert [p4_count(v) for v in P4_FIND] == [4, 4, 3, 2]
    blanks = [(i, j) for i in range(1, 11) for j in range(1, 11) if i not in P4_EASY and j not in P4_EASY]
    assert len(blanks) == 36
    # P5
    assert len(set(P5_A)) == 24
    for t in P5_B:
        m = p5_missing(t)
        a = m if t[0] == '?' else t[0]; b = m if t[1] == '?' else t[1]
        assert a * b == t[2] and 1 <= m <= 10, t
    assert [p5_sign(p) for p in P5_C] == ['=', '<', '>', '>']
    # P6
    for n, k, *_ in P6_A: assert n % k == 0 and n // k <= 5
    for n, g, _ in P6_B: assert n % g == 0
    # P7
    for a, b in [P7_EX] + P7: assert a * b <= 100
    for p, d in P7_B: assert p % d == 0 and (p // d) * d == p
    assert sorted(p // d for p, d in P7_B) == [4, 5, 6, 7, 8, 9]
    assert [p7_sign(t) for t in P7_C] == [TIMES, DIV, DIV, TIMES]
    # P8
    assert has_carry(*P8_EX) and P8_EX[0] * P8_EX[1] == 72
    for a, b in P8_A: assert not has_carry(a, b) and (a // 10) * b < 10, (a, b)
    for a, b in P8_B: assert has_carry(a, b), (a, b)
    # P9
    exp = [12, 20, 6, 6, 18, 7, 8000, 22]
    assert [t[1] for t in P9] == exp
    for body, ans, way, unit in P9:
        last = way.replace('.', '').split('=')[-1].strip()
        assert int(last) == ans, way
    # P10: semua jawaban berbeda, pembagian habis
    vals = [calc(a, op, b) for (_, a, op, b) in P10_CODE]
    assert len(set(vals)) == len(vals), vals
    for (_, a, op, b) in P10_CODE:
        if op == DIV: assert a % b == 0
    for w in P10_MSG:
        for ch in w: p10_value(ch)
    # teka-teki: jawaban tunggal
    r = P10_RIDDLE
    assert [x for x in range(1, 101) if 3 * x == 27] == [9]
    assert [x for x in range(1, 101) if x % 4 == 0 and x // 4 == 5] == [20]
    assert [x for x in range(41, 50) if any(k * k == x for k in range(1, 11))] == [49]
    assert [x for x in range(1, 20) if x % 4 == 0 and x % 6 == 0] == [12]
    assert [t[1] for t in r] == [9, 20, 49, 12]
    return True

# ================================================================ P1 kelompok sama banyak
def groups_pic(c, x, y, w, h, k, n, name, gap=7):
    gw = min(74, (w - (k - 1) * gap) / k)
    tot = k * gw + (k - 1) * gap
    x0 = x + (w - tot) / 2
    for i in range(k):
        gx = x0 + i * (gw + gap)
        plate(c, gx, y, gw, h)
        pic_group(c, name, n, gx + 3, y + 3, gw - 6, h - 6, maxcols=MAXCOLS[n], smax=24)

def p_p1(c, sh, y, ybot):
    y = instr(c, y, 'Hitung ada berapa kelompok dan berapa isi tiap kelompok. Tulis penjumlahannya, lalu perkaliannya.')
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 140
    items = [P1_EX] + P1
    for i, (k, n, name) in enumerate(items):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        ex = i == 0
        card(c, x, yt - ch, cw, ch, title='Contoh' if ex else None)
        if not ex: number_bubble(c, x + 18, yt - 18, str(i))
        groups_pic(c, x + 34, yt - 66, cw - 46, 54, k, n, name)
        v = lambda s: '[' + (str(s) if ex else '') + ']'
        ly = yt - 84
        xx = eq(c, x + 12, ly, ['Ada', v(k), 'kelompok, tiap kelompok', v(n)], size=11.5, bw=24, bh=20)
        ly -= 24
        toks = []
        for j in range(k):
            toks.append(v(n));
            if j < k - 1: toks.append('+')
        eq(c, x + 12, ly, toks + ['=', v(k * n)], size=13, bw=24, bh=20, gap=4)
        ly -= 24
        eq(c, x + 12, ly, [v(k), TIMES, v(n), '=', v(k * n)], size=13, bw=24, bh=20, gap=4)
    y -= 3 * (ch + 10) + 4
    section_label(c, M, y - 12, 'Coba', 'ubah penjumlahan menjadi perkalian')
    y -= 30
    for i, (k, n) in enumerate(P1_COBA):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); cy = y - r * 32
        s = ' + '.join([str(n)] * k)
        eq(c, x + 6, cy, [s, '=', '[]', TIMES, '[]', '=', '[]'], size=14, bw=28, bh=24)

# ================================================================ P2 baris dan kolom
def array_pic(c, cx, cy, rows, cols, name, cell):
    x0 = cx - cols * cell / 2; y0 = cy + rows * cell / 2
    for r in range(rows):
        for q in range(cols):
            pic(c, name, x0 + (q + 0.5) * cell, y0 - (r + 0.5) * cell, cell * 0.82)

def grid_paper(c, x, y, rows, cols, s):
    """kertas kotak, kiri bawah (x, y)"""
    c.setStrokeColor(T['mid']); c.setLineWidth(0.9); c.setFillColor(white)
    for r in range(rows):
        for q in range(cols):
            c.rect(x + q * s, y + r * s, s, s, stroke=1, fill=1)

def p_p2(c, sh, y, ybot):
    y = instr(c, y, 'Gambar disusun berbaris. Hitung banyak baris dan isi tiap baris, lalu tulis perkaliannya.')
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 150
    items = [P2_EX] + P2
    for i, (rows, cols, name) in enumerate(items):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        ex = i == 0
        card(c, x, yt - ch, cw, ch, title='Contoh' if ex else None)
        if not ex: number_bubble(c, x + 18, yt - 18, str(i))
        cell = min(20, 82 / rows)
        array_pic(c, x + cw / 2, yt - 52, rows, cols, name, cell)
        v = lambda s: '[' + (str(s) if ex else '') + ']'
        ly = yt - 112
        eq(c, x + 14, ly, [v(rows), 'baris, tiap baris isinya', v(cols)], size=11.5, bw=24, bh=20)
        eq(c, x + 14, ly - 24, [v(rows), TIMES, v(cols), '=', v(rows * cols)], size=13, bw=26, bh=20)
    y -= 2 * (ch + 10) + 2
    section_label(c, M, y - 12, 'Bagian B', 'warnai kotaknya, lalu hitung')
    y -= 22
    gh = 128
    s = 15
    for i, (rows, cols) in enumerate(P2_GRID):
        x = M + i * (cw + gap)
        card(c, x, y - gh, cw, gh)
        number_bubble(c, x + 18, y - 18, str(4 + i))
        para(c, f'Warnai <b>{rows} \u00d7 {cols}</b>: {rows} baris, tiap baris {cols} kotak.', x + 36, y - 9, cw - 46, sty(11.5, 14))
        gx = x + 16; gy = y - gh + 14
        grid_paper(c, gx, gy, 5, 8, s)
        eq(c, gx + 8 * s + 14, gy + 2.5 * s, [f'{rows} {TIMES} {cols} =', '[]'], size=14, bw=32, bh=26)
    y -= gh + 10
    ch3 = 40
    card(c, M, y - ch3, W - 2 * M, ch3, fill=T['tint'], stroke=T['mid'])
    eq(c, M + 14, y - ch3 / 2, [f'Lihat Contoh dan soal 2.   3 {TIMES} 4 =', '[]', f'   4 {TIMES} 3 =', '[]',
                                '   Hasilnya (lingkari):  sama  /  berbeda'], size=12.5, bw=30, bh=22)

# ================================================================ P3 garis bilangan dan kelipatan
def number_line(c, x0, x1, yb, hops=None, top=20):
    u = (x1 - x0) / top
    c.setStrokeColor(INK); c.setLineWidth(1.4); c.line(x0 - 6, yb, x1 + 6, yb)
    for i in range(top + 1):
        xx = x0 + i * u
        c.setLineWidth(1.2 if i % 5 == 0 else 0.8)
        c.line(xx, yb - (5 if i % 5 == 0 else 3), xx, yb + (5 if i % 5 == 0 else 3))
        text(c, xx, yb - 16, str(i), 9.5, 'CB' if i % 5 == 0 else 'C', INK, 'c')
    if hops:
        k, s = hops
        c.setStrokeColor(T['main']); c.setLineWidth(1.8)
        hh = 10 + s * 3.5
        for j in range(k):
            a = x0 + j * s * u; b = x0 + (j + 1) * s * u
            p = c.beginPath(); p.moveTo(a, yb + 3)
            p.curveTo(a + (b - a) * 0.15, yb + hh, b - (b - a) * 0.15, yb + hh, b, yb + 3)
            c.drawPath(p, stroke=1, fill=0)
            # kepala panah kecil
            c.setFillColor(T['main'])
            path(c, [(b, yb + 3), (b - 6, yb + 9), (b - 1, yb + 11)], T['main'], stroke=0)
        c.setFillColor(T['main'])
        c.circle(x0, yb, 3.5, stroke=0, fill=1)

def p_p3(c, sh, y, ybot):
    y = instr(c, y, 'Ikuti lompatan yang dimulai dari 0. Hitung lompatannya, lalu tulis perkaliannya.')
    ch = 90
    items = [P3_EX] + P3
    for i, (k, s) in enumerate(items):
        yt = y - i * (ch + 8)
        ex = i == 0
        card(c, M, yt - ch, W - 2 * M, ch, title='Contoh' if ex else None)
        if not ex: number_bubble(c, M + 18, yt - 18, str(i))
        number_line(c, M + 40, W - M - 22, yt - 42, (k, s))
        v = lambda t: '[' + (str(t) if ex else '') + ']'
        eq(c, M + 40, yt - ch + 15, [v(k), 'lompatan, tiap lompatan', v(s), '   jadi', v(k), TIMES, v(s), '=', v(k * s)],
           size=11.5, bw=24, bh=19)
    y -= 4 * (ch + 8) + 2
    section_label(c, M, y - 12, 'Bagian B', 'lanjutkan lompatan kelipatan')
    y -= 24
    rh = (y - ybot) / len(P3_POLA)
    rh = min(rh, 34)
    rad = min(14.5, rh * 0.46)
    for i, st in enumerate(P3_POLA):
        cy = y - i * rh - rh / 2
        text(c, M, cy - 4, f'Kelipatan {st}', 11.5, 'CB', T['main'])
        for j in range(8):
            sx = M + 108 + j * 52
            filled = j < 3
            c.setStrokeColor(T['main']); c.setLineWidth(1.3)
            c.setFillColor(T['mid'] if filled else white)
            if not filled: c.setDash(3, 2.5)
            c.circle(sx, cy, rad, stroke=1, fill=1); c.setDash()
            if filled: text(c, sx, cy - 5, str(st * (j + 1)), 14, 'CB', INK, 'c')
            if j < 7:
                c.setStrokeColor(MUTED); c.setLineWidth(0.8); c.line(sx + rad + 1.5, cy, sx + 52 - rad - 1.5, cy)

def p3_key():
    return [[st * (j + 1) for j in range(3, 8)] for st in P3_POLA]

# ================================================================ P4 tabel perkalian
def p_p4(c, sh, y, ybot):
    y = instr(c, y, f'Isi kotak yang kosong. Angka di kotak = angka di kiri {TIMES} angka di atas. Contoh: baris 3, kolom 4 berisi 12.')
    cs = 35.5
    n = 11
    x0 = (W - n * cs) / 2
    yt = y - 2
    for r in range(n):
        for q in range(n):
            x = x0 + q * cs; yy = yt - (r + 1) * cs
            if r == 0 and q == 0:
                c.setFillColor(T['main']); c.setStrokeColor(white); c.setLineWidth(1)
                c.rect(x, yy, cs, cs, stroke=1, fill=1)
                text(c, x + cs / 2, yy + cs / 2 - 7, TIMES, 20, 'CB', white, 'c'); continue
            if r == 0 or q == 0:
                v = q if r == 0 else r
                c.setFillColor(T['mid']); c.setStrokeColor(white); c.rect(x, yy, cs, cs, stroke=1, fill=1)
                text(c, x + cs / 2, yy + cs / 2 - 5.5, str(v), 15, 'CB', INK, 'c'); continue
            easy = r in P4_EASY or q in P4_EASY
            ex = (r, q) == (3, 4)
            c.setFillColor(LIGHT if easy else (T['tint'] if ex else white)); c.setStrokeColor(LINE); c.setLineWidth(0.8)
            c.rect(x, yy, cs, cs, stroke=1, fill=1)
            if easy: text(c, x + cs / 2, yy + cs / 2 - 5, str(r * q), 14, 'C', INK, 'c')
            elif ex: text(c, x + cs / 2, yy + cs / 2 - 5, '12', 14, 'CB', T['main'], 'c')
    c.setStrokeColor(T['main']); c.setLineWidth(1.4); c.rect(x0, yt - n * cs, n * cs, n * cs, stroke=1, fill=0)
    y = yt - n * cs - 14
    section_label(c, M, y - 12, 'Bagian B', 'cari di tabel yang sudah kamu isi')
    y -= 26
    gap = 12; cw = (W - 2 * M - gap) / 2
    for i, v in enumerate(P4_FIND):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); cy = y - r * 32 - 12
        number_bubble(c, x + 12, cy, str(i + 1), r=11, size=12)
        eq(c, x + 30, cy, [f'Angka {v} muncul berapa kali?', '[]'], size=12, bw=30, bh=22)

# ================================================================ P5 latihan cepat
def p_p5(c, sh, y, ybot):
    y = instr(c, y, 'Kerjakan secepat dan seteliti yang kamu bisa. Catat lama mengerjakan Bagian A di kotak Waktu.')
    # jam
    c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(1.3)
    section_label(c, M, y - 12, 'Bagian A', 'hafalan perkalian')
    eq(c, W - M - 170, y - 8, ['Waktu:', '[]', 'menit'], size=11.5, bw=34, bh=20)
    y -= 26
    cw = (W - 2 * M) / 3
    rh = 31
    for i, (a, b) in enumerate(P5_A):
        q, r = divmod(i, 8)
        x = M + q * cw; cy = y - r * rh - 10
        if r % 2 == 0:
            c.setFillColor(T['tint']); c.roundRect(x + 2, cy - 12, cw - 10, 24, 5, stroke=0, fill=1)
        text(c, x + 10, cy - 4.5, f'{i + 1}.', 10, 'C', MUTED)
        eq(c, x + 34, cy, [f'{a} {TIMES} {b} =', '[]'], size=14, bw=40, bh=21)
    y -= 8 * rh + 12
    section_label(c, M, y - 12, 'Bagian B', 'cari angka yang hilang')
    y -= 26
    cw2 = (W - 2 * M) / 4
    for i, (a, b, p) in enumerate(P5_B):
        r, q = divmod(i, 4)
        x = M + q * cw2; cy = y - r * 42 - 12
        toks = ['[]' if a == '?' else str(a), TIMES, '[]' if b == '?' else str(b), '=', str(p)]
        eq(c, x + 6, cy, toks, size=15, bw=30, bh=24)
    y -= 2 * 42 + 14
    section_label(c, M, y - 12, 'Bagian C', 'isi lingkaran dengan tanda >, <, atau =')
    y -= 26
    cw3 = (W - 2 * M) / 2
    for i, ((a, b), (d, e)) in enumerate(P5_C):
        r, q = divmod(i, 2)
        x = M + q * cw3; cy = y - r * 44 - 12
        xx = eq(c, x + 6, cy, [f'{a} {TIMES} {b}'], size=16)
        c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(white); c.setDash(3, 2.5)
        c.circle(xx + 22, cy, 13, stroke=1, fill=1); c.setDash()
        eq(c, xx + 44, cy, [f'{d} {TIMES} {e}'], size=16)

# ================================================================ P6 membagi sama rata
def p_p6(c, sh, y, ybot):
    y = instr(c, y, 'Bagikan gambar sama banyak. Gambar bulatan kecil di setiap tempat, lalu tulis pembagiannya.')
    section_label(c, M, y - 12, 'Bagian A', 'membagi sama rata')
    y -= 22
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 136
    for i, (n, k, name, noun, wadah) in enumerate(P6_A):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, f'Bagikan <b>{n} {noun}</b> ke <b>{k} {wadah}</b> sama banyak.', x + 36, yt - 9, cw - 46, sty(11.5, 14))
        pic_group(c, name, n, x + 14, yt - 66, cw - 28, 34, maxcols=n if n <= 12 else 8, smax=20)
        dw = min(46, (cw - 24 - (k - 1) * 8) / k)
        tot = k * dw + (k - 1) * 8; dx0 = x + (cw - tot) / 2
        for j in range(k):
            if wadah == 'keranjang':
                c.setFillColor(TAN); c.setStrokeColor(INK); c.setLineWidth(1)
                c.roundRect(dx0 + j * (dw + 8), yt - 106, dw, 32, 6, stroke=1, fill=1)
                c.setFillColor(white); c.roundRect(dx0 + j * (dw + 8) + 4, yt - 102, dw - 8, 24, 4, stroke=0, fill=1)
            else:
                dish(c, dx0 + j * (dw + 8) + dw / 2, yt - 90, dw / 2, 16)
        eq(c, x + 14, yt - ch + 17, [f'{n} {DIV} {k} =', '[]', f'   tiap {wadah} dapat', '[]'], size=12.5, bw=28, bh=21)
    y -= 2 * (ch + 10) + 2
    section_label(c, M, y - 12, 'Bagian B', 'membuat kelompok')
    y -= 22
    bh = 74
    for i, (n, g, name) in enumerate(P6_B):
        yt = y - i * (bh + 10)
        card(c, M, yt - bh, W - 2 * M, bh)
        number_bubble(c, M + 18, yt - 18, str(5 + i))
        para(c, f'Lingkari setiap <b>{g}</b> gambar. Ada berapa kelompok?', M + 36, yt - 9, 300, sty(11.5, 14))
        sz = min(26, (W - 2 * M - 40) / n)
        for j in range(n):
            pic(c, name, M + 20 + (j + 0.5) * sz, yt - 50, sz * 0.84)
        eq(c, W - M - 120, yt - 18, [f'{n} {DIV} {g} =', '[]'], size=13, bw=30, bh=21)

# ================================================================ P7 keluarga perkalian
def tri(c, cx, cy, a, b, p, ex):
    s = 44
    pts = [(cx, cy + s * 0.95), (cx - s, cy - s * 0.65), (cx + s, cy - s * 0.65)]
    path(c, pts, T['tint']); c.setStrokeColor(T['main'])
    c.setLineWidth(1.4); path(c, pts, None)
    text(c, cx, cy + s * 0.2, str(p), 17, 'CB', INK, 'c')
    text(c, cx - s * 0.45, cy - s * 0.48, str(a), 15, 'CB', INK, 'c')
    text(c, cx + s * 0.45, cy - s * 0.48, str(b), 15, 'CB', INK, 'c')
    text(c, cx, cy - s * 0.5, TIMES, 12, 'CB', MUTED, 'c')

def p_p7(c, sh, y, ybot):
    y = instr(c, y, 'Tiga angka dalam segitiga adalah satu keluarga. Tulis 2 perkalian dan 2 pembagian dari angka itu.')
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 124
    items = [P7_EX] + P7
    for i, (a, b) in enumerate(items):
        p = a * b
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        ex = i == 0
        card(c, x, yt - ch, cw, ch, title='Contoh' if ex else None)
        if not ex: number_bubble(c, x + 18, yt - 18, str(i))
        tri(c, x + 62, yt - ch / 2 - 2, a, b, p, ex)
        lines = [(a, TIMES, b, p), (b, TIMES, a, p), (p, DIV, a, b), (p, DIV, b, a)]
        for j, (u, op, w_, res) in enumerate(lines):
            cy = yt - 24 - j * 25
            if ex: toks = [f'[{u}]', op, f'[{w_}]', '=', f'[{res}]']
            else: toks = ['[]', op, '[]', '=', '[]']
            eq(c, x + 120, cy, toks, size=13, bw=26, bh=20)
    y -= 2 * (ch + 10) + 2
    section_label(c, M, y - 12, 'Bagian B', 'pakai perkalian untuk membagi')
    y -= 24
    cw2 = (W - 2 * M) / 2
    for i, (p, d) in enumerate(P7_B):
        r, q = divmod(i, 2)
        x = M + q * cw2; cy = y - r * 40 - 12
        eq(c, x + 4, cy, [f'{p} {DIV} {d} =', '[]', ' karena', '[]', f'{TIMES} {d} = {p}'], size=13.5, bw=28, bh=22)
    y -= 3 * 40 + 14
    section_label(c, M, y - 12, 'Bagian C', f'tulis tanda {TIMES} atau {DIV} di lingkaran')
    y -= 26
    cw4 = (W - 2 * M) / 4
    for i, (a, b, res) in enumerate(P7_C):
        x = M + i * cw4; cy = y - 14
        xx = eq(c, x + 4, cy, [str(a)], size=16)
        c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(white); c.setDash(3, 2.5)
        c.circle(xx + 17, cy, 12, stroke=1, fill=1); c.setDash()
        eq(c, xx + 34, cy, [f'{b} = {res}'], size=16)

# ================================================================ P8 perkalian bersusun
def susun(c, x, yt, a, b, ex=False, cs=20):
    """kisi bersusun: kolom R P S; x = kiri kisi, yt = atas kisi"""
    gx = x + 18
    # judul kolom
    for j, lab in enumerate('RPS'):
        text(c, gx + j * cs + cs / 2, yt - 9, lab, 9, 'CB', MUTED, 'c')
    # kotak simpanan di atas puluhan
    cy = yt - 26
    c.saveState(); c.setStrokeColor(T['main']); c.setLineWidth(0.9); c.setDash(2, 2); c.setFillColor(white)
    c.roundRect(gx + cs + 3, cy, cs - 6, 13, 3, stroke=1, fill=1)
    c.restoreState()
    carry = (a % 10) * b // 10
    if ex and carry: text(c, gx + cs * 1.5, cy + 3, str(carry), 10, 'CB', RED, 'c')
    rows_y = [cy - 3 - cs, cy - 3 - 2 * cs]
    top = f'{a:>3}'; bot = f'{b:>3}'
    for ri, s in enumerate([top, bot]):
        for j, ch_ in enumerate(s):
            c.setStrokeColor(LINE); c.setLineWidth(0.7); c.setFillColor(white)
            c.rect(gx + j * cs, rows_y[ri], cs, cs, stroke=1, fill=1)
            if ch_ != ' ': text(c, gx + j * cs + cs / 2, rows_y[ri] + cs / 2 - 5, ch_, 15, 'CB', INK, 'c')
    text(c, x + 6, rows_y[1] + cs / 2 - 5, TIMES, 15, 'CB', INK, 'c')
    ly = rows_y[1] - 3
    c.setStrokeColor(INK); c.setLineWidth(1.6); c.line(x, ly, gx + 3 * cs + 2, ly)
    ry = ly - 3 - cs
    res = f'{a * b:>3}'
    for j in range(3):
        c.setStrokeColor(T['main']); c.setLineWidth(1.1); c.setFillColor(T['tint'] if not ex else white)
        c.rect(gx + j * cs, ry, cs, cs, stroke=1, fill=1)
        if ex and res[j] != ' ': text(c, gx + j * cs + cs / 2, ry + cs / 2 - 5, res[j], 15, 'CB', T['main'], 'c')
    return ry

def p_p8(c, sh, y, ybot):
    y = instr(c, y, 'Kalikan satuan dulu, lalu puluhan. Kalau hasilnya 10 atau lebih, simpan puluhannya di kotak kecil.')
    eh = 104
    card(c, M, y - eh, W - 2 * M, eh, fill=T['tint'], stroke=T['mid'], title='Contoh')
    a, b = P8_EX
    susun(c, M + 20, y - 4, a, b, ex=True)
    st = sty(10.8, 14)
    para(c, f'<b>{a} {TIMES} {b} = ?</b><br/>'
            f'<b>1. Satuan:</b> 4 {TIMES} 3 = 12. Tulis <b>2</b> di kolom satuan (S), simpan <font color="#D9443D"><b>1</b></font> di kotak kecil atas puluhan.<br/>'
            f'<b>2. Puluhan:</b> 2 {TIMES} 3 = 6, ditambah 1 yang disimpan, jadi <b>7</b>. Tulis di kolom puluhan (P).<br/>'
            f'<b>Jadi {a} {TIMES} {b} = 72.</b> R = ratusan, P = puluhan, S = satuan.',
         M + 130, y - 14, W - 2 * M - 150, st)
    y -= eh + 10
    cw = (W - 2 * M) / 4
    ch = 104
    def row(items, start, yt):
        for i, (a, b) in enumerate(items):
            x = M + i * cw
            card(c, x + 2, yt - ch, cw - 8, ch)
            number_bubble(c, x + 16, yt - 16, str(start + i), r=11, size=12)
            susun(c, x + 26, yt - 3, a, b)
    section_label(c, M, y - 12, 'Bagian A', 'tanpa menyimpan')
    y -= 22
    row(P8_A, 1, y)
    y -= ch + 10
    section_label(c, M, y - 12, 'Bagian B', 'dengan menyimpan (dua soal terakhir hasilnya ratusan)')
    y -= 22
    row(P8_B[:4], 5, y)
    y -= ch + 8
    row(P8_B[4:], 9, y)

# ================================================================ P9 soal cerita
def p_p9(c, sh, y, ybot):
    y = instr(c, y, 'Baca soalnya baik-baik. Tulis kalimat matematikanya di garis, lalu jawabannya di kotak.')
    gap = 12; cw = (W - 2 * M - gap) / 2
    ch = (y - ybot - 3 * 10) / 4
    ch = min(ch, 128)
    for i, (body, ans, way, unit) in enumerate(P9):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw - 46, sty(11, 13.8))
        text(c, x + 14, yt - ch + 40, 'Kalimat matematika:', 10, 'C', MUTED)
        dotline(c, x + 108, x + cw - 14, yt - ch + 39)
        bw = 76 if i == 6 else 46
        xx = eq(c, x + cw - 14 - bw - 6 - pdfmetrics.stringWidth('Jawab:', 'CB', 11.5) - pdfmetrics.stringWidth(unit, 'C', 11) - 10,
                yt - ch + 17, ['Jawab:', '[]'], size=11.5, bw=bw, bh=21)
        text(c, xx + 6, yt - ch + 13, unit, 11, 'C', INK)
        if P9_ICON[i]: pic(c, P9_ICON[i], x + 24, yt - ch + 18, 20)

# ================================================================ P10 kode rahasia
def p_p10(c, sh, y, ybot):
    y = instr(c, y, 'Hitung soal di setiap huruf. Cari hasilnya di kotak pesan, lalu tulis hurufnya. Apa pesan rahasianya?')
    section_label(c, M, y - 12, 'Bagian A', 'kunci huruf')
    y -= 22
    cw = (W - 2 * M) / 4; rh = 44
    for i, (L, a, op, b) in enumerate(P10_CODE):
        r, q = divmod(i, 4)
        x = M + q * cw; yt = y - r * rh
        c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1)
        c.roundRect(x + 2, yt - rh + 6, cw - 8, rh - 8, 7, stroke=1, fill=1)
        c.setFillColor(T['main']); c.circle(x + 20, yt - rh / 2 + 1, 12, stroke=0, fill=1)
        text(c, x + 20, yt - rh / 2 - 4.5, L, 15, 'CB', white, 'c')
        eq(c, x + 38, yt - rh / 2 + 1, [f'{a} {op} {b} =', '[]'], size=13, bw=30, bh=21)
    y -= 3 * rh + 10
    section_label(c, M, y - 12, 'Bagian B', 'pesan rahasia')
    y -= 22
    mh = 92
    card(c, M, y - mh, W - 2 * M, mh, fill=white, stroke=T['mid'])
    bw = 40; g = 8; wg = 34
    total = sum(len(w) for w in P10_MSG) * (bw + g) - g + wg * (len(P10_MSG) - 1)
    x = (W - total) / 2
    for wi, w in enumerate(P10_MSG):
        for ch_ in w:
            c.setStrokeColor(T['main']); c.setLineWidth(1.5); c.setFillColor(white)
            c.roundRect(x, y - 54, bw, 40, 6, stroke=1, fill=1)
            text(c, x + bw / 2, y - 76, str(p10_value(ch_)), 14, 'CB', T['main'], 'c')
            x += bw + g
        x += wg - g + g
    y -= mh + 12
    section_label(c, M, y - 12, 'Bagian C', 'teka-teki angka')
    y -= 22
    gap = 12; cw2 = (W - 2 * M - gap) / 2
    ch = min(78, (y - ybot - 10) / 2)
    for i, (body, ans) in enumerate(P10_RIDDLE):
        r, q = divmod(i, 2)
        x = M + q * (cw2 + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw2, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw2 - 100, sty(11, 13.8))
        eq(c, x + cw2 - 56, yt - ch / 2, ['[]'], bw=42, bh=30)

def p10_msg_key():
    return ' '.join(P10_MSG)

# ================================================================ data lembar
SHEETS = [
 dict(code='P1', kind='PERKALIAN', level='Kelas 2', title='Kelompok Sama Banyak', sub='Perkalian sebagai penjumlahan berulang', fn=p_p1,
      tips=f'Di buku SD kita, 3 {TIMES} 4 dibaca "tiga kali empat" dan artinya 4 + 4 + 4: tiga kelompok, tiap kelompok berisi 4. '
           'Kalau anak masih ragu, pakai benda nyata seperti kancing atau kerikil lalu kelompokkan di atas meja.',
      amati='Anak bisa menjelaskan, misalnya, "3 kelompok isi 4 itu 4 + 4 + 4 = 12".'),
 dict(code='P2', kind='PERKALIAN', level='Kelas 2', title='Baris dan Kolom', sub='Melihat perkalian dari susunan berbaris', fn=p_p2,
      tips='Susunan berbaris banyak dijumpai sehari-hari: telur di rak, kursi di aula, ubin lantai. '
           f'Ajak anak menghitung barisnya lalu isi tiap baris. Contoh dan soal 2 sengaja dibuat mirip supaya anak melihat bahwa 3 {TIMES} 4 dan 4 {TIMES} 3 hasilnya sama.',
      amati='Anak menghitung baris dulu, lalu isi tiap baris, tanpa menghitung satu per satu.'),
 dict(code='P3', kind='PERKALIAN', level='Kelas 2', title='Lompat Kelipatan', sub='Perkalian di garis bilangan dan pola kelipatan', fn=p_p3,
      tips='Bagian A boleh diperagakan: anak melompat di lantai yang diberi tanda angka. '
           'Di Bagian B, ajak anak menambah angka yang sama terus-menerus, lalu bacakan polanya keras-keras seperti bernyanyi.',
      amati='Anak bisa melanjutkan kelipatan 2, 5, dan 10 tanpa menghitung dengan jari.'),
 dict(code='P4', kind='PERKALIAN', level='Kelas 2-3', title='Tabel Perkalian 1-10', sub='Melengkapi tabel dan menemukan polanya', fn=p_p4,
      tips='Baris dan kolom 1, 2, 5, dan 10 sudah terisi karena paling mudah. Anak cukup mengisi 36 kotak lain. '
           f'Tunjukkan bahwa tabel ini simetris: kalau 3 {TIMES} 7 sudah ketemu, 7 {TIMES} 3 hasilnya sama. Tempel tabel yang sudah benar di dinding belajar.',
      amati='Anak memakai pola, misalnya "kolom 4 itu dua kali kolom 2", untuk mengisi kotak.'),
 dict(code='P5', kind='PERKALIAN', level='Kelas 3', title='Latihan Cepat Perkalian', sub='Hafalan perkalian 3 sampai 9, angka yang hilang, dan membandingkan', fn=p_p5,
      tips='Bagian A boleh dikerjakan beberapa kali dalam seminggu. Catat waktunya dan pujilah kalau waktunya makin singkat atau salahnya makin sedikit. '
           'Jangan dijadikan lomba dengan anak lain; cukup bandingkan dengan hasilnya sendiri.',
      amati='Anak menjawab sebagian besar Bagian A tanpa menghitung dari awal.'),
 dict(code='P6', kind='PEMBAGIAN', level='Kelas 2', title='Membagi Sama Rata', sub='Pembagian sebagai berbagi dan membuat kelompok', fn=p_p6,
      tips='Bagian A melatih pembagian sebagai berbagi rata, Bagian B sebagai membuat kelompok. Anak boleh mencoret gambar yang sudah dibagikan supaya tidak terhitung dua kali. '
           'Di buku SD, tanda bagi biasanya ditulis titik dua ( : ).',
      amati='Anak membagi satu per satu bergiliran ke setiap tempat dan memeriksa bahwa semua tempat isinya sama.'),
 dict(code='P7', kind='CAMPURAN', level='Kelas 2-3', title='Keluarga Perkalian dan Pembagian', sub='Perkalian dan pembagian adalah pasangan', fn=p_p7,
      tips=f'Pesan utama lembar ini: pembagian bisa dijawab dengan perkalian. Untuk 24 : 6, tanyakan "berapa {TIMES} 6 yang hasilnya 24?". '
           'Kalau anak sudah lancar, minta ia membuat segitiga keluarga sendiri.',
      amati='Anak bisa menulis 4 kalimat dari satu keluarga angka tanpa melihat contoh.'),
 dict(code='P8', kind='PERKALIAN', level='Kelas 3', title='Perkalian Bersusun', sub='Bilangan dua angka dikali satu angka', fn=p_p8,
      tips='Pastikan angka satuan selalu ditulis di kolom S dan puluhan di kolom P. Angka yang disimpan ditulis kecil di kotak atas, lalu dicoret setelah dipakai. '
           'Soal 11 dan 12 hasilnya ratusan, jadi angka paling depan ditulis di kolom R.',
      amati='Anak menulis angka simpanan di tempat yang benar dan tidak lupa menambahkannya.'),
 dict(code='P9', kind='CAMPURAN', level='Kelas 2-3', title='Soal Cerita Sehari-hari', sub='Memilih perkalian atau pembagian dari cerita', fn=p_p9,
      tips='Sebelum menghitung, ajak anak menjawab dua pertanyaan: "Apa yang diketahui?" dan "Apa yang ditanya?". '
           'Soal 8 punya dua langkah. Untuk soal 7, anak boleh menghitung 2 ribu kali 4 dulu, baru menambahkan tiga angka nol.',
      amati='Anak bisa menjelaskan kenapa ia memakai kali atau bagi.'),
 dict(code='P10', kind='TANTANGAN', level='Kelas 2-3', title='Pecahkan Kode Rahasia', sub='Teka-teki seru dengan perkalian dan pembagian', fn=p_p10,
      tips='Tidak semua huruf di Bagian A dipakai di pesan, jadi anak perlu menghitung semuanya dengan benar, bukan menebak. '
           'Teka-teki Bagian C bisa dibacakan dan dijawab bersama sebagai tebak-tebakan di meja makan.',
      amati='Anak memeriksa ulang hitungannya sendiri saat pesan yang muncul belum bermakna.'),
]

def key_text(code):
    t = TIMES
    if code == 'P1':
        parts = [f'{i + 1}) ' + ' + '.join([str(n)] * k) + f' = {k * n}, {k} {t} {n} = {k * n}' for i, (k, n, _) in enumerate(P1)]
        coba = '; '.join(' + '.join([str(n)] * k) + f' = {k} {t} {n} = {k * n}' for k, n in P1_COBA)
        return '. '.join(parts) + '. Coba: ' + coba + '.'
    if code == 'P2':
        parts = [f'{i + 1}) {r} baris, tiap baris {n}: {r} {t} {n} = {r * n}' for i, (r, n, _) in enumerate(P2)]
        g = [f'{4 + i}) {r} {t} {n} = {r * n} ({r} baris berisi {n} kotak diwarnai)' for i, (r, n) in enumerate(P2_GRID)]
        return '. '.join(parts + g) + f'. Terakhir: 3 {t} 4 = 12 dan 4 {t} 3 = 12, hasilnya sama.'
    if code == 'P3':
        parts = [f'{i + 1}) {k} lompatan, tiap lompatan {s}: {k} {t} {s} = {k * s}' for i, (k, s) in enumerate(P3)]
        pola = [f'kelipatan {st}: ' + ', '.join(map(str, row)) for st, row in zip(P3_POLA, p3_key())]
        return '. '.join(parts) + '. Bagian B: ' + '; '.join(pola) + '.'
    if code == 'P4':
        rows = [f'baris {r}: ' + ', '.join(str(r * q) for q in range(1, 11)) for r in (3, 4, 6, 7, 8, 9)]
        find = ', '.join(f'{v} muncul {p4_count(v)} kali' for v in P4_FIND)
        return f'Setiap kotak = angka baris {t} angka kolom. ' + '; '.join(rows) + '. Bagian B: ' + find + \
               f' (12 = 2{t}6, 3{t}4, 4{t}3, 6{t}2; 24 = 3{t}8, 4{t}6, 6{t}4, 8{t}3; 36 = 4{t}9, 6{t}6, 9{t}4; 7 = 1{t}7, 7{t}1).'
    if code == 'P5':
        a = ', '.join(f'{i + 1}) {x * y}' for i, (x, y) in enumerate(P5_A))
        b = ', '.join(str(p5_missing(tp)) for tp in P5_B)
        cc = ', '.join(f'{x}{t}{y} {p5_sign(((x, y), (d, e)))} {d}{t}{e}' for (x, y), (d, e) in P5_C)
        return f'Bagian A: {a}. Bagian B (urut dari kiri atas): {b}. Bagian C: {cc}.'
    if code == 'P6':
        a = '; '.join(f'{i + 1}) {n} : {k} = {n // k}, tiap {w} dapat {n // k}' for i, (n, k, _, _, w) in enumerate(P6_A))
        b = '; '.join(f'{5 + i}) {n} : {g} = {n // g} kelompok' for i, (n, g, _) in enumerate(P6_B))
        return a + '. ' + b + '.'
    if code == 'P7':
        fam = '; '.join(f'{i + 1}) {a}{t}{b}={a * b}, {b}{t}{a}={a * b}, {a * b}:{a}={b}, {a * b}:{b}={a}' for i, (a, b) in enumerate(P7))
        b = ', '.join(f'{p}:{d}={p // d} karena {p // d}{t}{d}={p}' for p, d in P7_B)
        cc = ', '.join(f'{a} {p7_sign((a, b_, r))} {b_} = {r}' for a, b_, r in P7_C)
        return f'{fam}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'P8':
        def one(i, a, b):
            s = f'{i}) {a}{t}{b} = {a * b}'
            cr = (a % 10) * b // 10
            if cr: s += f' (simpan {cr})'
            return s
        return ', '.join([one(i + 1, a, b) for i, (a, b) in enumerate(P8_A)] + [one(i + 5, a, b) for i, (a, b) in enumerate(P8_B)]) + '.'
    if code == 'P9':
        return '; '.join(f'{i + 1}) {w} {u}' for i, (_, a, w, u) in enumerate(P9)) + '.'
    if code == 'P10':
        a = ', '.join(f'{L} = {calc(x, op, y)}' for (L, x, op, y) in P10_CODE)
        rd = ', '.join(f'{i + 1}) {ans}' for i, (_, ans) in enumerate(P10_RIDDLE))
        return f'Bagian A: {a}. Bagian B: pesannya <b>{p10_msg_key()}</b>. Bagian C: {rd}.'

def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

# ================================================================ sampul dan kunci
def build_cover(c):
    global T; T = THEMES['PERKALIAN']
    band = 320
    c.setFillColor(NAVY); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(THEMES)
    for k, key in enumerate(keys):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    # simbol besar
    rnd = __import__('random').Random(3)
    c.setFillColor(Color(1, 1, 1, 0.10))
    for _ in range(26):
        s = rnd.choice([TIMES, DIV, '='])
        text(c, rnd.uniform(W / 2, W), rnd.uniform(H - band + 30, H - 20), s, rnd.uniform(18, 40), 'CB', Color(1, 1, 1, 0.12), 'c')
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', GOLD)
    text(c, M + 4, H - 114, 'Perkalian dan', 44, 'CB', white)
    text(c, M + 4, H - 160, 'Pembagian', 44, 'CB', white)
    text(c, M + 4, H - 192, 'Lembar latihan berwarna untuk anak SD', 15.5, 'C', white)
    text(c, M + 4, H - 218, '10 lembar  \u00b7  kelas 2-3  \u00b7  kunci dan panduan', 14, 'CB', Color(0.80, 0.84, 0.95))
    # gambar: 3 piring berisi 4 apel = 3 x 4
    T = THEMES['PERKALIAN']
    bx = M + 4; by = H - band + 26
    for i in range(3):
        gx = bx + i * 70
        c.setFillColor(Color(1, 1, 1, 0.92)); c.setStrokeColor(THEMES['PERKALIAN']['mid']); c.setLineWidth(1.4)
        c.roundRect(gx, by, 62, 58, 16, stroke=1, fill=1)
        pic_group(c, 'apel', 4, gx + 3, by + 3, 56, 52, maxcols=2, smax=24)
    text(c, bx + 222, by + 20, f'= 3 {TIMES} 4 = 12', 22, 'CB', white)
    # bulatan simbol kanan
    for (sx, sy, r, s, key) in [(W - M - 70, H - 100, 46, TIMES, 'PERKALIAN'), (W - M - 160, H - 190, 36, DIV, 'PEMBAGIAN'),
                                (W - M - 50, H - 220, 30, '=', 'CAMPURAN')]:
        c.setFillColor(THEMES[key]['main']); c.setStrokeColor(white); c.setLineWidth(3)
        c.circle(sx, sy, r, stroke=1, fill=1)
        text(c, sx, sy - r * 0.42, s, r * 1.25, 'CB', white, 'c')
    y = H - band - 38
    text(c, M, y, 'Isi seri', 15, 'CB'); y -= 12
    colx = [M, W / 2 + 6]
    for i, s in enumerate(SHEETS):
        th = THEMES[s['kind']]
        cx = colx[0 if i < 5 else 1]; yy = y - 22 - (i % 5) * 40
        c.setFillColor(th['main']); c.roundRect(cx, yy - 12, 42, 28, 6, stroke=0, fill=1)
        text(c, cx + 21, yy - 4, s['code'], 13, 'CB', white, 'c')
        text(c, cx + 52, yy + 3, s['title'], 12.5, 'CB')
        text(c, cx + 52, yy - 10, s['kind'].capitalize() + '  \u00b7  ' + s['level'].lower(), 9.5, 'C', th['main'])
    y = y - 22 - 5 * 40 + 4
    st = sty(11, 14.5)
    bh = 116
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Kerjakan berurutan dari P1. Lembar P1 sampai P3 mengenalkan arti perkalian, P6 dan P7 mengenalkan pembagian.<br/>'
            '2. Lembar P4 dan P5 untuk latihan hafalan, boleh dicetak ulang beberapa kali.<br/>'
            '3. Lembar P8 sampai P10 untuk kelas 3 atau anak yang sudah lancar.<br/>'
            '4. Kunci dan panduan untuk orang tua dan guru ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, f'<i>Penulisan mengikuti kebiasaan buku SD di Indonesia: 3 {TIMES} 4 artinya 4 + 4 + 4, dan tanda bagi ditulis titik dua ( : ). '
            'Semua gambar dibuat sendiri dan boleh dicetak untuk dipakai di rumah, sekolah, atau bimbel.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def kunci_header(c, cont=False):
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Kunci dan Panduan' + (' (lanjutan)' if cont else ''), 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, dan tanda bahwa anak sudah bisa.', 11, 'C', MUTED)
    return H - 100

def build_kunci(c):
    y = kunci_header(c)
    st = sty(9.8, 12.6)
    for s in SHEETS:
        th = THEMES[s['kind']]
        body = f"<b>{s['title']}.</b> <b>Kunci:</b> {key_text(s['code'])}<br/><b>Sudah bisa jika:</b> {s['amati']}"
        h = para_h(body, W - 2 * M - 62, st)
        if y - h < M + 24:
            footer(c, 'Kunci dan panduan'); c.showPage(); y = kunci_header(c, True)
        c.setFillColor(th['main']); c.roundRect(M, y - 20, 44, 20, 5, stroke=0, fill=1)
        text(c, M + 22, y - 14, s['code'], 11, 'CB', white, 'c')
        para(c, body, M + 54, y + 1, W - 2 * M - 62, st)
        y -= max(h, 22) + 7
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(M + 54, y + 3, W - M, y + 3)
    footer(c, 'Kunci dan panduan')

# ================================================================ main
def make(path_, pages, title):
    c = canvas.Canvas(path_, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in pages:
        p(c); c.showPage()
    c.save()

if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Perkalian dan Pembagian SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci]
    make(os.path.join(out, 'Perkalian-dan-Pembagian-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
