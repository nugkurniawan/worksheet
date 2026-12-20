# -*- coding: utf-8 -*-
# Seri deswara.id/worksheet: Aksara Jawa 2 (10 lembar J11-J20, kelas 5-6 SD).
# Lanjutan seri Aksara Jawa (J1-J10): sandhangan panyigeg, pasangan, sandhangan wyanjana,
# lalu membaca dan menulis kalimat. Aksara digambar dari font Noto Sans Javanese (SIL OFL)
# lewat jawa.py (HarfBuzz + fontTools). Teks Latin dialihkan ke aksara oleh alih.py.
# Gambar ikon dibuat sendiri dengan bentuk dasar reportlab (icons.py, icons2.py).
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
import alih
from icons import icon
from icons2 import icon2

FD = '/usr/share/fonts/truetype/crosextra/'
pdfmetrics.registerFont(TTFont('C', FD + 'Carlito-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CB', FD + 'Carlito-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CI', FD + 'Carlito-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CBI', FD + 'Carlito-BoldItalic.ttf'))
addMapping('C', 0, 0, 'C'); addMapping('C', 1, 0, 'CB'); addMapping('C', 0, 1, 'CI'); addMapping('C', 1, 1, 'CBI')

W, H = A4
M = 38
URL = 'deswara.id/worksheet'
SERIES = 'AKSARA JAWA 2 \u00b7 KELAS 5-6 SD'
INK = Color(0.13, 0.15, 0.19)
MUTED = Color(0.40, 0.42, 0.47)
LINE = Color(0.78, 0.80, 0.83)
GHOST = Color(0.80, 0.82, 0.86)
GUIDE = Color(0.88, 0.89, 0.91)

THEMES = {
 'SANDHANGAN': dict(main=Color(0.50, 0.33, 0.80), tint=Color(0.95, 0.93, 1.0), mid=Color(0.80, 0.72, 0.96)),
 'PASANGAN':   dict(main=Color(0.04, 0.55, 0.58), tint=Color(0.90, 0.97, 0.97), mid=Color(0.62, 0.86, 0.87)),
 'MEMBACA':    dict(main=Color(0.22, 0.47, 0.84), tint=Color(0.92, 0.95, 1.0), mid=Color(0.68, 0.79, 0.97)),
 'MENULIS':    dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
}
T = THEMES['SANDHANGAN']
MARK = Color(0.86, 0.20, 0.32)   # warna sandhangan dan pasangan

NG = [('ha', 'h'), ('na', 'n'), ('ca', 'c'), ('ra', 'r'), ('ka', 'k'),
      ('da', 'd'), ('ta', 't'), ('sa', 's'), ('wa', 'w'), ('la', 'l'),
      ('pa', 'p'), ('dha', 'dh'), ('ja', 'j'), ('ya', 'y'), ('nya', 'ny'),
      ('ma', 'm'), ('ga', 'g'), ('ba', 'b'), ('tha', 'th'), ('nga', 'ng')]


def J_(s):
    """aksara dari Latin bersuku kata"""
    return alih.jawa(s)


def L_(s):
    """bacaan Latin dari Latin bersuku kata"""
    return alih.latin(s)


def sty(size, lead=None, font='C', color=INK, align=0):
    return ParagraphStyle('x', fontName=font, fontSize=size, leading=lead or size * 1.3, textColor=color, alignment=align)


def para(c, txt, x, y, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 2000); p.drawOn(c, x, y - h); return y - h


def para_h(txt, w, style):
    p = Paragraph(txt, style); _, h = p.wrap(w, 2000); return h


def text(c, x, y, s, size=12, font='C', color=INK, align='l'):
    c.setFillColor(color); c.setFont(font, size)
    {'l': c.drawString, 'c': c.drawCentredString, 'r': c.drawRightString}[align](x, y, s)


def Jl(c, x, y, s, size, color=INK, align='l', mark=None):
    return jawa.draw(c, x, y, s, size, color, align=align, mark_color=mark)


BASES = set(alih.CONS.values())


def Jmid(c, cx, cy, s, size, color=INK, mark=None, maxw=None):
    """aksara di tengah kotak. Tinggi ditengahkan memakai aksara dasarnya saja (tanpa sandhangan
    dan pasangan), supaya garis dasar kata-kata sejajar. maxw: kecilkan bila terlalu lebar."""
    x0, y0, x1, y1 = jawa.bbox(s, size)
    if maxw and x1 - x0 > maxw:
        size *= maxw / (x1 - x0)
        x0, y0, x1, y1 = jawa.bbox(s, size)
    core = alih.CONS['k']
    _, b0, _, b1 = jawa.bbox(core, size)
    tw = jawa.width(s, size)
    jawa.draw(c, cx - tw / 2 - (x0 + x1 - tw) / 2, cy - (b0 + b1) / 2, s, size, color, mark_color=mark)
    return size


def pas_only(c, cx, cy, cons, size, color=INK):
    """bentuk pasangan sebuah aksara, digambar sendirian"""
    base = alih.CONS['k'] if cons != 'k' else alih.CONS['m']
    jawa.draw_sel(c, cx, cy, base + alih.PANGKON + alih.CONS[cons], size, color, lambda n: '.pas' in n)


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


def instr(c, y, msg, tag='A'):
    w = W - 2 * M
    st = sty(12.5, 16, 'CB')
    h = para_h(msg, w - 58, st) + 12
    c.setFillColor(T['tint']); c.roundRect(M, y - h, w, h, 7, stroke=0, fill=1)
    c.setFillColor(T['main']); c.roundRect(M, y - h, 40, h, 7, stroke=0, fill=1)
    text(c, M + 20, y - h / 2 - 5, tag, 14, 'CB', white, 'c')
    para(c, msg, M + 50, y - 6, w - 58, st)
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
    c.line(x + 4, y + h * 0.38, x + w - 4, y + h * 0.38); c.setDash()


# ================================================================ bagian-bagian yang dipakai ulang
def info_box(c, y, cols, note, h=136, size=34):
    """kotak penjelasan: [(aksara, bacaan, keterangan), ...]"""
    card(c, M, y - h, W - 2 * M, h, T['tint'], T['mid'])
    n = len(cols)
    cw = (W - 2 * M - 30) / n
    for i, (ak, lat, ket) in enumerate(cols):
        cx = M + 15 + (i + 0.5) * cw
        c.setFillColor(white); c.roundRect(cx - cw / 2 + 8, y - h + 10, cw - 16, h - 20, 8, stroke=0, fill=1)
        Jmid(c, cx, y - 40, ak, size, INK, MARK, maxw=cw - 30)
        text(c, cx, y - h + 46, lat, 15, 'CB', T['main'], 'c')
        para(c, ket, cx - cw / 2 + 12, y - h + 40, cw - 24, sty(10.2, 12, 'C', INK, 1))
        if i < n - 1:
            c.setFillColor(T['main'])
            ax = cx + cw / 2
            c.circle(ax, y - h / 2, 9, stroke=0, fill=1)
            text(c, ax, y - h / 2 - 4.5, '\u203a', 14, 'CB', white, 'c')
    if not note:
        return y - h - 10
    para(c, note, M + 12, y - h - 6, W - 2 * M - 24, sty(10.5, 13.5, 'CI', MUTED))
    return y - h - 6 - para_h(note, W - 2 * M - 24, sty(10.5, 13.5)) - 10


def read_grid(c, y, items, cols=4, size=27, h=72, gap=10, mark=MARK):
    """kata aksara dengan garis isian bacaan di bawah; items = Latin bersuku kata"""
    cw = (W - 2 * M - gap * (cols - 1)) / cols
    for i, lat in enumerate(items):
        r, q = divmod(i, cols)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        card(c, x, yy, cw, h)
        num(c, x + 12, yy + h - 12, str(i + 1), 8, 9.5)
        Jmid(c, x + cw / 2 + 5, yy + h * 0.67, J_(lat), size, INK, mark, maxw=cw - 36)
        write_line(c, x + 14, yy + 10, cw - 28)
    rows = (len(items) + cols - 1) // cols
    return y - rows * h - (rows - 1) * gap - 10


def write_grid(c, y, items, cols=3, h=74, gap=10, pics=None):
    """Latin (dan gambar) di kiri, kotak kosong untuk menulis aksara di kanan"""
    cw = (W - 2 * M - gap * (cols - 1)) / cols
    lab = 74
    for i, lat in enumerate(items):
        r, q = divmod(i, cols)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        card(c, x, yy, cw, h)
        num(c, x + 12, yy + h - 12, str(i + 1), 8, 9.5)
        if pics:
            icon2(c, pics[i], x + lab / 2 + 4, yy + h / 2 + 4, 36)
            text(c, x + lab / 2 + 4, yy + 8, L_(lat), 13, 'CB', T['main'], 'c')
        else:
            text(c, x + lab / 2 + 6, yy + h / 2 - 7, L_(lat), 17 if len(L_(lat)) < 8 else 14, 'CB', T['main'], 'c')
        write_box(c, x + lab + 6, yy + 9, cw - lab - 15, h - 18)
    rows = (len(items) + cols - 1) // cols
    return y - rows * h - (rows - 1) * gap - 10


def phrase_grid(c, y, items, cols=3, h=62, gap=10, size=24):
    """frasa/kalimat aksara + garis isian bacaan Latin"""
    cw = (W - 2 * M - gap * (cols - 1)) / cols
    for i, lat in enumerate(items):
        r, q = divmod(i, cols)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        card(c, x, yy, cw, h)
        num(c, x + 14, yy + h - 14, str(i + 1), 8, 9.5)
        Jmid(c, x + cw / 2 + 10, yy + h * 0.62, J_(lat), size, INK, MARK, maxw=cw - 46)
        write_line(c, x + 16, yy + 11, cw - 32)
    rows = (len(items) + cols - 1) // cols
    return y - rows * h - (rows - 1) * gap - 10


def pas_table(c, y, group, h=74, gap=8):
    """kartu aksara nglegena + bentuk pasangannya, 5 per baris"""
    cw = (W - 2 * M - gap * 4) / 5
    for i, (lat, k) in enumerate(group):
        r, q = divmod(i, 5)
        x = M + q * (cw + gap); yy = y - (r + 1) * h - r * gap
        card(c, x, yy, cw, h, T['tint'], T['mid'])
        Jmid(c, x + cw * 0.30, yy + h * 0.58, alih.CONS[k], 28)
        c.setStrokeColor(T['mid']); c.setLineWidth(1); c.line(x + cw / 2, yy + 22, x + cw / 2, yy + h - 8)
        pas_only(c, x + cw * 0.73, yy + h * 0.58, k, 28, MARK)
        text(c, x + cw / 2, yy + 8, lat, 13, 'CB', T['main'], 'c')
    rows = (len(group) + 4) // 5
    return y - rows * h - (rows - 1) * gap - 10


# ================================================================ data isi
J11_READ = ['ga-jah', 'o-mah', 'sa-wah', 'wa-yah', 'pa-sar', 'su-mur', 'kur-si', 'pa-g\u00ear']
J11_WRITE = ['ka-sur', 'u-yah', 'ka-bar', 'bo-cah', 'dha-har', 's\u00ea-g\u00ear']
J12_READ = ['ba-wang', 'wa-yang', 'gu-nung', 'ka-cang', 'ku-cing', 'w\u00ea-dang', 'g\u00ea-dhang', 'a-bang']
J12_WRITE = ['ja-gung', 'ki-dang', 'bi-ngung', 'la-ding', 'bo-long', 'g\u00ea-ring']
J13_READ = ['ma-nuk', 'i-wak', 'da-lan', 'si-kil', 'pi-tik', 'wu-lan', 'ja-ran', 'ti-kus']
J13_WRITE = ['k\u00ea-bon', 'ta-ngan', 'c\u00ea-cak', 'w\u00ea-dhus', 'ba-kul', 's\u00ea-mut']
J14_READ = ['wa-dhah', 'ka-bur', 'sa-rung', 'la-wang', 'dhu-wit', 'j\u00ea-ruk', 's\u00ea-pur', 'lung-guh']
J14_ROWS = ['s', 'b', 'k', 'l']
J14_COLS = ['h', 'r', 'ng', 'n', 't']
J14_BLANK = {(0, 1), (0, 3), (1, 0), (1, 4), (2, 2), (2, 3), (3, 1), (3, 4)}
PAS_A = NG[:10]
PAS_B = NG[10:]
J15_READ = ['tas a-bang', 'i-wak ci-lik', 'ka-os ka-ki', 'ma-nuk da-ra', 'ta-ngan t\u00ea-ng\u00ean', 'k\u00ea-las li-ma']
J16_READ = ['ma-nuk ma-bur', 'da-lan g\u00ea-dh\u00e9', 'Pak Yan-to', 'ja-ran ngom-b\u00e9', 'wit pa-ri', 'k\u00ea-bon j\u00ea-ruk']
J17_WORDS = ['klam-bi', 'can-dhi', 'kan-ca', 'san-dal', 'un-tu', 'ban-tal', 'k\u00eam-bang', 'j\u00ean-dh\u00e9-la']
J17_PHRASE = ['w\u00ea-dhus na-kal', 'da-lan ru-sak', 'tas s\u00ea-ko-lah', 'a-nak wa-don', 'a-nak nya-nyi', 'su-k\u00eat thu-kul']
J17_CHOICE = [('lin-tang', 1), ('jam-bu', 0), ('pan-ci', 1)]   # posisi pilihan yang benar (0 kiri, 1 kanan)
J18_READ = ['kru-puk', 'pra-u', 'pring', 'kra-ton', 'kr\u00e9-ta', 'sr\u00ea-ng\u00e9-ng\u00e9', 'kr\u00ea-t\u00eag', 'kya-i']
J18_WRITE = ['pu-tri', 'tra-si', 'gri-ya', 'a-brit', 'kr\u00ea-s\u00eak', 'byur']
J19_WORDS = ['lam-pu', 'p\u00ean-sil', 'kun-ci', 's\u00ean-dhok', 'k\u00ean-dhang', 'gun-ting']
J19_PICS = ['lampu', 'pensil', 'kunci', 'sendhok', 'kendhang', 'gunting']
J19_PHRASE = ['k\u00ea-bon ja-gung', 'i-wak ba-kar', 'j\u00ea-ruk ma-nis', 'wit g\u00ea-dhang']
J20_SENT = [('Bapak lunga m\u00eanyang pasar.', 'ba-pak lu-nga m\u00ea-nyang pa-sar'),
            ('Rina mangan s\u00eaga.', 'ri-na ma-ngan s\u00ea-ga'),
            ('Kucing turu ing kasur.', 'ku-cing tu-ru ing ka-sur'),
            ('Pitik jago kluruk \u00e9suk.', 'pi-tik ja-go klu-ruk \u00e9-suk')]
J20_WRITE = [('Ibu masak sayur.', 'i-bu ma-sak sa-yur'), ('Aku sinau aksara Jawa.', 'a-ku si-na-u ak-sa-ra ja-wa')]


def lst(items):
    return ', '.join(L_(x) for x in items)


# ================================================================ isi lembar
def p_j11(c, sh, y, ybot):
    y = info_box(c, y, [(J_('ka'), 'ka', 'aksara tanpa sandhangan dibaca <b>a</b>'),
                        (J_('kah'), 'kah', '<b>wignyan</b> di belakang, menambah bunyi <b>h</b>'),
                        (J_('kar'), 'kar', '<b>layar</b> di atas, menambah bunyi <b>r</b>')],
                 'Wignyan dan layar termasuk sandhangan panyigeg, yaitu sandhangan yang menutup suku kata dengan bunyi mati.')
    y = instr(c, y, 'Baca kata berikut, lalu tulis bacaannya dengan huruf Latin.', 'A')
    y = read_grid(c, y, J11_READ)
    y = instr(c, y, 'Tulis kata berikut dengan aksara Jawa. Pakai wignyan atau layar.', 'B')
    return write_grid(c, y, J11_WRITE)


def p_j12(c, sh, y, ybot):
    y = info_box(c, y, [(J_('ka'), 'ka', 'aksara tanpa sandhangan dibaca <b>a</b>'),
                        (J_('kang'), 'kang', '<b>cecak</b> di atas, menambah bunyi <b>ng</b>'),
                        (J_('lu-nga'), 'lunga', 'bunyi ng diikuti vokal ditulis dengan aksara <b>nga</b>')],
                 'Cecak hanya untuk bunyi ng yang mematikan suku kata. Kalau sesudah ng ada vokal, seperti lu-nga, pakai aksara nga.')
    y = instr(c, y, 'Baca kata berikut, lalu tulis bacaannya dengan huruf Latin.', 'A')
    y = read_grid(c, y, J12_READ, h=68)
    y = instr(c, y, 'Tulis kata berikut dengan aksara Jawa.', 'B')
    return write_grid(c, y, J12_WRITE, h=74)


def p_j13(c, sh, y, ybot):
    y = info_box(c, y, [(J_('ka'), 'ka', 'aksara tanpa sandhangan dibaca <b>a</b>'),
                        (alih.CONS['k'] + alih.PANGKON, 'k', '<b>pangkon</b> mematikan bunyi a, jadi tinggal <b>k</b>'),
                        (J_('ma-nuk'), 'manuk', 'pangkon dipakai di <b>akhir</b> kata atau kalimat')],
                 'Konsonan mati di tengah kalimat tidak memakai pangkon, tetapi disambung dengan pasangan. Pasangan dipelajari mulai lembar J15.')
    y = instr(c, y, 'Baca kata berikut, lalu tulis bacaannya dengan huruf Latin.', 'A')
    y = read_grid(c, y, J13_READ)
    y = instr(c, y, 'Tulis kata berikut dengan aksara Jawa. Jangan lupa pangkon di akhir kata.', 'B')
    return write_grid(c, y, J13_WRITE)


def coda_cell(r, q):
    return J14_ROWS[r] + 'a' + J14_COLS[q]


def p_j14(c, sh, y, ybot):
    y = instr(c, y, 'Baca kata berikut, lalu tulis bacaannya. Di setiap kata ada sandhangan panyigeg.', 'A')
    y = read_grid(c, y, J14_READ)
    y = instr(c, y, 'Lengkapi tabel. Tulis suku kata yang cocok dengan aksara Jawa di kotak kosong.', 'B')
    lab = 50
    cw = (W - 2 * M - lab) / 5
    hh, rh = 40, 58
    names = {'h': 'wignyan', 'r': 'layar', 'ng': 'cecak', 'n': 'pangkon', 't': 'pangkon'}
    for q, k in enumerate(J14_COLS):
        x = M + lab + q * cw
        c.setFillColor(T['main']); c.roundRect(x + 2, y - hh, cw - 4, hh - 2, 5, stroke=0, fill=1)
        text(c, x + cw / 2, y - 18, '-a' + k, 13, 'CB', white, 'c')
        text(c, x + cw / 2, y - 32, names[k], 9.5, 'C', white, 'c')
    for r, cons in enumerate(J14_ROWS):
        yy = y - hh - (r + 1) * rh
        c.setFillColor(T['mid']); c.roundRect(M, yy + 3, lab - 6, rh - 6, 6, stroke=0, fill=1)
        text(c, M + (lab - 6) / 2, yy + rh / 2 - 5, cons + 'a', 13, 'CB', INK, 'c')
        for q, k in enumerate(J14_COLS):
            x = M + lab + q * cw
            if (r, q) in J14_BLANK:
                write_box(c, x + 2, yy + 3, cw - 4, rh - 6)
                text(c, x + cw - 8, yy + 8, coda_cell(r, q), 9.5, 'C', MUTED, 'r')
            else:
                card(c, x + 2, yy + 3, cw - 4, rh - 6, T['tint'], LINE, 6)
                Jmid(c, x + cw / 2, yy + rh / 2 + 1, J_(coda_cell(r, q)), 24, INK, MARK)
    return y - hh - 4 * rh - 10


def p_j15(c, sh, y, ybot):
    y = info_box(c, y, [(J_('ma-nuk'), 'manuk', 'k mati di akhir kata memakai <b>pangkon</b>'),
                        (J_('ma-nuk ma-bur'), 'manuk mabur', 'k mati diikuti <b>ma</b>, jadi ma ditulis sebagai <b>pasangan</b>')],
                 'Aksara Jawa ditulis bersambung tanpa spasi. Kalau sebuah kata berakhir konsonan mati dan kata berikutnya dimulai konsonan, aksara berikutnya ditulis dengan bentuk pasangan.')
    y = instr(c, y, 'Kenali pasangan <i>ha</i> sampai <i>la</i>. Kiri aksara biasa, kanan pasangannya (merah).', 'A')
    y = pas_table(c, y, PAS_A, h=66)
    y = instr(c, y, 'Baca frasa berikut, lalu tulis bacaannya dengan huruf Latin.', 'B')
    return phrase_grid(c, y, J15_READ)


def p_j16(c, sh, y, ybot):
    y = instr(c, y, 'Kenali pasangan <i>pa</i> sampai <i>nga</i>. Kiri aksara biasa, kanan pasangannya (merah).', 'A')
    y = pas_table(c, y, PAS_B, h=66)
    y = info_box(c, y, [(J_('i-wak pi-tik'), 'iwak pitik', 'pasangan <b>pa</b> ditulis di samping, bukan di bawah'),
                        (J_('pi-tik ja-go'), 'pitik jago', 'pasangan <b>ja</b> ditulis di bawah aksara mati')],
                 'Pasangan ha, sa, dan pa ditulis di samping aksara sebelumnya. Pasangan yang lain ditulis di bawahnya.')
    y = instr(c, y, 'Baca frasa berikut, lalu tulis bacaannya dengan huruf Latin.', 'B')
    return phrase_grid(c, y, J16_READ)


def p_j17(c, sh, y, ybot):
    y = instr(c, y, 'Pasangan juga ada di tengah kata. Baca kata berikut, lalu tulis bacaannya.', 'A')
    y = read_grid(c, y, J17_WORDS, h=74)
    y = instr(c, y, 'Pasangan di sambungan dua kata. Baca frasa berikut, lalu tulis bacaannya.', 'B')
    y = phrase_grid(c, y, J17_PHRASE, h=66)
    y = instr(c, y, 'Mana tulisan yang benar? Beri tanda centang pada kotak di bawah tulisan yang benar.', 'C')
    return choice_rows(c, y, J17_CHOICE)


def wrong_form(lat):
    """tulisan keliru: konsonan mati di tengah tetap memakai pangkon (ZWNJ mencegah pasangan)"""
    return J_(lat).replace(alih.PANGKON, alih.PANGKON + '\u200c').rstrip('\u200c')


def choice_rows(c, y, items, h=78, gap=10):
    cw = (W - 2 * M - gap * 2) / 3
    for i, (lat, good) in enumerate(items):
        x = M + i * (cw + gap); yy = y - h
        card(c, x, yy, cw, h)
        num(c, x + 12, yy + h - 12, str(i + 1), 8, 9.5)
        text(c, x + cw / 2, yy + h - 17, L_(lat), 13, 'CB', T['main'], 'c')
        opts = [J_(lat), wrong_form(lat)] if good == 0 else [wrong_form(lat), J_(lat)]
        for k, ak in enumerate(opts):
            ox = x + cw * (0.27 + 0.46 * k)
            Jmid(c, ox, yy + 38, ak, 19, INK, None, maxw=cw * 0.44)
            c.setStrokeColor(MUTED); c.setLineWidth(0.9); c.rect(ox - 6, yy + 6, 12, 12, stroke=1, fill=0)
    return y - h - 10


def p_j18(c, sh, y, ybot):
    y = info_box(c, y, [(J_('kra'), 'kra', '<b>cakra</b> di bawah, menyisipkan bunyi <b>r</b>'),
                        (J_('kr\u00ea'), 'kr\u00ea', '<b>keret</b> menyisipkan bunyi <b>r\u00ea</b>'),
                        (J_('kya'), 'kya', '<b>pengkal</b> menyisipkan bunyi <b>y</b>')],
                 'Cakra, keret, dan pengkal disebut sandhangan wyanjana. Sandhangan ini dipakai untuk gugus konsonan seperti kr, pr, dan ky.')
    y = instr(c, y, 'Baca kata berikut, lalu tulis bacaannya dengan huruf Latin.', 'A')
    y = read_grid(c, y, J18_READ)
    y = instr(c, y, 'Tulis kata berikut dengan aksara Jawa. Pakai cakra, keret, atau pengkal.', 'B')
    return write_grid(c, y, J18_WRITE)


def p_j19(c, sh, y, ybot):
    y = instr(c, y, 'Tulis nama benda berikut dengan aksara Jawa. Setiap kata memakai pasangan.', 'A')
    y = write_grid(c, y, J19_WORDS, h=86, pics=J19_PICS)
    y = instr(c, y, 'Tulis frasa berikut dengan aksara Jawa. Ingat: ditulis bersambung, jadi perlu pasangan.', 'B')
    h, gap = 66, 10
    for i, lat in enumerate(J19_PHRASE):
        yy = y - (i + 1) * h - i * gap
        card(c, M, yy, W - 2 * M, h)
        num(c, M + 14, yy + h - 14, str(i + 1), 8, 9.5)
        text(c, M + 34, yy + h / 2 - 6, L_(lat), 17, 'CB', T['main'])
        write_box(c, M + 190, yy + 8, W - 2 * M - 200, h - 16)
    return y - 4 * h - 3 * gap - 10


def p_j20(c, sh, y, ybot):
    y = instr(c, y, 'Baca kalimat berikut. Tulis bacaannya dengan huruf Latin di garis bawahnya.', 'A')
    h, gap = 72, 8
    for i, (_, lat) in enumerate(J20_SENT):
        yy = y - (i + 1) * h - i * gap
        card(c, M, yy, W - 2 * M, h)
        num(c, M + 14, yy + h - 14, str(i + 1), 8, 9.5)
        Jl(c, M + 36, yy + 36, J_(lat), 25, INK, 'l')
        write_line(c, M + 36, yy + 12, W - 2 * M - 52)
    y -= 4 * h + 3 * gap + 10
    y = instr(c, y, 'Tulis kalimat berikut dengan aksara Jawa, bersambung tanpa spasi.', 'B')
    h = 74
    for i, (disp, _) in enumerate(J20_WRITE):
        yy = y - (i + 1) * h - i * gap
        card(c, M, yy, W - 2 * M, h)
        num(c, M + 14, yy + h - 14, str(i + 1), 8, 9.5)
        text(c, M + 34, yy + h - 20, disp, 14, 'CB', T['main'])
        write_box(c, M + 12, yy + 8, W - 2 * M - 24, h - 34)
    return y - 2 * h - gap - 10


# ================================================================ data lembar
SHEETS = [
 dict(code='J11', kind='SANDHANGAN', title='Wignyan dan Layar', sub='Sandhangan panyigeg untuk bunyi h dan r di akhir suku kata', fn=p_j11,
      tips='Ingatkan bahwa wignyan dan layar ditulis sesudah aksara yang dibaca lebih dulu: ga-jah, bukan gaj-ah. Wignyan ada di sebelah kanan aksara, layar di atasnya. Sandhangan diberi warna merah supaya mudah dilihat.',
      kunci='A: ' + lst(J11_READ) + '. B: aksaranya ada di bawah.', ans=J11_WRITE),
 dict(code='J12', kind='SANDHANGAN', title='Sandhangan Cecak', sub='Sandhangan panyigeg untuk bunyi ng di akhir suku kata', fn=p_j12,
      tips='Bedakan cecak dengan aksara nga. Ajak anak memenggal kata dulu. Kalau ng berada di akhir suku kata, seperti ba-wang, pakai cecak. Kalau ng memulai suku kata, seperti lu-nga atau bi-ngung, pakai aksara nga.',
      kunci='A: ' + lst(J12_READ) + '. B: aksaranya ada di bawah. Kata bingung memakai aksara nga dan cecak.', ans=J12_WRITE),
 dict(code='J13', kind='SANDHANGAN', title='Sandhangan Pangkon', sub='Mematikan aksara di akhir kata', fn=p_j13,
      tips='Pangkon dipakai untuk konsonan mati selain h, r, dan ng, karena ketiganya sudah punya sandhangan sendiri. Di tengah kalimat, konsonan mati tidak memakai pangkon tetapi pasangan.',
      kunci='A: ' + lst(J13_READ) + '. B: aksaranya ada di bawah.', ans=J13_WRITE),
 dict(code='J14', kind='MEMBACA', title='Ayo Maca Panyigeg', sub='Mengulang wignyan, layar, cecak, dan pangkon', fn=p_j14,
      tips='Lembar ini mengulang J11 sampai J13. Kalau anak ragu, minta ia mengucapkan bunyi akhir suku katanya: h berarti wignyan, r berarti layar, ng berarti cecak, bunyi mati lain berarti pangkon.',
      kunci='A: ' + lst(J14_READ) + '. B: bacaan setiap kotak kosong tertulis kecil di pojoknya, aksaranya ada di bawah.',
      ans=[coda_cell(r, q) for (r, q) in sorted(J14_BLANK)]),
 dict(code='J15', kind='PASANGAN', title='Pasangan Ha sampai La', sub='Menyambung konsonan mati dengan aksara berikutnya', fn=p_j15,
      tips='Pasangan menggantikan pangkon di tengah tulisan. Tunjukkan bahwa aksara yang ditulis sebagai pasangan tetap dibaca sesudah aksara di atasnya: ma-nuk-ma-bur. Pasangan diberi warna merah supaya mudah dilihat.',
      kunci='B: ' + lst(J15_READ) + '.', ans=[]),
 dict(code='J16', kind='PASANGAN', title='Pasangan Pa sampai Nga', sub='Mengenal 10 pasangan berikutnya dan cara menulisnya', fn=p_j16,
      tips='Beberapa pasangan bentuknya jauh berbeda dari aksaranya, misalnya pasangan ha, sa, dan pa. Minta anak membandingkan kartu kiri dan kanan, lalu menyebutkan bagian yang tetap sama.',
      kunci='B: ' + lst(J16_READ) + '.', ans=[]),
 dict(code='J17', kind='MEMBACA', title='Maca Tembung Pasangan', sub='Membaca kata dan frasa yang memakai pasangan', fn=p_j17,
      tips='Bacalah per suku kata: klam-bi, can-dhi. Kata seperti klambi diawali gugus kl, jadi la ditulis sebagai pasangan di bawah ka. Di bagian B, pasangan ada di sambungan antara dua kata.',
      kunci='A: ' + lst(J17_WORDS) + '. B: ' + lst(J17_PHRASE) + '. Pasangannya berwarna merah. C: ' +
            ', '.join(L_(l) + (' kiri' if g == 0 else ' kanan') for l, g in J17_CHOICE) +
            '. Tulisan yang lain keliru karena memakai pangkon di tengah kata.', ans=[]),
 dict(code='J18', kind='SANDHANGAN', title='Cakra, Keret, Pengkal', sub='Sandhangan wyanjana untuk gugus konsonan', fn=p_j18,
      tips='Keret sudah mengandung bunyi \u00ea, jadi kr\u00ea ditulis dengan keret saja tanpa pepet. Cakra dan pengkal masih bisa diberi sandhangan swara, misalnya kru dan pri.',
      kunci='A: ' + lst(J18_READ) + '. B: aksaranya ada di bawah.', ans=J18_WRITE),
 dict(code='J19', kind='MENULIS', title='Nulis Tembung', sub='Menulis kata dan frasa yang memakai pasangan', fn=p_j19,
      tips='Minta anak memenggal kata dulu, misalnya lam-pu: m mati diikuti pa, jadi pa ditulis sebagai pasangan. Untuk frasa di bagian B, dua kata ditulis bersambung tanpa spasi.',
      kunci='A dan B: aksaranya ada di bawah.', ans=J19_WORDS + J19_PHRASE),
 dict(code='J20', kind='MEMBACA', title='Maca lan Nulis Ukara', sub='Membaca dan menulis kalimat bahasa Jawa dengan aksara Jawa', fn=p_j20,
      tips='Ukara berarti kalimat. Kalimat aksara Jawa ditulis bersambung tanpa spasi, jadi bantu anak menemukan batas kata dulu. Di lembar ini tanda baca tidak ditulis supaya anak fokus pada pasangan. Dalam tulisan sehari-hari, akhir kalimat ditandai pada lungsi.',
      kunci='A: ' + ' '.join(d for d, _ in J20_SENT) + ' B: aksaranya ada di bawah.', ans=[l for _, l in J20_WRITE]),
]


def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    yend = sh['fn'](c, sh, y, ybot)
    if yend < ybot:
        print('PERINGATAN: isi melewati batas di', sh['code'], round(yend), '<', round(ybot))
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])


# ================================================================ sampul, tabel, kunci
def build_cover(c):
    global T; T = THEMES['PASANGAN']
    band = 330
    c.setFillColor(Color(0.93, 0.98, 0.97)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(THEMES)
    for k, key in enumerate(keys):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / 4, H - band - 9, W / 4, 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', T['main'])
    text(c, M + 4, H - 120, 'Aksara Jawa 2', 50, 'CB')
    text(c, M + 4, H - 152, 'Sandhangan panyigeg, pasangan, dan menulis kalimat', 16, 'C', INK)
    text(c, M + 4, H - 180, '10 lembar  \u00b7  kelas 5-6 SD  \u00b7  tabel pasangan dan kunci jawaban', 14, 'CB', MUTED)
    samples = [('kah', 'wignyan'), ('kar', 'layar'), ('kang', 'cecak'), ('k', 'pangkon'), ('kra', 'cakra')]
    cols = [THEMES[k]['main'] for k in keys] + [Color(0.85, 0.60, 0.10)]
    for i, (lat, nm) in enumerate(samples):
        cx = M + 52 + i * 103
        c.setFillColor(white); c.setStrokeColor(cols[i % len(cols)]); c.setLineWidth(2)
        c.roundRect(cx - 44, H - 300, 88, 92, 12, stroke=1, fill=1)
        ak = alih.CONS['k'] + alih.PANGKON if lat == 'k' else J_(lat)
        Jmid(c, cx, H - 230, ak, 34, INK, MARK)
        text(c, cx, H - 292, nm, 13, 'CB', INK, 'c')
    y = H - band - 44
    text(c, M, y, 'Isi paket', 17, 'CB')
    y -= 10
    for i, s in enumerate(SHEETS):
        col, r = divmod(i, 5)
        x = M + col * ((W - 2 * M) / 2)
        yy = y - 18 - r * 50
        th = THEMES[s['kind']]
        c.setFillColor(th['main']); c.roundRect(x, yy - 18, 44, 30, 7, stroke=0, fill=1)
        text(c, x + 22, yy - 8, s['code'], 13, 'CB', white, 'c')
        text(c, x + 54, yy, s['title'], 13, 'CB')
        text(c, x + 54, yy - 14, s['kind'].capitalize(), 10.5, 'C', MUTED)
    y -= 18 + 5 * 50 + 6
    msg = ('<b>Cara memakai:</b> paket ini lanjutan seri Aksara Jawa (J1-J10) yang mengenalkan aksara nglegena dan sandhangan swara. '
           'Kerjakan urut dari J11. Lembar J11-J14 membahas sandhangan panyigeg (wignyan, layar, cecak, pangkon), J15-J17 pasangan, '
           'J18 sandhangan wyanjana, dan J19-J20 menulis kata serta membaca dan menulis kalimat. Tabel pasangan di halaman berikutnya '
           'bisa ditempel di kelas. Aksara digambar dengan font Noto Sans Javanese.')
    st = sty(11.5, 15)
    h = para_h(msg, W - 2 * M - 24, st) + 16
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.setStrokeColor(Color(0.98, 0.80, 0.35)); c.setLineWidth(1)
    c.roundRect(M, y - h, W - 2 * M, h, 7, stroke=1, fill=1)
    para(c, msg, M + 12, y - 8, W - 2 * M - 24, st)
    footer(c, 'Aksara Jawa 2')


def build_tabel(c):
    global T; T = THEMES['PASANGAN']
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, SERIES, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 70, 'Tabel Pasangan dan Sandhangan', 28, 'CB')
    text(c, M, H - 88, 'Aksara nglegena dan pasangannya \u00b7 boleh ditempel di kelas atau di rumah', 11.5, 'C', MUTED)
    y = H - 100
    y = pas_table(c, y, NG, h=64, gap=7)
    y -= 6
    T = THEMES['SANDHANGAN']
    text(c, M, y, 'Sandhangan panyigeg dan wyanjana', 15, 'CB')
    y -= 10
    rows = [('wignyan', 'kah', '+h'), ('layar', 'kar', '+r'), ('cecak', 'kang', '+ng'), ('pangkon', None, 'mati'),
            ('cakra', 'kra', '+r'), ('keret', 'kr\u00ea', '+r\u00ea'), ('pengkal', 'kya', '+y')]
    gap = 7
    cw = (W - 2 * M - 6 * gap) / 7
    h = 100
    for i, (nm, lat, ket) in enumerate(rows):
        x = M + i * (cw + gap)
        card(c, x, y - h, cw, h, T['tint'], T['mid'])
        text(c, x + cw / 2, y - 16, nm, 11.5, 'CB', T['main'], 'c')
        ak = alih.CONS['k'] + alih.PANGKON if lat is None else J_(lat)
        Jmid(c, x + cw / 2, y - 40, ak, 24, INK, MARK)
        text(c, x + cw / 2, y - 80, lat or 'k', 13, 'CB', INK, 'c')
        text(c, x + cw / 2, y - 93, ket, 9.5, 'C', MUTED, 'c')
    y -= h + 10
    para(c, 'Pasangan dipakai bila konsonan mati diikuti aksara lain, termasuk di sambungan antar kata, karena aksara Jawa ditulis '
            'bersambung. Pasangan ha, sa, dan pa ditulis di samping, yang lain di bawah. Sandhangan dan pasangan diberi warna merah '
            'di tabel ini supaya mudah dikenali.', M, y, W - 2 * M, sty(10.5, 14, 'C', MUTED))
    y -= 56
    rules = ['<b>Bunyi mati h, r, ng</b> di akhir suku kata: pakai wignyan, layar, atau cecak.',
             '<b>Konsonan mati lain</b> di akhir kalimat atau kata yang berdiri sendiri: pakai pangkon.',
             '<b>Konsonan mati diikuti aksara lain</b>: aksara berikutnya ditulis sebagai pasangan.',
             '<b>Gugus konsonan</b>: kr dan pr pakai cakra, kr\u00ea pakai keret, ky pakai pengkal.']
    st = sty(11.5, 15.5)
    hh = sum(para_h(r, W - 2 * M - 40, st) + 6 for r in rules) + 40
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.setStrokeColor(Color(0.98, 0.80, 0.35)); c.setLineWidth(1)
    c.roundRect(M, y - hh, W - 2 * M, hh, 7, stroke=1, fill=1)
    text(c, M + 14, y - 22, 'Cara memilih sandhangan atau pasangan', 13, 'CB')
    yy = y - 34
    for i, r in enumerate(rules):
        num(c, M + 24, yy - 8, str(i + 1), 8, 9.5)
        yy = para(c, r, M + 40, yy, W - 2 * M - 56, st) - 6
    footer(c, 'Tabel Pasangan dan Sandhangan')


def kunci_header(c, cont=False):
    global T; T = THEMES['MEMBACA']
    c.setFillColor(T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, SERIES, 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 68, 'Kunci Jawaban' + (' (lanjutan)' if cont else ''), 27, 'CB')
    text(c, M, H - 86, 'Untuk guru dan orang tua. Bacaan Latin dengan e biasa juga dianggap benar.', 11.5, 'C', MUTED)
    return H - 104


def build_kunci(c):
    y = kunci_header(c)
    st = sty(10.8, 14)
    tw = W - 2 * M - 64
    lh, size = 32, 18
    for s in SHEETS:
        th = THEMES[s['kind']]
        msg = '<b>' + s['code'] + ' ' + s['title'] + '.</b> ' + s['kunci']
        h = para_h(msg, tw, st)
        lines, cur, x = [], [], 0
        for lat in s['ans']:
            ak = J_(lat)
            iw = pdfmetrics.stringWidth(L_(lat), 'C', 9.5) + 4 + jawa.width(ak, size) + 14
            if cur and x + iw > tw:
                lines.append(cur); cur, x = [], 0
            cur.append(lat); x += iw
        if cur:
            lines.append(cur)
        bh = h + len(lines) * lh + 12
        if y - bh < M + 24:
            footer(c, 'Kunci Jawaban'); c.showPage(); y = kunci_header(c, True)
        c.setFillColor(th['tint']); c.roundRect(M, y - bh, W - 2 * M, bh, 6, stroke=0, fill=1)
        c.setFillColor(th['main']); c.roundRect(M, y - bh, 48, bh, 6, stroke=0, fill=1)
        text(c, M + 24, y - bh / 2 - 5, s['code'], 13, 'CB', white, 'c')
        para(c, msg, M + 58, y - 6, tw, st)
        for li, line in enumerate(lines):
            ya = y - 6 - h - 21 - li * lh
            x = M + 58
            for lat in line:
                text(c, x, ya, L_(lat), 9.5, 'C', MUTED); x += pdfmetrics.stringWidth(L_(lat), 'C', 9.5) + 4
                x += Jl(c, x, ya, J_(lat), size, INK, 'l', MARK) + 14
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
    make(os.path.join(out, 'Aksara-Jawa-2-lengkap.pdf'), pages, 'Aksara Jawa 2 - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(',', '').replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Aksara Jawa 2 - deswara.id')
    make(os.path.join(out, 'Kunci-Jawaban.pdf'), [build_kunci], 'Kunci Jawaban - Aksara Jawa 2 - deswara.id')
    make(os.path.join(out, 'Tabel-Pasangan.pdf'), [build_tabel], 'Tabel Pasangan dan Sandhangan - deswara.id')
    print('ok')
