# -*- coding: utf-8 -*-
# Penggambar aksara Jawa untuk reportlab.
# Reportlab tidak bisa menyusun (shaping) aksara Jawa, jadi teks disusun dulu
# dengan HarfBuzz (uharfbuzz) memakai font Noto Sans Javanese, lalu bentuk tiap
# glyph diambil dengan fontTools dan digambar sebagai jalur (path) vektor.
import os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = {
    'R': os.path.join(HERE, 'font', 'NotoSansJavanese-Regular.ttf'),
    'B': os.path.join(HERE, 'font', 'NotoSansJavanese-Bold.ttf'),
}
_cache = {}


class _RLPen(BasePen):
    def __init__(self, glyphset, path, sx, sy, ox, oy):
        super().__init__(glyphset)
        self.p, self.sx, self.sy, self.ox, self.oy = path, sx, sy, ox, oy

    def _t(self, pt):
        return (self.ox + pt[0] * self.sx, self.oy + pt[1] * self.sy)

    def _moveTo(self, pt):
        self.p.moveTo(*self._t(pt))

    def _lineTo(self, pt):
        self.p.lineTo(*self._t(pt))

    def _curveToOne(self, p1, p2, p3):
        a, b, c = self._t(p1), self._t(p2), self._t(p3)
        self.p.curveTo(a[0], a[1], b[0], b[1], c[0], c[1])

    def _closePath(self):
        self.p.close()


def _font(w):
    if w not in _cache:
        data = open(FONTS[w], 'rb').read()
        face = hb.Face(data)
        f = hb.Font(face)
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


def width(s, size, w='R'):
    f, tt, gs, order, upem = _font(w)
    _, pos = shape(s, w)
    return sum(p.x_advance for p in pos) * size / upem


MARKS = {'i', 'u', 'taling', 'ae', 'tarung', 'layar', 'cecak', 'wignyan', 'pangkon'}


def draw(c, x, y, s, size, color=None, w='R', align='l', stroke=None, line_w=1.0, dash=None, mark_color=None):
    """Gambar teks aksara Jawa s dengan garis dasar di y. align: l, c, r.
    stroke: warna garis tepi; color None = tanpa isi.
    mark_color: warna khusus untuk sandhangan (wulu, suku, taling, pepet, tarung, dll.)."""
    f, tt, gs, order, upem = _font(w)
    infos, pos = shape(s, w)
    k = size / upem
    tw = sum(p.x_advance for p in pos) * k
    if align == 'c':
        x -= tw / 2
    elif align == 'r':
        x -= tw
    base, mark = c.beginPath(), c.beginPath()
    cx = x
    for info, p in zip(infos, pos):
        name = order[info.codepoint]
        target = mark if (mark_color is not None and name.split('.')[0] in MARKS) else base
        pen = _RLPen(gs, target, k, k, cx + p.x_offset * k, y + p.y_offset * k)
        gs[name].draw(pen)
        cx += p.x_advance * k
    for path, col in ((base, color), (mark, mark_color)):
        if col is None and stroke is None:
            continue
        c.saveState()
        if col is not None:
            c.setFillColor(col)
        if stroke is not None:
            c.setStrokeColor(stroke)
            c.setLineWidth(line_w)
            c.setLineJoin(1)
            c.setLineCap(1)
            if dash:
                c.setDash(*dash)
        c.drawPath(path, stroke=1 if stroke is not None else 0, fill=1 if col is not None else 0, fillMode=1)
        c.restoreState()
    return tw


def bbox(s, size, w='R'):
    """Kotak batas (x0, y0, x1, y1) relatif terhadap titik awal & garis dasar."""
    from fontTools.pens.boundsPen import BoundsPen
    f, tt, gs, order, upem = _font(w)
    infos, pos = shape(s, w)
    k = size / upem
    xs, ys = [], []
    cx = 0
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
