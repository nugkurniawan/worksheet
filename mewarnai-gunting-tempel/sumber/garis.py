# -*- coding: utf-8 -*-
# Gambar garis (line art) untuk seri Mewarnai TK (deswara.id/worksheet).
# Path ditulis seperti SVG (sumbu y ke bawah, satuan bebas) lalu digambar dengan reportlab:
# isi putih (menutupi bagian di belakangnya), garis hitam tebal, ujung dan sambungan bulat.
# Semua gambar seri ini digambar sendiri dengan path ini, tanpa gambar dari pihak lain.
import math, re
from reportlab.lib.colors import Color, white
from reportlab.pdfbase import pdfmetrics

INKL = Color(0.08, 0.08, 0.09)
DOT = Color(0.42, 0.44, 0.48)
OUT, MID, THIN = 6.0, 4.6, 3.6          # tebal garis luar, garis dalam, garis rincian (satuan gambar)
TOK = re.compile(r'[MLCQZ]|-?\d*\.?\d+(?:e-?\d+)?')

def parse(d):
    """daftar (perintah, titik) dari path absolut M L C Q Z"""
    toks = TOK.findall(d); i = 0; out = []; cmd = None; cur = (0, 0); start = (0, 0)
    def num():
        nonlocal i
        v = float(toks[i]); i += 1; return v
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]; i += 1
            if cmd == 'Z':
                out.append(('Z', [])); cur = start; continue
        if cmd == 'M':
            cur = start = (num(), num()); out.append(('M', [cur])); cmd = 'L'
        elif cmd == 'L':
            cur = (num(), num()); out.append(('L', [cur]))
        elif cmd == 'C':
            p1 = (num(), num()); p2 = (num(), num()); cur = (num(), num()); out.append(('C', [p1, p2, cur]))
        elif cmd == 'Q':
            q = (num(), num()); e = (num(), num())
            p1 = (cur[0] + 2 / 3 * (q[0] - cur[0]), cur[1] + 2 / 3 * (q[1] - cur[1]))
            p2 = (e[0] + 2 / 3 * (q[0] - e[0]), e[1] + 2 / 3 * (q[1] - e[1]))
            cur = e; out.append(('C', [p1, p2, cur]))
        else:
            raise ValueError('perintah tidak dikenal: %r' % cmd)
    return out

def _xform(d, fx, fy):
    toks = TOK.findall(d); res = []; xi = True
    for t in toks:
        if t.isalpha():
            res.append(t); xi = True; continue
        res.append('%.3f' % (fx(float(t)) if xi else fy(float(t))))
        xi = not xi
    return ' '.join(res)

def mirror(d, cx):
    """cerminkan path terhadap garis tegak x = cx"""
    return _xform(d, lambda x: 2 * cx - x, lambda y: y)

def move(d, dx, dy, k=1.0, ox=0, oy=0):
    """geser (dan perbesar k kali terhadap titik ox, oy)"""
    return _xform(d, lambda x: ox + (x - ox) * k + dx, lambda y: oy + (y - oy) * k + dy)

def ellipse_d(cx, cy, rx, ry):
    k = 0.5523
    return ('M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g Z' %
            (cx + rx, cy, cx + rx, cy + k * ry, cx + k * rx, cy + ry, cx, cy + ry,
             cx - k * rx, cy + ry, cx - rx, cy + k * ry, cx - rx, cy,
             cx - rx, cy - k * ry, cx - k * rx, cy - ry, cx, cy - ry,
             cx + k * rx, cy - ry, cx + rx, cy - k * ry, cx + rx, cy))

def rrect_d(x, y, w, h, r):
    """persegi panjang bersudut bulat, (x, y) kiri atas"""
    k = 0.5523 * r
    return ('M %g %g L %g %g C %g %g %g %g %g %g L %g %g C %g %g %g %g %g %g L %g %g C %g %g %g %g %g %g '
            'L %g %g C %g %g %g %g %g %g Z' % (
        x + r, y, x + w - r, y, x + w - r + k, y, x + w, y + r - k, x + w, y + r,
        x + w, y + h - r, x + w, y + h - r + k, x + w - r + k, y + h, x + w - r, y + h,
        x + r, y + h, x + r - k, y + h, x, y + h - r + k, x, y + h - r,
        x, y + r, x, y + r - k, x + r - k, y, x + r, y))

def heart_d(cx, cy, s):
    return ('M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g Z' % (
        cx, cy + 0.9 * s,
        cx - 0.35 * s, cy + 0.6 * s, cx - 1.0 * s, cy + 0.15 * s, cx - 1.0 * s, cy - 0.35 * s,
        cx - 1.0 * s, cy - 0.85 * s, cx - 0.25 * s, cy - 1.0 * s, cx, cy - 0.5 * s,
        cx + 0.25 * s, cy - 1.0 * s, cx + 1.0 * s, cy - 0.85 * s, cx + 1.0 * s, cy - 0.35 * s,
        cx + 1.0 * s, cy + 0.15 * s, cx + 0.35 * s, cy + 0.6 * s, cx, cy + 0.9 * s))

def star_d(cx, cy, ro, ri=None, n=5, rot=-90):
    """bintang bersudut agak bulat"""
    ri = ri or ro * 0.48
    pts = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return 'M ' + ' L '.join('%.2f %.2f' % p for p in pts) + ' Z'

def blob_d(pts, tension=0.5):
    """kurva tertutup halus lewat titik-titik (Catmull-Rom)"""
    n = len(pts); d = 'M %.2f %.2f' % pts[0]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 3, p1[1] + (p2[1] - p0[1]) * tension / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 3, p2[1] - (p3[1] - p1[1]) * tension / 3)
        d += ' C %.2f %.2f %.2f %.2f %.2f %.2f' % (c1 + c2 + p2)
    return d + ' Z'

def cloud_d(cx, cy, w, h):
    """awan: beberapa lengkung di atas, dasar datar membulat"""
    x0, x1, yb = cx - w / 2, cx + w / 2, cy + h / 2
    return ('M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g '
            'C %g %g %g %g %g %g Z' % (
        x0 + 0.12 * w, yb,
        x0 - 0.06 * w, yb, x0 - 0.04 * w, cy - 0.05 * h, x0 + 0.16 * w, cy,
        x0 + 0.14 * w, cy - 0.55 * h, x0 + 0.42 * w, cy - 0.70 * h, cx, cy - 0.30 * h,
        x0 + 0.58 * w, cy - 0.85 * h, x1 - 0.06 * w, cy - 0.70 * h, x1 - 0.14 * w, cy - 0.02 * h,
        x1 + 0.06 * w, cy + 0.02 * h, x1 + 0.04 * w, yb, x1 - 0.12 * w, yb,
        x1 - 0.4 * w, yb, x0 + 0.4 * w, yb, x0 + 0.12 * w, yb))

class Art:
    """kanvas gambar: (x, y) kiri bawah kotak dalam pt, s = pt per satuan, h = tinggi gambar dalam satuan.
    dotted=True: semua garis jadi titik-titik abu-abu (untuk ditebalkan), tanpa isi hitam.
    key: {nama bagian: warna} untuk kunci berwarna (bagian bernama diisi warnanya)."""
    def __init__(self, c, x, y, s, h, dotted=False, key=None):
        self.c = c; self.x = x; self.y = y; self.s = s; self.h = h; self.dotted = dotted; self.key = key or {}
    def pt(self, px, py):
        return self.x + px * self.s, self.y + (self.h - py) * self.s
    def _path(self, d):
        p = self.c.beginPath()
        for cmd, pts in parse(d):
            pts = [self.pt(*q) for q in pts]
            if cmd == 'M': p.moveTo(*pts[0])
            elif cmd == 'L': p.lineTo(*pts[0])
            elif cmd == 'C': p.curveTo(*pts[0], *pts[1], *pts[2])
            elif cmd == 'Z': p.close()
        return p
    def shape(self, d, lw=OUT, fill=white, stroke=True, part=None):
        """bidang tertutup; part = nama bagian untuk kunci berwarna"""
        c = self.c; c.saveState(); c.setLineCap(1); c.setLineJoin(1)
        if part and part in self.key: fill = self.key[part]
        if self.dotted:
            c.setStrokeColor(DOT); c.setLineWidth(max(lw * 0.6, 2.8) * self.s); c.setDash(0.1, 6.5 * self.s)
            if fill is not None and fill is not white: fill = white
        else:
            c.setStrokeColor(INKL); c.setLineWidth(lw * self.s)
        if fill is not None: c.setFillColor(fill)
        c.drawPath(self._path(d), stroke=1 if stroke else 0, fill=1 if fill is not None else 0)
        c.restoreState()
    def line(self, d, lw=MID):
        self.shape(d, lw, fill=None)
    def ink(self, d):
        """bidang hitam penuh (pupil, biji)"""
        self.shape(d, 0.8, fill=INKL)
    def ellipse(self, cx, cy, rx, ry, lw=OUT, fill=white, part=None):
        self.shape(ellipse_d(cx, cy, rx, ry), lw, fill, part=part)
    def circle(self, cx, cy, r, lw=OUT, fill=white, part=None):
        self.ellipse(cx, cy, r, r, lw, fill, part)
    def dot(self, cx, cy, r):
        if self.dotted: self.circle(cx, cy, r, THIN, fill=None)
        else: self.shape(ellipse_d(cx, cy, r, r), 0.5, fill=INKL)
    def clip(self, d):
        """yang digambar sesudahnya hanya tampak di dalam d; tutup dengan unclip()"""
        self.c.saveState(); self.c.clipPath(self._path(d), stroke=0, fill=0)
    def unclip(self):
        self.c.restoreState()
    def label(self, cx, cy, s, size, font='CB'):
        """huruf/angka di tengah bidang (untuk warnai sesuai angka/huruf)"""
        x, y = self.pt(cx, cy); sz = size * self.s
        self.c.setFillColor(INKL); self.c.setFont(font, sz)
        self.c.drawCentredString(x, y - sz * 0.36, s)
    # ---- wajah lucu
    def eye(self, cx, cy, rx, ry):
        if self.dotted:
            self.ellipse(cx, cy, rx, ry, THIN, fill=None); return
        self.shape(ellipse_d(cx, cy, rx, ry), 0.8, fill=INKL)
        self.shape(ellipse_d(cx + rx * 0.34, cy - ry * 0.38, rx * 0.36, rx * 0.36), 0.1, fill=white, stroke=False)
        self.shape(ellipse_d(cx - rx * 0.3, cy + ry * 0.45, rx * 0.17, rx * 0.17), 0.1, fill=white, stroke=False)
    def face(self, cx, cy, s=1.0, cheeks=True, mouth='senyum'):
        """dua mata, pipi, mulut; s = skala (1 = mata selebar 15 satuan)"""
        dx = 26 * s
        self.eye(cx - dx, cy, 10 * s, 13 * s); self.eye(cx + dx, cy, 10 * s, 13 * s)
        if cheeks:
            self.ellipse(cx - dx - 12 * s, cy + 22 * s, 9 * s, 5.5 * s, THIN * min(1, s + 0.2))
            self.ellipse(cx + dx + 12 * s, cy + 22 * s, 9 * s, 5.5 * s, THIN * min(1, s + 0.2))
        my = cy + 17 * s
        if mouth == 'senyum':
            self.line('M %g %g C %g %g %g %g %g %g' % (cx - 10 * s, my, cx - 6 * s, my + 10 * s, cx + 6 * s, my + 10 * s, cx + 10 * s, my),
                      THIN * min(1, s + 0.25))
        elif mouth == 'tertawa':
            self.shape('M %g %g C %g %g %g %g %g %g Z' % (cx - 11 * s, my, cx - 8 * s, my + 16 * s, cx + 8 * s, my + 16 * s, cx + 11 * s, my),
                       THIN * min(1, s + 0.25))

def union(a, ds, lw=OUT, part=None):
    """beberapa bidang digabung: hanya garis tepi luarnya yang tampak (mis. daun pohon, awan, bulu)"""
    for d in ds: a.shape(d, lw * 2, part=part)
    fill = a.key.get(part, white) if part else white
    for d in ds: a.shape(d, lw, fill=fill, stroke=False)
