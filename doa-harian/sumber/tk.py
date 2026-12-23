# -*- coding: utf-8 -*-
# Kerangka lembar TK/PAUD (kepala dengan Bintangku, judul bagian bernomor, garis putus-putus, wajah perasaan,
# gunting, lembar bintang). Dipakai seri Motorik Halus TK dan Mengenal Emosi.
import math
from blok_umum import *

PEACH = Color(1.0, 0.86, 0.45)

def header_tk(c, sh):
    K.T = K.themes[sh['kind']]
    T = K.T
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, K.series, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    bx, by, bw, bh = W - M - 92, H - 94, 92, 54
    c.setFillColor(T['mid']); c.roundRect(bx, by, bw, bh, 9, stroke=0, fill=1)
    text(c, bx + bw / 2, by + bh - 14, sh['kind'], 9, 'CB', INK, 'c')
    text(c, bx + bw / 2, by + 10, sh['code'], 25, 'CB', INK, 'c')
    text(c, M, H - 68, sh['title'], 27, 'CB')
    text(c, M, H - 86, sh['sub'], 11.5, 'C', MUTED)
    y = H - 116
    for lab, fx, ln in [('Nama', M, 190), ('Tanggal', M + 240, 70)]:
        text(c, fx, y, lab, 11.5); lw = pdfmetrics.stringWidth(lab, 'C', 11.5)
        dotline(c, fx + lw + 5, fx + lw + 5 + ln, y - 2)
    text(c, W - M - 112, y, 'Bintangku', 11.5, 'CB')
    for k in range(3):
        star(c, W - M - 48 + k * 20, y + 3.5, 8, None)
    return y - 16

def star(c, cx, cy, r, fill=None, col=None, lw=1):
    c.saveState(); c.setStrokeColor(col or Color(0.85, 0.65, 0.1)); c.setLineWidth(lw)
    p = c.beginPath(); pts = star_pts(cx, cy, r, r * 0.42)
    p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close()
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p, stroke=1, fill=1 if fill is not None else 0); c.restoreState()

def sub(c, y, msg, num, x=None, w=None):
    """judul bagian bernomor; kembali ke y di bawahnya"""
    x = M if x is None else x; w = w or W - 2 * M
    c.setFillColor(K.T['main']); c.circle(x + 11, y - 7, 11, stroke=0, fill=1)
    text(c, x + 11, y - 12, str(num), 13, 'CB', white, 'c')
    return para(c, msg, x + 30, y + 2, w - 30, sty(13, 16.5, 'CB')) - 8

def dashed_path(c, pts, width=2.6, color=None, gap=6, start=True, close=False, dash=None):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    c.saveState(); c.setLineCap(1); c.setLineJoin(1); c.setStrokeColor(color or TRACE); c.setLineWidth(width)
    if dash: c.setDash(*dash)
    else: c.setDash(0.1, gap)
    c.drawPath(p, stroke=1, fill=0); c.restoreState()
    if start:
        c.setFillColor(START); c.circle(pts[0][0], pts[0][1], 3.4, stroke=0, fill=1)

def solid_path(c, pts, width=1.6, color=INK, close=False, fill=None):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if close: p.close()
    c.saveState(); c.setLineCap(1); c.setLineJoin(1); c.setStrokeColor(color); c.setLineWidth(width)
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p, stroke=1, fill=1 if fill is not None else 0); c.restoreState()

def arc_pts(cx, cy, rx, ry, a0, a1, n=48):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n; a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; cc = 3 * (1 - t) * t * t; d = t ** 3
        out.append((a * p0[0] + b * p1[0] + cc * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + cc * p2[1] + d * p3[1]))
    return out

def dot(c, x, y, r=4.2, col=None):
    c.setFillColor(col or INK); c.circle(x, y, r, stroke=0, fill=1)

def tickbox(c, x, y, s=18, col=None):
    c.setFillColor(white); c.setStrokeColor(col or K.T['main']); c.setLineWidth(1.3); c.roundRect(x, y, s, s, 3, stroke=1, fill=1)

def gunting(c, cx, cy, s, col=None, rot=0):
    u = s / 2.0
    c.saveState(); c.translate(cx, cy); c.rotate(rot); c.setLineCap(1)
    c.setStrokeColor(Color(0.45, 0.47, 0.52)); c.setLineWidth(s / 11)
    c.line(-0.35 * u, 0.25 * u, 0.95 * u, -0.1 * u); c.line(-0.35 * u, -0.25 * u, 0.95 * u, 0.1 * u)
    c.setStrokeColor(col or RED); c.setLineWidth(s / 12); c.setFillColor(white)
    c.circle(-0.6 * u, 0.33 * u, 0.25 * u, stroke=1, fill=1); c.circle(-0.6 * u, -0.33 * u, 0.25 * u, stroke=1, fill=1)
    c.setFillColor(INK); c.circle(0.2 * u, 0, 0.06 * u, stroke=0, fill=1)
    c.restoreState()

MOODS = ('senang', 'sedih', 'marah', 'takut', 'kaget', 'malu')

def face(c, cx, cy, r, mood, mouth=True, brows=True, fill=None):
    """wajah perasaan. mood: senang, sedih, marah, takut, kaget, malu, kosong (tanpa mulut dan alis), tenang"""
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(max(1, r / 18)); c.setLineCap(1); c.setLineJoin(1)
    base = fill or (Color(1.0, 0.72, 0.55) if mood == 'marah' else PEACH)
    c.setFillColor(base); c.circle(cx, cy, r, stroke=1, fill=1)
    ex, ey, er = 0.36 * r, 0.16 * r, 0.09 * r
    thick = max(1.4, r / 12)
    def eyes_dot(scale=1.0, dy=0):
        c.setFillColor(INK)
        for sgn in (-1, 1): c.circle(cx + sgn * ex, cy + ey + dy, er * scale, stroke=0, fill=1)
    def cheeks(col=Color(1.0, 0.62, 0.62), k=0.1):
        c.setFillColor(col)
        for sgn in (-1, 1): c.circle(cx + sgn * 0.6 * r, cy - 0.15 * r, k * r, stroke=0, fill=1)
    if mood == 'senang':
        eyes_dot()
        if mouth: c.setLineWidth(thick); c.arc(cx - 0.46 * r, cy - 0.6 * r, cx + 0.46 * r, cy + 0.08 * r, 200, 140)
        cheeks()
    elif mood == 'tenang':
        c.setLineWidth(thick)
        for sgn in (-1, 1): c.arc(cx + sgn * ex - 0.13 * r, cy + ey - 0.12 * r, cx + sgn * ex + 0.13 * r, cy + ey + 0.08 * r, 200, 140)
        if mouth: c.arc(cx - 0.3 * r, cy - 0.5 * r, cx + 0.3 * r, cy - 0.1 * r, 210, 120)
        cheeks(k=0.08)
    elif mood == 'sedih':
        eyes_dot()
        c.setLineWidth(thick)
        if mouth: c.arc(cx - 0.34 * r, cy - 0.72 * r, cx + 0.34 * r, cy - 0.28 * r, 20, 140)
        if brows:
            for sgn in (-1, 1): c.line(cx + sgn * 0.2 * r, cy + 0.46 * r, cx + sgn * 0.5 * r, cy + 0.36 * r)
        c.setLineWidth(max(1, r / 18)); teardrop(c, cx - ex, cy + 0.02 * r, cy - 0.32 * r, 0.09 * r, LBLUE)
    elif mood == 'marah':
        eyes_dot()
        c.setLineWidth(max(1.6, r / 10))
        if brows:
            for sgn in (-1, 1): c.line(cx + sgn * 0.14 * r, cy + 0.32 * r, cx + sgn * 0.52 * r, cy + 0.46 * r)
        if mouth:
            c.setLineWidth(thick); c.arc(cx - 0.3 * r, cy - 0.62 * r, cx + 0.3 * r, cy - 0.3 * r, 20, 140)
    elif mood == 'takut':
        for sgn in (-1, 1):
            c.setFillColor(white); c.circle(cx + sgn * ex, cy + ey, er * 2.0, stroke=1, fill=1)
            c.setFillColor(INK); c.circle(cx + sgn * ex, cy + ey, er * 0.9, stroke=0, fill=1)
            if brows: c.arc(cx + sgn * ex - 0.2 * r, cy + 0.42 * r, cx + sgn * ex + 0.2 * r, cy + 0.62 * r, 20, 140)
        if mouth:
            pts = [(cx - 0.34 * r + k * 0.68 * r / 6, cy - 0.45 * r + (0.07 * r if k % 2 else -0.07 * r)) for k in range(7)]
            c.setLineWidth(thick); p = c.beginPath(); p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            c.drawPath(p, stroke=1, fill=0)
        c.setLineWidth(max(1, r / 18)); teardrop(c, cx + 0.8 * r, cy + 0.62 * r, cy + 0.3 * r, 0.1 * r, LBLUE)
    elif mood == 'kaget':
        for sgn in (-1, 1):
            c.setFillColor(white); c.circle(cx + sgn * ex, cy + ey, er * 2.0, stroke=1, fill=1)
            c.setFillColor(INK); c.circle(cx + sgn * ex, cy + ey, er * 0.95, stroke=0, fill=1)
            if brows: c.setLineWidth(thick); c.arc(cx + sgn * ex - 0.18 * r, cy + 0.5 * r, cx + sgn * ex + 0.18 * r, cy + 0.72 * r, 30, 120)
        c.setLineWidth(max(1, r / 18))
        if mouth: c.setFillColor(Color(0.55, 0.25, 0.25)); c.circle(cx, cy - 0.42 * r, 0.17 * r, stroke=1, fill=1)
    elif mood == 'malu':
        c.setLineWidth(thick)
        for sgn in (-1, 1): c.arc(cx + sgn * ex - 0.13 * r, cy + ey - 0.1 * r, cx + sgn * ex + 0.13 * r, cy + ey + 0.1 * r, 200, 140)
        c.setStrokeColor(Color(0.92, 0.40, 0.45)); c.setLineWidth(max(1, r / 16))
        for sgn in (-1, 1):
            for k in range(3):
                x0 = cx + sgn * (0.48 + k * 0.1) * r
                c.line(x0, cy - 0.26 * r, x0 - 0.06 * r, cy - 0.06 * r)
        c.setStrokeColor(INK)
        if mouth:
            c.setLineWidth(thick)
            pts = [(cx - 0.18 * r + k * 0.36 * r / 12, cy - 0.42 * r + 0.04 * r * math.sin(k * math.pi / 3)) for k in range(13)]
            p = c.beginPath(); p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            c.drawPath(p, stroke=1, fill=0)
    elif mood == 'kosong':
        eyes_dot()
    c.restoreState()

def pill_c(c, cx, cy, s, size=14, w=None, fill=white):
    w = w or pdfmetrics.stringWidth(s, 'CB', size) + 22
    c.setFillColor(fill); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2)
    c.roundRect(cx - w / 2, cy - size * 0.75, w, size * 1.5, size * 0.75, stroke=1, fill=1)
    text(c, cx, cy - size * 0.33, s, size, 'CB', INK, 'c')
    return w

def build_sheet_tk(c, sh):
    y = header_tk(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])

def build_bintang(c, SHEETS, kind, closing, promo):
    K.T = K.themes[kind]
    c.setFillColor(Color(0.85, 0.65, 0.1)); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'LEMBAR BINTANG', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 66, 'Bintangku', 30, 'CB')
    text(c, M, H - 86, 'Selesai satu lembar, warnai satu bintang besar.', 12, 'C', MUTED)
    text(c, M + 290, H - 66, 'Nama', 12); dotline(c, M + 322, W - M, H - 68)
    gap = 12; cw = (W - 2 * M - 4 * gap) / 5; ch = 190
    y = H - 110
    for i, s in enumerate(SHEETS):
        r, q = divmod(i, 5)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        th_ = K.themes[s['kind']]
        c.setFillColor(white); c.setStrokeColor(th_['mid']); c.setLineWidth(1.4); c.roundRect(x, yt - ch, cw, ch, 10, stroke=1, fill=1)
        c.setFillColor(th_['main']); c.roundRect(x + cw / 2 - 24, yt - 30, 48, 22, 6, stroke=0, fill=1)
        text(c, x + cw / 2, yt - 23.5, s['code'], 12, 'CB', white, 'c')
        para(c, s['title'], x + 6, yt - 36, cw - 12, sty(10.5, 12.5, 'CB', INK, 1))
        star(c, x + cw / 2, yt - 112, 38, white, lw=1.6)
        text(c, x + 8, yt - ch + 14, 'Tgl', 9.5, 'C', MUTED)
        dotline(c, x + 26, x + cw - 8, yt - ch + 12)
    y = y - 2 * (ch + gap) - 6
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.roundRect(M, y - 70, W - 2 * M, 70, 8, stroke=0, fill=1)
    star(c, M + 40, y - 35, 24, YELLOW, INK, 1.2)
    para(c, closing, M + 76, y - 18, W - 2 * M - 92, sty(13, 17))
    y -= 86
    c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['mid']); c.roundRect(M, y - 58, W - 2 * M, 58, 7, stroke=1, fill=1)
    para(c, promo, M + 12, y - 10, W - 2 * M - 24, sty(11, 14.5))
    footer(c, 'Lembar bintang')

def build_all_tk(out, SHEETS, name, fname, cover, pages_after=(), extra_files=()):
    """pages_after: daftar (judul berkas, fungsi halaman) setelah kunci; extra_files juga dibuat terpisah"""
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    kt = lambda code: next(s for s in SHEETS if s['code'] == code)['kunci']
    kunci = lambda c: build_kunci(c, SHEETS, kt)
    pages = [cover] + [lambda c, s=s: build_sheet_tk(c, s) for s in SHEETS] + [kunci] + [f for _, f in pages_after]
    make(os.path.join(out, fname + '-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-').replace(',', '').replace('?', '').replace('!', '')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet_tk(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [kunci], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    for fn_, f in pages_after:
        make(os.path.join(out, fn_ + '.pdf'), [f], fn_.replace('-', ' ') + ' - ' + name + ' - deswara.id')
    print('ok')
