# -*- coding: utf-8 -*-
# Penggambar huruf Arab (hijaiyah) untuk reportlab.
# Reportlab tidak bisa menyusun (shaping) huruf Arab, jadi teks disusun dulu dengan
# HarfBuzz (uharfbuzz) memakai font Noto Naskh Arabic (SIL OFL), lalu bentuk tiap glyph
# diambil dengan fontTools dan digambar sebagai jalur (path) vektor.
# HarfBuzz mengembalikan glyph teks kanan-ke-kiri dalam urutan visual (kiri ke kanan),
# jadi glyph cukup digambar berurutan dari kiri.
import os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from fontTools.pens.boundsPen import BoundsPen

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = {
    'R': os.path.join(HERE, 'font', 'NotoNaskhArabic-Regular.ttf'),
    'B': os.path.join(HERE, 'font', 'NotoNaskhArabic-Bold.ttf'),
}
_cache = {}


class _RLPen(BasePen):
    def __init__(self, glyphset, path, k, ox, oy):
        super().__init__(glyphset)
        self.p, self.k, self.ox, self.oy = path, k, ox, oy

    def _t(self, pt):
        return (self.ox + pt[0] * self.k, self.oy + pt[1] * self.k)

    def _moveTo(self, pt):
        self.p.moveTo(*self._t(pt))

    def _lineTo(self, pt):
        self.p.lineTo(*self._t(pt))

    def _curveToOne(self, p1, p2, p3):
        a, b, c = self._t(p1), self._t(p2), self._t(p3)
        self.p.curveTo(a[0], a[1], b[0], b[1], c[0], c[1])

    def _qCurveToOne(self, p1, p2):
        # kurva kuadrat TrueType -> kubik
        p0 = self._getCurrentPoint()
        c1 = (p0[0] + 2.0 / 3 * (p1[0] - p0[0]), p0[1] + 2.0 / 3 * (p1[1] - p0[1]))
        c2 = (p2[0] + 2.0 / 3 * (p1[0] - p2[0]), p2[1] + 2.0 / 3 * (p1[1] - p2[1]))
        self._curveToOne(c1, c2, p2)

    def _closePath(self):
        self.p.close()


def _font(w):
    if w not in _cache:
        data = open(FONTS[w], 'rb').read()
        f = hb.Font(hb.Face(data))
        tt = TTFont(FONTS[w])
        _cache[w] = (f, tt, tt.getGlyphSet(), tt.getGlyphOrder(), tt['head'].unitsPerEm)
    return _cache[w]


def shape(s, w='R'):
    f, tt, gs, order, upem = _font(w)
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(f, buf, {})
    return buf.glyph_infos, buf.glyph_positions


def glyph_names(s, w='R'):
    f, tt, gs, order, upem = _font(w)
    infos, _ = shape(s, w)
    return [order[i.codepoint] for i in infos]


def bbox(s, size, w='R'):
    """Kotak batas (x0, y0, x1, y1) relatif terhadap titik awal kiri & garis dasar."""
    f, tt, gs, order, upem = _font(w)
    infos, pos = shape(s, w)
    k = size / upem
    xs, ys, cx = [], [], 0
    for info, p in zip(infos, pos):
        bp = BoundsPen(gs)
        gs[order[info.codepoint]].draw(bp)
        if bp.bounds:
            x0, y0, x1, y1 = bp.bounds
            ox, oy = cx + p.x_offset, p.y_offset
            xs += [ox + x0, ox + x1]
            ys += [oy + y0, oy + y1]
        cx += p.x_advance
    if not xs:
        return (0, 0, 0, 0)
    return (min(xs) * k, min(ys) * k, max(xs) * k, max(ys) * k)


def draw(c, x, y, s, size, color=None, w='R', stroke=None, line_w=1.0, dash=None):
    """Gambar teks Arab s mulai dari x (tepi kiri visual), garis dasar y."""
    f, tt, gs, order, upem = _font(w)
    infos, pos = shape(s, w)
    k = size / upem
    path = c.beginPath()
    cx = x
    for info, p in zip(infos, pos):
        pen = _RLPen(gs, path, k, cx + p.x_offset * k, y + p.y_offset * k)
        gs[order[info.codepoint]].draw(pen)
        cx += p.x_advance * k
    c.saveState()
    if color is not None:
        c.setFillColor(color)
    if stroke is not None:
        c.setStrokeColor(stroke); c.setLineWidth(line_w); c.setLineJoin(1); c.setLineCap(1)
        if dash:
            c.setDash(*dash)
    c.drawPath(path, stroke=1 if stroke is not None else 0, fill=1 if color is not None else 0, fillMode=1)
    c.restoreState()


def fit(s, size, maxw, maxh, w='R'):
    """Ukuran huruf terbesar <= size yang muat di kotak maxw x maxh."""
    x0, y0, x1, y1 = bbox(s, size, w)
    bw, bh = max(x1 - x0, 1e-6), max(y1 - y0, 1e-6)
    return size * min(1.0, maxw / bw, maxh / bh)


def draw_c(c, s, cx, cy, size, maxw=None, maxh=None, **kw):
    """Gambar s dengan pusat kotak batasnya di (cx, cy); diperkecil bila tidak muat."""
    w = kw.get('w', 'R')
    if maxw or maxh:
        size = fit(s, size, maxw or 1e9, maxh or 1e9, w)
    x0, y0, x1, y1 = bbox(s, size, w)
    draw(c, cx - (x0 + x1) / 2, cy - (y0 + y1) / 2, s, size, **kw)
    return size
