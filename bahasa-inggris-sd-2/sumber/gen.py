# -*- coding: utf-8 -*-
# deswara.id/worksheet: Bahasa Inggris SD kelas 4-6 (BI1-BI10), lanjutan seri Kosakata Bahasa Inggris SD kelas 1-3 (E1-E10).
# Bilangan 21-100, hari dan bulan, jam, kegiatan sehari-hari, pekerjaan, tempat di kota, kata depan tempat, cuaca, hobi, dan teks bacaan.
# Perintah dalam bahasa Indonesia, kata bahasa Inggris dicetak biru. Kosakata tidak mengulang 99 kata seri E1-E10.
# Semua kunci dibuat dari data yang sama dengan lembar dan diperiksa cek(). Pakai: python3 gen.py <folder keluaran>
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok_umum import *
import gambar_bi as GB

K.series = 'BAHASA INGGRIS SD KELAS 4-6'
K.themes = {
 'ANGKA DAN WAKTU': dict(main=Color(0.22, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'KEGIATAN':  dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'KOTAKU':    dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'CUACA':     dict(main=Color(0.15, 0.60, 0.70), tint=Color(0.90, 0.97, 0.98), mid=Color(0.62, 0.86, 0.90)),
 'MEMBACA':   dict(main=Color(0.55, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
}
K.T = K.themes['ANGKA DAN WAKTU']
EN = Color(0.12, 0.40, 0.80)
ENH = '#1F66CC'

def en(s): return f'<font color="{ENH}"><b>{s}</b></font>'

# ================================================================ data bahasa
ONES = ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']
TENS = ['', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety']

def num_en(n):
    assert 21 <= n <= 100 or n in (20,)
    if n == 100: return 'one hundred'
    t, o = divmod(n, 10)
    return TENS[t] + ('-' + ONES[o] if o else '')

DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
HOUR_EN = ['twelve', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve']

def time_en(h, m):
    if m == 0: return f"It's {HOUR_EN[h]} o'clock"
    if m == 30: return f"It's half past {HOUR_EN[h]}"
    if m == 15: return f"It's quarter past {HOUR_EN[h]}"
    if m == 45: return f"It's quarter to {HOUR_EN[h % 12 + 1]}"
    raise ValueError

# ================================================================ gambar kecil
def clock(c, cx, cy, r, h=None, m=None):
    c.saveState()
    c.setStrokeColor(INK); c.setLineWidth(1.4); c.setFillColor(white); c.circle(cx, cy, r, stroke=1, fill=1)
    c.setStrokeColor(K.T['main']); c.setLineWidth(2); c.circle(cx, cy, r + 3, stroke=1, fill=0)
    fs = max(7, r * 0.22); c.setLineCap(1)
    for k in range(1, 13):
        a = math.radians(90 - k * 30)
        c.setStrokeColor(INK); c.setLineWidth(1)
        c.line(cx + 0.9 * r * math.cos(a), cy + 0.9 * r * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a))
        text(c, cx + 0.72 * r * math.cos(a), cy + 0.72 * r * math.sin(a) - fs * 0.35, str(k), fs, 'CB', INK, 'c')
    if h is not None:
        am = math.radians(90 - m * 6); ah = math.radians(90 - ((h % 12) + m / 60) * 30)
        c.setStrokeColor(BLUE); c.setLineWidth(max(2, r * 0.05)); c.line(cx, cy, cx + 0.78 * r * math.cos(am), cy + 0.78 * r * math.sin(am))
        c.setStrokeColor(RED); c.setLineWidth(max(3, r * 0.08)); c.line(cx, cy, cx + 0.48 * r * math.cos(ah), cy + 0.48 * r * math.sin(ah))
    c.setFillColor(INK); c.circle(cx, cy, max(2, r * 0.05), stroke=0, fill=1)
    c.restoreState()

def wx(c, kind, cx, cy, s):
    """ikon cuaca"""
    u = s / 2
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1); c.setLineCap(1)
    if kind == 'sunny': icon(c, 'matahari', cx, cy, s)
    elif kind == 'cloudy':
        icon(c, 'matahari', cx + 0.35 * u, cy + 0.3 * u, s * 0.6); icon(c, 'awan', cx - 0.05 * u, cy - 0.12 * u, s * 0.95)
    elif kind in ('rainy', 'stormy'):
        dark = kind == 'stormy'
        for k in range(4):
            x0 = cx - 0.5 * u + k * 0.33 * u
            c.setStrokeColor(BLUE); c.setLineWidth(s / 22); c.line(x0, cy - 0.3 * u, x0 - 0.12 * u, cy - 0.75 * u)
        c.setStrokeColor(INK); c.setLineWidth(1.1)
        blob(c, [(cx - 0.4 * u, cy, 0.32 * u), (cx, cy + 0.2 * u, 0.42 * u), (cx + 0.42 * u, cy, 0.32 * u), (cx, cy - 0.08 * u, 0.32 * u)],
             Color(0.45, 0.48, 0.58) if dark else Color(0.80, 0.84, 0.90))
        if dark:
            poly(c, [(cx + 0.05 * u, cy - 0.15 * u), (cx - 0.22 * u, cy - 0.6 * u), (cx - 0.02 * u, cy - 0.58 * u), (cx - 0.18 * u, cy - 0.98 * u),
                     (cx + 0.25 * u, cy - 0.45 * u), (cx + 0.04 * u, cy - 0.47 * u), (cx + 0.22 * u, cy - 0.15 * u)], YELLOW)
    elif kind == 'windy':
        c.setStrokeColor(Color(0.40, 0.55, 0.75)); c.setLineWidth(s / 18)
        for k, (y0, L) in enumerate([(0.45, 1.3), (0.05, 1.6), (-0.35, 1.1)]):
            x0 = cx - 0.85 * u; x1 = x0 + L * u
            c.line(x0, cy + y0 * u, x1, cy + y0 * u)
            c.arc(x1 - 0.2 * u, cy + y0 * u, x1 + 0.2 * u, cy + y0 * u + 0.4 * u, -90, 250)
        c.restoreState(); c.saveState()
        icon(c, 'daun', cx + 0.6 * u, cy - 0.6 * u, s * 0.35)
    c.restoreState()

def building(c, kind, cx, base, w, h):
    """gedung sederhana dengan tanda; kiri-kanan di tengah cx, alas di base"""
    cols = {'library': Color(0.80, 0.88, 1.0), 'school': Color(1.0, 0.90, 0.75), 'mosque': Color(0.86, 0.95, 0.86), 'bank': Color(0.92, 0.90, 0.98),
            'hospital': Color(1.0, 1.0, 1.0), 'park': None, 'market': Color(1.0, 0.94, 0.80), 'post office': Color(1.0, 0.90, 0.88)}
    x0 = cx - w / 2
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1)
    if kind == 'park':
        c.setFillColor(Color(0.80, 0.93, 0.70)); c.roundRect(x0, base, w, h * 0.35, 4, stroke=1, fill=1)
        for dx in (-0.25, 0.22):
            c.setFillColor(BROWN); c.rect(cx + dx * w - 3, base + h * 0.2, 6, h * 0.3, stroke=1, fill=1)
            c.setFillColor(GREEN); c.circle(cx + dx * w, base + h * 0.62, h * 0.2, stroke=1, fill=1)
        c.restoreState(); return
    if kind == 'mosque':
        c.setFillColor(cols[kind]); c.rect(x0 + w * 0.12, base, w * 0.76, h * 0.55, stroke=1, fill=1)
        c.setFillColor(GREEN); c.arc(cx - w * 0.25, base + h * 0.35, cx + w * 0.25, base + h * 0.95, 0, 180); 
        p = c.beginPath(); p.arc(cx - w * 0.25, base + h * 0.35, cx + w * 0.25, base + h * 0.95, 0, 180); p.close(); c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(cols[kind]); c.rect(x0, base, w * 0.1, h * 0.85, stroke=1, fill=1); c.rect(x0 + w * 0.9, base, w * 0.1, h * 0.85, stroke=1, fill=1)
        c.setFillColor(BROWN); c.rect(cx - w * 0.08, base, w * 0.16, h * 0.28, stroke=1, fill=1)
        c.restoreState(); return
    c.setFillColor(cols[kind]); c.rect(x0, base, w, h * 0.7, stroke=1, fill=1)
    roof = {'library': BLUE, 'school': RED, 'bank': PURPLE, 'hospital': Color(0.85, 0.30, 0.30), 'market': ORANGE, 'post office': Color(0.90, 0.45, 0.20)}[kind]
    if kind == 'market':
        for k in range(6):
            c.setFillColor(roof if k % 2 == 0 else white); c.rect(x0 + k * w / 6, base + h * 0.62, w / 6, h * 0.16, stroke=1, fill=1)
    else:
        poly(c, [(x0 - 4, base + h * 0.7), (x0 + w + 4, base + h * 0.7), (cx, base + h * 0.98)], roof)
    c.setFillColor(BROWN); c.rect(cx - w * 0.09, base, w * 0.18, h * 0.3, stroke=1, fill=1)
    sx, sy = cx, base + h * 0.48
    if kind == 'hospital':
        c.setFillColor(RED); c.rect(sx - 3, sy - 9, 6, 18, stroke=0, fill=1); c.rect(sx - 9, sy - 3, 18, 6, stroke=0, fill=1)
    elif kind == 'library': icon(c, 'buku', sx, sy, 22)
    elif kind == 'school':
        c.setStrokeColor(INK); c.line(cx, base + h * 0.98, cx, base + h * 1.2)
        c.setFillColor(RED); c.rect(cx, base + h * 1.12, 12, 4, stroke=0, fill=1); c.setFillColor(white); c.rect(cx, base + h * 1.08, 12, 4, stroke=0, fill=1)
        for dx in (-0.3, 0.3): c.setFillColor(LBLUE); c.rect(cx + dx * w - 6, sy - 6, 12, 12, stroke=1, fill=1)
    elif kind == 'bank': text(c, sx, sy - 5, 'Rp', 14, 'CB', PURPLE, 'c')
    elif kind == 'market':
        for k, col in enumerate([RED, ORANGE, GREEN]): c.setFillColor(col); c.circle(sx - 12 + k * 12, sy - 2, 4.5, stroke=1, fill=1)
    elif kind == 'post office':
        c.setFillColor(white); c.rect(sx - 10, sy - 7, 20, 14, stroke=1, fill=1); c.line(sx - 10, sy + 7, sx, sy - 1); c.line(sx, sy - 1, sx + 10, sy + 7)
    c.restoreState()

def boxdraw(c, cx, base, w, h, front_only=False, open_top=False):
    d = w * 0.25
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1)
    if not front_only:
        poly(c, [(cx - w / 2, base + h), (cx + w / 2, base + h), (cx + w / 2 + d, base + h + d * 0.6), (cx - w / 2 + d, base + h + d * 0.6)],
             Color(0.55, 0.38, 0.22) if open_top else Color(0.90, 0.72, 0.48))
        poly(c, [(cx + w / 2, base), (cx + w / 2 + d, base + d * 0.6), (cx + w / 2 + d, base + h + d * 0.6), (cx + w / 2, base + h)], Color(0.78, 0.58, 0.36))
    poly(c, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base + h), (cx - w / 2, base + h)], Color(0.86, 0.66, 0.42))
    c.restoreState()

def prep_pic(c, kind, x, y, w, h):
    cx = x + w / 2; base = y + 8; bw = w * 0.42; bh = h * 0.38; cs = h * 0.42
    if kind == 'in':
        boxdraw(c, cx, base, bw, bh, open_top=True)
        GB.art(c, 'kucing', cx + 4, base + bh + cs * 0.12, cs * 0.9)
        boxdraw(c, cx, base, bw, bh, front_only=True)
    elif kind == 'on':
        boxdraw(c, cx, base, bw, bh); GB.art(c, 'kucing', cx + 6, base + bh + cs * 0.55, cs)
    elif kind == 'under':
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1); c.setFillColor(Color(0.72, 0.52, 0.32))
        c.rect(cx - w * 0.38, base + h * 0.55, w * 0.76, 8, stroke=1, fill=1)
        for dx in (-0.34, 0.3): c.rect(cx + dx * w, base, 7, h * 0.55, stroke=1, fill=1)
        c.restoreState()
        GB.art(c, 'kucing', cx, base + cs * 0.48, cs)
    elif kind == 'next to':
        boxdraw(c, cx - w * 0.18, base, bw * 0.85, bh); GB.art(c, 'kucing', cx + w * 0.28, base + cs * 0.48, cs)
    elif kind == 'behind':
        GB.art(c, 'kucing', cx + 4, base + bh * 1.25 + cs * 0.32, cs)
        boxdraw(c, cx, base, bw * 1.15, bh * 1.25)
    elif kind == 'in front of':
        boxdraw(c, cx, base + 14, bw * 1.15, bh * 1.25)
        GB.art(c, 'kucing', cx - 2, base + cs * 0.45, cs)

def hobby_pic(c, kind, cx, cy, s):
    u = s / 2
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.2); c.setLineCap(1)
    if kind == 'reading': icon(c, 'buku', cx, cy, s)
    elif kind == 'swimming':
        c.setStrokeColor(BLUE); c.setLineWidth(s / 14)
        for k in range(3):
            pts = [(cx - u + t * 2 * u, cy - 0.5 * u + k * 0.45 * u + 0.12 * u * math.sin(t * 4 * math.pi)) for t in [i / 30 for i in range(31)]]
            p = c.beginPath(); p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            c.drawPath(p, stroke=1, fill=0)
        c.setStrokeColor(INK); c.setLineWidth(1.2); c.setFillColor(Color(0.98, 0.82, 0.66)); c.circle(cx - 0.2 * u, cy + 0.55 * u, 0.25 * u, stroke=1, fill=1)
        c.setFillColor(RED); c.arc(cx - 0.45 * u, cy + 0.5 * u, cx + 0.05 * u, cy + 0.85 * u, 0, 180)
    elif kind == 'drawing': GB.art(c, 'pensil', cx, cy, s)
    elif kind == 'cycling':
        c.setStrokeColor(INK); c.setLineWidth(s / 22)
        for dx in (-0.5, 0.5): c.circle(cx + dx * u, cy - 0.3 * u, 0.38 * u, stroke=1, fill=0)
        c.setStrokeColor(RED); c.setLineWidth(s / 16)
        c.line(cx - 0.5 * u, cy - 0.3 * u, cx - 0.1 * u, cy + 0.25 * u); c.line(cx - 0.1 * u, cy + 0.25 * u, cx + 0.4 * u, cy + 0.25 * u)
        c.line(cx + 0.4 * u, cy + 0.25 * u, cx + 0.5 * u, cy - 0.3 * u); c.line(cx - 0.5 * u, cy - 0.3 * u, cx + 0.05 * u, cy - 0.3 * u)
        c.line(cx + 0.05 * u, cy - 0.3 * u, cx + 0.4 * u, cy + 0.25 * u); c.line(cx + 0.4 * u, cy + 0.25 * u, cx + 0.35 * u, cy + 0.55 * u)
        c.setStrokeColor(INK); c.line(cx - 0.18 * u, cy + 0.42 * u, cx + 0.02 * u, cy + 0.42 * u); c.line(cx + 0.25 * u, cy + 0.55 * u, cx + 0.48 * u, cy + 0.55 * u)
    elif kind == 'singing':
        c.setFillColor(INK)
        c.ellipse(cx - 0.75 * u, cy - 0.75 * u, cx - 0.2 * u, cy - 0.35 * u, stroke=0, fill=1)
        c.ellipse(cx + 0.2 * u, cy - 0.55 * u, cx + 0.75 * u, cy - 0.15 * u, stroke=0, fill=1)
        c.setLineWidth(s / 18); c.line(cx - 0.22 * u, cy - 0.55 * u, cx - 0.22 * u, cy + 0.75 * u); c.line(cx + 0.73 * u, cy - 0.35 * u, cx + 0.73 * u, cy + 0.95 * u)
        c.setLineWidth(s / 8); c.line(cx - 0.22 * u, cy + 0.7 * u, cx + 0.73 * u, cy + 0.9 * u)
    elif kind == 'cooking':
        c.setFillColor(GRAY); c.roundRect(cx - 0.7 * u, cy - 0.6 * u, 1.4 * u, 0.8 * u, 0.15 * u, stroke=1, fill=1)
        c.rect(cx - 0.8 * u, cy + 0.15 * u, 1.6 * u, 0.12 * u, stroke=1, fill=1)
        c.line(cx - 0.8 * u, cy - 0.1 * u, cx - 1.0 * u, cy - 0.1 * u); c.line(cx + 0.8 * u, cy - 0.1 * u, cx + 1.0 * u, cy - 0.1 * u)
        c.setStrokeColor(GRAY)
        for k in (-0.3, 0.0, 0.3): c.arc(cx + k * u - 0.08 * u, cy + 0.35 * u, cx + k * u + 0.08 * u, cy + 0.75 * u, 90, 180)
    elif kind == 'gardening':
        icon(c, 'bunga', cx - 0.3 * u, cy + 0.1 * u, s * 0.7)
        c.setFillColor(Color(0.60, 0.42, 0.25)); c.rect(cx - 0.9 * u, cy - 0.9 * u, 1.8 * u, 0.3 * u, stroke=1, fill=1)
        c.setStrokeColor(DGREEN); c.setLineWidth(s / 20); c.line(cx + 0.5 * u, cy - 0.6 * u, cx + 0.5 * u, cy - 0.1 * u)
        c.setFillColor(GREEN); c.ellipse(cx + 0.5 * u, cy - 0.15 * u, cx + 0.85 * u, cy + 0.05 * u, stroke=1, fill=1)
    elif kind == 'playing football': icon(c, 'bola', cx, cy, s * 0.85)
    c.restoreState()

# ================================================================ blok khusus
def blk_bank(c, y, b, ybot):
    """kotak kata bahasa Inggris (dibagi dua baris bila tidak muat)"""
    words = b['kata']; size = 12; x0 = M + 92; xmax = W - M - 10; gap = 8
    rows = [[]]; xx = x0
    for w_ in words:
        ww = pdfmetrics.stringWidth(w_, 'CB', size) + 18
        if xx + ww > xmax and rows[-1]: rows.append([]); xx = x0
        rows[-1].append((w_, ww)); xx += ww + gap
    h = 12 + 24 * len(rows)
    c.saveState(); c.setStrokeColor(K.T['main']); c.setDash(4, 3); c.setFillColor(K.T['tint']); c.roundRect(M, y - h, W - 2 * M, h, 8, stroke=1, fill=1); c.restoreState()
    text(c, M + 12, y - h / 2 - 4, b.get('label', 'Kotak kata'), 11, 'CB', K.T['main'])
    for r, row in enumerate(rows):
        xx = x0; cy = y - 6 - 12 - r * 24
        for w_, ww in row:
            c.setFillColor(white); c.setStrokeColor(K.T['mid']); c.roundRect(xx, cy - 9, ww, 18, 9, stroke=1, fill=1)
            text(c, xx + ww / 2, cy - 4, w_, size, 'CB', EN, 'c'); xx += ww + gap
    return y - h - 10

def blk_nomor(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    x = M + 6; rh = 28
    for t in b['items']:
        ww = pdfmetrics.stringWidth(t, 'CB', 12) + 16
        if x + 28 + ww > W - M: x = M + 6; y -= rh
        abox(c, x, y - 22, 22, 20, dashed=True)
        c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['mid']); c.roundRect(x + 26, y - 22, ww, 20, 6, stroke=1, fill=1)
        text(c, x + 26 + ww / 2, y - 16, t, 12, 'CB', EN, 'c'); x += 26 + ww + 12
    return y - rh - 6

def blk_lines_en(c, y, b, ybot):
    """baris: teks (boleh berwarna) lalu titik-titik isian"""
    y = blk_head(c, y, b['judul'], b.get('sub', '')) if b.get('judul') else y
    rh = b.get('rh', 28); ncol = b.get('kolom', 1); cw = (W - 2 * M) / ncol
    for i, (pre, post, _) in enumerate(b['rows']):
        r, q = divmod(i, ncol)
        x = M + q * cw + 6; yy = y - r * rh - 16
        lab = (f'{i + 1}. ' if b.get('nomor', True) else '')
        p = Paragraph(lab + pre, sty(12.5, 15)); pw, ph = p.wrap(cw - 20, 100)
        tw = min(pdfmetrics.stringWidth(lab + strip_tags(pre), 'C', 12.5), cw - 20) + 4
        p.drawOn(c, x, yy - 4)
        bl = b.get('panjang', 100)
        dotline(c, x + tw + 4, x + tw + 4 + bl, yy - 2)
        if post: para(c, post, x + tw + bl + 8, yy + 11, cw - tw - bl - 16, sty(12.5, 15))
    nrow = (len(b['rows']) + ncol - 1) // ncol
    return y - nrow * rh - 6

import re
def strip_tags(s): return re.sub('<[^>]+>', '', s)

def blk_clocks(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    items = b['items']; ncol = b.get('kolom', 3); cw = (W - 2 * M) / ncol; ch = b['tinggi']
    for i, (h, m, show) in enumerate(items):
        r, q = divmod(i, ncol)
        x = M + q * cw; yt = y - r * ch
        rr = min(cw, ch - 40) / 2 - 12
        number_bubble(c, x + 14, yt - 12, 'abcdefghi'[i], r=10, size=12)
        clock(c, x + cw / 2, yt - rr - 10, rr, h if show else None, m if show else None)
        if show: dotline(c, x + 12, x + cw - 12, yt - ch + 14)
        else: text(c, x + cw / 2, yt - ch + 12, time_en(h, m) + '.', 11.5, 'CB', EN, 'c')
    nrow = (len(items) + ncol - 1) // ncol
    return y - nrow * ch - 4

def blk_cards(c, y, b, ybot):
    """kartu bergambar dengan garis isian di bawah gambar"""
    y = blk_head(c, y, b['judul'], b.get('sub', '')) if b.get('judul') else y
    items = b['items']; ncol = b.get('kolom', 4); gap = 8; ch = b['tinggi']
    cw = (W - 2 * M - (ncol - 1) * gap) / ncol
    for i, it in enumerate(items):
        r, q = divmod(i, ncol)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 13, yt - 13, 'abcdefghij'[i], r=9, size=11)
        b['draw'](c, it, x, yt - ch + 26, cw, ch - 30)
        if b.get('label'): para(c, b['label'](it), x + 6, yt - ch + 22, cw - 12, sty(11, 13, 'C', INK, 1))
        else: dotline(c, x + 10, x + cw - 10, yt - ch + 12)
    nrow = (len(items) + ncol - 1) // ncol
    return y - nrow * ch - (nrow - 1) * gap - 10

def blk_teks(c, y, b, ybot):
    h = para_h(b['teks'], W - 2 * M - 28, sty(12.5, 17.5)) + 36
    card(c, M, y - h, W - 2 * M, h, K.T['tint'], K.T['mid'], b.get('judul_teks'))
    para(c, b['teks'], M + 14, y - 26, W - 2 * M - 28, sty(12.5, 17.5))
    if b.get('teks_judul'): text(c, M + 14, y - 16, b['teks_judul'], 13, 'CB', K.T['main'])
    return y - h - 10

def blk_map(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    h = b['tinggi']; card(c, M, y - h, W - 2 * M, h, Color(0.97, 0.97, 0.95), LINE)
    sw = (W - 2 * M - 20) / 4; bw = sw * 0.62; bh = (h - 90) / 2
    road_y = y - h / 2 - 14
    c.setFillColor(Color(0.75, 0.76, 0.80)); c.rect(M + 6, road_y, W - 2 * M - 12, 26, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(2); c.setDash(10, 8); c.line(M + 10, road_y + 13, W - M - 10, road_y + 13); c.setDash()
    for row, names in enumerate(MAP):
        for k, nm in enumerate(names):
            cx = M + 10 + (k + 0.5) * sw
            base = road_y + 40 if row == 0 else y - h + 22
            building(c, nm, cx, base, bw, bh)
            text(c, cx, base - 14, nm, 11.5, 'CB', EN, 'c')
    return y - h - 10

def blk_wxchart(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    n = len(WX_WEEK); cw = (W - 2 * M) / n; ch = 90
    for k, (d, w_) in enumerate(WX_WEEK):
        x = M + k * cw
        c.setFillColor(K.T['main']); c.rect(x, y - 22, cw, 22, stroke=0, fill=1)
        text(c, x + cw / 2, y - 15, d, 11.5, 'CB', white, 'c')
        c.setFillColor(white if k % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.rect(x, y - 22 - ch, cw, ch, stroke=1, fill=1)
        wx(c, w_, x + cw / 2, y - 22 - ch / 2, 58)
    return y - 22 - ch - 10

def blk_table_like(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    names = [n for n, _ in HOBBY_TAB]; hobs = HOBBY_TAB_COLS
    c1 = 110; cw = (W - 2 * M - c1) / len(hobs); rh = 26; hh = 46
    c.setFillColor(K.T['main']); c.rect(M, y - hh, W - 2 * M, hh, stroke=0, fill=1)
    for k, hb in enumerate(hobs):
        hobby_pic(c, hb, M + c1 + (k + 0.5) * cw, y - 18, 22)
        text(c, M + c1 + (k + 0.5) * cw, y - hh + 6, hb, 10.5, 'CB', white, 'c')
    for r, (nm, likes) in enumerate(HOBBY_TAB):
        yr = y - hh - (r + 1) * rh
        c.setFillColor(white if r % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.rect(M, yr, W - 2 * M, rh, stroke=1, fill=1)
        text(c, M + 12, yr + 8, nm, 12.5, 'CB')
        for k, v in enumerate(likes):
            cx = M + c1 + (k + 0.5) * cw; cy = yr + rh / 2
            c.saveState(); c.setLineWidth(2.4); c.setLineCap(1)
            if v: c.setStrokeColor(GREEN); c.line(cx - 7, cy, cx - 2, cy - 6); c.line(cx - 2, cy - 6, cx + 8, cy + 7)
            else: c.setStrokeColor(RED); c.line(cx - 6, cy - 6, cx + 6, cy + 6); c.line(cx - 6, cy + 6, cx + 6, cy - 6)
            c.restoreState()
    return y - hh - len(HOBBY_TAB) * rh - 10

def blk_match(c, y, b, ybot):
    """garis pasangan: kiri teks, kanan teks (sudah diacak)"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    L = b['left']; R = b['right']; rh = b.get('rh', 30)
    for i, (l, r) in enumerate(zip(L, R)):
        yy = y - i * rh - 14
        text(c, M + 10, yy - 4, l, 12.5, 'CB', EN); c.setFillColor(K.T['main']); c.circle(M + 200, yy, 4.5, stroke=0, fill=1)
        c.circle(W - M - 220, yy, 4.5, stroke=0, fill=1); text(c, W - M - 206, yy - 4, r, 12.5, 'C')
    return y - len(L) * rh - 6

EXTRA.update(nomor=blk_nomor, bank=blk_bank, lines_en=blk_lines_en, clocks=blk_clocks, cards=blk_cards, teks2=blk_teks, map=blk_map, wxchart=blk_wxchart,
             hobtab=blk_table_like, match=blk_match)

# ================================================================ data lembar
BI1_TENS = [20, 30, 40, 50, 60, 70, 80, 90, 100]
BI1_A_RIGHT = [50, 90, 20, 70, 100, 40, 30, 60, 80]
BI1_B = [45, 72, 38, 91, 64, 27]
BI1_C = [53, 86, 99, 41]
BI1_SUM = [(20, 30), (50, 25), (60, 40), (33, 44)]

BI2_DAYS_HIDE = [1, 4, 6]
BI2_MONTH_HIDE = [1, 4, 7, 9, 11]

BI3_A = [(7, 0), (3, 30), (10, 0), (6, 30), (12, 0), (9, 30)]
BI3_B = [(2, 0), (8, 30), (11, 0), (5, 30)]

BI4_TEXT = ("Hi, I am Dimas. I wake up at five o'clock. I take a bath and brush my teeth. I have breakfast at six o'clock. "
            "I go to school at half past six. I go home at twelve o'clock. In the afternoon, I play football with my friends. "
            "I study at seven o'clock in the evening. I go to bed at nine o'clock.")
BI4_BS = [("Dimas wakes up at five o'clock.", True), ("Dimas has breakfast at seven o'clock.", False),
          ("Dimas plays football in the afternoon.", True), ("Dimas goes to bed at ten o'clock.", False)]
BI4_ISI = [("Dimas goes to school at", '.', "half past six"), ("Dimas goes home at", '.', "twelve o'clock"), ("Dimas studies at", 'in the evening.', "seven o'clock")]
BI4_URUT = ['I go to bed.', 'I wake up.', 'I have breakfast.', 'I take a bath.', 'I go to school.']
BI4_URUT_ANS = ['I wake up.', 'I take a bath.', 'I have breakfast.', 'I go to school.', 'I go to bed.']

JOBS = ['teacher', 'doctor', 'farmer', 'pilot', 'chef', 'driver', 'nurse', 'firefighter']
BI5_RIDDLE = [('I teach students at school.', 'teacher'), ('I help sick people get better at the hospital.', 'doctor'),
              ('I grow rice and vegetables in the field.', 'farmer'), ('I fly a plane.', 'pilot'), ('I cook food in a restaurant.', 'chef'),
              ('I drive a bus or a car.', 'driver'), ('I help the doctor and take care of patients.', 'nurse'), ('I put out fires.', 'firefighter')]
BI5_BANK = ['nurse', 'pilot', 'teacher', 'firefighter', 'chef', 'farmer', 'doctor', 'driver']
BI5_PLACE = [('teacher', 'sekolah', 'school'), ('farmer', 'sawah', 'rice field'), ('pilot', 'bandara', 'airport'),
             ('chef', 'restoran', 'restaurant'), ('doctor', 'rumah sakit', 'hospital')]
BI5_PLACE_RIGHT = [2, 4, 0, 1, 3]

MAP = [['library', 'school', 'mosque', 'bank'], ['hospital', 'park', 'market', 'post office']]
def opposite(nm):
    for r in range(2):
        if nm in MAP[r]: return MAP[1 - r][MAP[r].index(nm)]
def between(a, b):
    for row in MAP:
        if a in row and b in row:
            i, j = row.index(a), row.index(b)
            if abs(i - j) == 2: return row[(i + j) // 2]
def neighbours(nm):
    for row in MAP:
        if nm in row:
            i = row.index(nm); return [row[k] for k in (i - 1, i + 1) if 0 <= k < len(row)]
BI6_Q = [('The school is between the library and the', '.', 'mosque'), ('The park is opposite the', '.', 'school'),
         ('The bank is next to the', '.', 'mosque'), ('The market is between the park and the', '.', 'post office'),
         ('The hospital is opposite the', '.', 'library')]
BI6_GO = [('I want to borrow a book. I go to the', '.', 'library'), ('I am sick. I go to the', '.', 'hospital'),
          ('I want to buy vegetables. I go to the', '.', 'market'), ('I want to send a letter. I go to the', '.', 'post office'),
          ('I want to save money. I go to the', '.', 'bank')]

PREPS = ['in', 'on', 'under', 'next to', 'behind', 'in front of']
BI7_ORDER = ['on', 'behind', 'in', 'under', 'in front of', 'next to']

WX = ['sunny', 'cloudy', 'rainy', 'windy', 'stormy']
BI8_ORDER = ['rainy', 'sunny', 'stormy', 'cloudy', 'windy']
WX_WEEK = [('Monday', 'sunny'), ('Tuesday', 'rainy'), ('Wednesday', 'cloudy'), ('Thursday', 'stormy'), ('Friday', 'windy')]
BI8_Q = [('Monday', 'sunny'), ('Tuesday', 'rainy'), ('Thursday', 'stormy'), ('Friday', 'windy')]
BI8_BS = [('Indonesia has a rainy season and a dry season.', True), ('It is cold and snowy in Jakarta every December.', False),
          ('When it is rainy, we need an umbrella.', True)]

HOBBIES = ['reading', 'swimming', 'drawing', 'cycling', 'singing', 'cooking', 'gardening', 'playing football']
BI9_ORDER = ['cycling', 'reading', 'cooking', 'playing football', 'singing', 'gardening', 'swimming', 'drawing']
HOBBY_TAB_COLS = ['swimming', 'drawing', 'cooking', 'cycling']
HOBBY_TAB = [('Nina', [True, False, True, False]), ('Raka', [False, True, True, True]), ('Sinta', [True, True, False, False])]
BI9_ISI = [('Nina likes', 'and cooking.', 'swimming'), ('Raka doesn\u2019t like', '.', 'swimming'),
           ('Sinta likes swimming and', '.', 'drawing'), ('Nina and Sinta don\u2019t like', '.', 'cycling')]

BI10_TEXT = ("My best friend is Laras. She is eleven years old. We are in class five. Laras is tall and she has long black hair. "
             "She is kind and funny. Her hobby is drawing. She draws cats and flowers. Laras likes fried rice, but she doesn\u2019t like spicy food. "
             "On Sunday, we ride our bikes in the park. I am happy to have a friend like her.")
BI10_PG = [('How old is Laras?', ['ten years old', 'eleven years old', 'twelve years old'], 1),
           ('What is Laras\u2019s hobby?', ['singing', 'cooking', 'drawing'], 2),
           ('When do they ride their bikes?', ['on Sunday', 'on Monday', 'every day'], 0)]
BI10_BS = [('Laras has short hair.', False), ('Laras likes fried rice.', True), ('Laras likes spicy food.', False)]
BI10_ARTI = [('tall', 'tinggi'), ('kind', 'baik hati'), ('funny', 'lucu'), ('best friend', 'sahabat')]
BI10_ARTI_RIGHT = [2, 3, 0, 1]

def bs_rows(rows): return [(en(t) if False else t, v) for t, v in rows]

SHEETS = [
 dict(code='BI1', kind='ANGKA DAN WAKTU', level='Kelas 4', title='Numbers 21-100', sub='Bilangan 21 sampai 100 dalam bahasa Inggris',
      ayo='Puluhan dalam bahasa Inggris: twenty (20), thirty (30), forty (40), fifty (50), sixty, seventy, eighty, ninety, one hundred. Bilangan 21-99 ditulis dengan tanda hubung: 45 = forty-five.',
      blok=[dict(t='match', judul='Bagian A', sub='tarik garis dari angka ke kata', left=[str(n) for n in BI1_TENS], right=[num_en(n) for n in BI1_A_RIGHT], rh=21,
                 kunci=', '.join(f'{n} = {num_en(n)}' for n in BI1_TENS)),
            dict(t='deret', judul='Bagian B', sub='tulis angkanya', kolom=2, tinggi_baris=32, size=13, bw=48, items=[[num_en(n) + ' =', '[]'] for n in BI1_B],
                 kunci=numbered([str(n) for n in BI1_B])),
            dict(t='lines_en', judul='Bagian C', sub='tulis dalam bahasa Inggris', kolom=2, rh=30, panjang=150, rows=[(f'{n} =', '', num_en(n)) for n in BI1_C],
                 kunci=numbered([num_en(n) for n in BI1_C])),
            dict(t='lines_en', judul='Bagian D', sub='hitung, lalu tulis jawabannya dalam bahasa Inggris', kolom=2, rh=30, panjang=120,
                 rows=[(f'{num_en(a) if a >= 21 or a == 20 else a} + {num_en(b) if b >= 20 else b} =', '', num_en(a + b)) for a, b in BI1_SUM],
                 kunci=numbered([f'{a + b} = {num_en(a + b)}' for a, b in BI1_SUM]))],
      tips='Perhatikan ejaan yang sering salah: forty (bukan fourty), fifty (bukan fivety), eighty (bukan eightty). Ucapkan bersama: thirty dan thirteen bunyinya mirip, tekanan suaranya berbeda (THIR-ty, thir-TEEN).',
      amati='Anak membaca dan menulis bilangan 21-100 dalam bahasa Inggris dengan ejaan yang benar.'),
 dict(code='BI2', kind='ANGKA DAN WAKTU', level='Kelas 4', title='Days and Months', sub='Nama hari dan bulan',
      ayo='Nama hari dan bulan dalam bahasa Inggris selalu diawali huruf kapital: Monday, January.',
      blok=[dict(t='lines_en', judul='Bagian A', sub='lengkapi urutan hari', kolom=1, rh=0.1, rows=[], kunci=''),
            dict(t='lines_en', judul='Bagian B', sub='lengkapi urutan bulan', kolom=1, rh=0.1, rows=[], kunci=''),
            dict(t='lines_en', judul='Bagian C', sub='jawab pertanyaannya', kolom=1, rh=29, panjang=110,
                 rows=[('What day comes after Friday? It is', '.', 'Saturday'), ('What day comes before Monday? It is', '.', 'Sunday'),
                       ('The month after March is', '.', 'April'), ('Indonesia\u2019s Independence Day is on the 17th of', '.', 'August'),
                       ('There are seven days in a', '.', 'week')]),
            dict(t='lines_en', judul='Bagian D', sub='tulis tentang dirimu', kolom=1, rh=29, panjang=140, nomor=False,
                 rows=[('Today is', '.', ''), ('My birthday is in', '.', '')])],
      tips='Ajak anak menyanyikan nama hari dan bulan supaya mudah diingat. Bagian D tidak punya jawaban tetap. Perhatikan huruf kapital di awal nama hari dan bulan.',
      amati='Anak menulis nama hari dan bulan secara berurutan dengan ejaan dan huruf kapital yang benar.'),
 dict(code='BI3', kind='ANGKA DAN WAKTU', level='Kelas 4-5', title='What Time Is It?', sub='Membaca jam dalam bahasa Inggris',
      ayo='Jarum panjang di angka 12: It\u2019s ... o\u2019clock. Jarum panjang di angka 6: It\u2019s half past ... Contoh: jam 3.30 = It\u2019s half past three.',
      blok=[dict(t='bank', kata=['o\u2019clock', 'half past'] + [HOUR_EN[h] for h in (3, 6, 7, 9, 10, 12)], label='Kata'),
            dict(t='clocks', judul='Bagian A', sub='tulis jamnya dalam bahasa Inggris', items=[(h, m, True) for h, m in BI3_A], tinggi=118, kolom=3,
                 kunci=lettered([time_en(h, m) for h, m in BI3_A])),
            dict(t='clocks', judul='Bagian B', sub='gambar jarum jam (jarum pendek merah, jarum panjang biru)', items=[(h, m, False) for h, m in BI3_B], tinggi=122, kolom=4,
                 kunci=lettered([(f'jarum pendek di {h}' if m == 0 else f'jarum pendek di antara {h} dan {h % 12 + 1}') + f', jarum panjang di {12 if m == 0 else 6}' for h, m in BI3_B])),
            dict(t='pg', judul='Bagian C', tanya='Jam 4.15 dalam bahasa Inggris adalah ...', opsi=['It\u2019s quarter past four', 'It\u2019s half past four', 'It\u2019s four o\u2019clock'], ans=0)],
      tips='Untuk "half past", jarum pendek berada di antara dua angka, misalnya di antara 3 dan 4 untuk jam 3.30. Bagian C adalah tantangan: quarter berarti seperempat jam (15 menit).',
      amati='Anak membaca dan menulis jam tepat dan jam setengah dalam bahasa Inggris.'),
 dict(code='BI4', kind='KEGIATAN', level='Kelas 4-5', title='My Daily Routine', sub='Kegiatan sehari-hari',
      ayo='Baca cerita Dimas. Kata yang perlu: wake up (bangun), take a bath (mandi), brush my teeth (sikat gigi), have breakfast (sarapan), go to bed (tidur).',
      blok=[dict(t='teks2', teks=BI4_TEXT, teks_judul='Dimas\u2019s Day'),
            dict(t='bs', judul='Bagian A', rows=BI4_BS),
            dict(t='lines_en', judul='Bagian B', sub='lengkapi kalimatnya', kolom=1, rh=28, panjang=110, rows=BI4_ISI),
            dict(t='urut', judul='Bagian C', sub='beri nomor 1-5 sesuai urutan pagi sampai malam', rows=[]),
            dict(t='lines_en', judul='Bagian D', sub='tulis kegiatanmu', kolom=1, rh=28, panjang=150, nomor=False,
                 rows=[('I wake up at', '.', ''), ('I go to school at', '.', '')])],
      tips='Bacakan cerita Dimas lebih dulu, lalu minta anak membaca sendiri. Untuk Bagian A, minta anak menunjuk kalimat di cerita yang menjadi bukti. Kata kerja untuk Dimas memakai -s atau -es (wakes, goes), sedangkan untuk "I" tidak.',
      amati='Anak memahami cerita pendek tentang kegiatan sehari-hari dan menulis kegiatannya sendiri.'),
 dict(code='BI5', kind='KOTAKU', level='Kelas 4-5', title='Jobs', sub='Nama pekerjaan dan tempat kerjanya',
      ayo='Baca tebakannya, lalu tulis nama pekerjaannya dari kotak kata. Contoh: I teach students at school. I am a teacher.',
      blok=[dict(t='bank', kata=BI5_BANK),
            dict(t='lines_en', judul='Bagian A', sub='siapakah aku?', kolom=1, rh=25, panjang=96, rows=[(t + ' I am a', '.', a) for t, a in BI5_RIDDLE]),
            dict(t='match', judul='Bagian B', sub='di mana mereka bekerja? Tarik garis', left=[j for j, _, _ in BI5_PLACE],
                 right=[f'{BI5_PLACE[k][2]} ({BI5_PLACE[k][1]})' for k in BI5_PLACE_RIGHT], rh=25,
                 kunci=', '.join(f'{j} - {p}' for j, _, p in BI5_PLACE)),
            dict(t='lines_en', judul='Bagian C', sub='cita-citamu', kolom=1, rh=28, panjang=150, nomor=False,
                 rows=[('What do you want to be? I want to be a', '.', ''), ('because', '.', '')])],
      tips='Untuk firefighter dan nurse, ingatkan: "a" dipakai sebelum kata yang berbunyi konsonan. Kata "an" dipakai sebelum bunyi vokal, misalnya an engineer. Bagian C tidak punya jawaban tetap, boleh dijawab dalam bahasa Indonesia untuk alasannya.',
      amati='Anak menyebut nama pekerjaan dan tempat kerjanya dalam bahasa Inggris.'),
 dict(code='BI6', kind='KOTAKU', level='Kelas 5', title='Places in Town', sub='Tempat di kota dan letaknya',
      ayo='Next to = di sebelah. Between = di antara. Opposite = di seberang. Lihat peta, lalu lengkapi kalimatnya.',
      blok=[dict(t='map', judul='Peta', sub='lihat letak setiap tempat', tinggi=206),
            dict(t='lines_en', judul='Bagian A', sub='lihat peta', kolom=1, rh=25, panjang=90, rows=BI6_Q),
            dict(t='lines_en', judul='Bagian B', sub='aku pergi ke mana?', kolom=1, rh=25, panjang=90, rows=BI6_GO)],
      tips='Bacakan arti tiga kata kunci: next to (di sebelah), between (di antara), opposite (di seberang). Untuk "between", tempat yang dicari berada di tengah dua tempat yang disebut.',
      amati='Anak menyebut nama tempat di kota dan memakai next to, between, dan opposite.'),
 dict(code='BI7', kind='KOTAKU', level='Kelas 4-5', title='Where Is the Cat?', sub='Kata depan tempat: in, on, under, next to, behind, in front of',
      ayo='Lihat posisi kucing. Lengkapi kalimatnya dengan kata dari kotak kata. Contoh: The cat is on the box.',
      blok=[dict(t='bank', kata=PREPS),
            dict(t='cards', judul='Bagian A', sub='tulis kata depan yang tepat', items=BI7_ORDER, kolom=3, tinggi=150, draw=lambda c, it, x, y, w, h: prep_pic(c, it, x, y + 6, w, h - 6),
                 label=lambda it: 'The cat is __________ the ' + ('table.' if it == 'under' else 'box.'),
                 kunci=lettered(BI7_ORDER)),
            dict(t='kotak', judul='Bagian B', sub='baca dan gambar di dalam kotak', fn=lambda c, x, y, w, h: draw_b7(c, x, y, w, h))],
      tips='Peragakan dengan benda nyata: letakkan pensil in, on, under, next to, behind, dan in front of sebuah kotak. Untuk Bagian B, anak menggambar sesuai kalimat; periksa posisinya, bukan kerapian gambarnya.',
      amati='Anak memakai kata depan tempat yang tepat untuk menjelaskan letak benda.'),
 dict(code='BI8', kind='CUACA', level='Kelas 4-5', title='The Weather', sub='Cuaca dan musim',
      ayo='How\u2019s the weather today? It\u2019s sunny (cerah), cloudy (berawan), rainy (hujan), windy (berangin), stormy (badai).',
      blok=[dict(t='bank', kata=WX),
            dict(t='cards', judul='Bagian A', sub='tulis nama cuacanya', items=BI8_ORDER, kolom=5, tinggi=104, draw=lambda c, it, x, y, w, h: wx(c, it, x + w / 2, y + h / 2 - 4, min(w, h) - 26),
                 kunci=lettered(BI8_ORDER)),
            dict(t='wxchart', judul='Bagian B', sub='cuaca minggu ini'),
            dict(t='lines_en', judul='', kolom=1, rh=26, panjang=80, rows=[(f'What\u2019s the weather like on {d}? It\u2019s', '.', w_) for d, w_ in BI8_Q]),
            dict(t='bs', judul='Bagian C', rows=BI8_BS)],
      tips='Indonesia punya dua musim: rainy season (musim hujan) dan dry season (musim kemarau), jadi kalimat tentang salju di Jakarta salah. Setiap pagi, ajak anak menjawab "How\u2019s the weather today?"',
      amati='Anak menyebut lima jenis cuaca dan menjawab pertanyaan tentang cuaca dalam kalimat.'),
 dict(code='BI9', kind='KEGIATAN', level='Kelas 5', title='My Hobbies', sub='Hobi dengan like dan don\u2019t like',
      ayo='I like swimming. = Aku suka berenang. I don\u2019t like cooking. = Aku tidak suka memasak. Untuk orang lain: Nina likes ..., Nina doesn\u2019t like ...',
      blok=[dict(t='bank', kata=HOBBIES),
            dict(t='cards', judul='Bagian A', sub='tulis nama hobinya', items=BI9_ORDER, kolom=4, tinggi=80, draw=lambda c, it, x, y, w, h: hobby_pic(c, it, x + w / 2, y + h / 2 + 2, min(w, h) - 8),
                 kunci=lettered(BI9_ORDER)),
            dict(t='hobtab', judul='Bagian B', sub='lihat tabel: centang = suka, silang = tidak suka'),
            dict(t='lines_en', judul='', kolom=2, rh=26, panjang=70, rows=BI9_ISI),
            dict(t='lines_en', judul='Bagian C', sub='tentang dirimu', kolom=2, rh=26, panjang=120, nomor=False, rows=[('My hobby is', '.', ''), ('I don\u2019t like', '.', '')])],
      tips='Setelah like dan don\u2019t like, kata kerja diberi akhiran -ing: swimming, cooking. Huruf akhir yang digandakan: swim menjadi swimming. Untuk Bagian B nomor 4, cari hobi yang disilang oleh Nina dan juga oleh Sinta.',
      amati='Anak menulis kalimat suka dan tidak suka tentang hobi dirinya dan orang lain.'),
 dict(code='BI10', kind='MEMBACA', level='Kelas 5-6', title='My Best Friend', sub='Membaca teks deskripsi tentang sahabat',
      ayo='Baca teksnya dua kali. Lalu jawab pertanyaannya. Garis bawahi kata yang belum kamu tahu.',
      blok=[dict(t='teks2', teks=BI10_TEXT, teks_judul='My Best Friend'),
            *[dict(t='pg', judul='Bagian A' if i == 0 else '', tanya=f'{i + 1}. {q}', opsi=o, ans=a) for i, (q, o, a) in enumerate(BI10_PG)],
            dict(t='bs', judul='Bagian B', rows=BI10_BS),
            dict(t='match', judul='Bagian C', sub='cocokkan kata dengan artinya', left=[w_ for w_, _ in BI10_ARTI], right=[BI10_ARTI[k][1] for k in BI10_ARTI_RIGHT], rh=21,
                 kunci=', '.join(f'{w_} = {a}' for w_, a in BI10_ARTI))],
      tips='Bacakan teks dengan lafal yang jelas, lalu minta anak membaca nyaring. Untuk pertanyaan Bagian A dan B, minta anak menunjukkan kalimat buktinya di teks. Lanjutkan dengan menulis tentang sahabat sendiri di buku tulis, memakai pola kalimat yang sama.',
      amati='Anak menemukan informasi di teks deskripsi dan mengerti arti kata sifat sederhana.'),
]

def draw_b7(c, x, y, w, h):
    tasks = ['Draw a ball on the table.', 'Draw a ball under the table.', 'Draw a book next to the table.']
    cw = w / 3
    for k, t in enumerate(tasks):
        xx = x + k * cw
        if k: c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(xx, y + 8, xx, y + h - 8)
        para(c, f'{k + 1}. ' + en(t), xx + 8, y + h - 8, cw - 16, sty(11.5, 14))
        cx = xx + cw / 2; base = y + 14
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1); c.setFillColor(Color(0.72, 0.52, 0.32))
        tw = cw * 0.55; th_ = min(h * 0.32, 60)
        c.rect(cx - tw / 2, base + th_, tw, 7, stroke=1, fill=1)
        c.rect(cx - tw / 2 + 4, base, 6, th_, stroke=1, fill=1); c.rect(cx + tw / 2 - 10, base, 6, th_, stroke=1, fill=1)
        c.restoreState()

# isi bagian yang memakai data
def fill_bi2():
    b = SHEETS[1]['blok']
    b[0].update(t='deret', kolom=4, tinggi_baris=32, size=12.5, bw=86, nomor=False, items=[[d] if i not in BI2_DAYS_HIDE else ['[]'] for i, d in enumerate(DAYS)],
                kunci=', '.join(DAYS[i] for i in BI2_DAYS_HIDE))
    b[1].update(t='deret', kolom=4, tinggi_baris=30, size=12.5, bw=86, nomor=False, items=[[m] if i not in BI2_MONTH_HIDE else ['[]'] for i, m in enumerate(MONTHS)],
                kunci=', '.join(MONTHS[i] for i in BI2_MONTH_HIDE))
fill_bi2()
SHEETS[3]['blok'][3].update(t='nomor', items=BI4_URUT, kunci='urutan ' + ', '.join(f'{k + 1} {s[:-1]}' for k, s in enumerate(BI4_URUT_ANS)) + ' (nomor yang ditulis di kotak: ' + ', '.join(str(BI4_URUT_ANS.index(s) + 1) for s in BI4_URUT) + ')')
for s in SHEETS: s['fn'] = sheet_fn

def key_extra():
    return {'BI6': None}

# ================================================================ pemeriksaan
def cek():
    assert [num_en(n) for n in (21, 30, 40, 45, 50, 80, 99, 100)] == ['twenty-one', 'thirty', 'forty', 'forty-five', 'fifty', 'eighty', 'ninety-nine', 'one hundred']
    assert sorted(BI1_A_RIGHT) == BI1_TENS and all(BI1_A_RIGHT[i] != BI1_TENS[i] for i in range(len(BI1_TENS)))
    assert all(a + b <= 100 for a, b in BI1_SUM)
    assert time_en(3, 30) == "It's half past three" and time_en(4, 15) == "It's quarter past four" and time_en(12, 0) == "It's twelve o'clock"
    assert [DAYS[i] for i in BI2_DAYS_HIDE] == ['Tuesday', 'Friday', 'Sunday']
    assert DAYS[DAYS.index('Friday') + 1] == 'Saturday' and DAYS[DAYS.index('Monday') - 1] == 'Sunday' and MONTHS[MONTHS.index('March') + 1] == 'April' and MONTHS[7] == 'August'
    # BI4: jawaban isian dan benar-salah ada di teks
    for t, a, ans in BI4_ISI: assert ans in BI4_TEXT
    txt = BI4_TEXT.lower()
    assert "wake up at five o'clock" in txt and "breakfast at six o'clock" in txt and 'afternoon, i play football' in txt and "bed at nine o'clock" in txt
    assert sorted(BI4_URUT) == sorted(BI4_URUT_ANS)
    assert sorted(a for _, a in BI5_RIDDLE) == sorted(BI5_BANK) == sorted(JOBS)
    assert sorted(BI5_PLACE_RIGHT) == list(range(5)) and all(BI5_PLACE_RIGHT[i] != i for i in range(5))
    # BI6: jawaban dihitung dari peta
    assert between('library', 'mosque') == 'school' and opposite('park') == 'school' and 'mosque' in neighbours('bank') and len(neighbours('bank')) == 1
    assert between('park', 'post office') == 'market' and opposite('hospital') == 'library'
    assert [a for _, _, a in BI6_Q] == ['mosque', 'school', 'mosque', 'post office', 'library']
    places = {p for row in MAP for p in row}
    for _, _, a in BI6_GO: assert a in places
    assert sorted(BI7_ORDER) == sorted(PREPS) and sorted(BI8_ORDER) == sorted(WX) and sorted(BI9_ORDER) == sorted(HOBBIES)
    wk = dict(WX_WEEK)
    for d, w_ in BI8_Q: assert wk[d] == w_
    tab = {n: dict(zip(HOBBY_TAB_COLS, v)) for n, v in HOBBY_TAB}
    assert tab['Nina']['swimming'] and tab['Nina']['cooking'] and not tab['Raka']['swimming']
    assert tab['Sinta']['swimming'] and tab['Sinta']['drawing'] and sum(tab['Sinta'].values()) == 2
    assert [h for h in HOBBY_TAB_COLS if not tab['Nina'][h] and not tab['Sinta'][h]] == ['cycling']
    assert [h for h in HOBBY_TAB_COLS if tab['Nina'][h]] == ['swimming', 'cooking']
    t10 = BI10_TEXT
    assert 'eleven years old' in t10 and 'hobby is drawing' in t10 and 'On Sunday' in t10 and 'long black hair' in t10 and 'likes fried rice' in t10 and "doesn\u2019t like spicy" in t10
    assert sorted(BI10_ARTI_RIGHT) == [0, 1, 2, 3] and all(BI10_ARTI_RIGHT[i] != i for i in range(4))
    # kosakata baru tidak termasuk kata seri kelas 1-3 (kecuali kata bantu)
    old = {'cat', 'dog', 'cow', 'duck', 'bird', 'fish', 'bee', 'snake', 'rabbit', 'apple', 'banana', 'orange', 'grapes', 'watermelon', 'pineapple',
           'carrot', 'corn', 'potato', 'hat', 'dress', 'socks', 'shoes', 'jacket', 'bag', 'pencil', 'book', 'ruler', 'door', 'window', 'clock', 'bed', 'lamp',
           'cup', 'table', 'chair', 'spoon', 'plate', 'sofa', 'mirror', 'father', 'mother', 'brother', 'sister', 'grandfather', 'grandmother'}
    new_words = set(JOBS) | {p for row in MAP for p in row} | set(PREPS) | set(WX) | set(HOBBIES) | set(DAYS) | set(MONTHS)
    assert not (new_words & old)
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    return True

def key_text(code):
    s = next(x for x in SHEETS if x['code'] == code)
    out = []; last = ''
    for b in s['blok']:
        t = b['t']; lab = (b.get('judul') or '').strip()
        if lab.startswith('Bagian'): last = lab
        elif not lab: lab = last
        pre = lab + ': ' if lab and lab != 'Peta' else ''
        if t == 'lines_en' and any(a for _, _, a in b['rows']): out.append(pre + '; '.join(f'{i + 1}) {a}' for i, (_, _, a) in enumerate(b['rows']) if a))
        elif t == 'lines_en' and b['rows']: out.append(pre + 'jawaban anak sendiri')
        elif t == 'pg': out.append(f"{pre}{b['tanya'].split('.')[0] + ') ' if b['tanya'][0].isdigit() else ''}{LETTERS[b['ans']]}. {b['opsi'][b['ans']]}")
        elif t == 'bs': out.append(pre + ', '.join('B' if v else 'S' for _, v in b['rows']))
        elif t == 'kotak': out.append(pre + 'gambar anak sesuai kalimat (bola di atas meja, bola di bawah meja, buku di sebelah meja)')
        elif b.get('kunci'): out.append(pre + b['kunci'])
    return '. '.join(o.rstrip('.') for o in out) + '.'

SHEETS[0]['_key'] = key_text

def build_cover(c):
    K.T = K.themes['ANGKA DAN WAKTU']
    band = 320
    c.setFillColor(Color(0.10, 0.30, 0.55)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Bahasa Inggris', 44, 'CB', white)
    text(c, M + 4, H - 158, 'Kelas 4-6', 44, 'CB', white)
    text(c, M + 4, H - 190, 'Jam, pekerjaan, tempat, cuaca, hobi', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  kelas 4-6  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.74, 0.86, 1.0))
    c.setFillColor(white); c.roundRect(W - M - 210, H - band + 24, 210, 230, 10, stroke=0, fill=1)
    clock(c, W - M - 150, H - band + 190, 40, 3, 30)
    wx(c, 'sunny', W - M - 60, H - band + 200, 60)
    prep_pic(c, 'on', W - M - 200, H - band + 60, 190, 100)
    text(c, W - M - 105, H - band + 44, 'The cat is on the box.', 12, 'CB', EN, 'c')
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 92
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Perintah dalam bahasa Indonesia, kata bahasa Inggris dicetak biru. Bacakan kata barunya dengan lafal yang jelas.<br/>'
            '2. BI1-BI5 dan BI7-BI8 cocok untuk kelas 4-5. BI6, BI9, dan BI10 untuk kelas 5-6.<br/>'
            '3. Satu lembar sekitar 20-30 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Lanjutan seri Kosakata Bahasa Inggris SD kelas 1-3 (E1-E10). Kosakatanya tidak mengulang 99 kata seri itu. '
            'Tema mengikuti materi Bahasa Inggris SD Kurikulum Merdeka (fase B dan C): waktu, kegiatan sehari-hari, lingkungan sekitar, cuaca, hobi, dan teks deskripsi pendek. '
            'Kunci dibuat dari data yang sama dengan lembar dan diperiksa dengan program.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    build_all(sys.argv[1], SHEETS, 'Bahasa Inggris SD Kelas 4-6', 'Bahasa-Inggris-SD-Kelas-4-6', build_cover)
