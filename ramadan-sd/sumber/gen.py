# -*- coding: utf-8 -*-
# Seri 5 deswara.id/worksheet: Kegiatan Ramadan SD (10 lembar, kelas 1-6).
# Semua gambar dibuat sendiri dengan bentuk dasar reportlab (tanpa gambar dari internet).
# Isi keagamaan dibuat umum: tanpa teks Arab, tanpa jadwal imsakiyah kota tertentu.
# Pakai: python3 gen.py <folder keluaran>
import math, os, random, sys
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
SERIES = 'KEGIATAN RAMADAN SD'
INK = Color(0.13, 0.15, 0.19)
MUTED = Color(0.40, 0.42, 0.47)
LINE = Color(0.78, 0.80, 0.83)
LIGHT = Color(0.94, 0.95, 0.96)

RED = Color(0.91, 0.27, 0.24); ORANGE = Color(0.98, 0.60, 0.20); YELLOW = Color(1.0, 0.83, 0.22)
GOLD = Color(0.90, 0.68, 0.15); GREEN = Color(0.38, 0.72, 0.30); DGREEN = Color(0.13, 0.50, 0.32)
BLUE = Color(0.30, 0.60, 0.93); LBLUE = Color(0.72, 0.86, 0.98); NAVY = Color(0.16, 0.22, 0.45)
PINK = Color(0.96, 0.55, 0.72); BROWN = Color(0.50, 0.30, 0.16); TAN = Color(0.92, 0.80, 0.58)
CREAM = Color(1.0, 0.95, 0.82); PURPLE = Color(0.60, 0.42, 0.85); GRAY = Color(0.70, 0.72, 0.75)
TEAL = Color(0.20, 0.65, 0.62)

THEMES = {
 'IBADAH':    dict(main=Color(0.13, 0.55, 0.40), tint=Color(0.90, 0.97, 0.93), mid=Color(0.62, 0.86, 0.73)),
 'BAHASA':    dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'BERHITUNG': dict(main=Color(0.25, 0.45, 0.82), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
 'KREASI':    dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'AKHLAK':    dict(main=Color(0.85, 0.32, 0.46), tint=Color(1.0, 0.92, 0.94), mid=Color(0.97, 0.72, 0.79)),
}
T = THEMES['IBADAH']

def sty(size, lead=None, font='C', color=INK, align=0):
    return ParagraphStyle('x', fontName=font, fontSize=size, leading=lead or size * 1.3, textColor=color, alignment=align)

def para(c, text, x, y, w, style):
    p = Paragraph(text, style); _, h = p.wrap(w, 2000); p.drawOn(c, x, y - h); return y - h

def para_h(text, w, style):
    p = Paragraph(text, style); _, h = p.wrap(w, 2000); return h

def text(c, x, y, s, size=12, font='C', color=INK, align='l'):
    c.setFillColor(color); c.setFont(font, size)
    {'l': c.drawString, 'c': c.drawCentredString, 'r': c.drawRightString}[align](x, y, s)

def dotline(c, x0, x1, y, col=None):
    c.saveState(); c.setStrokeColor(col or MUTED); c.setLineWidth(0.6); c.setDash(1, 2); c.line(x0, y, x1, y); c.restoreState()

def write_lines(c, x0, x1, ytop, n, gap=22):
    for k in range(n):
        dotline(c, x0, x1, ytop - (k + 1) * gap)
    return ytop - n * gap

def check(c, x, y, s=10, col=None, lw=1.6):
    c.saveState(); c.setStrokeColor(col or INK); c.setLineWidth(lw); c.setLineCap(1); c.setLineJoin(1)
    p = c.beginPath(); p.moveTo(x, y + s * 0.45); p.lineTo(x + s * 0.38, y + s * 0.08); p.lineTo(x + s, y + s * 0.9)
    c.drawPath(p, stroke=1, fill=0); c.restoreState()

def tick_box(c, x, y, s=13, col=None):
    c.setStrokeColor(col or INK); c.setLineWidth(1); c.setFillColor(white)
    c.roundRect(x, y, s, s, 2.5, stroke=1, fill=1)

# ================================================================ gambar
def poly(c, pts, fill, stroke=True):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); c.setFillColor(fill); c.drawPath(p, stroke=1 if stroke else 0, fill=1)

def star_pts(cx, cy, ro, ri, n=5, rot=90):
    pts = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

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

def icon(c, name, cx, cy, s, col=None, outline=False):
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
    for lab, fx, ln in [('Nama', M, 170), ('Kelas', M + 222, 50), ('Tanggal', M + 312, 70)]:
        text(c, fx, y, lab, 11.5); lw = pdfmetrics.stringWidth(lab, 'C', 11.5)
        dotline(c, fx + lw + 5, fx + lw + 5 + ln, y - 2)
    # tingkat
    lv = sh['level']
    pw = pdfmetrics.stringWidth(lv, 'CB', 10) + 18
    c.setFillColor(T['main']); c.roundRect(W - M - pw, y - 5, pw, 18, 9, stroke=0, fill=1)
    text(c, W - M - pw / 2, y, lv, 10, 'CB', white, 'c')
    return y - 16

def instr(c, y, msg, tag='Ayo!', w=None):
    w = w or W - 2 * M
    h = para_h(msg, w - 82, sty(12.5, 16, 'CB')) + 12
    c.setFillColor(T['tint']); c.roundRect(M, y - h, w, h, 7, stroke=0, fill=1)
    c.setFillColor(T['main']); c.roundRect(M, y - h, 62, h, 7, stroke=0, fill=1)
    text(c, M + 31, y - h / 2 - 5, tag, 14, 'CB', white, 'c')
    para(c, msg, M + 74, y - 6, w - 82, sty(12.5, 16, 'CB'))
    return y - h - 10

def tips_box(c, sh):
    msg = '<b>Untuk orang tua dan guru:</b> ' + sh['tips']
    st = sty(10.4, 13.6)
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
    c.setFillColor(fill); c.setStrokeColor(stroke or LINE); c.setLineWidth(1)
    c.roundRect(x, y, w, h, 9, stroke=1, fill=1)
    if title:
        tw = pdfmetrics.stringWidth(title, 'CB', 11.5) + 18
        c.setFillColor(tcol or T['main']); c.roundRect(x + 10, y + h - 11, tw, 20, 6, stroke=0, fill=1)
        text(c, x + 10 + tw / 2, y + h - 4.5, title, 11.5, 'CB', white, 'c')

def number_bubble(c, cx, cy, s, r=12, size=14, col=None):
    c.setStrokeColor(col or T['main']); c.setLineWidth(1.3); c.setFillColor(white)
    c.circle(cx, cy, r, stroke=1, fill=1)
    text(c, cx, cy - size * 0.35, s, size, 'CB', INK, 'c')

def section_label(c, x, y, s, sub=''):
    text(c, x, y, s, 13, 'CB', T['main'])
    if sub: text(c, x + pdfmetrics.stringWidth(s, 'CB', 13) + 8, y, sub, 10.5, 'C', MUTED)

# ================================================================ R1 jurnal harian
def p_r1(c, sh, y, ybot):
    y = instr(c, y, 'Isi satu lembar setiap hari. Cetak lembar ini sebanyak hari puasamu.')
    # hari ke
    text(c, M, y - 22, 'Hari ke-', 15, 'CB')
    for k in range(2):
        c.setStrokeColor(T['main']); c.setLineWidth(1.4); c.setFillColor(white)
        c.roundRect(M + 62 + k * 30, y - 32, 26, 30, 5, stroke=1, fill=1)
    text(c, M + 130, y - 22, 'Ramadan', 15, 'CB')
    text(c, M + 226, y - 22, 'Paraf orang tua', 11, 'C', MUTED)
    c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(M + 306, y - 34, 80, 30, 5, stroke=1, fill=0)
    icon(c, 'bulanbintang', W - M - 30, y - 16, 34)
    icon(c, 'lentera', W - M - 76, y - 14, 34, RED)
    icon(c, 'lentera', W - M - 112, y - 18, 28, ORANGE)
    y -= 50
    gap = 12; hw = (W - 2 * M - gap) / 2
    # sahur & puasa
    h = 96
    card(c, M, y - h, hw, h, title='Sahur')
    text(c, M + 14, y - 34, 'Aku bangun pukul', 11.5); dotline(c, M + 108, M + 170, y - 36)
    text(c, M + 14, y - 58, 'Menu sahurku:', 11.5); dotline(c, M + 92, M + hw - 14, y - 60)
    dotline(c, M + 14, M + hw - 14, y - 84)
    x2 = M + hw + gap
    card(c, x2, y - h, hw, h, title='Puasaku hari ini')
    for k, lab in enumerate(['Penuh sampai Magrib', 'Setengah hari (latihan)', 'Tidak puasa, karena']):
        yy = y - 36 - k * 22
        tick_box(c, x2 + 14, yy - 2, 13, T['main']); text(c, x2 + 34, yy, lab, 11.5)
    dotline(c, x2 + 136, x2 + hw - 14, y - 82)
    y -= h + 14
    # salat
    h = 118
    card(c, M, y - h, W - 2 * M, h, title='Salatku')
    text(c, M + 14, y - 26, 'Warnai lingkaran salat yang sudah kamu kerjakan.', 10.5, 'C', MUTED)
    names = ['Subuh', 'Zuhur', 'Asar', 'Magrib', 'Isya']
    cw = (W - 2 * M - 150) / 5
    for k, nm in enumerate(names):
        cx = M + 20 + cw * (k + 0.5)
        sky_icon(c, k, cx, y - 60, 40)
        text(c, cx, y - 98, nm, 12, 'CB', INK, 'c')
    xt = W - M - 118
    c.setStrokeColor(LINE); c.setDash(3, 3); c.line(xt - 8, y - 22, xt - 8, y - h + 10); c.setDash()
    c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(1); c.circle(xt + 55, y - 60, 20, stroke=1, fill=1)
    icon(c, 'bulanbintang', xt + 55, y - 60, 24)
    text(c, xt + 55, y - 98, 'Tarawih', 12, 'CB', INK, 'c')
    text(c, xt + 55, y - 109, '(sunah)', 9.5, 'C', MUTED, 'c')
    y -= h + 14
    # tadarus & perasaan
    h = 96
    card(c, M, y - h, hw, h, title='Tadarus')
    icon(c, 'kitab', M + hw - 30, y - 50, 40)
    text(c, M + 14, y - 34, 'Yang kubaca:', 11.5); dotline(c, M + 84, M + hw - 60, y - 36)
    text(c, M + 14, y - 58, 'Sebanyak', 11.5); dotline(c, M + 66, M + 120, y - 60); text(c, M + 124, y - 58, 'halaman/ayat', 11.5)
    text(c, M + 14, y - 82, 'Sendiri / bersama:', 11.5); dotline(c, M + 112, M + hw - 60, y - 84)
    card(c, x2, y - h, hw, h, title='Perasaanku')
    text(c, x2 + 14, y - 30, 'Lingkari satu wajah.', 10.5, 'C', MUTED)
    for k, (nm, lab) in enumerate([('senang', 'Senang'), ('biasa', 'Biasa'), ('capek', 'Capek')]):
        cx = x2 + hw * (k + 0.5) / 3
        icon(c, nm, cx, y - 56, 32); text(c, cx, y - 86, lab, 11, 'C', INK, 'c')
    y -= h + 14
    # kebaikan & pelajaran
    h = y - ybot
    card(c, M, ybot, W - 2 * M, h, title='Kebaikanku hari ini')
    yy = write_lines(c, M + 14, W - M - 14, y - 8, 2, 24)
    text(c, M + 14, yy - 22, 'Hal baru yang kupelajari hari ini:', 11.5, 'CB', T['main'])
    yy = write_lines(c, M + 14, W - M - 14, yy - 22, 2, 24)

# ================================================================ R2 tabel 30 hari
def p_r2(c, sh, y, ybot):
    y = instr(c, y, 'Isi satu baris setiap hari. Beri tanda di kotak yang sesuai.')
    # keterangan
    text(c, M, y - 10, 'Puasa:', 10.5, 'CB')
    c.setStrokeColor(INK); c.setLineWidth(1)
    c.setFillColor(T['main']); c.circle(M + 46, y - 6.5, 5, stroke=1, fill=1); text(c, M + 55, y - 10, 'penuh', 10.5)
    c.setFillColor(white); c.circle(M + 98, y - 6.5, 5, stroke=1, fill=1)
    c.setFillColor(T['main']); p = c.beginPath(); p.moveTo(M + 98, y - 1.5); p.arcTo(M + 93, y - 11.5, M + 103, y - 1.5, 90, 180); p.close(); c.drawPath(p, stroke=0, fill=1)
    text(c, M + 107, y - 10, 'setengah hari', 10.5)
    text(c, M + 175, y - 10, '\u2013  tidak berpuasa', 10.5)
    text(c, M + 262, y - 10, 'Salat, tarawih, tadarus:', 10.5, 'CB'); check(c, M + 378, y - 10, 9, T['main']); text(c, M + 392, y - 10, 'sudah', 10.5)
    y -= 22
    cols = [('Hari', 34), ('Sahur', 42), ('Puasa', 44), ('Subuh', 44), ('Zuhur', 44), ('Asar', 44), ('Magrib', 46), ('Isya', 44), ('Tarawih', 50), ('Tadarus', 52)]
    used = sum(w for _, w in cols); cols.append(('Paraf', W - 2 * M - used))
    hh = 22
    rh = (y - hh - ybot - 22) / 30
    x = M
    c.setFillColor(T['main']); c.rect(M, y - hh, W - 2 * M, hh, stroke=0, fill=1)
    for nm, w in cols:
        text(c, x + w / 2, y - 15, nm, 10, 'CB', white, 'c'); x += w
    for r in range(30):
        yy = y - hh - (r + 1) * rh
        if r % 2 == 1:
            c.setFillColor(T['tint']); c.rect(M, yy, W - 2 * M, rh, stroke=0, fill=1)
        text(c, M + cols[0][1] / 2, yy + rh / 2 - 3.5, str(r + 1), 10, 'CB', INK, 'c')
    c.setStrokeColor(T['mid']); c.setLineWidth(0.6)
    for r in range(31):
        yy = y - hh - r * rh; c.line(M, yy, W - M, yy)
    x = M
    for nm, w in cols[:-1]:
        x += w; c.line(x, y, x, y - hh - 30 * rh)
    c.setStrokeColor(T['main']); c.setLineWidth(1); c.rect(M, y - hh - 30 * rh, W - 2 * M, hh + 30 * rh, stroke=1, fill=0)
    yb = y - hh - 30 * rh - 16
    text(c, M, yb, 'Jumlah hari puasa penuh:', 11, 'CB'); dotline(c, M + 136, M + 180, yb - 2)
    text(c, M + 196, yb, 'Juz/halaman yang sudah kubaca:', 11, 'CB'); dotline(c, M + 360, M + 410, yb - 2)

# ================================================================ R3 hafalan & tadarus
SURAT = [(1, 'Al-Fatihah', 7), (114, 'An-Nas', 6), (113, 'Al-Falaq', 5), (112, 'Al-Ikhlas', 4), (111, 'Al-Lahab', 5),
         (110, 'An-Nasr', 3), (109, 'Al-Kafirun', 6), (108, 'Al-Kautsar', 3), (107, 'Al-Ma\u2019un', 7), (106, 'Quraisy', 4),
         (105, 'Al-Fil', 5), (104, 'Al-Humazah', 9), (103, 'Al-\u2018Asr', 3), (102, 'At-Takatsur', 8)]

def p_r3(c, sh, y, ybot):
    y = instr(c, y, 'Centang surat yang sudah kamu hafal. Minta guru ngaji atau orang tua menyimak dan memberi paraf.')
    section_label(c, M, y - 12, 'Hafalan surat pendek', 'mulai dari yang paling mudah untukmu')
    y -= 22
    cols = [('Surat ke-', 62), ('Nama surat', 150), ('Jumlah ayat', 76), ('Sudah hafal', 76), ('Tanggal', 76)]
    used = sum(w for _, w in cols); cols.append(('Paraf penyimak', W - 2 * M - used))
    hh, rh = 22, 24
    c.setFillColor(T['main']); c.rect(M, y - hh, W - 2 * M, hh, stroke=0, fill=1)
    x = M
    for nm, w in cols:
        text(c, x + w / 2, y - 15, nm, 10.5, 'CB', white, 'c'); x += w
    for r, (no, nm, ay) in enumerate(SURAT):
        yy = y - hh - (r + 1) * rh
        if r % 2 == 1:
            c.setFillColor(T['tint']); c.rect(M, yy, W - 2 * M, rh, stroke=0, fill=1)
        text(c, M + 31, yy + 8, str(no), 11.5, 'C', INK, 'c')
        text(c, M + 72, yy + 8, nm, 12, 'CB')
        text(c, M + 62 + 150 + 38, yy + 8, str(ay), 11.5, 'C', INK, 'c')
        tick_box(c, M + 62 + 150 + 76 + 30, yy + 5, 14, T['main'])
    c.setStrokeColor(T['mid']); c.setLineWidth(0.6)
    n = len(SURAT)
    for r in range(n + 1):
        yy = y - hh - r * rh; c.line(M, yy, W - M, yy)
    x = M
    for _, w in cols[:-1]:
        x += w; c.line(x, y, x, y - hh - n * rh)
    c.setStrokeColor(T['main']); c.setLineWidth(1); c.rect(M, y - hh - n * rh, W - 2 * M, hh + n * rh, stroke=1, fill=0)
    y = y - hh - n * rh - 24
    section_label(c, M, y, 'Tadarus 30 juz', 'warnai juz yang sudah selesai dibaca, sendiri atau bersama keluarga')
    y -= 12
    bw = (W - 2 * M) / 15; bh = min(38, (y - ybot - 60) / 2)
    for k in range(30):
        r, q = divmod(k, 15)
        x = M + q * bw; yy = y - (r + 1) * bh
        c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(1)
        c.roundRect(x + 2, yy + 2, bw - 4, bh - 4, 5, stroke=1, fill=1)
        text(c, x + bw / 2, yy + bh / 2 - 4.5, str(k + 1), 12, 'CB', T['main'], 'c')
    y -= 2 * bh + 30
    icon(c, 'kitab', M + 16, y + 4, 30)
    text(c, M + 40, y, 'Surat yang paling kusukai:', 12, 'CB'); dotline(c, M + 190, W - M, y - 2)

# ================================================================ R4 kosakata
KOSA = [('sahur', 'makan sebelum fajar untuk bersiap berpuasa'),
        ('imsak', 'tanda beberapa menit sebelum Subuh untuk bersiap berhenti makan dan minum'),
        ('iftar', 'berbuka puasa saat waktu Magrib tiba'),
        ('tarawih', 'salat sunah pada malam bulan Ramadan, dikerjakan sesudah salat Isya'),
        ('tadarus', 'membaca Al-Qur\u2019an bersama-sama secara bergantian'),
        ('takjil', 'makanan ringan atau minuman untuk berbuka puasa'),
        ('zakat fitrah', 'zakat berupa makanan pokok yang dibayar menjelang Idulfitri'),
        ('Idulfitri', 'hari raya pada tanggal 1 Syawal, sesudah Ramadan selesai')]
KOSA_ORDER = [5, 2, 7, 0, 3, 6, 1, 4]   # urutan arti di kolom kanan (indeks KOSA)
LETTERS = 'ABCDEFGH'

def kosa_key():
    return {KOSA[i][0]: LETTERS[KOSA_ORDER.index(i)] for i in range(len(KOSA))}

def p_r4(c, sh, y, ybot):
    y = instr(c, y, 'Tarik garis dari setiap kata ke artinya yang tepat.')
    section_label(c, M, y - 12, 'Bagian A', 'kelas 1-6')
    y -= 22
    lw_, rx = 140, M + 210
    rw = W - M - rx
    rh = 49
    for i in range(8):
        yy = y - i * rh
        # kiri
        c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1)
        c.roundRect(M, yy - 32, lw_, 30, 8, stroke=1, fill=1)
        text(c, M + 14, yy - 22, f'{i + 1}.', 12, 'CB', T['main'])
        text(c, M + 34, yy - 22, KOSA[i][0], 14, 'CB')
        c.setFillColor(INK); c.circle(M + lw_ + 14, yy - 17, 4, stroke=0, fill=1)
        # kanan
        j = KOSA_ORDER[i]
        c.setFillColor(INK); c.circle(rx - 14, yy - 17, 4, stroke=0, fill=1)
        c.setFillColor(white); c.setStrokeColor(LINE); c.roundRect(rx, yy - 38, rw, 42, 8, stroke=1, fill=1)
        text(c, rx + 12, yy - 21, LETTERS[i] + '.', 12, 'CB', T['main'])
        ph = para_h(KOSA[j][1], rw - 40, sty(11.5, 13.6))
        para(c, KOSA[j][1], rx + 30, yy - 17 + ph / 2 + 1, rw - 40, sty(11.5, 13.6))
    y -= 8 * rh + 8
    section_label(c, M, y - 12, 'Bagian B', 'kelas 4-6 \u00b7 baca artinya, lalu buat satu kalimat')
    y -= 22
    for w_, arti in [('lailatulkadar', 'malam yang lebih baik daripada seribu bulan, ada di bulan Ramadan'),
                     ('iktikaf', 'berdiam diri di masjid dengan niat beribadah')]:
        text(c, M, y - 12, w_, 13, 'CB'); text(c, M + pdfmetrics.stringWidth(w_, 'CB', 13) + 8, y - 12, '= ' + arti, 11, 'C', MUTED)
        y = write_lines(c, M, W - M, y - 14, 1, 22) - 8

# ================================================================ R5 teka-teki silang
TTS_GRID = ['..S......S...',
            '.MAGRIB..Y.M.',
            '..H...E.ZAKAT',
            '..U.K.D..W.S.',
            'I.R.E.U..A.J.',
            'M...TAKJIL.I.',
            'S...U......D.',
            'A...PUASA....',
            'KURMA........',
            '....TARAWIH..']
TTS_CLUES = {
 'MAGRIB': 'Waktu salat saat kita berbuka puasa.',
 'ZAKAT': '... fitrah, dibayar sebelum salat Idulfitri.',
 'TAKJIL': 'Makanan ringan atau minuman untuk berbuka.',
 'PUASA': 'Menahan makan dan minum dari fajar sampai Magrib.',
 'KURMA': 'Buah manis berwarna cokelat yang sering disantap saat berbuka.',
 'TARAWIH': 'Salat sunah pada malam Ramadan, sesudah Isya.',
 'SAHUR': 'Makan sebelum fajar sebagai bekal berpuasa.',
 'SYAWAL': 'Bulan sesudah Ramadan. Tanggal 1-nya adalah Idulfitri.',
 'BEDUK': 'Gendang besar di masjid yang dipukul sebagai tanda.',
 'MASJID': 'Tempat umat Islam salat berjamaah.',
 'KETUPAT': 'Beras yang dimasak dalam anyaman janur, khas Lebaran.',
 'IMSAK': 'Tanda beberapa menit sebelum Subuh untuk bersiap berhenti makan.',
}

def tts_words():
    """cari semua kata (panjang >= 2) di grid, beri nomor seperti TTS biasa"""
    g = TTS_GRID; R, C = len(g), len(g[0])
    at = lambda r, q: g[r][q] if 0 <= r < R and 0 <= q < C else '.'
    num = {}; n = 0; across = []; down = []
    for r in range(R):
        for q in range(C):
            if at(r, q) == '.': continue
            a = at(r, q - 1) == '.' and at(r, q + 1) != '.'
            d = at(r - 1, q) == '.' and at(r + 1, q) != '.'
            if a or d:
                n += 1; num[(r, q)] = n
            if a:
                w = ''; k = q
                while at(r, k) != '.': w += at(r, k); k += 1
                across.append((n, w, r, q))
            if d:
                w = ''; k = r
                while at(k, q) != '.': w += at(k, q); k += 1
                down.append((n, w, r, q))
    return num, across, down

def draw_tts(c, x0, ytop, cs, filled=False):
    num, _, _ = tts_words()
    for r, row in enumerate(TTS_GRID):
        for q, ch in enumerate(row):
            if ch == '.': continue
            x, yy = x0 + q * cs, ytop - (r + 1) * cs
            c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(1 if cs > 18 else 0.6)
            c.rect(x, yy, cs, cs, stroke=1, fill=1)
            if (r, q) in num:
                text(c, x + 2, yy + cs - (8 if cs > 18 else 5.5), str(num[(r, q)]), 7.5 if cs > 18 else 5, 'CB', T['main'])
            if filled:
                text(c, x + cs / 2, yy + cs * 0.22, ch, cs * 0.6, 'CB', INK, 'c')

def p_r5(c, sh, y, ybot):
    y = instr(c, y, 'Baca petunjuknya, lalu isi kotak dengan huruf kapital. Satu kotak untuk satu huruf.')
    cs = 29
    gw = cs * len(TTS_GRID[0])
    x0 = (W - gw) / 2
    draw_tts(c, x0, y - 4, cs)
    icon(c, 'bulanbintang', W - M - 30, y - 40, 40)
    icon(c, 'ketupat', M + 30, y - 40, 40)
    y -= cs * len(TTS_GRID) + 20
    _, across, down = tts_words()
    colw = (W - 2 * M - 16) / 2
    st = sty(10.6, 13)
    for k, (lab, lst) in enumerate([('Mendatar', across), ('Menurun', down)]):
        x = M + k * (colw + 16); yy = y
        c.setFillColor(T['tint']); c.roundRect(x, yy - 20, colw, 20, 6, stroke=0, fill=1)
        text(c, x + 10, yy - 14, lab, 12, 'CB', T['main'])
        yy -= 26
        for n, w, _, _ in lst:
            yy = para(c, f'<b>{n}.</b> {TTS_CLUES[w]} <font color="#888888">({len(w)}\u00a0huruf)</font>', x + 4, yy, colw - 8, st) - 4

# ================================================================ R6 labirin
MAZE_R, MAZE_C, MAZE_SEED = 13, 13, 1448

def make_maze():
    rnd = random.Random(MAZE_SEED)
    walls = {(r, q): {'N', 'S', 'E', 'W'} for r in range(MAZE_R) for q in range(MAZE_C)}
    seen = {(0, 0)}; st = [(0, 0)]
    mv = {'N': (-1, 0, 'S'), 'S': (1, 0, 'N'), 'E': (0, 1, 'W'), 'W': (0, -1, 'E')}
    while st:
        r, q = st[-1]
        opts = [(d, r + dr, q + dq, o) for d, (dr, dq, o) in mv.items()
                if 0 <= r + dr < MAZE_R and 0 <= q + dq < MAZE_C and (r + dr, q + dq) not in seen]
        if not opts: st.pop(); continue
        d, nr, nq, o = rnd.choice(opts)
        walls[(r, q)].discard(d); walls[(nr, nq)].discard(o)
        seen.add((nr, nq)); st.append((nr, nq))
    walls[(0, 0)].discard('W'); walls[(MAZE_R - 1, MAZE_C - 1)].discard('E')
    # jalan keluar
    prev = {(0, 0): None}; qu = [(0, 0)]
    while qu:
        r, q = qu.pop(0)
        for d, (dr, dq, _) in mv.items():
            nr, nq = r + dr, q + dq
            if d not in walls[(r, q)] and 0 <= nr < MAZE_R and 0 <= nq < MAZE_C and (nr, nq) not in prev:
                prev[(nr, nq)] = (r, q); qu.append((nr, nq))
    path = []; p = (MAZE_R - 1, MAZE_C - 1)
    while p: path.append(p); p = prev[p]
    return walls, path[::-1]

def draw_maze(c, x0, ytop, cs, solve=False, lw=2.2):
    walls, path = make_maze()
    c.saveState(); c.setStrokeColor(INK if not solve else MUTED); c.setLineWidth(lw); c.setLineCap(1)
    for (r, q), ws in walls.items():
        x, yy = x0 + q * cs, ytop - r * cs
        if 'N' in ws: c.line(x, yy, x + cs, yy)
        if 'S' in ws: c.line(x, yy - cs, x + cs, yy - cs)
        if 'W' in ws: c.line(x, yy, x, yy - cs)
        if 'E' in ws: c.line(x + cs, yy, x + cs, yy - cs)
    if solve:
        c.setStrokeColor(RED); c.setLineWidth(lw * 1.2)
        pts = [(x0 - cs * 0.5, ytop - cs * 0.5)] + [(x0 + (q + 0.5) * cs, ytop - (r + 0.5) * cs) for r, q in path] + [(x0 + (MAZE_C + 0.5) * cs, ytop - (MAZE_R - 0.5) * cs)]
        p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        c.drawPath(p, stroke=1, fill=0)
    c.restoreState()
    return path

def p_r6(c, sh, y, ybot):
    y = instr(c, y, 'Bantu Aisyah dan Fadli berjalan dari rumah ke masjid untuk salat tarawih. Tarik garis lewat jalan yang tidak tertutup.')
    avail = y - ybot - 20
    cs = min((W - 2 * M - 120) / MAZE_C, avail / MAZE_R)
    gw = cs * MAZE_C
    x0 = (W - gw) / 2; ytop = y - (avail - cs * MAZE_R) / 2 - 6
    c.setFillColor(T['tint']); c.roundRect(x0 - 10, ytop - cs * MAZE_R - 10, gw + 20, cs * MAZE_R + 20, 10, stroke=0, fill=1)
    draw_maze(c, x0, ytop, cs, lw=2.4)
    icon(c, 'rumah', x0 - 42, ytop - cs * 0.5, 56)
    text(c, x0 - 42, ytop - cs * 0.5 - 42, 'MULAI', 11, 'CB', T['main'], 'c')
    icon(c, 'masjid', x0 + gw + 46, ytop - cs * (MAZE_R - 0.5) + 4, 70)
    text(c, x0 + gw + 46, ytop - cs * (MAZE_R - 0.5) - 46, 'SAMPAI', 11, 'CB', T['main'], 'c')
    icon(c, 'bulanbintang', x0 + gw + 46, ytop - 30, 44)
    icon(c, 'lentera', x0 - 42, ytop - cs * MAZE_R + 40, 40, RED)
    icon(c, 'lentera', x0 + gw + 44, ytop - cs * 6, 38, GREEN)

# ================================================================ R7 berhitung
def soal_card(c, x, yt, w, h, n, body, icons=None):
    card(c, x, yt - h, w, h)
    number_bubble(c, x + 20, yt - 20, str(n))
    para(c, body, x + 40, yt - 10, w - 52, sty(11.2, 14))
    if icons: icons(x, yt - h, w, h)
    text(c, x + w - 120, yt - h + 14, 'Jawab:', 11.5, 'CB')
    c.setStrokeColor(T['main']); c.setLineWidth(1.2); c.setFillColor(white)
    c.roundRect(x + w - 80, yt - h + 7, 66, 22, 5, stroke=1, fill=1)

def p_r7(c, sh, y, ybot):
    y = instr(c, y, 'Baca soalnya baik-baik. Tulis caranya di ruang kosong, lalu jawabannya di kotak.')
    gap = 12; cw = (W - 2 * M - gap) / 2
    section_label(c, M, y - 12, 'Bagian A', 'kelas 1-3')
    y -= 20
    h = 112
    def ic_kurma(x, yb, w, h):
        for k in range(4): icon(c, 'kurma', x + 52 + k * 22, yb + 47, 22)
        text(c, x + 52 + 4 * 22, yb + 42, '+', 16, 'CB', INK)
        for k in range(3): icon(c, 'kurma', x + 52 + 4 * 22 + 30 + k * 22, yb + 47, 22)
    def ic_gelas(x, yb, w, h):
        for k in range(10):
            gx = x + 30 + k * 21; icon(c, 'gelas', gx, yb + 45, 20)
            if k < 4:
                c.setStrokeColor(RED); c.setLineWidth(1.6); c.line(gx - 9, yb + 35, gx + 9, yb + 55); c.line(gx - 9, yb + 55, gx + 9, yb + 35)
    soal_card(c, M, y, cw, h, 1, 'Ayah memakan 4 butir kurma dan Ibu memakan 3 butir kurma saat berbuka. Berapa butir kurma semuanya?', ic_kurma)
    soal_card(c, M + cw + gap, y, cw, h, 2, 'Ada 10 gelas es buah untuk takjil. Gelas yang dicoret sudah diminum. Berapa gelas yang masih ada?', ic_gelas)
    y -= h + 10
    h2 = 80
    soal_card(c, M, y, cw, h2, 3, 'Rina berpuasa penuh 5 hari pada minggu pertama dan 6 hari pada minggu kedua. Berapa hari semuanya?')
    soal_card(c, M + cw + gap, y, cw, h2, 4, 'Setiap hari Dika tadarus 2 halaman. Berapa halaman yang dibaca Dika dalam 5 hari?')
    y -= h2 + 20
    section_label(c, M, y - 12, 'Bagian B', 'kelas 4-6 \u00b7 zakat fitrah')
    y -= 20
    ih = 50
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.roundRect(M, y - ih, W - 2 * M, ih, 8, stroke=1, fill=1)
    icon(c, 'karung', M + 28, y - ih / 2, 38)
    para(c, 'Zakat fitrah dibayar untuk <b>setiap orang</b> dalam keluarga, termasuk anak-anak. '
            'Pada soal di bawah ini, besarnya <b>2,5 kg beras untuk satu orang</b>.', M + 56, y - 9, W - 2 * M - 68, sty(11.2, 14.5))
    y -= ih + 10
    hb = (y - ybot - 10) / 2
    hb = min(hb, 92)
    B = ['Keluarga Nadia ada 4 orang: ayah, ibu, Nadia, dan adiknya. Berapa kg beras yang perlu disiapkan untuk zakat fitrah keluarga itu?',
         'Keluarga Pak Darto ada 6 orang. Mereka sudah punya 12 kg beras untuk zakat fitrah. Berapa kg lagi yang perlu dibeli?',
         'Satu karung berisi 25 kg beras. Beras itu cukup untuk zakat fitrah berapa orang?',
         'Panitia masjid menerima zakat fitrah dari 40 orang. Semua beras dibagi rata kepada 20 keluarga. Berapa kg beras yang diterima setiap keluarga?']
    for k, b in enumerate(B):
        r, q = divmod(k, 2)
        soal_card(c, M + q * (cw + gap), y - r * (hb + 10), cw, hb, k + 5, b)

# ================================================================ R8 kebaikan 30 hari
KEBAIKAN = ['Membantu menyiapkan makan sahur', 'Merapikan tempat tidur sendiri', 'Mengucap terima kasih kepada orang tua', 'Berbagi takjil dengan tetangga', 'Tidak marah seharian',
            'Membuang sampah pada tempatnya', 'Menelepon atau mendoakan kakek dan nenek', 'Membantu teman yang kesulitan belajar', 'Menyiram tanaman', 'Menyisihkan uang jajan untuk kotak amal',
            'Mencuci piring sendiri sesudah berbuka', 'Mendoakan ayah dan ibu', 'Berkata jujur sepanjang hari', 'Memberi makan atau minum hewan', 'Membereskan mainan dan buku',
            'Meminta maaf lebih dulu', 'Membantu adik atau kakak', 'Menghemat air saat berwudu', 'Tersenyum dan menyapa orang yang ditemui', 'Merapikan sandal di masjid',
            'Membacakan cerita untuk adik', 'Mengajak teman salat berjamaah', 'Mengurangi main gawai hari ini', 'Membantu membersihkan rumah', 'Memuji masakan ibu atau ayah',
            'Mengembalikan barang yang dipinjam', 'Menulis ucapan terima kasih untuk guru', 'Membantu menyiapkan takjil di masjid', 'Mendengarkan nasihat tanpa membantah', 'Memaafkan teman yang berbuat salah']

def p_r8(c, sh, y, ybot):
    y = instr(c, y, 'Setiap hari, lakukan satu kebaikan. Kalau sudah, warnai hatinya.')
    gap = 7; cols, rows = 5, 6
    cw = (W - 2 * M - (cols - 1) * gap) / cols
    ch = (y - ybot - (rows - 1) * gap - 4) / rows
    for i, kb in enumerate(KEBAIKAN):
        r, q = divmod(i, cols)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        c.setFillColor(white); c.setStrokeColor(T['mid']); c.setLineWidth(1.2)
        c.roundRect(x, yt - ch, cw, ch, 8, stroke=1, fill=1)
        c.setFillColor(T['main']); c.roundRect(x + 6, yt - 20, 44, 15, 5, stroke=0, fill=1)
        text(c, x + 28, yt - 16, f'Hari {i + 1}', 9.5, 'CB', white, 'c')
        para(c, kb, x + 7, yt - 25, cw - 14, sty(9.8, 11.8))
        c.setStrokeColor(T['main']); c.setLineWidth(1.2)
        heart(c, x + cw - 18, yt - ch + 15, 20, white)

# ================================================================ R9 mewarnai
def outline_text(c, x, y, s, size):
    c.saveState()
    to = c.beginText(); to.setTextRenderMode(1); to.setFont('CB', size)
    c.setStrokeColor(INK); c.setLineWidth(1.4)
    w = pdfmetrics.stringWidth(s, 'CB', size)
    to.setTextOrigin(x - w / 2, y); to.textOut(s); to.setTextRenderMode(0); c.drawText(to)
    c.restoreState()

def p_r9(c, sh, y, ybot):
    y = instr(c, y, 'Warnai gambar ini dengan warna kesukaanmu. Hias juga langit dan tamannya.', tag='Warnai')
    x0, x1 = M, W - M
    top, bot = y - 4, ybot + 4
    c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(white)
    c.roundRect(x0, bot, x1 - x0, top - bot, 12, stroke=1, fill=1)
    outline_text(c, W / 2, top - 52, 'Marhaban ya Ramadan', 40)
    # langit
    icon(c, 'bulan', x0 + 80, top - 112, 84, outline=True)
    for (sx, sy, ss) in [(x0 + 150, top - 92, 26), (x1 - 70, top - 100, 30), (x1 - 130, top - 150, 20), (x0 + 50, top - 190, 22), (W / 2 + 10, top - 92, 18)]:
        icon(c, 'bintang', sx, sy, ss, outline=True)
    # tali lentera
    c.setStrokeColor(INK); c.setLineWidth(1.2)
    p = c.beginPath(); p.moveTo(x0 + 8, top - 70); p.curveTo(W / 2 - 60, top - 160, W / 2 + 60, top - 160, x1 - 8, top - 70)
    # tali dipasang di bawah judul, lentera menggantung
    ground = bot + 120
    icon(c, 'masjid', W / 2, ground + 140, 300, outline=True)
    # tanah dan taman
    c.setStrokeColor(INK); c.setLineWidth(1.4)
    p = c.beginPath(); p.moveTo(x0, ground); p.curveTo(W / 3, ground + 14, 2 * W / 3, ground - 10, x1, ground + 6)
    c.drawPath(p, stroke=1, fill=0)
    for (lx, ly, ls) in [(x0 + 62, ground + 100, 84), (x1 - 62, ground + 100, 84)]:
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.line(lx, ly + ls * 0.5, lx, ground + 230)
        icon(c, 'lentera', lx, ly, ls, outline=True)
    for k, kx in enumerate([x0 + 70, x0 + 160, x1 - 160, x1 - 70]):
        icon(c, 'ketupat', kx, bot + 58, 74, outline=True)
    for (bx, by) in [(W / 2 - 40, bot + 40), (W / 2, bot + 70), (W / 2 + 40, bot + 40)]:
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(white)
        for a in range(5):
            ang = math.radians(90 + a * 72)
            c.ellipse(bx + 9 * math.cos(ang) - 6, by + 9 * math.sin(ang) - 6, bx + 9 * math.cos(ang) + 6, by + 9 * math.sin(ang) + 6, stroke=1, fill=1)
        c.circle(bx, by, 5, stroke=1, fill=1)

# ================================================================ R10 refleksi & kartu
def p_r10(c, sh, y, ybot):
    y = instr(c, y, 'Jawab pertanyaan tentang Ramadanmu. Lalu gunting kartu di bawah dan berikan kepada orang yang kamu sayangi.')
    qs = ['Hal paling seru selama Ramadan tahun ini adalah ...',
          'Aku berpuasa penuh ........ hari. Surat yang sudah kuhafal ...',
          'Kebiasaan baik yang ingin kulanjutkan sesudah Ramadan adalah ...',
          'Aku ingin meminta maaf kepada ... karena ...']
    for k, q in enumerate(qs):
        number_bubble(c, M + 12, y - 12, str(k + 1), r=11, size=12)
        text(c, M + 32, y - 16, q, 12, 'CB')
        y = write_lines(c, M + 32, W - M, y - 18, 1 if k == 1 else 2, 22) - 10
    # kartu
    y -= 12
    c.setStrokeColor(MUTED); c.setLineWidth(0.8); c.setDash(5, 4); c.line(M - 10, y, W - M + 10, y); c.setDash()
    text(c, M - 4, y + 4, 'gunting di sini', 9, 'C', MUTED)
    kh = y - ybot - 14
    kt, kb = y - 10, ybot + 4
    kw = W - 2 * M
    c.setStrokeColor(MUTED); c.setDash(5, 4); c.rect(M, kb, kw, kt - kb, stroke=1, fill=0); c.setDash()
    c.setStrokeColor(LINE); c.setDash(2, 3); c.line(W / 2, kb, W / 2, kt); c.setDash()
    text(c, W / 2, kb - 0.1, '', 8)
    # depan (kanan)
    fx = W / 2
    c.setFillColor(THEMES['IBADAH']['tint']); c.rect(fx + 1, kb + 1, kw / 2 - 2, kt - kb - 2, stroke=0, fill=1)
    text(c, fx + kw / 4, kt - 34, 'Selamat', 22, 'CB', THEMES['IBADAH']['main'], 'c')
    text(c, fx + kw / 4, kt - 60, 'Hari Raya Idulfitri', 20, 'CB', THEMES['IBADAH']['main'], 'c')
    icon(c, 'ketupat', fx + kw / 4 - 40, (kt + kb) / 2 - 18, 54)
    icon(c, 'ketupat', fx + kw / 4 + 40, (kt + kb) / 2 - 18, 54, Color(0.55, 0.78, 0.35))
    icon(c, 'bulanbintang', fx + kw / 4, (kt + kb) / 2 - 6, 34)
    text(c, fx + kw / 4, kb + 16, 'Mohon maaf lahir dan batin', 12.5, 'CBI', INK, 'c')
    # dalam (kiri)
    text(c, M + 14, kt - 26, 'Untuk:', 12, 'CB'); dotline(c, M + 54, W / 2 - 14, kt - 28)
    write_lines(c, M + 14, W / 2 - 14, kt - 34, int((kt - kb - 80) / 26), 26)
    text(c, M + 14, kb + 16, 'Dari:', 12, 'CB'); dotline(c, M + 48, W / 2 - 14, kb + 14)
    text(c, W / 2, kb - 10, 'lipat di garis tengah', 8, 'C', MUTED, 'c')

# ================================================================ data lembar
SHEETS = [
 dict(code='R1', kind='IBADAH', level='Kelas 1-6', title='Jurnal Ramadanku', sub='Catatan harian: sahur, puasa, salat, tadarus, dan kebaikan', fn=p_r1,
      tips='Cetak lembar ini sebanyak hari puasa, atau cetak bolak-balik dan jilid jadi buku. Untuk kelas 1-2, orang tua boleh membantu menulis. Anak yang sedang belajar berpuasa boleh menandai puasa setengah hari.',
      kunci='Tidak ada jawaban benar atau salah.',
      amati='Anak mengisi jurnal sendiri setiap hari dan bisa menceritakan kebaikan yang ia lakukan.'),
 dict(code='R2', kind='IBADAH', level='Kelas 1-6', title='Tabel Puasa dan Salat', sub='Pantau puasa, salat lima waktu, tarawih, dan tadarus selama 30 hari', fn=p_r2,
      tips='Tempel lembar ini di dinding atau pintu kamar. Isi setiap malam sebelum tidur, lalu orang tua memberi paraf. Bulan Ramadan bisa 29 atau 30 hari; baris yang tidak terpakai dibiarkan kosong.',
      kunci='Tidak ada jawaban benar atau salah.',
      amati='Anak mengisi sendiri tanpa diingatkan, dan jumlah salat yang dikerjakan bertambah dari minggu ke minggu.'),
 dict(code='R3', kind='IBADAH', level='Kelas 1-6', title='Hafalan dan Tadarus', sub='Hafalan surat pendek dan catatan tadarus 30 juz', fn=p_r3,
      tips='Nomor surat dan jumlah ayat mengikuti mushaf standar yang dipakai di Indonesia. Urutan menghafal boleh disesuaikan dengan TPQ atau sekolah. Tadarus 30 juz boleh dicicil bersama keluarga dan tidak harus selesai.',
      kunci='Tidak ada jawaban benar atau salah. Jumlah ayat: Al-Fatihah 7, An-Nas 6, Al-Falaq 5, Al-Ikhlas 4, Al-Lahab 5, An-Nasr 3, Al-Kafirun 6, Al-Kautsar 3, Al-Ma\u2019un 7, Quraisy 4, Al-Fil 5, Al-Humazah 9, Al-\u2018Asr 3, At-Takatsur 8.',
      amati='Anak membaca surat yang dihafal dengan lancar di depan penyimak, tanpa melihat mushaf.'),
 dict(code='R4', kind='BAHASA', level='Kelas 1-6', title='Kosakata Ramadan', sub='Mengenal arti kata-kata yang sering kita dengar di bulan Ramadan', fn=p_r4,
      tips='Untuk kelas 1-2, bacakan kata dan artinya bersama, lalu biarkan anak menarik garis sendiri. Bagian B untuk kelas 4-6. Ajak anak memakai kata-kata ini saat bercerita tentang kegiatan Ramadannya.',
      kunci=None, amati='Anak bisa menjelaskan arti kata dengan kalimatnya sendiri.'),
 dict(code='R5', kind='BAHASA', level='Kelas 3-6', title='Teka-Teki Silang Ramadan', sub='Mengisi kotak dengan kata-kata seputar puasa dan Lebaran', fn=p_r5,
      tips='Kerjakan kata yang paling mudah dulu, lalu pakai huruf yang sudah terisi sebagai petunjuk kata lain. Anak kelas 1-2 boleh mengerjakan bersama kakak atau orang tua. Ejaan mengikuti KBBI, misalnya Magrib dan beduk.',
      kunci=None, amati='Anak memakai huruf yang sudah terisi untuk menebak kata yang belum diketahui.'),
 dict(code='R6', kind='KREASI', level='Kelas 1-6', title='Labirin Menuju Masjid', sub='Mencari jalan dari rumah ke masjid untuk salat tarawih', fn=p_r6,
      tips='Pakai pensil dulu supaya mudah dihapus. Kalau buntu, ajak anak mundur ke persimpangan terakhir dan mencoba jalan lain. Lembar ini cocok sebagai selingan menunggu waktu berbuka.',
      kunci='Ada satu jalan dari rumah ke masjid. Lihat gambar R6 di bawah.',
      amati='Anak mencari jalan dengan mata dulu sebelum menarik garis.'),
 dict(code='R7', kind='BERHITUNG', level='Kelas 1-6', title='Berhitung Ramadan', sub='Soal cerita: kurma, takjil, tadarus, dan zakat fitrah', fn=p_r7,
      tips='Bagian A untuk kelas 1-3 dan Bagian B untuk kelas 4-6. Takaran 2,5 kg beras per orang di lembar ini dipakai untuk latihan hitung. Untuk membayar zakat fitrah sungguhan, ikuti ketentuan masjid atau lembaga zakat setempat.',
      kunci='1) 4 + 3 = 7 kurma. 2) 10 \u2212 4 = 6 gelas. 3) 5 + 6 = 11 hari. 4) 5 \u00d7 2 = 10 halaman. '
            '5) 4 \u00d7 2,5 = 10 kg. 6) 6 \u00d7 2,5 = 15 kg, 15 \u2212 12 = 3 kg. 7) 25 : 2,5 = 10 orang. 8) 40 \u00d7 2,5 = 100 kg, 100 : 20 = 5 kg.',
      amati='Anak menuliskan cara, bukan hanya jawaban, dan memakai satuan kg dengan benar.'),
 dict(code='R8', kind='AKHLAK', level='Kelas 1-6', title='Kebaikan Harianku', sub='Tantangan 30 hari: satu kebaikan kecil setiap hari', fn=p_r8,
      tips='Urutan kebaikan boleh ditukar sesuai keadaan di rumah. Sebelum tidur, tanyakan bagaimana perasaan anak sesudah berbuat baik. Pujilah usahanya, bukan hanya hasilnya.',
      kunci='Tidak ada jawaban benar atau salah.',
      amati='Anak melakukan kebaikan tanpa diminta dan mau menceritakannya.'),
 dict(code='R9', kind='KREASI', level='Kelas 1-6', title='Mewarnai Malam Ramadan', sub='Masjid, bulan sabit, lentera, dan ketupat untuk diwarnai', fn=p_r9,
      tips='Siapkan pensil warna atau krayon. Anak kelas atas boleh menambah gambar sendiri, misalnya orang-orang yang berjalan ke masjid. Hasilnya bisa ditempel di dinding kelas atau rumah.',
      kunci='Tidak ada jawaban benar atau salah.',
      amati='Anak mewarnai dengan rapi dan berani memilih warnanya sendiri.'),
 dict(code='R10', kind='AKHLAK', level='Kelas 1-6', title='Refleksi dan Kartu Lebaran', sub='Mengingat Ramadan yang sudah dijalani dan membuat kartu ucapan', fn=p_r10,
      tips='Kerjakan di hari-hari terakhir Ramadan. Ajak anak berbincang tentang jawabannya tanpa menilai. Kartu bisa digunting, dilipat di garis tengah, lalu diberikan saat bersilaturahmi Lebaran.',
      kunci='Tidak ada jawaban benar atau salah.',
      amati='Anak bisa menyebutkan satu kebiasaan baik yang ingin ia lanjutkan sesudah Ramadan.'),
]

def r4_key_text():
    k = kosa_key()
    return ', '.join(f'{i + 1}-{k[w]} ({w})' for i, (w, _) in enumerate(KOSA)) + '. Bagian B: kalimat bebas, asal memakai kata dengan arti yang tepat.'

def r5_key_text():
    _, across, down = tts_words()
    return ('Mendatar: ' + ', '.join(f'{n} {w}' for n, w, _, _ in across) + '. Menurun: ' + ', '.join(f'{n} {w}' for n, w, _, _ in down) + '.')

def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

# ================================================================ sampul dan kunci
def build_cover(c):
    global T; T = THEMES['IBADAH']
    band = 320
    c.setFillColor(NAVY); c.rect(0, H - band, W, band, stroke=0, fill=1)
    k = 0
    for key in ('IBADAH', 'BAHASA', 'BERHITUNG', 'KREASI', 'AKHLAK'):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / 5, H - band - 9, W / 5, 9, stroke=0, fill=1); k += 1
    rnd = random.Random(7)
    c.setFillColor(Color(1, 1, 1, 0.8))
    for _ in range(40):
        c.circle(rnd.uniform(0, W), rnd.uniform(H - band + 90, H), rnd.uniform(0.6, 1.6), stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', GOLD)
    text(c, M + 4, H - 118, 'Kegiatan Ramadan', 46, 'CB', white)
    text(c, M + 4, H - 150, 'Lembar kegiatan seru untuk anak SD selama bulan puasa', 15.5, 'C', white)
    text(c, M + 4, H - 178, '10 lembar  \u00b7  kelas 1-6  \u00b7  kunci dan panduan', 14, 'CB', Color(0.80, 0.84, 0.95))
    icon(c, 'bulanbintang', W - M - 70, H - 90, 100)
    icon(c, 'lentera', W - M - 120, H - 222, 52, RED)
    icon(c, 'lentera', W - M - 20, H - 186, 44, GREEN)
    c.setStrokeColor(GOLD); c.setLineWidth(1)
    c.line(W - M - 120, H - 196, W - M - 120, H - 30); c.line(W - M - 20, H - 164, W - M - 20, H - 30)
    for (nm, x, s, col) in [('masjid', W / 2 + 20, 150, None), ('ketupat', M + 60, 60, None), ('ketupat', M + 120, 52, Color(0.55, 0.78, 0.35)),
                            ('kurma', W - M - 140, 34, None), ('kurma', W - M - 110, 34, None), ('kitab', W - M - 50, 50, None)]:
        icon(c, nm, x, H - band + 20 + s * 0.48, s, col)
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
    bh = 100
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Lembar R1, R2, R3, dan R8 dipakai sepanjang Ramadan. Tempel di dinding supaya mudah diisi.<br/>'
            '2. Lembar lain bisa dikerjakan kapan saja, misalnya sambil menunggu waktu berbuka.<br/>'
            '3. Tanda kelas di pojok kanan atas lembar membantu memilih lembar yang pas untuk anak.<br/>'
            '4. Kunci dan panduan untuk orang tua dan guru ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Ramadan 1448 H diperkirakan dimulai sekitar 8 Februari 2027. Tanggal pastinya mengikuti penetapan pemerintah. '
            'Isi lembar dibuat umum dan sederhana untuk anak. Untuk jadwal salat dan imsak, pakai jadwal resmi di daerah masing-masing.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_kunci(c):
    global T; T = THEMES['IBADAH']
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Kunci dan Panduan', 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, dan tanda bahwa anak sudah bisa.', 11, 'C', MUTED)
    y = H - 100
    st = sty(9.9, 12.6)
    for s in SHEETS:
        th = THEMES[s['kind']]
        kunci = s['kunci']
        if s['code'] == 'R4': kunci = r4_key_text()
        if s['code'] == 'R5': kunci = r5_key_text() + ' Lihat juga gambar di bawah.'
        body = f"<b>{s['title']}.</b> <b>Kunci:</b> {kunci}<br/><b>Sudah bisa jika:</b> {s['amati']}"
        h = para_h(body, W - 2 * M - 62, st)
        c.setFillColor(th['main']); c.roundRect(M, y - 20, 44, 20, 5, stroke=0, fill=1)
        text(c, M + 22, y - 14, s['code'], 11, 'CB', white, 'c')
        para(c, body, M + 54, y + 1, W - 2 * M - 62, st)
        y -= max(h, 22) + 7
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(M + 54, y + 3, W - M, y + 3)
    # gambar kunci
    y -= 4
    avail = y - (M + 22)
    cs5 = min(17, avail / (len(TTS_GRID) + 1.5))
    T = THEMES['BAHASA']
    text(c, M, y - 10, 'R5 \u00b7 Teka-teki silang', 10, 'CB', THEMES['BAHASA']['main'])
    draw_tts(c, M, y - 16, cs5, filled=True)
    cs6 = min(15, (avail - 20) / MAZE_R)
    mx = W - M - cs6 * MAZE_C - 14
    text(c, mx - 14, y - 10, 'R6 \u00b7 Labirin', 10, 'CB', THEMES['KREASI']['main'])
    draw_maze(c, mx, y - 18, cs6, solve=True, lw=0.9)
    lowest = min(y - 16 - cs5 * len(TTS_GRID), y - 18 - cs6 * MAZE_R)
    if lowest < M + 16: print('KUNCI OVERFLOW', lowest, file=sys.stderr)
    footer(c, 'Kunci dan panduan')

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
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci]
    make(os.path.join(out, 'Kegiatan-Ramadan-SD-lengkap.pdf'), pages, 'Kegiatan Ramadan SD - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Kegiatan Ramadan SD - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - Kegiatan Ramadan SD - deswara.id')
    print('ok')
