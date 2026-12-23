# -*- coding: utf-8 -*-
# deswara.id/worksheet: Motorik Halus TK/PAUD (MH1-MH10), usia 4-6 tahun.
# Menjiplak, labirin, menggunting, dan menyambung titik. Semua gambar dibuat sendiri dengan reportlab.
# Labirin dibuat program (setiap labirin hanya punya satu jalan) dan jawabannya digambar di halaman Jawaban Labirin.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tk import *

K.series = 'MOTORIK HALUS TK/PAUD'
K.themes = {
 'MENJIPLAK':   dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'LABIRIN':     dict(main=Color(0.25, 0.45, 0.82), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
 'MENGGUNTING': dict(main=Color(0.89, 0.38, 0.27), tint=Color(1.0, 0.94, 0.91), mid=Color(0.98, 0.76, 0.68)),
 'SAMBUNG TITIK': dict(main=Color(0.55, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'JARI KUAT':   dict(main=Color(0.93, 0.55, 0.12), tint=Color(1.0, 0.95, 0.87), mid=Color(0.99, 0.80, 0.55)),
}
K.T = K.themes['MENJIPLAK']
DARK = Color(0.30, 0.32, 0.36)

# ================================================================ gambar kecil
def siput(c, cx, cy, s, col=None):
    """siput tanpa pola cangkang (pola spiral ditebalkan anak); cx, cy = pusat cangkang"""
    u = s / 2.0
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.3); c.setLineJoin(1); c.setLineCap(1)
    body = [(cx - 1.05 * u, cy - 0.78 * u), (cx + 1.25 * u, cy - 0.78 * u), (cx + 1.35 * u, cy - 0.2 * u), (cx + 1.1 * u, cy + 0.2 * u),
            (cx + 0.75 * u, cy - 0.5 * u), (cx - 1.0 * u, cy - 0.55 * u)]
    solid_path(c, body, 1.3, INK, True, col or Color(0.95, 0.80, 0.55))
    c.setStrokeColor(INK); c.line(cx + 1.05 * u, cy + 0.15 * u, cx + 1.0 * u, cy + 0.55 * u); c.line(cx + 1.25 * u, cy + 0.12 * u, cx + 1.4 * u, cy + 0.5 * u)
    c.setFillColor(INK); c.circle(cx + 1.0 * u, cy + 0.58 * u, 0.06 * u, stroke=0, fill=1); c.circle(cx + 1.41 * u, cy + 0.53 * u, 0.06 * u, stroke=0, fill=1)
    c.setFillColor(Color(1.0, 0.92, 0.80)); c.circle(cx, cy, 0.78 * u, stroke=1, fill=1)
    c.restoreState()

def spiral_pts(cx, cy, r0, r1, turns, a0=90, n=160, cw=False):
    pts = []
    for i in range(n + 1):
        t = i / n
        a = math.radians(a0 + (-1 if cw else 1) * 360 * turns * t)
        r = r0 + (r1 - r0) * t
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def mobil(c, cx, cy, s, col=None):
    u = s / 2.0
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.2); c.setLineJoin(1)
    solid_path(c, [(cx - u, cy - 0.3 * u), (cx + u, cy - 0.3 * u), (cx + u, cy + 0.15 * u), (cx + 0.55 * u, cy + 0.2 * u),
                   (cx + 0.3 * u, cy + 0.65 * u), (cx - 0.45 * u, cy + 0.65 * u), (cx - 0.7 * u, cy + 0.2 * u), (cx - u, cy + 0.15 * u)], 1.2, INK, True, col or RED)
    c.setFillColor(LBLUE); c.rect(cx - 0.4 * u, cy + 0.22 * u, 0.32 * u, 0.32 * u, stroke=1, fill=1); c.rect(cx + 0.0 * u, cy + 0.22 * u, 0.32 * u, 0.32 * u, stroke=1, fill=1)
    c.setFillColor(DARK)
    for k in (-0.55, 0.55): c.circle(cx + k * u, cy - 0.32 * u, 0.24 * u, stroke=1, fill=1)
    c.setFillColor(GRAY)
    for k in (-0.55, 0.55): c.circle(cx + k * u, cy - 0.32 * u, 0.09 * u, stroke=0, fill=1)
    c.restoreState()

def anak(c, cx, cy, r, shirt, hair='pendek'):
    """kepala dan bahu anak (wajah senang)"""
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1)
    c.setFillColor(shirt); p = c.beginPath(); p.moveTo(cx - 1.25 * r, cy - 1.75 * r); p.curveTo(cx - 1.2 * r, cy - 0.9 * r, cx + 1.2 * r, cy - 0.9 * r, cx + 1.25 * r, cy - 1.75 * r); p.close(); c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(HAIRC)
    if hair == 'panjang': c.roundRect(cx - 1.08 * r, cy - 0.95 * r, 2.16 * r, 1.6 * r, 0.5 * r, stroke=1, fill=1)
    c.circle(cx, cy + 0.12 * r, 1.04 * r, stroke=1, fill=1)
    c.restoreState()
    face(c, cx, cy - 0.06 * r, 0.92 * r, 'senang')

HAIRC = Color(0.25, 0.17, 0.12)

def arrow(c, x0, y0, x1, y1, col=None, w=2.2):
    col = col or K.T['main']
    c.saveState(); c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(w); c.setLineCap(1)
    c.line(x0, y0, x1, y1)
    a = math.atan2(y1 - y0, x1 - x0); L = 9
    poly(c, [(x1, y1), (x1 - L * math.cos(a - 0.45), y1 - L * math.sin(a - 0.45)), (x1 - L * math.cos(a + 0.45), y1 - L * math.sin(a + 0.45))], col, stroke=False)
    c.restoreState()

def heart_pts(cx, cy, s, n=80):
    pts = []
    for i in range(n + 1):
        t = math.pi * 2 * i / n
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s / 34, cy + (y + 2.5) * s / 34))
    return pts

def shape_pts(kind, cx, cy, s):
    r = s / 2
    if kind == 'lingkaran': return arc_pts(cx, cy, r * 0.92, r * 0.92, 90, 450, 64)
    if kind == 'segitiga': return [(cx, cy + r * 0.92), (cx + r * 0.95, cy - r * 0.78), (cx - r * 0.95, cy - r * 0.78), (cx, cy + r * 0.92)]
    if kind == 'persegi': return [(cx - r * 0.8, cy + r * 0.8), (cx + r * 0.8, cy + r * 0.8), (cx + r * 0.8, cy - r * 0.8), (cx - r * 0.8, cy - r * 0.8), (cx - r * 0.8, cy + r * 0.8)]
    if kind == 'belah ketupat': return [(cx, cy + r), (cx + r * 0.7, cy), (cx, cy - r), (cx - r * 0.7, cy), (cx, cy + r)]
    if kind == 'bintang':
        p = star_pts(cx, cy - r * 0.05, r * 0.98, r * 0.42); return p + [p[0]]
    if kind == 'hati': return heart_pts(cx, cy, s * 0.95)
    raise KeyError(kind)

# ================================================================ MH1 Jejak Binatang
def p_mh1(c, sh, y, ybot):
    y = instr(c, y, 'Tebalkan garis titik-titik dengan pensil. Mulai dari titik hijau, ikuti jejaknya sampai ujung.')
    n = 4; gap = 10
    bh = (y - ybot - (n - 1) * gap) / n
    names = ['lebah terbang berputar-putar', 'bola memantul ke ember', 'cangkang siput yang melingkar', 'mobil lewat jalan bukit']
    for i in range(n):
        yt = y - i * (bh + gap); mid = yt - bh / 2
        card(c, M, yt - bh, W - 2 * M, bh, K.T['tint'], K.T['mid'])
        text(c, W - M - 10, yt - bh + 6, names[i], 9.5, 'CI', MUTED, 'r')
        x0, x1 = M + 70, W - M - 72
        if i == 0:
            icon(c, 'lebah', M + 34, mid + 4, 44); icon(c, 'bunga', W - M - 36, mid + 2, 50)
            N = 5; R = min(24, bh * 0.28); b = (x1 - x0 - 2 * R) / (N * 2 * math.pi)
            pts = [(x0 + R + b * t - R * math.sin(t), mid - R * math.cos(t) + 4) for t in [k * N * 2 * math.pi / 300 for k in range(301)]]
            pts = [(x0, mid - R + 4)] + pts[1:]
            dashed_path(c, pts, 2.6, TRACE, 6)
        elif i == 1:
            icon(c, 'bola', M + 34, mid + 22, 34); icon(c, 'ember', W - M - 36, mid - 16, 46)
            base = mid - bh * 0.30
            widths = [120, 100, 82, 66, 52]; hs = [bh * 0.58, bh * 0.45, bh * 0.34, bh * 0.25, bh * 0.17]
            sc = (x1 - 10 - x0) / sum(widths)
            pts = []; xx = x0
            for w_, h_ in zip(widths, hs):
                w_ *= sc
                for k in range(31):
                    t = k / 30
                    if pts and k == 0: continue
                    pts.append((xx + w_ * t, base + h_ * 4 * t * (1 - t) if pts else base + h_ * (1 - t * t) if t < 0 else base + h_ * 4 * t * (1 - t)))
                xx += w_
            pts[0] = (x0, base); pts = [(x0 - 18, mid + 12), (x0, base + bh * 0.25)] + pts[2:]
            dashed_path(c, pts, 2.6, TRACE, 6)
        elif i == 2:
            sx = [M + 95, M + 260, M + 425]
            sr = min(30, bh * 0.36)
            for k, xx in enumerate(sx):
                siput(c, xx, mid + 4, sr * 2.5, [Color(0.95, 0.80, 0.55), Color(0.86, 0.90, 0.60), Color(0.96, 0.75, 0.70)][k])
                dashed_path(c, spiral_pts(xx, mid + 4, 2, sr * 0.88, 2.6, 0), 2.4, TRACE, 5)
        else:
            mobil(c, M + 34, mid - bh * 0.22 + 10, 44, RED); icon(c, 'rumah', W - M - 38, mid - 2, 54)
            yl, yh = mid - bh * 0.22, mid + bh * 0.22
            seg = (x1 - x0) / 9.0
            pts = [(x0, yl), (x0 + seg, yl), (x0 + 2 * seg, yh), (x0 + 3 * seg, yh), (x0 + 4 * seg, yl), (x0 + 5 * seg, yl),
                   (x0 + 6 * seg, yh), (x0 + 7 * seg, yh), (x0 + 8 * seg, yl), (x1, yl)]
            dashed_path(c, pts, 2.6, TRACE, 6)

# ================================================================ MH2 Bentuk
MH2_SHAPES = ['lingkaran', 'segitiga', 'persegi', 'belah ketupat', 'bintang', 'hati']

def p_mh2(c, sh, y, ybot):
    y = instr(c, y, 'Tebalkan bentuk besar dan bentuk kecil. Lalu gambar sendiri bentuk yang sama di kotak kosong.')
    n = len(MH2_SHAPES); gap = 6
    rh = (y - ybot - (n - 1) * gap) / n
    for i, kd in enumerate(MH2_SHAPES):
        yt = y - i * (rh + gap); mid = yt - rh / 2
        card(c, M, yt - rh, W - 2 * M, rh, white, K.T['mid'])
        text(c, M + 12, mid - 4, kd, 12, 'CB', K.T['main'])
        s = rh * 0.78
        pts = shape_pts(kd, M + 175, mid, s); dashed_path(c, pts, 2.6, TRACE, 6)
        pts = shape_pts(kd, M + 285, mid, s * 0.62); dashed_path(c, pts, 2.2, TRACE, 5)
        bx = M + 345; c.saveState(); c.setStrokeColor(K.T['mid']); c.setDash(3, 3); c.setLineWidth(1)
        c.roundRect(bx, yt - rh + 6, W - M - 10 - bx, rh - 12, 7, stroke=1, fill=0); c.restoreState()
        text(c, W - M - 16, yt - rh + 10, 'gambar sendiri', 8.5, 'CI', MUTED, 'r')

# ================================================================ MH3 Jiplak Gambar
def outline_rumah(x, y, w, h):
    L = x + w * 0.18; R = x + w * 0.82; B = y + h * 0.06; T = y + h * 0.55
    return [[(L, T), (L, B), (R, B), (R, T)],
            [(x + w * 0.1, T), (x + w * 0.5, y + h * 0.92), (x + w * 0.9, T), (x + w * 0.1, T)],
            [(x + w * 0.42, B), (x + w * 0.42, y + h * 0.36), (x + w * 0.58, y + h * 0.36), (x + w * 0.58, B)],
            [(x + w * 0.24, y + h * 0.3), (x + w * 0.36, y + h * 0.3), (x + w * 0.36, y + h * 0.44), (x + w * 0.24, y + h * 0.44), (x + w * 0.24, y + h * 0.3)],
            [(x + w * 0.64, y + h * 0.3), (x + w * 0.76, y + h * 0.3), (x + w * 0.76, y + h * 0.44), (x + w * 0.64, y + h * 0.44), (x + w * 0.64, y + h * 0.3)]]

def outline_perahu(x, y, w, h):
    return [[(x + w * 0.06, y + h * 0.3), (x + w * 0.94, y + h * 0.3), (x + w * 0.78, y + h * 0.08), (x + w * 0.22, y + h * 0.08), (x + w * 0.06, y + h * 0.3)],
            [(x + w * 0.5, y + h * 0.3), (x + w * 0.5, y + h * 0.95)],
            [(x + w * 0.5, y + h * 0.9), (x + w * 0.85, y + h * 0.38), (x + w * 0.5, y + h * 0.38)],
            [(x + w * 0.46, y + h * 0.8), (x + w * 0.2, y + h * 0.38), (x + w * 0.46, y + h * 0.38)]]

def outline_payung(x, y, w, h):
    cx = x + w / 2; cy = y + h * 0.5; r = w * 0.44
    top = arc_pts(cx, cy, r, h * 0.42, 180, 0, 40)
    sc = []
    for k in range(4):
        a = cx + r - k * r / 2; b = a - r / 2
        sc += arc_pts((a + b) / 2, cy, r / 4, h * 0.07, 0, 180 if False else -180, 12)[1:] if sc else arc_pts((a + b) / 2, cy, r / 4, h * 0.07, 0, -180, 12)
    hand = [(cx, cy), (cx, y + h * 0.16)] + arc_pts(cx - w * 0.07, y + h * 0.16, w * 0.07, w * 0.07, 0, -180, 16)
    return [top + sc, hand]

def outline_ikan(x, y, w, h):
    cx = x + w * 0.42; cy = y + h * 0.5
    body = arc_pts(cx, cy, w * 0.34, h * 0.3, 20, 340, 50)
    tail = [body[-1], (x + w * 0.94, y + h * 0.78), (x + w * 0.94, y + h * 0.22), body[0]]
    eye = arc_pts(x + w * 0.24, y + h * 0.56, w * 0.04, w * 0.04, 0, 360, 16)
    fin = arc_pts(x + w * 0.2, cy, w * 0.12, h * 0.22, 50, -50, 18)
    return [body, tail, eye, fin]

MH3_PICS = [('rumah', outline_rumah), ('perahu', outline_perahu), ('payung', outline_payung), ('ikan', outline_ikan)]

def p_mh3(c, sh, y, ybot):
    y = instr(c, y, 'Tebalkan garis titik-titik sampai gambarnya jadi. Setelah itu warnai gambarnya.')
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = (y - ybot - gap) / 2
    for i, (nm, fn) in enumerate(MH3_PICS):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, white, K.T['mid'])
        text(c, x + cw - 12, yt - ch + 10, nm, 10, 'CI', MUTED, 'r')
        s = min(cw, ch) - 40
        for k, pts in enumerate(fn(x + (cw - s) / 2, yt - ch + (ch - s) / 2, s, s)):
            dashed_path(c, pts, 2.6, TRACE, 6, start=(len(pts) > 6 or k == 0))

# ================================================================ MH4 Garis kusut
def tangle(rng, starts, ends, perm, vertical, spread):
    curves = []
    for i, p0 in enumerate(starts):
        p3 = ends[perm[i]]
        if vertical:
            dy = p3[1] - p0[1]
            p1 = (p0[0] + rng.uniform(-spread, spread), p0[1] + dy * 0.35)
            p2 = (p3[0] + rng.uniform(-spread, spread), p0[1] + dy * 0.65)
        else:
            dx = p3[0] - p0[0]
            p1 = (p0[0] + dx * 0.35, p0[1] + rng.uniform(-spread, spread))
            p2 = (p0[0] + dx * 0.65, p3[1] + rng.uniform(-spread, spread))
        curves.append(bez(p0, p1, p2, p3, 60))
    return curves

MH4_BAL = [RED, BLUE, GREEN]; MH4_BAL_N = ['merah', 'biru', 'hijau']
MH4_PERM_A = [2, 0, 1]                # balon ke-i menuju anak nomor PERM+1
MH4_KITE = [YELLOW, RED, GREEN, BLUE]; MH4_KITE_N = ['kuning', 'merah', 'hijau', 'biru']
MH4_PERM_B = [3, 2, 0, 1]             # anak ke-i memegang layang-layang PERM
MH4_SHIRT = [Color(0.95, 0.55, 0.70), Color(0.30, 0.65, 0.45), Color(0.98, 0.70, 0.20), Color(0.55, 0.60, 0.95)]

def kite(c, cx, cy, s, col):
    u = s / 2
    solid_path(c, [(cx, cy + u), (cx + 0.65 * u, cy + 0.1 * u), (cx, cy - u), (cx - 0.65 * u, cy + 0.1 * u)], 1.2, INK, True, col)
    c.setStrokeColor(INK); c.setLineWidth(0.8); c.line(cx, cy + u, cx, cy - u); c.line(cx - 0.65 * u, cy + 0.1 * u, cx + 0.65 * u, cy + 0.1 * u)

def p_mh4(c, sh, y, ybot):
    rng = random.Random(4)
    y = sub(c, y, 'Ikuti tali balon dengan jari, dari balon sampai ke anak. Tulis nomor anaknya di kotak.', 1)
    h1 = (y - ybot) * 0.48
    card(c, M, y - h1, W - 2 * M, h1, K.T['tint'], K.T['mid'])
    xs = [M + 110 + k * 150 for k in range(3)]
    top = y - 62; bot = y - h1 + 70
    for k, xx in enumerate(xs):
        icon(c, 'balon', xx, top + 18, 50, MH4_BAL[k])
        abox(c, xx + 26, top + 2, 30, 26, dashed=True)
        anak(c, xx, bot - 22, 17, MH4_SHIRT[k], 'panjang' if k == 1 else 'pendek')
        number_bubble(c, xx + 36, bot - 20, str(k + 1), r=11, size=13)
    starts = [(xx, top - 6) for xx in xs]; ends = [(xx, bot + 2) for xx in xs]
    for pts in tangle(rng, starts, ends, MH4_PERM_A, True, 120):
        solid_path(c, pts, 1.8, DARK)
    y -= h1 + 12
    y = sub(c, y, 'Layang-layang siapa? Ikuti talinya. Warnai baju anak sama dengan warna layang-layangnya.', 2)
    h2 = y - ybot
    card(c, M, y - h2, W - 2 * M, h2, K.T['tint'], K.T['mid'])
    ys = [y - 32 - k * (h2 - 64) / 3 for k in range(4)]
    for k, yy in enumerate(ys):
        anak(c, M + 40, yy + 6, 13, white, 'panjang' if k % 2 else 'pendek')
        number_bubble(c, M + 78, yy + 10, str(k + 1), r=10, size=12)
        kite(c, W - M - 40, yy, 40, MH4_KITE[k])
    starts = [(M + 92, yy) for yy in ys]; ends = [(W - M - 66, yy) for yy in ys]
    for pts in tangle(rng, starts, ends, MH4_PERM_B, False, 70):
        solid_path(c, pts, 1.8, DARK)

# ================================================================ MH5 Labirin
def make_maze(cols, rows, seed):
    rng = random.Random(seed)
    walls = {(x, y): {'N', 'S', 'E', 'W'} for x in range(cols) for y in range(rows)}
    D_ = {'N': (0, 1, 'S'), 'S': (0, -1, 'N'), 'E': (1, 0, 'W'), 'W': (-1, 0, 'E')}
    stack = [(0, 0)]; seen = {(0, 0)}
    while stack:
        x, y = stack[-1]
        nb = [(d, x + dx, y + dy, o) for d, (dx, dy, o) in D_.items() if (x + dx, y + dy) in walls and (x + dx, y + dy) not in seen]
        if not nb: stack.pop(); continue
        d, nx, ny, o = rng.choice(nb)
        walls[(x, y)].discard(d); walls[(nx, ny)].discard(o); seen.add((nx, ny)); stack.append((nx, ny))
    return walls

def solve_maze(walls, start, end):
    D_ = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)}
    prev = {start: None}; q = [start]
    while q:
        cur = q.pop(0)
        if cur == end: break
        for d, (dx, dy) in D_.items():
            if d not in walls[cur]:
                nx = (cur[0] + dx, cur[1] + dy)
                if nx not in prev: prev[nx] = cur; q.append(nx)
    path_ = []; cur = end
    while cur: path_.append(cur); cur = prev[cur]
    return path_[::-1]

def count_paths_ok(walls, cols, rows):
    # labirin sempurna: banyak lorong terbuka = banyak sel - 1 (satu jalan antara dua sel)
    opened = sum(len({'N', 'S', 'E', 'W'} - w) for w in walls.values()) // 2
    return opened == cols * rows - 1

MAZES = [dict(cols=7, rows=4, seed=210, start=(0, 3), end=(6, 0), a='lebah', b='bunga'),
         dict(cols=10, rows=6, seed=11, start=(0, 5), end=(9, 0), a='anak', b='rumah')]

def draw_maze(c, mz, x, y, cs, sol=False, lw=3.0):
    walls = make_maze(mz['cols'], mz['rows'], mz['seed'])
    cols, rows = mz['cols'], mz['rows']
    c.saveState(); c.setStrokeColor(K.themes['LABIRIN']['main']); c.setLineWidth(lw); c.setLineCap(1)
    for (i, j), ws in walls.items():
        x0 = x + i * cs; y0 = y + j * cs
        if 'S' in ws: c.line(x0, y0, x0 + cs, y0)
        if 'N' in ws and not (i, j) == mz['start'] and not (j == rows - 1 and (i, j) == mz['start']): c.line(x0, y0 + cs, x0 + cs, y0 + cs)
        if 'W' in ws and (i, j) != mz['start']: c.line(x0, y0, x0, y0 + cs)
        if 'E' in ws and (i, j) != mz['end']: c.line(x0 + cs, y0, x0 + cs, y0 + cs)
    if 'N' in walls[mz['start']]:
        i, j = mz['start']; c.line(x + i * cs, y + (j + 1) * cs, x + (i + 1) * cs, y + (j + 1) * cs)
    c.restoreState()
    if sol:
        pts = [(x + (i + 0.5) * cs, y + (j + 0.5) * cs) for i, j in solve_maze(walls, mz['start'], mz['end'])]
        si, sj = mz['start']; ei, ej = mz['end']
        pts = [(x + si * cs - cs * 0.4, pts[0][1])] + pts + [(x + (ei + 1) * cs + cs * 0.4, pts[-1][1])]
        solid_path(c, pts, max(2, cs * 0.12), RED)
    return walls

def maze_ends(c, mz, x, y, cs, s):
    si, sj = mz['start']; ei, ej = mz['end']
    for nm, px, py in [(mz['a'], x - s * 0.62, y + (sj + 0.5) * cs), (mz['b'], x + mz['cols'] * cs + s * 0.62, y + (ej + 0.5) * cs)]:
        if nm == 'anak': anak(c, px, py + s * 0.12, s * 0.3, Color(0.95, 0.55, 0.70), 'panjang')
        else: icon(c, nm, px, py, s)

def p_mh5(c, sh, y, ybot):
    y = instr(c, y, 'Cari jalan dari gambar di kiri ke gambar di kanan. Coba dulu dengan jari, lalu tarik garis dengan pensil.')
    y = sub(c, y, 'Bantu lebah terbang ke bunga.', 1)
    mz = MAZES[0]; cs = 50
    x = (W - mz['cols'] * cs) / 2; yb = y - 6 - mz['rows'] * cs
    draw_maze(c, mz, x, yb, cs); maze_ends(c, mz, x, yb, cs, 46)
    y = yb - 16
    y = sub(c, y, 'Bantu adik pulang ke rumah. Labirin ini lebih panjang!', 2)
    mz = MAZES[1]; cs = min(40, (y - ybot - 8) / mz['rows'])
    x = (W - mz['cols'] * cs) / 2; yb = y - 4 - mz['rows'] * cs
    draw_maze(c, mz, x, yb, cs); maze_ends(c, mz, x, yb, cs, 46)

# ================================================================ MH6 Gunting rumbai
def lion(c, cx, cy, r):
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.3)
    c.setFillColor(Color(0.98, 0.75, 0.35)); c.circle(cx, cy, r * 1.0, stroke=1, fill=1)
    c.setFillColor(Color(1.0, 0.88, 0.55))
    for sgn in (-1, 1): c.circle(cx + sgn * 0.62 * r, cy + 0.62 * r, 0.24 * r, stroke=1, fill=1)
    c.circle(cx, cy, 0.78 * r, stroke=1, fill=1)
    c.setFillColor(INK)
    for sgn in (-1, 1): c.circle(cx + sgn * 0.28 * r, cy + 0.16 * r, 0.07 * r, stroke=0, fill=1)
    c.setFillColor(Color(0.55, 0.30, 0.25)); poly(c, [(cx - 0.13 * r, cy - 0.06 * r), (cx + 0.13 * r, cy - 0.06 * r), (cx, cy - 0.2 * r)], Color(0.55, 0.30, 0.25))
    c.setLineWidth(1.4); c.arc(cx - 0.22 * r, cy - 0.46 * r, cx, cy - 0.2 * r, 200, 140); c.arc(cx, cy - 0.46 * r, cx + 0.22 * r, cy - 0.2 * r, 200, 140)
    c.restoreState()

def p_mh6(c, sh, y, ybot):
    y = instr(c, y, 'Gunting garis pendek dari pinggir kertas. Berhenti di titik hijau, jangan sampai putus.')
    y = sub(c, y, 'Rumput: gunting dari atas ke bawah.', 1)
    h = 92
    card(c, M, y - h, W - 2 * M, h, Color(0.93, 0.98, 0.90), GREEN)
    n = 14; gw = (W - 2 * M) / n
    for k in range(1, n):
        x = M + k * gw
        dashed_path(c, [(x, y), (x, y - h * 0.6)], 2.2, INK, 6, start=False)
        dot(c, x, y - h * 0.6, 3.4, START)
    for k in range(n):
        x = M + (k + 0.5) * gw
        c.setFillColor(GREEN); c.setStrokeColor(DGREEN); c.setLineWidth(0.8)
        poly(c, [(x - 8, y - h + 6), (x + 8, y - h + 6), (x, y - h + 30)], GREEN)
    y -= h + 14
    y = sub(c, y, 'Hujan: gunting dari bawah ke atas, garisnya lebih panjang.', 2)
    h = 110
    card(c, M, y - h, W - 2 * M, h, Color(0.92, 0.96, 1.0), BLUE)
    icon(c, 'awan', M + 70, y - 24, 70); icon(c, 'awan', W - M - 80, y - 26, 64)
    n = 10; gw = (W - 2 * M) / n
    for k in range(1, n):
        x = M + k * gw
        dashed_path(c, [(x, y - h), (x, y - h + h * 0.68)], 2.2, INK, 6, start=False)
        dot(c, x, y - h + h * 0.68, 3.4, START)
    y -= h + 14
    y = sub(c, y, 'Singa: gunting kotak di garis tebal. Lalu gunting rambut singa dari pinggir kotak.', 3)
    s = min(y - ybot - 6, 250)
    x0 = (W - s) / 2; yb = y - s
    c.setStrokeColor(INK); c.setLineWidth(2); c.setFillColor(Color(1.0, 0.97, 0.88)); c.rect(x0, yb, s, s, stroke=1, fill=1)
    cx, cy = x0 + s / 2, yb + s / 2
    r_in = s * 0.26
    lion(c, cx, cy, r_in)
    for k in range(16):
        a = math.radians(k * 22.5 + 11.25)
        ca, sa = math.cos(a), math.sin(a)
        tt = (s / 2) / max(abs(ca), abs(sa))
        p_edge = (cx + tt * ca, cy + tt * sa)
        p_in = (cx + r_in * 1.12 * ca, cy + r_in * 1.12 * sa)
        dashed_path(c, [p_edge, p_in], 2.0, INK, 6, start=False)
        dot(c, p_in[0], p_in[1], 3.2, START)
    gunting(c, x0 - 22, yb + s - 10, 28, RED, 0)

# ================================================================ MH7 Spiral, bintang, hati
def p_mh7(c, sh, y, ybot):
    y = instr(c, y, 'Warnai dulu, lalu gunting mengikuti garis putus-putus. Ular spiral bisa digantung dengan benang!')
    hh = y - ybot
    lw = 300
    card(c, M, y - hh, lw, hh, K.T['tint'], K.T['mid'])
    text(c, M + 12, y - 20, 'Ular spiral', 13, 'CB', K.T['main'])
    cx, cy = M + lw / 2, y - hh / 2 - 6
    R = min(lw, hh) / 2 - 22
    c.saveState(); c.setFillColor(Color(0.80, 0.93, 0.70)); c.circle(cx, cy, R, stroke=0, fill=1); c.restoreState()
    dashed_path(c, arc_pts(cx, cy, R, R, 0, 360, 90), 2.2, INK, 6, start=False)
    sp = spiral_pts(cx, cy, R * 0.16, R, 3.0, 0, 260)
    dashed_path(c, sp[::-1], 2.2, INK, 6, start=False)
    # kepala ular di tengah
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.2); c.setFillColor(GREEN); c.circle(cx, cy, R * 0.13, stroke=1, fill=1)
    c.setFillColor(INK); c.circle(cx - R * 0.05, cy + R * 0.04, 1.6, stroke=0, fill=1); c.circle(cx + R * 0.05, cy + R * 0.04, 1.6, stroke=0, fill=1)
    c.setStrokeColor(RED); c.line(cx, cy - R * 0.13, cx, cy - R * 0.2); c.restoreState()
    gunting(c, cx + R + 4, cy + 18, 26, RED, 180)
    x2 = M + lw + 12; w2 = W - M - x2
    h2 = (hh - 12) / 2
    for k, (kd, col, nm) in enumerate([('bintang', Color(1.0, 0.94, 0.70), 'Bintang'), ('hati', Color(1.0, 0.86, 0.88), 'Hati')]):
        yt = y - k * (h2 + 12)
        card(c, x2, yt - h2, w2, h2, white, K.T['mid'])
        text(c, x2 + 12, yt - 20, nm, 13, 'CB', K.T['main'])
        s = min(w2, h2) - 34
        pts = shape_pts(kd, x2 + w2 / 2, yt - h2 / 2 - 8, s)
        solid_path(c, pts, 0.1, col, False, col)
        dashed_path(c, pts, 2.2, INK, 6, start=False)

# ================================================================ MH8 dan MH9 Sambung titik
DOTS = {
 'bintang': [(p[0], p[1]) for p in star_pts(0, 0, 5, 2.1)],
 'rumah': [(0, 0), (6, 0), (6, 4), (7, 4), (3, 7.2), (1.8, 6.2), (1.8, 7.2), (0.9, 7.2), (0.9, 5.5), (-1, 4)],
 'perahu': [(-0.5, 2), (1.2, 0), (6.8, 0), (8.5, 2), (4.4, 2), (4.4, 8), (0.8, 2.8)],
 'ikan': [(10, 2), (8, 3.6), (5, 4.2), (3, 3), (0, 4.4), (1, 2), (0, -0.4), (3, 1), (5, -0.2), (8, 0.4)],
 'kupu-kupu': [(0, 5.5), (2, 8), (5, 8.6), (6.4, 6.4), (4.6, 4.3), (1.2, 4), (4.2, 3.4), (5, 1.2), (3, 0), (1, 1.4), (0, 0.4),
               (-1, 1.4), (-3, 0), (-5, 1.2), (-4.2, 3.4), (-1.2, 4), (-4.6, 4.3), (-6.4, 6.4), (-5, 8.6), (-2, 8)],
 'pohon cemara': [(-0.6, 0), (-0.6, 1), (-4, 1), (-2, 3.2), (-3.4, 3.2), (-1.4, 5.4), (-2.6, 5.4), (0, 8), (2.6, 5.4), (1.4, 5.4),
                  (3.4, 3.2), (2, 3.2), (4, 1), (0.6, 1), (0.6, 0)],
 'jamur': [(-1, 0), (-1, 2.2), (-3.6, 2.2), (-3.9, 3.4), (-3, 4.8), (-1.6, 5.6), (0, 5.9), (1.6, 5.6), (3, 4.8), (3.9, 3.4), (3.6, 2.2), (1, 2.2), (1, 0)],
}
DOTS['bintang'] = DOTS['bintang']   # 10 titik, mulai dari ujung atas

def connect_dots(c, name, x, y, w, h, size=11, solution=False):
    pts = DOTS[name]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    sx = (w - 40) / (max(xs) - min(xs)); sy = (h - 40) / (max(ys) - min(ys)); s = min(sx, sy)
    ox = x + w / 2 - s * (max(xs) + min(xs)) / 2; oy = y + h / 2 - s * (max(ys) + min(ys)) / 2
    P = [(ox + s * a, oy + s * b) for a, b in pts]
    gx = sum(p[0] for p in P) / len(P); gy = sum(p[1] for p in P) / len(P)
    if solution:
        solid_path(c, P, 1.6, K.T['main'], True)
    for k, (px, py) in enumerate(P):
        dot(c, px, py, 3.4, START if k == 0 else INK)
        # label: geser keluar dari titik, menjauh dari pusat
        dx, dy = px - gx, py - gy; L = math.hypot(dx, dy) or 1
        lx, ly = px + 12 * dx / L, py + 12 * dy / L
        text(c, lx, ly - size * 0.35, str(k + 1), size, 'CB', START if k == 0 else K.T['main'], 'c')
    return P

def p_mh8(c, sh, y, ybot):
    y = instr(c, y, 'Hubungkan titik mulai dari angka 1 yang hijau, berurutan, lalu kembali ke 1. Gambar apa yang muncul? Warnai gambarnya.')
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = (y - ybot - gap) / 2
    for i, nm in enumerate(MH8_PICS):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, white, K.T['mid'])
        number_bubble(c, x + 16, yt - 16, 'abcd'[i], r=10, size=12)
        connect_dots(c, nm, x + 10, yt - ch + 8, cw - 20, ch - 26)

MH8_PICS = ['bintang', 'rumah', 'perahu', 'ikan']
MH9_PICS = ['kupu-kupu', 'pohon cemara', 'jamur']

def p_mh9(c, sh, y, ybot):
    y = instr(c, y, 'Hubungkan titik mulai dari angka 1 yang hijau. Sebut angkanya keras-keras sambil menarik garis.')
    gap = 12
    h1 = (y - ybot - gap) * 0.52
    card(c, M, y - h1, W - 2 * M, h1, white, K.T['mid'])
    number_bubble(c, M + 16, y - 16, 'a', r=10, size=12)
    text(c, W - M - 12, y - h1 + 10, '1 sampai 20', 10, 'CI', MUTED, 'r')
    connect_dots(c, 'kupu-kupu', M + 40, y - h1 + 8, W - 2 * M - 80, h1 - 20)
    y -= h1 + gap
    cw = (W - 2 * M - gap) / 2; ch = y - ybot
    for k, nm in enumerate(MH9_PICS[1:]):
        x = M + k * (cw + gap)
        card(c, x, y - ch, cw, ch, white, K.T['mid'])
        number_bubble(c, x + 16, y - 16, 'bc'[k], r=10, size=12)
        text(c, x + cw - 12, y - ch + 10, '1 sampai %d' % len(DOTS[nm]), 10, 'CI', MUTED, 'r')
        connect_dots(c, nm, x + 10, y - ch + 10, cw - 20, ch - 26)

# ================================================================ MH10 Jari kuat
MH10_LATIH = ['Menjepit jepitan jemuran di pinggir kardus', 'Meronce manik-manik atau potongan sedotan', 'Meremas dan memilin plastisin',
              'Memindahkan biji kacang satu per satu', 'Membuka dan menutup tutup botol', 'Mengancingkan baju sendiri']

def p_mh10(c, sh, y, ybot):
    y = sub(c, y, 'Sobek kertas hijau kecil-kecil, lalu tempel memenuhi daun pohon. Remas kertas merah jadi bola kecil, tempel di lingkaran buah.', 1)
    h1 = (y - ybot) * 0.70
    card(c, M, y - h1, W - 2 * M, h1, Color(0.97, 0.99, 0.95), K.T['mid'])
    cx = W / 2; base = y - h1 + 14
    c.setStrokeColor(INK); c.setLineWidth(1.6); c.setFillColor(Color(0.80, 0.62, 0.42))
    poly(c, [(cx - 22, base), (cx + 22, base), (cx + 16, base + 120), (cx - 16, base + 120)], Color(0.80, 0.62, 0.42))
    crown = [(cx - 150, base + 140, 62), (cx - 80, base + 205, 70), (cx, base + 235, 74), (cx + 85, base + 205, 70), (cx + 150, base + 140, 62),
             (cx - 70, base + 135, 66), (cx + 70, base + 135, 66), (cx, base + 160, 74)]
    crown = [(a, b if b + r < y - 8 else y - 8 - r, r) for a, b, r in crown]
    c.setLineWidth(1.0); blob(c, crown, Color(1.0, 1.0, 1.0))
    for (a, b) in [(-110, 150), (-40, 215), (50, 225), (120, 160), (-80, 110), (20, 150), (90, 105), (-10, 95)]:
        bb = min(base + b, y - 30)
        c.saveState(); c.setStrokeColor(RED); c.setDash(2, 2); c.setLineWidth(1.4); c.setFillColor(white); c.circle(cx + a, bb, 13, stroke=1, fill=1); c.restoreState()
    y -= h1 + 12
    y = sub(c, y, 'Latihan jari di rumah. Centang yang sudah kamu coba minggu ini.', 2)
    rh = min(40, (y - ybot) / 3); cw = (W - 2 * M) / 2
    for i, t in enumerate(MH10_LATIH):
        r, q = divmod(i, 2)
        x = M + q * cw; yy = y - r * rh
        tickbox(c, x + 6, yy - 20, 18)
        para(c, t, x + 32, yy - 4, cw - 40, sty(11.5, 13.5))

# ================================================================ data lembar
SHEETS = [
 dict(code='MH1', kind='MENJIPLAK', title='Jejak Binatang', sub='Menebalkan garis lengkung, putaran, dan spiral \u00b7 usia 4-6 tahun', fn=p_mh1,
      tips='Pegang pensil dengan tiga jari (jempol, telunjuk, jari tengah). Garis lebah berputar seperti huruf "l" bersambung, jadi latihan ini menyiapkan tangan untuk menulis. Boleh ditebalkan dengan krayon dulu, lalu dengan pensil.',
      kunci='Tidak ada jawaban benar atau salah. Jejak lebah berputar 5 kali, bola memantul 5 kali, ada 3 cangkang siput, dan jalan mobil naik turun 2 bukit.',
      amati='Anak menebalkan garis dari titik hijau sampai ujung tanpa banyak berhenti, dan garisnya tetap dekat dengan titik-titik.'),
 dict(code='MH2', kind='MENJIPLAK', title='Bentuk di Garis Titik', sub='Menebalkan dan menggambar enam bentuk \u00b7 usia 4-6 tahun', fn=p_mh2,
      tips='Sebut nama bentuknya bersama anak. Untuk segitiga, persegi, dan belah ketupat, ajak anak berhenti sebentar di setiap sudut sebelum belok. Bentuk yang digambar sendiri tidak harus sama persis.',
      kunci='Bentuk: ' + ', '.join(MH2_SHAPES) + '. Gambar sendiri: anak menggambar bentuk yang sama di kotak kosong.',
      amati='Anak menutup bentuk (ujung garis bertemu lagi) dan membuat sudut yang jelas pada segitiga, persegi, dan bintang.'),
 dict(code='MH3', kind='MENJIPLAK', title='Jiplak Gambar', sub='Menebalkan garis sampai menjadi gambar \u00b7 usia 4-6 tahun', fn=p_mh3,
      tips='Biarkan anak memilih gambar yang mau dikerjakan dulu. Setelah menebalkan, ajak anak mewarnai tanpa keluar garis. Mewarnai dengan gerakan kecil melatih otot jari.',
      kunci='Gambar: ' + ', '.join(n for n, _ in MH3_PICS) + '.',
      amati='Anak menebalkan semua bagian gambar dan mewarnai sebagian besar di dalam garis.'),
 dict(code='MH4', kind='LABIRIN', title='Tali Kusut', sub='Mengikuti garis yang bersilangan dengan mata dan jari \u00b7 usia 4-6 tahun', fn=p_mh4,
      tips='Minta anak meletakkan jari di awal tali, lalu menggeser jari pelan-pelan. Di persilangan, tali tetap lurus mengikuti arahnya. Jika tersesat, ulangi dari awal dengan pensil warna.',
      kunci='', amati='Anak bisa mengikuti satu tali sampai ujung tanpa berpindah ke tali lain di persilangan.'),
 dict(code='MH5', kind='LABIRIN', title='Labirin', sub='Mencari jalan keluar dan menarik garis \u00b7 usia 4-6 tahun', fn=p_mh5,
      tips='Labirin melatih mata dan tangan bekerja bersama, juga kesabaran. Jika jalan buntu, tidak apa-apa: kembali dan coba jalan lain. Jawabannya ada di halaman Jawaban Labirin.',
      kunci='Setiap labirin hanya punya satu jalan. Lihat gambar jalannya di halaman Jawaban Labirin.',
      amati='Anak mencari jalan dengan jari dulu, lalu menarik garis di tengah lorong tanpa menembus dinding.'),
 dict(code='MH6', kind='MENGGUNTING', title='Gunting Rumbai', sub='Menggunting garis pendek dari pinggir kertas \u00b7 usia 4-6 tahun', fn=p_mh6,
      tips='Pakai gunting anak yang ujungnya tumpul dan dampingi. Ibu jari di lubang atas, jari lain di lubang bawah. Tangan yang tidak memegang gunting memegang kertas. Rumbai rumput dan hujan bisa dilipat ke atas supaya berdiri.',
      kunci='Tidak ada jawaban benar atau salah. Rumput 13 guntingan, hujan 9 guntingan, rambut singa 16 guntingan.',
      amati='Anak membuka dan menutup gunting berulang kali dan berhenti di titik hijau.'),
 dict(code='MH7', kind='MENGGUNTING', title='Ular Spiral, Bintang, dan Hati', sub='Menggunting garis melingkar dan bentuk bersudut \u00b7 usia 5-6 tahun', fn=p_mh7,
      tips='Gunting lingkaran luar ular dulu, lalu gunting spiral sambil memutar kertasnya, bukan memutar guntingnya. Untuk bintang, berhenti di setiap sudut, putar kertas, lalu lanjut. Tempel kepala ular pada benang dan gantung dekat jendela.',
      kunci='Tidak ada jawaban benar atau salah. Jika rapi, spiral ular memanjang saat diangkat dari kepalanya.',
      amati='Anak memutar kertas dengan tangan yang lain saat menggunting lengkungan dan sudut.'),
 dict(code='MH8', kind='SAMBUNG TITIK', title='Sambung Titik 1-10', sub='Mengurutkan angka sambil menarik garis lurus \u00b7 usia 4-6 tahun', fn=p_mh8,
      tips='Bantu anak menemukan angka berikutnya dengan bertanya "Sesudah 3 angka berapa?". Garis lurus antara dua titik melatih tangan untuk menulis huruf seperti A, M, dan W.',
      kunci='a) bintang, b) rumah, c) perahu layar, d) ikan.',
      amati='Anak menyambung titik sesuai urutan angka dan menyebut gambar yang muncul.'),
 dict(code='MH9', kind='SAMBUNG TITIK', title='Sambung Titik 1-20', sub='Menyambung titik sampai angka 20 \u00b7 usia 5-6 tahun', fn=p_mh9,
      tips='Angka 11 sampai 20 masih baru untuk banyak anak. Bacakan bersama: sebelas, dua belas, dan seterusnya. Jika anak lelah, kerjakan satu gambar dulu dan lanjutkan besok.',
      kunci='a) kupu-kupu (20 titik), b) pohon cemara (15 titik), c) jamur (13 titik).',
      amati='Anak mengenal urutan angka sampai 20 dan menarik garis tanpa melompati titik.'),
 dict(code='MH10', kind='JARI KUAT', title='Sobek, Remas, Tempel', sub='Menguatkan jari dengan merobek, meremas, dan menempel \u00b7 usia 4-6 tahun', fn=p_mh10,
      tips='Merobek kertas dengan ujung jari dan meremas bola kecil menguatkan otot yang dipakai untuk memegang pensil. Pakai lem kertas atau lem kanji. Latihan di bagian 2 bisa dilakukan setiap hari sebentar saja.',
      kunci='Tidak ada jawaban benar atau salah. Ada 8 lingkaran buah untuk diisi bola kertas.',
      amati='Anak merobek kertas dengan ujung jari (bukan menarik dengan seluruh tangan) dan bisa membuat bola kertas kecil.'),
]

def mh4_key():
    a = '; '.join(f'balon {MH4_BAL_N[i]} ke anak nomor {MH4_PERM_A[i] + 1}' for i in range(3))
    b = '; '.join(f'anak {i + 1} memegang layang-layang {MH4_KITE_N[MH4_PERM_B[i]]}' for i in range(4))
    return 'Bagian 1: ' + a + '. Bagian 2: ' + b + '.'

SHEETS[3]['kunci'] = mh4_key()

# ================================================================ pemeriksaan
def cek():
    assert sorted(MH4_PERM_A) == [0, 1, 2] and all(MH4_PERM_A[i] != i for i in range(3))
    assert sorted(MH4_PERM_B) == [0, 1, 2, 3] and all(MH4_PERM_B[i] != i for i in range(4))
    for mz in MAZES:
        w = make_maze(mz['cols'], mz['rows'], mz['seed'])
        assert count_paths_ok(w, mz['cols'], mz['rows'])          # satu jalan saja
        p = solve_maze(w, mz['start'], mz['end'])
        assert p[0] == mz['start'] and p[-1] == mz['end'] and len(p) >= mz['cols'] + mz['rows'] - 1
    assert len(DOTS['bintang']) == 10 and all(len(DOTS[n]) == 10 or n != 'ikan' for n in DOTS)
    for n in MH8_PICS: assert len(DOTS[n]) <= 10
    assert len(DOTS['kupu-kupu']) == 20 and len(DOTS['pohon cemara']) == 15 and len(DOTS['jamur']) == 13
    assert len({tuple(p) for p in DOTS['kupu-kupu']}) == 20
    return True

# ================================================================ sampul, jawaban labirin, bintang
def build_cover(c):
    K.T = K.themes['MENJIPLAK']
    band = 310
    c.setFillColor(Color(0.93, 0.98, 0.94)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', K.T['main'])
    text(c, M + 4, H - 120, 'Motorik Halus', 48, 'CB')
    text(c, M + 4, H - 152, 'Menjiplak, labirin, menggunting, dan sambung titik', 16, 'C', INK)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  TK/PAUD usia 4-6 tahun  \u00b7  kunci dan jawaban labirin', 14, 'CB', MUTED)
    x0 = M + 10; yb = H - 270
    pts = [(x0 + t * 300, yb + 26 * math.sin(t * 2 * math.pi * 2.5)) for t in [i / 120 for i in range(121)]]
    dashed_path(c, pts, 2.8, TRACE, 7)
    icon(c, 'lebah', x0 - 4, yb + 34, 40); icon(c, 'bunga', x0 + 330, yb + 8, 48)
    gunting(c, W - M - 120, H - 92, 70, RED, -20)
    K.T = K.themes['SAMBUNG TITIK']; connect_dots(c, 'bintang', W - M - 150, H - band + 18, 130, 112, 9, solution=True)
    y = cover_list(c, SHEETS, H - band - 38, kind_label=lambda s: s['kind'].capitalize() + '  \u00b7  ' + s['sub'].split('\u00b7')[-1].strip())
    st = sty(11, 14.5)
    bh = 92
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Satu lembar sekali duduk, sekitar 10-15 menit. Berhenti sebelum anak lelah.<br/>'
            '2. Siapkan pensil, krayon, gunting anak yang ujungnya tumpul, lem, dan kertas bekas berwarna.<br/>'
            '3. Selesai satu lembar, warnai satu bintang di Lembar Bintang. Kunci dan jawaban labirin ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Kegiatan motorik halus sejalan dengan elemen Jati Diri pada Capaian Pembelajaran PAUD Kurikulum Merdeka (menggunakan fungsi gerak, '
            'termasuk motorik halus, untuk mengeksplorasi dan memanipulasi benda). Lembar ini tidak mengulang garis di seri Calistung TK '
            'dan gunting garis di seri Siap Masuk SD. Labirin dibuat dan diperiksa dengan program.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def build_jawaban(c):
    K.T = K.themes['LABIRIN']
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'JAWABAN LABIRIN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Jawaban Labirin (MH5)', 23, 'CB')
    text(c, M, H - 82, 'Garis merah menunjukkan satu-satunya jalan.', 11, 'C', MUTED)
    y = H - 110
    for k, mz in enumerate(MAZES):
        cs = [44, 38][k]
        x = (W - mz['cols'] * cs) / 2; yb = y - 16 - mz['rows'] * cs
        text(c, M, y - 6, ['1. Lebah ke bunga', '2. Adik pulang ke rumah'][k], 13, 'CB', K.T['main'])
        draw_maze(c, mz, x, yb, cs, sol=True, lw=2.4); maze_ends(c, mz, x, yb, cs, 40)
        y = yb - 30
    footer(c, 'Jawaban labirin')

def bintang_page(c):
    build_bintang(c, SHEETS, 'MENJIPLAK', '<b>Hebat!</b> Tanganmu makin kuat dan terampil. Seri lain ada di deswara.id/worksheet.',
                  '<b>Mengajar kelas TK atau bimbel calistung?</b> Catat kehadiran dan perkembangan anak, kirim laporan ke orang tua, dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.')

if __name__ == '__main__':
    cek()
    build_all_tk(sys.argv[1], SHEETS, 'Motorik Halus TK', 'Motorik-Halus-TK', build_cover,
                 pages_after=[('Jawaban-Labirin', build_jawaban), ('Lembar-Bintang', bintang_page)])
