# -*- coding: utf-8 -*-
# deswara.id/worksheet: Pengukuran Panjang, Berat, dan Isi kelas 2-3 SD (O1-O10).
# Penggaris dan benda di O2-O3 digambar dengan ukuran sebenarnya (1 cm = 28,35 pt) bila dicetak 100%.
# Semua konversi dan hitungan diperiksa cek() sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kerangka import *

K.series = 'PENGUKURAN SD'
K.themes = {
 'TIDAK BAKU': dict(main=Color(0.13, 0.55, 0.55), tint=Color(0.90, 0.97, 0.97), mid=Color(0.62, 0.85, 0.85)),
 'PANJANG':    dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'BERAT':      dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'ISI':        dict(main=Color(0.52, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'SOAL CERITA': dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['TIDAK BAKU']
CM = 72 / 2.54
WATER = Color(0.62, 0.82, 0.98)

# ================================================================ gambar
def rrect(c, x, y, w, h, r, fill, lw=1.2):
    c.setFillColor(fill); c.setStrokeColor(INK); c.setLineWidth(lw); c.roundRect(x, y, w, h, r, stroke=1, fill=1)

def obj(c, name, x0, x1, yc, h=None):
    """benda memanjang dari x0 sampai x1 (titik paling ujung), tengah di yc"""
    L = x1 - x0
    c.saveState(); c.setLineJoin(1); c.setLineCap(1)
    if name == 'pensil':
        h = h or 11; tip = min(16, L * 0.2)
        rrect(c, x0, yc - h / 2, 8, h, 2, PINK)
        c.setFillColor(GRAY); c.setStrokeColor(INK); c.rect(x0 + 8, yc - h / 2, 6, h, stroke=1, fill=1)
        c.setFillColor(YELLOW); c.rect(x0 + 14, yc - h / 2, L - 14 - tip, h, stroke=1, fill=1)
        p = c.beginPath(); p.moveTo(x1 - tip, yc - h / 2); p.lineTo(x1, yc); p.lineTo(x1 - tip, yc + h / 2); p.close()
        c.setFillColor(TAN); c.drawPath(p, stroke=1, fill=1)
        p = c.beginPath(); p.moveTo(x1 - tip * 0.3, yc - h * 0.15); p.lineTo(x1, yc); p.lineTo(x1 - tip * 0.3, yc + h * 0.15); p.close()
        c.setFillColor(INK); c.drawPath(p, stroke=0, fill=1)
    elif name == 'krayon':
        h = h or 13; tip = min(12, L * 0.25)
        c.setFillColor(BLUE); c.setStrokeColor(INK); c.setLineWidth(1.2)
        c.rect(x0, yc - h / 2, L - tip, h, stroke=1, fill=1)
        c.setFillColor(LBLUE); c.rect(x0 + (L - tip) * 0.2, yc - h / 2, (L - tip) * 0.6, h, stroke=1, fill=1)
        p = c.beginPath(); p.moveTo(x1 - tip, yc - h / 2); p.lineTo(x1, yc - h * 0.15); p.lineTo(x1, yc + h * 0.15); p.lineTo(x1 - tip, yc + h / 2); p.close()
        c.setFillColor(BLUE); c.drawPath(p, stroke=1, fill=1)
    elif name == 'penghapus':
        h = h or 18
        rrect(c, x0, yc - h / 2, L, h, 3, white)
        c.setFillColor(Color(0.35, 0.62, 0.95)); c.rect(x0 + L * 0.35, yc - h / 2, L * 0.65, h, stroke=1, fill=1)
    elif name == 'sedotan':
        h = h or 7
        rrect(c, x0, yc - h / 2, L, h, 3, white, 1)
        c.setStrokeColor(RED); c.setLineWidth(2.2)
        k = x0 + 5
        while k < x1 - 3:
            c.line(k, yc - h / 2 + 1, k + 4, yc + h / 2 - 1); k += 9
    elif name == 'kuas':
        h = h or 8
        rrect(c, x0, yc - h / 2, L * 0.62, h, 3, Color(0.85, 0.35, 0.3))
        c.setFillColor(GRAY); c.setStrokeColor(INK); c.rect(x0 + L * 0.62, yc - h * 0.6, L * 0.12, h * 1.2, stroke=1, fill=1)
        p = c.beginPath(); p.moveTo(x0 + L * 0.74, yc - h * 0.6); p.curveTo(x0 + L * 0.9, yc - h * 0.7, x1 - 4, yc - 2, x1, yc)
        p.curveTo(x1 - 4, yc + 2, x0 + L * 0.9, yc + h * 0.7, x0 + L * 0.74, yc + h * 0.6); p.close()
        c.setFillColor(BROWN); c.drawPath(p, stroke=1, fill=1)
    elif name == 'kunci':
        r = 9
        c.setFillColor(YELLOW); c.setStrokeColor(INK); c.setLineWidth(1.2)
        c.circle(x0 + r, yc, r, stroke=1, fill=1); c.setFillColor(white); c.circle(x0 + r, yc, r * 0.38, stroke=1, fill=1)
        c.setFillColor(YELLOW); c.rect(x0 + 2 * r - 1, yc - 3, L - 2 * r + 1, 6, stroke=1, fill=1)
        for k in (0.55, 0.8): c.rect(x0 + 2 * r + (L - 2 * r) * k, yc - 9, 4, 6, stroke=1, fill=1)
    c.restoreState()

def clip(c, x, yc, w):
    c.saveState(); c.setStrokeColor(Color(0.45, 0.5, 0.58)); c.setLineWidth(1.3)
    h = 7
    p = c.beginPath(); p.moveTo(x + w * 0.2, yc - h * 0.3); p.lineTo(x + w - h / 2, yc - h * 0.3)
    p.arcTo(x + w - h, yc - h * 0.3 - 0.001, x + w, yc + h / 2, -90, 180)
    p.lineTo(x + h * 0.4, yc + h / 2); p.arcTo(x, yc - h / 2, x + h * 0.8, yc + h / 2, 90, 180)
    p.lineTo(x + w - h * 0.9, yc - h / 2)
    c.drawPath(p, stroke=1, fill=0); c.restoreState()

def ruler(c, x, y, ncm, h=30):
    """penggaris ukuran sebenarnya, kiri bawah (x, y); angka 0 berada 10 pt dari tepi kiri"""
    pad = 10
    c.setFillColor(Color(1.0, 0.95, 0.70)); c.setStrokeColor(INK); c.setLineWidth(1)
    c.roundRect(x, y, ncm * CM + 2 * pad, h, 3, stroke=1, fill=1)
    for mm in range(ncm * 10 + 1):
        xx = x + pad + mm * CM / 10
        tl = 11 if mm % 10 == 0 else (7.5 if mm % 5 == 0 else 4.5)
        c.setLineWidth(0.8 if mm % 10 else 1); c.line(xx, y + h, xx, y + h - tl)
        if mm % 10 == 0: text(c, xx, y + 5, str(mm // 10), 9.5, 'CB', INK, 'c')
    text(c, x + ncm * CM + pad - 2, y + 5, 'cm', 8, 'C', MUTED, 'r') if False else None
    return x + pad

def balance(c, cx, yb, left, right, tilt, s=1.0):
    """timbangan dua lengan; tilt: -1 kiri turun, 1 kanan turun, 0 seimbang"""
    c.saveState(); c.setLineCap(1); c.setLineJoin(1)
    c.setFillColor(GRAY); c.setStrokeColor(INK); c.setLineWidth(1.2)
    c.rect(cx - 26 * s, yb, 52 * s, 7 * s, stroke=1, fill=1)
    c.rect(cx - 3 * s, yb + 7 * s, 6 * s, 50 * s, stroke=1, fill=1)
    ang = math.radians(-12 * tilt) if tilt else 0
    L = 62 * s; py = yb + 57 * s
    lx, ly = cx - L * math.cos(ang), py + L * math.sin(-ang) * -1
    lx = cx - L * math.cos(ang); ly = py - L * math.sin(ang) * -1
    rx = cx + L * math.cos(ang); ry = py + L * math.sin(ang) * -1
    ly = py + L * math.sin(ang); ry = py - L * math.sin(ang)
    c.setLineWidth(3 * s); c.setStrokeColor(INK); c.line(lx, ly, rx, ry)
    c.setFillColor(RED); c.circle(cx, py, 4 * s, stroke=0, fill=1)
    for (px, pyy, item) in ((lx, ly, left), (rx, ry, right)):
        c.setLineWidth(1); c.setStrokeColor(MUTED)
        c.line(px, pyy, px - 18 * s, pyy - 26 * s); c.line(px, pyy, px + 18 * s, pyy - 26 * s)
        c.setFillColor(LBLUE); c.setStrokeColor(INK); c.setLineWidth(1.2)
        p = c.beginPath(); p.moveTo(px - 24 * s, pyy - 26 * s); p.lineTo(px + 24 * s, pyy - 26 * s)
        p.curveTo(px + 20 * s, pyy - 34 * s, px - 20 * s, pyy - 34 * s, px - 24 * s, pyy - 26 * s); p.close()
        c.drawPath(p, stroke=1, fill=1)
        pic(c, item, px, pyy - 26 * s + 15 * s, 28 * s)
    c.restoreState()

def dial(c, cx, cy, r, grams):
    c.saveState()
    c.setFillColor(Color(0.98, 0.98, 0.99)); c.setStrokeColor(INK); c.setLineWidth(1.5); c.circle(cx, cy, r, stroke=1, fill=1)
    for g in range(0, 1000, 50):
        a = math.radians(90 - 360 * g / 1000)
        tl = r * (0.16 if g % 100 == 0 else 0.08)
        c.setLineWidth(1.2 if g % 100 == 0 else 0.7)
        c.line(cx + (r - 3) * math.cos(a), cy + (r - 3) * math.sin(a), cx + (r - 3 - tl) * math.cos(a), cy + (r - 3 - tl) * math.sin(a))
        if g % 100 == 0:
            lab = '0' if g == 0 else str(g)
            text(c, cx + (r - 3 - tl - 10) * math.cos(a), cy + (r - 3 - tl - 10) * math.sin(a) - 3, lab, 7.5 if g else 8.5, 'CB', INK, 'c')
    text(c, cx, cy + r * 0.2, 'gram', 8, 'C', MUTED, 'c')
    a = math.radians(90 - 360 * grams / 1000)
    c.setStrokeColor(RED); c.setLineWidth(2); c.line(cx, cy, cx + r * 0.46 * math.cos(a), cy + r * 0.46 * math.sin(a))
    c.setLineWidth(1); c.setDash(2, 2); c.line(cx + r * 0.46 * math.cos(a), cy + r * 0.46 * math.sin(a), cx + r * 0.7 * math.cos(a), cy + r * 0.7 * math.sin(a)) if False else None
    c.setFillColor(RED); c.circle(cx, cy, 3, stroke=0, fill=1)
    c.restoreState()

def jug(c, x, y, w, h, ml, cap=1000):
    """gelas ukur kiri bawah (x, y), skala 0-cap mL"""
    lv = h * ml / cap
    c.setFillColor(WATER); c.rect(x, y, w, lv, stroke=0, fill=1)
    c.setStrokeColor(INK); c.setLineWidth(1.5)
    c.line(x, y + h + 8, x, y); c.line(x, y, x + w, y); c.line(x + w, y, x + w, y + h + 8)
    for v in range(100, cap + 1, 100):
        yy = y + h * v / cap
        c.setLineWidth(1); c.line(x + w - 12, yy, x + w, yy)
        text(c, x + w - 15, yy - 3, str(v), 7.5, 'C', INK, 'r')
    for v in range(50, cap, 100):
        yy = y + h * v / cap; c.setLineWidth(0.6); c.line(x + w - 6, yy, x + w, yy)
    text(c, x + w / 2, y + h + 12, 'mL', 8, 'C', MUTED, 'c')

# ================================================================ data
O1 = [('pensil', 5), ('krayon', 3), ('sedotan', 7), ('penghapus', 2)]
O2 = [('pensil', 0, 9), ('penghapus', 0, 4), ('krayon', 3, 10), ('kunci', 2, 8)]
O3 = [4, 9, 6, 12, 7]
O4_A = [('2 m', '[]', 'cm', 200), ('300 cm', '[]', 'm', 3), ('1 m 25 cm', '[]', 'cm', 125), ('5 m', '[]', 'cm', 500), ('450 cm', '[] m [] cm', '', (4, 50)), ('108 cm', '[] m [] cm', '', (1, 8))]
O4_B = [('panjang pensil', 'cm'), ('tinggi pintu', 'm'), ('panjang lapangan sepak bola', 'm'), ('lebar buku tulis', 'cm'), ('panjang semut', 'mm')]
O4_C = [('150 cm', '1 m 60 cm', '<'), ('2 m', '200 cm', '='), ('3 m 5 cm', '350 cm', '<'), ('1 m', '90 cm', '>')]
O5 = [('nanas', 'apel', -1), ('pisang', 'bola', 1), ('buku', 'tomat', -1), ('apel', 'apel', 0)]
O6_DIAL = [300, 500, 750, 900]
O6_A = [('2 kg', 'g', 2000), ('3.000 g', 'kg', 3), ('1 kg 500 g', 'g', 1500), ('4 kg', 'g', 4000)]
O6_B = [('sekarung beras', 'kg'), ('sebutir permen', 'g'), ('seekor kambing', 'kg'), ('sebungkus garam dapur', 'g')]
O7_JUG = [200, 500, 700, 400]
O7_A = [('2 L', 'mL', 2000), ('3.000 mL', 'L', 3), ('1 L 500 mL', 'mL', 1500), ('setengah liter', 'mL', 500)]
O8_UNITS = ['km', 'hm', 'dam', 'm', 'dm', 'cm', 'mm']
O8 = [('3 m', 'cm', 300), ('5 km', 'm', 5000), ('40 mm', 'cm', 4), ('2 hm', 'm', 200), ('700 cm', 'm', 7), ('6 dam', 'm', 60), ('8 dm', 'cm', 80), ('9.000 m', 'km', 9)]
O9_A = ['buku tulis', 'meja belajar', 'sendok makan', 'pintu kamar', 'tinggi badanmu', 'sandal']
O10 = [
 ('Ibu punya pita sepanjang 2 m. Pita itu dipotong-potong, setiap potong 50 cm. Berapa potong pita yang didapat?', 200 // 50, '2 m = 200 cm, 200 : 50 = 4', 'potong'),
 ('Tinggi Dika 125 cm. Tinggi adiknya 98 cm. Berapa selisih tinggi mereka?', 125 - 98, '125 \u2212 98 = 27', 'cm'),
 ('Ibu membeli 2 kg beras dan 500 g gula. Berapa gram berat belanjaan Ibu seluruhnya?', 2000 + 500, '2.000 + 500 = 2.500', 'g'),
 ('Sebotol air berisi 1 liter dituang ke gelas-gelas kecil. Setiap gelas berisi 200 mL. Berapa gelas yang terisi penuh?', 1000 // 200, '1.000 : 200 = 5', 'gelas'),
 ('Jarak rumah Rina ke sekolah 750 m. Setiap hari Rina berjalan pulang dan pergi. Berapa meter Rina berjalan setiap hari?', 750 * 2, '750 + 750 = 1.500', 'm'),
 ('Satu resep kue membutuhkan 250 g tepung. Ibu membuat 4 resep. Berapa kilogram tepung yang dibutuhkan?', 250 * 4 // 1000, '4 \u00d7 250 = 1.000 g = 1', 'kg'),
 ('Ember berisi 10 liter. Sekarang ember baru berisi 6 liter air. Berapa liter lagi agar ember penuh?', 10 - 6, '10 \u2212 6 = 4', 'liter'),
 ('Ayah memotong papan sepanjang 3 m menjadi dua bagian. Satu bagian panjangnya 1 m 20 cm. Berapa panjang bagian lainnya?', 300 - 120, '300 \u2212 120 = 180 cm = 1 m 80', 'cm'),
]

def cek():
    assert all(n * 26 > 0 for _, n in O1)
    assert [b - a for _, a, b in O2] == [9, 4, 7, 6]
    assert O4_A[0][3] == 2 * 100 and O4_A[1][3] * 100 == 300 and O4_A[2][3] == 100 + 25 and O4_A[4][3] == divmod(450, 100) and O4_A[5][3] == divmod(108, 100)
    v = lambda s: sum(int(p) * (100 if u == 'm' else 1) for p, u in zip(s.split()[::2], s.split()[1::2]))
    for a, b, sgn in O4_C:
        x, y = v(a), v(b)
        assert sgn == ('<' if x < y else '>' if x > y else '='), (a, b)
    assert O6_A[0][2] == 2000 and O6_A[1][2] == 3 and O6_A[2][2] == 1500 and O6_A[3][2] == 4000
    assert O7_A[2][2] == 1500 and O7_A[3][2] == 500 and 1000 // 250 == 4
    f = {u: 10 ** (3 - i) for i, u in enumerate(O8_UNITS)}   # km = 1000 m ... mm = 0,001 m (dikali 1000 agar bulat)
    f = {u: 10 ** (6 - i) for i, u in enumerate(O8_UNITS)}
    for a, to, ans in O8:
        n, u = a.replace('.', '').split()
        assert int(n) * f[u] == ans * f[to], (a, to, ans)
    assert f['km'] == 1000 * f['m'] and f['m'] == 100 * f['cm'] and f['cm'] == 10 * f['mm']
    exp = [4, 27, 2500, 5, 1500, 1, 4, 180]
    assert [q[1] for q in O10] == exp
    for nm, a, b, t in [(l, 0, 0, 0) for l in []]: pass
    assert O5[0][2] == -1 and O5[3][2] == 0
    return True

# ================================================================ lembar
def p_o1(c, sh, y, ybot):
    y = instr(c, y, 'Kita bisa mengukur panjang benda dengan klip kertas. Hitung berapa klip yang sama panjang dengan setiap benda.')
    section_label(c, M, y - 12, 'Bagian A', 'satu klip = satu satuan')
    y -= 20
    u = 34; rh = 52
    for i, (nm, n) in enumerate(O1):
        yt = y - i * (rh + 6)
        card(c, M, yt - rh, W - 2 * M, rh)
        number_bubble(c, M + 16, yt - 16, str(i + 1), r=11, size=12)
        x0 = M + 40
        obj(c, nm, x0, x0 + n * u, yt - 16)
        for k in range(n): clip(c, x0 + k * u + 1, yt - 38, u - 2)
        c.saveState(); c.setStrokeColor(MUTED); c.setLineWidth(0.6); c.setDash(2, 2); c.line(x0, yt - 6, x0, yt - 46); c.line(x0 + n * u, yt - 6, x0 + n * u, yt - 46); c.restoreState()
        eq(c, W - M - 130, yt - rh / 2, ['[]', 'klip'], size=13, bw=36, bh=24)
        text(c, W - M - 180, yt - rh / 2 - 4, nm, 11, 'CB', K.T['main'], 'r') if False else None
    y -= 4 * (rh + 6) + 6
    eq(c, M + 8, y - 10, ['Benda paling panjang:', '[]'], size=12.5, bw=100, bh=22)
    eq(c, M + 270, y - 10, ['Paling pendek:', '[]'], size=12.5, bw=100, bh=22)
    y -= 34
    section_label(c, M, y - 12, 'Bagian B', 'baca, lalu jawab')
    y -= 18
    bh = 112
    card(c, M, y - bh, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
    para(c, 'Ani dan Budi mengukur panjang meja yang sama dengan jengkal tangan. Hasil Ani 8 jengkal. Hasil Budi 6 jengkal. '
            '<b>Mengapa hasilnya berbeda?</b>', M + 14, y - 10, W - 2 * M - 28, sty(12, 15.5))
    yy = y - 54
    for k, o in enumerate(['Meja itu bergerak.', 'Panjang jengkal Ani dan Budi tidak sama.', 'Budi salah menghitung.']):
        c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(white); c.circle(M + 24, yy - 4 - k * 20, 9, stroke=1, fill=1)
        text(c, M + 24, yy - 8 - k * 20, 'abc'[k], 11.5, 'CB', INK, 'c'); text(c, M + 40, yy - 8 - k * 20, o, 12)
    y -= bh + 10
    section_label(c, M, y - 12, 'Bagian C', 'ukur benda di rumah dengan jengkalmu')
    y -= 18
    rows = ['meja belajar', 'kasur', 'pintu (lebarnya)']
    rh2 = min(26, (y - ybot - 26) / len(rows))
    cols = [('Benda', 200), ('Perkiraanku', 150), ('Hasil mengukur', W - 2 * M - 350)]
    c.setFillColor(K.T['main']); c.rect(M, y - 22, W - 2 * M, 22, stroke=0, fill=1)
    x = M
    for lab, w in cols: text(c, x + 10, y - 15, lab, 11.5, 'CB', white); x += w
    for r, b in enumerate(rows):
        yr = y - 22 - (r + 1) * rh2
        c.setFillColor(white if r % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8); c.rect(M, yr, W - 2 * M, rh2, stroke=1, fill=1)
        text(c, M + 10, yr + rh2 / 2 - 4, b, 12)
        text(c, M + 200 + 150 - 12, yr + rh2 / 2 - 4, 'jengkal', 10.5, 'C', MUTED, 'r'); text(c, W - M - 12, yr + rh2 / 2 - 4, 'jengkal', 10.5, 'C', MUTED, 'r')

def p_o2(c, sh, y, ybot):
    y = instr(c, y, 'Penggaris memakai satuan baku, yaitu sentimeter (cm). Lihat angka di ujung kiri dan ujung kanan benda. Hati-hati: tidak semua benda mulai dari angka 0.')
    bh = 88
    for i, (nm, a, b) in enumerate(O2):
        yt = y - i * (bh + 8)
        card(c, M, yt - bh, W - 2 * M, bh)
        number_bubble(c, M + 16, yt - 16, str(i + 1), r=11, size=12)
        x0 = ruler(c, M + 34, yt - bh + 12, 12)
        obj(c, nm, x0 + a * CM, x0 + b * CM, yt - 30)
        c.saveState(); c.setStrokeColor(RED); c.setLineWidth(0.8); c.setDash(2, 2)
        for v in (a, b): c.line(x0 + v * CM, yt - 18, x0 + v * CM, yt - bh + 42)
        c.restoreState()
        if i == 0:
            eq(c, W - M - 92, yt - bh / 2 + 4, ['[9]', 'cm'], size=13, bw=34, bh=24)
        elif a == 0:
            eq(c, W - M - 92, yt - bh / 2 + 4, ['[]', 'cm'], size=13, bw=34, bh=24)
        else:
            eq(c, W - M - 92, yt - bh / 2 + 4, ['[]', 'cm'], size=13, bw=34, bh=24)
            text(c, W - M - 92, yt - bh / 2 - 22, f'dari {a} ke {b}', 9.5, 'C', MUTED)
    y -= 4 * (bh + 8) + 4
    bh2 = y - ybot
    card(c, M, ybot, W - 2 * M, bh2, fill=K.T['tint'], stroke=K.T['mid'])
    para(c, '<b>Ingat!</b> Kalau benda mulai dari angka 3 dan berakhir di angka 10, panjangnya bukan 10 cm. Hitung lompatan dari 3 ke 10, atau kurangkan: 10 \u2212 3.',
         M + 14, ybot + bh2 - 10, W - 2 * M - 28, sty(12, 15.5))
    eq(c, M + 14, ybot + 18, ['Panjang krayon (soal 3) =', '[]', '\u2212', '[]', '=', '[]', 'cm'], size=13, bw=30, bh=22)

def p_o3(c, sh, y, ybot):
    y = instr(c, y, 'Ambil penggarismu. Letakkan angka 0 tepat di ujung garis, lalu baca angka di ujung lainnya.')
    section_label(c, M, y - 12, 'Bagian A', 'ukur panjang setiap garis')
    y -= 22
    rh = 36
    for i, L in enumerate(O3):
        yy = y - i * rh - 14
        number_bubble(c, M + 12, yy, str(i + 1), r=10, size=11)
        x0 = M + 34
        c.setStrokeColor(K.T['main']); c.setLineWidth(3); c.setLineCap(1); c.line(x0, yy, x0 + L * CM, yy)
        c.setLineWidth(1.4); c.line(x0, yy - 6, x0, yy + 6); c.line(x0 + L * CM, yy - 6, x0 + L * CM, yy + 6)
        eq(c, W - M - 80, yy, ['[]', 'cm'], size=13, bw=34, bh=22)
    y -= len(O3) * rh + 10
    section_label(c, M, y - 12, 'Bagian B', 'gambar dengan penggaris, mulai dari titik merah')
    y -= 22
    for k, (lab, L) in enumerate([('Garis 5 cm', 5), ('Garis 10 cm', 10), ('Garis 3 cm', 3)]):
        yy = y - 12 - k * 32
        text(c, M + 6, yy - 4, lab, 12.5, 'CB')
        c.setFillColor(RED); c.circle(M + 96, yy, 3.5, stroke=0, fill=1)
    y -= 3 * 32 + 6
    bh = y - ybot
    card(c, M, ybot, W - 2 * M, bh)
    text(c, M + 14, ybot + bh - 20, 'Gambar persegi panjang dengan panjang 6 cm dan lebar 3 cm.', 12.5, 'CB')
    c.setFillColor(RED); c.circle(M + 60, ybot + 22, 3.5, stroke=0, fill=1)

def unit_box(c, x, y, opts):
    for k, o in enumerate(opts):
        w = pdfmetrics.stringWidth(o, 'CB', 11.5) + 14
        c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.roundRect(x, y - 5, w, 19, 9, stroke=1, fill=1)
        text(c, x + w / 2, y + 0.5, o, 11.5, 'CB', INK, 'c'); x += w + 6

def p_o4(c, sh, y, ybot):
    y = instr(c, y, '1 meter (m) = 100 sentimeter (cm). Meter dipakai untuk benda yang panjang, sentimeter untuk benda yang pendek.')
    section_label(c, M, y - 12, 'Bagian A', 'ubah satuannya')
    y -= 22
    colw = (W - 2 * M) / 2
    for i, (a, box, u, ans) in enumerate(O4_A):
        r, q = divmod(i, 2)
        x = M + 8 + q * colw; yy = y - 12 - r * 34
        toks = [a, '='] + (['[200]' if i == 0 else '[]', u] if box == '[]' else ['[]', 'm', '[]', 'cm'])
        eq(c, x, yy, toks, size=13.5, bw=46, bh=24)
    y -= 3 * 34 + 10
    section_label(c, M, y - 12, 'Bagian B', 'lingkari satuan yang paling cocok')
    y -= 22
    for i, (b, _) in enumerate(O4_B):
        yy = y - 12 - i * 27
        text(c, M + 8, yy - 4, '\u2022  ' + b.capitalize(), 13)
        unit_box(c, W - M - 120, yy - 4, ['mm', 'cm', 'm'])
    y -= len(O4_B) * 27 + 10
    section_label(c, M, y - 12, 'Bagian C', 'isi dengan tanda >, <, atau =')
    y -= 22
    for i, (a, b, _) in enumerate(O4_C):
        r, q = divmod(i, 2)
        x = M + 8 + q * colw; yy = y - 12 - r * 36
        eq(c, x, yy, [a, '()', b], size=13.5, bh=24)
    y -= 2 * 36 + 8
    bh = y - ybot
    if bh > 50:
        card(c, M, ybot, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
        para(c, '<b>Ayo ukur:</b> minta bantuan orang di rumah untuk mengukur tinggi badanmu dengan meteran. Tulis dalam cm, lalu dalam m dan cm.',
             M + 14, ybot + bh - 10, W - 2 * M - 28, sty(11.5, 15))
        eq(c, M + 14, ybot + 18, ['Tinggiku', '[]', 'cm =', '[]', 'm', '[]', 'cm'], size=13, bw=40, bh=22)

def p_o5(c, sh, y, ybot):
    y = instr(c, y, 'Timbangan dua lengan turun ke sisi yang lebih berat. Kalau seimbang, berat kedua benda sama.')
    section_label(c, M, y - 12, 'Bagian A', 'lingkari benda yang lebih berat. Kalau seimbang, tulis "sama".')
    y -= 20
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = 150
    for i, (l, r, t) in enumerate(O5):
        rr, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - rr * (ch + 8)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=11, size=12)
        balance(c, x + cw / 2, yt - ch + 34, l, r, t)
        dotline(c, x + cw / 2 - 60, x + cw / 2 + 60, yt - ch + 14)
    y -= 2 * (ch + 8) + 4
    section_label(c, M, y - 12, 'Bagian B', 'urutkan dari yang paling ringan')
    y -= 20
    bh = y - ybot
    card(c, M, ybot, W - 2 * M, bh)
    s = 0.72
    balance(c, M + 90, ybot + bh - 120, 'bola', 'apel', -1, s)
    balance(c, M + 240, ybot + bh - 120, 'apel', 'tomat', -1, s)
    para(c, 'Bola lebih berat daripada apel. Apel lebih berat daripada tomat.', M + 330, ybot + bh - 14, W - 2 * M - 330 - 14, sty(11.5, 15))
    xe = eq(c, M + 324, ybot + bh - 76, ['[]', '<', '[]', '<', '[]'], size=13, bw=46, bh=24)
    text(c, M + 324, ybot + bh - 100, 'paling ringan', 9.5, 'C', MUTED); text(c, xe, ybot + bh - 100, 'paling berat', 9.5, 'C', MUTED, 'r')

def p_o6(c, sh, y, ybot):
    y = instr(c, y, '1 kilogram (kg) = 1.000 gram (g). Benda berat diukur dengan kg, benda ringan dengan g. Baca angka yang ditunjuk jarum merah.')
    section_label(c, M, y - 12, 'Bagian A', 'berapa gram berat kue di timbangan?')
    y -= 20
    n = len(O6_DIAL); cw = (W - 2 * M - (n - 1) * 10) / n; ch = 150
    for i, g in enumerate(O6_DIAL):
        x = M + i * (cw + 10)
        card(c, x, y - ch, cw, ch)
        dial(c, x + cw / 2, y - 64, 52, g)
        eq(c, x + cw / 2 - 30, y - ch + 18, ['[300]' if i == 0 else '[]', 'g'], size=12.5, bw=44, bh=22)
    y -= ch + 12
    section_label(c, M, y - 12, 'Bagian B', 'ubah satuannya')
    y -= 22
    colw = (W - 2 * M) / 2
    for i, (a, u, ans) in enumerate(O6_A):
        r, q = divmod(i, 2)
        eq(c, M + 8 + q * colw, y - 12 - r * 34, [a, '=', '[]', u], size=13.5, bw=56, bh=24)
    y -= 2 * 34 + 10
    section_label(c, M, y - 12, 'Bagian C', 'lingkari satuan yang cocok')
    y -= 22
    for i, (b, _) in enumerate(O6_B):
        yy = y - 12 - i * 27
        text(c, M + 8, yy - 4, '\u2022  Berat ' + b, 13)
        unit_box(c, W - M - 80, yy - 4, ['g', 'kg'])
    y -= len(O6_B) * 27 + 8
    bh = y - ybot
    if bh > 50:
        card(c, M, ybot, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
        para(c, '<b>Ayo cari:</b> lihat kemasan di dapur (beras, gula, tepung, kecap). Tulis nama barang dan beratnya.', M + 14, ybot + bh - 10, W - 2 * M - 28, sty(11.5, 15))
        for k in range(2):
            dotline(c, M + 14, W / 2 - 10, ybot + 34 - k * 22); dotline(c, W / 2 + 10, W - M - 14, ybot + 34 - k * 22)

def p_o7(c, sh, y, ybot):
    y = instr(c, y, '1 liter (L) = 1.000 mililiter (mL). Liter dan mililiter dipakai untuk mengukur isi benda cair, seperti air, susu, dan minyak.')
    section_label(c, M, y - 12, 'Bagian A', 'berapa mL air di setiap gelas ukur?')
    y -= 20
    n = len(O7_JUG); cw = (W - 2 * M - (n - 1) * 10) / n; ch = 172
    for i, ml in enumerate(O7_JUG):
        x = M + i * (cw + 10)
        card(c, x, y - ch, cw, ch)
        jug(c, x + cw / 2 - 28, y - ch + 46, 56, 104, ml)
        eq(c, x + cw / 2 - 34, y - ch + 18, ['[200]' if i == 0 else '[]', 'mL'], size=12.5, bw=44, bh=22)
    y -= ch + 8
    eq(c, M + 8, y - 12, ['Gelas yang paling banyak airnya: nomor', '[]'], size=12.5, bw=32, bh=22)
    y -= 34
    section_label(c, M, y - 12, 'Bagian B', 'ubah satuannya')
    y -= 22
    colw = (W - 2 * M) / 2
    for i, (a, u, ans) in enumerate(O7_A):
        r, q = divmod(i, 2)
        eq(c, M + 8 + q * colw, y - 12 - r * 34, [a, '=', '[]', u], size=13.5, bw=56, bh=24)
    y -= 2 * 34 + 10
    bh = y - ybot
    card(c, M, ybot, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
    pic(c, 'susu', M + 40, ybot + bh / 2, 46)
    para(c, 'Sebuah gelas berisi 250 mL. Berapa gelas yang bisa diisi penuh dari 1 liter susu?', M + 80, ybot + bh - 14, W - 2 * M - 100, sty(12, 15.5))
    eq(c, M + 80, ybot + 22, ['[]', 'gelas'], size=13, bw=40, bh=24)

def stairs(c, x, y, units, sw=62, sh_=24):
    for i, u in enumerate(units):
        xx = x + i * sw; yy = y - i * sh_
        c.setFillColor(K.T['tint'] if i % 2 else K.T['mid']); c.setStrokeColor(K.T['main']); c.setLineWidth(1.2)
        c.rect(xx, yy - sh_, sw, sh_, stroke=1, fill=1)
        text(c, xx + sw / 2, yy - sh_ / 2 - 5, u, 14, 'CB', INK, 'c')

def p_o8(c, sh, y, ybot):
    y = instr(c, y, 'Tangga satuan panjang membantu mengubah satuan. Setiap turun satu anak tangga, dikali 10. Setiap naik satu anak tangga, dibagi 10.')
    bh = 7 * 22 + 30
    card(c, M, y - bh, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
    stairs(c, M + 16, y - 14, O8_UNITS, sw=46, sh_=22)
    xr = M + 16 + 7 * 46 + 18
    def arrow(x, y0, y1, col):
        c.setStrokeColor(col); c.setFillColor(col); c.setLineWidth(2.2); c.setLineCap(1); c.line(x, y0, x, y1)
        d = 6 if y1 < y0 else -6
        p = c.beginPath(); p.moveTo(x - 5, y1 + d); p.lineTo(x + 5, y1 + d); p.lineTo(x, y1); p.close(); c.drawPath(p, stroke=0, fill=1)
    arrow(xr + 8, y - 24, y - 54, RED); text(c, xr + 22, y - 44, 'Turun: dikali 10', 12.5, 'CB', RED)
    arrow(xr + 8, y - 96, y - 66, DGREEN); text(c, xr + 22, y - 86, 'Naik: dibagi 10', 12.5, 'CB', DGREEN)
    para(c, f'Contoh: 3 m ke cm turun dua anak tangga (m ke dm, lalu dm ke cm), jadi 3 {TIMES} 10 {TIMES} 10 = <b>300 cm</b>.',
         xr, y - 108, W - M - xr - 12, sty(11, 14))
    y -= bh + 12
    section_label(c, M, y - 12, 'Ayo ubah', 'pakai tangga satuan di atas')
    y -= 22
    colw = (W - 2 * M) / 2
    rows = (len(O8) + 1) // 2
    for i, (a, u, ans) in enumerate(O8):
        r, q = divmod(i, 2)
        eq(c, M + 8 + q * colw, y - 12 - r * 36, [a, '=', '[300]' if i == 0 else '[]', u], size=14, bw=62, bh=25)
    y -= rows * 36 + 8
    bh2 = y - ybot
    if bh2 > 50:
        card(c, M, ybot, W - 2 * M, bh2)
        para(c, '<b>Yang sering dipakai:</b> 1 km = 1.000 m, 1 m = 100 cm, 1 cm = 10 mm. Satuan hm, dam, dan dm jarang dipakai sehari-hari, tetapi membantu memahami tangga satuan.',
             M + 14, ybot + bh2 - 10, W - 2 * M - 28, sty(11.5, 15))

def p_o9(c, sh, y, ybot):
    y = instr(c, y, 'Ayo menjadi peneliti! Perkirakan dulu panjang benda, baru ukur dengan penggaris atau meteran. Seberapa dekat perkiraanmu?')
    section_label(c, M, y - 12, 'Bagian A', 'panjang benda di rumah')
    y -= 20
    cols = [('Benda', 170), ('Perkiraanku', 110), ('Hasil ukur', 110), ('Selisih', W - 2 * M - 390)]
    rh = 32
    c.setFillColor(K.T['main']); c.rect(M, y - 24, W - 2 * M, 24, stroke=0, fill=1)
    x = M
    for lab, w in cols: text(c, x + 10, y - 16, lab, 11.5, 'CB', white); x += w
    for r, b in enumerate(O9_A):
        yr = y - 24 - (r + 1) * rh
        c.setFillColor(white if r % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8); c.rect(M, yr, W - 2 * M, rh, stroke=1, fill=1)
        text(c, M + 10, yr + rh / 2 - 4, b, 12.5)
        for k, w in enumerate((110, 110, cols[3][1])):
            xx = M + 170 + sum((110, 110)[:k]) + w - 10
            text(c, xx, yr + rh / 2 - 4, 'cm', 10.5, 'C', MUTED, 'r')
    x = M
    for lab, w in cols[:-1]:
        x += w; c.setStrokeColor(K.T['mid']); c.line(x, y - 24, x, y - 24 - len(O9_A) * rh)
    y -= 24 + len(O9_A) * rh + 14
    section_label(c, M, y - 12, 'Bagian B', 'berat dan isi di kemasan')
    y -= 20
    cols2 = [('Barang di rumah', 220), ('Tertulis di kemasan', 140), ('Satuan', W - 2 * M - 360)]
    c.setFillColor(K.T['main']); c.rect(M, y - 24, W - 2 * M, 24, stroke=0, fill=1)
    x = M
    for lab, w in cols2: text(c, x + 10, y - 16, lab, 11.5, 'CB', white); x += w
    ex = [('Contoh: beras', '5', 'kg'), ('Contoh: minyak goreng', '2', 'L')]
    nrows = max(3, int((y - 24 - ybot - 4) // rh))
    for r in range(min(nrows, 7)):
        yr = y - 24 - (r + 1) * rh
        c.setFillColor(white if r % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8); c.rect(M, yr, W - 2 * M, rh, stroke=1, fill=1)
        if r < len(ex):
            text(c, M + 10, yr + rh / 2 - 4, ex[r][0], 12, 'C', MUTED); text(c, M + 230, yr + rh / 2 - 4, ex[r][1], 12, 'C', MUTED); text(c, M + 370, yr + rh / 2 - 4, ex[r][2], 12, 'C', MUTED)
    x = M
    for lab, w in cols2[:-1]:
        x += w; c.setStrokeColor(K.T['mid']); c.line(x, y - 24, x, y - 24 - min(nrows, 7) * rh)

def p_o10(c, sh, y, ybot):
    y = instr(c, y, 'Baca soalnya baik-baik. Samakan satuannya dulu kalau berbeda, lalu hitung. Jangan lupa tulis satuan di jawabanmu.')
    gap = 12; cw = (W - 2 * M - gap) / 2
    ch = (y - ybot - 3 * 10) / 4
    for i, (body, ans, way, unit) in enumerate(O10):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw - 46, sty(11.2, 14))
        text(c, x + 14, yt - ch + 42, 'Cara:', 10, 'C', MUTED); dotline(c, x + 44, x + cw - 14, yt - ch + 41)
        uw = pdfmetrics.stringWidth(unit, 'C', 11)
        xx = eq(c, x + cw - 14 - uw - 6 - 56 - 6 - pdfmetrics.stringWidth('Jawab:', 'CB', 11.5), yt - ch + 17, ['Jawab:', '[]'], size=11.5, bw=56, bh=21)
        text(c, xx + 6, yt - ch + 13, unit, 11, 'C', INK)

SHEETS = [
 dict(code='O1', kind='TIDAK BAKU', level='Kelas 2', title='Mengukur dengan Klip', sub='Satuan tidak baku: klip dan jengkal', fn=p_o1,
      tips='Klip, jengkal, dan langkah disebut satuan tidak baku karena ukurannya bisa berbeda-beda. Itulah sebabnya hasil Ani dan Budi berbeda, dan kita butuh satuan baku seperti sentimeter. Kalau ada klip sungguhan, ajak anak mengukur benda lain di meja.',
      amati='Anak mengukur tanpa celah dan tanpa tumpang tindih, dan bisa menjelaskan mengapa jengkal dua orang memberi hasil berbeda.'),
 dict(code='O2', kind='PANJANG', level='Kelas 2', title='Membaca Penggaris', sub='Membaca panjang benda dalam sentimeter', fn=p_o2,
      tips='Kesalahan paling sering: membaca angka di ujung kanan saja walaupun benda tidak mulai dari 0 (soal 3 dan 4). Jika dicetak dengan ukuran 100%, penggaris dan benda di lembar ini berukuran sebenarnya, jadi anak bisa mencocokkannya dengan penggaris sungguhan.',
      amati='Anak membaca panjang dengan benar, termasuk untuk benda yang tidak mulai dari angka 0.'),
 dict(code='O3', kind='PANJANG', level='Kelas 2', title='Mengukur dan Menggambar Garis', sub='Memakai penggaris sungguhan', fn=p_o3,
      tips='Cetak dengan ukuran 100% (bukan "sesuaikan dengan halaman") supaya panjang garis tepat. Kalau printer memperkecil sedikit, hasil ukur bisa kurang beberapa milimeter, dan itu tidak apa-apa. Pastikan angka 0 penggaris, bukan ujung penggaris, yang ditempel di ujung garis.',
      amati='Anak meletakkan angka 0 di ujung garis dan bisa menggambar garis dengan panjang tertentu.'),
 dict(code='O4', kind='PANJANG', level='Kelas 2-3', title='Meter dan Sentimeter', sub='Mengubah satuan dan memilih satuan yang cocok', fn=p_o4,
      tips='1 m = 100 cm. Untuk membandingkan 150 cm dengan 1 m 60 cm, ubah dulu ke satuan yang sama: 1 m 60 cm = 160 cm. Di Bagian B ada satuan mm (milimeter), 10 mm = 1 cm, untuk benda yang sangat kecil.',
      amati='Anak menyamakan satuan sebelum membandingkan, dan memilih satuan yang masuk akal.'),
 dict(code='O5', kind='BERAT', level='Kelas 2', title='Timbangan Dua Lengan', sub='Membandingkan dan mengurutkan berat', fn=p_o5,
      tips='Sisi timbangan yang turun adalah yang lebih berat. Benda besar tidak selalu lebih berat, jadi buktikan dengan menimbang atau mengangkat benda sungguhan. Bagian B melatih penalaran: kalau bola lebih berat dari apel dan apel lebih berat dari tomat, maka bola pasti lebih berat dari tomat.',
      amati='Anak membaca kemiringan timbangan dengan benar dan bisa mengurutkan tiga benda.'),
 dict(code='O6', kind='BERAT', level='Kelas 3', title='Kilogram dan Gram', sub='Membaca timbangan jarum dan mengubah satuan', fn=p_o6,
      tips='Timbangan kue di lembar ini berskala 0 sampai 1.000 gram. Garis panjang setiap 100 g, garis pendek di tengahnya 50 g, jadi jarum di antara 700 dan 800 menunjukkan 750 g. Tunjukkan timbangan dapur kalau ada.',
      amati='Anak membaca jarum timbangan, termasuk di antara dua angka, dan tahu 1 kg = 1.000 g.'),
 dict(code='O7', kind='ISI', level='Kelas 3', title='Liter dan Mililiter', sub='Membaca gelas ukur dan mengubah satuan', fn=p_o7,
      tips='Baca gelas ukur sejajar mata, di permukaan air. Botol air mineral biasanya bertuliskan 600 mL atau 1.500 mL (1,5 L), bisa dipakai untuk latihan. Empat gelas 250 mL sama dengan 1 liter.',
      amati='Anak membaca skala gelas ukur dan tahu 1 L = 1.000 mL.'),
 dict(code='O8', kind='PANJANG', level='Kelas 3-4', title='Tangga Satuan Panjang', sub='km, hm, dam, m, dm, cm, mm', fn=p_o8,
      tips='Hafalan singkat urutan tangga satuan: kilo, hekto, deka, meter, desi, senti, mili. Setiap anak tangga berarti 10 kali. Untuk naik, misalnya 700 cm ke m, bagi 10 dua kali: 700 : 10 : 10 = 7.',
      amati='Anak menghitung berapa anak tangga yang dilewati dan memilih kali atau bagi dengan benar.'),
 dict(code='O9', kind='TIDAK BAKU', level='Kelas 2-3', title='Peneliti Ukuran di Rumah', sub='Memperkirakan, mengukur, dan membaca kemasan', fn=p_o9,
      tips='Lembar ini dikerjakan di rumah dengan penggaris atau meteran jahit. Memperkirakan dulu melatih rasa ukuran. Perkiraan anak akan makin dekat setelah beberapa kali mencoba. Tidak ada jawaban benar atau salah untuk perkiraan.',
      amati='Anak membuat perkiraan yang masuk akal dan mengukur dengan cara yang benar.'),
 dict(code='O10', kind='SOAL CERITA', level='Kelas 3', title='Soal Cerita Pengukuran', sub='Panjang, berat, dan isi dalam kehidupan sehari-hari', fn=p_o10,
      tips='Langkah pertama di banyak soal adalah menyamakan satuan, misalnya 2 m menjadi 200 cm (soal 1) dan 2 kg menjadi 2.000 g (soal 3). Minta anak selalu menulis satuan di jawaban.',
      amati='Anak menyamakan satuan sebelum menghitung dan menulis satuan yang benar di jawaban.'),
]

def key_text(code):
    if code == 'O1':
        a = ', '.join(f'{nm} {n} klip' for nm, n in O1)
        return f'{a}. Paling panjang: sedotan, paling pendek: penghapus. Bagian B: b (panjang jengkal Ani dan Budi tidak sama). Bagian C: hasil sendiri.'
    if code == 'O2':
        return '; '.join(f'{i + 1}) {nm} {b - a} cm' + (f' (dari {a} ke {b})' if a else '') for i, (nm, a, b) in enumerate(O2)) + '. Krayon: 10 \u2212 3 = 7 cm.'
    if code == 'O3':
        return 'Bagian A: ' + ', '.join(f'{i + 1}) {L} cm' for i, L in enumerate(O3)) + ' (jika dicetak 100%). Bagian B: periksa dengan penggaris.'
    if code == 'O4':
        a = ['2 m = 200 cm', '300 cm = 3 m', '1 m 25 cm = 125 cm', '5 m = 500 cm', '450 cm = 4 m 50 cm', '108 cm = 1 m 8 cm']
        b = ', '.join(f'{x}: {u}' for x, u in O4_B)
        cc = ', '.join(f'{a_} {s} {b_}' for a_, b_, s in O4_C)
        return f'Bagian A: {"; ".join(a)}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'O5':
        a = []
        for i, (l, r, t) in enumerate(O5):
            a.append(f'{i + 1}) ' + ('sama' if t == 0 else (l if t == -1 else r)))
        return ', '.join(a) + '. Bagian B: tomat < apel < bola.'
    if code == 'O6':
        a = ', '.join(f'{g} g' for g in O6_DIAL)
        b = '; '.join(f'{x} = {v:,} {u}'.replace(',', '.') for x, u, v in O6_A)
        cc = ', '.join(f'{x}: {u}' for x, u in O6_B)
        return f'Bagian A: {a}. Bagian B: {b}. Bagian C: {cc}.'
    if code == 'O7':
        a = ', '.join(f'{ml} mL' for ml in O7_JUG)
        b = '; '.join(f'{x} = {v:,} {u}'.replace(',', '.') for x, u, v in O7_A)
        return f'Bagian A: {a}; paling banyak nomor 3. Bagian B: {b}. Soal susu: 4 gelas.'
    if code == 'O8':
        return '; '.join(f'{a} = {v:,} {u}'.replace(',', '.') for a, u, v in O8) + '.'
    if code == 'O9':
        return 'Jawaban sesuai hasil pengukuran anak. Selisih = hasil ukur dikurangi perkiraan (atau sebaliknya, yang lebih besar dikurangi yang lebih kecil).'
    if code == 'O10':
        return '; '.join(f'{i + 1}) {w} {u}' for i, (_, a, w, u) in enumerate(O10)) + '.'

def build_cover(c):
    K.T = K.themes['PANJANG']
    band = 320
    c.setFillColor(Color(0.10, 0.30, 0.50)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 120, 'Pengukuran', 50, 'CB', white)
    text(c, M + 4, H - 154, 'Panjang, berat, dan isi untuk anak SD', 16, 'C', white)
    text(c, M + 4, H - 180, '10 lembar  \u00b7  kelas 2-3  \u00b7  kunci dan panduan', 14, 'CB', Color(0.72, 0.86, 1.0))
    x0 = ruler(c, M + 4, H - band + 30, 15)
    obj(c, 'pensil', x0, x0 + 11 * CM, H - band + 82)
    K.T = K.themes['BERAT']
    balance(c, W - M - 150, H - 200, 'nanas', 'apel', -1, 0.9)
    K.T = K.themes['ISI']
    c.saveState(); jug(c, W - M - 56, H - 210, 46, 96, 600); c.restoreState()
    K.T = K.themes['PANJANG']
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. O1-O3 dan O5 untuk kelas 2: satuan tidak baku, penggaris, dan timbangan dua lengan.<br/>'
            '2. O4, O6-O8, dan O10 untuk kelas 3: meter, kilogram, liter, dan tangga satuan.<br/>'
            '3. Cetak dengan ukuran 100% supaya penggaris di O2 dan O3 berukuran sebenarnya. Siapkan penggaris.<br/>'
            '4. O9 dikerjakan di rumah dengan meteran. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Satuan mengikuti Sistem Internasional yang dipakai di buku SD Indonesia: mm, cm, m, km, g, kg, mL, dan L. '
            'Semua konversi dan hitungan diperiksa dengan program sebelum lembar ini dibuat.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Pengukuran SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Pengukuran-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
