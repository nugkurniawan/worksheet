# -*- coding: utf-8 -*-
# deswara.id/worksheet: Bangun Datar dan Bangun Ruang kelas 2-4 SD (G1-G10).
# Semua gambar dibuat sendiri dengan bentuk dasar reportlab. Hitungan, potongan tangram, dan
# jaring-jaring kubus diperiksa oleh cek() sebelum PDF dibuat (jaring-jaring dilipat secara simulasi).
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kerangka import *

K.series = 'BANGUN DATAR DAN BANGUN RUANG SD'
K.themes = {
 'BANGUN DATAR':  dict(main=Color(0.13, 0.55, 0.55), tint=Color(0.90, 0.97, 0.97), mid=Color(0.62, 0.85, 0.85)),
 'UKURAN':        dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'BANGUN RUANG':  dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'SOAL CERITA':   dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['BANGUN DATAR']
SQ = '\u00b2'
FILLS = [Color(1.0, 0.85, 0.40), Color(0.62, 0.82, 0.98), Color(0.98, 0.68, 0.62), Color(0.70, 0.88, 0.62),
         Color(0.85, 0.76, 0.97), Color(1.0, 0.75, 0.45), Color(0.70, 0.90, 0.90)]

def poly_draw(c, pts, fill=None, stroke=INK, lw=1.4, dash=None):
    p = c.beginPath(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close()
    c.saveState(); c.setStrokeColor(stroke); c.setLineWidth(lw); c.setLineJoin(1)
    if dash: c.setDash(*dash)
    if fill is not None: c.setFillColor(fill)
    c.drawPath(p, stroke=1, fill=1 if fill is not None else 0); c.restoreState()

def ngon(cx, cy, r, n, rot=90):
    return [(cx + r * math.cos(math.radians(rot + 360 * k / n)), cy + r * math.sin(math.radians(rot + 360 * k / n))) for k in range(n)]

def shoelace(pts):
    return abs(sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))) / 2

def dots(c, pts, col=RED, r=3.2):
    c.setFillColor(col)
    for (x, y) in pts: c.circle(x, y, r, stroke=0, fill=1)

# ================================================================ bangun datar (nama -> titik)
def shape_pts(name, cx, cy, s):
    h = s / 2
    if name == 'segitiga': return [(cx - h, cy - h * 0.8), (cx + h, cy - h * 0.8), (cx - h * 0.1, cy + h * 0.85)]
    if name == 'segitiga2': return [(cx - h * 0.9, cy + h * 0.7), (cx + h * 0.9, cy + h * 0.5), (cx + h * 0.1, cy - h * 0.85)]
    if name == 'persegi': return [(cx - h * 0.8, cy - h * 0.8), (cx + h * 0.8, cy - h * 0.8), (cx + h * 0.8, cy + h * 0.8), (cx - h * 0.8, cy + h * 0.8)]
    if name == 'persegi panjang': return [(cx - h, cy - h * 0.5), (cx + h, cy - h * 0.5), (cx + h, cy + h * 0.5), (cx - h, cy + h * 0.5)]
    if name == 'persegi panjang2': return [(cx - h * 0.45, cy - h), (cx + h * 0.45, cy - h), (cx + h * 0.45, cy + h), (cx - h * 0.45, cy + h)]
    if name == 'segi lima': return ngon(cx, cy, h * 0.95, 5)
    if name == 'segi enam': return ngon(cx, cy, h * 0.95, 6, 0)
    if name == 'jajargenjang': return [(cx - h, cy - h * 0.5), (cx + h * 0.5, cy - h * 0.5), (cx + h, cy + h * 0.5), (cx - h * 0.5, cy + h * 0.5)]
    if name == 'segitiga sama kaki': return [(cx - h * 0.7, cy - h * 0.8), (cx + h * 0.7, cy - h * 0.8), (cx, cy + h * 0.9)]
    raise KeyError(name)

def draw_shape(c, name, cx, cy, s, fill=None):
    if name == 'lingkaran':
        c.setFillColor(fill or white); c.setStrokeColor(INK); c.setLineWidth(1.4); c.circle(cx, cy, s * 0.45, stroke=1, fill=1); return
    poly_draw(c, shape_pts(name, cx, cy, s), fill or white)

# ================================================================ bangun ruang (proyeksi miring)
def solid(c, name, cx, cy, s, fill=None, hidden=True):
    f = fill or Color(0.88, 0.84, 0.98)
    lw = 1.4
    dx, dy = s * 0.28, s * 0.2
    dash = (3, 2.5)
    c.saveState(); c.setLineJoin(1); c.setLineCap(1)
    if name in ('kubus', 'balok'):
        w = s * (0.6 if name == 'kubus' else 0.86); hh = s * (0.6 if name == 'kubus' else 0.48)
        x0 = cx - (w + dx) / 2; y0 = cy - (hh + dy) / 2
        F = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + hh), (x0, y0 + hh)]
        top = [(x0, y0 + hh), (x0 + w, y0 + hh), (x0 + w + dx, y0 + hh + dy), (x0 + dx, y0 + hh + dy)]
        side = [(x0 + w, y0), (x0 + w + dx, y0 + dy), (x0 + w + dx, y0 + hh + dy), (x0 + w, y0 + hh)]
        poly_draw(c, side, Color(f.red * 0.85, f.green * 0.85, f.blue * 0.85), lw=lw)
        poly_draw(c, top, Color(min(1, f.red * 1.06), min(1, f.green * 1.06), min(1, f.blue * 1.06)), lw=lw)
        poly_draw(c, F, f, lw=lw)
        if hidden:
            c.setStrokeColor(MUTED); c.setLineWidth(0.9); c.setDash(*dash)
            b = (x0 + dx, y0 + dy)
            c.line(*b, x0, y0); c.line(*b, x0 + w + dx, y0 + dy); c.line(*b, x0 + dx, y0 + hh + dy)
    elif name == 'tabung':
        rx = s * 0.32; ry = s * 0.1; hh = s * 0.62
        yb = cy - hh / 2; yt = cy + hh / 2
        c.setFillColor(f); c.setStrokeColor(INK); c.setLineWidth(lw)
        c.rect(cx - rx, yb, 2 * rx, hh, stroke=0, fill=1)
        c.ellipse(cx - rx, yb - ry, cx + rx, yb + ry, stroke=0, fill=1)
        c.line(cx - rx, yb, cx - rx, yt); c.line(cx + rx, yb, cx + rx, yt)
        c.arc(cx - rx, yb - ry, cx + rx, yb + ry, 180, 180)
        if hidden:
            c.setStrokeColor(MUTED); c.setLineWidth(0.9); c.setDash(*dash); c.arc(cx - rx, yb - ry, cx + rx, yb + ry, 0, 180); c.setDash()
        c.setStrokeColor(INK); c.setLineWidth(lw); c.setFillColor(Color(min(1, f.red * 1.06), min(1, f.green * 1.06), min(1, f.blue * 1.06)))
        c.ellipse(cx - rx, yt - ry, cx + rx, yt + ry, stroke=1, fill=1)
    elif name == 'kerucut':
        rx = s * 0.34; ry = s * 0.1; hh = s * 0.7
        yb = cy - hh / 2; apex = (cx, cy + hh / 2)
        p = c.beginPath(); p.moveTo(cx - rx, yb); p.lineTo(*apex); p.lineTo(cx + rx, yb); p.close()
        c.setFillColor(f); c.setStrokeColor(INK); c.setLineWidth(lw); c.drawPath(p, stroke=0, fill=1)
        c.ellipse(cx - rx, yb - ry, cx + rx, yb + ry, stroke=0, fill=1)
        c.line(cx - rx, yb, *apex); c.line(cx + rx, yb, *apex)
        c.arc(cx - rx, yb - ry, cx + rx, yb + ry, 180, 180)
        if hidden:
            c.setStrokeColor(MUTED); c.setLineWidth(0.9); c.setDash(*dash); c.arc(cx - rx, yb - ry, cx + rx, yb + ry, 0, 180); c.setDash()
    elif name == 'bola':
        r = s * 0.38
        c.setFillColor(f); c.setStrokeColor(INK); c.setLineWidth(lw); c.circle(cx, cy, r, stroke=1, fill=1)
        c.setLineWidth(0.9); c.arc(cx - r, cy - r * 0.28, cx + r, cy + r * 0.28, 180, 180)
        if hidden:
            c.setStrokeColor(MUTED); c.setDash(*dash); c.arc(cx - r, cy - r * 0.28, cx + r, cy + r * 0.28, 0, 180); c.setDash()
        c.setFillColor(white); c.ellipse(cx - r * 0.55, cy + r * 0.3, cx - r * 0.25, cy + r * 0.6, stroke=0, fill=1)
    elif name == 'limas':
        w = s * 0.7; yb = cy - s * 0.3
        x0 = cx - (w + dx) / 2
        A = (x0, yb); B = (x0 + w, yb); Cc = (x0 + w + dx, yb + dy); D = (x0 + dx, yb + dy)
        T = (cx, cy + s * 0.4)
        poly_draw(c, [B, Cc, T], Color(f.red * 0.85, f.green * 0.85, f.blue * 0.85), lw=lw)
        poly_draw(c, [A, B, T], f, lw=lw)
        if hidden:
            c.setStrokeColor(MUTED); c.setLineWidth(0.9); c.setDash(*dash)
            c.line(*A, *D); c.line(*D, *Cc); c.line(*D, *T)
    elif name == 'prisma':
        w = s * 0.62; hh = s * 0.5
        x0 = cx - (w + dx * 1.6) / 2; y0 = cy - (hh + dy) / 2
        A = (x0, y0); B = (x0 + w, y0); Cc = (x0 + w / 2, y0 + hh)
        o = (dx * 1.6, dy)
        A2 = (A[0] + o[0], A[1] + o[1]); B2 = (B[0] + o[0], B[1] + o[1]); C2 = (Cc[0] + o[0], Cc[1] + o[1])
        poly_draw(c, [B, B2, C2, Cc], Color(f.red * 0.85, f.green * 0.85, f.blue * 0.85), lw=lw)
        poly_draw(c, [A, B, Cc], f, lw=lw)
        if hidden:
            c.setStrokeColor(MUTED); c.setLineWidth(0.9); c.setDash(*dash)
            c.line(*A, *A2); c.line(*A2, *B2); c.line(*A2, *C2)
    c.restoreState()

def thing(c, name, cx, cy, s):
    """benda sehari-hari yang mirip bangun ruang"""
    if name == 'dadu':
        solid(c, 'kubus', cx, cy, s, Color(0.98, 0.98, 0.98), hidden=False)
        w = s * 0.6; x0 = cx - (w + s * 0.28) / 2; y0 = cy - (w + s * 0.2) / 2
        c.setFillColor(RED)
        for (a, b) in [(0.25, 0.25), (0.75, 0.75), (0.5, 0.5), (0.25, 0.75), (0.75, 0.25)]:
            c.circle(x0 + a * w, y0 + b * w, s * 0.045, stroke=0, fill=1)
    elif name == 'kardus':
        solid(c, 'balok', cx, cy, s, Color(0.86, 0.68, 0.45), hidden=False)
        w = s * 0.86; hh = s * 0.48; dx, dy = s * 0.28, s * 0.2
        x0 = cx - (w + dx) / 2; y0 = cy - (hh + dy) / 2
        c.setStrokeColor(Color(0.72, 0.52, 0.30)); c.setLineWidth(s * 0.06)
        c.line(x0 + w / 2 + dx / 2 * 0, y0 + hh, x0 + w / 2 + dx, y0 + hh + dy)
    elif name == 'kaleng':
        solid(c, 'tabung', cx, cy, s, Color(0.85, 0.87, 0.90), hidden=False)
        rx = s * 0.32; hh = s * 0.62; yb = cy - hh / 2
        c.setFillColor(RED); c.setStrokeColor(INK); c.setLineWidth(1)
        c.rect(cx - rx, yb + hh * 0.25, 2 * rx, hh * 0.45, stroke=0, fill=1)
        c.line(cx - rx, yb, cx - rx, yb + hh); c.line(cx + rx, yb, cx + rx, yb + hh)
        text(c, cx, yb + hh * 0.4, 'SUSU', s * 0.11, 'CB', white, 'c')
    elif name == 'topi':
        solid(c, 'kerucut', cx, cy, s, Color(0.98, 0.70, 0.80), hidden=False)
        hh = s * 0.7; yb = cy - hh / 2
        c.setFillColor(YELLOW); c.setStrokeColor(INK); c.setLineWidth(0.9)
        c.circle(cx, cy + hh / 2 + s * 0.05, s * 0.07, stroke=1, fill=1)
        c.setFillColor(BLUE)
        for (a, b) in [(-0.1, -0.15), (0.12, 0.02), (-0.02, 0.15), (0.15, -0.25), (-0.18, -0.3)]:
            c.circle(cx + a * s, cy + b * s, s * 0.035, stroke=0, fill=1)
    elif name == 'bola':
        pic(c, 'bola', cx, cy, s * 0.8)

# ================================================================ kisi petak
def grid(c, x, y, cols, rows, s, col=None):
    c.saveState(); c.setStrokeColor(col or Color(0.82, 0.86, 0.88)); c.setLineWidth(0.5)
    for i in range(cols + 1): c.line(x + i * s, y, x + i * s, y + rows * s)
    for j in range(rows + 1): c.line(x, y + j * s, x + cols * s, y + j * s)
    c.restoreState()

def cells_draw(c, cells, x, y, s, fill):
    c.setFillColor(fill); c.setStrokeColor(INK); c.setLineWidth(0.7)
    for (i, j) in cells: c.rect(x + i * s, y + j * s, s, s, stroke=1, fill=1)
    # garis tepi luar tebal
    st = set(cells)
    c.setLineWidth(1.8)
    for (i, j) in cells:
        if (i - 1, j) not in st: c.line(x + i * s, y + j * s, x + i * s, y + (j + 1) * s)
        if (i + 1, j) not in st: c.line(x + (i + 1) * s, y + j * s, x + (i + 1) * s, y + (j + 1) * s)
        if (i, j - 1) not in st: c.line(x + i * s, y + j * s, x + (i + 1) * s, y + j * s)
        if (i, j + 1) not in st: c.line(x + i * s, y + (j + 1) * s, x + (i + 1) * s, y + (j + 1) * s)

def perimeter_cells(cells):
    st = set(cells)
    return sum(4 - sum((i + di, j + dj) in st for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1))) for (i, j) in cells)

def rect_cells(w, h, ox=0, oy=0): return [(ox + i, oy + j) for i in range(w) for j in range(h)]

# ================================================================ jaring-jaring kubus (simulasi lipat)
def fold_net(cells):
    """kembalikan dict sel -> arah sisi kubus ('B','A','D','K','Ka','Ki' sebagai vektor), atau None jika tidak bisa jadi kubus"""
    st = set(cells)
    start = cells[0]
    # orientasi: normal sisi dan dua sumbu bidang (u = arah x jaring, v = arah y jaring) dalam 3D
    res = {start: ((0, 0, -1), (1, 0, 0), (0, 1, 0))}
    todo = [start]
    while todo:
        cur = todo.pop()
        n, u, v = res[cur]
        for (di, dj) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nb = (cur[0] + di, cur[1] + dj)
            if nb not in st or nb in res: continue
            if di == 1:  nn, nu, nv = u, tuple(-x for x in n), v
            if di == -1: nn, nu, nv = tuple(-x for x in u), n, v
            if dj == 1:  nn, nu, nv = v, u, tuple(-x for x in n)
            if dj == -1: nn, nu, nv = tuple(-x for x in v), u, n
            res[nb] = (nn, nu, nv); todo.append(nb)
    if len(res) != 6: return None
    normals = [res[k][0] for k in cells]
    if len(set(normals)) != 6: return None
    return {k: res[k][0] for k in cells}

NETS = [
 ('salib',    [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)], True),
 ('persegi panjang', [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)], False),
 ('tangga',   [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)], True),
 ('lima',     [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (2, 0)], False),
 ('T',        [(0, 2), (1, 2), (2, 2), (1, 1), (1, 0), (1, -1)], True),
 ('kotak',    [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1)], False),
]
G8_LETTERS = {(1, 0): 'A', (0, 1): 'B', (1, 1): 'C', (2, 1): 'D', (3, 1): 'E', (1, 2): 'F'}

def opposite(net_cells, letters):
    f = fold_net(net_cells)
    out = {}
    for a, la in letters.items():
        for b, lb in letters.items():
            if tuple(-x for x in f[a]) == f[b]: out[la] = lb
    return out

# ================================================================ tangram (persegi 4 x 4)
TANGRAM = [
 ('segitiga besar', [(0, 0), (4, 0), (2, 2)]),
 ('segitiga besar', [(0, 0), (2, 2), (0, 4)]),
 ('segitiga sedang', [(4, 2), (4, 4), (2, 4)]),
 ('segitiga kecil', [(4, 0), (4, 2), (3, 1)]),
 ('persegi', [(2, 2), (3, 1), (4, 2), (3, 3)]),
 ('segitiga kecil', [(2, 2), (3, 3), (1, 3)]),
 ('jajargenjang', [(1, 3), (3, 3), (2, 4), (0, 4)]),
]

def cek_tangram():
    areas = [shoelace(p) for _, p in TANGRAM]
    assert abs(sum(areas) - 16) < 1e-9, areas
    assert areas == [4, 4, 2, 1, 2, 1, 2], areas
    # tidak tumpang tindih: titik sampel di tengah tiap petak kecil 0.25 masuk tepat satu potongan
    def inside(pt, poly):
        x, y = pt; n = len(poly); ins = False
        for i in range(n):
            (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: ins = not ins
        return ins
    for i in range(40):
        for j in range(40):
            pt = ((i + 0.37) / 10, (j + 0.61) / 10)
            k = sum(inside(pt, p) for _, p in TANGRAM)
            assert k == 1, (pt, k)
    # bentuk: segitiga siku-siku sama kaki, persegi, jajargenjang
    d = lambda a, b: math.dist(a, b)
    for nm, p in TANGRAM:
        if nm.startswith('segitiga'):
            s = sorted(d(p[i], p[(i + 1) % 3]) for i in range(3))
            assert abs(s[0] - s[1]) < 1e-9 and abs(s[0] ** 2 + s[1] ** 2 - s[2] ** 2) < 1e-9, nm
        if nm == 'persegi':
            s = [d(p[i], p[(i + 1) % 4]) for i in range(4)]
            assert max(s) - min(s) < 1e-9 and abs(d(p[0], p[2]) - d(p[1], p[3])) < 1e-9
        if nm == 'jajargenjang':
            assert abs(d(p[0], p[1]) - d(p[2], p[3])) < 1e-9 and abs(d(p[1], p[2]) - d(p[3], p[0])) < 1e-9

# ================================================================ data soal
G1_A = ['segitiga', 'persegi panjang2', 'lingkaran', 'persegi', 'segitiga2', 'persegi panjang']
G1_NAME = {'segitiga': 'segitiga', 'segitiga2': 'segitiga', 'persegi': 'persegi', 'persegi panjang': 'persegi panjang',
           'persegi panjang2': 'persegi panjang', 'lingkaran': 'lingkaran'}
# robot: daftar (bentuk, x, y, ukuran) dalam satuan relatif
ROBOT = [('persegi', 0, 1.55, 0.9), ('segitiga sama kaki', 0, 2.25, 0.5), ('lingkaran', -0.2, 1.62, 0.22), ('lingkaran', 0.2, 1.62, 0.22),
         ('persegi panjang', 0, 0.55, 1.3), ('persegi panjang2', -0.95, 0.6, 0.55), ('persegi panjang2', 0.95, 0.6, 0.55),
         ('persegi', -0.32, -0.45, 0.6), ('persegi', 0.32, -0.45, 0.6), ('segitiga', -0.9, 0.05, 0.36), ('segitiga', 0.9, 0.05, 0.36),
         ('lingkaran', 0, 0.62, 0.3)]
def robot_count():
    out = {'segitiga': 0, 'persegi': 0, 'persegi panjang': 0, 'lingkaran': 0}
    for nm, *_ in ROBOT:
        out[{'segitiga sama kaki': 'segitiga', 'segitiga': 'segitiga', 'persegi': 'persegi', 'persegi panjang': 'persegi panjang',
             'persegi panjang2': 'persegi panjang', 'lingkaran': 'lingkaran'}[nm]] += 1
    return out

G2 = [('segitiga', 3), ('persegi', 4), ('persegi panjang', 4), ('segi lima', 5), ('segi enam', 6)]
G2_BS = [('Lingkaran tidak mempunyai titik sudut.', True), ('Persegi mempunyai 4 sisi yang sama panjang.', True),
         ('Persegi panjang mempunyai 3 sisi.', False), ('Segitiga mempunyai 3 titik sudut.', True),
         ('Segi enam mempunyai 5 sisi.', False)]

G3_Q = [('Ada berapa potongan berbentuk segitiga?', 5), ('Ada berapa potongan berbentuk persegi?', 1),
        ('Ada berapa potongan berbentuk jajargenjang?', 1), ('Ada berapa potongan semuanya?', 7)]

# G4: (bentuk, garis, apakah sumbu simetri)
G4_A = [('persegi', 'diagonal', True), ('persegi panjang', 'diagonal', False), ('persegi panjang', 'tegak', True),
        ('segitiga sama kaki', 'tegak', True), ('lingkaran', 'tegak', True), ('jajargenjang', 'tegak', False)]
# G4 bagian B: setengah gambar di kiri sumbu (kolom 0..4, sumbu di x = 5)
G4_B = [
 ('rumah', [(4, 0), (4, 1), (4, 2), (3, 0), (3, 1), (3, 2), (2, 0), (2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (3, 4), (4, 4), (4, 5)]),
 ('kupu-kupu', [(4, 1), (4, 2), (4, 3), (4, 4), (3, 3), (2, 3), (2, 4), (1, 4), (1, 5), (3, 1), (2, 1), (2, 0), (3, 4), (2, 5)]),
]

G5_A = [('A', rect_cells(4, 2)), ('B', rect_cells(3, 3)), ('C', [(0, 0), (1, 0), (2, 0), (0, 1), (0, 2)]), ('D', rect_cells(5, 1))]
G5_B = [('persegi panjang', (6, 3)), ('persegi', (5,)), ('segitiga', (3, 4, 5)), ('trapesium', (6, 4, 3, 3))]

def keliling(kind, dims):
    if kind == 'persegi panjang': return 2 * (dims[0] + dims[1])
    if kind == 'persegi': return 4 * dims[0]
    return sum(dims)

G6_A = [('A', rect_cells(3, 2)), ('B', rect_cells(4, 4)), ('C', [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 1), (0, 2), (1, 2)]),
        ('D', [(0, 0), (1, 0), (2, 0), (1, 1), (1, 2)])]
G6_B = [(4, 3), (5, 5), (7, 2), (6, 4)]
G6_C = [(4, 3), (6, 2)]

G7_SOLIDS = ['kubus', 'balok', 'tabung', 'kerucut', 'bola', 'limas']
G7_SOLID_NAME = {'kubus': 'kubus', 'balok': 'balok', 'tabung': 'tabung', 'kerucut': 'kerucut', 'bola': 'bola', 'limas': 'limas segi empat'}
G7_ORDER = ['tabung', 'kubus', 'limas', 'bola', 'balok', 'kerucut']
G7_THINGS = [('dadu', 'kubus'), ('kardus', 'balok'), ('kaleng', 'tabung'), ('topi', 'kerucut'), ('bola', 'bola')]
G7_THING_LABEL = {'dadu': 'dadu', 'kardus': 'kardus', 'kaleng': 'kaleng susu', 'topi': 'topi ulang tahun', 'bola': 'bola'}

G9 = [('kubus', 6, 12, 8), ('balok', 6, 12, 8), ('prisma', 5, 9, 6), ('limas', 5, 8, 5)]
G9_NAME = {'kubus': 'kubus', 'balok': 'balok', 'prisma': 'prisma segitiga', 'limas': 'limas segi empat'}
G9_BS = [('Semua sisi kubus berbentuk persegi.', True), ('Bola mempunyai titik sudut.', False),
         ('Tabung mempunyai dua sisi berbentuk lingkaran.', True), ('Balok mempunyai 6 rusuk.', False)]

G10 = [
 ('Kebun Pak Budi berbentuk persegi panjang. Panjangnya 8 m dan lebarnya 5 m. Kebun itu akan dipagari di sekelilingnya. Berapa panjang pagar yang dibutuhkan?', 2 * (8 + 5), '2 \u00d7 (8 + 5) = 26', 'm'),
 ('Lantai kamar Sinta berbentuk persegi panjang, 4 m kali 3 m. Seluruh lantai akan ditutup karpet. Berapa luas karpet yang dibutuhkan?', 4 * 3, '4 \u00d7 3 = 12', 'm' + SQ),
 ('Bingkai foto berbentuk persegi dengan sisi 20 cm. Ibu menempel pita di sepanjang tepi bingkai. Berapa panjang pita yang dibutuhkan?', 4 * 20, '4 \u00d7 20 = 80', 'cm'),
 ('Teras rumah berukuran 5 m kali 2 m akan dipasangi ubin persegi berukuran 1 m kali 1 m. Berapa ubin yang dibutuhkan?', 5 * 2, '5 \u00d7 2 = 10', 'ubin'),
 ('Lapangan voli berbentuk persegi panjang dengan panjang 18 m dan lebar 9 m. Berapa keliling lapangan voli?', 2 * (18 + 9), '2 \u00d7 (18 + 9) = 54', 'm'),
 ('Kertas lipat berbentuk persegi dengan sisi 15 cm. Berapa luas selembar kertas lipat itu?', 15 * 15, '15 \u00d7 15 = 225', 'cm' + SQ),
 ('Keliling sebuah taman persegi panjang adalah 20 m. Panjangnya 6 m. Berapa lebar taman itu?', (20 - 2 * 6) // 2, '20 \u2212 6 \u2212 6 = 8, lalu 8 : 2 = 4', 'm'),
 ('Dinda berlari mengelilingi lapangan berbentuk persegi dengan sisi 25 m sebanyak 2 kali. Berapa meter Dinda berlari?', 2 * 4 * 25, '4 \u00d7 25 = 100, lalu 2 \u00d7 100 = 200', 'm'),
]

def cek():
    cek_tangram()
    assert robot_count() == {'segitiga': 3, 'persegi': 3, 'persegi panjang': 3, 'lingkaran': 3}, robot_count()
    for nm, n in G2: assert len(shape_pts(nm, 0, 0, 10)) == n
    # simetri: periksa dengan pencerminan titik
    def mirror_ok(name, line):
        if name == 'lingkaran': return True
        pts = shape_pts(name, 0, 0, 10)
        if line == 'tegak': f = lambda p: (-p[0], p[1])
        else:
            a, b = pts[0], pts[2]          # diagonal dari titik 0 ke titik 2
            dx, dy = b[0] - a[0], b[1] - a[1]; L = dx * dx + dy * dy
            def f(p):
                t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L
                fx, fy = a[0] + t * dx, a[1] + t * dy
                return (2 * fx - p[0], 2 * fy - p[1])
        if line == 'tegak':
            cx = sum(p[0] for p in pts) / len(pts)
            f = lambda p: (2 * cx - p[0], p[1])
        m = [f(p) for p in pts]
        return all(any(math.dist(q, p) < 1e-6 for p in pts) for q in m)
    for nm, line, ans in G4_A:
        assert mirror_ok(nm, line) == ans, (nm, line)
    for nm, cells in G4_B: assert all(0 <= i <= 4 for i, j in cells) and len(set(cells)) == len(cells)
    for _, cells in G5_A: perimeter_cells(cells)
    assert [perimeter_cells(cl) for _, cl in G5_A] == [12, 12, 12, 12]
    a, b, cc = G5_B[2][1]; assert a * a + b * b == cc * cc
    bt, tp, k1, k2 = G5_B[3][1]; assert k1 == k2 and k1 > (bt - tp) / 2
    assert [len(cl) for _, cl in G6_A] == [6, 16, 8, 5]
    assert G6_C[0][0] * G6_C[0][1] == G6_C[1][0] * G6_C[1][1] and 2 * sum(G6_C[0]) != 2 * sum(G6_C[1])
    for nm, cells, ok in NETS:
        assert (fold_net(cells) is not None) == ok, nm
        assert len(set(cells)) == 6
    opp = opposite(NETS[0][1], G8_LETTERS)
    assert opp['A'] == 'F' and opp['C'] == 'E' and opp['B'] == 'D', opp
    for nm, s, r, t in G9: assert s + t - r == 2
    exp = [26, 12, 80, 10, 54, 225, 4, 200]
    assert [q[1] for q in G10] == exp
    for body, ans, way, unit in G10: assert int(way.split('=')[-1].strip()) == ans, way
    assert sorted(G7_ORDER) == sorted(G7_SOLIDS)
    return True

# ================================================================ lembar
WB = lambda words: '   \u00b7   '.join(words)

def word_bank(c, y, words):
    h = 26
    c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(1); c.roundRect(M, y - h, W - 2 * M, h, 7, stroke=1, fill=1)
    text(c, M + 12, y - h + 9, 'Pilihan nama:', 11, 'CB', K.T['main'])
    text(c, M + 95, y - h + 9, WB(words), 11.5, 'CB', INK)
    return y - h - 8

def p_g1(c, sh, y, ybot):
    y = instr(c, y, 'Perhatikan bentuk setiap bangun. Tulis namanya di garis. Pilih dari nama di kotak.')
    y = word_bank(c, y, ['segitiga', 'persegi', 'persegi panjang', 'lingkaran'])
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3; ch = 104
    for i, nm in enumerate(G1_A):
        r, q = divmod(i, 3)
        x = M + q * (cw + gap); yt = y - r * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=11, size=12)
        draw_shape(c, nm, x + cw / 2, yt - 46, 62, FILLS[i % len(FILLS)])
        dotline(c, x + 20, x + cw - 20, yt - ch + 14)
    y -= 2 * (ch + 8) + 4
    section_label(c, M, y - 12, 'Bagian B', 'robot bangun datar')
    y -= 20
    bh = y - ybot
    card(c, M, ybot, W - 2 * M, bh)
    # robot
    u = min(bh / 3.2, 64)
    cx = M + 150; cy = ybot + bh * 0.36
    for (nm, rx, ry, rs) in ROBOT:
        draw_shape(c, nm, cx + rx * u, cy + ry * u, rs * u * 1.25 if nm != 'lingkaran' else rs * u * 1.6,
                   {'persegi': FILLS[1], 'segitiga sama kaki': FILLS[2], 'segitiga': FILLS[2], 'lingkaran': FILLS[0],
                    'persegi panjang': FILLS[3], 'persegi panjang2': FILLS[3]}[nm])
    x2 = M + 300
    para(c, 'Hitung bangun datar yang membentuk robot ini.', x2, ybot + bh - 16, W - M - x2 - 14, sty(12, 15, 'CB'))
    yy = ybot + bh - 54
    for k, nm in enumerate(['segitiga', 'persegi', 'persegi panjang', 'lingkaran']):
        text(c, x2, yy - k * 34 - 5, nm.capitalize(), 13, 'CB')
        eq(c, x2 + 120, yy - k * 34, ['[]', 'buah'], size=12.5, bw=34, bh=24)
    para(c, 'Warnai semua segitiga dengan warna merah.', x2, yy - 4 * 34 + 6, W - M - x2 - 14, sty(11.5, 14))

def p_g2(c, sh, y, ybot):
    y = instr(c, y, 'Sisi adalah garis tepi bangun. Titik sudut adalah titik tempat dua sisi bertemu. Hitung lalu tulis di tabel.')
    rh = 54
    cols = [('Bangun', 150), ('Nama', 150), ('Banyak sisi', 108), ('Banyak titik sudut', W - 2 * M - 408)]
    x = M
    c.setFillColor(K.T['main']); c.rect(M, y - 24, W - 2 * M, 24, stroke=0, fill=1)
    for lab, w in cols:
        text(c, x + w / 2, y - 16, lab, 11.5, 'CB', white, 'c'); x += w
    y -= 24
    for i, (nm, n) in enumerate(G2):
        yt = y - i * rh
        c.setFillColor(white if i % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(M, yt - rh, W - 2 * M, rh, stroke=1, fill=1)
        pts = shape_pts(nm, M + 75, yt - rh / 2, 44)
        poly_draw(c, pts, FILLS[i])
        if i == 0: dots(c, pts)
        text(c, M + 150 + 75, yt - rh / 2 - 4, nm, 13, 'CB', INK, 'c')
        if i == 0:
            abox(c, M + 300 + 40, yt - rh / 2 - 12, 30, 24, 3); abox(c, M + 408 + (cols[3][1] - 30) / 2, yt - rh / 2 - 12, 30, 24, 3)
        else:
            abox(c, M + 300 + 40, yt - rh / 2 - 12, 30, 24); abox(c, M + 408 + (cols[3][1] - 30) / 2, yt - rh / 2 - 12, 30, 24)
    x = M
    for lab, w in cols[:-1]:
        x += w; c.setStrokeColor(K.T['mid']); c.line(x, y, x, y - len(G2) * rh)
    text(c, M + 8, y - 12, 'Contoh', 9.5, 'CB', K.T['main'])
    y -= len(G2) * rh + 14
    section_label(c, M, y - 12, 'Bagian B', 'lingkari B jika benar, S jika salah')
    y -= 22
    for s, _ in G2_BS:
        text(c, M + 6, y - 13, '\u2022  ' + s, 13)
        for k, ch in enumerate('BS'):
            c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.circle(W - M - 52 + k * 30, y - 9, 10, stroke=1, fill=1)
            text(c, W - M - 52 + k * 30, y - 13.3, ch, 12.5, 'CB', INK, 'c')
        y -= 25
    y -= 6
    section_label(c, M, y - 12, 'Bagian C', 'hubungkan titik-titik menjadi segitiga dan segi empat milikmu sendiri')
    y -= 20
    bh = y - ybot
    card(c, M, ybot, W - 2 * M, bh)
    s = 18
    nx = int((W - 2 * M - 20) / s); ny = int((bh - 16) / s)
    c.setFillColor(MUTED)
    for i in range(nx + 1):
        for j in range(ny + 1):
            c.circle(M + 10 + i * s, ybot + 8 + j * s, 1.3, stroke=0, fill=1)

def p_g3(c, sh, y, ybot):
    y = instr(c, y, 'Tangram adalah teka-teki dari 7 potongan. Jawab pertanyaannya, lalu gunting potongan di bawah untuk bermain.')
    s = 52
    x0 = M + 10; y0 = y - 4 * s - 6
    for k, (nm, pts) in enumerate(TANGRAM):
        P = [(x0 + a * s, y0 + b * s) for a, b in pts]
        poly_draw(c, P, FILLS[k], lw=1.6)
        cx = sum(p[0] for p in P) / len(P); cy = sum(p[1] for p in P) / len(P)
        number_bubble(c, cx, cy, str(k + 1), r=9, size=11)
    x2 = x0 + 4 * s + 26
    yy = y - 6
    for i, (q, a) in enumerate(G3_Q):
        number_bubble(c, x2 + 10, yy - 10, str(i + 1), r=10, size=11)
        para(c, q, x2 + 26, yy - 3, W - M - x2 - 90, sty(12, 15))
        abox(c, W - M - 44, yy - 22, 40, 24)
        yy -= 36
    number_bubble(c, x2 + 10, yy - 10, '5', r=10, size=11)
    para(c, 'Potongan nomor berapa saja yang sama besar dan sama bentuknya? Tulis pasangannya.', x2 + 26, yy - 3, W - M - x2 - 36, sty(12, 15))
    yy -= 38
    dotline(c, x2 + 26, W - M - 10, yy); dotline(c, x2 + 26, W - M - 10, yy - 22)
    y = y0 - 14
    section_label(c, M, y - 12, 'Bagian B', 'gunting ketujuh potongan tangram di persegi bawah, lalu coba susun')
    y -= 22
    tasks = ['Susun 2 segitiga kecil menjadi sebuah persegi.', 'Susun 2 segitiga kecil menjadi sebuah segitiga.',
             'Susun 2 segitiga kecil menjadi sebuah jajargenjang.', 'Susun semua potongan kembali menjadi persegi besar.']
    for i, t in enumerate(tasks):
        c.setStrokeColor(K.T['main']); c.setLineWidth(1.3); c.setFillColor(white); c.roundRect(M + 4, y - 17 - i * 22, 14, 14, 3, stroke=1, fill=1)
        text(c, M + 26, y - 14 - i * 22, t, 12)
    y -= len(tasks) * 22 + 10
    s2 = min((y - ybot - 8) / 4, 60)
    x0 = (W - 4 * s2) / 2; y0 = ybot + 4
    c.saveState(); c.setDash(5, 3)
    for k, (nm, pts) in enumerate(TANGRAM):
        poly_draw(c, [(x0 + a * s2, y0 + b * s2) for a, b in pts], FILLS[k], lw=1.2)
    c.restoreState()
    text(c, x0 - 10, y0 + 4 * s2 - 12, '\u2702', 14, 'C', MUTED, 'r') if False else None
    text(c, x0 + 4 * s2 + 10, y0 + 4, 'gunting di garis putus-putus', 9.5, 'C', MUTED)

def sym_line(c, nm, line, cx, cy, s):
    c.saveState(); c.setStrokeColor(RED); c.setLineWidth(1.5); c.setDash(4, 3)
    if nm == 'lingkaran' or line == 'tegak':
        if nm == 'lingkaran': x = cx
        else:
            pts = shape_pts(nm, cx, cy, s); x = sum(p[0] for p in pts) / len(pts)
        c.line(x, cy - s * 0.58, x, cy + s * 0.58)
    else:
        pts = shape_pts(nm, cx, cy, s)
        a, b = pts[0], pts[2]
        dx, dy = b[0] - a[0], b[1] - a[1]
        c.line(a[0] - dx * 0.12, a[1] - dy * 0.12, b[0] + dx * 0.12, b[1] + dy * 0.12)
    c.restoreState()

def p_g4(c, sh, y, ybot):
    y = instr(c, y, 'Sumbu simetri membagi bangun menjadi dua bagian yang sama persis kalau dilipat. Apakah garis merah ini sumbu simetri?')
    section_label(c, M, y - 12, 'Bagian A', 'lingkari Ya atau Tidak')
    y -= 20
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3; ch = 118
    for i, (nm, line, _) in enumerate(G4_A):
        r, q = divmod(i, 3)
        x = M + q * (cw + gap); yt = y - r * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=11, size=12)
        draw_shape(c, nm, x + cw / 2, yt - 50, 70, FILLS[i])
        sym_line(c, nm, line, x + cw / 2, yt - 50, 70)
        for k, lab in enumerate(('Ya', 'Tidak')):
            text(c, x + cw / 2 - 30 + k * 60, yt - ch + 12, lab, 13, 'CB', INK, 'c')
    y -= 2 * (ch + 8) + 4
    section_label(c, M, y - 12, 'Bagian B', 'lengkapi gambarnya supaya simetris, lalu warnai')
    y -= 20
    bh = y - ybot
    s = min(20, (bh - 20) / 7)
    for i, (nm, cells) in enumerate(G4_B):
        x = M + i * (W - 2 * M) / 2
        card(c, x + 2, ybot, (W - 2 * M) / 2 - 8, bh)
        gx = x + ((W - 2 * M) / 2 - 10 * s) / 2; gy = ybot + (bh - 6 * s) / 2 - 4
        grid(c, gx, gy, 10, 6, s, Color(0.72, 0.76, 0.80))
        cells_draw(c, cells, gx, gy, s, FILLS[i + 2])
        c.saveState(); c.setStrokeColor(RED); c.setLineWidth(1.8); c.setDash(5, 3)
        c.line(gx + 5 * s, gy - 8, gx + 5 * s, gy + 6 * s + 8); c.restoreState()

def p_g5(c, sh, y, ybot):
    y = instr(c, y, 'Keliling adalah panjang seluruh garis tepi bangun. Hitung keliling dengan menjumlahkan panjang semua sisinya.')
    section_label(c, M, y - 12, 'Bagian A', 'panjang sisi satu petak = 1 cm. Hitung garis tepi yang tebal.')
    y -= 20
    gap = 10; cw = (W - 2 * M - 3 * gap) / 4; ch = 132; s = 18
    for i, (lab, cells) in enumerate(G5_A):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 16, y - 16, str(i + 1), r=11, size=12)
        mx = max(a for a, b in cells) + 1; my = max(b for a, b in cells) + 1
        gx = x + (cw - 6 * s) / 2; gy = y - 98
        grid(c, gx, gy, 6, 4, s)
        cells_draw(c, cells, gx + (6 - mx) // 2 * s, gy + (4 - my) // 2 * s, s, FILLS[i])
        eq(c, x + 12, y - ch + 16, ['Keliling', '[]', 'cm'], size=11.5, bw=30, bh=21)
    y -= ch + 10
    section_label(c, M, y - 12, 'Bagian B', 'gambar tidak sesuai ukuran sebenarnya')
    y -= 20
    gap2 = 12; cw2 = (W - 2 * M - gap2) / 2; ch2 = 136
    for i, (kind, dims) in enumerate(G5_B):
        r, q = divmod(i, 2)
        x = M + q * (cw2 + gap2); yt = y - r * (ch2 + 8)
        card(c, x, yt - ch2, cw2, ch2)
        number_bubble(c, x + 18, yt - 18, str(5 + i))
        cx = x + cw2 / 2; cy = yt - 56
        lab = lambda t, px, py, al='c': text(c, px, py, t, 12, 'CB', K.T['main'], al)
        if kind == 'persegi panjang':
            w, h = 140, 46
            poly_draw(c, [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)], FILLS[i])
            lab(f'{dims[0]} cm', cx, cy - h / 2 - 14); lab(f'{dims[1]} cm', cx + w / 2 + 8, cy - 4, 'l')
        elif kind == 'persegi':
            w = 54
            poly_draw(c, [(cx - w / 2, cy - w / 2), (cx + w / 2, cy - w / 2), (cx + w / 2, cy + w / 2), (cx - w / 2, cy + w / 2)], FILLS[i])
            lab(f'{dims[0]} cm', cx, cy - w / 2 - 14)
        elif kind == 'segitiga':
            a, b, hyp = dims; k = 12
            P = [(cx - a * k / 2, cy - b * k / 2), (cx + a * k / 2, cy - b * k / 2), (cx - a * k / 2, cy + b * k / 2)]
            poly_draw(c, P, FILLS[i])
            lab(f'{a} cm', cx, cy - b * k / 2 - 14); lab(f'{b} cm', cx - a * k / 2 - 6, cy - 4, 'r'); lab(f'{hyp} cm', cx + 10, cy + 6, 'l')
        else:
            bt, tp, k1, _ = dims; k = 18
            off = (bt - tp) / 2; hh = math.sqrt(k1 * k1 - off * off)
            P = [(cx - bt * k / 2, cy - hh * k / 2), (cx + bt * k / 2, cy - hh * k / 2), (cx + tp * k / 2, cy + hh * k / 2), (cx - tp * k / 2, cy + hh * k / 2)]
            poly_draw(c, P, FILLS[i])
            lab(f'{bt} cm', cx, cy - hh * k / 2 - 14); lab(f'{tp} cm', cx, cy + hh * k / 2 + 5)
            lab(f'{k1} cm', cx - (bt + tp) * k / 4 - 8, cy - 4, 'r'); lab(f'{k1} cm', cx + (bt + tp) * k / 4 + 8, cy - 4, 'l')
        text(c, x + 14, yt - ch2 + 36, 'Cara:', 10.5, 'C', MUTED); dotline(c, x + 44, x + cw2 - 14, yt - ch2 + 35)
        eq(c, x + cw2 - 136, yt - ch2 + 15, ['Keliling', '[]', 'cm'], size=11.5, bw=34, bh=21)
    y -= 2 * (ch2 + 8)

def p_g6(c, sh, y, ybot):
    y = instr(c, y, 'Luas adalah banyaknya petak persegi yang menutupi bangun. Hitung petaknya.')
    section_label(c, M, y - 12, 'Bagian A', 'satu petak = 1 satuan luas')
    y -= 20
    gap = 10; cw = (W - 2 * M - 3 * gap) / 4; ch = 128; s = 18
    for i, (lab, cells) in enumerate(G6_A):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 16, y - 16, str(i + 1), r=11, size=12)
        mx = max(a for a, b in cells) + 1; my = max(b for a, b in cells) + 1
        gx = x + (cw - 6 * s) / 2; gy = y - 96
        grid(c, gx, gy, 6, 4, s)
        cells_draw(c, cells, gx + (6 - mx) // 2 * s, gy + (4 - my) // 2 * s, s, FILLS[i + 1])
        eq(c, x + 12, y - ch + 15, ['Luas', '[]', 'petak'], size=11.5, bw=30, bh=21)
    y -= ch + 10
    section_label(c, M, y - 12, 'Bagian B', f'luas persegi panjang = panjang {TIMES} lebar')
    y -= 20
    eh = 60
    card(c, M, y - eh, W - 2 * M, eh, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    s3 = 12
    grid(c, M + 14, y - eh + 8, 4, 3, s3, INK); cells_draw(c, rect_cells(4, 3), M + 14, y - eh + 8, s3, FILLS[0])
    para(c, f'Panjang 4 petak, lebar 3 petak. Ada 3 baris, tiap baris 4 petak. Luas = 4 {TIMES} 3 = <b>12 petak</b>. '
            f'Kalau satu petak berukuran 1 cm kali 1 cm, luasnya 12 cm{SQ} (dibaca: dua belas sentimeter persegi).',
         M + 80, y - 10, W - 2 * M - 100, sty(11, 14))
    y -= eh + 8
    cw4 = (W - 2 * M - 3 * gap) / 4; ch4 = 112
    for i, (p, l) in enumerate(G6_B):
        x = M + i * (cw4 + gap)
        card(c, x, y - ch4, cw4, ch4)
        number_bubble(c, x + 16, y - 16, str(5 + i), r=11, size=12)
        k = min(84 / max(p, 1), 46 / max(l, 1), 10)
        rx = x + (cw4 - p * k) / 2; ry = y - 30 - l * k
        poly_draw(c, [(rx, ry), (rx + p * k, ry), (rx + p * k, ry + l * k), (rx, ry + l * k)], FILLS[i + 2])
        text(c, rx + p * k / 2, ry - 11, f'{p} cm', 10, 'CB', K.T['main'], 'c'); text(c, rx + p * k + 4, ry + l * k / 2 - 3, f'{l} cm', 10, 'CB', K.T['main'])
        eq(c, x + 10, y - ch4 + 14, ['Luas', '[]', 'cm' + SQ], size=11.5, bw=34, bh=21)
    y -= ch4 + 10
    section_label(c, M, y - 12, 'Bagian C', 'bandingkan dua bangun ini')
    y -= 20
    bh = y - ybot
    card(c, M, ybot, W - 2 * M, bh)
    s4 = min(16, (bh - 30) / 3)
    for i, (p, l) in enumerate(G6_C):
        gx = M + 20 + i * 140; gy = ybot + bh - 24 - l * s4
        text(c, gx, ybot + bh - 16, 'Bangun ' + 'PQ'[i], 11.5, 'CB', K.T['main'])
        grid(c, gx, gy, p, l, s4, INK); cells_draw(c, rect_cells(p, l), gx, gy, s4, FILLS[i + 4])
    x2 = M + 300
    eq(c, x2, ybot + bh - 20, ['Luas P', '[]', ' Luas Q', '[]'], size=11.5, bw=30, bh=20)
    eq(c, x2, ybot + bh - 48, ['Keliling P', '[]', ' Keliling Q', '[]'], size=11.5, bw=30, bh=20)
    para(c, 'Luasnya sama. Apakah kelilingnya juga sama? Lingkari: <b>sama / berbeda</b>', x2, ybot + bh - 66, W - M - x2 - 10, sty(11, 14))

def p_g7(c, sh, y, ybot):
    y = instr(c, y, 'Bangun ruang punya panjang, lebar, dan tinggi, jadi bisa dipegang. Tulis nama setiap bangun ruang.')
    y = word_bank(c, y, ['kubus', 'balok', 'tabung', 'kerucut', 'bola', 'limas segi empat'])
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3; ch = 116
    for i, nm in enumerate(G7_ORDER):
        r, q = divmod(i, 3)
        x = M + q * (cw + gap); yt = y - r * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=11, size=12)
        solid(c, nm, x + cw / 2, yt - 52, 86, FILLS[i])
        dotline(c, x + 20, x + cw - 20, yt - ch + 14)
    y -= 2 * (ch + 8) + 4
    section_label(c, M, y - 12, 'Bagian B', 'benda ini mirip bangun ruang apa? Tulis namanya.')
    y -= 20
    n = len(G7_THINGS); cw5 = (W - 2 * M - (n - 1) * 8) / n
    ch5 = y - ybot
    for i, (nm, ans) in enumerate(G7_THINGS):
        x = M + i * (cw5 + 8)
        card(c, x, ybot, cw5, ch5)
        thing(c, nm, x + cw5 / 2, ybot + ch5 - 58, 76)
        text(c, x + cw5 / 2, ybot + ch5 - 116, G7_THING_LABEL[nm], 11, 'CB', K.T['main'], 'c')
        dotline(c, x + 10, x + cw5 - 10, ybot + 16)

def net_draw(c, cells, x, y, s, fill, letters=None):
    mi = min(a for a, b in cells); mj = min(b for a, b in cells)
    for (i, j) in cells:
        c.setFillColor(fill); c.setStrokeColor(INK); c.setLineWidth(1.3)
        c.rect(x + (i - mi) * s, y + (j - mj) * s, s, s, stroke=1, fill=1)
        if letters and (i, j) in letters:
            text(c, x + (i - mi + 0.5) * s, y + (j - mj + 0.5) * s - 5, letters[(i, j)], 14, 'CB', INK, 'c')

def p_g8(c, sh, y, ybot):
    y = instr(c, y, 'Jaring-jaring kubus adalah 6 persegi yang bisa dilipat menjadi kubus. Mana yang bisa? Lingkari Bisa atau Tidak.')
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3; ch = 128; s = 22
    for i, (nm, cells, _) in enumerate(NETS):
        r, q = divmod(i, 3)
        x = M + q * (cw + gap); yt = y - r * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=11, size=12)
        mi = min(a for a, b in cells); mj = min(b for a, b in cells)
        wcol = max(a for a, b in cells) - mi + 1; hrow = max(b for a, b in cells) - mj + 1
        net_draw(c, cells, x + (cw - wcol * s) / 2, yt - 26 - hrow * s + (4 - hrow) * s / 2 - 4, s, FILLS[i])
        for k, lab in enumerate(('Bisa', 'Tidak')):
            text(c, x + cw / 2 - 32 + k * 64, yt - ch + 11, lab, 13, 'CB', INK, 'c')
    y -= 2 * (ch + 8) + 4
    section_label(c, M, y - 12, 'Bagian B', 'sisi yang berhadapan')
    y -= 20
    bh = y - ybot
    card(c, M, ybot, W - 2 * M, bh)
    s2 = 30
    net_draw(c, NETS[0][1], M + 24, ybot + (bh - 3 * s2) / 2, s2, FILLS[0], G8_LETTERS)
    x2 = M + 24 + 4 * s2 + 30
    para(c, 'Kalau jaring-jaring ini dilipat menjadi kubus, sisi mana yang letaknya berhadapan (atas dan bawah, depan dan belakang, kiri dan kanan)? '
            'Kalau sulit, gambar ulang di kertas, gunting, lalu lipat.', x2, ybot + bh - 14, W - M - x2 - 14, sty(11.5, 15))
    for k, L in enumerate(('A', 'B', 'C')):
        eq(c, x2 + k * 120, ybot + 26, [f'{L} \u2194', '[]'], size=14, bw=30, bh=24)

def p_g9(c, sh, y, ybot):
    y = instr(c, y, 'Sisi adalah bidang datar, rusuk adalah garis pertemuan dua sisi, titik sudut adalah pojok bangun. Garis putus-putus adalah rusuk di belakang.')
    rh = 64
    cols = [('Bangun', 120), ('Nama', 130), ('Sisi', 90), ('Rusuk', 90), ('Titik sudut', W - 2 * M - 430)]
    c.setFillColor(K.T['main']); c.rect(M, y - 24, W - 2 * M, 24, stroke=0, fill=1)
    x = M
    for lab, w in cols:
        text(c, x + w / 2, y - 16, lab, 11.5, 'CB', white, 'c'); x += w
    y -= 24
    for i, (nm, sd, rs, tt) in enumerate(G9):
        yt = y - i * rh
        c.setFillColor(white if i % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(M, yt - rh, W - 2 * M, rh, stroke=1, fill=1)
        solid(c, nm, M + 60, yt - rh / 2, 58, FILLS[i])
        text(c, M + 120 + 65, yt - rh / 2 - 4, G9_NAME[nm], 12.5, 'CB', INK, 'c')
        x = M + 250
        for k, v in enumerate((sd, rs, tt)):
            w = cols[2 + k][1]
            abox(c, x + (w - 32) / 2, yt - rh / 2 - 12, 32, 24, v if i == 0 else '')
            x += w
    x = M
    for lab, w in cols[:-1]:
        x += w; c.setStrokeColor(K.T['mid']); c.line(x, y, x, y - len(G9) * rh)
    text(c, M + 6, y - 12, 'Contoh', 9.5, 'CB', K.T['main'])
    y -= len(G9) * rh + 10
    section_label(c, M, y - 12, 'Bagian B', 'lingkari B jika benar, S jika salah')
    y -= 22
    for s, _ in G9_BS:
        text(c, M + 6, y - 13, '\u2022  ' + s, 13)
        for k, ch in enumerate('BS'):
            c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.circle(W - M - 52 + k * 30, y - 9, 10, stroke=1, fill=1)
            text(c, W - M - 52 + k * 30, y - 13.3, ch, 12.5, 'CB', INK, 'c')
        y -= 25
    y -= 6
    section_label(c, M, y - 12, 'Bagian C', 'ayo selidiki')
    y -= 20
    bh = y - ybot
    card(c, M, ybot, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
    para(c, 'Pakai angka di tabelmu. Untuk setiap bangun, hitung: <b>sisi + titik sudut \u2212 rusuk</b>. Apa yang kamu temukan?',
         M + 14, ybot + bh - 10, W - 2 * M - 28, sty(11.5, 15))
    cw4 = (W - 2 * M - 20) / 4
    for i, (nm, *_ ) in enumerate(G9):
        text(c, M + 14 + i * cw4, ybot + 34, G9_NAME[nm], 10.5, 'CB', K.T['main'])
        abox(c, M + 14 + i * cw4, ybot + 8, 40, 22)

def p_g10(c, sh, y, ybot):
    y = instr(c, y, 'Baca soalnya. Yang ditanya keliling (tepi) atau luas (permukaan)? Tulis caranya, lalu jawabannya.')
    gap = 12; cw = (W - 2 * M - gap) / 2
    ch = min((y - ybot - 3 * 10) / 4, 140)
    for i, (body, ans, way, unit) in enumerate(G10):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw - 46, sty(11, 13.8))
        text(c, x + 14, yt - ch + 42, 'Cara:', 10, 'C', MUTED)
        dotline(c, x + 44, x + cw - 14, yt - ch + 41)
        uw = pdfmetrics.stringWidth(unit, 'C', 11)
        bw = 50
        xx = eq(c, x + cw - 14 - uw - 6 - bw - 6 - pdfmetrics.stringWidth('Jawab:', 'CB', 11.5), yt - ch + 17, ['Jawab:', '[]'], size=11.5, bw=bw, bh=21)
        text(c, xx + 6, yt - ch + 13, unit, 11, 'C', INK)

# ================================================================ data lembar
SHEETS = [
 dict(code='G1', kind='BANGUN DATAR', level='Kelas 2', title='Mengenal Bangun Datar', sub='Segitiga, persegi, persegi panjang, dan lingkaran', fn=p_g1,
      tips='Bangun datar tetap sama namanya walaupun diputar atau ukurannya berbeda, contohnya soal 1 dan 5 sama-sama segitiga. '
           'Persegi punya empat sisi yang sama panjang, sedangkan persegi panjang punya dua pasang sisi yang sama panjang. Ajak anak mencari bangun datar di rumah.',
      amati='Anak bisa menamai bangun datar walaupun posisinya diputar atau ukurannya berbeda.'),
 dict(code='G2', kind='BANGUN DATAR', level='Kelas 2-3', title='Sisi dan Titik Sudut', sub='Menghitung sisi dan titik sudut bangun datar', fn=p_g2,
      tips='Minta anak memberi titik pada setiap pojok lalu menghitungnya, dan mewarnai setiap sisi sambil menghitung. '
           'Pada segi banyak seperti ini, banyak sisi selalu sama dengan banyak titik sudut. Lingkaran tidak punya titik sudut.',
      amati='Anak menghitung sisi dan titik sudut tanpa ada yang terlewat atau terhitung dua kali.'),
 dict(code='G3', kind='BANGUN DATAR', level='Kelas 2-4', title='Tangram', sub='Teka-teki tujuh potongan bangun datar', fn=p_g3,
      tips='Tangram terdiri dari 2 segitiga besar, 1 segitiga sedang, 2 segitiga kecil, 1 persegi, dan 1 jajargenjang. '
           'Tempel persegi bawah pada kertas tebal atau kardus bekas sebelum digunting supaya awet. Pengguntingan didampingi orang dewasa.',
      amati='Anak bisa menyusun bentuk baru dari potongan dan menyebut nama setiap potongan.'),
 dict(code='G4', kind='BANGUN DATAR', level='Kelas 3-4', title='Simetri Lipat', sub='Sumbu simetri dan melengkapi gambar simetris', fn=p_g4,
      tips='Cara paling mudah memeriksa simetri adalah melipat. Gunting bangun dari kertas lalu lipat di garisnya: kalau kedua bagian tepat bertumpuk, garis itu sumbu simetri. '
           'Banyak anak mengira diagonal persegi panjang adalah sumbu simetri. Coba lipat bersama untuk membuktikannya.',
      amati='Anak memeriksa simetri dengan membayangkan atau benar-benar melipat, bukan menebak.'),
 dict(code='G5', kind='UKURAN', level='Kelas 3', title='Keliling', sub='Panjang seluruh garis tepi bangun datar', fn=p_g5,
      tips='Keliling adalah jumlah panjang semua sisi. Di Bagian A, minta anak memberi tanda pada setiap ruas garis yang sudah dihitung. '
           'Keempat bangun di Bagian A kelilingnya sama-sama 12 cm walaupun bentuknya berbeda. Ini temuan menarik untuk dibicarakan.',
      amati='Anak menjumlahkan semua sisi, termasuk sisi yang panjangnya tidak ditulis karena sama dengan sisi di depannya.'),
 dict(code='G6', kind='UKURAN', level='Kelas 3-4', title='Luas dengan Petak', sub='Menghitung luas dari petak satuan', fn=p_g6,
      tips='Luas mengukur permukaan, keliling mengukur tepi. Satuan luas ditulis cm\u00b2 (sentimeter persegi). '
           'Bagian C menunjukkan bahwa dua bangun dengan luas sama bisa punya keliling berbeda.',
      amati='Anak memakai perkalian panjang kali lebar untuk persegi panjang, bukan menghitung petak satu per satu.'),
 dict(code='G7', kind='BANGUN RUANG', level='Kelas 2-3', title='Mengenal Bangun Ruang', sub='Kubus, balok, tabung, kerucut, bola, dan limas', fn=p_g7,
      tips='Bangun ruang bisa dipegang. Kumpulkan benda di rumah seperti dadu, kotak susu, kaleng, dan bola, lalu kelompokkan. '
           'Garis putus-putus pada gambar adalah bagian belakang yang tidak terlihat.',
      amati='Anak bisa menyebut nama bangun ruang dan memberi contoh benda di sekitarnya.'),
 dict(code='G8', kind='BANGUN RUANG', level='Kelas 4', title='Jaring-jaring Kubus', sub='Persegi yang bisa dilipat menjadi kubus', fn=p_g8,
      tips='Kubus punya 11 macam jaring-jaring. Susunan 6 persegi yang membentuk persegi panjang 2 kali 3, atau yang punya 5 persegi berjajar, tidak bisa menjadi kubus. '
           'Cara terbaik memeriksa: gambar di kertas berpetak, gunting, lalu lipat.',
      amati='Anak bisa membayangkan lipatan, atau memeriksa dengan menggunting dan melipat sendiri.'),
 dict(code='G9', kind='BANGUN RUANG', level='Kelas 4', title='Sisi, Rusuk, Titik Sudut', sub='Unsur-unsur bangun ruang sisi datar', fn=p_g9,
      tips='Pakai kotak bekas untuk menghitung: tandai setiap rusuk dengan spidol supaya tidak terhitung dua kali. '
           'Bagian C mengajak anak menemukan bahwa hasilnya selalu 2 untuk bangun ruang sisi datar seperti ini. Temuan ini dikenal sebagai rumus Euler.',
      amati='Anak menghitung rusuk yang tidak terlihat (garis putus-putus) juga.'),
 dict(code='G10', kind='SOAL CERITA', level='Kelas 3-4', title='Soal Cerita Keliling dan Luas', sub='Memilih keliling atau luas dalam kehidupan sehari-hari', fn=p_g10,
      tips='Pagar, pita, dan berlari mengelilingi lapangan berarti keliling. Karpet, ubin, dan kertas yang menutupi permukaan berarti luas. '
           'Soal 7 dikerjakan mundur dari keliling, dan soal 8 punya dua langkah.',
      amati='Anak bisa menjelaskan kenapa ia memilih keliling atau luas, dan menulis satuan yang benar.'),
]

def key_text(code):
    if code == 'G1':
        a = ', '.join(f'{i + 1}) {G1_NAME[n]}' for i, n in enumerate(G1_A))
        rc = robot_count()
        return f'{a}. Bagian B: segitiga {rc["segitiga"]}, persegi {rc["persegi"]}, persegi panjang {rc["persegi panjang"]}, lingkaran {rc["lingkaran"]}.'
    if code == 'G2':
        a = ', '.join(f'{nm} {n} sisi dan {n} titik sudut' for nm, n in G2)
        b = ', '.join('B' if t else 'S' for _, t in G2_BS)
        return f'{a}. Bagian B: {b}. Bagian C: gambar bebas.'
    if code == 'G3':
        a = ', '.join(f'{i + 1}) {v}' for i, (_, v) in enumerate(G3_Q))
        return a + '. 5) Potongan 1 dan 2 (segitiga besar), potongan 4 dan 6 (segitiga kecil). Bagian B: dua segitiga kecil disatukan pada sisi miringnya menjadi persegi, pada sisi tegaknya menjadi segitiga atau jajargenjang.'
    if code == 'G4':
        a = ', '.join(f'{i + 1}) {"Ya" if t else "Tidak"}' for i, (_, _, t) in enumerate(G4_A))
        return a + '. Bagian B: gambar sebelah kanan sumbu adalah cerminan gambar kiri, petak demi petak.'
    if code == 'G5':
        a = ', '.join(f'{i + 1}) {perimeter_cells(cl)} cm' for i, (_, cl) in enumerate(G5_A))
        b = []
        for i, (kd, d) in enumerate(G5_B):
            if kd == 'persegi panjang': w = f'{d[0]} + {d[1]} + {d[0]} + {d[1]}'
            elif kd == 'persegi': w = f'4 \u00d7 {d[0]}'
            else: w = ' + '.join(map(str, d))
            b.append(f'{5 + i}) {w} = {keliling(kd, d)} cm')
        return a + '. Bagian B: ' + '; '.join(b) + '.'
    if code == 'G6':
        a = ', '.join(f'{i + 1}) {len(cl)} petak' for i, (_, cl) in enumerate(G6_A))
        b = ', '.join(f'{5 + i}) {p} \u00d7 {l} = {p * l} cm\u00b2' for i, (p, l) in enumerate(G6_B))
        (p1, l1), (p2, l2) = G6_C
        return f'{a}. Bagian B: {b}. Bagian C: luas P = {p1 * l1}, luas Q = {p2 * l2}; keliling P = {2 * (p1 + l1)}, keliling Q = {2 * (p2 + l2)}, jadi kelilingnya berbeda.'
    if code == 'G7':
        a = ', '.join(f'{i + 1}) {G7_SOLID_NAME[n]}' for i, n in enumerate(G7_ORDER))
        b = ', '.join(f'{G7_THING_LABEL[t]}: {a_}' for t, a_ in G7_THINGS)
        return f'{a}. Bagian B: {b}.'
    if code == 'G8':
        a = ', '.join(f'{i + 1}) {"Bisa" if ok else "Tidak"}' for i, (_, _, ok) in enumerate(NETS))
        o = opposite(NETS[0][1], G8_LETTERS)
        return f'{a}. Bagian B: A berhadapan dengan {o["A"]}, B dengan {o["B"]}, C dengan {o["C"]}.'
    if code == 'G9':
        a = ', '.join(f'{G9_NAME[n]}: {s} sisi, {r} rusuk, {t} titik sudut' for n, s, r, t in G9)
        b = ', '.join('B' if t else 'S' for _, t in G9_BS)
        return f'{a}. Bagian B: {b} (balok punya 12 rusuk). Bagian C: hasilnya selalu 2.'
    if code == 'G10':
        return '; '.join(f'{i + 1}) {w} {u}' for i, (_, a, w, u) in enumerate(G10)) + '.'

# ================================================================ sampul
def build_cover(c):
    K.T = K.themes['BANGUN DATAR']
    band = 320
    c.setFillColor(Color(0.08, 0.32, 0.34)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 114, 'Bangun Datar dan', 44, 'CB', white)
    text(c, M + 4, H - 160, 'Bangun Ruang', 44, 'CB', white)
    text(c, M + 4, H - 192, 'Lembar latihan berwarna untuk anak SD', 15.5, 'C', white)
    text(c, M + 4, H - 218, '10 lembar  \u00b7  kelas 2-4  \u00b7  kunci dan panduan', 14, 'CB', Color(0.75, 0.92, 0.92))
    xs = M + 40
    for k, nm in enumerate(['segitiga', 'persegi', 'lingkaran', 'segi enam']):
        draw_shape(c, nm, xs + k * 62, H - band + 62, 50, FILLS[k])
    for k, nm in enumerate(['kubus', 'tabung', 'kerucut', 'limas']):
        solid(c, nm, M + 300 + k * 66, H - band + 64, 66, FILLS[k + 3])
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 116
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. G1, G2, dan G7 untuk kelas 2: mengenal nama bangun datar dan bangun ruang.<br/>'
            '2. G3 sampai G6 untuk kelas 3-4: tangram, simetri, keliling, dan luas. G8 dan G9 untuk kelas 4.<br/>'
            '3. G10 untuk mengulang keliling dan luas dalam soal cerita. Satu lembar cukup 15-20 menit.<br/>'
            '4. Siapkan gunting, penggaris, dan pensil warna. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Istilah mengikuti buku SD di Indonesia: sisi, rusuk, titik sudut, keliling, luas, sumbu simetri, dan jaring-jaring. '
            'Semua gambar dibuat sendiri. Jawaban, potongan tangram, dan jaring-jaring kubus diperiksa dengan program sebelum lembar ini dibuat.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

# ================================================================ main
if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Bangun Datar dan Bangun Ruang SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Bangun-Datar-dan-Bangun-Ruang-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-').replace(',', '')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
