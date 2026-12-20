# -*- coding: utf-8 -*-
# Seri 3 deswara.id/worksheet: Aksara Jawa (10 lembar, kelas 3-5 SD).
# Aksara digambar dari font Noto Sans Javanese (SIL OFL) lewat jawa.py (HarfBuzz + fontTools),
# gambar ikon dibuat sendiri dengan bentuk dasar reportlab (icons.py).
# Pakai: python3 gen.py <folder keluaran>
import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import Color, white
from reportlab.lib.fonts import addMapping

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jawa
from icons import icon, star_pts, RED, BLUE, GREEN, ORANGE, YELLOW, PURPLE, PINK

FD = '/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('C', FD + 'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CB', FD + 'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CI', FD + 'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CBI', FD + 'Carlito-BoldItalic.ttf'))
addMapping('C', 0, 0, 'C'); addMapping('C', 1, 0, 'CB'); addMapping('C', 0, 1, 'CI'); addMapping('C', 1, 1, 'CBI')

W, H = A4
M = 38
URL = 'deswara.id/worksheet'
SERIES = 'AKSARA JAWA \u00b7 KELAS 3-5 SD'
INK = Color(0.13, 0.15, 0.19)
MUTED = Color(0.40, 0.42, 0.47)
LINE = Color(0.78, 0.80, 0.83)
GHOST = Color(0.80, 0.82, 0.86)     # aksara abu-abu untuk ditebalkan
GUIDE = Color(0.88, 0.89, 0.91)

THEMES = {
 'MENGENAL':   dict(main=Color(0.89, 0.42, 0.20), tint=Color(1.0, 0.95, 0.90), mid=Color(0.99, 0.79, 0.63)),
 'MENULIS':    dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'SANDHANGAN': dict(main=Color(0.50, 0.33, 0.80), tint=Color(0.95, 0.93, 1.0), mid=Color(0.80, 0.72, 0.96)),
 'MEMBACA':    dict(main=Color(0.22, 0.47, 0.84), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
}
T = THEMES['MENGENAL']
MARK = Color(0.86, 0.20, 0.32)   # warna sandhangan

NG = [('ha', '\ua9b2'), ('na', '\ua9a4'), ('ca', '\ua995'), ('ra', '\ua9ab'), ('ka', '\ua98f'),
      ('da', '\ua9a2'), ('ta', '\ua9a0'), ('sa', '\ua9b1'), ('wa', '\ua9ae'), ('la', '\ua9ad'),
      ('pa', '\ua9a5'), ('dha', '\ua99d'), ('ja', '\ua997'), ('ya', '\ua9aa'), ('nya', '\ua99a'),
      ('ma', '\ua9a9'), ('ga', '\ua992'), ('ba', '\ua9a7'), ('tha', '\ua99b'), ('nga', '\ua994')]
A = dict(NG)            # latin -> aksara
WULU, SUKU, TALING, PEPET, TARUNG = '\ua9b6', '\ua9b8', '\ua9ba', '\ua9bc', '\ua9b4'
V = {'a': '', 'i': WULU, 'u': SUKU, '\u00e9': TALING, '\u00ea': PEPET, 'o': TALING + TARUNG}


def syl(cons, vow):
    """aksara untuk satu suku kata, mis. syl('ka','i') -> ki. Urutan Unicode: konsonan lalu sandhangan."""
    return A[cons] + V[vow]


def lat_syl(cons, vow):
    """bacaan Latin satu suku kata, mis. ('dha','\u00ea') -> dh\u00ea"""
    return cons[:-1] + vow


def word(*parts):
    return ''.join(syl(c, v) for c, v in parts)


def sty(size, lead=None, font='C', color=INK, align=0):
    return ParagraphStyle('x', fontName=font, fontSize=size, leading=lead or size * 1.3, textColor=color, alignment=align)


def para(c, txt, x, y, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 2000); p.drawOn(c, x, y - h); return y - h


def para_h(txt, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 2000); return h


def text(c, x, y, s, size=12, font='C', color=INK, align='l'):
    c.setFillColor(color); c.setFont(font, size)
    {'l': c.drawString, 'c': c.drawCentredString, 'r': c.drawRightString}[align](x, y, s)


def J(c, x, y, s, size, color=INK, align='c', mark=None, w='R'):
    return jawa.draw(c, x, y, s, size, color, w=w, align=align, mark_color=mark)


SANDH = set(WULU + SUKU + TALING + PEPET + TARUNG)


def Jmid(c, cx, cy, s, size, color=INK, mark=None, w='R'):
    """aksara di tengah kotak. Lebar ikut seluruh glyph, tinggi ikut aksara dasarnya saja
    (tanpa sandhangan), supaya garis dasar suku kata dengan wulu/suku tetap sejajar."""
    x0, y0, x1, y1 = jawa.bbox(s, size, w)
    core = ''.join(ch for ch in s if ch not in SANDH) or s
    _, b0, _, b1 = jawa.bbox(core, size, w)
    tw = jawa.width(s, size, w)
    jawa.draw(c, cx - tw / 2 - (x0 + x1 - tw) / 2, cy - (b0 + b1) / 2, s, size, color, w=w, mark_color=mark)


# ================================================================ kerangka halaman
def header(c, sh):
    global T
    T = THEMES[sh['kind']]
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, SERIES, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    bx, by, bw, bh = W - M - 92, H - 94, 92, 54
    c.setFillColor(T['mid']); c.roundRect(bx, by, bw, bh, 9, stroke=0, fill=1)
    text(c, bx + bw / 2, by + bh - 14, sh['kind'], 8.5 if len(sh['kind']) > 9 else 9, 'CB', INK, 'c')
    text(c, bx + bw / 2, by + 10, sh['code'], 25, 'CB', INK, 'c')
    text(c, M, H - 68, sh['title'], 27, 'CB')
    text(c, M, H - 86, sh['sub'], 11.5, 'C', MUTED)
    y = H - 116
    c.setStrokeColor(MUTED); c.setLineWidth(0.6)
    for lab, fx, ln in [('Nama', M, 170), ('Kelas', M + 215, 40), ('Tanggal', M + 290, 70)]:
        text(c, fx, y, lab, 11.5); lw = pdfmetrics.stringWidth(lab, 'C', 11.5)
        c.setDash(1, 2); c.line(fx + lw + 5, y - 2, fx + lw + 5 + ln, y - 2); c.setDash()
    text(c, W - M - 92, y, 'Nilai', 11.5, 'CB')
    c.setStrokeColor(LINE); c.setLineWidth(1); c.roundRect(W - M - 60, y - 7, 60, 22, 5, stroke=1, fill=0)
    return y - 18


def instr(c, y, msg, tag='A', w=None, x=None):
    w = w or W - 2 * M
    x = M if x is None else x
    st = sty(12.5, 16, 'CB')
    h = para_h(msg, w - 58, st) + 12
    c.setFillColor(T['tint']); c.roundRect(x, y - h, w, h, 7, stroke=0, fill=1)
    c.setFillColor(T['main']); c.roundRect(x, y - h, 40, h, 7, stroke=0, fill=1)
    text(c, x + 20, y - h / 2 - 5, tag, 14, 'CB', white, 'c')
    para(c, msg, x + 50, y - 6, w - 58, st)
    return y - h - 10


def tips_box(c, sh):
    msg = '<b>Untuk guru dan orang tua:</b> ' + sh['tips']
    st = sty(10.4, 13.5)
    h = para_h(msg, W - 2 * M - 24, st) + 16
    y0 = M + 22
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.setStrokeColor(Color(0.98, 0.80, 0.35)); c.setLineWidth(1)
    c.roundRect(M, y0, W - 2 * M, h, 7, stroke=1, fill=1)
    para(c, msg, M + 12, y0 + h - 8, W - 2 * M - 24, st)
    return y0 + h


def footer(c, note):
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, M + 12, W - M, M + 12)
    text(c, M, M, URL + '  \u00b7  boleh dicetak dan dibagikan, tidak untuk dijual', 9, 'C', MUTED)
    text(c, W - M, M, note, 9, 'C', MUTED, 'r')


def card(c, x, y, w, h, fill=white, stroke=None, r=9):
    c.setFillColor(fill); c.setStrokeColor(stroke or LINE); c.setLineWidth(1)
    c.roundRect(x, y, w, h, r, stroke=1, fill=1)


def num(c, cx, cy, s, r=10, size=11.5):
    c.setFillColor(T['main']); c.circle(cx, cy, r, stroke=0, fill=1)
    text(c, cx, cy - size * 0.35, s, size, 'CB', white, 'c')


def write_line(c, x, y, w):
    c.setStrokeColor(MUTED); c.setLineWidth(0.7); c.setDash(1, 2); c.line(x, y, x + w, y); c.setDash()


def write_box(c, x, y, w, h):
    """kotak kosong untuk menulis aksara, dengan garis bantu tipis"""
    card(c, x, y, w, h, white, LINE, 6)
    c.setStrokeColor(GUIDE); c.setLineWidth(0.8); c.setDash(2, 2)
    c.line(x + 4, y + h * 0.30, x + w - 4, y + h * 0.30); c.setDash()


def dot(c, x, y, r=4, col=None):
    c.setFillColor(col or INK); c.circle(x, y, r, stroke=0, fill=1)


# ================================================================ bagian-bagian yang dipakai ulang
def cards_row(c, items, y, h=66, size=36, gap=8):
    """kartu aksara + bacaan, 5 per baris"""
    cw = (W - 2 * M - gap * 4) / 5
    for i, (lat, ak) in enumerate(items):
        r, q = divmod(i, 5)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        card(c, x, yy, cw, h, T['tint'], T['mid'])
        Jmid(c, x + cw / 2, yy + h * 0.60, ak, size)
        text(c, x + cw / 2, yy + 9, lat, 15, 'CB', T['main'], 'c')
    rows = (len(items) + 4) // 5
    return y - rows * h - (rows - 1) * gap - 10


def story_box(c, y, lines):
    """kotak cerita hanacaraka: [(aksara, latin, arti), ...]"""
    h = 26 * len(lines) + 14
    c.setFillColor(Color(0.99, 0.97, 0.90)); c.setStrokeColor(Color(0.92, 0.82, 0.55)); c.setLineWidth(1)
    c.roundRect(M, y - h, W - 2 * M, h, 7, stroke=1, fill=1)
    text(c, M + 12, y - 19, 'Tahukah kamu?', 11, 'CB', Color(0.62, 0.45, 0.10))
    for i, (ak, lat, arti) in enumerate(lines):
        yy = y - 21 - i * 26
        J(c, M + 110, yy - 2, ak, 21, INK, 'l')
        text(c, M + 255, yy, lat, 12, 'CB')
        text(c, M + 360, yy, '= ' + arti, 11.5, 'C', MUTED)
    return y - h - 10


def match_cols(c, y, left, right, rowh=34, lsize=32):
    """jodohkan: kiri aksara (kartu), kanan bacaan; titik untuk ditarik garis"""
    lx, rx = M + 60, W - M - 150
    for i, ak in enumerate(left):
        yy = y - (i + 0.5) * rowh
        card(c, lx - 34, yy - 15, 68, 30, T['tint'], T['mid'], 7)
        Jmid(c, lx, yy, ak, lsize * 0.82)
        dot(c, lx + 52, yy)
    for i, lat in enumerate(right):
        yy = y - (i + 0.5) * rowh
        dot(c, rx - 18, yy)
        card(c, rx, yy - 13, 90, 26, white, T['mid'], 7)
        text(c, rx + 45, yy - 5, lat, 15, 'CB', INK, 'c')
    return y - len(left) * rowh - 8


def read_grid(c, y, items, cols=5, size=34, h=80, gap=10, mark=None, sub=None, cy=0.60):
    """aksara/suku kata dengan garis isian bacaan di bawah"""
    cw = (W - 2 * M - gap * (cols - 1)) / cols
    for i, ak in enumerate(items):
        r, q = divmod(i, cols)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        card(c, x, yy, cw, h)
        num(c, x + 12, yy + h - 12, str(i + 1), 8, 9.5)
        Jmid(c, x + cw / 2 + 4, yy + h * cy, ak, size, INK, mark)
        write_line(c, x + 14, yy + 10, cw - 28)
    rows = (len(items) + cols - 1) // cols
    return y - rows * h - (rows - 1) * gap - 10


def trace_rows(c, y, items, rowh=53, size=38):
    """baris menebalkan: bacaan | contoh | 3 abu-abu | 2 kotak kosong"""
    lab = 44
    cells = 6
    cw = (W - 2 * M - lab) / cells
    for i, (lat, ak) in enumerate(items):
        yy = y - (i + 1) * rowh
        c.setFillColor(T['main']); c.roundRect(M, yy + 6, lab - 8, rowh - 12, 6, stroke=0, fill=1)
        text(c, M + (lab - 8) / 2, yy + rowh / 2 - 5, lat, 13, 'CB', white, 'c')
        for k in range(cells):
            x = M + lab + k * cw
            fill = T['tint'] if k == 0 else white
            card(c, x + 2, yy + 3, cw - 4, rowh - 6, fill, LINE, 6)
            bx0, by0, bx1, by1 = jawa.bbox(ak, size)
            base = yy + rowh / 2 - (by0 + by1) / 2
            c.setStrokeColor(GUIDE); c.setLineWidth(0.7); c.setDash(2, 2)
            c.line(x + 6, base, x + cw - 6, base); c.setDash()
            if k == 0:
                Jmid(c, x + cw / 2, yy + rowh / 2, ak, size, T['main'])
            elif k <= 3:
                Jmid(c, x + cw / 2, yy + rowh / 2, ak, size, GHOST)
    return y - len(items) * rowh - 8


def sandhangan_info(c, y, cols, note):
    """kotak penjelasan: [(aksara, bacaan, keterangan), ...]"""
    h = 130
    card(c, M, y - h, W - 2 * M, h, T['tint'], T['mid'])
    n = len(cols)
    cw = (W - 2 * M - 30) / n
    for i, (ak, lat, ket) in enumerate(cols):
        cx = M + 15 + (i + 0.5) * cw
        c.setFillColor(white); c.roundRect(cx - cw / 2 + 8, y - 100, cw - 16, 90, 8, stroke=0, fill=1)
        Jmid(c, cx, y - 42, ak, 38, INK, MARK)
        text(c, cx, y - 94, lat, 16, 'CB', T['main'], 'c')
        para(c, ket, cx - cw / 2 + 6, y - 103, cw - 12, sty(10.5, 12.5, 'C', INK, 1))
        if i < n - 1:
            c.setFillColor(T['main'])
            ax = cx + cw / 2
            c.circle(ax, y - 52, 9, stroke=0, fill=1)
            text(c, ax, y - 56.5, '\u203a', 14, 'CB', white, 'c')
    para(c, note, M + 12, y - h - 6, W - 2 * M - 24, sty(10.5, 13.5, 'CI', MUTED))
    return y - h - 6 - para_h(note, W - 2 * M - 24, sty(10.5, 13.5)) - 10


def add_mark_grid(c, y, items, h=76, gap=10, cols=4):
    """tambahkan sandhangan: tampilkan konsonan + target bacaan, anak menulis suku kata lengkap"""
    cw = (W - 2 * M - gap * (cols - 1)) / cols
    for i, (cons, vow) in enumerate(items):
        r, q = divmod(i, cols)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        card(c, x, yy, cw, h)
        num(c, x + 12, yy + h - 12, str(i + 1), 8, 9.5)
        text(c, x + 28, yy + h - 16, lat_syl(cons, vow), 15, 'CB', T['main'])
        Jmid(c, x + 26, yy + 26, A[cons], 26, GHOST)
        text(c, x + 50, yy + 21, '\u2192', 14, 'CB', MUTED, 'c')
        write_box(c, x + 62, yy + 6, cw - 70, h - 32)
    rows = (len(items) + cols - 1) // cols
    return y - rows * h - (rows - 1) * gap - 10


# ================================================================ isi lembar
def p_j1(c, sh, y, ybot):
    y = instr(c, y, 'Kenali aksara <i>ha</i> sampai <i>la</i>. Tunjuk setiap aksara sambil membacanya keras-keras.', 'A')
    y = cards_row(c, NG[:10], y)
    y = story_box(c, y, [(A['ha'] + A['na'] + A['ca'] + A['ra'] + A['ka'], 'ha na ca ra ka', 'ada utusan'),
                         (A['da'] + A['ta'] + A['sa'] + A['wa'] + A['la'], 'da ta sa wa la', 'mereka berselisih')])
    y = instr(c, y, 'Jodohkan aksara dengan bacaannya. Tarik garis dari titik ke titik.', 'B')
    y = match_cols(c, y, [A[k] for k in ('ka', 'wa', 'ca', 'la', 'da')], ['da', 'ka', 'la', 'ca', 'wa'])
    y = instr(c, y, 'Lingkari semua aksara <i>na</i>. Ada berapa? Tulis jawabanmu di kotak.', 'C')
    row = ['na', 'ka', 'na', 'ha', 'ta', 'na', 'ra', 'ka', 'na', 'da', 'ha', 'na']
    sp = (W - 2 * M - 70) / len(row)
    for i, k in enumerate(row):
        Jmid(c, M + (i + 0.5) * sp, y - 20, A[k], 25)
    card(c, W - M - 54, y - 38, 54, 36, white, T['main'], 7)
    return y - 50


def p_j2(c, sh, y, ybot):
    y = instr(c, y, 'Kenali aksara <i>pa</i> sampai <i>nga</i>. Tunjuk setiap aksara sambil membacanya keras-keras.', 'A')
    y = cards_row(c, NG[10:], y)
    y = story_box(c, y, [(A['pa'] + A['dha'] + A['ja'] + A['ya'] + A['nya'], 'pa dha ja ya nya', 'sama-sama sakti'),
                         (A['ma'] + A['ga'] + A['ba'] + A['tha'] + A['nga'], 'ma ga ba tha nga', 'keduanya gugur')])
    y = instr(c, y, 'Jodohkan aksara dengan bacaannya. Tarik garis dari titik ke titik.', 'B')
    y = match_cols(c, y, [A[k] for k in ('ja', 'ma', 'ba', 'nga', 'ya')], ['ya', 'nga', 'ja', 'ba', 'ma'])
    y = instr(c, y, 'Aksara ini mirip-mirip. Perhatikan baik-baik, lalu tulis bacaannya.', 'C')
    return read_grid(c, y, [A[k] for k in ('ha', 'pa', 'dha', 'ya', 'ba', 'nya')], cols=6, size=26, h=60, gap=8)


def p_j3(c, sh, y, ybot):
    y = instr(c, y, 'Lihat contoh berwarna, tebalkan aksara abu-abu, lalu tulis sendiri di dua kotak terakhir.', 'Ayo!' if False else 'A')
    return trace_rows(c, y, NG[:10])


def p_j4(c, sh, y, ybot):
    y = instr(c, y, 'Lihat contoh berwarna, tebalkan aksara abu-abu, lalu tulis sendiri di dua kotak terakhir.', 'A')
    return trace_rows(c, y, NG[10:])


ORDER_BLANKS = [['ha', 'na', None, 'ra', None], ['da', None, 'sa', 'wa', None],
                [None, 'dha', 'ja', None, 'nya'], ['ma', 'ga', None, 'tha', None]]


def p_j5(c, sh, y, ybot):
    y = instr(c, y, 'Lengkapi urutan aksara Jawa. Tulis aksara yang hilang di kotak kosong.', 'A')
    rowh, cw, gap = 70, 82, 10
    x0 = M + (W - 2 * M - (5 * cw + 4 * gap)) / 2
    for r, row in enumerate(ORDER_BLANKS):
        yy = y - (r + 1) * rowh
        for q, k in enumerate(row):
            lat = NG[r * 5 + q][0]
            x = x0 + q * (cw + gap)
            if k:
                card(c, x, yy + 18, cw, rowh - 24, T['tint'], T['mid'], 7)
                Jmid(c, x + cw / 2, yy + 18 + (rowh - 24) / 2, A[k], 30)
            else:
                write_box(c, x, yy + 18, cw, rowh - 24)
            text(c, x + cw / 2, yy + 5, lat, 12, 'CB', T['main'], 'c')
            if q < 4:
                text(c, x + cw + gap / 2, yy + 18 + (rowh - 24) / 2 - 4, '\u203a', 13, 'CB', MUTED, 'c')
    y -= 4 * rowh + 12
    y = instr(c, y, 'Tulis bacaan Latin setiap aksara di garis bawahnya.', 'B')
    return read_grid(c, y, [A[k] for k in ('sa', 'ma', 'ga', 'ra', 'tha', 'na', 'ja', 'da', 'wa', 'nga')], size=32, h=72)


def p_j6(c, sh, y, ybot):
    y = sandhangan_info(c, y, [(A['ka'], 'ka', 'aksara tanpa sandhangan dibaca <b>a</b>'),
                               (syl('ka', 'i'), 'ki', '<b>wulu</b> di atas, bunyinya <b>i</b>'),
                               (syl('ka', 'u'), 'ku', '<b>suku</b> di bawah, bunyinya <b>u</b>')],
                        'Sandhangan berwarna merah. Sandhangan mengubah bunyi a menjadi bunyi lain.')
    y = instr(c, y, 'Baca suku kata berikut, lalu tulis bacaannya.', 'A')
    y = read_grid(c, y, [syl(*p) for p in [('sa', 'i'), ('ba', 'u'), ('na', 'i'), ('la', 'u'), ('ma', 'i'),
                                            ('ga', 'u'), ('pa', 'i'), ('da', 'u'), ('ca', 'i'), ('ra', 'u')]],
                  size=30, h=78, mark=MARK, cy=0.70)
    y = instr(c, y, 'Tambahkan wulu atau suku. Tulis aksara lengkapnya di kotak sesuai bacaan.', 'B')
    return add_mark_grid(c, y, [('ka', 'i'), ('ta', 'u'), ('na', 'u'), ('ra', 'i'),
                                ('wa', 'u'), ('ja', 'i'), ('ya', 'u'), ('ba', 'i')])


def p_j7(c, sh, y, ybot):
    y = sandhangan_info(c, y, [(A['ka'], 'ka', 'aksara tanpa sandhangan dibaca <b>a</b>'),
                               (syl('ka', '\u00e9'), 'k\u00e9', '<b>taling</b> di depan, bunyi <b>\u00e9</b> seperti <i>sat\u00e9</i>'),
                               (syl('ka', '\u00ea'), 'k\u00ea', '<b>pepet</b> di atas, bunyi <b>\u00ea</b> seperti <i>s\u00eaga</i>')],
                        'Taling ditulis sebelum aksaranya, tetapi dibaca sesudahnya. Pepet bentuknya seperti mangkuk kecil di atas aksara.')
    y = instr(c, y, 'Baca suku kata berikut, lalu tulis bacaannya.', 'A')
    y = read_grid(c, y, [syl(*p) for p in [('ma', '\u00e9'), ('sa', '\u00ea'), ('la', '\u00e9'), ('na', '\u00ea'), ('ba', '\u00e9'),
                                            ('ga', '\u00ea'), ('da', '\u00e9'), ('ka', '\u00ea'), ('pa', '\u00e9'), ('ta', '\u00ea')]],
                  size=30, h=78, mark=MARK, cy=0.70)
    y = instr(c, y, 'Tambahkan taling atau pepet. Tulis aksara lengkapnya di kotak sesuai bacaan.', 'B')
    return add_mark_grid(c, y, [('ra', '\u00e9'), ('ca', '\u00ea'), ('ja', '\u00e9'), ('wa', '\u00ea'),
                                ('ya', '\u00e9'), ('dha', '\u00ea'), ('sa', '\u00e9'), ('ma', '\u00ea')])


TABLE_ROWS = ['ba', 'sa', 'ma', 'la']
TABLE_COLS = ['a', 'i', 'u', '\u00e9', '\u00ea', 'o']
TABLE_BLANK = {(0, 3), (0, 5), (1, 1), (1, 4), (2, 2), (2, 5), (3, 0), (3, 3)}
CHOICES = [(('sa', 'o'), ['su', 'so', 's\u00e9'], 1), (('pa', 'o'), ['po', 'pi', 'pa'], 0),
           (('na', 'o'), ['n\u00ea', 'nu', 'no'], 2), (('ta', 'u'), ['to', 'tu', 'ti'], 1),
           (('ga', '\u00e9'), ['go', 'g\u00e9', 'g\u00ea'], 1), (('ra', 'o'), ['ro', 'ra', 'r\u00e9'], 0)]


def p_j8(c, sh, y, ybot):
    y = sandhangan_info(c, y, [(A['ka'], 'ka', 'aksara tanpa sandhangan dibaca <b>a</b>'),
                               (syl('ka', 'o'), 'ko', '<b>taling tarung</b> mengapit aksara, bunyinya <b>o</b>')],
                        'Taling di depan dan tarung di belakang selalu dipakai berpasangan.')
    y = instr(c, y, 'Lengkapi tabel. Tulis aksara yang cocok di kotak kosong.', 'A')
    lab = 50
    cw = (W - 2 * M - lab) / 6
    hh, rh = 24, 48
    for q, v in enumerate(TABLE_COLS):
        x = M + lab + q * cw
        c.setFillColor(T['main']); c.roundRect(x + 2, y - hh, cw - 4, hh - 2, 5, stroke=0, fill=1)
        text(c, x + cw / 2, y - hh + 7, v, 13, 'CB', white, 'c')
    for r, cons in enumerate(TABLE_ROWS):
        yy = y - hh - (r + 1) * rh
        c.setFillColor(T['mid']); c.roundRect(M, yy + 3, lab - 6, rh - 6, 6, stroke=0, fill=1)
        text(c, M + (lab - 6) / 2, yy + rh / 2 - 5, cons, 13, 'CB', INK, 'c')
        for q, v in enumerate(TABLE_COLS):
            x = M + lab + q * cw
            if (r, q) in TABLE_BLANK:
                write_box(c, x + 2, yy + 3, cw - 4, rh - 6)
            else:
                card(c, x + 2, yy + 3, cw - 4, rh - 6, T['tint'], LINE, 6)
                Jmid(c, x + cw / 2, yy + 28, syl(cons, v), 22, INK, MARK)
    y -= hh + 4 * rh + 12
    y = instr(c, y, 'Lingkari bacaan yang benar.', 'B')
    cols, gap, h = 3, 10, 54
    cw = (W - 2 * M - gap * (cols - 1)) / cols
    for i, ((cons, v), opts, _) in enumerate(CHOICES):
        r, q = divmod(i, cols)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        card(c, x, yy, cw, h)
        num(c, x + 12, yy + h - 12, str(i + 1), 8, 9.5)
        Jmid(c, x + 56, yy + h / 2 + 8, syl(cons, v), 24, INK, MARK)
        for k, o in enumerate(opts):
            ox = x + 103 + k * 26
            c.setStrokeColor(LINE); c.setLineWidth(0.8); c.setFillColor(white)
            c.roundRect(ox - 11, yy + h / 2 - 12, 22, 22, 5, stroke=1, fill=1)
            text(c, ox, yy + h / 2 - 5, o, 12, 'CB', INK, 'c')
    return y - 2 * h - gap - 10


MATCH_WORDS = [('buku', word(('ba', 'u'), ('ka', 'u'))), ('roti', word(('ra', 'o'), ('ta', 'i'))),
               ('mata', word(('ma', 'a'), ('ta', 'a'))), ('ula', A['ha'] + SUKU + A['la']),
               ('m\u00e9ga', word(('ma', '\u00e9'), ('ga', 'a')))]
MATCH_PICS = ['awan', 'buku', 'ular', 'mata', 'roti']   # urutan gambar di kanan
PIC_OF = {'buku': 'buku', 'roti': 'roti', 'mata': 'mata', 'ula': 'ular', 'm\u00e9ga': 'awan'}
READ_WORDS = [('kuda', word(('ka', 'u'), ('da', 'a'))), ('gula', word(('ga', 'u'), ('la', 'a'))),
              ('s\u00eaga', word(('sa', '\u00ea'), ('ga', 'a'))), ('kopi', word(('ka', 'o'), ('pa', 'i'))),
              ('m\u00e9ja', word(('ma', '\u00e9'), ('ja', 'a'))), ('l\u00e9l\u00e9', word(('la', '\u00e9'), ('la', '\u00e9'))),
              ('sapi', word(('sa', 'a'), ('pa', 'i'))), ('k\u00eabo', word(('ka', '\u00ea'), ('ba', 'o')))]


def p_j9(c, sh, y, ybot):
    y = instr(c, y, 'Baca kata dalam aksara Jawa, lalu jodohkan dengan gambarnya.', 'A')
    rowh = 60
    lx, rx = M + 20, W - M - 120
    for i, (lat, ak) in enumerate(MATCH_WORDS):
        yy = y - (i + 0.5) * rowh
        card(c, lx, yy - 25, 120, 50, T['tint'], T['mid'], 7)
        Jmid(c, lx + 60, yy + 7, ak, 25)
        dot(c, lx + 140, yy)
    for i, nm in enumerate(MATCH_PICS):
        yy = y - (i + 0.5) * rowh
        dot(c, rx - 20, yy)
        card(c, rx, yy - 22, 70, 44, white, LINE, 7)
        icon(c, nm, rx + 35, yy, 34)
    y -= 5 * rowh + 10
    y = instr(c, y, 'Baca kata berikut, lalu tulis bacaannya dengan huruf Latin.', 'B')
    return read_grid(c, y, [ak for _, ak in READ_WORDS], cols=4, size=27, h=80, cy=0.70)


WRITE_WORDS = [('sapu', 'sapu', word(('sa', 'a'), ('pa', 'u'))), ('topi', 'topi', word(('ta', 'o'), ('pa', 'i'))),
               ('bola', 'bola', word(('ba', 'o'), ('la', 'a'))), ('kupu', None, word(('ka', 'u'), ('pa', 'u'))),
               ('sat\u00e9', None, word(('sa', 'a'), ('ta', '\u00e9'))), ('m\u00e9ja', None, word(('ma', '\u00e9'), ('ja', 'a')))]
SENT = [('Siti maca buku.', [word(('sa', 'i'), ('ta', 'i')), word(('ma', 'a'), ('ca', 'a')), word(('ba', 'u'), ('ka', 'u'))]),
        ('Ibu tuku gula.', [A['ha'] + WULU + syl('ba', 'u'), word(('ta', 'u'), ('ka', 'u')), word(('ga', 'u'), ('la', 'a'))]),
        ('Adi nyapu.', [A['ha'] + syl('da', 'i'), word(('nya', 'a'), ('pa', 'u'))])]


def p_j10(c, sh, y, ybot):
    y = instr(c, y, 'Tulis kata berikut dengan aksara Jawa di kotak kosong.', 'A')
    cols, gap, h = 3, 10, 92
    cw = (W - 2 * M - gap * (cols - 1)) / cols
    for i, (lat, pic, _) in enumerate(WRITE_WORDS):
        r, q = divmod(i, cols)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        card(c, x, yy, cw, h)
        num(c, x + 12, yy + h - 12, str(i + 1), 8, 9.5)
        if pic:
            icon(c, pic, x + 40, yy + h / 2 - 6, 40)
            text(c, x + 40, yy + 8, lat, 13, 'CB', T['main'], 'c')
        else:
            text(c, x + 40, yy + h / 2 - 8, lat, 18, 'CB', T['main'], 'c')
        write_box(c, x + 76, yy + 10, cw - 86, h - 20)
    y -= 2 * h + gap + 10
    y = instr(c, y, 'Baca kalimat berikut, lalu tulis dengan huruf Latin di garis bawahnya.', 'B')
    h = 66
    for i, (_, words) in enumerate(SENT):
        yy = y - (i + 1) * h
        card(c, M, yy + 4, W - 2 * M, h - 8)
        num(c, M + 14, yy + h - 18, str(i + 1), 8, 9.5)
        J(c, M + 34, yy + 30, '  '.join(words), 27, INK, 'l')
        write_line(c, M + 290, yy + 18, W - 2 * M - 310)
    return y - 3 * h


# ================================================================ data lembar
SHEETS = [
 dict(code='J1', kind='MENGENAL', title='Aksara Ha sampai La', sub='Mengenal 10 aksara nglegena pertama: ha na ca ra ka da ta sa wa la', fn=p_j1,
      tips='Aksara nglegena adalah aksara dasar tanpa sandhangan, semuanya dibaca dengan bunyi a. Biasakan membaca urut seperti lagu, "ha na ca ra ka", lalu acak urutannya supaya anak benar-benar mengenali bentuknya.',
      kunci='B: dari atas ke bawah, aksaranya ka, wa, ca, la, da. Tarik garis ke bacaan yang sama. C: ada 5 aksara na.'),
 dict(code='J2', kind='MENGENAL', title='Aksara Pa sampai Nga', sub='Mengenal 10 aksara nglegena berikutnya: pa dha ja ya nya ma ga ba tha nga', fn=p_j2,
      tips='Beberapa aksara bentuknya mirip, misalnya ha dan pa, atau ba dan nya. Minta anak menunjukkan bagian yang membedakan, seperti jumlah lengkungan atau ekor di ujungnya.',
      kunci='B: dari atas ke bawah, aksaranya ja, ma, ba, nga, ya. Tarik garis ke bacaan yang sama. C: ha, pa, dha, ya, ba, nya.'),
 dict(code='J3', kind='MENULIS', title='Menebalkan Ha sampai La', sub='Menulis 10 aksara nglegena pertama dengan rapi', fn=p_j3,
      tips='Ajak anak menulis aksara dengan ukuran yang sama dan sejajar di garis bantu. Mulai dari bagian kiri aksara dan bergerak ke kanan. Kotak berwarna adalah contoh, tiga kotak abu-abu untuk ditebalkan, dua kotak terakhir untuk ditulis sendiri.',
      kunci='Tidak ada jawaban benar atau salah. Bandingkan tulisan anak dengan contohnya.'),
 dict(code='J4', kind='MENULIS', title='Menebalkan Pa sampai Nga', sub='Menulis 10 aksara nglegena berikutnya dengan rapi', fn=p_j4,
      tips='Perhatikan aksara yang punya ekor atau lekukan khusus, seperti ja, nya, dan tha. Kalau anak kesulitan, minta ia menebalkan dengan jari dulu sebelum memakai pensil.',
      kunci='Tidak ada jawaban benar atau salah. Bandingkan tulisan anak dengan contohnya.'),
 dict(code='J5', kind='MENGENAL', title='Urutan Hanacaraka', sub='Mengulang 20 aksara nglegena: melengkapi urutan dan membaca aksara acak', fn=p_j5,
      tips='Lembar ini untuk mengulang J1 sampai J4. Kalau anak lupa, boleh melihat kembali kartu aksara di lembar J1 dan J2 atau tabel aksara di bagian akhir paket.',
      kunci='A: ca, ka, ta, la, pa, ya, ba, nga (aksaranya ada di bawah). B: sa, ma, ga, ra, tha, na, ja, da, wa, nga.'),
 dict(code='J6', kind='SANDHANGAN', title='Sandhangan Wulu dan Suku', sub='Mengubah bunyi a menjadi i dan u dengan sandhangan swara', fn=p_j6,
      tips='Sandhangan wulu dan suku diberi warna merah supaya mudah dilihat. Di buku pelajaran, semua bagian aksara berwarna sama. Ajak anak membaca aksara dasarnya dulu, lalu ganti bunyinya: ka, ki, ku.',
      kunci='A: si, bu, ni, lu, mi, gu, pi, du, ci, ru. B: ki, tu, nu, ri, wu, ji, yu, bi, aksaranya ada di bawah.'),
 dict(code='J7', kind='SANDHANGAN', title='Sandhangan Taling dan Pepet', sub='Bunyi \u00e9 dengan taling dan bunyi \u00ea dengan pepet', fn=p_j7,
      tips='Dalam tulisan Latin bahasa Jawa, taling dan pepet sama-sama ditulis e. Tanda \u00e9 dan \u00ea di lembar ini hanya membantu membedakan bunyinya. Anak boleh menulis jawabannya dengan e biasa.',
      kunci='A: m\u00e9, s\u00ea, l\u00e9, n\u00ea, b\u00e9, g\u00ea, d\u00e9, k\u00ea, p\u00e9, t\u00ea. B: r\u00e9, c\u00ea, j\u00e9, w\u00ea, y\u00e9, dh\u00ea, s\u00e9, m\u00ea, aksaranya ada di bawah.'),
 dict(code='J8', kind='SANDHANGAN', title='Taling Tarung dan Ulangan', sub='Bunyi o dengan taling tarung, lalu mengulang semua sandhangan swara', fn=p_j8,
      tips='Ingatkan anak bahwa taling tarung terdiri dari dua bagian. Kesalahan yang sering muncul adalah lupa menulis tarung, sehingga ko terbaca k\u00e9.',
      kunci='A: aksaranya ada di bawah. B: so, po, no, tu, g\u00e9, ro.'),
 dict(code='J9', kind='MEMBACA', title='Ayo Maca Tembung', sub='Membaca kata bahasa Jawa yang ditulis dengan aksara Jawa', fn=p_j9,
      tips='Tembung berarti kata. Bacalah per suku kata dulu, lalu gabungkan: bu... ku... buku. Kata seperti ula diawali bunyi vokal, jadi ditulis dengan aksara ha yang diberi sandhangan.',
      kunci='A: buku ke buku, roti ke roti, mata ke mata, ula ke ular, m\u00e9ga ke awan. B: kuda, gula, sega, kopi, meja, lele, sapi, kebo.'),
 dict(code='J10', kind='MEMBACA', title='Nulis lan Maca Ukara', sub='Menulis kata dengan aksara Jawa dan membaca kalimat pendek', fn=p_j10,
      tips='Ukara berarti kalimat. Di lembar ini kata dipisah dengan spasi supaya mudah dibaca, padahal tulisan aksara Jawa biasanya bersambung tanpa spasi. Kata yang diawali vokal, seperti Ibu dan Adi, ditulis dengan aksara ha.',
      kunci='A: aksaranya ada di bawah. B: Siti maca buku. Ibu tuku gula. Adi nyapu.'),
]


def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    yend = sh['fn'](c, sh, y, ybot)
    if yend < ybot:
        print('PERINGATAN: isi melewati batas di', sh['code'], round(yend), '<', round(ybot))
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])


# ================================================================ sampul, tabel aksara, kunci
def build_cover(c):
    global T; T = THEMES['MENGENAL']
    band = 330
    c.setFillColor(Color(0.99, 0.96, 0.90)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(THEMES)
    for k, key in enumerate(keys):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / 4, H - band - 9, W / 4, 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', THEMES['MENGENAL']['main'])
    text(c, M + 4, H - 120, 'Aksara Jawa', 50, 'CB')
    text(c, M + 4, H - 152, 'Sinau aksara nglegena dan sandhangan, selangkah demi selangkah', 16, 'C', INK)
    text(c, M + 4, H - 180, '10 lembar  \u00b7  kelas 3-5 SD  \u00b7  tabel aksara dan kunci jawaban', 14, 'CB', MUTED)
    cols = [THEMES[k]['main'] for k in keys] + [Color(0.85, 0.60, 0.10)]
    for i, (lat, ak) in enumerate(NG[:5]):
        cx = M + 52 + i * 103
        c.setFillColor(white); c.setStrokeColor(cols[i]); c.setLineWidth(2)
        c.roundRect(cx - 44, H - 300, 88, 92, 12, stroke=1, fill=1)
        Jmid(c, cx, H - 244, ak, 46, cols[i])
        text(c, cx, H - 292, lat, 14, 'CB', INK, 'c')
    y = H - band - 44
    text(c, M, y, 'Isi paket', 17, 'CB')
    y -= 10
    for i, s in enumerate(SHEETS):
        col, r = divmod(i, 5)
        x = M + col * ((W - 2 * M) / 2)
        yy = y - 18 - r * 50
        th = THEMES[s['kind']]
        c.setFillColor(th['main']); c.roundRect(x, yy - 18, 40, 30, 7, stroke=0, fill=1)
        text(c, x + 20, yy - 8, s['code'], 13, 'CB', white, 'c')
        text(c, x + 50, yy, s['title'], 13, 'CB')
        text(c, x + 50, yy - 14, s['kind'].capitalize(), 10.5, 'C', MUTED)
    y -= 18 + 5 * 50 + 6
    msg = ('<b>Cara memakai:</b> kerjakan urut dari J1. Lembar J1-J5 mengenalkan 20 aksara nglegena, J6-J8 sandhangan swara '
           '(wulu, suku, taling, pepet, taling tarung), dan J9-J10 membaca serta menulis kata. Tabel aksara di halaman berikutnya '
           'bisa ditempel di dinding kelas. Aksara digambar dengan font Noto Sans Javanese.')
    st = sty(11.5, 15)
    h = para_h(msg, W - 2 * M - 24, st) + 16
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.setStrokeColor(Color(0.98, 0.80, 0.35)); c.setLineWidth(1)
    c.roundRect(M, y - h, W - 2 * M, h, 7, stroke=1, fill=1)
    para(c, msg, M + 12, y - 8, W - 2 * M - 24, st)
    footer(c, 'Seri 3 \u00b7 Aksara Jawa')


def build_tabel(c):
    global T; T = THEMES['MENGENAL']
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, SERIES, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 70, 'Tabel Aksara Jawa', 28, 'CB')
    text(c, M, H - 88, 'Aksara nglegena dan sandhangan swara \u00b7 boleh ditempel di kelas atau di rumah', 11.5, 'C', MUTED)
    y = H - 104
    gap, h = 8, 74
    cw = (W - 2 * M - 4 * gap) / 5
    for i, (lat, ak) in enumerate(NG):
        r, q = divmod(i, 5)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        th = THEMES[list(THEMES)[r]]
        card(c, x, yy, cw, h, th['tint'], th['mid'])
        Jmid(c, x + cw / 2, yy + h * 0.60, ak, 40)
        text(c, x + cw / 2, yy + 9, lat, 15, 'CB', th['main'], 'c')
    y -= 4 * h + 3 * gap + 26
    T = THEMES['SANDHANGAN']
    text(c, M, y, 'Sandhangan swara (pengubah bunyi vokal)', 15, 'CB')
    y -= 12
    rows = [('wulu', 'i', 'di atas', 'i'), ('suku', 'u', 'di bawah', 'u'), ('taling', '\u00e9', 'di depan', '\u00e9'),
            ('pepet', '\u00ea', 'di atas', '\u00ea'), ('taling tarung', 'o', 'mengapit', 'o')]
    cw = (W - 2 * M - 4 * gap) / 5
    h = 124
    for i, (nm, bunyi, letak, v) in enumerate(rows):
        x = M + i * (cw + gap)
        card(c, x, y - h, cw, h, T['tint'], T['mid'])
        text(c, x + cw / 2, y - 18, nm, 13, 'CB', T['main'], 'c')
        Jmid(c, x + cw / 2, y - 54, syl('ka', v), 34, INK, MARK)
        text(c, x + cw / 2, y - 100, 'k' + bunyi, 15, 'CB', INK, 'c')
        text(c, x + cw / 2, y - 115, 'bunyi ' + bunyi + ', ' + letak, 10, 'C', MUTED, 'c')
    y -= h + 14
    para(c, 'Aksara tanpa sandhangan dibaca <b>a</b>, misalnya \u2009ka. Kata yang diawali huruf vokal ditulis dengan aksara '
            '<b>ha</b>: ibu, ula, Adi. Sandhangan diberi warna merah di tabel ini supaya mudah dikenali.',
         M, y, W - 2 * M, sty(11, 14.5, 'C', MUTED))
    footer(c, 'Tabel Aksara Jawa')


def kunci_items(code):
    """(bacaan, aksara) yang digambar di kunci untuk lembar yang jawabannya berupa aksara"""
    if code == 'J5':
        return [(k, A[k]) for k in ('ca', 'ka', 'ta', 'la', 'pa', 'ya', 'ba', 'nga')]
    if code == 'J6':
        ps = [('ka', 'i'), ('ta', 'u'), ('na', 'u'), ('ra', 'i'), ('wa', 'u'), ('ja', 'i'), ('ya', 'u'), ('ba', 'i')]
        return [(lat_syl(*p), syl(*p)) for p in ps]
    if code == 'J7':
        ps = [('ra', '\u00e9'), ('ca', '\u00ea'), ('ja', '\u00e9'), ('wa', '\u00ea'), ('ya', '\u00e9'), ('dha', '\u00ea'), ('sa', '\u00e9'), ('ma', '\u00ea')]
        return [(lat_syl(*p), syl(*p)) for p in ps]
    if code == 'J8':
        return [(lat_syl(TABLE_ROWS[r], TABLE_COLS[q]), syl(TABLE_ROWS[r], TABLE_COLS[q])) for (r, q) in sorted(TABLE_BLANK)]
    if code == 'J10':
        return [(lat, ak) for lat, _, ak in WRITE_WORDS]
    return []


def build_kunci(c):
    global T; T = THEMES['MEMBACA']
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, SERIES, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 68, 'Kunci Jawaban', 27, 'CB')
    text(c, M, H - 86, 'Untuk guru dan orang tua. Bacaan Latin dengan e biasa juga dianggap benar.', 11.5, 'C', MUTED)
    y = H - 104
    st = sty(10.8, 14)
    tw = W - 2 * M - 64
    lh, size = 30, 17
    for s in SHEETS:
        th = THEMES[s['kind']]
        msg = '<b>' + s['title'] + '.</b> ' + s['kunci']
        h = para_h(msg, tw, st)
        # susun aksara jawaban per baris
        lines, cur, x = [], [], 0
        for lat, ak in kunci_items(s['code']):
            iw = pdfmetrics.stringWidth(lat, 'C', 9.5) + 4 + jawa.width(ak, size) + 13
            if cur and x + iw > tw:
                lines.append(cur); cur, x = [], 0
            cur.append((lat, ak)); x += iw
        if cur:
            lines.append(cur)
        bh = h + len(lines) * lh + 12
        c.setFillColor(th['tint']); c.roundRect(M, y - bh, W - 2 * M, bh, 6, stroke=0, fill=1)
        c.setFillColor(th['main']); c.roundRect(M, y - bh, 44, bh, 6, stroke=0, fill=1)
        text(c, M + 22, y - bh / 2 - 5, s['code'], 13, 'CB', white, 'c')
        para(c, msg, M + 54, y - 6, tw, st)
        for li, line in enumerate(lines):
            ya = y - 6 - h - 18 - li * lh
            x = M + 54
            for lat, ak in line:
                text(c, x, ya, lat, 9.5, 'C', MUTED); x += pdfmetrics.stringWidth(lat, 'C', 9.5) + 4
                x += J(c, x, ya, ak, size, INK, 'l', MARK) + 13
        y -= bh + 7
    footer(c, 'Kunci Jawaban')


# ================================================================ main
def make(path, pages, title):
    c = canvas.Canvas(path, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in pages:
        p(c); c.showPage()
    c.save()


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    pages = [build_cover, build_tabel] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci]
    make(os.path.join(out, 'Aksara-Jawa-lengkap.pdf'), pages, 'Aksara Jawa - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Aksara Jawa - deswara.id')
    make(os.path.join(out, 'Kunci-Jawaban.pdf'), [build_kunci], 'Kunci Jawaban - Aksara Jawa - deswara.id')
    make(os.path.join(out, 'Tabel-Aksara-Jawa.pdf'), [build_tabel], 'Tabel Aksara Jawa - deswara.id')
    print('ok')
