# -*- coding: utf-8 -*-
# deswara.id/worksheet: Bagian Tumbuhan dan Fungsinya, IPAS kelas 3-4 SD (M1-M10).
# Materi mengikuti IPAS fase B Kurikulum Merdeka (bagian tumbuhan, fungsinya, fotosintesis, bunga, buah, dan biji).
# Seri ini berisi lembar pengamatan dan latihan, bukan percobaan (percobaan ada di seri sains-sd).
# Semua gambar digambar sendiri dengan reportlab. Kecocokan jawaban dengan pilihan diperiksa cek() sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok import *

K.series = 'BAGIAN TUMBUHAN IPAS'
K.themes = {
 'BAGIAN':      dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'AKAR DAN BATANG': dict(main=Color(0.62, 0.40, 0.20), tint=Color(0.98, 0.94, 0.89), mid=Color(0.88, 0.74, 0.58)),
 'DAUN':        dict(main=Color(0.13, 0.55, 0.55), tint=Color(0.90, 0.97, 0.97), mid=Color(0.62, 0.85, 0.85)),
 'BUNGA DAN BUAH': dict(main=Color(0.80, 0.33, 0.55), tint=Color(1.0, 0.93, 0.96), mid=Color(0.96, 0.73, 0.84)),
 'MANFAAT':     dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
}
K.T = K.themes['BAGIAN']
LEAF = Color(0.40, 0.72, 0.32); LEAF2 = Color(0.30, 0.60, 0.25); STEM = Color(0.45, 0.62, 0.25)
ROOT = Color(0.72, 0.55, 0.36); SOIL = Color(0.88, 0.78, 0.62); WOOD = Color(0.55, 0.38, 0.22)

# ================================================================ blok umum
def blk_garis(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    h = b.get('tinggi') or (y - ybot - 2)
    card(c, M, y - h, W - 2 * M, h, fill=K.T['tint'], stroke=K.T['mid'])
    labs = b.get('label', [])
    if labs: nrow = len(labs); gap = min(36, (h - 16) / nrow)
    else: nrow = int((h - 14) // 30); gap = 30
    for k in range(nrow):
        x0 = M + 12; yy = y - gap + 2 - k * gap
        lab = labs[k] if labs else ''
        if lab: text(c, x0, yy + 2, lab, 12, 'CB'); x0 += pdfmetrics.stringWidth(lab, 'CB', 12) + 8
        dotline(c, x0, W - M - 14, yy, MUTED)
    return y - h - (10 if b.get('tinggi') else 0)

def blk_urutan(c, y, b):
    """kalimat acak; anak menulis nomor urut di kotak"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    for i, (s, _) in enumerate(b['rows']):
        yy = y - 14 - i * 30
        abox(c, M + 6, yy - 11, 30, 24, dashed=True)
        text(c, M + 46, yy - 4, s, 12.5)
    return y - len(b['rows']) * 30 - 6

def blk_isian2(c, y, b):
    """isian dengan teks panjang dibungkus; ___ jadi titik-titik"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    for i, (t, _) in enumerate(b['rows']):
        number_bubble(c, M + 12, y - 9, str(i + 1), r=10, size=11)
        y = para(c, t.replace('___', '. . . . . . . . . . . . . . . . .'), M + 30, y + 1, W - 2 * M - 34, sty(12.5, 18)) - 7
    return y - 2

def blk_tabelbuka(c, y, b, ybot):
    """tabel pengamatan kosong"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    cols = b['kolom']; ws = b['lebar']; rh = b.get('rh', 34); n = b['baris']
    tw = W - 2 * M; scale = tw / sum(ws); ws = [w_ * scale for w_ in ws]
    c.setFillColor(K.T['main']); c.rect(M, y - 24, tw, 24, stroke=0, fill=1)
    x = M
    for cl, w_ in zip(cols, ws):
        text(c, x + w_ / 2, y - 16, cl, 11, 'CB', white, 'c'); x += w_
    for r in range(n):
        yr = y - 24 - (r + 1) * rh
        c.setFillColor(white if r % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(M, yr, tw, rh, stroke=1, fill=1)
    x = M
    for w_ in ws[:-1]:
        x += w_; c.line(x, y - 24, x, y - 24 - n * rh)
    return y - 24 - n * rh - 10

def blk_isian2kol(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    colw = (W - 2 * M) / 2
    for i, (pre, post, _) in enumerate(b['rows']):
        r, q = divmod(i, 2); x = M + 6 + q * colw; yy = y - 14 - r * 26
        text(c, x, yy, pre, 12.5); w1 = pdfmetrics.stringWidth(pre, 'C', 12.5)
        dotline(c, x + w1 + 6, x + colw - 20, yy - 2)
    return y - ((len(b['rows']) + 1) // 2) * 26 - 6

def bank(c, y, kata, label='Pilihan kata:'):
    h = 28
    c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(1); c.roundRect(M, y - h, W - 2 * M, h, 7, stroke=1, fill=1)
    text(c, M + 12, y - h + 10, label, 11, 'CB', K.T['main'])
    text(c, M + 100, y - h + 10, '   \u00b7   '.join(kata), 12.5, 'CB', INK)
    return y - h - 10

# ================================================================ gambar
def bez(c, pts, fill=None, stroke=INK, lw=1.2, close=True):
    """pts: titik awal lalu kelompok 3 titik kontrol"""
    c.saveState(); c.setStrokeColor(stroke); c.setLineWidth(lw); c.setLineJoin(1); c.setLineCap(1)
    p = c.beginPath(); p.moveTo(*pts[0])
    for i in range(1, len(pts), 3): p.curveTo(*pts[i], *pts[i + 1], *pts[i + 2])
    if close: p.close()
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p, stroke=1, fill=1 if fill is not None else 0); c.restoreState()

def leaf(c, bx, by, L, wd, ang, vein='menyirip', fill=LEAF, stalk=0):
    """daun dari pangkal (bx, by) ke arah ang (derajat), panjang L, lebar wd"""
    c.saveState(); c.translate(bx, by); c.rotate(ang)
    if stalk:
        c.setStrokeColor(STEM); c.setLineWidth(2); c.line(0, 0, stalk, 0); c.translate(stalk, 0)
    if vein == 'menjari':
        for k, a in enumerate((-70, -35, 0, 35, 70)):
            c.saveState(); c.rotate(a)
            ll = L * (0.75 if abs(a) == 70 else 0.9 if abs(a) == 35 else 1.0)
            bez(c, [(0, 0), (ll * 0.3, wd * 0.28), (ll * 0.8, wd * 0.22), (ll, 0), (ll * 0.8, -wd * 0.22), (ll * 0.3, -wd * 0.28), (0, 0)], fill, lw=1)
            c.restoreState()
        c.setStrokeColor(LEAF2); c.setLineWidth(0.9)
        for a in (-70, -35, 0, 35, 70):
            ll = L * (0.75 if abs(a) == 70 else 0.9 if abs(a) == 35 else 1.0) * 0.9
            c.line(0, 0, ll * math.cos(math.radians(a)), ll * math.sin(math.radians(a)))
    elif vein == 'sejajar':
        bez(c, [(0, -wd / 2), (L * 0.4, -wd / 2), (L * 0.85, -wd * 0.3), (L, 0), (L * 0.85, wd * 0.3), (L * 0.4, wd / 2), (0, wd / 2)], fill, lw=1)
        c.setStrokeColor(LEAF2); c.setLineWidth(0.8)
        for f in (-0.3, -0.1, 0.1, 0.3):
            c.line(L * 0.02, wd * f, L * 0.9, wd * f * 0.25)
    elif vein == 'melengkung':
        bez(c, [(0, 0), (L * 0.05, wd * 0.75), (L * 0.7, wd * 0.5), (L, 0), (L * 0.7, -wd * 0.5), (L * 0.05, -wd * 0.75), (0, 0)], fill, lw=1)
        for f in (-0.5, -0.25, 0, 0.25, 0.5):
            bez(c, [(L * 0.04, 0), (L * 0.3, wd * f * 1.1), (L * 0.7, wd * f * 0.6), (L * 0.96, 0)], None, LEAF2, 0.8, close=False)
    else:   # menyirip
        bez(c, [(0, 0), (L * 0.2, wd * 0.5), (L * 0.75, wd * 0.45), (L, 0), (L * 0.75, -wd * 0.45), (L * 0.2, -wd * 0.5), (0, 0)], fill, lw=1)
        c.setStrokeColor(LEAF2); c.setLineWidth(0.9); c.line(0, 0, L * 0.97, 0)
        c.setLineWidth(0.7)
        for k in range(1, 6):
            t = k / 6.5
            hw = wd * 0.42 * math.sin(math.pi * min(0.95, t + 0.1))
            c.line(L * t, 0, L * (t + 0.1), hw); c.line(L * t, 0, L * (t + 0.1), -hw)
    c.restoreState()

def flower(c, cx, cy, r, col=PINK):
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1)
    for i in range(6):
        a = math.radians(90 + i * 60)
        c.setFillColor(col); c.circle(cx + r * 0.6 * math.cos(a), cy + r * 0.6 * math.sin(a), r * 0.45, stroke=1, fill=1)
    c.setFillColor(YELLOW); c.circle(cx, cy, r * 0.38, stroke=1, fill=1); c.restoreState()

def fruit(c, cx, cy, r):
    c.saveState(); c.setStrokeColor(STEM); c.setLineWidth(1.5); c.line(cx, cy + r, cx + 2, cy + r + 8)
    c.setStrokeColor(INK); c.setLineWidth(1); c.setFillColor(ORANGE); c.circle(cx, cy, r, stroke=1, fill=1)
    c.setFillColor(white); c.ellipse(cx - r * 0.55, cy + r * 0.1, cx - r * 0.25, cy + r * 0.5, stroke=0, fill=1); c.restoreState()

def taproot(c, cx, top, L, s=1.0):
    bez(c, [(cx - 5 * s, top), (cx - 4 * s, top - L * 0.4), (cx - 1.5 * s, top - L * 0.8), (cx, top - L), (cx + 1.5 * s, top - L * 0.8), (cx + 4 * s, top - L * 0.4), (cx + 5 * s, top)], ROOT, lw=1)
    c.saveState(); c.setStrokeColor(ROOT); c.setLineCap(1)
    for k, f in enumerate((0.18, 0.32, 0.46, 0.6, 0.74)):
        yy = top - L * f; d = (1 if k % 2 == 0 else -1); ln = L * (0.38 - f * 0.3)
        c.setLineWidth(2.2 * s - f); bez(c, [(cx, yy), (cx + d * ln * 0.4, yy - 4), (cx + d * ln * 0.8, yy - 12), (cx + d * ln, yy - 20 * s)], None, ROOT, 2.0 * s - f, close=False)
        bez(c, [(cx, yy - 6), (cx - d * ln * 0.3, yy - 9), (cx - d * ln * 0.6, yy - 15), (cx - d * ln * 0.7, yy - 22 * s)], None, ROOT, 1.4 * s - f * 0.5, close=False)
    c.restoreState()

def fibrous(c, cx, top, L, s=1.0):
    for k in range(11):
        a = -150 + k * 12
        dx = math.cos(math.radians(a)); dy = math.sin(math.radians(a))
        ll = L * (0.75 + 0.25 * ((k * 7) % 5) / 4)
        ex, ey = cx + dx * ll * 0.65, top + dy * ll
        bez(c, [(cx + (k - 5) * 1.2, top), (cx + dx * ll * 0.2, top + dy * ll * 0.4), (ex - dx * 6, ey + 10), (ex, ey)], None, ROOT, 1.7 * s, close=False)

def plant(c, cx, ground, hgt, root='tunggang', show_fruit=True, s=1.0):
    """tumbuhan sederhana: akar, batang, daun, bunga, buah. Kembalikan titik-titik bagian untuk label."""
    c.saveState()
    c.setFillColor(SOIL); c.rect(cx - 110 * s, ground - 62 * s, 220 * s, 62 * s, stroke=0, fill=1)
    c.setStrokeColor(WOOD); c.setLineWidth(1.4); c.line(cx - 110 * s, ground, cx + 110 * s, ground)
    if root == 'tunggang': taproot(c, cx, ground, 56 * s, s)
    else: fibrous(c, cx, ground, 50 * s, s)
    top = ground + hgt
    c.setStrokeColor(STEM); c.setLineWidth(5 * s); c.setLineCap(1); c.line(cx, ground, cx, top - 18 * s)
    c.setLineWidth(3 * s); c.line(cx, ground + hgt * 0.55, cx + 38 * s, ground + hgt * 0.72)
    leaf(c, cx, ground + hgt * 0.22, 46 * s, 20 * s, 155)
    leaf(c, cx, ground + hgt * 0.36, 46 * s, 20 * s, 25)
    leaf(c, cx, ground + hgt * 0.62, 40 * s, 18 * s, 150)
    flower(c, cx, top - 10 * s, 18 * s)
    if show_fruit: fruit(c, cx + 40 * s, ground + hgt * 0.72 - 18 * s, 11 * s)
    c.restoreState()
    return dict(akar=(cx + 10 * s, ground - 30 * s), batang=(cx, ground + hgt * 0.45), daun=(cx - 38 * s, ground + hgt * 0.22 + 18 * s),
                bunga=(cx + 14 * s, top - 4 * s), buah=(cx + 50 * s, ground + hgt * 0.72 - 18 * s))

def label_box(c, tx, ty, bx, by, bw=96, bh=24, val=''):
    """garis penunjuk dari titik bagian (tx, ty) ke kotak (kiri bawah bx, by)"""
    ex = bx + bw if bx < tx else bx
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(0.9); c.line(tx, ty, ex, by + bh / 2)
    c.setFillColor(INK); c.circle(tx, ty, 2.2, stroke=0, fill=1); c.restoreState()
    abox(c, bx, by, bw, bh, val, dashed=not val, size=12)

def m1_plant(c, x, y, w, h):
    pts = plant(c, x + w / 2, y + 78, h - 104)
    L = [('bunga', x + 24, y + h - 46), ('daun', x + 24, y + h / 2 - 6), ('akar', x + 24, y + 26)]
    R = [('buah', x + w - 120, y + h - 92), ('batang', x + w - 120, y + h / 2 - 40)]
    for nm, bx, by in L + R:
        tx, ty = pts[nm]; label_box(c, tx, ty, bx, by)

def m2_roots(c, x, y, w, h):
    for k, (kind, lab) in enumerate((('tunggang', 'A'), ('serabut', 'B'))):
        cx = x + w * (0.25 + 0.5 * k); g = y + h - 40
        c.setFillColor(SOIL); c.roundRect(cx - 100, y + 30, 200, g - y - 30, 6, stroke=0, fill=1)
        c.setStrokeColor(STEM); c.setLineWidth(4); c.line(cx, g, cx, g + 26)
        if kind == 'tunggang':
            leaf(c, cx, g + 22, 26, 12, 30); leaf(c, cx, g + 18, 26, 12, 150)
            taproot(c, cx, g, g - y - 44, 1.2)
        else:
            leaf(c, cx, g, 34, 7, 70, 'sejajar'); leaf(c, cx, g, 34, 7, 110, 'sejajar'); leaf(c, cx, g, 30, 7, 92, 'sejajar')
            fibrous(c, cx, g, g - y - 44, 1.1)
        c.setStrokeColor(WOOD); c.setLineWidth(1.2); c.line(cx - 100, g, cx + 100, g)
        number_bubble(c, cx - 86, y + h - 18, lab, r=11, size=13)
        text(c, cx, y + 11, 'contoh: mangga' if kind == 'tunggang' else 'contoh: padi', 10.5, 'C', MUTED, 'c')

def m3_celery(c, x, y, w, h):
    gx = x + 70; gw = 70; gb = y + 16; gh = h - 76
    c.setFillColor(Color(0.98, 0.70, 0.70)); c.rect(gx - gw / 2, gb, gw, gh * 0.55, stroke=0, fill=1)
    # batang seledri
    top = y + h - 30
    c.setStrokeColor(STEM); c.setLineWidth(7); c.setLineCap(1); c.line(gx - 4, gb + 6, gx + 6, top)
    c.setStrokeColor(Color(0.85, 0.30, 0.35)); c.setLineWidth(1.2); c.setDash(3, 3); c.line(gx - 3, gb + 6, gx + 6, top - 2); c.setDash()
    for a in (40, 80, 120):
        leaf(c, gx + 6, top - 2, 22, 12, a, fill=Color(0.55, 0.70, 0.40))
    c.setStrokeColor(INK); c.setLineWidth(1.5)
    c.line(gx - gw / 2, gb + gh, gx - gw / 2, gb); c.line(gx - gw / 2, gb, gx + gw / 2, gb); c.line(gx + gw / 2, gb, gx + gw / 2, gb + gh)
    text(c, gx, gb - 12, 'air + pewarna merah', 9.5, 'C', MUTED, 'c')
    st = sty(11, 14.5)
    steps = ['Isi gelas dengan air, lalu tetesi pewarna makanan merah.', 'Masukkan satu tangkai seledri (atau pacar air) yang masih segar.',
             'Diamkan 3-6 jam atau sampai besok pagi.', 'Amati warna daun dan potongan melintang batangnya.']
    tx = x + 150; yy = y + h - 14
    text(c, tx, yy - 4, 'Ayo coba di rumah', 12, 'CB', K.T['main']); yy -= 14
    for i, s_ in enumerate(steps):
        number_bubble(c, tx + 7, yy - 6, str(i + 1), r=7, size=9)
        yy = para(c, s_, tx + 20, yy, w - 170, st) - 3

def m4_leaf(c, x, y, w, h):
    # daun besar berlabel di kiri
    bx, by = x + 36, y + h * 0.42
    leaf(c, bx, by, 170, 82, 12, 'menyirip', stalk=34)
    for nm, tx, ty, lx, ly in [('helai', bx + 120, by + 50, x + 50, y + h - 32), ('tulang', bx + 150, by + 30, x + 175, y + h - 32),
                               ('tangkai', bx + 16, by + 3, x + 12, y + 14)]:
        label_box(c, tx, ty, lx, ly, 90, 22)
    kinds = [('menyirip', 'A'), ('menjari', 'B'), ('sejajar', 'C'), ('melengkung', 'D')]
    x0 = x + w - 200; rowh = (h - 16) / 2
    for k, (v, lab) in enumerate(kinds):
        r, q = divmod(k, 2)
        cx = x0 + q * 100; top = y + h - 8 - r * rowh; bot = top - rowh + 8
        L = rowh - 22
        if v == 'menjari': leaf(c, cx + 50, bot + 6, L * 0.6, 18, 90, v)
        elif v == 'sejajar': leaf(c, cx + 50, bot, L, 13, 90, v)
        else: leaf(c, cx + 50, bot, L, 30 if v == 'melengkung' else 24, 90, v)
        number_bubble(c, cx + 10, top - 12, lab, r=9, size=11)
    c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(x0 - 12, y + 10, x0 - 12, y + h - 10)

def m5_foto(c, x, y, w, h):
    cx, cy = x + w / 2 + 10, y + h / 2 - 4
    leaf(c, cx - 90, cy - 14, 180, 92, 8, 'menyirip', stalk=0)
    pic(c, 'matahari', x + 52, y + h - 58, 48)
    def arrow(x0, y0, x1, y1, col):
        c.saveState(); c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(2.4); c.line(x0, y0, x1, y1)
        a = math.atan2(y1 - y0, x1 - x0); d = 9
        p = c.beginPath(); p.moveTo(x1, y1); p.lineTo(x1 - d * math.cos(a - 0.45), y1 - d * math.sin(a - 0.45)); p.lineTo(x1 - d * math.cos(a + 0.45), y1 - d * math.sin(a + 0.45)); p.close()
        c.drawPath(p, stroke=0, fill=1); c.restoreState()
    IN = BLUE; OUT = Color(0.85, 0.35, 0.30)
    arrow(x + 80, y + h - 72, cx - 50, cy + 18, ORANGE)
    abox(c, x + 92, y + h - 62, 120, 24, dashed=True)
    arrow(x + 40, cy - 30, cx - 84, cy - 14, IN); abox(c, x + 12, cy - 62, 120, 24, dashed=True)
    arrow(cx - 30, y + 18, cx - 18, cy - 30, IN); abox(c, cx - 140, y + 10, 100, 24, dashed=True)
    text(c, cx - 140, y + 38, 'dari akar', 9.5, 'C', MUTED); text(c, x + 12, cy - 72, 'dari udara', 9.5, 'C', MUTED)
    arrow(cx + 90, cy + 20, x + w - 70, cy + 48, OUT); abox(c, x + w - 134, cy + 54, 120, 24, dashed=True)
    arrow(cx + 70, cy - 28, x + w - 70, cy - 54, OUT); abox(c, x + w - 134, cy - 84, 120, 24, dashed=True)
    text(c, x + w - 134, cy + 84, 'dilepas ke udara', 9.5, 'C', MUTED); text(c, x + w - 134, cy - 94, 'disimpan dan dipakai tumbuhan', 9.5, 'C', MUTED)
    text(c, x + 14, y + h - 16, '\u2192 biru: masuk ke daun      \u2192 merah: dihasilkan daun', 10, 'CB', K.T['main'])

def m6_flower(c, x, y, w, h):
    cx = x + w / 2; base = y + 14
    k = (h - 30) / 230.0                     # skala gambar agar muat di kotak
    ry = base + 66 * k
    P = lambda dx, dy: (cx + dx * k, ry + dy * k)
    c.saveState(); c.setStrokeColor(STEM); c.setLineWidth(5); c.setLineCap(1); c.line(cx, base, cx, ry); c.restoreState()
    for d in (-1, 1):   # kelopak
        bez(c, [P(0, 0), P(d * 20, -2), P(d * 44, 14), P(d * 52, 34), P(d * 30, 26), P(d * 12, 14), P(0, 8)], LEAF, lw=1)
    for d in (-1, 1):   # mahkota
        bez(c, [P(d * 10, 12), P(d * 60, 20), P(d * 110, 110), P(d * 70, 160), P(d * 40, 140), P(d * 24, 70), P(d * 10, 30)], PINK, lw=1.1)
    for d, ex, ey in ((-1, 46, 118), (1, 46, 118), (-1, 26, 132), (1, 26, 132)):   # benang sari
        x0, y0 = P(d * 8, 16); x1, y1 = P(d * ex, ey)
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1); c.line(x0, y0, x1, y1); c.restoreState()
        c.setFillColor(YELLOW); c.setStrokeColor(INK); c.ellipse(x1 - 6, y1 - 4, x1 + 6, y1 + 6, stroke=1, fill=1)
    c.setFillColor(Color(0.62, 0.82, 0.40)); c.setStrokeColor(INK); c.setLineWidth(1)   # putik
    c.ellipse(*P(-13, 10), *P(13, 42), stroke=1, fill=1)
    px, py = P(-3, 40); c.rect(px, py, 6 * k, 100 * k, stroke=1, fill=1)
    c.circle(*P(0, 144), 7 * k, stroke=1, fill=1)
    pts = dict(mahkota=P(80, 120), kelopak=P(-42, 22), benang=P(46, 122), putik=P(0, 146), bakal=P(-6, 26), tangkai=(cx, (base + ry) / 2))
    boxes = [('putik', x + 20, y + h - 36), ('benang', x + w - 130, y + h - 36), ('mahkota', x + w - 130, y + h / 2),
             ('kelopak', x + 20, y + h * 0.42), ('bakal', x + 20, y + 26), ('tangkai', x + w - 130, y + 20)]
    for nm, bx, by in boxes:
        tx, ty = pts[nm]; label_box(c, tx, ty, bx, by, 110, 24)

# ================================================================ data
M1_FUNGSI = [('Menyerap air dan zat hara dari dalam tanah', 'akar'), ('Menegakkan tumbuhan dan menjadi jalan air', 'batang'),
             ('Tempat membuat makanan dengan bantuan cahaya', 'daun'), ('Alat perkembangbiakan, kelak menjadi buah', 'bunga'),
             ('Membungkus dan melindungi biji', 'buah')]
M2_ROWS = [('mangga', 'tunggang'), ('padi', 'serabut'), ('jagung', 'serabut'), ('jambu air', 'tunggang'), ('kelapa', 'serabut'), ('kacang tanah', 'tunggang')]
M3_ROWS = [('pohon jati', 'berkayu'), ('pohon mangga', 'berkayu'), ('bayam', 'basah'), ('pacar air', 'basah'), ('padi', 'rumput'), ('jagung', 'rumput')]
M4_ROWS = [('mangga', 'menyirip'), ('pepaya', 'menjari'), ('jagung', 'sejajar'), ('jambu biji', 'menyirip'), ('singkong', 'menjari'), ('padi', 'sejajar'), ('sirih', 'melengkung')]
M7_URUT = [('Bakal buah membesar menjadi buah.', 3), ('Bunga mekar dan didatangi lebah.', 1), ('Biji ditanam dan tumbuh menjadi tanaman baru.', 4),
           ('Serbuk sari menempel di kepala putik (penyerbukan).', 2)]
M7_BIJI = [('mangga', 'satu'), ('alpukat', 'satu'), ('pepaya', 'banyak'), ('semangka', 'banyak'), ('rambutan', 'satu'), ('jambu biji', 'banyak')]
M7_SEBAR = [('Buah kelapa jatuh ke sungai dan hanyut sampai ke tepi lain.', 'air'), ('Biji mahoni yang bersayap terbang terbawa angin.', 'angin'),
            ('Burung memakan jambu biji, lalu bijinya keluar bersama kotoran di tempat lain.', 'hewan'), ('Kapas dari buah kapuk randu yang pecah melayang-layang.', 'angin')]
M8_ROWS = [('wortel', 'akar'), ('ubi jalar', 'akar'), ('kentang', 'batang'), ('tebu', 'batang'), ('bayam', 'daun'), ('daun singkong', 'daun'),
           ('kembang kol', 'bunga'), ('brokoli', 'bunga'), ('tomat', 'buah'), ('pisang', 'buah'), ('jagung pipil', 'biji'), ('kacang hijau', 'biji')]

SHEETS = [
 dict(code='M1', kind='BAGIAN', level='Kelas 3-4', title='Bagian-bagian Tumbuhan', sub='Akar, batang, daun, bunga, dan buah',
      ayo='Tumbuhan punya bagian-bagian dengan tugasnya masing-masing. Tulis nama bagian tumbuhan di kotak yang ditunjuk garis.',
      blok=[dict(t='bank', kata=['akar', 'batang', 'daun', 'bunga', 'buah']),
            dict(t='kotak', judul='Bagian A', sub='beri nama bagian tumbuhan', tinggi=300, fn=m1_plant),
            dict(t='pilih', judul='Bagian B', sub='lingkari bagian yang punya tugas ini', pilihan=('akar', 'batang', 'daun', 'bunga', 'buah'), rows=M1_FUNGSI)],
      tips='Ajak anak mengamati tanaman sungguhan, misalnya cabai atau tomat di pot, dan menyentuh setiap bagiannya. Tidak semua tumbuhan berbunga sepanjang waktu, jadi bunga dan buah bisa diamati di tanaman lain. Zat hara adalah zat makanan dari tanah yang larut di air, seperti pupuk.',
      amati='Anak menunjuk dan menamai lima bagian tumbuhan dan menyebut satu tugas dari setiap bagian.'),
 dict(code='M2', kind='AKAR DAN BATANG', level='Kelas 3-4', title='Akar', sub='Akar tunggang dan akar serabut',
      ayo='Akar menyerap air dan zat hara dari tanah, serta mencengkeram tanah agar tumbuhan berdiri kokoh. Ada dua jenis akar: akar tunggang dan akar serabut.',
      blok=[dict(t='kotak', judul='Amati gambar', tinggi=160, fn=m2_roots),
            dict(t='isian', judul='Bagian A', rows=[('Gambar A adalah akar', '.', 'tunggang'), ('Gambar B adalah akar', '.', 'serabut')], panjang=120),
            dict(t='tabel', judul='Bagian B', sub='lingkari jenis akarnya', kepala='Tumbuhan', kolom=('Jenis akar',), pilihan=('tunggang', 'serabut'), rows=M2_ROWS),
            dict(t='bs', judul='Bagian C', rows=[('Akar pohon membantu mencegah tanah longsor.', True), ('Akar serabut punya satu akar yang paling besar.', False)])],
      tips='Akar tunggang punya satu akar pokok yang besar dengan cabang-cabang kecil, biasanya pada tumbuhan yang bijinya berkeping dua (mangga, jambu, kacang tanah). Akar serabut berupa banyak akar yang besarnya hampir sama, biasanya pada tumbuhan berbiji keping satu (padi, jagung, kelapa). Coba cabut rumput liar dan tanaman kacang kecil untuk membandingkan.',
      amati='Anak membedakan akar tunggang dan serabut dari gambar dan memberi contoh tumbuhan untuk masing-masing.'),
 dict(code='M3', kind='AKAR DAN BATANG', level='Kelas 3-4', title='Batang', sub='Penopang dan jalan pengangkutan',
      ayo='Batang menegakkan tumbuhan dan menjadi tempat tumbuhnya daun. Di dalam batang ada saluran yang mengangkut air dari akar ke daun, dan makanan dari daun ke seluruh tubuh tumbuhan.',
      blok=[dict(t='kotak', judul='Jalan air di dalam batang', tinggi=136, fn=m3_celery),
            dict(t='pg', judul='Bagian A', tanya='Setelah beberapa jam, tepi daun seledri menjadi kemerahan. Ini menunjukkan bahwa ...',
                 opsi=['daun seledri sakit', 'air naik lewat batang ke daun', 'batang membuat warna'], ans=1),
            dict(t='tabel', judul='Bagian B', sub='lingkari jenis batangnya', kepala='Tumbuhan', kolom=('Jenis batang',), pilihan=('berkayu', 'basah', 'rumput'), rows=M3_ROWS),
            dict(t='isian', judul='Bagian C', rows=[('Batang mengangkut air dari', 'ke daun.', 'akar'), ('Batang mengangkut makanan dari', 'ke seluruh bagian tumbuhan.', 'daun')], panjang=80)],
      tips='Batang berkayu keras dan bisa besar (jati, mangga). Batang basah lunak dan berair (bayam, pacar air). Batang rumput beruas-ruas dan tidak bercabang (padi, jagung). Kalau mencoba di rumah, potong melintang batang seledri setelah diamati: titik-titik merah di potongan adalah saluran pengangkut air.',
      amati='Anak menjelaskan bahwa batang mengangkut air dan makanan, dan menggolongkan tiga jenis batang.'),
 dict(code='M4', kind='DAUN', level='Kelas 3-4', title='Daun dan Tulang Daun', sub='Bagian daun dan bentuk tulang daun',
      ayo='Daun terdiri atas helai daun, tulang daun, dan tangkai daun. Susunan tulang daun ada empat macam: menyirip, menjari, sejajar, dan melengkung.',
      blok=[dict(t='bank', kata=['helai daun', 'tulang daun', 'tangkai daun']),
            dict(t='kotak', judul='Bagian A', sub='beri nama bagian daun (kiri) dan amati empat jenis tulang daun (kanan)', tinggi=180, fn=m4_leaf),
            dict(t='isian2kol', judul='Bagian B', sub='tulis nama tulang daun gambar A-D', rows=[('Gambar A:', '', 'menyirip'), ('Gambar B:', '', 'menjari'), ('Gambar C:', '', 'sejajar'), ('Gambar D:', '', 'melengkung')], panjang=150),
            dict(t='tabel', judul='Bagian C', sub='lingkari jenis tulang daunnya', kepala='Daun', kolom=('Tulang daun',), pilihan=('menyirip', 'menjari', 'sejajar', 'melengkung'), rows=M4_ROWS)],
      tips='Menyirip seperti sirip ikan (mangga, jambu). Menjari menyebar dari satu titik seperti jari tangan (pepaya, singkong). Sejajar berjajar lurus dari pangkal ke ujung (padi, jagung). Melengkung seperti busur dari pangkal ke ujung (sirih). Kumpulkan daun di halaman lalu kelompokkan bersama anak.',
      amati='Anak menamai bagian daun dan mengenali empat jenis tulang daun pada daun sungguhan.'),
 dict(code='M5', kind='DAUN', level='Kelas 4', title='Daun Membuat Makanan', sub='Fotosintesis',
      ayo='Tumbuhan membuat makanannya sendiri di daun. Bahannya air dan karbon dioksida, dengan bantuan cahaya matahari dan zat hijau daun. Peristiwa ini disebut fotosintesis.',
      blok=[dict(t='bank', kata=['air', 'cahaya matahari', 'karbon dioksida', 'oksigen', 'gula (makanan)']),
            dict(t='kotak', judul='Bagian A', sub='tulis kata dari kotak pilihan di tempat yang tepat', tinggi=220, fn=m5_foto),
            dict(t='pg', judul='Bagian B', tanya='Zat hijau daun yang membantu tumbuhan membuat makanan disebut ...', opsi=['klorofil', 'oksigen', 'zat hara'], ans=0),
            dict(t='bs', judul='Bagian C', rows=[('Oksigen yang kita hirup dihasilkan oleh tumbuhan saat fotosintesis.', True),
                                                ('Fotosintesis bisa terjadi di tempat yang sangat gelap tanpa cahaya.', False),
                                                ('Manusia dan hewan bergantung pada tumbuhan untuk makanan.', True)])],
      tips='Karbon dioksida adalah gas yang kita keluarkan saat bernapas. Tumbuhan mengambilnya dari udara, lalu bersama air dari akar dan cahaya matahari diubah menjadi gula (makanan tumbuhan) dan oksigen. Sebagian gula disimpan, misalnya menjadi zat tepung di umbi singkong. Inilah alasan tumbuhan penting bagi semua makhluk hidup.',
      amati='Anak menyebut bahan (air, karbon dioksida, cahaya) dan hasil fotosintesis (gula dan oksigen).'),
 dict(code='M6', kind='BUNGA DAN BUAH', level='Kelas 4', title='Bagian-bagian Bunga', sub='Bunga sebagai alat perkembangbiakan',
      ayo='Bunga adalah alat perkembangbiakan tumbuhan. Bagian bunga yang lengkap: tangkai, kelopak, mahkota, benang sari, dan putik. Bakal buah ada di bagian bawah putik.',
      blok=[dict(t='bank', kata=['tangkai', 'kelopak', 'mahkota', 'benang sari', 'putik', 'bakal buah']),
            dict(t='kotak', judul='Bagian A', sub='beri nama bagian bunga', tinggi=232, fn=m6_flower),
            dict(t='pilih', judul='Bagian B', sub='lingkari bagian bunga yang tepat', pilihan=('kelopak', 'mahkota', 'benang sari', 'putik'), rows=[
                ('Berwarna cerah untuk menarik serangga', 'mahkota'), ('Melindungi bunga saat masih kuncup', 'kelopak'),
                ('Menghasilkan serbuk sari', 'benang sari'), ('Bagian bawahnya kelak menjadi buah', 'putik')]),
            dict(t='pg', judul='Bagian C', tanya='Lebah membantu bunga dengan cara ...', opsi=['memakan mahkota bunga', 'memindahkan serbuk sari ke kepala putik', 'menyiram bunga'], ans=1)],
      tips='Benang sari adalah alat kelamin jantan yang menghasilkan serbuk sari. Putik adalah alat kelamin betina. Penyerbukan terjadi saat serbuk sari menempel di kepala putik, dibantu serangga, angin, atau manusia. Bunga sepatu cocok untuk diamati karena bagian-bagiannya besar dan jelas.',
      amati='Anak menamai bagian bunga dan menjelaskan peran lebah dalam penyerbukan.'),
 dict(code='M7', kind='BUNGA DAN BUAH', level='Kelas 4', title='Buah dan Biji', sub='Dari bunga menjadi tanaman baru',
      ayo='Setelah penyerbukan, bakal buah tumbuh menjadi buah, dan di dalamnya terbentuk biji. Biji bisa tumbuh menjadi tanaman baru.',
      blok=[dict(t='urutan', judul='Bagian A', sub='tulis nomor 1-4 sesuai urutan', rows=M7_URUT),
            dict(t='tabel', judul='Bagian B', sub='lingkari banyak bijinya dalam satu buah', kepala='Buah', kolom=('Banyak biji',), pilihan=('satu', 'banyak'), rows=M7_BIJI),
            dict(t='pilih', judul='Bagian C', sub='biji disebarkan oleh apa?', pilihan=('angin', 'air', 'hewan'), rows=M7_SEBAR),
            dict(t='pg', judul='Bagian D', tanya='Bagian bunga yang tumbuh menjadi buah adalah ...', opsi=['kelopak', 'bakal buah', 'mahkota'], ans=1)],
      tips='Biji perlu disebarkan agar tanaman baru tidak tumbuh berdesakan di bawah induknya. Biji yang ringan atau bersayap dibawa angin, buah yang bisa terapung seperti kelapa dibawa air, dan biji dari buah yang dimakan hewan ikut terbawa ke tempat lain. Saat makan buah, ajak anak membelah buah dan menghitung bijinya.',
      amati='Anak mengurutkan proses dari bunga sampai tanaman baru dan menjelaskan tiga cara penyebaran biji.'),
 dict(code='M8', kind='MANFAAT', level='Kelas 3-4', title='Bagian yang Kita Makan', sub='Sayur, buah, dan umbi di dapur',
      ayo='Makanan dari tumbuhan berasal dari bagian yang berbeda-beda. Ada yang dari akar, batang, daun, bunga, buah, atau biji.',
      blok=[dict(t='pilih', judul='Bagian A', sub='lingkari bagian tumbuhan yang kita makan', pilihan=('akar', 'batang', 'daun', 'bunga', 'buah', 'biji'), rows=M8_ROWS),
            dict(t='bs', judul='Bagian B', rows=[('Kentang adalah akar.', False), ('Wortel menyimpan cadangan makanan di akarnya.', True)]),
            dict(t='garis', judul='Ayo cari di dapur', label=['Sayur atau buah:', 'Bagian yang dimakan:'], tinggi=80)],
      tips='Kentang sering dikira akar, padahal kentang adalah umbi batang, karena di permukaannya ada mata tunas yang bisa tumbuh menjadi tunas baru. Wortel, ubi jalar, dan singkong adalah akar yang membesar karena menyimpan makanan. Kembang kol dan brokoli adalah kumpulan kuncup bunga.',
      amati='Anak menggolongkan bahan makanan menurut bagian tumbuhannya, termasuk contoh yang mengecoh seperti kentang.'),
 dict(code='M9', kind='MANFAAT', level='Kelas 3-4', title='Pengamatan Tumbuhan', sub='Mengamati tumbuhan di sekitar rumah atau sekolah',
      ayo='Jadilah peneliti tumbuhan! Pilih tiga tumbuhan di sekitarmu. Amati akar, batang, dan daunnya, lalu catat di tabel.',
      blok=[dict(t='tabelbuka', judul='Tabel pengamatan', sub='isi berdasarkan pengamatanmu', kolom=('Nama tumbuhan', 'Jenis akar', 'Jenis batang', 'Tulang daun', 'Ada bunga?'),
                 lebar=(1.5, 1, 1, 1, 0.8), baris=3, rh=40),
            dict(t='kotak', judul='Gambar salah satu tumbuhan', sub='beri nama bagian-bagiannya', tinggi=214),
            dict(t='garis', judul='Kesimpulan', label=['Tumbuhan yang paling tinggi:', 'Hal menarik yang kutemukan:'], tinggi=78)],
      tips='Jenis akar sulit diamati tanpa mencabut tumbuhan. Anak bisa menebak dari tulang daun: tulang daun sejajar atau melengkung biasanya berakar serabut, menyirip atau menjari biasanya berakar tunggang. Pilih tumbuhan kecil seperti rumput, kangkung, atau cabai kalau ingin benar-benar mencabut dan melihat akarnya.',
      amati='Anak mencatat pengamatan dengan istilah yang tepat (tunggang, serabut, berkayu, menyirip, dan seterusnya).'),
 dict(code='M10', kind='BAGIAN', level='Kelas 4', title='Uji Pemahaman Tumbuhan', sub='Mengulang materi M1 sampai M8',
      ayo='Kerjakan soal-soal ini untuk mengulang semua yang sudah kamu pelajari tentang bagian tumbuhan.',
      blok=[dict(t='pg', judul='1', tanya='Bagian tumbuhan yang menyerap air dari tanah adalah ...', opsi=['daun', 'akar', 'bunga'], ans=1),
            dict(t='pg', judul='2', tanya='Tumbuhan berikut yang batangnya berkayu adalah ...', opsi=['bayam', 'padi', 'jati'], ans=2),
            dict(t='pg', judul='3', tanya='Hasil fotosintesis yang dilepas ke udara adalah ...', opsi=['oksigen', 'karbon dioksida', 'air'], ans=0),
            dict(t='pg', judul='4', tanya='Daun pepaya memiliki tulang daun ...', opsi=['sejajar', 'menyirip', 'menjari'], ans=2),
            dict(t='pg', judul='5', tanya='Bagian bunga yang menghasilkan serbuk sari adalah ...', opsi=['benang sari', 'kelopak', 'tangkai'], ans=0),
            dict(t='bs', judul='Benar atau salah', rows=[('Kelapa dan jagung berakar serabut.', True), ('Brokoli yang kita makan adalah daun.', False),
                                                        ('Biji mahoni disebarkan oleh angin.', True), ('Tumbuhan membuat makanan di akar.', False)]),
            dict(t='isian2', judul='Jawab singkat', rows=[('Mengapa menebang pohon di lereng bukit bisa menyebabkan tanah longsor? Tulis alasanmu.', None)]),
            dict(t='garis', judul='')],
      tips='Lembar ini bisa dipakai sebagai ulangan kecil setelah M1-M8. Soal jawab singkat dinilai dari alasannya: akar pohon mencengkeram tanah, jadi kalau pohon ditebang tanah mudah terbawa air hujan.',
      amati='Anak menjawab sebagian besar soal dengan benar dan bisa menjelaskan alasan di soal jawab singkat.'),
]

def sheet_fn(c, sh, y, ybot):
    y = instr(c, y, sh['ayo'])
    for b in sh['blok']:
        t = b['t']
        if t == 'kotak': y = blk_kotak(c, y, b, ybot)
        elif t == 'garis': y = blk_garis(c, y, b, ybot)
        elif t == 'bank': y = bank(c, y, b['kata'])
        elif t == 'urutan': y = blk_urutan(c, y, b)
        elif t == 'tabelbuka': y = blk_tabelbuka(c, y, b, ybot)
        elif t == 'isian2': y = blk_isian2(c, y, b)
        elif t == 'isian2kol': y = blk_isian2kol(c, y, b)
        elif t == 'pg' and b['judul'].isdigit(): y = pg_compact(c, y, b)
        else: y = RENDER[t](c, y, b)
    if y < ybot - 2: print('OVERFLOW', sh['code'], round(y - ybot), file=sys.stderr)
    else: print('sisa', sh['code'], round(y - ybot), file=sys.stderr)

def pg_compact(c, y, b):
    number_bubble(c, M + 12, y - 9, b['judul'], r=10, size=11)
    para(c, b['tanya'], M + 30, y, W - 2 * M - 34, sty(12, 15, 'CB'))
    y -= 22
    x = M + 34; span = (W - 2 * M - 40) / 3
    for i, o in enumerate(b['opsi']):
        c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.circle(x + 9, y - 6, 9, stroke=1, fill=1)
        text(c, x + 9, y - 10, LETTERS[i], 11.5, 'CB', INK, 'c'); text(c, x + 24, y - 10, o, 12)
        x += span
    return y - 26

for s in SHEETS: s['fn'] = sheet_fn

# ================================================================ pemeriksaan
def cek():
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] in ('tabel', 'pilih'):
                for _, a in b['rows']: assert a in b['pilihan'], (s['code'], a)
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    assert sorted(n for _, n in M7_URUT) == [1, 2, 3, 4]
    # konsistensi antarlembar: jawaban di M10 harus sama dengan isi M2-M8
    d2, d3, d4, d8 = dict(M2_ROWS), dict(M3_ROWS), dict(M4_ROWS), dict(M8_ROWS)
    assert d2['kelapa'] == d2['jagung'] == 'serabut' and d3['pohon jati'] == 'berkayu' and d4['pepaya'] == 'menjari'
    assert d8['brokoli'] == 'bunga' and d8['kentang'] == 'batang' and d8['wortel'] == 'akar'
    assert dict(M7_SEBAR)['Biji mahoni yang bersayap terbang terbawa angin.'] == 'angin'
    # tulang daun dan jenis akar mengikuti keping biji (dipakai di tips M9)
    monokot = {'padi', 'jagung', 'kelapa'}
    assert all((d2[k] == 'serabut') == (k in monokot) for k in d2)
    assert all(v == 'sejajar' for k, v in d4.items() if k in monokot)
    return True

def key_text(code):
    s = next(x for x in SHEETS if x['code'] == code)
    out = []
    for b in s['blok']:
        t = b['t']
        if t == 'tabel': out.append(b['judul'] + ': ' + ', '.join(f'{n} {a}' for n, a in b['rows']))
        elif t == 'pilih': out.append(b['judul'] + ': ' + ', '.join(a for _, a in b['rows']))
        elif t == 'pg': out.append((b['judul'] + ')' if b['judul'].isdigit() else b['judul'] + ':') + f" {LETTERS[b['ans']]}. {b['opsi'][b['ans']]}")
        elif t == 'bs': out.append(b['judul'] + ': ' + ', '.join('B' if v else 'S' for _, v in b['rows']))
        elif t in ('isian', 'isian2kol'):
            vals = [a for _, _, a in b['rows'] if a]
            out.append(b['judul'] + ': ' + '; '.join(vals))
        elif t == 'urutan': out.append(b['judul'] + ': ' + ', '.join(str(n) for _, n in b['rows']) + ' (dari atas ke bawah)')
    extra = {
        'M1': ['Bagian A: bunga (atas kiri), daun (tengah kiri), akar (bawah kiri), buah (atas kanan), batang (tengah kanan)'],
        'M4': ['Bagian A: helai daun, tulang daun, tangkai daun'],
        'M5': ['Bagian A: cahaya matahari (panah dari matahari), karbon dioksida (dari udara), air (dari akar), oksigen (dilepas ke udara), gula atau makanan (disimpan)'],
        'M6': ['Bagian A: putik (kiri atas), benang sari (kanan atas), mahkota (kanan tengah), kelopak (kiri tengah), bakal buah (kiri bawah), tangkai (kanan bawah)'],
        'M8': ['Ayo cari: sesuai temuan anak'],
        'M9': ['Sesuai pengamatan anak. Periksa istilah yang dipakai'],
        'M10': ['Jawab singkat: akar pohon mencengkeram tanah; tanpa pohon, tanah mudah terbawa air hujan sehingga longsor'],
    }
    out = extra.get(code, [])[:1] + out + extra.get(code, [])[1:] if code not in ('M8', 'M9', 'M10') else out + extra[code]
    return '. '.join(out) + '.'

def build_cover(c):
    K.T = K.themes['BAGIAN']
    band = 320
    c.setFillColor(Color(0.10, 0.36, 0.24)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Bagian Tumbuhan', 40, 'CB', white)
    text(c, M + 4, H - 158, 'dan Fungsinya', 40, 'CB', white)
    text(c, M + 4, H - 192, 'Akar, batang, daun, bunga, buah, dan biji', 16, 'C', white)
    text(c, M + 4, H - 218, '10 lembar  \u00b7  IPAS kelas 3-4  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.74, 0.93, 0.78))
    c.setFillColor(Color(0.93, 0.97, 0.92)); c.roundRect(W - M - 190, H - band + 22, 190, 226, 10, stroke=0, fill=1)
    plant(c, W - M - 95, H - band + 96, 140, s=0.85)
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Kerjakan berurutan: bagian tumbuhan (M1), akar dan batang (M2-M3), daun (M4-M5), bunga dan buah (M6-M7).<br/>'
            '2. M8 dan M9 mengajak anak mengamati dapur dan halaman. M10 adalah ulangan kecil untuk semua materi.<br/>'
            '3. Siapkan tumbuhan sungguhan bila bisa: daun dari halaman, bunga sepatu, atau sayur di dapur.<br/>'
            '4. Satu lembar sekitar 20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi mengikuti IPAS fase B Kurikulum Merdeka (bagian tubuh tumbuhan dan fungsinya, fotosintesis, perkembangbiakan, dan manfaat tumbuhan). '
            'Seri ini melengkapi seri Percobaan Sains Sederhana di deswara.id/worksheet.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Bagian Tumbuhan dan Fungsinya SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Bagian-Tumbuhan-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
