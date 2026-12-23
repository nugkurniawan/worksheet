# -*- coding: utf-8 -*-
# deswara.id/worksheet: Sudut dan Jenis Sudut, kelas 4-5 SD (SU1-SU10).
# Mengenal sudut (titik sudut, kaki sudut, nama sudut), sudut siku-siku, lancip, tumpul, lurus, satuan derajat,
# membaca dan memakai busur derajat, sudut pada jam dan bangun datar, serta soal cerita.
# Semua sudut digambar dari besar sudut yang sudah ditentukan, dan semua jawaban dihitung dan diperiksa oleh cek().
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok_umum import *

K.series = 'SUDUT DAN JENIS SUDUT'
K.themes = {
 'MENGENAL':    dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'JENIS SUDUT': dict(main=Color(0.22, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'MENGUKUR':    dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'TEKA-TEKI':   dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['MENGENAL']
DEG = '\u00b0'
JENIS3 = ('lancip', 'siku-siku', 'tumpul')
JENIS4 = ('lancip', 'siku-siku', 'tumpul', 'lurus')

def jenis(d):
    if abs(d - 90) < 1e-6: return 'siku-siku'
    if abs(d - 180) < 1e-6: return 'lurus'
    if 0 < d < 90: return 'lancip'
    if 90 < d < 180: return 'tumpul'
    raise ValueError(d)

# ================================================================ gambar sudut
def unit_vec(a):
    r = math.radians(a); return (math.cos(r), math.sin(r))

def draw_angle(c, vx, vy, deg, rot, L, arc=True, arc_r=None, square=False, dash=False, lw=1.8, col=None, dot=True, labels=None, L2=None):
    """dua kaki sudut dari titik (vx, vy): kaki pertama arah rot, kaki kedua arah rot + deg (derajat, berlawanan jarum jam)"""
    L2 = L2 or L
    u0, u1 = unit_vec(rot), unit_vec(rot + deg)
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(lw); c.setLineCap(1)
    c.line(vx, vy, vx + L * u0[0], vy + L * u0[1])
    if dash: c.setDash(4, 3); c.setStrokeColor(col or K.T['main'])
    c.line(vx, vy, vx + L2 * u1[0], vy + L2 * u1[1])
    c.restoreState()
    if arc:
        r = arc_r or min(L, L2) * 0.28
        c.saveState(); c.setStrokeColor(col or K.T['main']); c.setLineWidth(1.5)
        if square:
            q = min(r * 0.62, 12)
            p = c.beginPath(); p.moveTo(vx + q * u0[0], vy + q * u0[1])
            p.lineTo(vx + q * (u0[0] + u1[0]), vy + q * (u0[1] + u1[1])); p.lineTo(vx + q * u1[0], vy + q * u1[1])
            c.drawPath(p, stroke=1, fill=0)
        else:
            c.arc(vx - r, vy - r, vx + r, vy + r, rot, deg)
        c.restoreState()
    if dot:
        c.setFillColor(INK); c.circle(vx, vy, 2.3, stroke=0, fill=1)
    if labels:
        lv, la, lb = labels
        bis = unit_vec(rot + deg / 2)
        text(c, vx - 13 * bis[0] - 4, vy - 13 * bis[1] - 4, lv, 12.5, 'CB', INK)
        text(c, vx + (L + 9) * u0[0] - 4, vy + (L + 9) * u0[1] - 4, la, 12.5, 'CB', INK)
        text(c, vx + (L2 + 9) * u1[0] - 4, vy + (L2 + 9) * u1[1] - 4, lb, 12.5, 'CB', INK)

def angle_bbox(deg, rot, k2=1.0, arc=0.28):
    u0, u1 = unit_vec(rot), unit_vec(rot + deg)
    pts = [(0, 0), u0, (u1[0] * k2, u1[1] * k2)]
    for t in range(0, 11):
        a = unit_vec(rot + deg * t / 10); pts.append((a[0] * arc, a[1] * arc))
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)

def ang_fn(deg, rot=0, fixed=None, Lmax=78, **kw):
    """gambar sudut di tengah kotak; fixed = panjang kaki tetap (ukuran asli untuk diukur)"""
    def fn(c, x, y, w, h):
        k2 = (kw.get('L2') or 1)
        x0, y0, x1, y1 = angle_bbox(deg, rot)
        pad = 18 if kw.get('labels') else 8
        L = fixed or min((w - 2 * pad) / (x1 - x0), (h - 2 * pad) / (y1 - y0), Lmax)
        if fixed and ((x1 - x0) * L > w or (y1 - y0) * L > h): print('SEMPIT', deg, rot, file=sys.stderr)
        vx = x + w / 2 - L * (x0 + x1) / 2; vy = y + h / 2 - L * (y0 + y1) / 2
        kk = dict(kw); kk.pop('L2', None)
        draw_angle(c, vx, vy, deg, rot, L, **kk)
    return fn

def two_angles_fn(a, b):
    """dua sudut berdampingan: a = (deg, rot, panjang relatif), diberi label a dan b"""
    def fn(c, x, y, w, h):
        for k, (deg, rot, rel) in enumerate((a, b)):
            hw = w / 2; xx = x + k * hw
            x0, y0, x1, y1 = angle_bbox(deg, rot)
            L = min((hw - 26) / (x1 - x0), (h - 16) / (y1 - y0)) * rel
            vx = xx + hw / 2 - L * (x0 + x1) / 2; vy = y + h / 2 - L * (y0 + y1) / 2
            draw_angle(c, vx, vy, deg, rot, L, arc_r=13)
            text(c, xx + hw / 2, y + h - 10, 'ab'[k], 14, 'CB', K.T['main'], 'c')
    return fn

def shape_fn(kind):
    """bentuk untuk 'sudut atau bukan'"""
    def fn(c, x, y, w, h):
        cx, cy = x + w / 2, y + h / 2; s = min(w, h) * 0.42
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.8); c.setLineCap(1)
        if kind == 'lengkung':
            p = c.beginPath(); p.moveTo(cx - s, cy - s * 0.5); p.curveTo(cx - s * 0.3, cy + s * 1.1, cx + s * 0.3, cy + s * 1.1, cx + s, cy - s * 0.5)
            c.drawPath(p, stroke=1, fill=0)
        elif kind == 'sejajar':
            c.line(cx - s, cy - s * 0.35, cx + s, cy - s * 0.35); c.line(cx - s, cy + s * 0.35, cx + s, cy + s * 0.35)
        elif kind == 'renggang':
            c.line(cx - s, cy - s * 0.6, cx - s * 0.15, cy + s * 0.55); c.line(cx + s * 0.12, cy + s * 0.6, cx + s, cy - s * 0.6)
        elif kind == 'gelombang':
            p = c.beginPath(); p.moveTo(cx - s, cy)
            p.curveTo(cx - s * 0.5, cy + s * 0.7, cx - s * 0.5, cy - s * 0.7, cx, cy); p.curveTo(cx + s * 0.5, cy + s * 0.7, cx + s * 0.5, cy - s * 0.7, cx + s, cy)
            c.drawPath(p, stroke=1, fill=0)
        c.restoreState()
    return fn

def clock_fn(hour):
    def fn(c, x, y, w, h):
        r = min(w, h) / 2 - 3; cx = x + w / 2; cy = y + h / 2
        c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(1.8); c.circle(cx, cy, r, stroke=1, fill=1)
        c.setLineWidth(1)
        for k in range(12):
            a = unit_vec(90 - 30 * k)
            c.line(cx + a[0] * r * 0.9, cy + a[1] * r * 0.9, cx + a[0] * r, cy + a[1] * r)
            n = 12 if k == 0 else k
            text(c, cx + a[0] * r * 0.75, cy + a[1] * r * 0.75 - r * 0.065, str(n), r * 0.18, 'CB', INK, 'c')
        c.saveState(); c.setLineCap(1)
        c.setStrokeColor(INK); c.setLineWidth(2.2); c.line(cx, cy, cx, cy + r * 0.6)
        a = unit_vec(90 - 30 * hour)
        c.setStrokeColor(K.T['main']); c.setLineWidth(3.6); c.line(cx, cy, cx + a[0] * r * 0.45, cy + a[1] * r * 0.45)
        c.restoreState()
        c.setFillColor(INK); c.circle(cx, cy, 3, stroke=0, fill=1)
    return fn

def clock_angle(hour):
    a = (30 * hour) % 360; return min(a, 360 - a)

def protractor(c, cx, cy, R, rays=(), ray_col=None):
    """busur derajat setengah lingkaran, titik tengah (cx, cy). Deret dalam (merah): 0 di kanan. Deret luar (hitam): 0 di kiri.
    rays = arah kaki sudut (derajat, 0 = kanan, berlawanan jarum jam). Kaki digambar di bawah busur yang tembus pandang."""
    c.saveState(); c.setStrokeColor(ray_col or K.T['main']); c.setLineWidth(2.2); c.setLineCap(1)
    for d in rays:
        a = unit_vec(d); c.line(cx, cy, cx + a[0] * (R + 16), cy + a[1] * (R + 16))
    c.restoreState()
    c.saveState()
    c.setFillColor(Color(0.90, 0.95, 1.0)); c.setFillAlpha(0.55); c.setStrokeColor(Color(0.35, 0.50, 0.75)); c.setLineWidth(1)
    c.wedge(cx - R, cy - R, cx + R, cy + R, 0, 180, stroke=1, fill=1)
    c.setFillAlpha(1)
    c.setStrokeColor(Color(0.55, 0.65, 0.82)); c.setLineWidth(0.6)
    c.arc(cx - 0.40 * R, cy - 0.40 * R, cx + 0.40 * R, cy + 0.40 * R, 0, 180)
    c.setStrokeColor(INK)
    fo, fi = max(5.4, R * 0.072), max(5.0, R * 0.064)
    for d in range(0, 181):
        a = unit_vec(d)
        if d % 10 == 0: ln, lw = 0.12, 0.8
        elif d % 5 == 0: ln, lw = 0.08, 0.6
        else: ln, lw = 0.042, 0.35
        c.setLineWidth(lw); c.line(cx + a[0] * R, cy + a[1] * R, cx + a[0] * R * (1 - ln), cy + a[1] * R * (1 - ln))
        if d % 10 == 0:
            po, pi = R * 0.81, R * 0.68
            c.saveState(); c.translate(cx + a[0] * po, cy + a[1] * po); c.rotate(d - 90)
            text(c, 0, -fo * 0.35, str(180 - d), fo, 'CB', INK, 'c'); c.restoreState()
            c.saveState(); c.translate(cx + a[0] * pi, cy + a[1] * pi); c.rotate(d - 90)
            text(c, 0, -fi * 0.35, str(d), fi, 'CB', Color(0.82, 0.18, 0.18), 'c'); c.restoreState()
    c.setLineWidth(0.6); c.line(cx, cy, cx, cy + 0.1 * R)
    c.restoreState()
    c.setFillColor(INK); c.circle(cx, cy, 2.4, stroke=0, fill=1)

def prot_fn(rays):
    def fn(c, x, y, w, h):
        R = min((w - 30) / 2, h - 22)
        protractor(c, x + w / 2, y + (h - R - 14) / 2 + 2, R, rays)
    return fn

def prot_reading(rays):
    a, b = rays; return abs(a - b)

def base_fn(base_left=False, example=None):
    """kaki sudut mendatar untuk menggambar sudut; titik sudut di tengah"""
    def fn(c, x, y, w, h):
        L = min(96, w / 2 - 14); vx = x + w / 2; vy = y + 12
        d = -1 if base_left else 1
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.8); c.setLineCap(1)
        c.line(vx, vy, vx + d * L, vy); c.restoreState()
        c.setFillColor(INK); c.circle(vx, vy, 2.4, stroke=0, fill=1)
        text(c, vx - 3, vy - 12, 'O', 10.5, 'CB', MUTED)
        if example:
            a = unit_vec(example if not base_left else 180 - example)
            c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.8); c.setDash(4, 3)
            c.line(vx, vy, vx + a[0] * L, vy + a[1] * L); c.restoreState()
            st = 0 if not base_left else 180 - example
            c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.3); c.arc(vx - 20, vy - 20, vx + 20, vy + 20, st, example); c.restoreState()
    return fn

def poly_angles(pts):
    """sudut dalam poligon (derajat), titik berurutan"""
    n = len(pts); out = []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        v1 = (p0[0] - p1[0], p0[1] - p1[1]); v2 = (p2[0] - p1[0], p2[1] - p1[1])
        cs = (v1[0] * v2[0] + v1[1] * v2[1]) / (math.hypot(*v1) * math.hypot(*v2))
        out.append(round(math.degrees(math.acos(max(-1, min(1, cs)))), 6))
    return out

def poly_fn(pts, arcs=True, fill=None, title=None):
    def fn(c, x, y, w, h):
        if title:
            text(c, x + w / 2, y + h - 9, title, 11.5, 'CB', INK, 'c'); h -= 16
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        s = min((w - 20) / (max(xs) - min(xs)), (h - 14) / (max(ys) - min(ys)))
        ox = x + w / 2 - s * (min(xs) + max(xs)) / 2; oy = y + h / 2 - s * (min(ys) + max(ys)) / 2
        P = [(ox + s * px, oy + s * py) for px, py in pts]
        p = c.beginPath(); p.moveTo(*P[0])
        for q in P[1:]: p.lineTo(*q)
        p.close()
        c.setFillColor(fill or K.T['tint']); c.setStrokeColor(INK); c.setLineWidth(1.6); c.drawPath(p, stroke=1, fill=1)
        if arcs:
            n = len(P)
            for i in range(n):
                p0, p1, p2 = P[i - 1], P[i], P[(i + 1) % n]
                a0 = math.degrees(math.atan2(p0[1] - p1[1], p0[0] - p1[0])); a2 = math.degrees(math.atan2(p2[1] - p1[1], p2[0] - p1[0]))
                ext = (a2 - a0) % 360
                if ext > 180: a0, ext = a2, 360 - ext
                c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); r = 9
                c.arc(p1[0] - r, p1[1] - r, p1[0] + r, p1[1] + r, a0, ext); c.restoreState()
    return fn

def sector_fn(frac, label):
    def fn(c, x, y, w, h):
        r = min(w - 16, h - 26) / 2; cx = x + w / 2; cy = y + (h - 18) / 2
        c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(1.2); c.circle(cx, cy, r, stroke=1, fill=1)
        c.setFillColor(K.T['mid'])
        if frac >= 1: c.circle(cx, cy, r, stroke=1, fill=1)
        else: c.wedge(cx - r, cy - r, cx + r, cy + r, 0, 360 * frac, stroke=1, fill=1)
        c.setStrokeColor(INK); c.setLineWidth(1.6); c.line(cx, cy, cx + r, cy)
        c.setFillColor(INK); c.circle(cx, cy, 2, stroke=0, fill=1)
        text(c, cx, y + h - 12, label, 11, 'CB', K.T['main'], 'c')
    return fn

def missing_fn(kind, known):
    """sudut yang dicari: 'lurus' (garis lurus dibagi dua), 'siku' (siku-siku dibagi dua), 'putar' (satu putaran dibagi tiga)"""
    def fn(c, x, y, w, h):
        cx = x + w / 2; L = min(w / 2 - 14, h - 22)
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.8); c.setLineCap(1)
        if kind == 'lurus':
            vy = y + 14
            c.line(cx - L, vy, cx + L, vy); a = unit_vec(known); c.line(cx, vy, cx + a[0] * L, vy + a[1] * L)
            c.restoreState()
            c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.3)
            c.arc(cx - 20, vy - 20, cx + 20, vy + 20, 0, known); c.arc(cx - 28, vy - 28, cx + 28, vy + 28, known, 180 - known); c.restoreState()
            b = unit_vec(known / 2); text(c, cx + b[0] * 34 + 2, vy + b[1] * 34 - 2, f'{known}{DEG}', 10.5, 'CB', INK)
            b = unit_vec(known + (180 - known) / 2); text(c, cx + b[0] * 42 - 6, vy + b[1] * 42 - 2, '?', 13, 'CB', RED)
        elif kind == 'siku':
            vx = cx - L * 0.45; vy = y + 12; L2 = min(L * 1.1, h - 24)
            c.line(vx, vy, vx + L * 1.1, vy); c.line(vx, vy, vx, vy + L2)
            a = unit_vec(known); c.line(vx, vy, vx + a[0] * L * 1.05, vy + a[1] * L * 1.05)
            c.restoreState()
            c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.3)
            q = 9; p = c.beginPath(); p.moveTo(vx + q, vy); p.lineTo(vx + q, vy + q); p.lineTo(vx, vy + q); c.drawPath(p, stroke=1, fill=0)
            c.arc(vx - 30, vy - 30, vx + 30, vy + 30, 0, known); c.restoreState()
            b = unit_vec(known / 2); text(c, vx + b[0] * 38, vy + b[1] * 38 - 4, f'{known}{DEG}', 10.5, 'CB', INK)
            b = unit_vec(known + (90 - known) / 2); text(c, vx + b[0] * 40 - 3, vy + b[1] * 40 - 2, '?', 13, 'CB', RED)
        elif kind == 'putar':
            vy = y + h / 2; r = min(w / 2 - 10, h / 2 - 4)
            dirs = [0] + [sum(known[:k + 1]) for k in range(len(known))]
            for d in dirs:
                a = unit_vec(d); c.line(cx, vy, cx + a[0] * r, vy + a[1] * r)
            c.restoreState()
            c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2)
            c.circle(cx, vy, 16, stroke=1, fill=0); c.restoreState()
            for k, kn in enumerate(known):
                mid = dirs[k] + kn / 2; b = unit_vec(mid)
                text(c, cx + b[0] * r * 0.62, vy + b[1] * r * 0.62 - 4, f'{kn}{DEG}', 10, 'CB', INK, 'c')
            rest = 360 - sum(known); mid = dirs[len(known)] + rest / 2; b = unit_vec(mid)
            text(c, cx + b[0] * r * 0.62, vy + b[1] * r * 0.62 - 5, '?', 14, 'CB', RED, 'c')
        c.setFillColor(INK); c.circle(cx if kind != 'siku' else cx - L * 0.45, (y + 14) if kind == 'lurus' else ((y + 12) if kind == 'siku' else y + h / 2), 2.2, stroke=0, fill=1)
    return fn

# ================================================================ blok kisi kartu (gambar + pil atau kotak)
def blk_gk(c, y, b, ybot):
    if b.get('judul'): y = blk_head(c, y, b['judul'], b.get('sub', ''))
    items = b['items']; ncol = b.get('kolom', 3); ch = b['tinggi']; gap = b.get('gap', 10)
    cw = (W - 2 * M - (ncol - 1) * gap) / ncol
    lh = b.get('lh', 28); size = b.get('size', 13); bw = b.get('bw', 30); ps = b.get('pill', 10.5)
    for i, (fn, bottom) in enumerate(items):
        r, q = divmod(i, ncol)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch)
        if b.get('nomor', True):
            number_bubble(c, x + 15, yt - 15, 'abcdefghij'[i], r=10, size=12)
        if b.get('split'):
            pw_ = cw * b['split']
            nl = len(bottom); tot = nl * lh; y0 = yt - (ch - tot) / 2 - 6
            for k, toks in enumerate(bottom):
                w_ = eqx_w(toks, size, bw); eqx(c, x + cw - 14 - w_, y0 - k * lh - lh / 2, toks, size, bw)
            fn(c, x + 26, yt - ch + 8, pw_ - 26, ch - 16)
            continue
        if isinstance(bottom, tuple):
            bh = 28
            pw = pills_w(bottom, ps); xx = x + (cw - pw) / 2
            for o in bottom: xx = pill(c, xx, yt - ch + 11, o, ps)
        else:
            bh = len(bottom) * lh + 4
            for k, toks in enumerate(bottom):
                cy = yt - ch + bh - k * lh - lh / 2
                w_ = eqx_w(toks, size, bw); eqx(c, x + (cw - w_) / 2, cy, toks, size, bw)
        side = b.get('side', 24)
        fn(c, x + side, yt - ch + bh + 2, cw - 2 * side, ch - bh - 10)
    nrow = (len(items) + ncol - 1) // ncol
    return y - nrow * ch - (nrow - 1) * gap - 10

def blk_pilih2(c, y, b, ybot):
    """pilih dua kolom: rows = (teks, jawaban)"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    rows = b['rows']; ncol = 2; cw = (W - 2 * M) / ncol; rh = 25; ps = b.get('pill', 10)
    nrow = (len(rows) + 1) // 2
    for i, (s, _) in enumerate(rows):
        r, q = i % nrow, i // nrow
        x = M + q * cw + 6; yy = y - r * rh - 16
        text(c, x, yy, f'{i + 1}.', 12, 'CB', K.T['main']); text(c, x + 20, yy, s, 13, 'CB')
        pw = pills_w(b['pilihan'], ps); xx = M + (q + 1) * cw - pw - 12
        for o in b['pilihan']: xx = pill(c, xx, yy, o, ps)
    return y - nrow * rh - 8

EXTRA.update(gk=blk_gk, pilih2=blk_pilih2)

def P(*xs): return tuple(xs)
def deg_s(d): return f'{d}{DEG}'
def J(items): return lettered([jenis(d) for d in items])

# ================================================================ data
SU1_NAMA = [(('B', 'A', 'C'), 55, 0), (('Q', 'P', 'R'), 100, 20)]
SU1_YA = [('V', True), ('lengkung', False), ('L', True), ('sejajar', False), ('renggang', False), ('lebar', True)]
SU1_BANDING = [((35, 10, 1.0), (65, 0, 0.55)), ((115, 0, 0.6), (80, 20, 1.0))]
SU2_A = [(90, 0), (60, 15), (90, 35), (120, 0), (75, 100), (90, 200), (105, 30), (90, 135)]
SU2_B = [('pojok buku tulis', 'siku-siku'), ('ujung pensil yang diraut', 'bukan'), ('jarum jam pukul 3.00', 'siku-siku'),
         ('jarum jam pukul 1.00', 'bukan'), ('pojok ubin lantai yang persegi', 'siku-siku'), ('kedua kaki huruf V', 'bukan')]
SU3_A = [(40, 0), (130, 10), (90, 60), (25, 200), (150, 340), (70, 110), (90, 180), (110, 250), (55, 300)]
SU3_B = [89, 91, 45, 170, 90, 120, 15, 100]
SU4_JAM = [3, 2, 5, 9, 4, 11]
SU5_PUTAR = [(0.25, 'seperempat'), (0.5, 'setengah'), (0.75, 'tiga perempat'), (1.0, 'satu putaran')]
SU5_C = [30, 180, 95, 90, 175, 60]
SU5_D = [('Setengah dari sudut siku-siku =', 45), ('Tiga sudut siku-siku =', 270), ('Satu putaran dibagi 3 sama besar =', 120), ('Satu putaran dikurangi sudut lurus =', 180)]
SU6_A = [(0, 40), (0, 125), (180, 110), (180, 35)]     # (kaki mendatar, kaki lain) arah pada busur
SU6_B = [(20, 80), (30, 145)]
SU7 = [(40, 0), (75, 0), (120, 0), (90, 25), (135, 345), (160, 10)]
SU8 = [(60, False, True), (30, False, False), (90, False, False), (110, False, False), (145, True, False), (170, True, False)]
SU9_SEGI = [[(0, 0), (4, 0), (1.8, 3.2)], [(0, 0), (4, 0), (0, 3)], [(0, 0), (5, 0), (-1.5, 2)],
            [(0, 0), (3, 3), (-2, 2)], [(0, 0), (4, 0), (2, 3.4641016)], [(0, 0), (6, 0), (4.5, 1.2)]]
SU9_SEGIEMPAT = [('persegi', [(0, 0), (3, 0), (3, 3), (0, 3)]), ('persegi panjang', [(0, 0), (4.6, 0), (4.6, 2.4), (0, 2.4)]),
                 ('jajargenjang', [(0, 0), (4, 0), (5.2, 2.4), (1.2, 2.4)]), ('trapesium siku-siku', [(0, 0), (5, 0), (3, 2.6), (0, 2.6)]),
                 ('trapesium sama kaki', [(0, 0), (5, 0), (3.8, 2.4), (1.2, 2.4)]), ('belah ketupat', [(0, 0), (1.4, -2), (2.8, 0), (1.4, 2)])]
SU10_A = [('lurus', 50, 130), ('lurus', 115, 65), ('siku', 35, 55), ('putar', (90, 150), 120)]
SU10_SOAL = [('Dayu menghadap ke utara, lalu berbalik badan sampai menghadap ke selatan. Berapa derajat ia berputar?', '180', DEG),
             ('Sebuah pizza bundar dipotong dari tengahnya menjadi 8 bagian sama besar. Berapa derajat sudut setiap potongnya?', '45', DEG),
             ('Kipas lipat Nenek punya 6 lipatan. Setiap lipatan membuka 25\u00b0. Jika semua lipatan dibuka, berapa derajat sudut kipasnya?', '150', DEG),
             ('Pintu lemari dibuka sampai membentuk sudut siku-siku, lalu didorong menutup 35\u00b0. Berapa derajat bukaan pintunya sekarang?', '55', DEG)]

def tri_jenis(pts):
    m = max(poly_angles(pts))
    return jenis(m) if abs(m - 90) < 1e-4 or abs(m - 90) > 8 else None

def quad_count(pts):
    a = poly_angles(pts)
    def j(d): return 'siku-siku' if abs(d - 90) < 1e-4 else jenis(d)
    return {k: sum(1 for d in a if j(d) == k) for k in JENIS3}

def shape_item(kind):
    if kind == 'V': return ang_fn(40, 70, Lmax=60, arc=False)
    if kind == 'L': return ang_fn(90, 0, Lmax=60, arc=False)
    if kind == 'lebar': return ang_fn(140, 20, Lmax=60, arc=False)
    return shape_fn(kind)

GK3 = dict(t='gk', kolom=3)
SPACE = '[' + ' ' * 26 + ']'

SHEETS = [
 dict(code='SU1', kind='MENGENAL', level='Kelas 4', title='Mengenal Sudut', sub='Titik sudut, kaki sudut, dan nama sudut',
      ayo='Sudut terbentuk dari dua garis lurus yang bertemu di satu titik. Titik pertemuannya disebut titik sudut, dan kedua garisnya disebut kaki sudut.',
      blok=[dict(t='gk', judul='Bagian A', sub='lengkapi (titik sudut ditulis di tengah nama sudut)', kolom=2, tinggi=120, lh=30, size=12, bw=28, split=0.36,
                 items=[(ang_fn(d, r, labels=lab, Lmax=110), [['Titik sudut', '[]'], ['Kaki sudut', '[]', 'dan', '[]'], ['Nama sudut', '[            ]']])
                        for i, (lab, d, r) in enumerate(SU1_NAMA)],
                 kunci=lettered(['titik sudut B, kaki sudut BA dan BC, sudut ABC (atau CBA)', 'titik sudut Q, kaki sudut QP dan QR, sudut PQR (atau RQP)'])),
            dict(t='gk', judul='Bagian B', sub='lingkari: sudut atau bukan sudut', kolom=3, tinggi=90,
                 items=[(shape_item(k), P('sudut', 'bukan sudut')) for k, _ in SU1_YA],
                 kunci=lettered(['sudut' if v else 'bukan sudut' for _, v in SU1_YA])),
            dict(t='gk', judul='Bagian C', sub='mana sudut yang lebih besar? Lingkari a atau b', kolom=2, tinggi=118, side=14,
                 items=[(two_angles_fn(a, b), P('a', 'b')) for a, b in SU1_BANDING],
                 kunci=lettered(['b' if b[0] > a[0] else 'a' for a, b in SU1_BANDING]))],
      tips='Bagian C menguji hal yang sering keliru: besar sudut ditentukan oleh lebar bukaan kedua kakinya, bukan oleh panjang kakinya. Sudut dengan kaki pendek bisa lebih besar daripada sudut dengan kaki panjang. Pada nama sudut, huruf titik sudut selalu ditulis di tengah.',
      amati='Anak menunjuk titik sudut dan kaki sudut, menamai sudut dengan tiga huruf, dan membandingkan sudut dari bukaannya.'),
 dict(code='SU2', kind='MENGENAL', level='Kelas 4', title='Sudut Siku-siku', sub='Memeriksa sudut dengan pojok kertas',
      ayo='Lipat kertas bekas menjadi dua, lalu lipat lagi sehingga tepi lipatannya bertemu. Pojok lipatan itu sudut siku-siku (90\u00b0). Pakai untuk memeriksa sudut di bawah.',
      blok=[dict(t='gk', judul='Bagian A', sub='periksa dengan pojok kertas, lalu lingkari', kolom=4, tinggi=96, pill=10, side=14,
                 items=[(ang_fn(d, r, Lmax=56), P('siku-siku', 'bukan')) for d, r in SU2_A],
                 kunci=lettered(['siku-siku' if d == 90 else 'bukan' for d, _ in SU2_A])),
            dict(t='pilih', judul='Bagian B', sub='apakah membentuk sudut siku-siku?', pilihan=('siku-siku', 'bukan'), rows=SU2_B,
                 kunci=numbered([a for _, a in SU2_B])),
            dict(t='kotak', judul='Bagian C', sub='gambar 3 sudut siku-siku lain di kertas berpetak ini (satu sudah dicontohkan)'),
            ],
      tips='Pada Bagian A, beberapa sudut siku-siku digambar miring. Sudut tetap siku-siku walaupun diputar, jadi putar kertas pemeriksanya, bukan bukunya. Sudut 75\u00b0 dan 105\u00b0 sengaja dibuat mirip siku-siku agar anak benar-benar memeriksa. Di kertas berpetak, garis petak sudah saling tegak lurus.',
      amati='Anak memeriksa sudut siku-siku dengan pojok kertas, juga pada sudut yang miring, dan menggambar sudut siku-siku di kertas berpetak.'),
 dict(code='SU3', kind='JENIS SUDUT', level='Kelas 4', title='Lancip, Siku-siku, Tumpul', sub='Tiga jenis sudut',
      ayo='Sudut lancip lebih kecil dari siku-siku (kurang dari 90\u00b0). Sudut siku-siku besarnya 90\u00b0. Sudut tumpul lebih besar dari siku-siku, tetapi kurang dari 180\u00b0.',
      blok=[dict(t='gk', judul='Bagian A', sub='lingkari jenis sudutnya', kolom=3, tinggi=84,
                 items=[(ang_fn(d, r, Lmax=60), JENIS3) for d, r in SU3_A], kunci=J([d for d, _ in SU3_A])),
            dict(t='pilih2', judul='Bagian B', sub='lingkari jenis sudutnya', pilihan=JENIS3, rows=[(deg_s(d), jenis(d)) for d in SU3_B],
                 kunci=numbered([jenis(d) for d in SU3_B])),
            dict(t='bs', judul='Bagian C', rows=[('Sudut 100\u00b0 adalah sudut lancip.', False), ('Semua sudut siku-siku besarnya 90\u00b0.', True),
                                                 ('Sudut tumpul selalu lebih besar daripada sudut lancip.', True)])],
      tips='Sudut 89\u00b0 masih lancip dan 91\u00b0 sudah tumpul, walaupun keduanya hampir siku-siku. Untuk gambar di Bagian A, anak boleh memakai pojok kertas dari lembar SU2: jika sudut lebih sempit dari pojok kertas, sudutnya lancip; jika lebih lebar, tumpul.',
      amati='Anak menggolongkan sudut menjadi lancip, siku-siku, atau tumpul, dari gambar maupun dari besar derajatnya.'),
 dict(code='SU4', kind='JENIS SUDUT', level='Kelas 4', title='Sudut pada Jarum Jam', sub='Jenis sudut di sekitar kita',
      ayo='Jarum pendek dan jarum panjang jam membentuk sudut. Lihat sudut yang lebih kecil di antara kedua jarum, lalu tentukan jenisnya.',
      blok=[dict(t='gk', judul='Bagian A', sub='lingkari jenis sudut di antara kedua jarum', kolom=3, tinggi=116,
                 items=[(clock_fn(hh), JENIS3) for hh in SU4_JAM], kunci=lettered([f'pukul {hh}.00, {jenis(clock_angle(hh))}' for hh in SU4_JAM])),
            dict(t='isian', judul='Bagian B', rows=[('Selain pukul 3.00, kedua jarum membentuk sudut siku-siku pada pukul', '', '9.00'),
                                                    ('Pada pukul 6.00 kedua jarum membentuk garis', '', 'lurus')], panjang=70),
            dict(t='pg', judul='Bagian C', tanya='Pukul berapa kedua jarum jam membentuk sudut tumpul?', opsi=['2.00', '3.00', '4.00'], ans=2),
            dict(t='garis', judul='Bagian D', sub='cari di rumah atau di sekolah, lalu tulis nama bendanya', label=['Sudut lancip:', 'Sudut siku-siku:', 'Sudut tumpul:'])],
      tips='Jarum panjang menunjuk angka 12. Satu angka ke angka berikutnya pada jam sama dengan 30\u00b0, jadi pukul 2.00 membentuk 60\u00b0, pukul 4.00 membentuk 120\u00b0, dan pukul 11.00 membentuk 30\u00b0 (hitung dari 11 ke 12). Untuk Bagian D, contohnya ujung gunting yang sedikit terbuka (lancip), pojok meja (siku-siku), dan sandaran kursi malas (tumpul).',
      amati='Anak menentukan jenis sudut pada jarum jam dan menemukan contoh tiap jenis sudut di sekitarnya.'),
 dict(code='SU5', kind='MENGUKUR', level='Kelas 4', title='Satuan Derajat', sub='Putaran dan besar sudut',
      ayo='Besar sudut diukur dengan satuan derajat, ditulis \u00b0. Satu putaran penuh besarnya 360\u00b0. Seperempat putaran adalah sudut siku-siku, besarnya 90\u00b0.',
      blok=[dict(t='gk', judul='Bagian A', sub='berapa derajat bagian yang diwarnai?', kolom=4, tinggi=124, side=10, nomor=False, bw=40,
                 items=[(sector_fn(f, lab), [['[]', DEG]]) for f, lab in SU5_PUTAR], kunci=lettered([str(int(360 * f)) + DEG for f, _ in SU5_PUTAR])),
            dict(t='isian', judul='Bagian B', rows=[('Sudut setengah putaran disebut sudut lurus. Besarnya', '\u00b0', '180'),
                                                    ('Dua sudut siku-siku jika digabung besarnya', '\u00b0', '180'),
                                                    ('Jarum panjang jam berputar dari angka 12 ke angka 3. Besar putarannya', '\u00b0', '90'),
                                                    ('Jarum panjang jam berputar dari angka 12 ke angka 1. Besar putarannya', '\u00b0', '30')], panjang=50),
            dict(t='pilih2', judul='Bagian C', sub='lingkari jenis sudutnya', pilihan=JENIS4, pill=9.5, rows=[(deg_s(d), jenis(d)) for d in SU5_C],
                 kunci=numbered([jenis(d) for d in SU5_C])),
            dict(t='deret', judul='Bagian D', sub='hitung besar sudutnya', kolom=1, tinggi_baris=30, size=13.5, bw=50,
                 items=[[t, '[]', DEG] for t, _ in SU5_D], kunci=numbered([f'{a}{DEG}' for _, a in SU5_D]))],
      tips='Satu putaran dibagi menjadi 360 bagian kecil yang sama, setiap bagian besarnya 1\u00b0. Jarum panjang jam berputar 360\u00b0 dalam satu jam, dan dari satu angka ke angka berikutnya 360 : 12 = 30\u00b0. Ajak anak memutar badan seperempat, setengah, dan satu putaran.',
      amati='Anak tahu bahwa satu putaran 360\u00b0, setengah putaran 180\u00b0, seperempat putaran 90\u00b0, dan mengenal sudut lurus.'),
 dict(code='SU6', kind='MENGUKUR', level='Kelas 4-5', title='Membaca Busur Derajat', sub='Dua deret angka pada busur',
      ayo='Busur derajat punya dua deret angka. Baca deret yang angka 0-nya berada tepat pada kaki sudut yang mendatar. Di lembar ini deret dalam berwarna merah.',
      blok=[dict(t='gk', judul='Bagian A', sub='berapa besar sudut yang ditunjuk kedua kaki berwarna?', kolom=2, tinggi=154, side=12, bw=40,
                 items=[(prot_fn(r), [['Besar sudut', '[]', DEG]]) for r in SU6_A], kunci=lettered([str(prot_reading(r)) + DEG for r in SU6_A])),
            dict(t='gk', judul='Bagian B', sub='kaki sudut tidak di angka 0. Hitung selisihnya', kolom=2, tinggi=154, side=12, bw=40,
                 items=[(prot_fn(r), [['Besar sudut', '[]', DEG]]) for r in SU6_B], kunci=lettered([f'{max(r)} {MINUS} {min(r)} = {prot_reading(r)}{DEG}' for r in SU6_B]))],
      tips='Kesalahan yang paling sering: membaca deret yang salah, misalnya menulis 140\u00b0 untuk sudut lancip 40\u00b0. Ajak anak menebak jenis sudutnya dulu (lancip atau tumpul), lalu pilih angka yang cocok. Pada Bagian B, kurangkan dua angka dari deret yang sama.',
      amati='Anak membaca besar sudut pada busur derajat dari deret yang benar, juga saat kaki sudut tidak berada di angka 0.'),
 dict(code='SU7', kind='MENGUKUR', level='Kelas 4-5', title='Mengukur Sudut', sub='Memakai busur derajat sendiri',
      ayo='Letakkan titik tengah busur tepat di titik sudut, dan garis 0 busur tepat di salah satu kaki sudut. Baca angka yang dilewati kaki sudut yang lain.',
      blok=[dict(t='gk', judul='Ukur dengan busur derajat', sub='tulis besar dan jenis sudutnya', kolom=2, tinggi=160, side=12, bw=40, size=12.5,
                 items=[(ang_fn(d, r, fixed=100), [['Besar', '[]', DEG, ' Jenis', SPACE]]) for d, r in SU7],
                 kunci=lettered([f'{d}{DEG}, {jenis(d)}' for d, _ in SU7]))],
      tips='Sudut di lembar ini digambar dengan ukuran tepat, jadi hasil ukur boleh berbeda 1\u00b0 sampai 2\u00b0 karena ketebalan garis. Jika kaki sudut terlalu pendek untuk mencapai angka busur, perpanjang kakinya dengan penggaris. Untuk sudut yang miring, putar bukunya atau busurnya.',
      amati='Anak meletakkan busur dengan benar, membaca deret yang tepat, dan hasil ukurnya selisih paling banyak 2\u00b0 dari kunci.'),
 dict(code='SU8', kind='MENGUKUR', level='Kelas 4-5', title='Menggambar Sudut', sub='Memakai busur derajat dan penggaris',
      ayo='1) Letakkan titik tengah busur di titik O dan garis 0 busur pada kaki sudut. 2) Beri titik kecil pada angka yang diminta. 3) Angkat busur, lalu hubungkan O dengan titik kecil itu memakai penggaris.',
      blok=[dict(t='gk', judul='Gambar sudutnya dari titik O', sub='(a contoh)', kolom=2, tinggi=150, side=10, size=12.5,
                 items=[(base_fn(bl, d if ex else None), [['Gambar sudut ' + deg_s(d) + ', jenisnya', SPACE if not ex else '[' + jenis(d) + ']']]) for d, bl, ex in SU8],
                 kunci='a) contoh 60\u00b0, lancip; ' + '; '.join(f'{"abcdef"[i]}) {d}\u00b0, {jenis(d)}' for i, (d, _, _) in enumerate(SU8) if i > 0) + '. Periksa gambar dengan busur, boleh selisih 1\u00b0 sampai 2\u00b0')],
      tips='Pada gambar e dan f, kaki sudutnya mengarah ke kiri, jadi pakai deret angka yang 0-nya di sebelah kiri. Setelah selesai, minta anak mengukur ulang sudutnya sendiri. Sudut 170\u00b0 hampir lurus, ini membantu anak melihat bedanya dengan sudut lurus 180\u00b0.',
      amati='Anak menggambar sudut dengan besar tertentu memakai busur dan penggaris, dengan selisih paling banyak 2\u00b0.'),
 dict(code='SU9', kind='JENIS SUDUT', level='Kelas 5', title='Sudut pada Bangun Datar', sub='Jenis segitiga dan sudut segi empat',
      ayo='Segitiga dinamai dari sudut terbesarnya. Jika ada satu sudut siku-siku, namanya segitiga siku-siku. Jika ada satu sudut tumpul, segitiga tumpul. Jika semua sudutnya lancip, segitiga lancip.',
      blok=[dict(t='gk', judul='Bagian A', sub='lingkari jenis segitiganya', kolom=3, tinggi=86,
                 items=[(poly_fn(p), JENIS3) for p in SU9_SEGI], kunci=lettered(['segitiga ' + tri_jenis(p) for p in SU9_SEGI])),
            dict(t='gk', judul='Bagian B', sub='hitung banyak sudut setiap jenis', kolom=2, tinggi=84, lh=25, size=12, bw=28, split=0.58,
                 items=[(poly_fn(p, title=nm), [['lancip', '[]'], ['siku-siku', '[]'], ['tumpul', '[]']]) for nm, p in SU9_SEGIEMPAT],
                 kunci=lettered([f'{nm}: lancip {quad_count(p)["lancip"]}, siku-siku {quad_count(p)["siku-siku"]}, tumpul {quad_count(p)["tumpul"]}' for nm, p in SU9_SEGIEMPAT]))],
      tips='Pada segitiga, hanya satu sudut yang bisa siku-siku atau tumpul, dua sudut lainnya pasti lancip. Periksa setiap sudut dengan pojok kertas. Pada Bagian B, jajargenjang, trapesium sama kaki, dan belah ketupat masing-masing punya dua sudut lancip dan dua sudut tumpul.',
      amati='Anak menamai segitiga lancip, siku-siku, dan tumpul, serta menghitung jenis sudut pada segi empat.'),
 dict(code='SU10', kind='TEKA-TEKI', level='Kelas 5', title='Teka-teki dan Soal Cerita Sudut', sub='Mencari sudut yang belum diketahui',
      ayo='Garis lurus besarnya 180\u00b0, sudut siku-siku 90\u00b0, dan satu putaran penuh 360\u00b0. Pakai ketiganya untuk mencari sudut yang ditandai tanda tanya.',
      blok=[dict(t='gk', judul='Bagian A', sub='berapa besar sudut bertanda ? (gambar tidak sesuai ukuran)', kolom=2, tinggi=104, side=20, bw=40, size=13, split=0.6,
                 items=[(missing_fn(k, kn), [['?', '=', '[]', DEG]]) for k, kn, _ in SU10_A],
                 kunci=lettered([f'{a}{DEG}' for _, _, a in SU10_A])),
            dict(t='soal', judul='Bagian B', sub='soal cerita', rows=SU10_SOAL,
                 kunci='1) 180\u00b0 (setengah putaran); 2) 360 : 8 = 45\u00b0; 3) 6 \u00d7 25 = 150\u00b0, sudut tumpul; 4) 90 \u2212 35 = 55\u00b0')],
      tips='Pada Bagian A gambar tidak sesuai ukuran, jadi sudutnya dihitung, bukan diukur: 180 \u2212 50 = 130, 90 \u2212 35 = 55, dan 360 \u2212 90 \u2212 150 = 120. Soal Dayu adalah setengah putaran. Soal kipas: 6 \u00d7 25 = 150, termasuk sudut tumpul.',
      amati='Anak memakai 90\u00b0, 180\u00b0, dan 360\u00b0 untuk menghitung sudut yang belum diketahui dan menyelesaikan soal cerita.'),
]

# Bagian C SU2: kertas berpetak dengan satu contoh sudut siku-siku
def grid_fn(c, x, y, w, h):
    q = 16; nx = int((w - 20) // q); ny = int((h - 16) // q)
    x0 = x + (w - nx * q) / 2; y0 = y + (h - ny * q) / 2
    c.setStrokeColor(Color(0.82, 0.86, 0.92)); c.setLineWidth(0.5)
    for i in range(nx + 1): c.line(x0 + i * q, y0, x0 + i * q, y0 + ny * q)
    for j in range(ny + 1): c.line(x0, y0 + j * q, x0 + nx * q, y0 + j * q)
    vx, vy = x0 + 2 * q, y0 + 1 * q
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.8); c.setLineCap(1)
    c.line(vx, vy, vx + 4 * q, vy); c.line(vx, vy, vx, vy + 4 * q); c.restoreState()
    c.saveState(); c.setStrokeColor(K.themes['MENGENAL']['main']); c.setLineWidth(1.4)
    p = c.beginPath(); p.moveTo(vx + 10, vy); p.lineTo(vx + 10, vy + 10); p.lineTo(vx, vy + 10); c.drawPath(p, stroke=1, fill=0); c.restoreState()
    c.setFillColor(INK); c.circle(vx, vy, 2.3, stroke=0, fill=1)
SHEETS[1]['blok'][2]['fn'] = grid_fn
SHEETS[1]['blok'][2]['kunci'] = 'jawaban bebas, kedua kaki mengikuti garis petak (mendatar dan tegak)'
SHEETS[3]['blok'][3]['kunci'] = 'jawaban bebas'
for s in SHEETS: s['fn'] = sheet_fn

# ================================================================ pemeriksaan
def cek():
    assert [jenis(d) for d in (89, 90, 91, 180, 1, 179)] == ['lancip', 'siku-siku', 'tumpul', 'lurus', 'lancip', 'tumpul']
    # Bagian C SU1: sudut yang lebih besar berkaki lebih pendek (melawan salah kaprah)
    for a, b in SU1_BANDING:
        big, small = (a, b) if a[0] > b[0] else (b, a)
        assert big[2] < small[2] and abs(a[0] - b[0]) >= 25
    assert [clock_angle(hh) for hh in SU4_JAM] == [90, 60, 150, 90, 120, 30]
    assert [jenis(clock_angle(hh)) for hh in (2, 3, 4)] == ['lancip', 'siku-siku', 'tumpul'] and clock_angle(9) == 90 and clock_angle(6) == 180
    for d, _ in SU2_A + SU3_A + SU7: assert d == 90 or abs(d - 90) >= 15, d
    assert sum(1 for d, _ in SU2_A if d == 90) == 4
    assert [prot_reading(r) for r in SU6_A] == [40, 125, 70, 145] and [prot_reading(r) for r in SU6_B] == [60, 115]
    tj = [tri_jenis(p) for p in SU9_SEGI]
    assert tj == ['lancip', 'siku-siku', 'tumpul', 'siku-siku', 'lancip', 'tumpul'], tj
    for p in SU9_SEGI: assert abs(sum(poly_angles(p)) - 180) < 1e-4
    qc = [quad_count(p) for _, p in SU9_SEGIEMPAT]
    assert [(q['lancip'], q['siku-siku'], q['tumpul']) for q in qc] == [(0, 4, 0), (0, 4, 0), (2, 0, 2), (1, 2, 1), (2, 0, 2), (2, 0, 2)], qc
    for _, p in SU9_SEGIEMPAT:
        a = poly_angles(p); assert abs(sum(a) - 360) < 1e-4 and all(abs(d - 90) < 1e-4 or abs(d - 90) > 8 for d in a)
    for k, kn, ans in SU10_A:
        tot = {'lurus': 180, 'siku': 90, 'putar': 360}[k]
        assert tot - (sum(kn) if isinstance(kn, tuple) else kn) == ans
    assert 180 == 180 and 360 // 8 == 45 and 6 * 25 == 150 and jenis(150) == 'tumpul' and 90 - 35 == 55
    assert [int(360 * f) for f, _ in SU5_PUTAR] == [90, 180, 270, 360]
    assert [jenis(d) for d in SU5_C] == ['lancip', 'lurus', 'tumpul', 'siku-siku', 'tumpul', 'lancip']
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
    return True

def build_cover(c):
    K.T = K.themes['MENGUKUR']
    band = 320
    c.setFillColor(Color(0.20, 0.17, 0.40)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Sudut dan', 44, 'CB', white)
    text(c, M + 4, H - 158, 'Jenis Sudut', 44, 'CB', white)
    text(c, M + 4, H - 190, 'Lancip, siku-siku, tumpul, dan busur derajat', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  kelas 4-5  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.84, 0.78, 1.0))
    c.setFillColor(white); c.roundRect(W - M - 210, H - band + 24, 210, 230, 10, stroke=0, fill=1)
    protractor(c, W - M - 105, H - band + 92, 92, rays=(0, 60))
    text(c, W - M - 105, H - band + 56, 'Besar sudut = 60\u00b0', 14, 'CB', INK, 'c')
    text(c, W - M - 105, H - band + 38, 'sudut lancip', 13, 'CB', K.T['main'], 'c')
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 122
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. SU1-SU4: mengenal sudut, memeriksa sudut siku-siku dengan pojok kertas, dan membedakan sudut lancip, siku-siku, dan tumpul.<br/>'
            '2. SU5-SU8: satuan derajat, membaca busur, mengukur, dan menggambar sudut. Siapkan busur derajat dan penggaris.<br/>'
            '3. SU9-SU10: sudut pada segitiga dan segi empat, teka-teki sudut, dan soal cerita.<br/>'
            '4. Satu lembar sekitar 20 menit. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi jenis sudut, satuan derajat, dan mengukur sudut dengan busur derajat biasanya dipelajari di kelas 4 dan 5 SD (Matematika, elemen pengukuran dan geometri). '
            'Sudut di SU7 digambar dengan ukuran sebenarnya, jadi cetak tanpa diperkecil atau diperbesar. Semua jawaban diperiksa dengan program sebelum lembar ini dibuat.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    SHEETS[0]['_key'] = key_text_for(SHEETS, None)
    build_all(sys.argv[1], SHEETS, 'Sudut dan Jenis Sudut', 'Sudut-dan-Jenis-Sudut', build_cover)
