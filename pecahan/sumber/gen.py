# -*- coding: utf-8 -*-
# deswara.id/worksheet: Pecahan kelas 3-5 SD (F1-F10). Gambar dasar dari sumber seri Perkalian dan Pembagian / Calistung TK.
# Semua gambar dibuat sendiri dengan bentuk dasar reportlab. Jawaban dihitung dengan modul fractions dan dicek di cek().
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



# ================================================================ seri pecahan
SERIES = 'PECAHAN SD'
LIGHT = Color(0.95, 0.96, 0.97)
NAVY = Color(0.16, 0.22, 0.45)
GOLD = Color(0.90, 0.68, 0.15)
TIMES = '\u00d7'
DIV = ':'
MINUS = '\u2212'
FILL = Color(0.99, 0.71, 0.30)     # warna bagian yang diarsir, sama di semua lembar
FILL2 = Color(0.45, 0.70, 0.95)    # warna kedua (bagian yang ditambah)

THEMES = {
 'MENGENAL':      dict(main=Color(0.25, 0.45, 0.82), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
 'MEMBANDINGKAN': dict(main=Color(0.13, 0.55, 0.40), tint=Color(0.90, 0.97, 0.93), mid=Color(0.62, 0.86, 0.73)),
 'BERHITUNG':     dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'TANTANGAN':     dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
}
T = THEMES['MENGENAL']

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

# ================================================================ alat gambar pecahan
from fractions import Fraction as Fr
from math import gcd

def _vw(v, size):
    return pdfmetrics.stringWidth(str(v), 'CB', size)

def _part_w(v, size, bw):
    if v == '': return bw
    if str(v).startswith('*'): return max(bw, _vw(str(v)[1:], size) + 10)
    return _vw(v, size)

def frac_w(n, d, size=15, bw=22):
    return max(_part_w(n, size, bw), _part_w(d, size, bw)) + 8

def draw_frac(c, x, cy, n, d, size=15, bw=22, bh=None, col=INK):
    """pecahan bersusun; x = kiri, garis pecahan di cy. '' = kotak kosong, '*v' = kotak berisi contoh."""
    bh = bh or size + 4
    w = frac_w(n, d, size, bw); cx = x + w / 2; g = 2.5
    for v, top in ((n, True), (d, False)):
        sv = str(v)
        if sv == '' or sv.startswith('*'):
            bwv = _part_w(v, size, bw)
            by = cy + g if top else cy - g - bh
            abox(c, cx - bwv / 2, by, bwv, bh, sv[1:] if sv.startswith('*') else '', size=size)
        else:
            yy = cy + g + size * 0.2 if top else cy - g - size * 0.86
            text(c, cx, yy, sv, size, 'CB', col, 'c')
    c.setStrokeColor(col); c.setLineWidth(max(1.0, size / 12)); c.line(x + 1, cy, x + w - 1, cy)
    return w

def mixed_w(wh, n, d, size=15, bw=22):
    ww = _part_w(wh, size * 1.3, bw + 4)
    return ww + 3 + frac_w(n, d, size, bw)

def draw_mixed(c, x, cy, wh, n, d, size=15, bw=22, col=INK):
    sw = str(wh); big = size * 1.3
    ww = _part_w(wh, big, bw + 4)
    if sw == '' or sw.startswith('*'):
        h = 2 * (size + 4) + 5
        abox(c, x, cy - h / 2, ww, h, sw[1:] if sw.startswith('*') else '', size=big)
    else:
        text(c, x + ww / 2, cy - big * 0.34, sw, big, 'CB', col, 'c')
    draw_frac(c, x + ww + 3, cy, n, d, size, bw, col=col)
    return mixed_w(wh, n, d, size, bw)

def tok_w(t, size=15, bw=22, gap=6):
    if isinstance(t, tuple):
        if t[0] == 'f': return frac_w(t[1], t[2], size, bw)
        if t[0] == 'm': return mixed_w(t[1], t[2], t[3], size, bw)
    if t == 'O': return size * 1.6
    if t.startswith('[') and t.endswith(']'):
        v = t[1:-1]
        return max(bw + 6, _vw(v, size) + 12) if v else bw + 6
    return pdfmetrics.stringWidth(t, 'CB', size)

def feq_w(toks, size=15, bw=22, gap=6):
    return sum(tok_w(t, size, bw) for t in toks) + gap * (len(toks) - 1)

def feq(c, x, cy, toks, size=15, bw=22, gap=6, col=INK):
    """deret token: teks, '[]'/'[v]' kotak, 'O' lingkaran tanda, ('f', n, d) pecahan, ('m', w, n, d) campuran"""
    for t in toks:
        w = tok_w(t, size, bw)
        if isinstance(t, tuple) and t[0] == 'f':
            draw_frac(c, x, cy, t[1], t[2], size, bw, col=col)
        elif isinstance(t, tuple) and t[0] == 'm':
            draw_mixed(c, x, cy, t[1], t[2], t[3], size, bw, col=col)
        elif t == 'O':
            c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(white)
            c.circle(x + w / 2, cy, size * 0.72, stroke=1, fill=1)
        elif t.startswith('[') and t.endswith(']'):
            v = t[1:-1]
            abox(c, x, cy - (size + 9) / 2, w, size + 9, v, size=size)
        else:
            text(c, x, cy - size * 0.34, t, size, 'CB', col)
        x += w + gap
    return x - gap

def F_(fr):
    """Fraction -> token"""
    return ('f', fr.numerator, fr.denominator)

def fstr(fr, mixed=True):
    fr = Fr(fr)
    if fr.denominator == 1: return str(fr.numerator)
    if mixed and fr > 1:
        w = fr.numerator // fr.denominator
        r = fr - w
        return f'{w} {r.numerator}/{r.denominator}'
    return f'{fr.numerator}/{fr.denominator}'

def fs(n, d):
    return f'{n}/{d}'

# ---------------------------------------------------------------- bangun
def circle_parts(c, cx, cy, r, angles, shaded, fill=None, fill_of=None, lw=1.2):
    """lingkaran dibagi sudut-sudut 'angles' (derajat, searah jarum jam dari atas); shaded = set indeks"""
    c.setStrokeColor(INK); c.setLineWidth(lw)
    if len(angles) == 1:
        c.setFillColor((fill_of or {}).get(0, fill or FILL) if 0 in shaded else white)
        c.circle(cx, cy, r, stroke=1, fill=1); return
    a = 90.0
    for i, ext in enumerate(angles):
        col = (fill_of or {}).get(i, fill or FILL) if i in shaded else white
        c.setFillColor(col)
        c.wedge(cx - r, cy - r, cx + r, cy + r, a - ext, ext, stroke=1, fill=1)
        a -= ext

def circle_frac(c, cx, cy, r, n, k, fill=None, lw=1.2, fill_of=None):
    sh = set(k) if isinstance(k, (set, list, tuple)) else set(range(k))
    circle_parts(c, cx, cy, r, [360.0 / n] * n, sh, fill, fill_of, lw)

def bar_frac(c, x, y, w, h, n, k, fill=None, lw=1.2, fill_of=None, widths=None):
    sh = set(k) if isinstance(k, (set, list, tuple)) else set(range(k))
    widths = widths or [1.0 / n] * n
    c.setStrokeColor(INK); c.setLineWidth(lw)
    xx = x
    for i, fw in enumerate(widths):
        c.setFillColor((fill_of or {}).get(i, fill or FILL) if i in sh else white)
        c.rect(xx, y, w * fw, h, stroke=1, fill=1)
        xx += w * fw

def grid_frac(c, x, y, w, h, rows, cols, k, fill=None, lw=1.2):
    sh = set(k) if isinstance(k, (set, list, tuple)) else set(range(k))
    cw, chh = w / cols, h / rows
    c.setStrokeColor(INK); c.setLineWidth(lw)
    for r in range(rows):
        for q in range(cols):
            i = r * cols + q
            c.setFillColor(fill or FILL if i in sh else white)
            c.rect(x + q * cw, y + h - (r + 1) * chh, cw, chh, stroke=1, fill=1)

def nline(c, x0, x1, y, d, show=(), boxes=(), arrow=None, size=12, whole=1, ends=True, letters=None):
    """garis bilangan 0..whole dibagi d tiap satuan. show/boxes = indeks titik (1..d*whole-1)."""
    n = d * whole
    c.setStrokeColor(INK); c.setLineWidth(1.6); c.line(x0 - 6, y, x1 + 6, y)
    step = (x1 - x0) / n
    for i in range(n + 1):
        xx = x0 + i * step
        big = (i % d == 0)
        c.setLineWidth(1.6 if big else 1.1)
        c.line(xx, y - (8 if big else 5), xx, y + (8 if big else 5))
        if big and ends:
            text(c, xx, y - 26, str(i // d), size + 3, 'CB', INK, 'c')
        elif i in show:
            fw = frac_w(i, d, size); draw_frac(c, xx - fw / 2, y - 22, i, d, size)
        elif i in boxes:
            fw = frac_w('', '', size, 18); draw_frac(c, xx - fw / 2, y - 24, '', '', size, 18, bh=16)
    if arrow is not None:
        xx = x0 + arrow * step
        c.setFillColor(RED); c.setStrokeColor(RED); c.setLineWidth(2)
        c.line(xx, y + 30, xx, y + 13)
        path(c, [(xx - 6, y + 15), (xx + 6, y + 15), (xx, y + 7)], RED, stroke=0)
    return step

def fraction_wall(c, x, ytop, w, rows, rh=21, size=9.5):
    cols = [Color(0.85, 0.85, 0.88), Color(0.99, 0.80, 0.55), Color(0.70, 0.88, 0.74), Color(0.72, 0.83, 0.98),
            Color(0.98, 0.76, 0.80), Color(0.86, 0.78, 0.98)]
    for r, dd in enumerate(rows):
        yy = ytop - (r + 1) * rh
        cw = w / dd
        for q in range(dd):
            c.setFillColor(cols[r % len(cols)]); c.setStrokeColor(INK); c.setLineWidth(1)
            c.rect(x + q * cw, yy, cw, rh, stroke=1, fill=1)
            if dd == 1:
                text(c, x + w / 2, yy + rh / 2 - 4, '1', 12, 'CB', INK, 'c')
            else:
                text(c, x + q * cw + cw / 2, yy + rh / 2 - 3.5, f'1/{dd}', size, 'CB', INK, 'c')
    return ytop - len(rows) * rh

def pill(c, cx, cy, s, size=11, pad=9):
    w = pdfmetrics.stringWidth(s, 'CB', size) + 2 * pad
    c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(1.2)
    c.roundRect(cx - w / 2, cy - 9, w, 18, 9, stroke=1, fill=1)
    text(c, cx, cy - size * 0.34, s, size, 'CB', T['main'], 'c')
    return w

def ex_tag(c, x, y):
    c.setFillColor(GOLD); c.roundRect(x, y - 7, 44, 15, 6, stroke=0, fill=1)
    text(c, x + 22, y - 3, 'Contoh', 9.5, 'CB', white, 'c')

# ================================================================ data dan kunci (dicek dengan assert di cek())
# F1 bagian dari keseluruhan: (jenis, pembagian, banyak diarsir)
F1_A = [('lingkaran', 4, 1), ('batang', 3, 2), ('lingkaran', 6, 5), ('kotak', (2, 4), 3), ('batang', 5, 4), ('kotak', (2, 5), 7)]
F1_B = [('lingkaran', 3, Fr(1, 3)), ('batang', 6, Fr(5, 6)), ('kotak', (2, 2), Fr(3, 4)), ('lingkaran', 5, Fr(2, 5))]
# F1 C: bagian sama besar? (jenis, ukuran bagian) -> sama jika semua ukuran sama
F1_C = [('persegi2', [0.5, 0.5]), ('lingkaran', [140, 220]), ('batang', [0.2, 0.3, 0.5]),
        ('diagonal', [1, 1, 1, 1]), ('lingkaran', [60, 120, 90, 90]), ('batang', [0.25, 0.25, 0.25, 0.25])]

def f1_parts(item):
    kind, n, _ = item
    return n[0] * n[1] if kind == 'kotak' else n

# F2 pecahan dari kumpulan: (gambar, banyak, warna-warna, yang ditanya, indeks warna ditanya)
F2_A = [('balon', [RED, RED, BLUE, BLUE, BLUE], 'Balon merah', RED),
        ('apel', [GREEN, RED, RED, RED, RED, RED], 'Apel hijau', GREEN),
        ('ikan', [ORANGE, BLUE, ORANGE, BLUE, BLUE, ORANGE, BLUE, BLUE], 'Ikan biru', BLUE),
        ('topi', [YELLOW, BLUE, YELLOW, YELLOW], 'Topi kuning', YELLOW)]
F2_B = [(Fr(1, 2), 10, 'kue'), (Fr(1, 3), 12, 'tomat'), (Fr(1, 4), 8, 'pisang'), (Fr(2, 3), 9, 'bintang')]
F2_C = [('Ibu membeli 12 butir telur. Sebanyak 1/4 bagian dipakai untuk membuat kue. Berapa butir telur yang dipakai?', Fr(1, 4) * 12, 'butir'),
        ('Di kelas ada 20 kursi. Sebanyak 1/5 bagian kursi berwarna merah. Berapa kursi yang berwarna merah?', Fr(1, 5) * 20, 'kursi')]

def f2_count(colors, want):
    return sum(1 for q in colors if q is want)

# F3 garis bilangan
F3_A = [(4, {2}, {1, 3}), (5, {1, 4}, {2, 3}), (8, {1, 4, 7}, {2, 3, 5, 6})]   # (penyebut, ditampilkan, kotak kosong)
F3_B = [(3, 2), (6, 5), (10, 7)]                                                 # (penyebut, titik panah)
F3_C = [Fr(1, 6), Fr(7, 8), Fr(2, 9), Fr(4, 5)]

def f3_near(fr):
    return 0 if fr < Fr(1, 2) else 1

# F4 senilai
F4_WALL = [1, 2, 3, 4, 6, 8]
F4_A = [((1, 2), ('', 4)), ((1, 2), ('', 8)), ((1, 3), ('', 6)), ((3, 4), ('', 8)), ((2, 3), (4, '')), ((1, 4), (2, ''))]
F4_B = [((2, 5), ('', 10)), ((3, 7), ('', 21)), ((4, 9), (12, '')), ((5, 6), ('', 24))]
F4_C = [(4, 10), (9, 12), (10, 15), (5, 25), (6, 14), (16, 20)]

def f4_fill(a, b):
    """isi kotak kosong pada a = b"""
    fa = Fr(*a)
    n, d = b
    if n == '': return fa * d
    return Fr(n, 1) / fa

# F5 membandingkan
F5_A = [((6, 9), (4, 9)), ((2, 11), (7, 11)), ((3, 10), (9, 10)), ((11, 12), (7, 12))]
F5_B = [((1, 4), (1, 6)), ((2, 9), (2, 5)), ((3, 4), (3, 8)), ((1, 10), (1, 7))]
F5_C = [((2, 3), (3, 4)), ((5, 6), (7, 9)), ((3, 5), (6, 10)), ((1, 2), (4, 9))]

def sign(a, b):
    a, b = Fr(*a), Fr(*b)
    return '<' if a < b else ('>' if a > b else '=')

def lcm(a, b): return a * b // gcd(a, b)

# F6 mengurutkan
F6_A = [[(5, 9), (2, 9), (8, 9), (4, 9)], [(1, 3), (1, 8), (1, 2), (1, 5)], [(3, 4), (1, 2), (5, 8), (3, 8)]]
F6_B = [(2, 3), (5, 6), (1, 2), (7, 12)]
F6_RUN = [('Rani', 'R', (3, 5)), ('Bayu', 'B', (7, 10)), ('Cici', 'C', (1, 2)), ('Dodi', 'D', (4, 5))]

# F7 penyebut sama
F7_A = [((2, 7), '+', (3, 7)), ((5, 6), '-', (2, 6))]
F7_B = [((1, 5), '+', (2, 5)), ((4, 9), '+', (3, 9)), ((3, 8), '+', (3, 8)), ((5, 8), '+', (3, 8)),
        ((2, 11), '+', (5, 11)), ((7, 10), '-', (4, 10)), ((11, 12), '-', (5, 12)), ((9, 10), '-', (3, 10))]
F7_C = [('Dodi makan 3/8 bagian roti tawar. Adiknya makan 2/8 bagian roti yang sama. Berapa bagian roti yang mereka makan?', ((3, 8), '+', (2, 8)), 'bagian'),
        ('Kak Wulan punya pita 9/12 meter. Sebanyak 5/12 meter dipakai untuk menghias kado. Berapa meter sisa pitanya?', ((9, 12), '-', (5, 12)), 'meter')]

def calc(t):
    a, op, b = t
    a, b = Fr(*a), Fr(*b)
    return a + b if op == '+' else a - b

def opch(op):
    return '+' if op == '+' else MINUS

# F8 penyebut berbeda
F8_EX = ((1, 2), '+', (1, 4))
F8_A = [((1, 3), '+', (1, 6)), ((3, 4), '-', (3, 8)), ((2, 5), '+', (3, 10)), ((5, 6), '-', (1, 2))]
F8_B = [((1, 2), '+', (1, 5)), ((2, 3), '+', (1, 4)), ((5, 6), '-', (3, 4)), ((7, 10), '-', (1, 4)), ((1, 3), '+', (2, 5)), ((3, 4), '+', (1, 8))]

def f8_step(t):
    """penyebut bersama (KPK) dan kedua pembilang"""
    (a, b), op, (p, q) = t
    L = lcm(b, q)
    return L, a * L // b, p * L // q

# F9 pecahan campuran
F9_A = [(2, 4, 3, 'lingkaran'), (1, 3, 1, 'batang'), (3, 2, 1, 'lingkaran')]    # (utuh, dibagi, sisa diarsir)
F9_B1 = [(9, 4), (13, 5), (17, 6), (10, 3)]
F9_B2 = [(1, 2, 3), (2, 1, 5), (3, 3, 4), (4, 1, 2)]
F9_C = [((1, 1, 4), '+', (2, 2, 4)), ((3, 4, 5), '-', (1, 1, 5)), ((2, 2, 3), '+', (1, 2, 3)), ((4, 5, 6), '-', (2, 1, 6))]

def mx(t):
    w, n, d = t
    return w + Fr(n, d)

def calc_m(t):
    a, op, b = t
    return mx(a) + mx(b) if op == '+' else mx(a) - mx(b)

# F10 soal cerita: (cerita, jawaban, kalimat matematika, satuan, ikon)
F10 = [
 ('Buku cerita Sinta tebalnya 40 halaman. Hari ini Sinta sudah membaca 1/4 bagian buku itu. Berapa halaman yang sudah ia baca?',
  Fr(1, 4) * 40, '1/4 \u00d7 40 = 10', 'halaman', 'buku'),
 ('Ayah mengecat pagar. Pagi hari ia mengecat 2/9 bagian pagar, sore hari 4/9 bagian. Berapa bagian pagar yang sudah dicat?',
  Fr(2, 9) + Fr(4, 9), '2/9 + 4/9 = 6/9 = 2/3', 'bagian', None),
 ('Botol minum Rudi berisi 7/10 liter air. Rudi meminum 3/10 liter. Berapa liter air yang masih ada di botol?',
  Fr(7, 10) - Fr(3, 10), '7/10 \u2212 3/10 = 4/10 = 2/5', 'liter', None),
 ('Di kelas Dewi ada 30 siswa. Sebanyak 2/5 bagian siswa berangkat sekolah naik sepeda. Berapa siswa yang naik sepeda?',
  Fr(2, 5) * 30, '30 : 5 = 6, lalu 2 \u00d7 6 = 12', 'siswa', None),
 ('Kemarin Nenek memanen 1/2 kg cabai. Hari ini Nenek memanen 3/4 kg cabai. Berapa kg cabai hasil panen Nenek semuanya?',
  Fr(1, 2) + Fr(3, 4), '2/4 + 3/4 = 5/4 = 1 1/4', 'kg', None),
 ('Bayu punya tali rafia 5/6 meter. Ia memakai 1/3 meter untuk mengikat kardus. Berapa meter sisa tali rafianya?',
  Fr(5, 6) - Fr(1, 3), '5/6 \u2212 2/6 = 3/6 = 1/2', 'meter', None),
 ('Jarak rumah Kakak ke sekolah 2 3/4 km. Kakak sudah bersepeda sejauh 1 1/4 km. Berapa km lagi jarak yang harus ditempuh?',
  Fr(11, 4) - Fr(5, 4), '2 3/4 \u2212 1 1/4 = 1 2/4 = 1 1/2', 'km', None),
 ('Ibu membuat 3 loyang puding. Setiap loyang dipotong menjadi 8 potong sama besar. Tamu memakan 13 potong. Berapa loyang puding yang dimakan tamu?',
  Fr(13, 8), '13 potong = 13/8 loyang = 1 5/8', 'loyang', 'kue'),
]

def cek():
    # F1
    for it in F1_A: assert 0 < it[2] < f1_parts(it)
    assert [fs(it[2], f1_parts(it)) for it in F1_A] == ['1/4', '2/3', '5/6', '3/8', '4/5', '7/10']
    for kind, n, fr in F1_B:
        parts = n[0] * n[1] if kind == 'kotak' else n
        assert (fr * parts).denominator == 1
    same = [len(set(p)) == 1 for _, p in F1_C]
    assert same == [True, False, False, True, False, True]
    for kind, p in F1_C:
        if kind == 'lingkaran': assert sum(p) == 360
        if kind == 'batang': assert abs(sum(p) - 1) < 1e-9
    # F2
    assert [(f2_count(cs, w), len(cs)) for _, cs, _, w in F2_A] == [(2, 5), (1, 6), (5, 8), (3, 4)]
    for fr, n, _ in F2_B: assert n % fr.denominator == 0
    assert [fr * n for fr, n, _ in F2_B] == [5, 4, 2, 6]
    assert [a for _, a, _ in F2_C] == [3, 4]
    # F3
    for d, sh, bx in F3_A: assert sh | bx == set(range(1, d)) and not (sh & bx)
    assert [f3_near(f) for f in F3_C] == [0, 1, 0, 1]
    for f in F3_C: assert f != Fr(1, 2)
    # F4
    assert [f4_fill(a, b) for a, b in F4_A] == [2, 4, 2, 6, 6, 8]
    for a, b in F4_A:
        v = f4_fill(a, b); n, d = b
        full = Fr(v if n == '' else n, d if d != '' else v)
        assert full == Fr(*a) and (full.denominator if False else (d if d != '' else v)) in F4_WALL
    assert [f4_fill(a, b) for a, b in F4_B] == [4, 9, 27, 20]
    simp = [Fr(n, d) for n, d in F4_C]
    assert [str(s) for s in simp] == ['2/5', '3/4', '2/3', '1/5', '3/7', '4/5']
    for n, d in F4_C: assert gcd(n, d) > 1
    # F5
    assert [sign(a, b) for a, b in F5_A] == ['>', '<', '<', '>']
    assert [sign(a, b) for a, b in F5_B] == ['>', '<', '>', '<']
    assert [sign(a, b) for a, b in F5_C] == ['<', '>', '=', '>']
    for a, b in F5_A: assert a[1] == b[1]
    for a, b in F5_B: assert a[0] == b[0]
    # F6
    for row in F6_A: assert len({Fr(*f) for f in row}) == 4
    assert [fs(*f) for f in sorted(F6_A[2], key=lambda t: Fr(*t))] == ['3/8', '1/2', '5/8', '3/4']
    assert [fs(*f) for f in sorted(F6_B, key=lambda t: -Fr(*t))] == ['5/6', '2/3', '7/12', '1/2']
    assert [n for n, _, f in sorted(F6_RUN, key=lambda r: -Fr(*r[2]))] == ['Dodi', 'Bayu', 'Rani', 'Cici']
    for _, _, f in F6_RUN: assert (Fr(*f) * 10).denominator == 1
    # F7
    for t in F7_A + F7_B + [t for _, t, _ in F7_C]:
        assert t[0][1] == t[2][1] and 0 < calc(t) <= 1, t
    assert [fstr(calc(t)) for t in F7_A] == ['5/7', '1/2']
    assert [fstr(calc(t)) for t in F7_B] == ['3/5', '7/9', '3/4', '1', '7/11', '3/10', '1/2', '3/5']
    assert [fstr(calc(t)) for _, t, _ in F7_C] == ['5/8', '1/3']
    # F8
    for t in [F8_EX] + F8_A + F8_B:
        assert t[0][1] != t[2][1] and 0 < calc(t) < 1, t
    assert [fstr(calc(t)) for t in F8_A] == ['1/2', '3/8', '7/10', '1/3']
    assert [fstr(calc(t)) for t in F8_B] == ['7/10', '11/12', '1/12', '9/20', '11/15', '7/8']
    for t in F8_A: assert f8_step(t)[0] == max(t[0][1], t[2][1])
    # F9
    assert [fstr(w + Fr(k, d)) for w, d, k, _ in F9_A] == ['2 3/4', '1 1/3', '3 1/2']
    assert [fstr(Fr(n, d)) for n, d in F9_B1] == ['2 1/4', '2 3/5', '2 5/6', '3 1/3']
    assert [str(mx(t)) for t in F9_B2] == ['5/3', '11/5', '15/4', '9/2']
    assert [fstr(calc_m(t)) for t in F9_C] == ['3 3/4', '2 3/5', '4 1/3', '2 2/3']
    for t in F9_C: assert t[0][2] == t[2][2]
    # F10
    assert [fstr(a) for _, a, _, _, _ in F10] == ['10', '2/3', '2/5', '12', '1 1/4', '1/2', '1 1/2', '1 5/8']
    # tidak sama dengan soal TKA SD paket 1 dan 2
    used = {('2', '3', '6', '9'), ('1/2+1/3',), ('3/4-1/6',)}
    for a, b in F4_A + F4_B: assert not (a == (2, 3) and b == ('', 9))
    for t in F8_A + F8_B: assert t not in [((1, 2), '+', (1, 3)), ((3, 4), '-', (1, 6))]
    for a, b in F5_C: assert (a, b) != ((3, 5), (4, 7))
    print('cek ok')

# ================================================================ F1 bagian dari keseluruhan
def shape(c, kind, n, k, cx, cy, s, fill=None):
    """bangun di tengah (cx, cy), ukuran s"""
    if kind == 'lingkaran':
        circle_frac(c, cx, cy, s * 0.45, n, k, fill)
    elif kind == 'batang':
        bar_frac(c, cx - s * 0.62, cy - s * 0.17, s * 1.24, s * 0.34, n, k, fill)
    elif kind == 'kotak':
        r, q = n
        w = s * 0.24 * q; h = s * 0.24 * r
        if w > s * 1.3: sc = s * 1.3 / w; w *= sc; h *= sc
        grid_frac(c, cx - w / 2, cy - h / 2, w, h, r, q, k, fill)

def p_f1(c, sh, y, ybot):
    y = instr(c, y, 'Bagian yang berwarna ditulis sebagai pecahan. Pembilang (atas) = banyak bagian berwarna. Penyebut (bawah) = banyak semua bagian.')
    section_label(c, M, y - 12, 'Bagian A', 'tulis pecahannya')
    y -= 22
    cw = (W - 2 * M - 5 * 8) / 6; ch = 124
    for i, it in enumerate(F1_A):
        kind, n, k = it
        x = M + i * (cw + 8)
        card(c, x, y - ch, cw, ch)
        shape(c, kind, n, k, x + cw / 2, y - 47, 54)
        if i == 0:
            ex_tag(c, x + cw / 2 - 22, y - 11)
            fw = frac_w('*1', '*4'); draw_frac(c, x + cw / 2 - fw / 2, y - ch + 28, '*1', '*4')
        else:
            number_bubble(c, x + 13, y - 13, str(i), r=9, size=11)
            fw = frac_w('', ''); draw_frac(c, x + cw / 2 - fw / 2, y - ch + 28, '', '')
    y -= ch + 14
    section_label(c, M, y - 12, 'Bagian B', 'warnai sesuai pecahannya')
    y -= 22
    cw = (W - 2 * M - 3 * 10) / 4; ch = 122
    for i, (kind, n, fr) in enumerate(F1_B):
        x = M + i * (cw + 10)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 14, y - 14, str(6 + i), r=10, size=12)
        shape(c, kind, n, 0, x + cw / 2, y - 48, 70)
        fw = frac_w(fr.numerator, fr.denominator, 16)
        draw_frac(c, x + cw / 2 - fw / 2, y - ch + 20, fr.numerator, fr.denominator, 16)
    y -= ch + 14
    section_label(c, M, y - 12, 'Bagian C', 'apakah bagian-bagiannya sama besar? Lingkari SAMA atau TIDAK.')
    y -= 22
    cw = (W - 2 * M - 5 * 8) / 6; ch = min(132, y - ybot)
    for i, (kind, p) in enumerate(F1_C):
        x = M + i * (cw + 8)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 13, y - 13, str(10 + i), r=9, size=10)
        cx, cy, s = x + cw / 2, y - 52, 58
        c.setStrokeColor(INK); c.setLineWidth(1.2); c.setFillColor(Color(0.80, 0.90, 1.0))
        if kind == 'persegi2':
            c.rect(cx - s / 2, cy - s / 2, s, s, stroke=1, fill=1); c.line(cx, cy - s / 2, cx, cy + s / 2)
        elif kind == 'lingkaran':
            c.setFillColor(Color(0.80, 0.90, 1.0)); a = 90.0
            for ext in p:
                c.wedge(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, a - ext, ext, stroke=1, fill=1); a -= ext
            if len(p) == 2:   # garis lurus yang tidak lewat tengah: gambar ulang sebagai tali busur
                c.setFillColor(Color(0.80, 0.90, 1.0)); c.circle(cx, cy, s / 2, stroke=1, fill=1)
                c.line(cx + s * 0.18, cy + s * 0.464, cx + s * 0.18, cy - s * 0.464)
        elif kind == 'batang':
            bar_frac(c, cx - s * 0.6, cy - s * 0.2, s * 1.2, s * 0.4, len(p), 0, widths=p)
            c.setFillColor(Color(0.80, 0.90, 1.0))
            xx = cx - s * 0.6
            for fw in p:
                c.rect(xx, cy - s * 0.2, s * 1.2 * fw, s * 0.4, stroke=1, fill=1); xx += s * 1.2 * fw
        elif kind == 'diagonal':
            c.rect(cx - s / 2, cy - s / 2, s, s, stroke=1, fill=1)
            c.line(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2); c.line(cx - s / 2, cy + s / 2, cx + s / 2, cy - s / 2)
        pill(c, cx, y - ch + 38, 'SAMA', 10)
        pill(c, cx, y - ch + 15, 'TIDAK', 10)

# ================================================================ F2 pecahan dari kumpulan benda
def p_f2(c, sh, y, ybot):
    y = instr(c, y, 'Pecahan juga bisa untuk sekumpulan benda. Penyebut = banyak semua benda. Pembilang = banyak benda yang ditanya.')
    section_label(c, M, y - 12, 'Bagian A', 'berapa bagian?')
    y -= 22
    cw = (W - 2 * M - 3 * 10) / 4; ch = 132
    for i, (name, cols, label, want) in enumerate(F2_A):
        x = M + i * (cw + 10)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 14, y - 14, str(i + 1), r=10, size=12)
        n = len(cols)
        pts, s = group_layout(n, cw - 24, 58, maxcols=4)
        s = min(s, 28)
        for j, (px, py) in enumerate(pts):
            pic(c, name, x + 12 + px, y - 82 + py, s, cols[j])
        text(c, x + cw / 2, y - ch + 46, label + ':', 11, 'CB', INK, 'c')
        fw = frac_w('', ''); draw_frac(c, x + cw / 2 - fw / 2, y - ch + 22, '', '')
    y -= ch + 14
    section_label(c, M, y - 12, 'Bagian B', 'lingkari menjadi kelompok sama banyak, lalu hitung')
    y -= 20
    rh = 58
    for i, (fr, n, name) in enumerate(F2_B):
        yt = y - i * (rh + 6)
        card(c, M, yt - rh, W - 2 * M, rh)
        number_bubble(c, M + 16, yt - rh / 2, str(5 + i), r=11, size=12)
        xx = feq(c, M + 36, yt - rh / 2, [F_(fr), 'dari', str(n), '='], size=15)
        abox(c, xx + 6, yt - rh / 2 - 13, 40, 26)
        gx = xx + 64
        gw = W - M - 12 - gx
        step = gw / n
        for j in range(n):
            pic(c, name, gx + step * (j + 0.5), yt - rh / 2, min(step * 0.82, 34))
    y -= 4 * (rh + 6) + 8
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = min(86, y - ybot)
    for i, (body, ans, unit) in enumerate(F2_C):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 16, y - 16, str(9 + i), r=10, size=12)
        para(c, body, x + 32, y - 8, cw - 42, sty(10.8, 13.6))
        xx = eq(c, x + cw - 14 - 46 - 6 - pdfmetrics.stringWidth('Jawab:', 'CB', 11.5) - pdfmetrics.stringWidth(unit, 'C', 11) - 10,
                y - ch + 17, ['Jawab:', '[]'], size=11.5, bw=46, bh=21)
        text(c, xx + 6, y - ch + 13, unit, 11, 'C', INK)

# ================================================================ F3 garis bilangan
def p_f3(c, sh, y, ybot):
    y = instr(c, y, 'Garis dari 0 sampai 1 dibagi menjadi beberapa bagian sama panjang. Setiap titik adalah sebuah pecahan.')
    section_label(c, M, y - 12, 'Bagian A', 'lengkapi pecahan di bawah garis')
    y -= 18
    rh = 66
    for i, (d, show, boxes) in enumerate(F3_A):
        yt = y - i * (rh + 6)
        card(c, M, yt - rh, W - 2 * M, rh)
        number_bubble(c, M + 16, yt - 16, str(i + 1), r=10, size=12)
        text(c, M + 32, yt - 20, f'dibagi {d}', 10, 'C', MUTED)
        nline(c, M + 80, W - M - 40, yt - 22, d, show, boxes)
    y -= 3 * (rh + 6) + 6
    section_label(c, M, y - 12, 'Bagian B', 'pecahan berapa yang ditunjuk panah?')
    y -= 18
    rh = 52
    for i, (d, a) in enumerate(F3_B):
        yt = y - i * (rh + 6)
        card(c, M, yt - rh, W - 2 * M, rh)
        number_bubble(c, M + 16, yt - 16, str(4 + i), r=10, size=12)
        nline(c, M + 46, W - M - 110, yt - 22, d, arrow=a, ends=True)
        fw = frac_w('', ''); draw_frac(c, W - M - 60, yt - rh / 2 - 2, '', '')
    y -= 3 * (rh + 6) + 6
    section_label(c, M, y - 12, 'Bagian C', 'lebih dekat ke 0 atau ke 1? Lingkari.')
    y -= 18
    cw = (W - 2 * M - 3 * 10) / 4; ch = min(66, y - ybot)
    for i, fr in enumerate(F3_C):
        x = M + i * (cw + 10)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 14, y - 14, str(7 + i), r=10, size=12)
        fw = frac_w(fr.numerator, fr.denominator, 16)
        draw_frac(c, x + 44 - fw / 2, y - ch / 2, fr.numerator, fr.denominator, 16)
        pill(c, x + cw - 52, y - ch / 2, '0', 13, 12)
        pill(c, x + cw - 22, y - ch / 2, '1', 13, 12)

# ================================================================ F4 pecahan senilai
def p_f4(c, sh, y, ybot):
    y = instr(c, y, 'Pecahan senilai ukurannya sama, tetapi angkanya berbeda. Contoh: 1/2 sama besar dengan 2/4.')
    section_label(c, M, y - 12, 'Bagian A', 'pakai tembok pecahan untuk mengisi kotak')
    y -= 20
    ww = 300
    yb = fraction_wall(c, M, y, ww, F4_WALL, rh=22)
    x0 = M + ww + 18
    # contoh garis bantu: 1/2 = 2/4
    c.saveState(); c.setStrokeColor(RED); c.setLineWidth(1.8); c.setDash(4, 3)
    for r, dd in enumerate(F4_WALL):
        if dd % 2 == 0:
            c.line(M + ww / 2, y - r * 22 + 1, M + ww / 2, y - (r + 1) * 22 - 1)
    c.restoreState()
    para(c, 'Garis merah putus-putus menunjukkan 1/2 = 2/4 = 3/6 = 4/8. Pakai penggaris untuk mencari pasangan yang lain.',
         x0, y - 2, W - M - x0, sty(10.3, 13.2, color=MUTED))
    # soal A di kanan tembok
    yy = y - 66
    for i, (a, b) in enumerate(F4_A):
        r, q = divmod(i, 2)
        xx = x0 + q * 102; cy = yy - r * 50
        text(c, xx - 2, cy + 11, f'{i + 1}', 9, 'CB', T['main'])
        feq(c, xx + 8, cy, [('f', *a), '=', ('f', *b)], size=14, bw=20, gap=5)
    y = min(yb, yy - 2 * 50 - 22) - 14
    section_label(c, M, y - 12, 'Bagian B', 'kalikan pembilang dan penyebut dengan bilangan yang sama')
    y -= 22
    rh = 74; cw = (W - 2 * M - 3 * 10) / 4
    for i, (a, b) in enumerate(F4_B):
        x = M + i * (cw + 10)
        card(c, x, y - rh, cw, rh)
        number_bubble(c, x + 13, y - 13, str(7 + i), r=9, size=11)
        tw = feq_w([('f', *a), '=', ('f', *b)], size=15)
        feq(c, x + cw / 2 - tw / 2 + 6, y - rh / 2 - 2, [('f', *a), '=', ('f', *b)], size=15)
    y -= rh + 14
    section_label(c, M, y - 12, 'Bagian C', 'sederhanakan: bagi pembilang dan penyebut dengan bilangan yang sama')
    y -= 22
    rh = min(76, (y - ybot - 8) / 2); cw = (W - 2 * M - 2 * 10) / 3
    for i, (n, d) in enumerate(F4_C):
        r, q = divmod(i, 3)
        x = M + q * (cw + 10); yt = y - r * (rh + 8)
        card(c, x, yt - rh, cw, rh)
        number_bubble(c, x + 13, yt - 13, str(11 + i), r=9, size=10)
        toks = [('f', n, d), '=', ('f', '', '')]
        tw = feq_w(toks, size=15)
        feq(c, x + cw / 2 - tw / 2, yt - rh / 2 - 2, toks, size=15)

# ================================================================ F5 membandingkan
def p_f5(c, sh, y, ybot):
    y = instr(c, y, 'Tulis tanda &lt;, &gt;, atau = di dalam lingkaran. Ingat: mulut buaya selalu menghadap ke bilangan yang lebih besar.')
    section_label(c, M, y - 12, 'Bagian A', 'penyebutnya sama: bandingkan pembilangnya')
    y -= 20
    ch = 74
    card(c, M, y - ch, W - 2 * M, ch, fill=T['tint'], stroke=T['mid'])
    ex_tag(c, M + 12, y - 14)
    bar_frac(c, M + 14, y - 44, 150, 22, 7, 3)
    bar_frac(c, M + 14, y - 68, 150, 22, 7, 5)
    feq(c, M + 180, y - 46, [('f', 3, 7), '<', ('f', 5, 7)], size=16)
    para(c, 'Potongannya sama besar. 3 potong lebih sedikit daripada 5 potong, jadi 3/7 &lt; 5/7.', M + 300, y - 22, W - 2 * M - 300, sty(10.5, 13.5))
    y -= ch + 8
    def row(items, start, yt, rh=58):
        cw = (W - 2 * M - 3 * 10) / 4
        for i, (a, b) in enumerate(items):
            x = M + i * (cw + 10)
            card(c, x, yt - rh, cw, rh)
            number_bubble(c, x + 13, yt - 13, str(start + i), r=9, size=11)
            toks = [('f', *a), 'O', ('f', *b)]
            tw = feq_w(toks, 16)
            feq(c, x + cw / 2 - tw / 2 + 5, yt - rh / 2 - 2, toks, 16)
        return yt - rh
    y = row(F5_A, 1, y) - 14
    section_label(c, M, y - 12, 'Bagian B', 'pembilangnya sama: penyebut lebih besar artinya potongannya lebih kecil')
    y -= 18
    ch = 72
    card(c, M, y - ch, W - 2 * M, ch, fill=T['tint'], stroke=T['mid'])
    ex_tag(c, M + 12, y - 14)
    circle_frac(c, M + 46, y - 44, 22, 3, 1)
    circle_frac(c, M + 106, y - 44, 22, 5, 1)
    feq(c, M + 150, y - 40, [('f', 1, 3), '>', ('f', 1, 5)], size=16)
    para(c, 'Kue yang dibagi 3 potongannya lebih besar daripada kue yang dibagi 5. Jadi 1/3 &gt; 1/5.', M + 270, y - 20, W - 2 * M - 270, sty(10.5, 13.5))
    y -= ch + 8
    y = row(F5_B, 5, y) - 14
    section_label(c, M, y - 12, 'Bagian C', 'penyebutnya berbeda: samakan dulu penyebutnya')
    y -= 22
    rh = min(84, (y - ybot - 8) / 2); cw = (W - 2 * M - 10) / 2
    for i, (a, b) in enumerate(F5_C):
        r, q = divmod(i, 2)
        x = M + q * (cw + 10); yt = y - r * (rh + 8)
        card(c, x, yt - rh, cw, rh)
        number_bubble(c, x + 13, yt - 13, str(9 + i), r=9, size=11)
        toks = [('f', *a), 'O', ('f', *b), '\u2192', ('f', '', ''), 'O', ('f', '', '')]
        tw = feq_w(toks, 15)
        feq(c, x + cw / 2 - tw / 2 + 6, yt - rh / 2 - 2, toks, 15)

# ================================================================ F6 mengurutkan
def frac_card(c, cx, cy, n, d, size=16):
    w = frac_w(n, d, size) + 14
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1.2)
    c.roundRect(cx - w / 2, cy - 26, w, 52, 8, stroke=1, fill=1)
    draw_frac(c, cx - w / 2 + 7, cy, n, d, size)

def order_row(c, x, yt, w, rh, num, items, label):
    card(c, x, yt - rh, w, rh)
    number_bubble(c, x + 16, yt - 16, str(num), r=10, size=12)
    for j, f in enumerate(items):
        frac_card(c, x + 70 + j * 52, yt - rh / 2, *f)
    text(c, x + 286, yt - 13, label, 9, 'C', MUTED)
    for j in range(4):
        bx = x + 286 + j * 52
        fw = frac_w('', '', 13, 18)
        draw_frac(c, bx, yt - rh / 2 - 9, '', '', 13, 18, bh=16)
        if j < 3: text(c, bx + fw + 6, yt - rh / 2 - 13, ',', 14, 'CB')

def p_f6(c, sh, y, ybot):
    y = instr(c, y, 'Urutkan pecahan-pecahan ini. Kalau penyebutnya berbeda, samakan dulu penyebutnya atau bandingkan dengan 1/2.')
    section_label(c, M, y - 12, 'Bagian A', 'urutkan dari yang terkecil')
    y -= 20
    rh = 62
    for i, row in enumerate(F6_A):
        order_row(c, M, y - i * (rh + 6), W - 2 * M, rh, i + 1, row, 'terkecil  \u2192  terbesar')
    y -= 3 * (rh + 6) + 8
    section_label(c, M, y - 12, 'Bagian B', 'urutkan dari yang terbesar')
    y -= 20
    order_row(c, M, y, W - 2 * M, rh, 4, F6_B, 'terbesar  \u2192  terkecil')
    y -= rh + 12
    section_label(c, M, y - 12, 'Bagian C', 'lomba lari di lintasan sekolah')
    y -= 20
    ch = y - ybot
    card(c, M, y - ch, W - 2 * M, ch)
    names = ',  '.join(f'{nm} {fs(*f)} lintasan' for nm, _, f in F6_RUN)
    para(c, f'Empat anak sedang lomba lari. Saat peluit berbunyi, jarak yang sudah ditempuh: <b>{names}</b>.',
         M + 14, y - 10, W - 2 * M - 28, sty(11, 14))
    text(c, M + 14, y - 48, '5. Tulis huruf depan nama mereka (R, B, C, D) di atas garis, di tempat yang tepat.', 11, 'CB')
    x0, x1 = M + 50, W - M - 50
    ly = y - 88
    nline(c, x0, x1, ly, 10, ends=False)
    text(c, x0, ly - 26, 'Start', 12, 'CB', DGREEN, 'c'); text(c, x1, ly - 26, 'Finis', 12, 'CB', RED, 'c')
    text(c, x0, ly - 38, '0', 10, 'C', MUTED, 'c'); text(c, x1, ly - 38, '1', 10, 'C', MUTED, 'c')
    step = (x1 - x0) / 10
    for i in range(1, 10):
        text(c, x0 + i * step, ly - 22, f'{i}/10', 9, 'C', MUTED, 'c')
    qy = ly - 56
    for j, q in enumerate(['6. Siapa yang paling depan?', '7. Siapa yang paling belakang?', '8. Urutkan dari yang paling depan:']):
        text(c, M + 14, qy - j * 20, q, 11.5, 'C')
        lw = pdfmetrics.stringWidth(q, 'C', 11.5)
        dotline(c, M + 22 + lw, W - M - 14, qy - j * 20 - 2)

# ================================================================ F7 penyebut sama
def p_f7(c, sh, y, ybot):
    y = instr(c, y, 'Kalau penyebutnya sama, cukup jumlahkan atau kurangkan pembilangnya. Penyebutnya tetap. Sederhanakan jawabannya jika bisa.')
    section_label(c, M, y - 12, 'Bagian A', 'warnai, lalu hitung')
    y -= 20
    ch = 112; cw = (W - 2 * M - 10) / 2
    for i, t in enumerate(F7_A):
        (a, b), op, (p, q) = t
        x = M + i * (cw + 10)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 14, y - 14, str(i + 1), r=10, size=12)
        bw = cw - 54
        bar_frac(c, x + 34, y - 30, bw, 18, b, a)
        msg = (f'Bagian oranye = {a}/{b}. Warnai {p} potong lagi dengan warna lain.' if op == '+'
               else f'Bagian oranye = {a}/{b}. Coret {p} potong yang berwarna.')
        para(c, msg, x + 34, y - 36, bw, sty(9.8, 12, color=MUTED))
        toks = [('f', a, b), opch(op), ('f', p, q), '=', ('f', '', '')]
        feq(c, x + 34, y - ch + 28, toks, 14, bw=20)
    y -= ch + 14
    section_label(c, M, y - 12, 'Bagian B', 'hitung')
    y -= 20
    rh = 54; cw = (W - 2 * M - 10) / 2
    for i, t in enumerate(F7_B):
        r, q = divmod(i, 2)
        x = M + q * (cw + 10); yt = y - r * (rh + 6)
        (a, b), op, (p, d2) = t
        card(c, x, yt - rh, cw, rh)
        number_bubble(c, x + 14, yt - rh / 2, str(3 + i), r=10, size=11)
        feq(c, x + 36, yt - rh / 2, [('f', a, b), opch(op), ('f', p, d2), '=', ('f', '', ''), '=', ('f', '', '')], 15, bw=20)
    y -= 4 * (rh + 6) + 8
    section_label(c, M, y - 12, 'Bagian C', 'soal cerita')
    y -= 20
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = y - ybot
    for i, (body, t, unit) in enumerate(F7_C):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 16, y - 16, str(11 + i), r=10, size=12)
        para(c, body, x + 32, y - 8, cw - 42, sty(10.8, 13.6))
        xx = feq(c, x + cw - 130, y - ch + 26, ['Jawab:', ('f', '', '')], 13, bw=20)
        text(c, xx + 6, y - ch + 22, unit, 11, 'C')

# ================================================================ F8 penyebut berbeda
def p_f8(c, sh, y, ybot):
    y = instr(c, y, 'Kalau penyebutnya berbeda, ubah dulu menjadi pecahan senilai dengan penyebut yang sama (pakai KPK penyebut). Setelah itu baru dijumlah atau dikurang.')
    ch = 96
    card(c, M, y - ch, W - 2 * M, ch, fill=T['tint'], stroke=T['mid'])
    ex_tag(c, M + 12, y - 14)
    (a, b), op, (p, q) = F8_EX
    L, na, np_ = f8_step(F8_EX)
    feq(c, M + 16, y - 52, [('f', a, b), '+', ('f', p, q), '=', ('f', f'*{na}', f'*{L}'), '+', ('f', p, q), '=', ('f', f'*{na + np_}', f'*{L}')], 15, bw=20)
    bx = M + 320
    bar_frac(c, bx, y - 38, 160, 18, 2, 1)
    bar_frac(c, bx, y - 64, 160, 18, 4, 3, fill_of={2: FILL2})
    text(c, bx + 168, y - 33, '1/2', 10.5, 'CB'); text(c, bx + 168, y - 59, '3/4', 10.5, 'CB')
    para(c, '1/2 sama dengan 2/4. Jadi 2/4 + 1/4 = 3/4.', bx, y - 72, 200, sty(9.8, 12, color=MUTED))
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian A', 'ikuti langkahnya')
    y -= 20
    rh = 64
    for i, t in enumerate(F8_A):
        r, q = divmod(i, 2)
        cw = (W - 2 * M - 10) / 2
        x = M + q * (cw + 10); yt = y - r * (rh + 6)
        (a, b), op, (p, d2) = t
        card(c, x, yt - rh, cw, rh)
        number_bubble(c, x + 13, yt - rh / 2, str(1 + i), r=9, size=11)
        feq(c, x + 28, yt - rh / 2, [('f', a, b), opch(op), ('f', p, d2), '=', ('f', '', ''), opch(op), ('f', '', ''), '=', ('f', '', '')], 13, bw=18, gap=4)
    y -= 2 * (rh + 6) + 8
    section_label(c, M, y - 12, 'Bagian B', 'hitung dan sederhanakan jika bisa')
    y -= 20
    rh = min(70, (y - ybot - 12) / 3); cw = (W - 2 * M - 10) / 2
    for i, t in enumerate(F8_B):
        r, q = divmod(i, 2)
        x = M + q * (cw + 10); yt = y - r * (rh + 6)
        (a, b), op, (p, d2) = t
        card(c, x, yt - rh, cw, rh)
        number_bubble(c, x + 14, yt - 14, str(5 + i), r=10, size=11)
        feq(c, x + 34, yt - rh / 2 - 2, [('f', a, b), opch(op), ('f', p, d2), '=', ('f', '', '')], 15, bw=20)
        text(c, x + 200, yt - 16, 'cara:', 9.5, 'C', MUTED)
        dotline(c, x + 200, x + cw - 12, yt - rh / 2 - 4); dotline(c, x + 200, x + cw - 12, yt - rh + 14)

# ================================================================ F9 pecahan campuran
def p_f9(c, sh, y, ybot):
    y = instr(c, y, 'Pecahan campuran terdiri dari bilangan utuh dan pecahan, misalnya 2 1/3. Bentuk pecahan biasanya adalah 7/3 (pembilang lebih besar dari penyebut).')
    section_label(c, M, y - 12, 'Bagian A', 'tulis sebagai pecahan campuran dan pecahan biasa')
    y -= 20
    rh = 70
    for i, (w, d, k, kind) in enumerate(F9_A):
        yt = y - i * (rh + 6)
        card(c, M, yt - rh, W - 2 * M, rh)
        number_bubble(c, M + 16, yt - rh / 2, str(1 + i), r=10, size=12)
        x = M + 40
        for j in range(w + 1):
            kk = d if j < w else k
            if kind == 'lingkaran':
                circle_frac(c, x + 24, yt - rh / 2, 24, d, kk); x += 58
            else:
                bar_frac(c, x, yt - rh / 2 - 12, 66, 24, d, kk); x += 76
        feq(c, W - M - 186, yt - rh / 2, [('m', '', '', ''), '=', ('f', '', '')], 14, bw=20)
    y -= 3 * (rh + 6) + 8
    section_label(c, M, y - 12, 'Bagian B', 'ubah bentuknya')
    y -= 20
    rh = 66; cw = (W - 2 * M - 3 * 10) / 4
    for i, (n, d) in enumerate(F9_B1):
        x = M + i * (cw + 10)
        card(c, x, y - rh, cw, rh)
        number_bubble(c, x + 13, y - 13, str(4 + i), r=9, size=11)
        toks = [('f', n, d), '=', ('m', '', '', '')]
        tw = feq_w(toks, 14, bw=18)
        feq(c, x + cw / 2 - tw / 2 + 6, y - rh / 2 - 2, toks, 14, bw=18)
    y -= rh + 6
    for i, (w, n, d) in enumerate(F9_B2):
        x = M + i * (cw + 10)
        card(c, x, y - rh, cw, rh)
        number_bubble(c, x + 13, y - 13, str(8 + i), r=9, size=11)
        toks = [('m', w, n, d), '=', ('f', '', '')]
        tw = feq_w(toks, 14, bw=20)
        feq(c, x + cw / 2 - tw / 2 + 6, y - rh / 2 - 2, toks, 14, bw=20)
    y -= rh + 14
    section_label(c, M, y - 12, 'Bagian C', 'jumlahkan atau kurangkan: bilangan utuh dengan utuh, pecahan dengan pecahan')
    y -= 20
    rh = min(70, (y - ybot - 6) / 2); cw = (W - 2 * M - 10) / 2
    for i, t in enumerate(F9_C):
        r, q = divmod(i, 2)
        x = M + q * (cw + 10); yt = y - r * (rh + 6)
        a, op, b = t
        card(c, x, yt - rh, cw, rh)
        number_bubble(c, x + 13, yt - 13, str(12 + i), r=9, size=11)
        toks = [('m', *a), opch(op), ('m', *b), '=', ('m', '', '', '')]
        tw = feq_w(toks, 13, bw=18)
        feq(c, x + cw / 2 - tw / 2 + 6, yt - rh / 2 - 2, toks, 13, bw=18)

# ================================================================ F10 soal cerita
def p_f10(c, sh, y, ybot):
    y = instr(c, y, 'Baca soalnya baik-baik. Tulis kalimat matematikanya di garis, lalu jawabannya di kotak. Sederhanakan jawaban jika bisa.')
    gap = 12; cw = (W - 2 * M - gap) / 2
    ch = min(128, (y - ybot - 3 * 10) / 4)
    for i, (body, ans, way, unit, ic) in enumerate(F10):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw - 46, sty(10.8, 13.6))
        text(c, x + 14, yt - ch + 50, 'Kalimat matematika:', 10, 'C', MUTED)
        dotline(c, x + 108, x + cw - 14, yt - ch + 49)
        uw = pdfmetrics.stringWidth(unit, 'C', 11)
        jx = x + cw - 14 - uw - 6 - 62 - 6 - pdfmetrics.stringWidth('Jawab:', 'CB', 11.5)
        text(c, jx, yt - ch + 19, 'Jawab:', 11.5, 'CB')
        abox(c, jx + pdfmetrics.stringWidth('Jawab:', 'CB', 11.5) + 6, yt - ch + 8, 62, 34)
        text(c, x + cw - 14 - uw, yt - ch + 19, unit, 11, 'C')
        if ic: pic(c, ic, x + 26, yt - ch + 24, 22)

# ================================================================ data lembar
SHEETS = [
 dict(code='F1', kind='MENGENAL', level='Kelas 3', title='Bagian yang Berwarna', sub='Mengenal pecahan sebagai bagian dari keseluruhan', fn=p_f1,
      tips='Pecahan hanya berlaku kalau bagian-bagiannya <b>sama besar</b>. Bagian C melatih hal ini. '
           'Di rumah, ajak anak melipat kertas menjadi 2, 4, atau 8 bagian sama besar, lalu mewarnai beberapa bagian dan menyebut pecahannya.',
      amati='Anak bisa menjelaskan arti pembilang dan penyebut dengan kata-katanya sendiri.'),
 dict(code='F2', kind='MENGENAL', level='Kelas 3', title='Pecahan dari Kumpulan Benda', sub='Bagian dari sekumpulan benda dan pecahan dari suatu bilangan', fn=p_f2,
      tips='Untuk Bagian B, sediakan benda nyata seperti kancing, kelereng, atau kacang. '
           'Contoh 1/3 dari 12: bagi 12 benda menjadi 3 kelompok sama banyak, lalu ambil 1 kelompok. Anak boleh melingkari gambarnya dengan pensil.',
      amati='Anak membagi benda menjadi kelompok sama banyak sebelum menghitung bagiannya.'),
 dict(code='F3', kind='MENGENAL', level='Kelas 3-4', title='Pecahan di Garis Bilangan', sub='Menempatkan pecahan di antara 0 dan 1', fn=p_f3,
      tips='Garis bilangan membantu anak melihat bahwa pecahan juga bilangan, tempatnya di antara 0 dan 1. '
           'Untuk Bagian C, ajak anak mencari dulu letak 1/2 (tepat di tengah), lalu menilai apakah pecahannya sebelum atau sesudah tengah.',
      amati='Anak menghitung banyak bagian dari 0 untuk menentukan pembilangnya.'),
 dict(code='F4', kind='MEMBANDINGKAN', level='Kelas 4', title='Pecahan Senilai', sub='Tembok pecahan, memperbesar, dan menyederhanakan', fn=p_f4,
      tips='Gunting tembok pecahan per baris dan tumpuk potongannya agar anak melihat sendiri bahwa 1/2 sama panjang dengan 2/4. '
           'Aturannya: pembilang dan penyebut dikali atau dibagi dengan bilangan yang <b>sama</b>, bukan ditambah.',
      amati='Anak tidak menulis 2/5 = 3/6 (menambah 1), tetapi mengalikan atau membagi.'),
 dict(code='F5', kind='MEMBANDINGKAN', level='Kelas 4', title='Membandingkan Pecahan', sub='Lebih besar, lebih kecil, atau sama dengan', fn=p_f5,
      tips='Kesalahan yang sering muncul: anak mengira 1/6 lebih besar dari 1/4 karena 6 lebih besar dari 4. '
           'Tunjukkan dengan roti atau kue: makin banyak potongan, makin kecil setiap potongnya. Di Bagian C, tulis pecahan senilainya di kotak, baru bandingkan.',
      amati='Anak bisa menjelaskan kenapa 1/4 lebih besar dari 1/6.'),
 dict(code='F6', kind='MEMBANDINGKAN', level='Kelas 4', title='Mengurutkan Pecahan', sub='Dari yang terkecil, dari yang terbesar, dan lomba lari', fn=p_f6,
      tips='Untuk soal 3, 4, dan lomba lari, ubah semua pecahan ke penyebut yang sama (8, 12, atau 10). '
           'Lomba lari bisa diperagakan di halaman: buat garis 10 langkah dan minta anak berdiri di 3/5, 7/10, dan seterusnya.',
      amati='Anak memilih cara yang cocok: melihat pembilang, melihat penyebut, atau menyamakan penyebut.'),
 dict(code='F7', kind='BERHITUNG', level='Kelas 4', title='Menjumlah dan Mengurang', sub='Pecahan dengan penyebut yang sama', fn=p_f7,
      tips='Kesalahan yang paling sering: penyebut ikut dijumlah, misalnya 1/5 + 2/5 ditulis 3/10. '
           'Tanyakan, "Kalau 1 potong ditambah 2 potong, potongnya jadi berapa? Ukuran potongnya berubah tidak?" Kotak kedua di Bagian B untuk bentuk paling sederhana, boleh dikosongkan kalau sudah paling sederhana.',
      amati='Anak menjumlah pembilang saja dan menulis penyebut yang sama.'),
 dict(code='F8', kind='BERHITUNG', level='Kelas 5', title='Penyebut Berbeda', sub='Menjumlah dan mengurang pecahan dengan penyebut tidak sama', fn=p_f8,
      tips='Langkahnya selalu sama: cari KPK kedua penyebut, ubah kedua pecahan menjadi pecahan senilai, lalu hitung pembilangnya. '
           'Di Bagian A, penyebut salah satu pecahan sudah menjadi KPK-nya, jadi hanya satu pecahan yang perlu diubah.',
      amati='Anak menyamakan penyebut sebelum menghitung, tanpa diingatkan.'),
 dict(code='F9', kind='BERHITUNG', level='Kelas 4-5', title='Pecahan Campuran', sub='Mengubah bentuk serta menjumlah dan mengurang', fn=p_f9,
      tips='Cara mengubah 2 3/4 menjadi pecahan biasa: 2 utuh = 8/4, ditambah 3/4 menjadi 11/4. Cara sebaliknya: 11 : 4 = 2 sisa 3, jadi 2 3/4. '
           'Soal 14 hasil pecahannya 4/3, jadi perlu diubah: 3 4/3 = 4 1/3.',
      amati='Anak bisa mengubah bentuk bolak-balik dan memeriksa hasilnya dengan gambar.'),
 dict(code='F10', kind='TANTANGAN', level='Kelas 4-5', title='Soal Cerita Pecahan', sub='Memakai pecahan dalam kegiatan sehari-hari', fn=p_f10,
      tips='Sebelum menghitung, minta anak menjawab: "Apa yang diketahui? Apa yang ditanya? Dijumlah, dikurang, atau dicari bagiannya?" '
           'Soal 1 dan 4 mencari pecahan dari suatu bilangan seperti di lembar F2. Soal 8 menantang: 13 potong dari loyang isi 8.',
      amati='Anak bisa menjelaskan kenapa ia menjumlah, mengurang, atau mencari bagian dari bilangan.'),
]

def key_text(code):
    if code == 'F1':
        a = ', '.join(f'{i}) {fs(it[2], f1_parts(it))}' for i, it in enumerate(F1_A) if i > 0)
        b = ', '.join(f'{6 + i}) warnai {int(fr * (n[0] * n[1] if k == "kotak" else n))} bagian' for i, (k, n, fr) in enumerate(F1_B))
        cc = ', '.join(f'{10 + i}) ' + ('SAMA' if len(set(p)) == 1 else 'TIDAK') for i, (_, p) in enumerate(F1_C))
        return f'Bagian A: {a}. Bagian B (bagian mana saja boleh): {b}. Bagian C: {cc}.'
    if code == 'F2':
        a = ', '.join(f'{i + 1}) {f2_count(cs, w)}/{len(cs)}' for i, (_, cs, _, w) in enumerate(F2_A))
        b = ', '.join(f'{5 + i}) {fs(fr.numerator, fr.denominator)} dari {n} = {fr * n} ({n} dibagi {fr.denominator} kelompok isi {n // fr.denominator}'
                      + (f', ambil {fr.numerator} kelompok' if fr.numerator > 1 else '') + ')' for i, (fr, n, _) in enumerate(F2_B))
        cc = ', '.join(f'{9 + i}) {a} {u}' for i, (_, a, u) in enumerate(F2_C))
        return f'Bagian A: {a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'F3':
        a = '; '.join(f'{i + 1}) ' + ', '.join(f'{k}/{d}' for k in sorted(bx)) for i, (d, _, bx) in enumerate(F3_A))
        b = ', '.join(f'{4 + i}) {k}/{d}' for i, (d, k) in enumerate(F3_B))
        cc = ', '.join(f'{7 + i}) {fs(f.numerator, f.denominator)} lebih dekat ke {f3_near(f)}' for i, f in enumerate(F3_C))
        return f'Bagian A (kotak kosong dari kiri): {a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'F4':
        def full(a, b):
            v = f4_fill(a, b); n, d = b
            return f'{fs(*a)} = {fs(v if n == "" else n, d if d != "" else v)}'
        a = ', '.join(f'{i + 1}) {full(a, b)}' for i, (a, b) in enumerate(F4_A))
        b = ', '.join(f'{7 + i}) {full(a, b)}' for i, (a, b) in enumerate(F4_B))
        cc = ', '.join(f'{11 + i}) {n}/{d} = {Fr(n, d)} (bagi {gcd(n, d)})' for i, (n, d) in enumerate(F4_C))
        return f'Bagian A: {a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'F5':
        def s(a, b): return f'{fs(*a)} {sign(a, b)} {fs(*b)}'.replace('<', '&lt;').replace('>', '&gt;')
        a = ', '.join(f'{1 + i}) {s(a, b)}' for i, (a, b) in enumerate(F5_A))
        b = ', '.join(f'{5 + i}) {s(a, b)}' for i, (a, b) in enumerate(F5_B))
        parts = []
        for i, (x, y_) in enumerate(F5_C):
            L = lcm(x[1], y_[1])
            sx = (x[0] * L // x[1], L); sy = (y_[0] * L // y_[1], L)
            parts.append(f'{9 + i}) {s(x, y_)}, karena {s(sx, sy)}')
        return f'Bagian A: {a}. Bagian B: {b}. Bagian C: ' + '; '.join(parts) + '.'
    if code == 'F6':
        a = '; '.join(f'{i + 1}) ' + ', '.join(fs(*f) for f in sorted(row, key=lambda t: Fr(*t))) for i, row in enumerate(F6_A))
        b = ', '.join(fs(*f) for f in sorted(F6_B, key=lambda t: -Fr(*t)))
        order = sorted(F6_RUN, key=lambda r: -Fr(*r[2]))
        tenth = ', '.join(f'{nm} {fs(*f)} = {int(Fr(*f) * 10)}/10' for nm, _, f in F6_RUN)
        return (f'Bagian A: {a}. Bagian B: 4) {b} (penyebut 12: 10/12, 8/12, 7/12, 6/12). '
                f'Bagian C: 5) {tenth}; C di 5/10, R di 6/10, B di 7/10, D di 8/10. 6) {order[0][0]}. 7) {order[-1][0]}. '
                f'8) ' + ', '.join(o[0] for o in order) + '.')
    if code == 'F7':
        def one(t):
            (a, b), op, (p, q) = t
            raw = fs(a + p if op == '+' else a - p, b)
            r = calc(t)
            return raw + ('' if fstr(r) == raw else f' = {fstr(r)}')
        a = ', '.join(f'{1 + i}) {one(t)}' for i, t in enumerate(F7_A))
        b = ', '.join(f'{3 + i}) {one(t)}' for i, t in enumerate(F7_B))
        cc = ', '.join(f'{11 + i}) {one(t)} {u}' for i, (_, t, u) in enumerate(F7_C))
        return f'Bagian A: {a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'F8':
        def one(t):
            (a, b), op, (p, q) = t
            L, na, np_ = f8_step(t)
            raw = fs(na + np_ if op == '+' else na - np_, L)
            o = '+' if op == '+' else MINUS
            r = fstr(calc(t))
            return f'{na}/{L} {o} {np_}/{L} = {raw}' + ('' if r == raw else f' = {r}')
        a = ', '.join(f'{1 + i}) {one(t)}' for i, t in enumerate(F8_A))
        b = ', '.join(f'{5 + i}) {one(t)}' for i, t in enumerate(F8_B))
        return f'Bagian A: {a}. Bagian B: {b}.'
    if code == 'F9':
        a = ', '.join(f'{1 + i}) {fstr(w + Fr(k, d))} = {w * d + k}/{d}' for i, (w, d, k, _) in enumerate(F9_A))
        b = ', '.join(f'{4 + i}) {n}/{d} = {fstr(Fr(n, d))}' for i, (n, d) in enumerate(F9_B1))
        b2 = ', '.join(f'{8 + i}) {w} {n}/{d} = {mx((w, n, d))}' for i, (w, n, d) in enumerate(F9_B2))
        notes = {2: ' (3 4/3 = 4 1/3)', 3: ' (2 4/6 = 2 2/3)'}
        cc = ', '.join(f'{12 + i}) {fstr(calc_m(t))}' + notes.get(i, '') for i, t in enumerate(F9_C))
        return f'Bagian A: {a}. Bagian B: {b}; {b2}. Bagian C: {cc}.'
    if code == 'F10':
        return '; '.join(f'{i + 1}) {way} {u}' for i, (_, a, way, u, _) in enumerate(F10)) + '.'

def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

# ================================================================ sampul dan kunci
def build_cover(c):
    global T; T = THEMES['MENGENAL']
    band = 320
    c.setFillColor(NAVY); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(THEMES)
    for k, key in enumerate(keys):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', GOLD)
    text(c, M + 4, H - 120, 'Pecahan', 54, 'CB', white)
    text(c, M + 4, H - 156, 'Lembar latihan berwarna untuk anak SD', 15.5, 'C', white)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  kelas 3-5  \u00b7  kunci dan panduan', 14, 'CB', Color(0.80, 0.84, 0.95))
    # gambar: 1/2 = 2/4 = 4/8 dengan lingkaran
    by = H - band + 88
    for i, (n, k) in enumerate([(2, 1), (4, 2), (8, 4)]):
        cx = M + 40 + i * 92
        c.setFillColor(white); c.circle(cx, by, 34, stroke=0, fill=1)
        circle_frac(c, cx, by, 32, n, k, FILL, lw=1.4)
        frw = frac_w(k, n, 15)
        draw_frac(c, cx - frw / 2, by - 58, k, n, 15, col=white)
        if i < 2: text(c, cx + 46, by - 8, '=', 24, 'CB', white, 'c')
    # bulatan kanan
    for (sx, sy, r, n, k, key) in [(W - M - 80, H - 105, 50, 3, 2, 'MENGENAL'), (W - M - 170, H - 210, 38, 5, 3, 'MEMBANDINGKAN'),
                                   (W - M - 55, H - 240, 32, 6, 1, 'BERHITUNG')]:
        c.setFillColor(white); c.circle(sx, sy, r + 4, stroke=0, fill=1)
        circle_frac(c, sx, sy, r, n, k, THEMES[key]['mid'], lw=1.4)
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
    para(c, '1. Kelas 3 mulai dari F1 sampai F3: mengenal pecahan lewat gambar, benda, dan garis bilangan.<br/>'
            '2. Kelas 4 lanjut ke F4 sampai F7: pecahan senilai, membandingkan, mengurutkan, dan menjumlah.<br/>'
            '3. Kelas 5 atau anak yang sudah lancar: F8 sampai F10, termasuk penyebut berbeda dan pecahan campuran.<br/>'
            '4. Kunci dan panduan untuk orang tua dan guru ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Pecahan ditulis bersusun seperti di buku SD: pembilang di atas, penyebut di bawah. Di kunci jawaban, pecahan ditulis mendatar '
            '(contoh 3/4) supaya ringkas. Semua gambar dibuat sendiri dan boleh dicetak untuk dipakai di rumah, sekolah, atau bimbel.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def kunci_header(c, cont=False):
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Kunci dan Panduan' + (' (lanjutan)' if cont else ''), 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, dan tanda bahwa anak sudah bisa. Pecahan ditulis mendatar, misalnya 3/4.', 11, 'C', MUTED)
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
    name = 'Pecahan SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci]
    make(os.path.join(out, 'Pecahan-SD-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
