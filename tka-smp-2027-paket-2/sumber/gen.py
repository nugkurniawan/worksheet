# -*- coding: utf-8 -*-
import io, re, sys, os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import Color, white, black
from reportlab.lib.fonts import addMapping

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SHEETS

FD = '/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('C', FD + 'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CB', FD + 'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CI', FD + 'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CBI', FD + 'Carlito-BoldItalic.ttf'))
addMapping('C', 0, 0, 'C'); addMapping('C', 1, 0, 'CB'); addMapping('C', 0, 1, 'CI'); addMapping('C', 1, 1, 'CBI')

W, H = A4
M = 38
URL = 'deswara.id/worksheet'
INK = Color(0.13, 0.15, 0.19)
MUTED = Color(0.38, 0.40, 0.45)
LINE = Color(0.75, 0.77, 0.80)

THEMES = {
 'NUMERASI': dict(main=Color(0.03, 0.45, 0.44), tint=Color(0.90, 0.97, 0.96), mid=Color(0.58, 0.85, 0.82),
                  acc=Color(0.99, 0.74, 0.27), acc_t=Color(1.0, 0.96, 0.84)),
 'LITERASI': dict(main=Color(0.42, 0.26, 0.62), tint=Color(0.95, 0.93, 0.99), mid=Color(0.80, 0.72, 0.93),
                  acc=Color(0.93, 0.45, 0.35), acc_t=Color(1.0, 0.93, 0.90)),
}
SERI = 'LATIHAN MODEL TKA SMP/MTs 2027  \u00b7  PAKET 2'
T = THEMES['NUMERASI']
SC = 1.0  # skala huruf

def sty(size, lead=None, font='C', color=INK):
    return ParagraphStyle('x', fontName=font, fontSize=size * SC, leading=(lead or size * 1.27) * SC, textColor=color)

def para(c, text, x, y, w, style):
    p = Paragraph(text, style); _, h = p.wrap(w, 2000); p.drawOn(c, x, y - h); return y - h

def para_h(text, w, style):
    p = Paragraph(text, style); _, h = p.wrap(w, 2000); return h

def plain(o):
    if isinstance(o, tuple) and o[0] == 'f': return f'{o[1]}/{o[2]}'
    if isinstance(o, tuple) and o[0] == 'view': return 'gambar'
    o = re.sub(r'<super>(.*?)</super>', r'^\1', o)
    return re.sub('<[^>]+>', '', o).replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&')

# ---------------------------------------------------------------- primitives
def frac(c, x, y, n, d, size=13):
    size *= SC
    wn = pdfmetrics.stringWidth(str(n), 'CB', size); wd = pdfmetrics.stringWidth(str(d), 'CB', size)
    w = max(wn, wd) + 4
    c.setFillColor(INK); c.setStrokeColor(INK); c.setFont('CB', size)
    c.drawCentredString(x + w / 2, y + 3, str(n))
    c.setLineWidth(0.9); c.line(x, y, x + w, y)
    c.drawCentredString(x + w / 2, y - size + 1, str(d))
    return w

def frac_w(n, d, size=13):
    size *= SC
    return max(pdfmetrics.stringWidth(str(n), 'CB', size), pdfmetrics.stringWidth(str(d), 'CB', size)) + 4

def badge(c, x, y, n, color):
    r = 10.5 * SC
    c.setFillColor(color); c.circle(x + r, y - r, r, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('CB', 12.5 * SC); c.drawCentredString(x + r, y - r - 4.3 * SC, str(n))
    c.setFillColor(INK)

def pie_draw(c, cx, cy, r, parts, shaded, fill=None):
    fill = fill or T['mid']
    step = 360 / parts
    c.setStrokeColor(INK); c.setLineWidth(1.2)
    for i in range(parts):
        start = 90 - (i + 1) * step
        p = c.beginPath(); p.moveTo(cx, cy); p.arcTo(cx - r, cy - r, cx + r, cy + r, start, step); p.close()
        if i < shaded:
            c.setFillColor(fill); c.drawPath(p, stroke=1, fill=1)
        else:
            c.setFillColor(white); c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(INK)

def lbl(c, x, y, s, size=10.5, font='C', center=True, color=INK):
    c.setFillColor(color); c.setFont(font, size)
    (c.drawCentredString if center else c.drawString)(x, y, s); c.setFillColor(INK)

# isometric/cabinet cube helpers
def cube_pts(x0, y0, z0, s, dx=0.5, dy=0.35):
    def P(x, y, z): return (x0 + (x + y * dx) * s, y0 + (z + y * dy) * s)
    return P

def draw_unit(c, P, x, y, z, fill_front, fill_top, fill_side):
    c.setStrokeColor(INK); c.setLineWidth(1)
    def poly(pts, col):
        p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.setFillColor(col); c.drawPath(p, stroke=1, fill=1)
    poly([P(x, y, z), P(x + 1, y, z), P(x + 1, y, z + 1), P(x, y, z + 1)], fill_front)
    poly([P(x, y, z + 1), P(x + 1, y, z + 1), P(x + 1, y + 1, z + 1), P(x, y + 1, z + 1)], fill_top)
    poly([P(x + 1, y, z), P(x + 1, y + 1, z), P(x + 1, y + 1, z + 1), P(x + 1, y, z + 1)], fill_side)

def shade(col, k):
    return Color(col.red * k, col.green * k, col.blue * k)

# ---------------------------------------------------------------- figures
def fig_size(f):
    k = f[0]
    if k == 'pie': return (2 * f[3] + 6, 2 * f[3] + 6)
    if k == 'cake': return (f[2] * 30 + 4, f[1] * 18 + 18)
    if k == 'picto': return (None, 26 + 21 * len(f[1]))
    if k == 'righttri': return (180, 132)
    if k == 'ladder': return (160, 140)
    if k == 'coord': return (150, 150)
    if k == 'piechart': return (300, 132)
    if k == 'parallel': return (200, 130)
    return {'pies3': (None, 96), 'grid100': (112, 112), 'rect': (178, 106), 'tri': (170, 112), 'lshape': (190, 140),
            'cube': (130, 122), 'box': (178, 118), 'stack': (160, 118)}[k]

def fig_draw(c, f, x, ytop, w):
    k = f[0]
    if k == 'pie':
        r = f[3]; pie_draw(c, x + r + 3, ytop - r - 3, r, f[1], f[2])
    elif k == 'cake':
        rows, cols = f[1], f[2]; cw, ch = 30, 18
        c.setStrokeColor(INK); c.setLineWidth(1.1)
        for r in range(rows):
            for q in range(cols):
                c.setFillColor(T['acc_t']); c.rect(x + 2 + q * cw, ytop - (r + 1) * ch, cw, ch, stroke=1, fill=1)
        lbl(c, x + 2 + cols * cw / 2, ytop - rows * ch - 13, 'kue lapis, 12 potong', 9.5, 'CI', color=MUTED)
    elif k == 'pies3':
        items = f[1]; n = len(items); r = 30
        for i, (parts, sh, name) in enumerate(items):
            cx = x + w * (i + 0.5) / n
            pie_draw(c, cx, ytop - r - 4, r, parts, sh)
            lbl(c, cx, ytop - 2 * r - 20, name, 11)
    elif k == 'grid100':
        n = f[1]; s = 10.6
        c.setLineWidth(0.5); c.setStrokeColor(INK)
        for i in range(100):
            r, q = divmod(i, 10)
            c.setFillColor(T['mid'] if i < n else white)
            c.rect(x + 3 + q * s, ytop - 3 - (r + 1) * s, s, s, stroke=1, fill=1)
        c.setLineWidth(1.3); c.setFillColor(INK); c.rect(x + 3, ytop - 3 - 10 * s, 10 * s, 10 * s, stroke=1, fill=0)
    elif k == 'rect':
        rw, rh = 130, 74; x0 = x + 26; y0 = ytop - 14 - rh
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(Color(0.86, 0.95, 0.84))
        c.rect(x0, y0, rw, rh, stroke=1, fill=1)
        lbl(c, x0 + rw / 2, y0 - 14, f[1], 11, 'CB')
        c.setFillColor(INK); c.setFont('CB', 11); c.drawRightString(x0 - 4, y0 + rh / 2 - 4, f[2])
        lbl(c, x0 + rw / 2, y0 + rh / 2 - 4, 'kebun', 10, 'CI', color=MUTED)
    elif k == 'tri':
        bw, th = 130, 80; x0 = x + 18; y0 = ytop - 12 - th
        p = c.beginPath(); p.moveTo(x0, y0); p.lineTo(x0 + bw, y0); p.lineTo(x0 + 40, y0 + th); p.close()
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(T['acc_t']); c.drawPath(p, stroke=1, fill=1)
        c.setDash(3, 2); c.setLineWidth(1); c.line(x0 + 40, y0, x0 + 40, y0 + th); c.setDash()
        c.rect(x0 + 40, y0, 7, 7, stroke=1, fill=0)
        lbl(c, x0 + bw / 2, y0 - 14, f[1], 11, 'CB'); c.setFont('CB', 11); c.drawString(x0 + 45, y0 + th / 2, f[2])
    elif k == 'lshape':
        s = 12; x0 = x + 22; y0 = ytop - 14 - 8 * s
        pts = [(0, 0), (10, 0), (10, 5), (6, 5), (6, 8), (0, 8)]
        p = c.beginPath(); p.moveTo(x0 + pts[0][0] * s, y0 + pts[0][1] * s)
        for a, b in pts[1:]: p.lineTo(x0 + a * s, y0 + b * s)
        p.close(); c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(T['tint']); c.drawPath(p, stroke=1, fill=1)
        c.setFont('CB', 10.5); c.setFillColor(INK)
        c.drawCentredString(x0 + 5 * s, y0 - 13, '10 cm'); c.drawRightString(x0 - 4, y0 + 4 * s - 3, '8 cm')
        c.drawCentredString(x0 + 3 * s, y0 + 8 * s + 4, '6 cm'); c.drawString(x0 + 10 * s + 4, y0 + 2.5 * s - 3, '5 cm')
        c.drawString(x0 + 6 * s + 4, y0 + 7.1 * s - 3, '3 cm'); c.drawCentredString(x0 + 8.2 * s, y0 + 5 * s + 4, '4 cm')
    elif k == 'cube':
        s = 70; P = cube_pts(x + 14, ytop - 112, 0, s)
        draw_unit(c, P, 0, 0, 0, T['tint'], T['mid'], shade(T['mid'], 0.85))
        lbl(c, x + 14 + s / 2, ytop - 112 - 13, f[1], 11, 'CB')
    elif k == 'box':
        sx, sy, sz = 96, 0.55, 46  # panjang, kedalaman, tinggi
        x0, y0 = x + 22, ytop - 104
        def P(a, b, h): return (x0 + a * sx + b * 0.5 * 64, y0 + h * sz + b * 0.38 * 64)
        c.setStrokeColor(INK); c.setLineWidth(1.2)
        def poly(pts, col):
            p = c.beginPath(); p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            p.close(); c.setFillColor(col); c.drawPath(p, stroke=1, fill=1)
        poly([P(0, 0, 0), P(1, 0, 0), P(1, 0, 1), P(0, 0, 1)], T['tint'])
        poly([P(0, 0, 1), P(1, 0, 1), P(1, 1, 1), P(0, 1, 1)], T['mid'])
        poly([P(1, 0, 0), P(1, 1, 0), P(1, 1, 1), P(1, 0, 1)], shade(T['mid'], 0.85))
        c.setFont('CB', 10.5); c.setFillColor(INK)
        c.drawCentredString(x0 + sx / 2, y0 - 13, f[1])
        a = P(1, 0.5, 0); c.drawString(a[0] + 6, a[1] - 6, f[2])
        c.drawRightString(x0 - 4, y0 + sz / 2 - 3, f[3])
    elif k == 'stack':
        pos = f[1]; s = 28
        P = cube_pts(x + 12, ytop - 100, 0, s)
        for (a, b, h) in sorted(pos, key=lambda t: (-t[1], t[2], t[0])):
            draw_unit(c, P, a, b, h, Color(0.99, 0.88, 0.55), Color(1.0, 0.95, 0.78), Color(0.93, 0.76, 0.35))
        if len(f) > 2:
            c.setStrokeColor(T['main']); c.setFillColor(T['main']); c.setLineWidth(1.5)
            ax = x + 12 + 1.5 * s; c.line(ax, ytop - 116, ax, ytop - 104)
            p = c.beginPath(); p.moveTo(ax - 4, ytop - 104); p.lineTo(ax + 4, ytop - 104); p.lineTo(ax, ytop - 98); p.close(); c.drawPath(p, stroke=0, fill=1)
            c.setFont('CB', 10); c.drawString(ax + 6, ytop - 116, f[2]); c.setFillColor(INK)
    elif k == 'righttri':
        bw, th = 136, 102; x0 = x + 34; y0 = ytop - 12 - th
        p = c.beginPath(); p.moveTo(x0, y0); p.lineTo(x0 + bw, y0); p.lineTo(x0, y0 + th); p.close()
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(T['tint']); c.drawPath(p, stroke=1, fill=1)
        c.setLineWidth(1); c.rect(x0, y0, 9, 9, stroke=1, fill=0)
        c.setFillColor(INK); c.setFont('CB', 11)
        c.drawCentredString(x0 + bw / 2, y0 - 14, f[1]); c.drawRightString(x0 - 5, y0 + th / 2 - 4, f[2])
        c.drawString(x0 + bw / 2 + 6, y0 + th / 2 + 2, f[3])
    elif k == 'ladder':
        x0 = x + 14; y0 = ytop - 118; gw = 112; wh = 104
        c.setStrokeColor(INK); c.setLineWidth(1.4); c.line(x0, y0, x0 + gw + 20, y0)
        c.setFillColor(Color(0.85, 0.82, 0.78)); c.rect(x0 + gw, y0, 16, wh + 8, stroke=1, fill=1)
        fx = x0 + gw - 46  # kaki tangga
        c.setStrokeColor(Color(0.55, 0.33, 0.12)); c.setLineWidth(3); c.line(fx, y0, x0 + gw, y0 + wh)
        c.setLineWidth(1.2)
        for t in (0.2, 0.4, 0.6, 0.8):
            ax, ay = fx + 46 * t, y0 + wh * t
            c.line(ax - 4, ay + 1, ax + 4, ay - 1)
        c.setStrokeColor(INK); c.setLineWidth(1); c.rect(x0 + gw - 8, y0, 8, 8, stroke=1, fill=0)
        c.setFillColor(INK); c.setFont('CB', 11)
        c.drawCentredString(fx + 23, y0 - 13, '5 m'); c.drawRightString(fx + 18, y0 + wh / 2, '13 m')
        c.drawString(x0 + gw + 20, y0 + wh / 2, '?')
    elif k == 'coord':
        a, b = f[1], f[2]; s = 20; ox = x + 30; oy = ytop - 130
        c.setStrokeColor(LINE); c.setLineWidth(0.5)
        for i in range(-1, 6):
            c.line(ox + i * s, oy - s, ox + i * s, oy + 5 * s); c.line(ox - s, oy + i * s, ox + 5 * s, oy + i * s)
        c.setStrokeColor(INK); c.setLineWidth(1.1)
        c.line(ox - s, oy, ox + 5 * s + 6, oy); c.line(ox, oy - s, ox, oy + 5 * s + 6)
        c.setFont('CI', 10); c.setFillColor(INK)
        c.drawString(ox + 5 * s + 6, oy - 11, 'x'); c.drawString(ox + 4, oy + 5 * s + 2, 'y')
        c.setFont('C', 9)
        for i in range(1, 5):
            c.drawCentredString(ox + i * s, oy - 10, str(i)); c.drawRightString(ox - 3, oy + i * s - 3, str(i))
        c.drawRightString(ox - 3, oy - 10, '0')
        m = (b[1] - a[1]) / (b[0] - a[0]); x1, x2 = -0.4, 2.4
        c.setStrokeColor(T['main']); c.setLineWidth(2)
        c.line(ox + x1 * s, oy + (a[1] + m * (x1 - a[0])) * s, ox + x2 * s, oy + (a[1] + m * (x2 - a[0])) * s)
        c.setFillColor(T['main'])
        for (px, py) in (a, b): c.circle(ox + px * s, oy + py * s, 3, stroke=0, fill=1)
        c.setFont('CB', 12); c.drawString(ox + 1.3 * s + 6, oy + 1.6 * s, 'g'); c.setFillColor(INK)
    elif k == 'piechart':
        data = f[1]; r = 58; cx, cy = x + 62, ytop - 64
        cols = [T['main'], T['acc'], Color(0.36, 0.70, 0.45), Color(0.85, 0.42, 0.45), T['mid']]
        start = 90
        c.setStrokeColor(white); c.setLineWidth(1.5)
        for i, (name, pct) in enumerate(data):
            ext = 360 * pct / 100
            p = c.beginPath(); p.moveTo(cx, cy); p.arcTo(cx - r, cy - r, cx + r, cy + r, start - ext, ext); p.close()
            c.setFillColor(cols[i]); c.drawPath(p, stroke=1, fill=1)
            start -= ext
        c.setStrokeColor(INK); c.setLineWidth(1); c.circle(cx, cy, r, stroke=1, fill=0)
        lx = cx + r + 14
        for i, (name, pct) in enumerate(data):
            ly = ytop - 22 - i * 22
            c.setFillColor(cols[i]); c.rect(lx, ly, 11, 11, stroke=0, fill=1)
            c.setFillColor(INK); c.setFont('C', 10.5); c.drawString(lx + 16, ly + 1.5, name)
            c.setFont('CB', 10.5); c.drawRightString(x + 290, ly + 1.5, f'{pct}%')
    elif k == 'parallel':
        import math
        x0 = x + 6; gw = 190; yk = ytop - 26; yl = ytop - 106
        c.setStrokeColor(INK); c.setLineWidth(1.4)
        c.line(x0, yk, x0 + gw, yk); c.line(x0, yl, x0 + gw, yl)
        c.setFont('CI', 12); c.setFillColor(INK); c.drawString(x0 + gw - 8, yk + 5, 'k'); c.drawString(x0 + gw - 8, yl + 5, 'l')
        c.setLineWidth(1.1)
        for yy in (yk, yl):  # tanda sejajar
            c.line(x0 + 22, yy - 4, x0 + 27, yy); c.line(x0 + 22, yy + 4, x0 + 27, yy)
        px, qx = x0 + 112, x0 + 88
        ang = math.degrees(math.atan2(yk - yl, px - qx))
        ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        c.setStrokeColor(T['main']); c.setLineWidth(1.6)
        c.line(qx - ux * 22, yl - uy * 22, px + ux * 22, yk + uy * 22)
        c.setStrokeColor(T['acc']); c.setLineWidth(2)
        c.arc(px - 13, yk - 13, px + 13, yk + 13, 180, ang)
        c.arc(qx - 13, yl - 13, qx + 13, yl + 13, 0, ang)
        c.setFillColor(T['main']); c.setFont('CB', 11)
        c.drawRightString(px - 14, yk - 17, f[1]); c.drawString(qx + 15, yl + 9, f[2])
        c.setFillColor(INK)
    elif k == 'picto':
        data, unit = f[1], f[2]; rh = 21
        c.setFont('CB', 10.5); c.setFillColor(INK)
        c.drawString(x, ytop - 12, 'Botol plastik yang terkumpul')
        for i, (day, n) in enumerate(data):
            yy = ytop - 24 - (i + 1) * rh + 5
            c.setFillColor(INK); c.setFont('C', 11); c.drawString(x, yy + 3, day)
            for j in range(n):
                bx = x + 62 + j * 20
                c.setFillColor(T['mid']); c.setStrokeColor(INK); c.setLineWidth(0.8)
                c.roundRect(bx, yy, 10, 14, 2.5, stroke=1, fill=1); c.rect(bx + 3, yy + 14, 4, 3, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont('CI', 10)
        c.drawString(x + 62 + 7 * 20, ytop - 24 - rh + 8, f'1 gambar = {unit} botol')
        c.setFillColor(T['mid']); c.roundRect(x + 62 + 7 * 20 - 14, ytop - 24 - rh + 5, 10, 14, 2.5, stroke=1, fill=1)
        c.setFillColor(INK)

# ---------------------------------------------------------------- options
def opt_width(o, fs):
    if isinstance(o, tuple) and o[0] == 'f': return frac_w(o[1], o[2])
    if isinstance(o, tuple) and o[0] == 'view': return 3 * 15
    return pdfmetrics.stringWidth(plain(o), 'C', fs * SC)

def view_draw(c, x, y, cells):
    s = 15
    c.setStrokeColor(INK); c.setLineWidth(1); c.setFillColor(Color(0.99, 0.88, 0.55))
    for (a, b) in cells: c.rect(x + a * s, y - 26 + b * s, s, s, stroke=1, fill=1)
    c.setFillColor(INK)

def draw_opts(c, q, x, y, w, draw=True):
    fs = 12
    opts = q['opts']; multi = q['t'] == 'mcm'
    has_frac = any(isinstance(o, tuple) and o[0] == 'f' for o in opts)
    has_view = any(isinstance(o, tuple) and o[0] == 'view' for o in opts)
    pre = 22 * SC
    mw = max(opt_width(o, fs) for o in opts) + pre + 14
    n = len(opts)
    if mw * n <= w: cols = n
    elif mw * 3 <= w and n == 5 and not multi: cols = 3
    elif mw * 2 <= w: cols = 2
    else: cols = 1
    if cols == n and n <= 3 and not has_frac: cols = n
    colw = w / cols
    rowh = (34 if has_view else 30 if has_frac else 17.5) * SC
    yy = y - (17 if has_frac else 6) * SC
    if has_view: yy -= 14
    row_y = yy
    used_bottom = yy
    i = 0
    rows_heights = []
    while i < n:
        row = opts[i:i + cols]
        rh = rowh
        if cols == 1:
            rh = max(rowh, para_h(plain(row[0]).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'), w - pre, sty(fs)) + 4 * SC)
        for j, o in enumerate(row):
            ox = x + j * colw
            idx = i + j
            if draw:
                if multi:
                    c.setStrokeColor(T['main']); c.setLineWidth(1.3); c.setFillColor(white)
                    c.roundRect(ox, row_y - (9 if not has_frac else 7) * SC, 12 * SC, 12 * SC, 2, stroke=1, fill=1)
                else:
                    c.setFillColor(T['main']); c.setFont('CB', fs * SC); c.drawString(ox, row_y - 9 * SC if not has_frac else row_y - 5 * SC, 'ABCDE'[idx] + '.')
                c.setFillColor(INK)
                if isinstance(o, tuple) and o[0] == 'f':
                    frac(c, ox + pre, row_y, o[1], o[2])
                elif isinstance(o, tuple) and o[0] == 'view':
                    view_draw(c, ox + pre, row_y + 8, o[1])
                else:
                    para(c, o, ox + pre, row_y + (7 if has_frac else 3) * SC, (colw if cols > 1 else w) - pre - 6, sty(fs))
        row_y -= rh + (2 if cols == 1 else 0)
        i += cols
    return row_y

def draw_tf(c, q, x, y, w, draw=True):
    rows = q['rows']; colw = 50 * SC; rh = 19.5 * SC; fs = 11.2
    ty = y - 4
    texts = [f'{chr(97 + i)}.  {r[0]}' for i, r in enumerate(rows)]
    hs = [max(rh, para_h(t, w - 2 * colw - 12, sty(fs)) + 7 * SC) for t in texts]
    total = rh + sum(hs)
    if not draw: return ty - total
    c.setStrokeColor(LINE); c.setLineWidth(0.8)
    c.setFillColor(T['tint']); c.rect(x, ty - rh, w, rh, stroke=1, fill=1)
    c.setFillColor(T['main']); c.setFont('CB', 11 * SC)
    c.drawString(x + 8, ty - rh + 6 * SC, 'Pernyataan')
    c.drawCentredString(x + w - 1.5 * colw, ty - rh + 6 * SC, 'Benar'); c.drawCentredString(x + w - 0.5 * colw, ty - rh + 6 * SC, 'Salah')
    yy = ty - rh
    for t, h in zip(texts, hs):
        c.setFillColor(white); c.setStrokeColor(LINE); c.rect(x, yy - h, w, h, stroke=1, fill=0)
        para(c, t, x + 8, yy - 3.5 * SC, w - 2 * colw - 12, sty(fs))
        for j in range(2):
            c.setStrokeColor(T['main']); c.setLineWidth(1.2)
            c.roundRect(x + w - colw * (2 - j) + colw / 2 - 6 * SC, yy - h / 2 - 6 * SC, 12 * SC, 12 * SC, 2, stroke=1, fill=0)
        yy -= h
    c.setStrokeColor(LINE); c.line(x + w - 2 * colw, ty, x + w - 2 * colw, yy); c.line(x + w - colw, ty, x + w - colw, yy)
    return yy

def draw_q(c, q, n, x, y, w, draw=True):
    """menggambar satu soal; return y bawah"""
    if draw: badge(c, x, y, n, T['main'])
    TX = x + 28; TW = w - 28
    fig = q.get('fig'); fw = fh = 0; right = False
    if fig:
        fw, fh = fig_size(fig)
        right = fw is not None and fig[0] not in ('pies3', 'picto')
    qw = TW - fw - 12 if right else TW
    st = sty(12)
    if draw: yy = para(c, q['q'], TX, y, qw, st)
    else: yy = y - para_h(q['q'], qw, st)
    if fig and not right:
        if draw: fig_draw(c, fig, TX, yy - 6, TW)
        yy -= fh + 6
    if q['t'] in ('mc', 'mcm'):
        yy = draw_opts(c, q, TX, yy, qw, draw)
    else:
        yy = draw_tf(c, q, TX, yy, TW, draw)
    if right:
        fy = y - 2
        if draw: fig_draw(c, fig, x + w - fw, fy, fw)
        yy = min(yy, fy - fh)
    return yy

# ---------------------------------------------------------------- intro blocks
def passage_block(c, title, paras, x, y, w, draw=True, puisi=False):
    pad = 10
    st = sty(11.2, 14.6)
    if puisi:
        st = sty(11.6, 15.4); pin = w * 0.30
        hs = [para_h(p, w - pin - pad, st) for p in paras]
        th = 18 * SC
        h = pad + th + 4 + sum(hs) + 9 * (len(paras) - 1) + pad
        if not draw: return y - h
        c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1)
        c.roundRect(x, y - h, w, h, 7, stroke=1, fill=1)
        c.setFillColor(T['main']); c.rect(x, y - h, 4, h, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont('CB', 13 * SC); c.drawCentredString(x + w / 2, y - pad - 12 * SC, title)
        yy = y - pad - th - 4
        for p in paras:
            yy = para(c, p, x + pin, yy, w - pin - pad, st) - 9
        return y - h
    body = ''.join(f'<para firstLineIndent="14">{p}</para>' for p in paras)
    hs = [para_h(p, w - 2 * pad, ParagraphStyle('p', parent=st, firstLineIndent=14)) for p in paras]
    th = 18 * SC
    h = pad + th + sum(hs) + 3 * (len(paras) - 1) + pad
    if not draw: return y - h
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1)
    c.roundRect(x, y - h, w, h, 7, stroke=1, fill=1)
    c.setFillColor(T['main']); c.rect(x, y - h, 4, h, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont('CB', 13 * SC); c.drawCentredString(x + w / 2, y - pad - 12 * SC, title)
    yy = y - pad - th
    for p in paras:
        yy = para(c, p, x + pad + 4, yy, w - 2 * pad - 4, ParagraphStyle('p', parent=st, firstLineIndent=14)) - 3
    return y - h

def bar_block(c, title, data, step, top, x, y, w, draw=True, ylab='Banyak buku'):
    h = 170
    if not draw: return y - h
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.roundRect(x, y - h, w, h, 7, stroke=1, fill=1)
    c.setFillColor(INK); c.setFont('CB', 12); c.drawCentredString(x + w / 2, y - 18, title)
    gx, gy, gw, gh = x + 70, y - h + 30, w - 110, h - 62
    c.setFont('C', 10)
    for v in range(0, top + 1, step):
        yy = gy + gh * v / top
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(gx, yy, gx + gw, yy)
        c.setFillColor(MUTED); c.drawRightString(gx - 6, yy - 3, str(v))
    c.saveState(); c.translate(x + 22, gy + gh / 2); c.rotate(90); c.setFillColor(MUTED); c.setFont('C', 10)
    c.drawCentredString(0, 0, ylab); c.restoreState()
    bw = gw / len(data)
    for i, (name, v) in enumerate(data):
        bx = gx + i * bw + bw * 0.22
        c.setFillColor(T['main'] if i % 2 == 0 else T['mid']); c.setStrokeColor(T['main'])
        c.rect(bx, gy, bw * 0.56, gh * v / top, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont('C', 10.5); c.drawCentredString(bx + bw * 0.28, gy - 14, name)
    c.setStrokeColor(INK); c.setLineWidth(1); c.line(gx, gy, gx + gw, gy); c.line(gx, gy, gx, gy + gh)
    return y - h

def table_block(c, title, head, rows, x, y, w, note=None, draw=True, colw=None):
    rh = 18 * SC
    nh = para_h(note, w - 20, sty(10.5)) + 8 if note else 0
    h = 26 * SC + rh * (len(rows) + 1) + nh + 10
    if not draw: return y - h
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.roundRect(x, y - h, w, h, 7, stroke=1, fill=1)
    c.setFillColor(INK); c.setFont('CB', 12.5 * SC); c.drawCentredString(x + w / 2, y - 17 * SC, title)
    tx, tw = x + 12, w - 24
    ncol = len(head)
    colw = colw or [tw / ncol] * ncol
    ty = y - 26 * SC
    c.setFillColor(T['main']); c.rect(tx, ty - rh, tw, rh, stroke=0, fill=1)
    cx = tx
    c.setFillColor(white); c.setFont('CB', 11 * SC)
    for k, hd in enumerate(head):
        c.drawString(cx + 6, ty - rh + 5 * SC, hd); cx += colw[k]
    for i, r in enumerate(rows):
        yy = ty - rh * (i + 2)
        c.setFillColor(white if i % 2 == 0 else Color(0.97, 0.97, 0.98)); c.setStrokeColor(LINE); c.setLineWidth(0.5)
        c.rect(tx, yy, tw, rh, stroke=1, fill=1)
        cx = tx; c.setFillColor(INK); c.setFont('C', 11 * SC)
        for k, cell in enumerate(r):
            c.drawString(cx + 6, yy + 5 * SC, str(cell)); cx += colw[k]
    if note:
        para(c, note, tx, ty - rh * (len(rows) + 1) - 5, tw, sty(10.5))
    return y - h

def line_block(c, title, data, step, top, ylab, x, y, w, draw=True):
    h = 176
    if not draw: return y - h
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.roundRect(x, y - h, w, h, 7, stroke=1, fill=1)
    c.setFillColor(INK); c.setFont('CB', 12); c.drawCentredString(x + w / 2, y - 18, title)
    gx, gy, gw, gh = x + 70, y - h + 30, w - 110, h - 62
    c.setFont('C', 10)
    for v in range(0, top + 1, step):
        yy = gy + gh * v / top
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(gx, yy, gx + gw, yy)
        c.setFillColor(MUTED); c.drawRightString(gx - 6, yy - 3, str(v))
    c.saveState(); c.translate(x + 22, gy + gh / 2); c.rotate(90); c.setFillColor(MUTED); c.setFont('C', 10)
    c.drawCentredString(0, 0, ylab); c.restoreState()
    bw = gw / len(data)
    pts = [(gx + (i + 0.5) * bw, gy + gh * v / top) for i, (_, v) in enumerate(data)]
    c.setStrokeColor(T['main']); c.setLineWidth(2.2)
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    c.drawPath(p, stroke=1, fill=0)
    for (px, py), (name, v) in zip(pts, data):
        c.setFillColor(white); c.setStrokeColor(T['main']); c.setLineWidth(1.6); c.circle(px, py, 4, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont('C', 10.5); c.drawCentredString(px, gy - 14, name)
    c.setStrokeColor(INK); c.setLineWidth(1); c.line(gx, gy, gx + gw, gy); c.line(gx, gy, gx, gy + gh)
    return y - h

def poster_block(c, P, x, y, w, draw=True):
    rh = 18 * SC
    h = 64 * SC + 2 * 15 * SC + rh * (len(P['rows']) + 1) + para_h(P['note'], w - 40, sty(10.8)) + 26
    if not draw: return y - h
    band = Color(*P.get('band', (0.85, 0.12, 0.15)))
    c.setFillColor(Color(1.0, 0.98, 0.94)); c.setStrokeColor(band); c.setLineWidth(2.5)
    c.roundRect(x, y - h, w, h, 9, stroke=1, fill=1)
    # pita merah putih
    c.setFillColor(band); c.rect(x + 1.25, y - 12, w - 2.5, 10.75, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont('CB', 18 * SC); c.drawCentredString(x + w / 2, y - 36 * SC, P['title'])
    c.setFont('C', 12 * SC); c.setFillColor(MUTED); c.drawCentredString(x + w / 2, y - 52 * SC, P['sub'])
    yy = y - 66 * SC
    c.setFillColor(INK); c.setFont('CB', 11.2 * SC)
    for s in P['info']:
        c.drawCentredString(x + w / 2, yy - 4, s); yy -= 15 * SC
    tx, tw = x + 20, w - 40; colw = [tw * k for k in P.get('colw', (0.24, 0.40, 0.36))]
    yy -= 4
    c.setFillColor(band); c.rect(tx, yy - rh, tw, rh, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('CB', 11 * SC)
    cx = tx
    for k, hd in enumerate(P.get('head', ['Pukul', 'Acara', 'Peserta'])): c.drawString(cx + 6, yy - rh + 5 * SC, hd); cx += colw[k]
    for i, r in enumerate(P['rows']):
        ry = yy - rh * (i + 2)
        c.setFillColor(white); c.setStrokeColor(LINE); c.setLineWidth(0.5); c.rect(tx, ry, tw, rh, stroke=1, fill=1)
        cx = tx; c.setFillColor(INK); c.setFont('C', 11 * SC)
        for k, cell in enumerate(r): c.drawString(cx + 6, ry + 5 * SC, cell); cx += colw[k]
    para(c, '<b>' + P['note'] + '</b>', tx, yy - rh * (len(P['rows']) + 1) - 7, tw, sty(10.8))
    return y - h

def pie_block(c, title, data, x, y, w, draw=True):
    h = 170
    if not draw: return y - h
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.roundRect(x, y - h, w, h, 7, stroke=1, fill=1)
    c.setFillColor(INK); c.setFont('CB', 12); c.drawCentredString(x + w / 2, y - 18, title)
    fig_draw(c, ('piechart', data), x + w / 2 - 150, y - 28, 300)
    return y - h

# ---------------------------------------------------------------- page chrome
def top_band(c, sheet, part_label, full):
    t = T
    c.setFillColor(t['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('CB', 10); c.drawString(M, H - 19, SERI)
    c.setFont('C', 10); c.drawRightString(W - M, H - 19, URL)
    if full:
        # badge kode
        bx, by, bw, bh = W - M - 84, H - 92, 84, 52
        c.setFillColor(t['acc']); c.roundRect(bx, by, bw, bh, 8, stroke=0, fill=1)
        c.setFillColor(INK); c.setFont('CB', 9); c.drawCentredString(bx + bw / 2, by + bh - 13, sheet['kind'])
        c.setFont('CB', 24); c.drawCentredString(bx + bw / 2, by + 10, sheet['code'])
        c.setFillColor(INK); c.setFont('CB', 25); c.drawString(M, H - 66, sheet['title'])
        para(c, 'Materi: ' + sheet['materi'], M, H - 74, W - 2 * M - 100, sty(11, 13, color=MUTED))
        y = H - 112
        c.setFillColor(INK); c.setFont('C', 11); c.setStrokeColor(MUTED); c.setLineWidth(0.6)
        for lab, fx, ln in [('Nama', M, 180), ('Kelas', M + 228, 36), ('Tanggal', M + 306, 50)]:
            c.drawString(fx, y, lab); lw = pdfmetrics.stringWidth(lab, 'C', 11)
            c.setDash(1, 2); c.line(fx + lw + 5, y - 2, fx + lw + 5 + ln, y - 2); c.setDash()
        c.setFont('CB', 11); c.drawString(W - M - 100, y, 'Skor:')
        c.setDash(1, 2); c.line(W - M - 68, y - 2, W - M - 34, y - 2); c.setDash(); c.drawString(W - M - 30, y, '/ 10')
        y -= 18
    else:
        c.setFillColor(INK); c.setFont('CB', 15); c.drawString(M, H - 54, f"{sheet['code']}  {sheet['title']}")
        c.setFont('C', 10.5); c.setFillColor(MUTED); c.drawRightString(W - M, H - 54, 'halaman belakang')
        y = H - 66
    # label bagian
    c.setFillColor(t['tint']); c.roundRect(M, y - 22, W - 2 * M, 22, 5, stroke=0, fill=1)
    c.setFillColor(t['main']); c.roundRect(M, y - 22, 150, 22, 5, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('CB', 11); c.drawString(M + 10, y - 15.5, part_label[0])
    c.setFillColor(INK); c.setFont('C', 10.3); c.drawString(M + 160, y - 15.5, part_label[1])
    return y - 32

def footer(c, note):
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, M + 12, W - M, M + 12)
    c.setFont('C', 9); c.setFillColor(MUTED)
    c.drawString(M, M, URL + '  \u00b7  boleh dicetak dan dibagikan, tidak untuk dijual')
    c.drawRightString(W - M, M, note); c.setFillColor(INK)

# ---------------------------------------------------------------- worksheet pages
def build_page(c, sheet, part):
    global SC, T
    T = THEMES[sheet['kind']]
    full = part == 'A'
    label = ('Bagian A \u00b7 Latihan Dasar', 'Soal 1-5. Waktu sekitar 12 menit. Pilih satu jawaban, kecuali ada petunjuk lain.') if full else \
            ('Bagian B \u00b7 Model TKA', 'Soal 6-10. Waktu sekitar 12 menit. Bentuk soal mirip TKA SMP.')
    qs = sheet[part]
    bottom = M + 24
    x, w = M, W - 2 * M

    def layout(draw, gap, sc):
        global SC
        SC = sc
        y = top_band(c if draw else dummy, sheet, label, full) if draw else top_y[full]
        cc = c if draw else dummy
        intro = sheet.get(part + '_intro'); text = sheet.get(part + '_text')
        poster = sheet.get(part + '_poster'); table = sheet.get(part + '_table')
        if intro and intro[0] == 'bar': y = bar_block(cc, intro[1], intro[2], intro[3], intro[4], x, y, w, draw, intro[5]) - gap
        if intro and intro[0] == 'table': y = table_block(cc, intro[1], intro[2], intro[3], x + 90, y, w - 180, draw=draw) - gap
        if intro and intro[0] == 'line': y = line_block(cc, intro[1], intro[2], intro[3], intro[4], intro[5], x + 20, y, w - 40, draw) - gap
        if intro and intro[0] == 'pie': y = pie_block(cc, intro[1], intro[2], x + 20, y, w - 40, draw) - gap
        if text: y = passage_block(cc, text[0], text[1], x, y, w, draw, puisi=len(text) > 2 and text[2] == 'puisi') - gap
        if poster: y = poster_block(cc, poster, x + 30, y, w - 60, draw) - gap
        if table: y = table_block(cc, table['title'], table['head'], table['rows'], x + 20, y, w - 40, note=table['note'], draw=draw,
                                  colw=[(w - 64) * k for k in table.get('colw', [0.2, 0.5, 0.3])]) - gap
        start = 1 if full else 6
        for i, q in enumerate(qs):
            y = draw_q(cc, q, start + i, x, y, w, draw) - gap
        return y

    dummy = canvas.Canvas(io.BytesIO(), pagesize=A4)
    top_y = {True: H - 162, False: H - 98}
    chosen = None
    for sc in (1.0, 0.96, 0.92, 0.88, 0.85):
        yb = layout(False, 0, sc)
        nq = len(qs) + (1 if any(sheet.get(part + k) for k in ('_intro', '_text', '_poster', '_table')) else 0)
        free = yb - bottom
        if free >= 6 * nq:
            gap = min(44, free / nq)
            chosen = (sc, gap); break
    if not chosen:
        print('OVERFLOW', sheet['code'], part, file=sys.stderr); chosen = (0.85, 4)
    layout(True, chosen[1], chosen[0])
    SC = 1.0
    footer(c, f"{sheet['code']} \u00b7 {'halaman depan' if full else 'halaman belakang'}")

# ---------------------------------------------------------------- kunci
def answer_text(q):
    if q['t'] == 'mc':
        o = q['opts'][q['ans']]
        if isinstance(o, tuple) and o[0] == 'view': return 'ABCDE'[q['ans']]
        return 'ABCDE'[q['ans']] + '.  ' + (plain(o) if isinstance(o, tuple) else o)
    if q['t'] == 'mcm':
        return ';  '.join((plain(q['opts'][i]) if isinstance(q['opts'][i], tuple) else q['opts'][i]).rstrip('.') for i in q['ans'])
    return '   '.join(f"{chr(97 + i)}. {'Benar' if r[1] else 'Salah'}" for i, r in enumerate(q['rows']))

def build_kunci(c, sheet):
    global T, SC
    T = THEMES[sheet['kind']]; SC = 1.0
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('CB', 10); c.drawString(M, H - 19, 'KUNCI DAN PEMBAHASAN')
    c.setFont('C', 10); c.drawRightString(W - M, H - 19, URL)
    c.setFillColor(INK); c.setFont('CB', 21); c.drawString(M, H - 62, f"{sheet['code']}  {sheet['title']}")
    c.setFont('C', 10.5); c.setFillColor(MUTED); c.drawString(M, H - 78, 'Untuk guru, orang tua, dan siswa. Setiap soal bernilai 1, skor maksimal 10.')
    y = H - 92
    qs = sheet['A'] + sheet['B']
    sa = ParagraphStyle('a', fontName='C', fontSize=10.6, leading=13.6, textColor=INK)
    for i, q in enumerate(qs):
        if i == 5:
            c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, y + 3, W - M, y + 3); y -= 4
        badge(c, M, y, i + 1, T['main'])
        y2 = para(c, '<b>Jawaban: ' + answer_text(q) + '</b>', M + 28, y - 1, W - 2 * M - 28, ParagraphStyle('b', parent=sa, fontSize=11.2, leading=14))
        y = para(c, q['why'], M + 28, y2 - 1, W - 2 * M - 28, sa) - 7
    if any(q['t'] in ('mcm', 'tf') for q in qs):
        y = para(c, '<i>Soal "centang semua" dan Benar/Salah bernilai 1 hanya jika semua bagian dijawab benar.</i>', M, y, W - 2 * M, ParagraphStyle('n', parent=sa, textColor=MUTED)) - 6
    # tips
    th = para_h('<b>Tips belajar:</b> ' + sheet['tips'], W - 2 * M - 24, sa) + 16
    c.setFillColor(T['acc_t']); c.setStrokeColor(T['acc']); c.setLineWidth(1); c.roundRect(M, y - th, W - 2 * M, th, 6, stroke=1, fill=1)
    para(c, '<b>Tips belajar:</b> ' + sheet['tips'], M + 12, y - 8, W - 2 * M - 24, sa)
    y -= th + 8
    sh = para_h('x', 100, sa) * 2 + 16
    c.setFillColor(T['tint']); c.roundRect(M, y - sh, W - 2 * M, sh, 6, stroke=0, fill=1)
    para(c, '<b>Skor 9-10:</b> siap, lanjut ke lembar berikutnya. <b>Skor 6-8:</b> pelajari pembahasan soal yang salah. <b>Skor 0-5:</b> pelajari lagi materinya, lalu kerjakan lembar ini minggu depan.', M + 12, y - 8, W - 2 * M - 24, sa)
    if y - sh < M + 20: print('KUNCI OVERFLOW', sheet['code'], file=sys.stderr)
    footer(c, f"Kunci {sheet['code']}")

# ---------------------------------------------------------------- cover & pantau
def build_cover(c):
    global T; T = THEMES['NUMERASI']
    c.setFillColor(T['main']); c.rect(0, H - 300, W, 300, stroke=0, fill=1)
    c.setFillColor(THEMES['LITERASI']['main']); c.rect(0, H - 308, W, 8, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('CB', 13); c.drawString(M + 6, H - 60, URL.upper())
    c.setFont('CB', 40); c.drawString(M + 6, H - 130, 'Latihan Model TKA')
    c.drawString(M + 6, H - 176, 'SMP/MTs 2027  \u00b7  Paket 2')
    c.setFont('C', 17); c.drawString(M + 6, H - 214, '10 lembar  \u00b7  100 soal baru  \u00b7  kunci dan pembahasan')
    c.setFont('C', 12.5); c.drawString(M + 6, H - 240, 'Lanjutan paket 1 (M1-B4), dengan soal dan bacaan baru. Kelas 9, siap cetak.')
    c.setFillColor(T['acc']); c.roundRect(W - M - 150, H - 120, 150, 60, 10, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont('CB', 13); c.drawCentredString(W - M - 75, H - 85, 'TKA SMP/MTs')
    c.setFont('C', 11.5); c.drawCentredString(W - M - 75, H - 102, '29 Mar - 1 Apr 2027')
    y = H - 345
    c.setFillColor(INK); c.setFont('CB', 15); c.drawString(M, y, 'Isi paket'); y -= 10
    colx = [M, W / 2 + 6]
    for i, s in enumerate(SHEETS):
        th = THEMES[s['kind']]
        cx = colx[0 if i < 6 else 1]; yy = y - 22 - (i if i < 6 else i - 6) * 40
        c.setFillColor(th['main']); c.roundRect(cx, yy - 12, 38, 26, 5, stroke=0, fill=1)
        c.setFillColor(white); c.setFont('CB', 13); c.drawCentredString(cx + 19, yy - 4, s['code'])
        c.setFillColor(INK); c.setFont('CB', 12); c.drawString(cx + 46, yy + 2, s['title'])
        c.setFont('C', 9.5); c.setFillColor(MUTED)
        m = s['materi'].split(': ', 1)[-1]
        if len(m) > 52: m = m[:50].rsplit(' ', 1)[0] + ' ...'
        c.drawString(cx + 46, yy - 10, m); c.setFillColor(INK)
    y = y - 22 - 6 * 40 + 6
    st = sty(11, 14.5)
    c.setFillColor(Color(0.96, 0.96, 0.97)); bh = 128
    c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Cetak setiap lembar bolak-balik: halaman depan Bagian A (latihan dasar), halaman belakang Bagian B (model TKA).<br/>'
            '2. Kerjakan satu bagian sekitar 12 menit, seperti tempo TKA (30 soal dalam 75 menit).<br/>'
            '3. Cocokkan dengan kunci dan pembahasan di bagian akhir paket, lalu catat skor di lembar pantau nilai.<br/>'
            '4. Bentuk soal mengikuti TKA SMP: pilihan ganda, pilihan ganda kompleks (centang semua yang benar), dan Benar/Salah.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Ini adalah latihan model buatan deswara.id, bukan soal resmi TKA. Materi disusun mengikuti cakupan TKA SMP/MTs: bilangan, aljabar, geometri dan pengukuran, data dan peluang, serta teks informasi dan teks fiksi. Jadwal TKA SMP/MTs 2027 mengikuti pemberitaan informasi Kemendikdasmen; cek pengumuman resmi terbaru.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_pantau(c):
    global T; T = THEMES['NUMERASI']
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('CB', 10); c.drawString(M, H - 19, 'LEMBAR PANTAU NILAI'); c.setFont('C', 10); c.drawRightString(W - M, H - 19, URL)
    c.setFillColor(INK); c.setFont('CB', 22); c.drawString(M, H - 64, 'Pantau Nilai Latihan TKA SMP Paket 2')
    c.setFont('C', 11); c.drawString(M, H - 92, 'Nama'); c.setDash(1, 2); c.line(M + 32, H - 94, M + 250, H - 94)
    c.drawString(M + 280, H - 92, 'Kelas'); c.line(M + 312, H - 94, M + 380, H - 94); c.setDash()
    head = ['Lembar', 'Topik', 'Bagian A', 'Bagian B', 'Total', 'Tanggal']
    tw = W - 2 * M; colw = [52, tw - 52 - 4 * 70, 64, 64, 64, 76]
    colw[1] = tw - sum(colw) + colw[1]
    rh = 34; y = H - 118
    c.setFillColor(T['main']); c.rect(M, y - 24, tw, 24, stroke=0, fill=1)
    cx = M; c.setFillColor(white); c.setFont('CB', 11)
    for k, h_ in enumerate(head): c.drawString(cx + 7, y - 16, h_); cx += colw[k]
    y -= 24
    for i, s in enumerate(SHEETS):
        th = THEMES[s['kind']]
        c.setFillColor(white if i % 2 == 0 else Color(0.97, 0.97, 0.98)); c.setStrokeColor(LINE); c.setLineWidth(0.6)
        c.rect(M, y - rh, tw, rh, stroke=1, fill=1)
        c.setFillColor(th['main']); c.roundRect(M + 7, y - rh + 8, 36, 18, 4, stroke=0, fill=1)
        c.setFillColor(white); c.setFont('CB', 11); c.drawCentredString(M + 25, y - rh + 13, s['code'])
        c.setFillColor(INK); c.setFont('C', 11.5); c.drawString(M + colw[0] + 7, y - rh + 13, s['title'])
        cx = M + colw[0] + colw[1]
        c.setFont('C', 11); c.setFillColor(MUTED)
        for k, den in enumerate(['/ 5', '/ 5', '/ 10']):
            c.drawRightString(cx + colw[2 + k] - 10, y - rh + 13, den); cx += colw[2 + k]
        c.setFillColor(INK)
        y -= rh
    cx = M
    for k in range(len(colw) - 1):
        cx += colw[k]; c.setStrokeColor(LINE); c.line(cx, H - 118, cx, y)
    y -= 18
    st = sty(11, 14.5)
    c.setFillColor(T['tint']); c.roundRect(M, y - 62, tw, 62, 7, stroke=0, fill=1)
    para(c, '<b>Membaca hasil:</b> total 9-10 berarti materi sudah dikuasai. Total 6-8, ulangi soal yang salah. Total 0-5, pelajari lagi materinya dan kerjakan ulang lembar itu minggu berikutnya. Fokuskan latihan pada lembar dengan nilai terendah.', M + 12, y - 9, tw - 24, st)
    y -= 80
    c.setFillColor(THEMES['NUMERASI']['acc_t']); c.setStrokeColor(THEMES['NUMERASI']['acc']); c.roundRect(M, y - 58, tw, 58, 7, stroke=1, fill=1)
    para(c, '<b>Punya bimbel?</b> Catat nilai latihan semua siswa, kirim laporan perkembangan ke orang tua, dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.', M + 12, y - 10, tw - 24, st)
    footer(c, 'Pantau nilai')

# ---------------------------------------------------------------- main
def make(path, parts):
    c = canvas.Canvas(path, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle('Latihan Model TKA SMP/MTs 2027 Paket 2 - deswara.id')
    for p in parts:
        p(c); c.showPage()
    c.save()

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    pages = [build_cover]
    for s in SHEETS:
        pages += [lambda c, s=s: build_page(c, s, 'A'), lambda c, s=s: build_page(c, s, 'B')]
    pages += [lambda c, s=s: build_kunci(c, s) for s in SHEETS]
    pages += [build_pantau]
    make(os.path.join(out, 'Latihan-Model-TKA-SMP-2027-Paket-2-lengkap.pdf'), pages)
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(',', '').replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_page(c, s, 'A'), lambda c, s=s: build_page(c, s, 'B'), lambda c, s=s: build_kunci(c, s)])
    make(os.path.join(out, 'Kunci-dan-Pembahasan.pdf'), [lambda c, s=s: build_kunci(c, s) for s in SHEETS])
    make(os.path.join(out, 'Lembar-Pantau-Nilai.pdf'), [build_pantau])
    print('ok')
