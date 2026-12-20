# -*- coding: utf-8 -*-
# deswara.id/worksheet: Kosakata Bahasa Inggris SD kelas 1-3 (E1-E10).
# Semua gambar dibuat sendiri dengan bentuk dasar reportlab (dasar.py dari seri Calistung, gambar.py khusus seri ini).
# Pakai: python3 gen.py <folder keluaran>
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import Color, white
from reportlab.pdfbase import pdfmetrics
import dasar as D
from dasar import (W, H, M, INK, MUTED, LINE, RED, ORANGE, YELLOW, GREEN, BLUE, PINK, BROWN, PURPLE, GRAY,
                   sty, para, para_h, text, card, dot, circle_opt, word_opt, answer_box, star_pts, header, instr,
                   tips_box, footer)
import gambar as G
from gambar import art, person, body_child, outline

D.SERIES = 'KOSAKATA BAHASA INGGRIS SD'
D.URL = URL = 'deswara.id/worksheet'
D.THEMES = THEMES = {
    'KELAS 1': dict(main=Color(0.93, 0.47, 0.18), tint=Color(1.0, 0.94, 0.88), mid=Color(0.99, 0.80, 0.62)),
    'KELAS 2': dict(main=Color(0.12, 0.56, 0.66), tint=Color(0.90, 0.97, 0.98), mid=Color(0.62, 0.86, 0.90)),
    'KELAS 3': dict(main=Color(0.44, 0.36, 0.80), tint=Color(0.94, 0.92, 1.0), mid=Color(0.78, 0.73, 0.96)),
}
SERIES_NAME = 'Kosakata Bahasa Inggris SD'
WORD = Color(0.10, 0.28, 0.55)       # warna kata bahasa Inggris
TRACEC = Color(0.80, 0.82, 0.86)
BLACKC = Color(0.15, 0.15, 0.17)
WHITEC = Color(1, 1, 1)
CW = W - 2 * M


def T(): return D.T


def sw(s, size, font='CB'): return pdfmetrics.stringWidth(s, font, size)


def chip(c, x, cy, s, size=15, fill=None, w=None, color=INK, font='CB'):
    """kotak kata; x = kiri. mengembalikan lebar"""
    w = w or sw(s, size, font) + 20
    c.setFillColor(fill or T()['tint']); c.setStrokeColor(T()['main']); c.setLineWidth(1.3)
    c.roundRect(x, cy - size * 0.95, w, size * 1.9, 7, stroke=1, fill=1)
    text(c, x + w / 2, cy - size * 0.33, s, size, font, color, 'c')
    return w


def write_line(c, x0, x1, y, col=MUTED):
    c.saveState(); c.setStrokeColor(col); c.setLineWidth(0.9); c.setDash(1.2, 2.6); c.line(x0, y, x1, y); c.restoreState()


def word_bank(c, y, words, label='Kotak kata'):
    """kotak kata satu baris; mengembalikan y bawah"""
    size = 14
    ws = [sw(w, size) + 22 for w in words]
    gap = 8
    total = sum(ws) + gap * (len(ws) - 1)
    lw = sw(label, 11, 'CB') + 16
    h = 38
    c.setFillColor(white); c.setStrokeColor(T()['main']); c.setLineWidth(1.4); c.setDash(5, 3)
    c.roundRect(M, y - h, CW, h, 8, stroke=1, fill=1); c.setDash()
    text(c, M + 10, y - h / 2 - 4, label, 11, 'CB', T()['main'])
    x = M + lw + max(4, (CW - lw - total) / 2 - lw / 2)
    for w, ww in zip(words, ws):
        chip(c, x, y - h / 2, w, size, w=ww, color=WORD); x += ww + gap
    return y - h - 10


def trace_word(c, x, base, word, size):
    """kata abu-abu muda untuk ditebalkan, dengan garis bantu"""
    c.saveState()
    c.setStrokeColor(LINE); c.setLineWidth(0.7)
    w = sw(word, size, 'C') + 6
    c.line(x - 4, base, x + w, base)
    c.setDash(3, 3); c.line(x - 4, base + size * 0.48, x + w, base + size * 0.48); c.setDash()
    c.line(x - 4, base + size * 0.72, x + w, base + size * 0.72)
    text(c, x, base, word, size, 'C', TRACEC)
    c.restoreState()
    return w


def bubble(c, x, y, w, msg, tail_x, tail_y, fill):
    st = sty(13, 16.5, 'CB', WORD)
    h = para_h(msg, w - 24, st) + 16
    c.saveState()
    c.setFillColor(fill); c.setStrokeColor(T()['main']); c.setLineWidth(1.4)
    p = c.beginPath()
    bx = min(max(tail_x, x + 20), x + w - 20)
    side = -1 if tail_x < x else 1
    ex = x if side < 0 else x + w
    p.moveTo(ex, y - h * 0.35); p.lineTo(tail_x, tail_y); p.lineTo(ex, y - h * 0.7); p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.roundRect(x, y - h, w, h, 12, stroke=1, fill=1)
    c.setFillColor(fill); c.rect(ex - 2 if side < 0 else ex - 0.5, y - h * 0.7 + 1.2, 2.5, h * 0.35 - 2.4, stroke=0, fill=1)
    c.restoreState()
    para(c, msg, x + 12, y - 8, w - 24, st)
    return y - h


def num_badge(c, cx, cy, n, r=11):
    c.setFillColor(T()['main']); c.circle(cx, cy, r, stroke=0, fill=1)
    text(c, cx, cy - r * 0.42, str(n), r * 1.2, 'CB', white, 'c')


# ================================================================ data (dan pemeriksaan kunci)
E1_PAIRS = [('Hello', 'Halo'), ('Good morning', 'Selamat pagi'), ('Thank you', 'Terima kasih'),
            ('You\u2019re welcome', 'Sama-sama'), ('Sorry', 'Maaf'), ('Goodbye', 'Sampai jumpa')]
E1_RIGHT = [3, 5, 0, 4, 1, 2]          # urutan kata Indonesia di kolom kanan
assert sorted(E1_RIGHT) == list(range(6)) and all(E1_RIGHT[i] != i for i in range(6))

NUM = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve',
       'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty']
E2_A = [('apel', 3, ['two', 'three', 'five']), ('bola', 5, ['five', 'four', 'nine']), ('bintang', 8, ['six', 'ten', 'eight']),
        ('balon', 4, ['four', 'seven', 'one']), ('ikan', 6, ['three', 'six', 'nine']), ('bunga', 10, ['eight', 'seven', 'ten'])]
for nm, n, opts in E2_A: assert opts.count(NUM[n]) == 1 and len(set(opts)) == 3
E2_B = [14, 11, 20, 16, 12, 19, 13, 17, 15, 18]
assert sorted(E2_B) == list(range(11, 21))

COLORS = [('red', RED), ('blue', BLUE), ('yellow', YELLOW), ('green', GREEN), ('orange', ORANGE),
          ('purple', PURPLE), ('pink', PINK), ('brown', BROWN), ('black', BLACKC), ('white', WHITEC)]
E3_B = [('apel', 'red'), ('pisang', 'yellow'), ('daun', 'green'), ('ember', 'blue'),
        ('ikan', 'orange'), ('balon', 'purple'), ('bunga', 'pink'), ('roti', 'brown')]
assert all(cw in dict(COLORS) for _, cw in E3_B)

E4_A = [('apel', 'apple'), ('pisang', 'banana'), ('jeruk', 'orange'), ('anggur', 'grapes'), ('semangka', 'watermelon'), ('nanas', 'pineapple')]
E4_RIGHT = [2, 4, 5, 1, 3, 0]
assert sorted(E4_RIGHT) == list(range(6)) and all(E4_RIGHT[i] != i for i in range(6))
E4_B = [('wortel', 'carrot', 4, ['a', 'o', 'e']), ('jagung', 'corn', 2, ['l', 'm', 'r']), ('kentang', 'potato', 2, ['t', 'd', 'p']),
        ('tomat', 'tomato', 2, ['n', 'w', 'm']), ('labu', 'pumpkin', 4, ['k', 'c', 'g']), ('bawang', 'onion', 1, ['m', 'n', 'r'])]
for _, w, i, opts in E4_B: assert opts.count(w[i]) == 1

E5_A = [('kucing', 'cat'), ('sapi', 'cow'), ('burung', 'bird'), ('anjing', 'dog'), ('bebek', 'duck'), ('kelinci', 'rabbit')]
E5_BANK = ['dog', 'rabbit', 'cat', 'duck', 'bird', 'cow']
assert sorted(E5_BANK) == sorted(w for _, w in E5_A)
E5_WORDS = ['CAT', 'DOG', 'COW', 'DUCK', 'BIRD', 'FISH', 'BEE', 'SNAKE']
E5_PICS = {'CAT': 'kucing', 'DOG': 'anjing', 'COW': 'sapi', 'DUCK': 'bebek', 'BIRD': 'burung', 'FISH': 'ikan', 'BEE': 'lebah', 'SNAKE': 'ular'}
BAD = ['ASS', 'FUCK', 'SHIT', 'DICK', 'PISS', 'TAI', 'ANJING', 'BABI', 'KONT', 'MEME', 'NGENT', 'COK', 'JANCOK', 'TITS', 'SEX', 'FAG', 'CUM', 'PENIS']


def make_search(words, n=9, seed=27):
    rnd = random.Random(seed)
    for attempt in range(2000):
        g = [[None] * n for _ in range(n)]
        place = {}
        ok = True
        for w in sorted(words, key=len, reverse=True):
            done = False
            for t in range(200):
                d = rnd.choice('HV')
                r = rnd.randrange(n if d == 'H' else n - len(w) + 1)
                q = rnd.randrange(n - len(w) + 1 if d == 'H' else n)
                cells = [(r, q + i) if d == 'H' else (r + i, q) for i in range(len(w))]
                if all(g[a][b] in (None, w[i]) for i, (a, b) in enumerate(cells)):
                    for i, (a, b) in enumerate(cells): g[a][b] = w[i]
                    place[w] = (d, r, q); done = True; break
            if not done: ok = False; break
        if not ok: continue
        letters = 'ABCDEFGHIJKLMNOPRSTUVWY'
        for a in range(n):
            for b in range(n):
                if g[a][b] is None: g[a][b] = rnd.choice(letters)
        rows = [''.join(r) for r in g]
        cols = [''.join(g[a][b] for a in range(n)) for b in range(n)]
        lines = rows + cols + [s[::-1] for s in rows + cols]
        fwd = rows + cols
        if any(sum(l.count(w) for l in fwd) != 1 for w in words): continue
        if any(sum(l.count(w) for l in lines) != 1 for w in words): continue
        if any(b in l for b in BAD for l in lines): continue
        return g, place
    raise SystemExit('cari kata gagal')


E5_GRID, E5_PLACE = make_search(E5_WORDS)

E6_LABELS = ['hair', 'eye', 'ear', 'nose', 'mouth', 'arm', 'hand', 'leg', 'foot']
E6_BANK = ['nose', 'leg', 'hair', 'hand', 'ear', 'foot', 'mouth', 'arm', 'eye']
assert sorted(E6_BANK) == sorted(E6_LABELS)
E6_B = [(['one', 'two'], 'eyes', 'two'), (['one', 'two'], 'nose', 'one'), (['two', 'three'], 'ears', 'two'),
        (['one', 'four'], 'mouth', 'one'), (['five', 'ten'], 'fingers', 'ten')]
for opts, _, a in E6_B: assert opts.count(a) == 1

E7_FIG = [('grandfather', 3), ('grandmother', 5), ('father', 1), ('mother', 6), ('girl', None), ('brother', 2), ('sister', 4)]
E7_SENT = ['mother', 'grandfather', 'brother', 'sister', 'father', 'grandmother']
E7_ANS = {k: n for k, n in E7_FIG if n}
assert sorted(E7_ANS.values()) == list(range(1, 7)) and sorted(E7_SENT) == sorted(E7_ANS)

E8_PICS = [('kaos', 'T-shirt'), ('topi_bundar', 'hat'), ('gaun', 'dress'), ('kaus_kaki', 'socks'), ('sepatu', 'shoes'), ('jaket', 'jacket')]
E8_SENT = [('The dress is pink.', 'gaun', 'pink'), ('The T-shirt is red.', 'kaos', 'red'), ('The socks are green.', 'kaus_kaki', 'green'),
           ('The hat is yellow.', 'topi_bundar', 'yellow'), ('The jacket is blue.', 'jaket', 'blue'), ('The shoes are brown.', 'sepatu', 'brown')]
assert sorted(p for _, p, _ in E8_SENT) == sorted(p for p, _ in E8_PICS)
for s_, p, col in E8_SENT: assert dict(E8_PICS)[p] in s_ and col in s_

E9_A = [('tas', 'bag', ['bag', 'book']), ('pensil', 'pencil', ['ruler', 'pencil']), ('buku', 'book', ['book', 'table']),
        ('penggaris', 'ruler', ['chair', 'ruler']), ('kursi', 'chair', ['chair', 'bag']), ('meja_polos', 'table', ['pencil', 'table'])]
for _, w, opts in E9_A: assert opts.count(w) == 1
E9_COUNT = [('pensil', 'pencils', 5), ('buku', 'books', 3), ('penggaris', 'rulers', 4), ('tas', 'bags', 2)]

E10_ITEMS = [('pintu', 'door'), ('jendela', 'window'), ('jam_dinding', 'clock'), ('tempat_tidur', 'bed'),
             ('meja_polos', 'table'), ('lampu', 'lamp'), ('kursi', 'chair'), ('cangkir', 'cup')]
E10_NUM = {'door': 4, 'window': 1, 'clock': 7, 'bed': 3, 'table': 8, 'lamp': 2, 'chair': 6, 'cup': 5}
assert sorted(E10_NUM.values()) == list(range(1, 9))
E10_BANK = ['lamp', 'cup', 'door', 'bed', 'clock', 'window', 'table', 'chair']
assert sorted(E10_BANK) == sorted(E10_NUM)
E10_B = [('sendok', 'spoon', 'onpos'), ('piring', 'plate', 'tapel'), ('sofa', 'sofa', 'afos'), ('cermin', 'mirror', 'rorimr')]
for _, w, sc in E10_B: assert sorted(w) == sorted(sc) and w != sc


# ================================================================ isi lembar
def p_e1(c, sh, y, ybot):
    y = instr(c, y, 'Baca percakapan bersama. Ucapkan dengan suara keras.')
    top = y
    hfig = 150
    person(c, M + 46, y - hfig - 4, hfig, 'girl', wave=True)
    person(c, W - M - 46, y - hfig - 4, hfig, 'boy')
    text(c, M + 46, y - hfig - 18, 'Sari', 11, 'CB', MUTED, 'c'); text(c, W - M - 46, y - hfig - 18, 'Dimas', 11, 'CB', MUTED, 'c')
    bw = CW - 200
    yy = bubble(c, M + 100, y - 6, bw, 'Hello! My name is Sari. What is your name?', M + 72, y - 50, T()['tint'])
    yy = bubble(c, M + 100, yy - 14, bw, 'Hi! My name is Dimas. Nice to meet you!', W - M - 72, yy - 70, Color(0.95, 0.97, 1.0))
    yy = bubble(c, M + 100, yy - 14, bw, 'Nice to meet you too!', M + 72, yy - 40, T()['tint'])
    y = min(yy, top - hfig - 24) - 10
    y = instr(c, y, 'Tarik garis dari ucapan bahasa Inggris ke artinya.')
    rh = 35; cw = 190
    for i in range(6):
        cy = y - rh / 2 - i * rh
        chip(c, M + 10, cy, E1_PAIRS[i][0], 15, w=cw, color=WORD); dot(c, M + 10 + cw + 12, cy)
        chip(c, W - M - 10 - cw, cy, E1_PAIRS[E1_RIGHT[i]][1], 14, w=cw, fill=white, font='C'); dot(c, W - M - 10 - cw - 12, cy)
    y -= 6 * rh + 8
    y = instr(c, y, 'Giliranmu! Lengkapi dengan nama dan umurmu.')
    gap = (y - ybot) / 2
    for k, (a, x1, b) in enumerate([('Hello! My name is', 200, '.'), ('I am', 70, 'years old.')]):
        by = y - gap * 0.62 - k * gap * 0.85
        text(c, M + 14, by, a, 17, 'CB', WORD)
        x0 = M + 14 + sw(a, 17) + 8
        write_line(c, x0, x0 + x1, by - 2)
        text(c, x0 + x1 + 6, by, b, 17, 'CB', WORD)


def p_e2(c, sh, y, ybot):
    y = instr(c, y, 'Hitung gambarnya. Lingkari kata bilangan yang benar.')
    gap = 12; bw = (CW - gap) / 2; bh = 96
    for i, (nm, n, opts) in enumerate(E2_A):
        r, q = divmod(i, 2)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T()['mid'])
        D.pic_group(c, nm, n, x + 20, yt - 58, bw - 40, 52, maxcols=5, smax=28)
        for k, o in enumerate(opts):
            word_opt(c, x + bw / 2 + (k - 1) * 76, yt - bh + 21, o, 15)
    y -= 3 * (bh + gap) + 2
    y = instr(c, y, 'Baca kata bilangannya. Tulis angkanya di kotak.')
    gap = 10; bw = (CW - 4 * gap) / 5; bh = (y - ybot - gap - 4) / 2
    bh = min(bh, 96)
    for i, n in enumerate(E2_B):
        r, q = divmod(i, 5)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, T()['tint'], T()['mid'])
        text(c, x + bw / 2, yt - 26, NUM[n], 16, 'CB', WORD, 'c')
        answer_box(c, x + bw / 2 - 25, yt - bh + 10, 50, bh - 50)


def crayon(c, x, cy, w, col):
    h = 18
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1)
    c.setFillColor(col)
    p = c.beginPath(); p.moveTo(x + w - 14, cy + h / 2); p.lineTo(x + w, cy + 2); p.lineTo(x + w, cy - 2); p.lineTo(x + w - 14, cy - h / 2); p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.roundRect(x, cy - h / 2, w - 14, h, 3, stroke=1, fill=1)
    c.setStrokeColor(white if col != WHITEC else LINE); c.setLineWidth(1.4)
    for k in (0.2, 0.75): c.line(x + (w - 14) * k, cy - h / 2 + 2, x + (w - 14) * k, cy + h / 2 - 2)
    c.restoreState()


def p_e3(c, sh, y, ybot):
    y = instr(c, y, 'Baca kata warna bersama. Tunjuk krayon yang warnanya sama.')
    gap = 10; bw = (CW - 4 * gap) / 5; bh = 62
    for i, (w, col) in enumerate(COLORS):
        r, q = divmod(i, 5)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T()['mid'])
        crayon(c, x + 14, yt - 20, bw - 28, col)
        text(c, x + bw / 2, yt - bh + 12, w, 17, 'CB', WORD, 'c')
    y -= 2 * (bh + gap) + 2
    y = instr(c, y, 'Baca kata di bawah gambar. Warnai gambar dengan warna itu.')
    gap = 12; bw = (CW - 3 * gap) / 4; bh = (y - ybot - gap - 4) / 2
    for i, (nm, w) in enumerate(E3_B):
        r, q = divmod(i, 4)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T()['mid'])
        ps = min(bw - 30, bh - 60)
        with outline(c):
            art(c, nm, x + bw / 2, yt - 14 - ps / 2, ps)
        c.setFillColor(T()['tint']); c.roundRect(x + 10, yt - bh + 8, bw - 20, 30, 7, stroke=0, fill=1)
        text(c, x + bw / 2, yt - bh + 17, w, 18, 'CB', INK, 'c')


def p_e4(c, sh, y, ybot):
    y = instr(c, y, 'Tarik garis dari gambar buah ke namanya.')
    rh = 44; cw = 170
    for i in range(6):
        cy = y - rh / 2 - i * rh
        card(c, M + 60, cy - rh / 2 + 4, 70, rh - 8)
        art(c, E4_A[i][0], M + 95, cy, rh - 12)
        dot(c, M + 146, cy)
        chip(c, W - M - 30 - cw, cy, E4_A[E4_RIGHT[i]][1], 16, w=cw, color=WORD); dot(c, W - M - 30 - cw - 14, cy)
    y -= 6 * rh + 8
    y = instr(c, y, 'Ada satu huruf yang hilang. Lingkari huruf yang benar, lalu tulis di kotak.')
    gap = 10; bw = (CW - gap) / 2; bh = (y - ybot - 2 * gap - 4) / 3
    for i, (nm, w, mi, opts) in enumerate(E4_B):
        r, q = divmod(i, 2)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T()['mid'])
        ps = min(62, bh - 14)
        art(c, nm, x + 12 + ps / 2, yt - bh / 2, ps)
        size = 21; bxw = 22
        rx = x + 24 + ps; rw = x + bw - rx
        tw = sum(sw(ch, size) + 2 for k, ch in enumerate(w) if k != mi) + bxw + 4
        xx = rx + rw / 2 - tw / 2; base = yt - bh / 2 + 6
        for k, ch in enumerate(w):
            if k == mi:
                c.setStrokeColor(T()['main']); c.setLineWidth(1.4); c.setFillColor(T()['tint'])
                c.roundRect(xx + 1, base - 5, bxw, 26, 4, stroke=1, fill=1); xx += bxw + 4
            else:
                text(c, xx, base, ch, size, 'CB', WORD); xx += sw(ch, size) + 2
        for k, o in enumerate(opts):
            circle_opt(c, rx + rw / 2 + (k - 1) * 44, yt - bh / 2 - 20, o, 14, 17)


def p_e5(c, sh, y, ybot):
    y = instr(c, y, 'Tulis nama hewan di bawah gambarnya. Pilih dari kotak kata.')
    y = word_bank(c, y, E5_BANK)
    gap = 10; bw = (CW - 5 * gap) / 6; bh = 108
    for i, (nm, w) in enumerate(E5_A):
        x = M + i * (bw + gap)
        card(c, x, y - bh, bw, bh, white, T()['mid'])
        art(c, nm, x + bw / 2, y - 42, 58)
        write_line(c, x + 8, x + bw - 8, y - bh + 14)
    y -= bh + 12
    y = instr(c, y, 'Cari 8 nama hewan di kotak huruf, lalu lingkari. Kata tersusun mendatar (dari kiri ke kanan) atau menurun (dari atas ke bawah).')
    n = len(E5_GRID)
    cell = min(34, (y - ybot - 14) / n)
    gx = M + 6; gy = y - 4
    c.setFillColor(white); c.setStrokeColor(T()['main']); c.setLineWidth(1.6)
    c.roundRect(gx - 6, gy - n * cell - 6, n * cell + 12, n * cell + 12, 8, stroke=1, fill=1)
    c.setStrokeColor(LINE); c.setLineWidth(0.5)
    for k in range(1, n):
        c.line(gx + k * cell, gy, gx + k * cell, gy - n * cell); c.line(gx, gy - k * cell, gx + n * cell, gy - k * cell)
    for a in range(n):
        for b in range(n):
            text(c, gx + b * cell + cell / 2, gy - a * cell - cell / 2 - 6, E5_GRID[a][b], 17, 'CB', INK, 'c')
    lx = gx + n * cell + 26
    lw_ = W - M - lx
    rh = (n * cell + 12) / 8
    for i, w in enumerate(E5_WORDS):
        xx = lx + 10; cy = gy + 6 - rh / 2 - i * rh
        art(c, E5_PICS[w], xx + 18, cy, min(34, rh - 2))
        D.tick_box(c, xx + 48, cy - 8)
        text(c, xx + 74, cy - 6, w, 17, 'CB', WORD)


def p_e6(c, sh, y, ybot):
    y = instr(c, y, 'Tulis nama bagian tubuh di kotak. Pilih dari kotak kata.')
    y = word_bank(c, y, E6_BANK)
    fh = 300
    pts = body_child(c, W / 2, y - fh - 4, fh)
    left = ['hair', 'eye', 'mouth', 'hand', 'leg']
    right = ['ear', 'nose', 'arm', 'foot']
    bxw, bxh = 112, 30
    def label(k, side, i, n):
        px, py = pts[k]
        by = y - 20 - i * (fh - 30) / (n - 1)
        bx = M + 4 if side < 0 else W - M - 4 - bxw
        ex = bx + bxw if side < 0 else bx
        c.saveState(); c.setStrokeColor(T()['main']); c.setLineWidth(1.2)
        c.line(ex, by, px, py); c.restoreState()
        c.setFillColor(T()['main']); c.circle(px, py, 3.2, stroke=0, fill=1)
        c.setFillColor(white); c.setStrokeColor(T()['main']); c.setLineWidth(1.4)
        c.roundRect(bx, by - bxh / 2, bxw, bxh, 6, stroke=1, fill=1)
    for i, k in enumerate(left): label(k, -1, i, len(left))
    for i, k in enumerate(right): label(k, 1, i + 0.5, len(right) + 1)
    y -= fh + 14
    y = instr(c, y, 'Baca kalimatnya. Lingkari kata yang benar.')
    rh = (y - ybot - 4) / len(E6_B)
    for i, (opts, noun, ans) in enumerate(E6_B):
        cy = y - rh / 2 - i * rh
        num_badge(c, M + 14, cy, i + 1)
        x = M + 36
        text(c, x, cy - 6, 'I have', 18, 'CB', WORD); x += sw('I have', 18) + 14
        for o in opts:
            w = word_opt(c, x + (sw(o, 17) + 16) / 2, cy, o, 17); x += w + 6
            if o != opts[-1]:
                text(c, x, cy - 6, '/', 18, 'CB', MUTED); x += 14
        text(c, x + 8, cy - 6, noun + '.', 18, 'CB', WORD)


def p_e7(c, sh, y, ybot):
    y = instr(c, y, 'Ini keluarga Rina. Baca kalimat Rina, lalu tulis nomor gambar yang cocok.')
    fh = 150
    n = len(E7_FIG); step = CW / n
    base = y - fh - 8
    c.setFillColor(T()['tint']); c.roundRect(M, base - 26, CW, fh + 34, 10, stroke=0, fill=1)
    for i, (k, num) in enumerate(E7_FIG):
        x = M + step * (i + 0.5)
        person(c, x, base, fh, k)
        if num:
            num_badge(c, x, base - 13, num, 11)
        else:
            text(c, x, base - 18, 'Rina', 12, 'CB', T()['main'], 'c')
    y = base - 26 - 12
    gap = 12; bw = (CW - gap) / 2
    rh = 44
    for i, k in enumerate(E7_SENT):
        r, q = divmod(i, 2)
        x = M + q * (bw + gap); cy = y - rh / 2 - r * rh
        text(c, x + 6, cy - 6, 'This is my ' + k + '.', 17, 'CB', WORD)
        answer_box(c, x + bw - 46, cy - 17, 36, 34)
    y -= 3 * rh + 8
    y = instr(c, y, 'Gambar keluargamu di kotak. Lalu lengkapi kalimatnya.')
    bh = y - ybot - 64
    c.setFillColor(white); c.setStrokeColor(T()['mid']); c.setLineWidth(1.4); c.setDash(6, 4)
    c.roundRect(M, y - bh, CW, bh, 10, stroke=1, fill=1); c.setDash()
    text(c, M + 12, y - 20, 'This is my family.', 14, 'CB', MUTED)
    by = y - bh - 30
    a = 'There are'; text(c, M + 6, by, a, 17, 'CB', WORD)
    x0 = M + 6 + sw(a, 17) + 8; write_line(c, x0, x0 + 60, by - 2)
    text(c, x0 + 66, by, 'people in my family.', 17, 'CB', WORD)
    text(c, M + 6, by - 26, 'I love my family.', 17, 'CB', WORD)


def p_e8(c, sh, y, ybot):
    y = instr(c, y, 'Baca kalimatnya. Warnai pakaian sesuai kalimat.')
    gap = 12; bw = (CW - 2 * gap) / 3; bh = 112
    for i, (nm, w) in enumerate(E8_PICS):
        r, q = divmod(i, 3)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T()['mid'])
        with outline(c):
            art(c, nm, x + bw / 2, yt - bh / 2, 90)
    y -= 2 * (bh + gap) + 2
    gap2 = 12; cw2 = (CW - gap2) / 2; rh = 30
    for i, (s_, _, _) in enumerate(E8_SENT):
        r, q = divmod(i, 2)
        x = M + q * (cw2 + gap2); cy = y - rh / 2 - r * rh
        D.tick_box(c, x + 4, cy - 8)
        text(c, x + 28, cy - 6, s_, 17, 'CB', WORD)
    y -= 3 * rh + 10
    y = instr(c, y, 'Tebalkan katanya, lalu tulis sekali lagi di garis.')
    words = [w for _, w in E8_PICS]
    rh = (y - ybot - 4) / 3
    for i, (nm, w) in enumerate(E8_PICS):
        r, q = divmod(i, 2)
        x = M + q * (cw2 + gap2); cy = y - rh / 2 - r * rh
        art(c, nm, x + 22, cy, 38)
        tw = trace_word(c, x + 52, cy - 10, w, 30)
        write_line(c, x + 52 + tw + 10, x + cw2 - 4, cy - 10)


def p_e9(c, sh, y, ybot):
    y = instr(c, y, 'Apa ini? Baca, lalu lingkari kata yang benar.')
    gap = 12; bw = (CW - 2 * gap) / 3; bh = 108
    for i, (nm, w, opts) in enumerate(E9_A):
        r, q = divmod(i, 3)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T()['mid'])
        art(c, nm, x + bw / 2, yt - 36, 52)
        text(c, x + 12, yt - bh + 18, 'It is a', 15, 'CB', WORD)
        xx = x + 12 + sw('It is a', 15) + 8
        for o in opts:
            ww = word_opt(c, xx + (sw(o, 15) + 16) / 2, yt - bh + 23, o, 15); xx += ww + 6
    y -= 2 * (bh + gap) + 2
    y = instr(c, y, 'Hitung benda di meja. Jawab dengan menulis angkanya.')
    sw_ = 300; shh = y - ybot - 6
    c.setFillColor(Color(0.96, 0.90, 0.80)); c.setStrokeColor(Color(0.75, 0.58, 0.38)); c.setLineWidth(2)
    c.roundRect(M, y - shh, sw_, shh, 12, stroke=1, fill=1)
    items = [nm for nm, _, k in E9_COUNT for _ in range(k)]
    rnd = random.Random(5)
    cols, rows = 4, 4
    cells = [(a, b) for a in range(rows) for b in range(cols)]
    rnd.shuffle(cells)
    cwid, chei = (sw_ - 20) / cols, (shh - 20) / rows
    for nm, (a, b) in zip(items, cells):
        cx = M + 10 + (b + 0.5) * cwid + rnd.uniform(-6, 6)
        cy = y - 10 - (a + 0.5) * chei + rnd.uniform(-5, 5)
        art(c, nm, cx, cy, min(cwid, chei) * 0.82)
    qx = M + sw_ + 18
    rh = shh / 4
    for i, (_, pl, n) in enumerate(E9_COUNT):
        cy = y - rh / 2 - i * rh
        text(c, qx, cy + 4, 'How many ' + pl + '?', 16, 'CB', WORD)
        art(c, E9_COUNT[i][0], qx + 18, cy - 24, 30)
        answer_box(c, W - M - 58, cy - 34, 54, 34)


def room_scene(c, x0, ytop, w, h):
    c.saveState()
    floor = 44
    c.setFillColor(Color(0.99, 0.95, 0.86)); c.setStrokeColor(LINE); c.setLineWidth(1)
    c.roundRect(x0, ytop - h, w, h, 10, stroke=1, fill=1)
    c.setFillColor(Color(0.88, 0.76, 0.58)); c.rect(x0 + 1, ytop - h + 1, w - 2, floor, stroke=0, fill=1)
    c.restoreState()
    fy = ytop - h + floor  # garis lantai
    pos = {}
    def put(nm, word, cx, cy, s, bx, by):
        art(c, nm, cx, cy, s); pos[word] = (bx, by)
    put('pintu', 'door', x0 + 50, fy + 60, 128, x0 + 50, fy + 136)
    put('jendela', 'window', x0 + 190, ytop - 62, 92, x0 + 132, ytop - 26)
    put('jam_dinding', 'clock', x0 + 300, ytop - 46, 48, x0 + 336, ytop - 30)
    put('meja_polos', 'table', x0 + 175, fy + 34, 90, x0 + 118, fy + 30)
    put('lampu', 'lamp', x0 + 205, fy + 76, 46, x0 + 237, fy + 92)
    put('cangkir', 'cup', x0 + 150, fy + 66, 28, x0 + 128, fy + 84)
    put('kursi', 'chair', x0 + 285, fy + 36, 78, x0 + 315, fy + 66)
    put('tempat_tidur', 'bed', x0 + w - 85, fy + 36, 140, x0 + w - 85, fy + 88)
    for word, (bx, by) in pos.items():
        num_badge(c, bx, by, E10_NUM[word], 11)


def p_e10(c, sh, y, ybot):
    y = instr(c, y, 'Lihat gambar kamar. Tulis nama benda sesuai nomornya. Pilih dari kotak kata.')
    y = word_bank(c, y, E10_BANK)
    sh_ = 200
    room_scene(c, M, y, CW, sh_)
    y -= sh_ + 10
    gap = 10; bw = (CW - 3 * gap) / 4; rh = 34
    for i in range(8):
        r, q = divmod(i, 4)
        x = M + q * (bw + gap); cy = y - rh / 2 - r * rh
        num_badge(c, x + 12, cy, i + 1, 10)
        write_line(c, x + 28, x + bw - 4, cy - 8)
    y -= 2 * rh + 10
    y = instr(c, y, 'Susun hurufnya menjadi kata yang benar. Lihat gambarnya sebagai petunjuk.')
    gap = 12; bw = (CW - gap) / 2; bh = (y - ybot - gap - 4) / 2
    for i, (nm, w, sc) in enumerate(E10_B):
        r, q = divmod(i, 2)
        x = M + q * (bw + gap); yt = y - r * (bh + gap)
        card(c, x, yt - bh, bw, bh, white, T()['mid'])
        ps = min(56, bh - 20)
        art(c, nm, x + 12 + ps / 2, yt - bh / 2, ps)
        xx = x + 26 + ps
        for ch in sc:
            c.setFillColor(T()['tint']); c.setStrokeColor(T()['main']); c.setLineWidth(1.2)
            c.roundRect(xx, yt - bh / 2 + 6, 24, 28, 5, stroke=1, fill=1)
            text(c, xx + 12, yt - bh / 2 + 14, ch, 17, 'CB', WORD, 'c'); xx += 27
        write_line(c, x + 26 + ps, x + bw - 14, yt - bh / 2 - 22)


# ================================================================ data lembar
SUB = ' \u00b7 kelas 1-3 SD'
SHEETS = [
 dict(code='E1', kind='KELAS 1', title='Hello!', sub='Salam dan memperkenalkan diri' + SUB, fn=p_e1,
      tips='Peragakan percakapannya bergantian: Anda jadi Sari, anak jadi Dimas, lalu bertukar. Bagian akhir boleh diucapkan dulu sebelum ditulis. Kalau ragu cara mengucapkan, dengarkan contoh pengucapan di kamus daring.',
      kunci='Hello = Halo, Good morning = Selamat pagi, Thank you = Terima kasih, You\u2019re welcome = Sama-sama, Sorry = Maaf, Goodbye = Sampai jumpa. Bagian akhir: jawaban anak sendiri, misalnya "Hello! My name is Rafi." dan "I am 7 years old."',
      amati='Anak bisa menyapa, menyebut nama, dan umurnya dalam bahasa Inggris tanpa melihat lembar.'),
 dict(code='E2', kind='KELAS 1', title='Numbers 1-20', sub='Kata bilangan satu sampai dua puluh' + SUB, fn=p_e2,
      tips='Hitung gambarnya bersama dalam bahasa Inggris: one, two, three, dan seterusnya. Untuk 13 sampai 19, akhiran -teen artinya "belasan". Perhatikan twelve dan twenty yang sering tertukar.',
      kunci='Hitung: 3 apel three, 5 bola five, 8 bintang eight, 4 balon four, 6 ikan six, 10 bunga ten. Tulis: fourteen 14, eleven 11, twenty 20, sixteen 16, twelve 12, nineteen 19, thirteen 13, seventeen 17, fifteen 15, eighteen 18.',
      amati='Anak membilang 1 sampai 20 dalam bahasa Inggris dan membaca kata bilangannya.'),
 dict(code='E3', kind='KELAS 1', title='Warna-warni', sub='Sepuluh kata warna' + SUB, fn=p_e3,
      tips='Siapkan krayon. Sebut warnanya dalam bahasa Inggris sambil menunjuk benda di sekitar rumah. Di bagian kedua, anak harus membaca kata warnanya dulu, karena gambarnya belum berwarna.',
      kunci='Bagian atas hanya untuk dibaca. Warnai: apel red (merah), pisang yellow (kuning), daun green (hijau), ember blue (biru), ikan orange (oranye), balon purple (ungu), bunga pink (merah muda), roti brown (cokelat).',
      amati='Anak memilih krayon yang benar hanya dengan membaca kata warna.'),
 dict(code='E4', kind='KELAS 1', title='Fruits and Vegetables', sub='Buah dan sayur' + SUB, fn=p_e4,
      tips='Kata orange bisa berarti jeruk atau warna oranye. Grapes memakai s karena satu tandan berisi banyak buah anggur. Di bagian kedua, minta anak mengeja kata lengkapnya setelah menulis huruf yang hilang.',
      kunci='Garis: apel apple, pisang banana, jeruk orange, anggur grapes, semangka watermelon, nanas pineapple. Huruf hilang: carrot (o), corn (r), potato (t), tomato (m), pumpkin (k), onion (n).',
      amati='Anak menyebut nama 6 buah dan 6 sayur, dan mengeja kata pendek seperti corn.'),
 dict(code='E5', kind='KELAS 2', title='Animals', sub='Nama hewan di sekitar kita' + SUB, fn=p_e5,
      tips='Tirukan suara hewannya supaya lebih seru. Di kotak huruf, ajak anak mencari huruf pertama dulu (misalnya C untuk CAT), lalu periksa huruf berikutnya ke kanan atau ke bawah. Centang kata yang sudah ketemu.',
      kunci='Tulis: kucing cat, sapi cow, burung bird, anjing dog, bebek duck, kelinci rabbit. Kotak huruf: lihat gambar kunci di halaman ini.',
      amati='Anak menulis nama hewan dengan ejaan benar dan menemukan 8 kata di kotak huruf.'),
 dict(code='E6', kind='KELAS 2', title='My Body', sub='Anggota tubuh' + SUB, fn=p_e6,
      tips='Mainkan "Touch your nose!": Anda menyebut bagian tubuh, anak menyentuhnya. Kata eye, ear, hand, leg, dan foot di sini bentuk satu. Untuk dua atau lebih: eyes, ears, hands, legs, dan feet (bukan foots).',
      kunci='Kotak kiri dari atas: hair, eye, mouth, hand, leg. Kotak kanan dari atas: ear, nose, arm, foot. Kalimat: two eyes, one nose, two ears, one mouth, ten fingers.',
      amati='Anak menunjuk bagian tubuh yang Anda sebut dalam bahasa Inggris.'),
 dict(code='E7', kind='KELAS 2', title='My Family', sub='Anggota keluarga' + SUB, fn=p_e7,
      tips='Brother dan sister dipakai untuk kakak maupun adik. Saat anak menggambar keluarganya, minta ia menunjuk tiap orang sambil berkata "This is my ...". Hitung bersama berapa orang di gambarnya.',
      kunci='mother 6, grandfather 3, brother 2, sister 4, father 1, grandmother 5. Bagian gambar dan jumlah anggota keluarga: jawaban anak sendiri.',
      amati='Anak memperkenalkan anggota keluarganya dengan kalimat "This is my ...".'),
 dict(code='E8', kind='KELAS 3', title='Clothes', sub='Pakaian sehari-hari' + SUB, fn=p_e8,
      tips='Anak perlu membaca nama pakaian dan warnanya. Centang kalimat yang sudah dikerjakan. Socks dan shoes memakai are karena jumlahnya sepasang (lebih dari satu).',
      kunci='Warnai: T-shirt merah (red), hat kuning (yellow), dress merah muda (pink), socks hijau (green), shoes cokelat (brown), jacket biru (blue). Tebalkan dan tulis: T-shirt, hat, dress, socks, shoes, jacket.',
      amati='Anak membaca kalimat pendek "The hat is yellow." dan mengerjakannya tanpa dibantu.'),
 dict(code='E9', kind='KELAS 3', title='At School', sub='Benda di sekolah' + SUB, fn=p_e9,
      tips='Bacakan pertanyaan "How many pencils?" dan biarkan anak menjawab dengan kalimat "Five pencils." sebelum menulis angkanya. Benda yang lebih dari satu biasanya diberi akhiran s: pencil menjadi pencils.',
      kunci='Lingkari: bag, pencil, book, ruler, chair, table. Hitung: pencils 5, books 3, rulers 4, bags 2.',
      amati='Anak menjawab pertanyaan How many dengan angka yang benar dan menyebut nama bendanya.'),
 dict(code='E10', kind='KELAS 3', title='At Home', sub='Benda di rumah' + SUB, fn=p_e10,
      tips='Setelah selesai, ajak anak berkeliling rumah dan menyebut benda yang ia lihat dalam bahasa Inggris. Untuk menyusun huruf, sebut dulu nama gambarnya dalam bahasa Inggris, lalu cari huruf pertamanya.',
      kunci='1 window, 2 lamp, 3 bed, 4 door, 5 cup, 6 chair, 7 clock, 8 table. Susun huruf: spoon, plate, sofa, mirror.',
      amati='Anak menulis 8 nama benda di rumah dan menyusun huruf menjadi kata.'),
]


def build_sheet(c, sh):
    y = header(c, sh)
    ybot = tips_box(c, sh) + 10
    sh['fn'](c, sh, y, ybot)
    footer(c, sh['code'] + ' \u00b7 ' + sh['title'])


# ================================================================ sampul, kunci, daftar kata, bintang
GLOSS = [
 ('Hello!', 'Hello halo \u00b7 Good morning selamat pagi \u00b7 Thank you terima kasih \u00b7 You\u2019re welcome sama-sama \u00b7 Sorry maaf \u00b7 Goodbye sampai jumpa \u00b7 name nama \u00b7 years old tahun (umur) \u00b7 Nice to meet you senang berkenalan denganmu'),
 ('Numbers', 'one 1 \u00b7 two 2 \u00b7 three 3 \u00b7 four 4 \u00b7 five 5 \u00b7 six 6 \u00b7 seven 7 \u00b7 eight 8 \u00b7 nine 9 \u00b7 ten 10 \u00b7 eleven 11 \u00b7 twelve 12 \u00b7 thirteen 13 \u00b7 fourteen 14 \u00b7 fifteen 15 \u00b7 sixteen 16 \u00b7 seventeen 17 \u00b7 eighteen 18 \u00b7 nineteen 19 \u00b7 twenty 20'),
 ('Warna', 'red merah \u00b7 blue biru \u00b7 yellow kuning \u00b7 green hijau \u00b7 orange oranye \u00b7 purple ungu \u00b7 pink merah muda \u00b7 brown cokelat \u00b7 black hitam \u00b7 white putih'),
 ('Fruits and vegetables', 'apple apel \u00b7 banana pisang \u00b7 orange jeruk \u00b7 grapes buah anggur \u00b7 watermelon semangka \u00b7 pineapple nanas \u00b7 carrot wortel \u00b7 corn jagung \u00b7 potato kentang \u00b7 tomato tomat \u00b7 pumpkin labu \u00b7 onion bawang bombai'),
 ('Animals', 'cat kucing \u00b7 dog anjing \u00b7 rabbit kelinci \u00b7 cow sapi \u00b7 bird burung \u00b7 duck bebek \u00b7 fish ikan \u00b7 bee lebah \u00b7 snake ular'),
 ('My body', 'hair rambut \u00b7 eye mata \u00b7 ear telinga \u00b7 nose hidung \u00b7 mouth mulut \u00b7 arm lengan \u00b7 hand tangan \u00b7 leg tungkai (kaki dari paha ke pergelangan) \u00b7 foot kaki bagian bawah (telapak dan jari kaki) \u00b7 finger jari tangan'),
 ('My family', 'family keluarga \u00b7 father ayah \u00b7 mother ibu \u00b7 grandfather kakek \u00b7 grandmother nenek \u00b7 brother saudara laki-laki (kakak atau adik) \u00b7 sister saudara perempuan (kakak atau adik)'),
 ('Clothes', 'T-shirt kaus \u00b7 hat topi \u00b7 dress gaun \u00b7 socks kaus kaki \u00b7 shoes sepatu \u00b7 jacket jaket'),
 ('At school', 'bag tas \u00b7 pencil pensil \u00b7 book buku \u00b7 ruler penggaris \u00b7 chair kursi \u00b7 table meja'),
 ('At home', 'door pintu \u00b7 window jendela \u00b7 clock jam dinding \u00b7 bed tempat tidur \u00b7 lamp lampu \u00b7 cup cangkir \u00b7 spoon sendok \u00b7 plate piring \u00b7 sofa sofa \u00b7 mirror cermin'),
]


def build_cover(c):
    D.T = THEMES['KELAS 2']
    band = 310
    c.setFillColor(Color(0.93, 0.97, 1.0)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    for k, key in enumerate(THEMES):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / 3, H - band - 9, W / 3, 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', THEMES['KELAS 2']['main'])
    text(c, M + 4, H - 116, 'Kosakata Bahasa Inggris', 42, 'CB')
    text(c, M + 4, H - 150, 'Hello, numbers, warna, hewan, tubuh, keluarga, dan benda sehari-hari', 15.5, 'C', INK)
    text(c, M + 4, H - 178, '10 lembar bergambar  \u00b7  kelas 1-3 SD  \u00b7  kunci dan daftar kata', 14, 'CB', MUTED)
    person(c, W - M - 115, H - 292, 125, 'girl', wave=True)
    person(c, W - M - 40, H - 292, 125, 'boy')
    D.T = THEMES['KELAS 1']
    bubble(c, W - M - 250, H - 196, 74, 'Hello!', W - M - 130, H - 222, THEMES['KELAS 1']['tint'])
    for (nm, x, s) in [('kucing', M + 40, 54), ('anjing', M + 108, 54), ('apel', M + 174, 48), ('jeruk', M + 236, 48),
                       ('kaos', M + 300, 52), ('tas', M + 362, 50)]:
        art(c, nm, x, H - 256, s)
    y = H - band - 40
    text(c, M, y, 'Isi seri', 15, 'CB'); y -= 12
    colx = [M, W / 2 + 6]
    for i, s in enumerate(SHEETS):
        th = THEMES[s['kind']]
        cx = colx[0 if i < 5 else 1]; yy = y - 22 - (i % 5) * 42
        c.setFillColor(th['main']); c.roundRect(cx, yy - 12, 42, 28, 6, stroke=0, fill=1)
        text(c, cx + 21, yy - 4, s['code'], 13, 'CB', white, 'c')
        text(c, cx + 52, yy + 3, s['title'], 12.5, 'CB')
        text(c, cx + 52, yy - 10, s['sub'].split(' \u00b7 ')[0] + ' \u00b7 ' + s['kind'].capitalize(), 9.5, 'C', th['main'])
    y = y - 22 - 5 * 42 + 4
    st = sty(11, 14.5)
    bh = 100
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, CW, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, CW - 28, sty(13))
    para(c, '1. Satu lembar sekali duduk, cukup 15-20 menit. Urutan E1 sampai E10 makin lama makin menantang.<br/>'
            '2. Bacakan perintah di kotak <b>Ayo!</b>, lalu ucapkan kata bahasa Inggrisnya bersama anak.<br/>'
            '3. Siapkan pensil dan krayon. Lembar E3 dan E8 perlu diwarnai.<br/>'
            '4. Kunci jawaban, daftar kata beserta artinya, dan lembar bintang ada di halaman akhir.',
         M + 14, y - 32, CW - 28, st)
    y -= bh + 12
    para(c, '<i>Lembar ini untuk anak yang baru mulai belajar bahasa Inggris. Kata-katanya dipilih yang ejaannya sama dalam bahasa Inggris Amerika dan Inggris (British), '
            'jadi cocok dipakai bersama buku sekolah mana pun. Perintah ditulis dalam bahasa Indonesia supaya anak bisa mengerjakan sendiri; kata bahasa Inggris dicetak biru. '
            'Kalau ragu cara mengucapkan sebuah kata, dengarkan contoh pengucapannya di kamus daring bersama anak.</i>', M, y, CW, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')


def mini_search(c, x, ytop, cell):
    n = len(E5_GRID)
    hl = set()
    for w, (d, r, q) in E5_PLACE.items():
        for i in range(len(w)): hl.add((r, q + i) if d == 'H' else (r + i, q))
    for a in range(n):
        for b in range(n):
            if (a, b) in hl:
                c.setFillColor(THEMES['KELAS 2']['mid']); c.rect(x + b * cell, ytop - (a + 1) * cell, cell, cell, stroke=0, fill=1)
            text(c, x + b * cell + cell / 2, ytop - a * cell - cell * 0.75, E5_GRID[a][b], cell * 0.62, 'CB', INK if (a, b) in hl else GRAY, 'c')
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.rect(x, ytop - n * cell, n * cell, n * cell, stroke=1, fill=0)


def build_kunci(c):
    D.T = THEMES['KELAS 2']
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN ORANG TUA', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Kunci dan Panduan Orang Tua', 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, dan tanda bahwa anak sudah bisa.', 11, 'C', MUTED)
    y = H - 100
    st = sty(10, 12.8)
    cell = 11.5
    for s in SHEETS:
        th = THEMES[s['kind']]
        wtxt = W - 2 * M - 62 - (cell * 9 + 12 if s['code'] == 'E5' else 0)
        body = f"<b>{s['title']}{'' if s['title'].endswith('!') else '.'}</b> <b>Kunci:</b> {s['kunci']}<br/><b>Sudah bisa jika:</b> {s['amati']}"
        h = para_h(body, wtxt, st)
        if s['code'] == 'E5':
            mini_search(c, W - M - cell * 9, y + 2, cell); h = max(h, cell * 9)
        c.setFillColor(th['main']); c.roundRect(M, y - 22, 44, 22, 5, stroke=0, fill=1)
        text(c, M + 22, y - 15.5, s['code'], 11.5, 'CB', white, 'c')
        para(c, body, M + 54, y + 1, wtxt, st)
        y -= max(h, 24) + 8
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(M + 54, y + 4, W - M, y + 4)
    if y < M + 24: print('KUNCI OVERFLOW', y, file=sys.stderr)
    footer(c, 'Kunci dan panduan')


def build_gloss(c):
    D.T = THEMES['KELAS 3']
    c.setFillColor(THEMES['KELAS 3']['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'DAFTAR KATA', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Daftar Kata dan Artinya', 23, 'CB')
    text(c, M, H - 82, 'Semua kata bahasa Inggris di seri ini. Tempel di dinding kamar atau bacakan sebelum tidur.', 11, 'C', MUTED)
    y = H - 104
    st = sty(11, 15)
    for i, (head, body) in enumerate(GLOSS):
        th = THEMES[SHEETS[i]['kind']]
        parts = body.split(' \u00b7 ')
        fmt = []
        for p in parts:
            # kata Inggris tebal biru, arti biasa
            words = p.split(' ')
            k = 1
            known = ['Good morning', 'Thank you', 'You\u2019re welcome', 'years old', 'Nice to meet you']
            for kw in known:
                if p.startswith(kw): k = len(kw.split(' '))
            if p.startswith('T-shirt'): k = 1
            fmt.append('<font color="#1a478c"><b>%s</b></font> %s' % (' '.join(words[:k]), ' '.join(words[k:])))
        html = ' \u00b7 '.join(fmt)
        h = para_h(html, CW - 150, st)
        c.setFillColor(th['tint']); c.roundRect(M, y - h - 10, CW, h + 14, 7, stroke=0, fill=1)
        c.setFillColor(th['main']); c.roundRect(M + 8, y - 22, 34, 20, 5, stroke=0, fill=1)
        text(c, M + 25, y - 16, SHEETS[i]['code'], 10.5, 'CB', white, 'c')
        para(c, '<b>%s</b>' % head, M + 48, y - 4, 92, sty(11.5, 13.5))
        para(c, html, M + 140, y - 3, CW - 150, st)
        y -= h + 20
    if y < M + 24: print('GLOSS OVERFLOW', y, file=sys.stderr)
    footer(c, 'Daftar kata')


def build_bintang(c):
    D.T = THEMES['KELAS 2']
    gold = Color(0.85, 0.65, 0.1)
    c.setFillColor(gold); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'LEMBAR BINTANG', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 66, 'My Stars', 30, 'CB')
    text(c, M, H - 86, 'Selesai satu lembar, warnai satu bintang besar.', 12, 'C', MUTED)
    text(c, M + 290, H - 66, 'Name', 12); c.setDash(1, 2); c.setStrokeColor(MUTED); c.line(M + 324, H - 68, W - M, H - 68); c.setDash()
    gap = 12; cw = (CW - 4 * gap) / 5; ch = 190
    y = H - 110
    for i, s in enumerate(SHEETS):
        r, q = divmod(i, 5)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        th = THEMES[s['kind']]
        c.setFillColor(white); c.setStrokeColor(th['mid']); c.setLineWidth(1.4); c.roundRect(x, yt - ch, cw, ch, 10, stroke=1, fill=1)
        c.setFillColor(th['main']); c.roundRect(x + cw / 2 - 22, yt - 30, 44, 22, 6, stroke=0, fill=1)
        text(c, x + cw / 2, yt - 23.5, s['code'], 12, 'CB', white, 'c')
        para(c, s['title'], x + 6, yt - 36, cw - 12, sty(11, 13, 'CB', INK, 1))
        c.setStrokeColor(gold); c.setLineWidth(1.6); c.setFillColor(white)
        pts = star_pts(x + cw / 2, yt - 112, 38, 16)
        p = c.beginPath(); p.moveTo(*pts[0])
        for qq in pts[1:]: p.lineTo(*qq)
        p.close(); c.drawPath(p, stroke=1, fill=1)
        text(c, x + 8, yt - ch + 14, 'Tgl', 9.5, 'C', MUTED)
        c.setDash(1, 2); c.setStrokeColor(MUTED); c.setLineWidth(0.6); c.line(x + 26, yt - ch + 12, x + cw - 8, yt - ch + 12); c.setDash()
    y = y - 2 * (ch + gap) - 6
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.roundRect(M, y - 70, CW, 70, 8, stroke=0, fill=1)
    D.icon(c, 'bintang', M + 40, y - 35, 46)
    para(c, '<b>Great job!</b> Kalau sepuluh bintang sudah berwarna, kamu sudah mengenal hampir 100 kata dan ungkapan bahasa Inggris. Lembar lain ada di deswara.id/worksheet.',
         M + 76, y - 18, CW - 92, sty(13, 17))
    y -= 86
    c.setFillColor(THEMES['KELAS 2']['tint']); c.setStrokeColor(THEMES['KELAS 2']['mid']); c.roundRect(M, y - 58, CW, 58, 7, stroke=1, fill=1)
    para(c, '<b>Punya bimbel atau kelas bahasa Inggris?</b> Catat kehadiran dan perkembangan anak, kirim laporan ke orang tua, dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.',
         M + 12, y - 10, CW - 24, sty(11, 14.5))
    footer(c, 'Lembar bintang')


def count_words():
    ws = set()
    for _, body in GLOSS:
        for p in body.split(' \u00b7 '):
            ws.add(p)
    return len(ws)


# ================================================================ main
def make(path, pages, title):
    c = canvas.Canvas(path, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in pages:
        p(c); c.showPage()
    c.save()


if __name__ == '__main__':
    out = sys.argv[1]
    assert 95 <= count_words() <= 100, count_words()
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci, build_gloss, build_bintang]
    make(os.path.join(out, 'Kosakata-Bahasa-Inggris-SD-lengkap.pdf'), pages, 'Kosakata Bahasa Inggris SD Kelas 1-3 - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-').replace('!', '')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - Kosakata Bahasa Inggris SD - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - Kosakata Bahasa Inggris SD - deswara.id')
    make(os.path.join(out, 'Daftar-Kata.pdf'), [build_gloss], 'Daftar Kata - Kosakata Bahasa Inggris SD - deswara.id')
    make(os.path.join(out, 'Lembar-Bintang.pdf'), [build_bintang], 'Lembar Bintang - Kosakata Bahasa Inggris SD - deswara.id')
    print('ok', count_words(), 'kata')
