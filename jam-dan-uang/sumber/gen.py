# -*- coding: utf-8 -*-
# deswara.id/worksheet: Jam dan Uang kelas 1-2 SD (W1-W5, U1-U5). Gambar dasar diambil dari sumber seri Calistung TK.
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

# ================================================================ seri jam dan uang
SERIES = 'JAM DAN UANG SD'
THEMES = {
 'JAM':     dict(main=Color(0.25, 0.45, 0.82), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
 'UANG':    dict(main=Color(0.13, 0.55, 0.40), tint=Color(0.90, 0.97, 0.93), mid=Color(0.62, 0.86, 0.73)),
 'BERMAIN': dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
}
T = THEMES['JAM']
HOURC = RED
MINC = BLUE
SILVER = Color(0.83, 0.84, 0.86)

def tm(h, m):
    return f'{h:02d}.{m:02d}'

def rp(v):
    return 'Rp' + f'{v:,}'.replace(',', '.')

def num(v):
    return f'{v:,}'.replace(',', '.')

# ---------------------------------------------------------------- jam analog
def hand_angle(h, m):
    """sudut (derajat, searah jarum jam dari angka 12) untuk jarum pendek dan panjang"""
    return ((h % 12) + m / 60.0) * 30.0, m * 6.0

def clock(c, cx, cy, r, h=None, m=0, nums=True, missing=(), rim=None):
    c.saveState()
    c.setFillColor(rim or T['main']); c.setStrokeColor(INK); c.setLineWidth(1)
    c.circle(cx, cy, r, stroke=1, fill=1)
    c.setFillColor(white); c.circle(cx, cy, r * 0.9, stroke=0, fill=1)
    for i in range(60):
        a = math.radians(i * 6)
        big = i % 5 == 0
        r0 = r * (0.77 if big else 0.82); r1 = r * 0.87
        c.setStrokeColor(INK if big else TRACE); c.setLineWidth(max(1.0, r * 0.025) if big else 0.5)
        c.line(cx + r0 * math.sin(a), cy + r0 * math.cos(a), cx + r1 * math.sin(a), cy + r1 * math.cos(a))
    if nums:
        fs = max(6.5, r * 0.2)
        for k in range(1, 13):
            a = math.radians(k * 30)
            nx, ny = cx + r * 0.62 * math.sin(a), cy + r * 0.62 * math.cos(a)
            if k in missing:
                bw = fs * 1.35
                c.setStrokeColor(T['main']); c.setLineWidth(1.1); c.setDash(2, 1.8); c.setFillColor(white)
                c.roundRect(nx - bw / 2, ny - bw / 2, bw, bw, 3, stroke=1, fill=1); c.setDash()
            else:
                text(c, nx, ny - fs * 0.35, str(k), fs, 'CB', INK, 'c')
    if h is not None:
        ha, ma = hand_angle(h, m)
        c.setLineCap(1)
        for ang, L, wdt, col in [(ma, 0.74, 0.05, MINC), (ha, 0.47, 0.085, HOURC)]:
            a = math.radians(ang)
            c.setStrokeColor(col); c.setLineWidth(max(1.5, r * wdt))
            c.line(cx, cy, cx + r * L * math.sin(a), cy + r * L * math.cos(a))
    c.setFillColor(INK); c.circle(cx, cy, max(2, r * 0.06), stroke=0, fill=1)
    c.restoreState()

def digital(c, cx, cy, s, size=16, w=None):
    w = w or pdfmetrics.stringWidth(s, 'CB', size) + size * 1.2
    h = size * 1.55
    c.setFillColor(Color(0.20, 0.22, 0.27)); c.setStrokeColor(INK); c.setLineWidth(1)
    c.roundRect(cx - w / 2, cy - h / 2, w, h, 5, stroke=1, fill=1)
    text(c, cx, cy - size * 0.35, s, size, 'CB', Color(0.55, 0.95, 0.60), 'c')
    return w

# ---------------------------------------------------------------- uang (gambar sederhana, bukan tiruan desain asli)
NOTE_COL = {1000: Color(0.45, 0.60, 0.48), 2000: Color(0.50, 0.52, 0.56), 5000: Color(0.66, 0.47, 0.25),
            10000: Color(0.52, 0.33, 0.64), 20000: Color(0.22, 0.56, 0.32), 50000: Color(0.20, 0.42, 0.74),
            100000: Color(0.82, 0.22, 0.22)}

def mix(col, t):
    return Color(col.red + (1 - col.red) * t, col.green + (1 - col.green) * t, col.blue + (1 - col.blue) * t)

def note(c, x, y, w, h, v, mainan=False):
    col = NOTE_COL[v]
    c.saveState()
    c.setFillColor(mix(col, 0.72)); c.setStrokeColor(col); c.setLineWidth(1.4)
    c.roundRect(x, y, w, h, min(5, h * 0.12), stroke=1, fill=1)
    c.setStrokeColor(mix(col, 0.35)); c.setLineWidth(0.7)
    c.roundRect(x + h * 0.08, y + h * 0.08, w - h * 0.16, h - h * 0.16, min(3, h * 0.08), stroke=1, fill=0)
    # hiasan bulat di kiri
    c.setFillColor(mix(col, 0.45)); c.circle(x + h * 0.48, y + h * 0.5, h * 0.27, stroke=0, fill=1)
    text(c, x + h * 0.48, y + h * 0.5 - h * 0.09, 'Rp', h * 0.24, 'CB', white, 'c')
    s = num(v)
    fs = min(h * 0.40, (w - h * 1.05) / max(1, pdfmetrics.stringWidth(s, 'CB', 1)) * 0.92)
    text(c, x + h * 0.9 + (w - h * 0.9) / 2, y + h * 0.40, s, fs, 'CB', col, 'c')
    sub = 'UANG MAINAN' if mainan else 'rupiah'
    text(c, x + h * 0.9 + (w - h * 0.9) / 2, y + h * 0.17, sub, max(5, h * 0.15), 'CB' if mainan else 'C', col, 'c')
    c.restoreState()

def coin(c, cx, cy, r, v, mainan=False):
    c.saveState()
    c.setFillColor(SILVER); c.setStrokeColor(DGRAY); c.setLineWidth(1.1)
    c.circle(cx, cy, r, stroke=1, fill=1)
    c.setStrokeColor(GRAY); c.setLineWidth(0.7); c.circle(cx, cy, r * 0.82, stroke=1, fill=0)
    s = num(v)
    fs = r * (0.62 if len(s) <= 3 else 0.46)
    text(c, cx, cy - fs * 0.22, s, fs, 'CB', DGRAY, 'c')
    sub = 'MAINAN' if mainan else 'rupiah'
    text(c, cx, cy - r * 0.55, sub, max(4.5, r * 0.2), 'C', DGRAY, 'c')
    c.restoreState()

def money_w(vals, h):
    """lebar deretan uang: angka < 1000 dan 'k1000' = logam, selain itu kertas"""
    tot = 0
    for v in vals:
        tot += (h * 0.9 if is_coin(v) else h * 2.1) + h * 0.18
    return tot - h * 0.18

def is_coin(v):
    return v == 'k1000' or (isinstance(v, int) and v < 1000)

def val(v):
    return 1000 if v == 'k1000' else v

def money_row(c, x, cy, vals, h=30):
    for v in vals:
        if is_coin(v):
            coin(c, x + h * 0.45, cy, h * 0.45, val(v)); x += h * 0.9 + h * 0.18
        else:
            note(c, x, cy - h / 2, h * 2.1, h, v); x += h * 2.1 + h * 0.18
    return x

def price_tag(c, cx, cy, s, size=12):
    w = pdfmetrics.stringWidth(s, 'CB', size) + 14; h = size + 8
    c.setFillColor(YELLOW); c.setStrokeColor(INK); c.setLineWidth(0.9)
    c.roundRect(cx - w / 2, cy - h / 2, w, h, 4, stroke=1, fill=1)
    c.setFillColor(white); c.circle(cx - w / 2 + 5, cy, 1.8, stroke=1, fill=1)
    text(c, cx + 2, cy - size * 0.35, s, size, 'CB', INK, 'c')

def permen(c, cx, cy, s):
    u = s / 2.0
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(max(0.8, s / 42.0)); c.setLineJoin(1)
    for d in (-1, 1):
        path(c, [(cx + d * 0.42 * u, cy), (cx + d * 0.95 * u, cy + 0.38 * u), (cx + d * 0.95 * u, cy - 0.38 * u)], PINK)
    c.setFillColor(PINK); c.ellipse(cx - 0.5 * u, cy - 0.34 * u, cx + 0.5 * u, cy + 0.34 * u, stroke=1, fill=1)
    c.setStrokeColor(white); c.setLineWidth(max(1, s / 22.0))
    for k in (-0.2, 0.05, 0.3):
        c.line(cx + (k - 0.12) * u, cy - 0.25 * u, cx + (k + 0.08) * u, cy + 0.25 * u)
    c.restoreState()

def item(c, name, cx, cy, s):
    if name == 'permen': permen(c, cx, cy, s)
    else: pic(c, name, cx, cy, s)

def choice(c, x, cy, opts, size=12):
    """pilihan untuk dilingkari"""
    for o in opts:
        w = pdfmetrics.stringWidth(o, 'CB', size) + 16
        c.setStrokeColor(T['mid']); c.setLineWidth(1); c.setFillColor(white)
        c.roundRect(x, cy - size * 0.75, w, size * 1.5, size * 0.7, stroke=1, fill=1)
        text(c, x + w / 2, cy - size * 0.35, o, size, 'CB', INK, 'c')
        x += w + 8
    return x

# ================================================================ data dan kunci (dicek dengan assert di cek())
W1_TEPAT = [3, 7, 12, 9, 5, 11, 2, 6]               # [0] contoh
W1_MISSING = (1, 4, 6, 8, 11)
W2_SET = [(4, 30), (7, 30), (1, 30), (10, 30), (12, 30), (6, 30)]
W2_PILIH = [((9, 30), ['pukul 9', 'setengah 9', 'setengah 10']), ((4, 0), ['setengah 4', 'pukul 4', 'setengah 5']),
            ((11, 30), ['setengah 11', 'setengah 12', 'pukul 11']), ((8, 0), ['pukul 8', 'setengah 8', 'setengah 9'])]
W3_DRAW = [(7, 0), (2, 0), (9, 0), (5, 30), (11, 0), (8, 30), (12, 0), (3, 30)]   # [0] contoh
W4_READ = [(2, 15), (5, 45), (8, 15), (10, 45), (1, 15), (6, 45)]
W4_DRAW = [(3, 15), (7, 45), (11, 15), (9, 45)]
W5_MATCH_L = [(6, 30), (9, 15), (4, 0), (12, 45)]
W5_MATCH_R = [(4, 0), (12, 45), (6, 30), (9, 15)]
W5_URUT = [('Istirahat', 9, 0), ('Bangun tidur', 5, 0), ('Pulang sekolah', 11, 0), ('Berangkat sekolah', 6, 30), ('Sarapan', 6, 0)]
W5_LAMA = [('Dimas di sekolah dari pukul 7 pagi sampai pukul 11 siang.', 7, 11, 'sekolah'),
           ('Sari bermain dari pukul 3 sampai pukul 5 sore.', 3, 5, 'bermain'),
           ('Pasar pagi buka dari pukul 6 sampai pukul 9 pagi.', 6, 9, 'pasar')]

U1_COINS = [100, 200, 500, 1000]
U1_WORDS = ['lima ratus rupiah', 'seribu rupiah', 'seratus rupiah', 'dua ratus rupiah']
WORD_VAL = {'seratus rupiah': 100, 'dua ratus rupiah': 200, 'lima ratus rupiah': 500, 'seribu rupiah': 1000}
U1_NOTES = [20000, 2000, 100000, 5000, 1000, 50000, 10000]
U1_JENIS = [100, 20000, 500, 50000, 200, 2000]
LOGAM_SAJA = {100, 200, 500}                        # pecahan yang beredar hanya sebagai logam
KERTAS_SAJA = {2000, 5000, 10000, 20000, 50000, 100000}

U2_SUM = [[100, 100, 100], [200, 200, 100], [500, 100, 100], [500, 200, 200], [200, 200, 200, 200], [500, 500]]
U2_CUKUP = [('permen', 500, [200, 200]), ('balon', 1000, [500, 200, 200, 100]), ('pita', 800, [500, 200, 100]),
            ('roti', 1000, [500, 200, 100, 100])]
U3_SUM = [[2000, 2000, 1000], [5000, 2000], [10000, 5000], [10000, 10000, 5000, 2000],
          [20000, 10000, 2000, 2000], [50000, 20000, 5000, 1000]]
U3_BANDING = [([5000, 5000], [2000, 2000, 2000, 2000]), ([20000], [10000, 5000, 5000, 2000])]
U3_TUKAR = [(10000, 2000), (20000, 5000), (50000, 10000), (100000, 50000)]
U4_A = [('roti', 'roti', 3000, 5000), ('susu', 'susu', 4000, 5000), ('buku', 'buku tulis', 6000, 10000),
        ('bola', 'bola', 15000, 20000), ('pisang', 'pisang sesisir', 12000, 20000), ('topi', 'topi', 35000, 50000)]
U4_B = [('permen', 'permen', 500, 'k1000'), ('pita', 'pita', 700, 'k1000'), ('kue', 'kue', 1500, 2000)]
U5_HARGA = [('roti', 'Roti', 3000), ('susu', 'Susu', 5000), ('pisang', 'Pisang', 2000), ('apel', 'Apel', 3000),
            ('kue', 'Kue', 1000), ('nanas', 'Nanas', 8000), ('bola', 'Bola', 10000), ('balon', 'Balon', 2000)]
U5_BELI = [('Rina', [('roti', 1), ('susu', 1)], 10000), ('Dimas', [('pisang', 2), ('apel', 1)], 10000),
           ('Sari', [('bola', 1), ('balon', 1)], 20000), ('Bayu', [('nanas', 1), ('kue', 2)], 10000)]
PRICE = {k: p for k, _, p in U5_HARGA}
LABEL = {k: n for k, n, _ in U5_HARGA}
VALID_NOTES = set(NOTE_COL)
VALID_COINS = {100, 200, 500, 1000}

def u5_total(lst):
    return sum(PRICE[k] * n for k, n in lst)

def hour_word(h):
    return h % 12 + 1          # angka sesudahnya: 3.30 = setengah 4, 3.45 = 4 kurang seperempat

def cek():
    # jam: sudut jarum (jarum pendek di antara dua angka saat setengah dan seperempat)
    assert hand_angle(3, 30) == (105.0, 180.0)
    assert hand_angle(12, 30)[0] == 15.0 and hand_angle(9, 45) == (292.5, 270.0)
    for h in W1_TEPAT: assert 1 <= h <= 12
    for h, m in W2_SET: assert m == 30 and hour_word(h) == (h % 12) + 1
    assert hour_word(12) == 1 and hour_word(4) == 5
    for (h, m), opts in W2_PILIH:
        ans = f'pukul {h}' if m == 0 else f'setengah {hour_word(h)}'
        assert opts.count(ans) == 1
    for h, m in W4_READ + W4_DRAW: assert m in (15, 45)
    assert sorted(W5_MATCH_L) == sorted(W5_MATCH_R) and W5_MATCH_L != W5_MATCH_R
    order = sorted(W5_URUT, key=lambda t: (t[1], t[2]))
    assert [t[0] for t in order] == ['Bangun tidur', 'Sarapan', 'Berangkat sekolah', 'Istirahat', 'Pulang sekolah']
    assert len({(t[1], t[2]) for t in W5_URUT}) == 5
    assert [b - a for _, a, b, _ in W5_LAMA] == [4, 2, 3]
    # uang: pecahan yang dipakai harus pecahan yang beredar
    for v in U1_COINS: assert v in VALID_COINS
    for v in U1_NOTES: assert v in VALID_NOTES
    assert sorted(WORD_VAL.values()) == sorted(U1_COINS) and set(U1_WORDS) == set(WORD_VAL)
    for v in U1_JENIS: assert (v in LOGAM_SAJA) != (v in KERTAS_SAJA)
    for g in U2_SUM: assert all(v in VALID_COINS for v in g) and sum(g) <= 1000
    assert [sum(g) for g in U2_SUM] == [300, 500, 700, 900, 800, 1000]
    assert [sum(cs) >= p for _, p, cs in U2_CUKUP] == [False, True, True, False]
    for g in U3_SUM: assert all(v in VALID_NOTES for v in g)
    assert [sum(g) for g in U3_SUM] == [5000, 7000, 15000, 27000, 34000, 76000]
    assert [sum(a) > sum(b) for a, b in U3_BANDING] == [True, False]
    assert [sum(a) for a, b in U3_BANDING] == [10000, 20000] and [sum(b) for a, b in U3_BANDING] == [8000, 22000]
    for big, small in U3_TUKAR: assert big % small == 0 and big in VALID_NOTES and small in VALID_NOTES
    assert [b // s for b, s in U3_TUKAR] == [5, 4, 5, 2]
    for _, _, p, b in U4_A: assert b in VALID_NOTES and b > p
    assert [b - p for _, _, p, b in U4_A] == [2000, 1000, 4000, 5000, 8000, 15000]
    assert [val(b) - p for _, _, p, b in U4_B] == [500, 300, 500]
    assert [u5_total(l) for _, l, _ in U5_BELI] == [8000, 7000, 12000, 10000]
    assert [b - u5_total(l) for _, l, b in U5_BELI] == [2000, 3000, 8000, 0]
    for _, l, b in U5_BELI: assert b in VALID_NOTES and b >= u5_total(l)
    print('cek ok')

# ================================================================ W1 mengenal jam
def p_w1(c, sh, y, ybot):
    y = instr(c, y, 'Jarum <font color="#E8453D">pendek</font> menunjukkan jam. Jarum <font color="#4D99ED">panjang</font> menunjukkan menit. '
                    'Kalau jarum panjang tepat di angka 12, kita sebut <i>pukul</i> ... tepat.')
    section_label(c, M, y - 12, 'Bagian A', 'kenali bagian jam, lalu lengkapi angkanya')
    y -= 22
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 196
    card(c, M, y - ch, cw, ch)
    r = 68; cx = M + 92; cy = y - ch / 2 - 4
    clock(c, cx, cy, r, 3, 0)
    # keterangan
    a = math.radians(90); hx, hy = cx + r * 0.3 * math.sin(a), cy + r * 0.3 * math.cos(a)
    text(c, M + 172, y - 50, 'jarum pendek', 12, 'CB', HOURC); text(c, M + 172, y - 64, '= jam', 11.5, 'C', INK)
    text(c, M + 172, y - 104, 'jarum panjang', 12, 'CB', MINC); text(c, M + 172, y - 118, '= menit', 11.5, 'C', INK)
    c.setStrokeColor(MUTED); c.setLineWidth(0.8); c.setDash(2, 2)
    c.line(M + 170, y - 54, hx + 8, hy + 4); c.line(M + 170, y - 108, cx + 2, cy + r * 0.45)
    c.setDash()
    para(c, 'Jam ini menunjukkan <b>pukul 3</b> tepat.', M + 172, y - 140, cw - 180, sty(11, 13.5))
    x2 = M + cw + gap
    card(c, x2, y - ch, cw, ch)
    number_bubble(c, x2 + 18, y - 18, '1')
    para(c, 'Tulis angka yang hilang di kotak.', x2 + 36, y - 10, cw - 46, sty(11.5, 14))
    clock(c, x2 + cw / 2, y - ch / 2 - 12, 74, None, missing=W1_MISSING)
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian B', 'jam berapa? tulis angkanya')
    y -= 22
    cols = 4; gap = 10; cw = (W - 2 * M - (cols - 1) * gap) / cols
    ch = min(150, (y - ybot - 10) / 2)
    for i, h in enumerate(W1_TEPAT):
        r_, q = divmod(i, cols)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 10)
        card(c, x, yt - ch, cw, ch, title='Contoh' if i == 0 else None)
        if i: number_bubble(c, x + 16, yt - 16, str(i + 1), r=10, size=12)
        clock(c, x + cw / 2, yt - ch / 2 + 12, min(46, ch * 0.32), h, 0)
        eq(c, x + cw / 2 - 40, yt - ch + 20, ['pukul', '[3]' if i == 0 else '[]'], size=13, bw=30, bh=22)

# ================================================================ W2 jam setengah
def p_w2(c, sh, y, ybot):
    y = instr(c, y, 'Jarum panjang di angka 6 dan jarum pendek di antara dua angka? Itu jam <font color="#3F73D1">setengah</font>. '
                    'Pukul 03.30 dibaca setengah empat.')
    # contoh
    ch = 74
    card(c, M, y - ch, W - 2 * M, ch, fill=T['tint'], stroke=T['mid'], title='Contoh')
    clock(c, M + 52, y - ch / 2, 31, 2, 30)
    a = M + 112
    digital(c, a + 46, y - 26, '02.30', 15)
    text(c, a + 102, y - 31, '=', 16, 'CB')
    text(c, a + 120, y - 31, 'pukul setengah 3', 16, 'CB', T['main'])
    para(c, 'Jarum pendek di antara 2 dan 3, jadi yang ditulis angka sesudahnya, yaitu 3.',
         a, y - 46, W - 2 * M - (a - M) - 14, sty(10.5, 13, color=MUTED))
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian A', 'tulis jam digital dan cara membacanya')
    y -= 22
    cols = 3; gap = 10; cw = (W - 2 * M - (cols - 1) * gap) / cols; ch = 112
    for i, (h, m) in enumerate(W2_SET):
        r_, q = divmod(i, cols)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=10, size=12)
        clock(c, x + 64, yt - ch / 2 - 2, 44, h, m)
        eq(c, x + 120, yt - 34, ['[]', '.30'], size=14, bw=30, bh=24)
        text(c, x + 120, yt - 70, 'setengah', 12, 'CB')
        abox(c, x + 120, yt - 102, 34, 24)
    y -= 2 * (ch + 8) + 2
    section_label(c, M, y - 12, 'Bagian B', 'lingkari cara membaca yang benar')
    y -= 22
    gap = 12; cw = (W - 2 * M - gap) / 2
    ch = (y - ybot - 8) / 2
    for i, ((h, m), opts) in enumerate(W2_PILIH):
        r_, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(7 + i), r=10, size=12)
        rr = min(32, ch * 0.4)
        clock(c, x + 44 + rr, yt - ch / 2, rr, h, m)
        xx = x + 60 + 2 * rr
        sp = (ch - 12) / 3
        for k, o in enumerate(opts):
            choice(c, xx, yt - 6 - sp * (k + 0.5), [o], size=11.5)

# ================================================================ W3 gambar jarum
def p_w3(c, sh, y, ybot):
    y = instr(c, y, 'Gambar jarum jamnya. Jarum <font color="#E8453D">pendek</font> untuk jam, jarum <font color="#4D99ED">panjang</font> untuk menit. '
                    'Pakai pensil merah dan biru kalau ada.')
    section_label(c, M, y - 12, 'Bagian A', 'gambar jarum sesuai jamnya')
    y -= 22
    cols = 4; gap = 10; cw = (W - 2 * M - (cols - 1) * gap) / cols; ch = 168
    for i, (h, m) in enumerate(W3_DRAW):
        r_, q = divmod(i, cols)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 10)
        card(c, x, yt - ch, cw, ch, title='Contoh' if i == 0 else None)
        if i: number_bubble(c, x + 16, yt - 16, str(i), r=10, size=12)
        clock(c, x + cw / 2, yt - 64, 44, h if i == 0 else None, m)
        digital(c, x + cw / 2, yt - ch + 37, tm(h, m), 13)
        lab = f'pukul {h}' if m == 0 else f'setengah {hour_word(h)}'
        text(c, x + cw / 2, yt - ch + 13, lab, 11.5, 'CB', T['main'], 'c')
    y -= 2 * (ch + 10) + 2
    section_label(c, M, y - 12, 'Bagian B', 'jam kegiatanku (jawaban bebas)')
    y -= 22
    gap = 12; cw = (W - 2 * M - gap) / 2
    ch = min(150, y - ybot - 4)
    for i, lab in enumerate(['Aku bangun tidur pukul', 'Aku berangkat tidur pukul']):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        clock(c, x + 66, y - ch / 2, min(52, ch * 0.36), None)
        para(c, lab, x + 132, y - ch / 2 + 26, cw - 142, sty(12, 15, 'CB'))
        dotline(c, x + 132, x + cw - 14, y - ch / 2 - 16)
        text(c, x + 132, y - ch / 2 - 38, 'Gambar jarumnya juga ya!', 10, 'C', MUTED)

# ================================================================ W4 seperempat
def p_w4(c, sh, y, ybot):
    y = instr(c, y, 'Jarum panjang di angka <b>3</b> artinya <b>lewat seperempat</b> (15 menit). '
                    'Jarum panjang di angka <b>9</b> artinya <b>kurang seperempat</b> (45 menit), jadi sebentar lagi jam berikutnya.')
    ch = 76
    card(c, M, y - ch, W - 2 * M, ch, fill=T['tint'], stroke=T['mid'], title='Contoh')
    half = (W - 2 * M) / 2
    for k, (h, m, word) in enumerate([(3, 15, 'pukul 3 lewat seperempat'), (3, 45, 'pukul 4 kurang seperempat')]):
        x = M + k * half
        clock(c, x + 46, y - ch / 2, 31, h, m)
        digital(c, x + 124, y - 26, tm(h, m), 14)
        para(c, f'<b>{word}</b>', x + 90, y - 42, half - 98, sty(11.5, 14, color=T['main']))
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian A', 'tulis jamnya, lalu lingkari lewat atau kurang')
    y -= 22
    cols = 2; gap = 12; cw = (W - 2 * M - (cols - 1) * gap) / cols; ch = 92
    for i, (h, m) in enumerate(W4_READ):
        r_, q = divmod(i, cols)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 15, yt - 15, str(i + 1), r=10, size=12)
        clock(c, x + 56, yt - ch / 2, 35, h, m)
        xr = x + 102
        eq(c, xr, yt - 22, ['[]', '.', '[]'], size=14, bw=28, bh=23, gap=3)
        eq(c, xr, yt - 48, ['pukul', '[]'], size=12, bw=28, bh=21)
        xx = choice(c, xr, yt - 74, ['lewat', 'kurang'], size=9.5)
        text(c, xx - 2, yt - 77.5, 'seperempat', 10.5, 'CB', INK)
    y -= 3 * (ch + 8) + 2
    section_label(c, M, y - 12, 'Bagian B', 'gambar jarumnya')
    y -= 22
    cols = 4; gap = 10; cw = (W - 2 * M - (cols - 1) * gap) / cols
    ch = min(150, y - ybot - 4)
    for i, (h, m) in enumerate(W4_DRAW):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 16, y - 16, str(7 + i), r=10, size=12)
        rr = min(44, (ch - 50) / 2)
        clock(c, x + cw / 2, y - 8 - rr, rr, None)
        lab = f'{h} lewat seperempat' if m == 15 else f'{hour_word(h)} kurang seperempat'
        text(c, x + cw / 2, y - ch + 22, 'pukul ' + lab.split(' ')[0] + ' ' + lab.split(' ')[1], 11, 'CB', T['main'], 'c')
        text(c, x + cw / 2, y - ch + 9, 'seperempat', 10.5, 'CB', T['main'], 'c')

# ================================================================ W5 jam digital dan kegiatanku
def p_w5(c, sh, y, ybot):
    y = instr(c, y, 'Jam digital menulis jam dan menit dengan angka. 06.30 artinya pukul 6 lewat 30 menit, atau setengah tujuh.')
    section_label(c, M, y - 12, 'Bagian A', 'tarik garis dari jam ke jam digital yang sama')
    y -= 22
    ch = 4 * 46 + 12
    card(c, M, y - ch, W - 2 * M, ch)
    for i, ((h, m), (h2, m2)) in enumerate(zip(W5_MATCH_L, W5_MATCH_R)):
        cy = y - 29 - i * 46
        clock(c, M + 110, cy, 21, h, m)
        c.setFillColor(INK); c.circle(M + 146, cy, 3.5, stroke=0, fill=1)
        c.circle(W - M - 176, cy, 3.5, stroke=0, fill=1)
        digital(c, W - M - 120, cy, tm(h2, m2), 15, w=78)
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian B', 'urutkan kegiatan Dimas pagi ini, tulis 1 sampai 5')
    y -= 22
    n = len(W5_URUT); gap = 8; cw = (W - 2 * M - (n - 1) * gap) / n; ch = 98
    for i, (lab, h, m) in enumerate(W5_URUT):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        digital(c, x + cw / 2, y - 22, tm(h, m), 14)
        para(c, f'<b>{lab}</b>', x + 6, y - 38, cw - 12, sty(11, 12.5, align=1))
        abox(c, x + cw / 2 - 15, y - ch + 7, 30, 24)
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian C', 'berapa jam lamanya? hitung lompatan jarum pendek')
    y -= 22
    cols = 3; gap = 10; cw = (W - 2 * M - (cols - 1) * gap) / cols
    ch = y - ybot - 4
    for i, (body, a, b, _) in enumerate(W5_LAMA):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 16, y - 16, str(1 + i), r=10, size=12)
        para(c, body, x + 32, y - 8, cw - 40, sty(10.5, 13))
        r = min(30, (ch - 100) / 2)
        cy = y - ch + 44 + r + 6
        for xx, hh, lab in [(x + cw * 0.27, a, 'mulai'), (x + cw * 0.73, b, 'selesai')]:
            clock(c, xx, cy, r, hh, 0)
            text(c, xx, cy - r - 11, lab, 9.5, 'C', MUTED, 'c')
        x1, x2 = x + cw * 0.27 + r + 3, x + cw * 0.73 - r - 3
        c.setStrokeColor(T['main']); c.setLineWidth(1.5); c.line(x1, cy, x2 - 5, cy)
        path(c, [(x2, cy), (x2 - 6, cy + 3.5), (x2 - 6, cy - 3.5)], T['main'], stroke=0)
        xx = eq(c, x + cw / 2 - 34, y - ch + 20, ['[]'], bw=36, bh=26)
        text(c, xx + 6, y - ch + 15, 'jam', 13, 'CB')

# ================================================================ U1 mengenal uang
def p_u1(c, sh, y, ybot):
    y = instr(c, y, 'Ada uang logam (koin) dan uang kertas. Lihat angka di uangnya untuk tahu nilainya.')
    section_label(c, M, y - 12, 'Bagian A', 'uang logam: tarik garis ke nama yang tepat')
    y -= 22
    ch = 172
    card(c, M, y - ch, W - 2 * M, ch)
    sp = (W - 2 * M) / 4
    for i, (v, w) in enumerate(zip(U1_COINS, U1_WORDS)):
        cx = M + (i + 0.5) * sp
        coin(c, cx, y - 34, 23, v)
        c.setFillColor(INK); c.circle(cx, y - 66, 3.5, stroke=0, fill=1); c.circle(cx, y - ch + 44, 3.5, stroke=0, fill=1)
        c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.roundRect(cx - sp / 2 + 8, y - ch + 10, sp - 16, 24, 8, stroke=1, fill=1)
        text(c, cx, y - ch + 18, w, 11.5, 'CB', INK, 'c')
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian B', 'uang kertas: urutkan dari nilai paling kecil (1) sampai paling besar (7)')
    y -= 22
    cols = 4; gap = 10; cw = (W - 2 * M - (cols - 1) * gap) / cols; ch = 88
    for i, v in enumerate(U1_NOTES):
        r_, q = divmod(i, cols)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        note(c, x + 9, yt - 50, cw - 18, 42, v)
        abox(c, x + cw / 2 - 14, yt - ch + 6, 28, 26, dashed=True)
    x = M + 3 * (cw + gap); yt = y - (ch + 10)
    para(c, 'Gambar uang di lembar ini dibuat sederhana. Lihat juga uang aslinya bersama orang tua.', x + 4, yt - 10, cw - 8, sty(9.5, 12, color=MUTED))
    y -= 2 * (ch + 10) + 2
    section_label(c, M, y - 12, 'Bagian C', 'uang logam atau uang kertas? lingkari jawabannya')
    y -= 22
    n = len(U1_JENIS); gap = 8; cw = (W - 2 * M - (n - 1) * gap) / n
    ch = min(96, y - ybot - 4)
    for i, v in enumerate(U1_JENIS):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        text(c, x + cw / 2, y - 24, rp(v), 13.5, 'CB', INK, 'c')
        for k, o in enumerate(['logam', 'kertas']):
            ow = pdfmetrics.stringWidth(o, 'CB', 11) + 18
            choice(c, x + (cw - ow) / 2, y - 48 - k * 26, [o], size=11)

# ================================================================ U2 uang logam
def p_u2(c, sh, y, ybot):
    y = instr(c, y, 'Jumlahkan nilai semua uang logam. Mulai dari yang paling besar, lalu tambahkan yang lain satu per satu.')
    section_label(c, M, y - 12, 'Bagian A', 'berapa jumlah uangnya?')
    y -= 22
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 92
    for i, g in enumerate(U2_SUM):
        r_, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 10)
        card(c, x, yt - ch, cw, ch, title='Contoh' if i == 0 else None)
        if i: number_bubble(c, x + 16, yt - 16, str(i), r=10, size=12)
        money_row(c, x + 36, yt - 38, g, h=40)
        eq(c, x + cw - 150, yt - ch + 20, ['Jumlah', '[Rp300]' if i == 0 else '[]'], size=13, bw=74, bh=24)
    y -= 3 * (ch + 10) + 2
    section_label(c, M, y - 12, 'Bagian B', 'apakah uangnya cukup untuk membeli? lingkari jawabannya')
    y -= 22
    ch = min(92, (y - ybot - 10) / 2)
    for i, (name, p, cs) in enumerate(U2_CUKUP):
        r_, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(6 + i), r=10, size=12)
        item(c, name, x + 52, yt - 40, 38)
        price_tag(c, x + 52, yt - ch + 18, rp(p), 11.5)
        text(c, x + 100, yt - 22, 'Uangku:', 10.5, 'C', MUTED)
        money_row(c, x + 100, yt - 44, cs, h=30)
        choice(c, x + 100, yt - ch + 18, ['cukup', 'tidak cukup'], size=11)

# ================================================================ U3 uang kertas
def p_u3(c, sh, y, ybot):
    y = instr(c, y, 'Hitung dalam <b>ribu</b> supaya mudah. Contoh: 5 ribu + 2 ribu = 7 ribu, ditulis Rp7.000.')
    section_label(c, M, y - 12, 'Bagian A', 'berapa jumlah uangnya?')
    y -= 22
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 80
    for i, g in enumerate(U3_SUM):
        r_, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 8)
        card(c, x, yt - ch, cw, ch, title='Contoh' if i == 0 else None)
        if i: number_bubble(c, x + 16, yt - 16, str(i), r=10, size=12)
        h = 28 if len(g) <= 3 else 22
        x0 = x + 30 + (cw - 36 - money_w(g, h)) / 2
        money_row(c, x0, yt - 30, g, h=h)
        eq(c, x + cw - 170, yt - ch + 17, ['Jumlah', '[Rp5.000]' if i == 0 else '[]'], size=13, bw=90, bh=23)
    y -= 3 * (ch + 8) + 4
    section_label(c, M, y - 12, 'Bagian B', 'lingkari dompet yang uangnya lebih banyak')
    y -= 22
    ch = 70
    for i, (a, b) in enumerate(U3_BANDING):
        yt = y - i * (ch + 8)
        card(c, M, yt - ch, W - 2 * M, ch)
        number_bubble(c, M + 16, yt - 16, str(6 + i), r=10, size=12)
        bw = (W - 2 * M - 34 - 18) / 2
        for k, (g, lab) in enumerate([(a, 'Dompet Ani'), (b, 'Dompet Budi')]):
            bx = M + 34 + k * (bw + 8)
            c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.roundRect(bx, yt - ch + 7, bw, ch - 14, 10, stroke=1, fill=1)
            text(c, bx + 10, yt - 22, lab, 11, 'CB', T['main'])
            h = 24 if len(g) <= 3 else 22
            money_row(c, bx + (bw - money_w(g, h)) / 2, yt - ch / 2 - 8, g, h=h)
    y -= 2 * (ch + 8) + 4
    section_label(c, M, y - 12, 'Bagian C', 'tukar uang: berapa lembar?')
    y -= 22
    ch = y - ybot - 4
    card(c, M, y - ch, W - 2 * M, ch)
    cw = (W - 2 * M) / 2
    for i, (big, small) in enumerate(U3_TUKAR):
        r_, q = divmod(i, 2)
        x = M + 14 + q * cw; cy = y - ch / 4 - r_ * ch / 2
        number_bubble(c, x + 6, cy, str(8 + i), r=10, size=12)
        eq(c, x + 24, cy, [f'{rp(big)} =', '[]', f'lembar {rp(small)}'], size=12, bw=30, bh=22)

# ================================================================ U4 kembalian
def p_u4(c, sh, y, ybot):
    y = instr(c, y, 'Kembalian = uang yang dibayar \u2212 harga. Bisa juga <b>hitung maju</b> dari harga sampai ke uang yang dibayar.')
    ch = 56
    card(c, M, y - ch, W - 2 * M, ch, fill=T['tint'], stroke=T['mid'], title='Contoh')
    item(c, 'apel', M + 32, y - ch / 2, 32)
    para(c, f'Harga apel <b>Rp3.000</b>. Ani membayar dengan uang <b>Rp5.000</b>. Hitung maju: 3 ribu, 4 ribu, 5 ribu. '
            f'Ada 2 langkah, jadi kembaliannya <b>Rp2.000</b>.', M + 60, y - 10, W - 2 * M - 150, sty(11.5, 14.5))
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian A', 'berapa kembaliannya?')
    y -= 22
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 90
    for i, (name, lab, p, b) in enumerate(U4_A):
        r_, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=10, size=12)
        item(c, name, x + 54, yt - 38, 38)
        price_tag(c, x + 54, yt - ch + 16, rp(p), 11.5)
        xr = x + 106
        text(c, xr, yt - 22, f'Membeli {lab}.', 11, 'CB', INK)
        text(c, xr, yt - 46, 'Membayar', 11, 'C', MUTED)
        note(c, xr + 52, yt - 58, 64, 27, b)
        eq(c, xr, yt - ch + 16, ['Kembalian', '[]'], size=11.5, bw=72, bh=23)
    y -= 3 * (ch + 8) + 2
    section_label(c, M, y - 12, 'Bagian B', 'kembalian dengan uang receh')
    y -= 22
    cols = 3; gap = 10; cw = (W - 2 * M - (cols - 1) * gap) / cols
    ch = y - ybot - 4
    for i, (name, lab, p, b) in enumerate(U4_B):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 16, y - 16, str(7 + i), r=10, size=12)
        item(c, name, x + 46, y - 38, 32)
        price_tag(c, x + 46, y - 68, rp(p), 11)
        text(c, x + 96, y - 22, 'Membayar', 10.5, 'C', MUTED)
        if is_coin(b): coin(c, x + 122, y - 50, 19, val(b))
        else: note(c, x + 94, y - 64, 58, 27, b)
        eq(c, x + 14, y - ch + 18, ['Kembalian', '[]'], size=11.5, bw=64, bh=22)

# ================================================================ U5 bermain jual beli
def p_u5(c, sh, y, ybot):
    y = instr(c, y, 'Selamat datang di <b>Warung Ceria</b>! Lihat daftar harga, lalu bantu teman-teman berbelanja.')
    section_label(c, M, y - 12, 'Bagian A', 'daftar harga Warung Ceria')
    y -= 22
    cols = 4; gap = 8; cw = (W - 2 * M - (cols - 1) * gap) / cols; ch = 62
    for i, (name, lab, p) in enumerate(U5_HARGA):
        r_, q = divmod(i, cols)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 8)
        card(c, x, yt - ch, cw, ch, fill=T['tint'], stroke=T['mid'])
        item(c, name, x + 30, yt - ch / 2, 36)
        text(c, x + 60, yt - 26, lab, 12.5, 'CB')
        text(c, x + 60, yt - 44, rp(p), 12.5, 'CB', T['main'])
    y -= 2 * (ch + 8) + 6
    section_label(c, M, y - 12, 'Bagian B', 'berapa harus dibayar, dan berapa kembaliannya?')
    y -= 22
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 132
    for i, (who, lst, b) in enumerate(U5_BELI):
        r_, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r_ * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=10, size=12)
        belanja = ' dan '.join(f'{n} {LABEL[k].lower()}' for k, n in lst)
        para(c, f'<b>{who}</b> membeli {belanja}.', x + 34, yt - 9, cw - 44, sty(11.5, 14))
        xx = x + 36
        for k, n in lst:
            for _ in range(n):
                item(c, k, xx, yt - 46, 26); xx += 30
            xx += 8
        eq(c, x + 14, yt - 78, ['Harus dibayar', '[]'], size=11.5, bw=82, bh=22)
        text(c, x + 14, yt - ch + 18, 'Membayar', 11.5, 'CB')
        note(c, x + 72, yt - ch + 7, 56, 26, b)
        eq(c, x + 138, yt - ch + 20, ['Kembali', '[]'], size=11.5, bw=60, bh=22)
    y -= 2 * (ch + 10) + 2
    h = y - ybot - 4
    if h > 40:
        card(c, M, y - h, W - 2 * M, h, fill=T['tint'], stroke=T['mid'], title='Ayo bermain!')
        para(c, '<b>Main warung-warungan:</b> satu orang jadi penjual, satu orang jadi pembeli. Pakai uang mainan di halaman '
                '<b>Uang Mainan</b>. Pembeli memilih barang dan membayar. Penjual menghitung kembaliannya. Lalu bertukar peran.',
             M + 14, y - 12, W - 2 * M - 140, sty(11, 14))

# ================================================================ data lembar
SHEETS = [
 dict(code='W1', kind='JAM', level='Kelas 1', title='Mengenal Jam', sub='Jarum pendek, jarum panjang, dan jam tepat', fn=p_w1,
      tips='Kalau ada jam dinding di rumah, tunjukkan dulu jarum pendek dan jarum panjangnya. '
           'Pada jam tepat, jarum panjang selalu di angka 12, jadi anak cukup membaca angka yang ditunjuk jarum pendek.',
      amati='Anak bisa menunjukkan mana jarum pendek dan jarum panjang, dan membaca jam tepat tanpa bantuan.'),
 dict(code='W2', kind='JAM', level='Kelas 1', title='Jam Setengah', sub='Membaca jam saat jarum panjang di angka 6', fn=p_w2,
      tips='Bagian yang paling sering keliru: pukul 03.30 dibaca <i>setengah empat</i>, bukan setengah tiga. '
           'Jelaskan bahwa jarum pendek sudah lewat angka 3 dan sedang menuju angka 4. Bagian B sengaja memuat pilihan yang mirip.',
      amati='Anak menjelaskan bahwa setengah empat berarti jarum pendek di antara 3 dan 4.'),
 dict(code='W3', kind='JAM', level='Kelas 1-2', title='Gambar Jarumnya', sub='Menggambar jarum untuk jam tepat dan jam setengah', fn=p_w3,
      tips='Perhatikan panjang jarumnya: jarum pendek berhenti sebelum angka, jarum panjang hampir menyentuh garis menit. '
           'Untuk jam setengah, jarum pendek digambar di antara dua angka, tidak tepat di angka.',
      amati='Gambar jarum pendek dan panjang bisa dibedakan, dan jarum pendek di jam setengah ada di antara dua angka.'),
 dict(code='W4', kind='JAM', level='Kelas 2', title='Seperempat Jam', sub='Lewat seperempat dan kurang seperempat', fn=p_w4,
      tips='Satu putaran jarum panjang dibagi 4 seperti potongan kue. Pukul 05.45 dibaca <i>pukul 6 kurang seperempat</i>, '
           'karena 15 menit lagi pukul 6. Jarum pendeknya sudah dekat angka 6.',
      amati='Anak bisa membaca 02.15 sebagai lewat seperempat dan 05.45 sebagai kurang seperempat.'),
 dict(code='W5', kind='JAM', level='Kelas 2', title='Jam Digital dan Kegiatanku', sub='Jam digital, urutan kegiatan, dan lama waktu', fn=p_w5,
      tips='Di Bagian C, ajak anak menghitung lompatan jarum pendek dari jam mulai sampai jam selesai. '
           'Sambungkan dengan jadwal anak sendiri, misalnya jam masuk dan pulang sekolah.',
      amati='Anak mencocokkan jam digital dengan jam jarum dan bisa menghitung lama kegiatan dalam jam.'),
 dict(code='U1', kind='UANG', level='Kelas 1', title='Mengenal Uang Rupiah', sub='Uang logam, uang kertas, dan nilainya', fn=p_u1,
      tips='Gambar uang di sini sengaja dibuat sederhana dan bukan tiruan uang asli. Warnanya dibuat mirip supaya anak mudah mengenali. '
           'Paling baik, kenalkan juga uang asli dan biarkan anak memegang serta membaca angkanya.',
      amati='Anak bisa menyebut nilai uang dan mengurutkan uang kertas dari yang paling kecil.'),
 dict(code='U2', kind='UANG', level='Kelas 1-2', title='Menghitung Uang Logam', sub='Menjumlah uang logam sampai Rp1.000', fn=p_u2,
      tips='Pakai uang logam asli atau tutup botol yang diberi angka. Ajarkan menghitung dari koin terbesar: '
           '500, lalu 700, lalu 800. Cara ini lebih cepat daripada menghitung acak.',
      amati='Anak menjumlah uang logam dengan memulai dari nilai terbesar.'),
 dict(code='U3', kind='UANG', level='Kelas 2', title='Menghitung Uang Kertas', sub='Menjumlah, membandingkan, dan menukar uang kertas', fn=p_u3,
      tips='Bagian B mengajarkan bahwa lembar yang lebih banyak belum tentu nilainya lebih besar. '
           'Untuk Bagian C, anak boleh menjumlah berulang, misalnya 2 ribu + 2 ribu + ... sampai 10 ribu.',
      amati='Anak menghitung uang dalam ribuan dan tidak tertipu oleh banyaknya lembar.'),
 dict(code='U4', kind='UANG', level='Kelas 2', title='Uang Kembalian', sub='Menghitung kembalian saat berbelanja', fn=p_u4,
      tips='Cara hitung maju sama dengan cara penjual di warung menghitung kembalian. '
           'Ajak anak berlatih saat benar-benar berbelanja, lalu minta ia memeriksa kembaliannya.',
      amati='Anak bisa menghitung kembalian dengan pengurangan atau hitung maju.'),
 dict(code='U5', kind='BERMAIN', level='Kelas 1-2', title='Bermain Jual Beli', sub='Menghitung belanjaan dan kembalian di warung', fn=p_u5,
      tips='Cetak halaman Uang Mainan, gunting, lalu mainkan warung-warungan dengan barang di rumah. '
           'Soal 4 sengaja dibuat uang pas, jadi kembaliannya Rp0.',
      amati='Anak menjumlah belanjaan dua barang dan menghitung kembaliannya sendiri.'),
]

def key_text(code):
    if code == 'W1':
        return ('Bagian A: angka yang hilang 1, 4, 6, 8, 11. Bagian B: ' +
                ', '.join(f'{i + 1}) pukul {h}' for i, h in enumerate(W1_TEPAT) if i) + '.')
    if code == 'W2':
        a = ', '.join(f'{i + 1}) {tm(h, m)}, setengah {hour_word(h)}' for i, (h, m) in enumerate(W2_SET))
        b = ', '.join(f'{7 + i}) ' + (f'pukul {h}' if m == 0 else f'setengah {hour_word(h)}') for i, ((h, m), _) in enumerate(W2_PILIH))
        return f'Bagian A: {a}. Bagian B: {b}.'
    if code == 'W3':
        def d(h, m):
            if m == 0: return f'jarum pendek di {h}, jarum panjang di 12'
            return f'jarum pendek di antara {h} dan {hour_word(h)}, jarum panjang di 6'
        return 'Bagian A: ' + '; '.join(f'{i}) {d(h, m)}' for i, (h, m) in enumerate(W3_DRAW) if i) + \
               '. Bagian B: jawaban bebas, periksa bahwa jarumnya sesuai dengan jam yang ditulis.'
    if code == 'W4':
        def r(h, m):
            return f'pukul {h} lewat seperempat' if m == 15 else f'pukul {hour_word(h)} kurang seperempat'
        a = ', '.join(f'{i + 1}) {tm(h, m)}, {r(h, m)}' for i, (h, m) in enumerate(W4_READ))
        def d(h, m):
            if m == 15: return f'jarum panjang di 3, jarum pendek sedikit lewat {h}'
            return f'jarum panjang di 9, jarum pendek hampir sampai {hour_word(h)}'
        b = '; '.join(f'{7 + i}) {d(h, m)}' for i, (h, m) in enumerate(W4_DRAW))
        return f'Bagian A: {a}. Bagian B: {b}.'
    if code == 'W5':
        a = ', '.join(f'jam ke-{i + 1} dari atas ke {tm(h, m)}' for i, (h, m) in enumerate(W5_MATCH_L))
        order = {t[0]: k + 1 for k, t in enumerate(sorted(W5_URUT, key=lambda t: (t[1], t[2])))}
        b = ', '.join(f'{lab} {order[lab]}' for lab, _, _ in W5_URUT)
        cc = ', '.join(f'{i + 1}) {b_ - a_} jam' for i, (_, a_, b_, _) in enumerate(W5_LAMA))
        return f'Bagian A: {a}. Bagian B (dari kiri): {b}. Bagian C: {cc}.'
    if code == 'U1':
        a = ', '.join(f'{num(v)} ke {next(w for w, x in WORD_VAL.items() if x == v)}' for v in U1_COINS)
        order = {v: k + 1 for k, v in enumerate(sorted(U1_NOTES))}
        b = ', '.join(f'{num(v)} = {order[v]}' for v in U1_NOTES)
        cc = ', '.join(f'{rp(v)} {"logam" if v in LOGAM_SAJA else "kertas"}' for v in U1_JENIS)
        return f'Bagian A: {a}. Bagian B (dari kiri atas): {b}. Bagian C: {cc}.'
    if code == 'U2':
        a = ', '.join(f'{i}) {rp(sum(g))}' for i, g in enumerate(U2_SUM) if i)
        b = ', '.join(f'{6 + i}) {"cukup" if sum(cs) >= p else "tidak cukup"} (uangnya {rp(sum(cs))})' for i, (_, p, cs) in enumerate(U2_CUKUP))
        return f'Bagian A: {a}. Bagian B: {b}.'
    if code == 'U3':
        a = ', '.join(f'{i}) {rp(sum(g))}' for i, g in enumerate(U3_SUM) if i)
        b = ', '.join(f'{6 + i}) {"Dompet Ani" if sum(x) > sum(y_) else "Dompet Budi"} ({rp(sum(x))} dan {rp(sum(y_))})' for i, (x, y_) in enumerate(U3_BANDING))
        cc = ', '.join(f'{rp(bg)} = {bg // sm} lembar {rp(sm)}' for bg, sm in U3_TUKAR)
        return f'Bagian A: {a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'U4':
        a = ', '.join(f'{i + 1}) {rp(b - p)}' for i, (_, _, p, b) in enumerate(U4_A))
        b = ', '.join(f'{7 + i}) {rp(val(bb) - p)}' for i, (_, _, p, bb) in enumerate(U4_B))
        return f'Bagian A: {a}. Bagian B: {b}.'
    if code == 'U5':
        return '; '.join(f'{i + 1}) dibayar {rp(u5_total(l))}, kembali {rp(b - u5_total(l))}' + (' (uang pas)' if b == u5_total(l) else '')
                         for i, (_, l, b) in enumerate(U5_BELI)) + '.'

def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

# ================================================================ sampul, uang mainan, kunci
def build_cover(c):
    global T; T = THEMES['JAM']
    band = 320
    c.setFillColor(NAVY); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(THEMES)
    for k, key in enumerate(keys):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', GOLD)
    text(c, M + 4, H - 114, 'Jam dan Uang', 46, 'CB', white)
    text(c, M + 4, H - 146, 'Lembar latihan berwarna untuk anak SD', 15.5, 'C', white)
    text(c, M + 4, H - 172, '10 lembar  \u00b7  kelas 1-2  \u00b7  kunci dan panduan', 14, 'CB', Color(0.80, 0.84, 0.95))
    clock(c, W - M - 92, H - 140, 80, 4, 30, rim=THEMES['JAM']['main'])
    bx = M + 4; by = H - band + 44
    note(c, bx, by, 120, 56, 10000)
    note(c, bx + 132, by, 120, 56, 5000)
    for k, v in enumerate([500, 200, 100]):
        coin(c, bx + 290 + k * 52, by + 28, 23, v)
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
    para(c, '1. Lembar W1 sampai W5 tentang jam. W1 dan W2 untuk kelas 1, W4 dan W5 untuk kelas 2.<br/>'
            '2. Lembar U1 sampai U5 tentang uang. U1 dan U2 dimulai dari uang logam, U3 dan U4 memakai uang kertas.<br/>'
            '3. U5 adalah permainan warung. Cetak juga halaman Uang Mainan, lalu gunting.<br/>'
            '4. Kunci dan panduan untuk orang tua dan guru ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Penulisan jam mengikuti kebiasaan di Indonesia: 03.30 dibaca setengah empat, 03.45 dibaca empat kurang seperempat. '
            'Gambar uang dibuat sederhana dan bukan tiruan uang asli. Pecahan yang dipakai mengikuti uang rupiah yang beredar: '
            'logam Rp100, Rp200, Rp500, Rp1.000 dan kertas Rp1.000 sampai Rp100.000.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_mainan(c):
    global T; T = THEMES['BERMAIN']
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'UANG MAINAN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 66, 'Uang Mainan untuk Bermain Warung', 23, 'CB')
    text(c, M, H - 84, 'Gunting di garis putus-putus. Ini uang mainan, bukan uang asli. Cetak lebih dari satu kali kalau perlu.', 11, 'C', MUTED)
    y = H - 104
    nw, nh = (W - 2 * M - 12) / 3, 76
    notes = [1000, 1000, 1000, 2000, 2000, 2000, 5000, 5000, 5000, 10000, 10000, 10000, 20000, 20000, 50000]
    for i, v in enumerate(notes):
        r_, q = divmod(i, 3)
        x = M + q * (nw + 6); yt = y - r_ * (nh + 8)
        c.saveState(); c.setStrokeColor(GRAY); c.setLineWidth(0.8); c.setDash(4, 3)
        c.rect(x - 3, yt - nh - 3, nw + 6, nh + 6, stroke=1, fill=0); c.restoreState()
        note(c, x, yt - nh, nw, nh, v, mainan=True)
    y -= 5 * (nh + 8) + 10
    r = 24; cols = 8
    cw = (W - 2 * M) / cols
    coins = [100] * 6 + [200] * 6 + [500] * 6 + ['k1000'] * 6
    for i, v in enumerate(coins):
        r_, q = divmod(i, cols)
        cx = M + (q + 0.5) * cw; cy = y - r - 8 - r_ * (2 * r + 18)
        c.saveState(); c.setStrokeColor(GRAY); c.setLineWidth(0.8); c.setDash(4, 3)
        c.circle(cx, cy, r + 4, stroke=1, fill=0); c.restoreState()
        coin(c, cx, cy, r, val(v), mainan=True)
    footer(c, 'Uang mainan')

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
    name = 'Jam dan Uang SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_mainan, build_kunci]
    make(os.path.join(out, 'Jam-dan-Uang-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Uang-Mainan.pdf'), [build_mainan], 'Uang Mainan - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
