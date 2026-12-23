# -*- coding: utf-8 -*-
# deswara.id/worksheet: Mengenal Emosi TK sampai kelas 1 SD (EM1-EM10).
# Mengenal enam perasaan (senang, sedih, marah, takut, kaget, malu), penyebab dan tanda di tubuh, cara menenangkan diri, dan peduli teman.
# Semua gambar dibuat sendiri dengan reportlab. Pakai: python3 gen.py <folder keluaran>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tk import *

K.series = 'MENGENAL EMOSI'
K.themes = {
 'MENGENAL':  dict(main=Color(0.55, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'MEMAHAMI':  dict(main=Color(0.22, 0.52, 0.84), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'MENENANGKAN': dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'PEDULI':    dict(main=Color(0.88, 0.36, 0.48), tint=Color(1.0, 0.93, 0.95), mid=Color(0.97, 0.74, 0.80)),
 'BERMAIN':   dict(main=Color(0.93, 0.55, 0.12), tint=Color(1.0, 0.95, 0.87), mid=Color(0.99, 0.80, 0.55)),
}
K.T = K.themes['MENGENAL']

def yes_no(c, x, cy, r=11):
    """dua lingkaran pilihan: centang hijau dan silang merah; kembali ke x akhir"""
    for k, col in enumerate([GREEN, RED]):
        cx = x + r + k * (2 * r + 10)
        c.saveState(); c.setStrokeColor(col); c.setLineWidth(1.4); c.setFillColor(white); c.circle(cx, cy, r, stroke=1, fill=1)
        c.setLineWidth(2.2); c.setLineCap(1)
        if k == 0: c.line(cx - 0.45 * r, cy, cx - 0.1 * r, cy - 0.4 * r); c.line(cx - 0.1 * r, cy - 0.4 * r, cx + 0.5 * r, cy + 0.45 * r)
        else: c.line(cx - 0.4 * r, cy - 0.4 * r, cx + 0.4 * r, cy + 0.4 * r); c.line(cx - 0.4 * r, cy + 0.4 * r, cx + 0.4 * r, cy - 0.4 * r)
        c.restoreState()
    return x + 4 * r + 10

# ================================================================ gambar kecil situasi
def pic_situasi(c, nm, cx, cy, s):
    u = s / 2
    if nm in ('balon', 'kado', 'bintang', 'bola', 'apel', 'kue', 'buku'):
        pic(c, nm, cx, cy, s); return
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.1)
    if nm == 'menara':
        cols = [RED, YELLOW, BLUE, GREEN]
        for k, (dx, dy, rot) in enumerate([(-0.55, -0.75, 0), (0.15, -0.75, 0), (0.75, -0.6, 25), (-0.2, -0.25, -15)]):
            c.saveState(); c.translate(cx + dx * u, cy + dy * u + 0.2 * u); c.rotate(rot)
            c.setFillColor(cols[k]); c.rect(-0.3 * u, -0.25 * u, 0.6 * u, 0.5 * u, stroke=1, fill=1); c.restoreState()
    elif nm == 'gelap':
        c.setFillColor(Color(0.20, 0.22, 0.38)); c.roundRect(cx - u, cy - 0.8 * u, 2 * u, 1.6 * u, 0.2 * u, stroke=1, fill=1)
        c.setFillColor(YELLOW); c.circle(cx + 0.35 * u, cy + 0.25 * u, 0.35 * u, stroke=0, fill=1)
        c.setFillColor(Color(0.20, 0.22, 0.38)); c.circle(cx + 0.5 * u, cy + 0.38 * u, 0.3 * u, stroke=0, fill=1)
        c.setFillColor(white)
        for a, b in [(-0.6, 0.4), (-0.2, 0.1), (-0.5, -0.3), (0.6, -0.45)]: c.circle(cx + a * u, cy + b * u, 0.05 * u, stroke=0, fill=1)
    elif nm == 'dor':
        star(c, cx, cy, 0.95 * u, YELLOW, ORANGE, 1.4)
        text(c, cx, cy - 0.12 * u, 'Dor!', 0.26 * s, 'CB', RED, 'c')
    elif nm == 'nada':
        c.setFillColor(INK)
        c.ellipse(cx - 0.75 * u, cy - 0.75 * u, cx - 0.2 * u, cy - 0.35 * u, stroke=0, fill=1)
        c.ellipse(cx + 0.2 * u, cy - 0.55 * u, cx + 0.75 * u, cy - 0.15 * u, stroke=0, fill=1)
        c.setLineWidth(s / 18); c.line(cx - 0.22 * u, cy - 0.55 * u, cx - 0.22 * u, cy + 0.75 * u); c.line(cx + 0.73 * u, cy - 0.35 * u, cx + 0.73 * u, cy + 0.95 * u)
        c.setLineWidth(s / 8); c.line(cx - 0.22 * u, cy + 0.7 * u, cx + 0.73 * u, cy + 0.9 * u)
    c.restoreState()

# ================================================================ EM1 Nama perasaan
EM1 = [('senang', ['senang', 'sedih']), ('sedih', ['marah', 'sedih']), ('marah', ['marah', 'malu']),
       ('takut', ['senang', 'takut']), ('kaget', ['kaget', 'sedih']), ('malu', ['takut', 'malu'])]

def p_em1(c, sh, y, ybot):
    y = sub(c, y, 'Lihat wajahnya. Lingkari nama perasaan yang cocok.', 1)
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3; ch = (y - ybot - gap - 14 - 118) / 2
    for i, (m, opts) in enumerate(EM1):
        r, q = divmod(i, 3)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, K.T['tint'], K.T['mid'])
        face(c, x + cw / 2, yt - (ch - 44) / 2 - 6, min(54, (ch - 60) / 2), m)
        for k, o in enumerate(opts):
            pill_c(c, x + cw / 2 + (k - 0.5) * 72, yt - ch + 22, o, 14, 64)
    y -= 2 * ch + gap + 14
    y = sub(c, y, 'Perasaan mana yang paling sering kamu rasakan minggu ini? Warnai wajahnya.', 2)
    span = (W - 2 * M) / 6; r = min(30, (y - ybot - 34) / 2)
    for k, m in enumerate(MOODS):
        cx = M + (k + 0.5) * span
        face(c, cx, y - r - 4, r, m, fill=white)
        text(c, cx, y - 2 * r - 22, m, 12.5, 'CB', K.T['main'], 'c')

# ================================================================ EM2 Lengkapi wajah
EM2 = ['senang', 'sedih', 'marah', 'takut', 'kaget', 'malu']
EM2_HINT = {'senang': 'mulut melengkung ke atas', 'sedih': 'mulut melengkung ke bawah, alis turun di pinggir', 'marah': 'alis turun ke tengah, mulut ditarik ke bawah',
            'takut': 'mata lebar, mulut bergelombang', 'kaget': 'mata bulat, alis naik, mulut bulat terbuka', 'malu': 'mata terpejam atau melihat ke bawah, pipi merah'}

def p_em2(c, sh, y, ybot):
    y = instr(c, y, 'Wajah ini belum punya mulut dan alis. Baca nama perasaannya, lalu gambar mulut dan alis yang cocok.')
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3; ch = (y - ybot - gap) / 2
    for i, m in enumerate(EM2):
        r, q = divmod(i, 3)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, white, K.T['mid'])
        pill_c(c, x + cw / 2, yt - 22, m, 15, 90, K.T['tint'])
        rr = min(cw, ch - 60) / 2 - 10
        face(c, x + cw / 2, yt - 44 - rr - 6, rr, 'kosong', fill=white)

# ================================================================ EM3 Cermin wajahku
EM3 = ['senang', 'sedih', 'marah', 'kaget']

def p_em3(c, sh, y, ybot):
    y = instr(c, y, 'Lihat cermin dan buat wajah seperti kata di bawah. Lalu gambar wajahmu di dalam cermin.')
    gap = 12; cw = (W - 2 * M - gap) / 2; ch = (y - ybot - gap) / 2
    for i, m in enumerate(EM3):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        cx = x + cw / 2
        ew, eh = cw * 0.36, (ch - 70) / 2
        cyy = yt - 10 - eh
        c.saveState(); c.setStrokeColor(Color(0.55, 0.40, 0.25)); c.setFillColor(Color(0.80, 0.62, 0.42)); c.setLineWidth(1.4)
        c.rect(cx - 6, yt - ch + 34, 12, cyy - eh - (yt - ch + 34), stroke=1, fill=1)
        c.roundRect(cx - 40, yt - ch + 26, 80, 10, 4, stroke=1, fill=1)
        c.ellipse(cx - ew - 10, cyy - eh - 10, cx + ew + 10, cyy + eh + 10, stroke=1, fill=1)
        c.setFillColor(Color(0.94, 0.97, 1.0)); c.ellipse(cx - ew, cyy - eh, cx + ew, cyy + eh, stroke=1, fill=1)
        c.setStrokeColor(white); c.setLineWidth(3); c.line(cx + ew * 0.45, cyy + eh * 0.6, cx + ew * 0.65, cyy + eh * 0.35)
        c.restoreState()
        text(c, cx, yt - ch + 6, 'wajahku saat ' + m, 13, 'CB', K.T['main'], 'c')

# ================================================================ EM4 Kenapa ia merasa begitu
EM4 = [('balon', 'Balon Dodi terbang lepas ke langit.', 'sedih'),
       ('kado', 'Sari mendapat kado ulang tahun.', 'senang'),
       ('menara', 'Menara balok Bima ditendang teman.', 'marah'),
       ('gelap', 'Lampu mati. Kamar Ani gelap sekali.', 'takut'),
       ('dor', 'Teman muncul tiba-tiba dan berteriak "Dor!"', 'kaget'),
       ('nada', 'Rudi lupa lagunya saat bernyanyi di depan kelas.', 'malu')]
EM4_RIGHT = ['takut', 'malu', 'senang', 'sedih', 'marah', 'kaget']

def p_em4(c, sh, y, ybot):
    y = instr(c, y, 'Dengarkan ceritanya. Bagaimana perasaan anak itu? Tarik garis dari cerita ke wajah yang cocok.')
    n = len(EM4); rh = (y - ybot) / n
    lw = 300
    for i, (pic_, t, _) in enumerate(EM4):
        yt = y - i * rh; mid = yt - rh / 2
        card(c, M, yt - rh + 5, lw, rh - 10, K.T['tint'], K.T['mid'])
        pic_situasi(c, pic_, M + 34, mid, min(44, rh - 26))
        para(c, t, M + 66, mid + 15, lw - 74, sty(12, 15, 'CB'))
        dot(c, M + lw + 14, mid, 5, K.T['main'])
        m = EM4_RIGHT[i]
        dot(c, W - M - 120, mid, 5, K.T['main'])
        face(c, W - M - 70, mid, min(28, rh / 2 - 8), m)
        text(c, W - M - 30, mid - 4, m, 11, 'CB', K.T['main'])

# ================================================================ EM5 Perasaanku hari ini
DAYS = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu', 'Minggu']

def p_em5(c, sh, y, ybot):
    y = sub(c, y, 'Bagaimana perasaanmu hari ini? Lingkari wajahnya.', 1)
    span = (W - 2 * M) / 6; r = 26
    for k, m in enumerate(MOODS):
        cx = M + (k + 0.5) * span
        face(c, cx, y - r - 2, r, m); text(c, cx, y - 2 * r - 18, m, 11.5, 'CB', K.T['main'], 'c')
    y -= 2 * r + 36
    y = sub(c, y, 'Lengkapi kalimatnya. Boleh dibantu orang dewasa menulis.', 2)
    for pre in ['Hari ini aku merasa', 'karena', 'Yang aku lakukan:']:
        text(c, M + 30, y - 16, pre, 13, 'CB'); w1 = pdfmetrics.stringWidth(pre, 'CB', 13)
        dotline(c, M + 38 + w1, W - M - 10, y - 18)
        y -= 32
    y -= 8
    y = sub(c, y, 'Satu minggu perasaanku. Setiap malam, gambar wajah perasaanmu hari itu.', 3)
    gap = 8; cw = (W - 2 * M - 6 * gap) / 7; ch = min(y - ybot - 4, 260)
    for k, d in enumerate(DAYS):
        x = M + k * (cw + gap)
        card(c, x, y - ch, cw, ch, K.T['tint'], K.T['mid'])
        text(c, x + cw / 2, y - 18, d, 11.5, 'CB', K.T['main'], 'c')
        rr = min(cw / 2 - 8, (ch - 34) / 2)
        rr = min(cw / 2 - 8, 26)
        c.saveState(); c.setStrokeColor(K.T['main']); c.setDash(3, 2.5); c.setFillColor(white); c.circle(x + cw / 2, y - 30 - rr, rr, stroke=1, fill=1); c.restoreState()
        text(c, x + cw / 2, y - 2 * rr - 46, 'karena', 9.5, 'C', MUTED, 'c')
        yy = y - 2 * rr - 66
        sp = min(34, (yy - (y - ch + 14)) / 3)
        for k in range(4): dotline(c, x + 6, x + cw - 6, yy - k * sp)

# ================================================================ EM6 Tanda di tubuh
EM6 = [('Tanganku mengepal dan wajahku terasa panas.', 'marah', ['marah', 'senang', 'malu']),
       ('Jantungku berdebar kencang dan aku ingin bersembunyi.', 'takut', ['sedih', 'takut', 'senang']),
       ('Mataku berair dan aku ingin menangis.', 'sedih', ['kaget', 'marah', 'sedih']),
       ('Aku ingin melompat-lompat dan tertawa.', 'senang', ['senang', 'takut', 'sedih']),
       ('Pipiku terasa merah dan aku ingin menutup wajah.', 'malu', ['marah', 'malu', 'kaget']),
       ('Mataku terbuka lebar dan aku tersentak.', 'kaget', ['malu', 'sedih', 'kaget'])]

def p_em6(c, sh, y, ybot):
    y = instr(c, y, 'Tubuh kita memberi tanda saat kita merasakan sesuatu. Baca tandanya, lalu lingkari wajah perasaan yang cocok.')
    n = len(EM6); rh = (y - ybot) / n
    for i, (t, ans, opts) in enumerate(EM6):
        yt = y - i * rh; mid = yt - rh / 2
        card(c, M, yt - rh + 4, W - 2 * M, rh - 8, white, K.T['mid'])
        number_bubble(c, M + 18, mid, str(i + 1), r=11, size=13)
        para(c, t, M + 38, mid + 16, 220, sty(12.5, 15.5, 'CB'))
        r = min(24, rh / 2 - 14)
        for k, m in enumerate(opts):
            cx = M + 315 + k * 72
            face(c, cx, mid + 7, r, m); text(c, cx, mid - r - 6, m, 10.5, 'C', MUTED, 'c')

# ================================================================ EM7 Saat aku marah
EM7 = [('Memukul teman', False), ('Bilang "Aku marah!"', True), ('Membanting mainan', False), ('Minum air putih', True),
       ('Berteriak kata-kata kasar', False), ('Menjauh ke tempat tenang', True), ('Menendang pintu', False),
       ('Minta dipeluk ayah atau ibu', True)]
EM7_SIT = ['Pensilmu dipakai teman tanpa izin.', 'Kamu kalah saat bermain.', 'Gambarmu dicoret adikmu.']

def termometer(c, x, y, h):
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.3); c.setFillColor(white)
    c.roundRect(x - 10, y + 14, 20, h - 14, 10, stroke=1, fill=1)
    c.setFillColor(RED); c.circle(x, y + 10, 14, stroke=1, fill=1)
    c.setLineWidth(0.8)
    for k in range(1, 4):
        yy = y + 14 + (h - 24) * k / 3; c.line(x + 10, yy, x + 16, yy)
    c.restoreState()

def p_em7(c, sh, y, ybot):
    y = sub(c, y, 'Marah itu boleh. Menyakiti tidak boleh. Lingkari centang untuk cara yang baik dan silang untuk cara yang tidak baik.', 1)
    rh = 42; cw = (W - 2 * M - 10) / 2
    for i, (t, ok) in enumerate(EM7):
        r, q = divmod(i, 2)
        x = M + q * (cw + 10); yt = y - r * rh
        card(c, x, yt - rh + 5, cw, rh - 6, K.T['tint'], K.T['mid'])
        text(c, x + 12, yt - rh / 2 - 2, t, 12, 'CB')
        yes_no(c, x + cw - 72, yt - rh / 2 + 2)
    y -= 4 * rh + 12
    y = sub(c, y, 'Termometer marahku. Warnai sampai setinggi rasa marahmu jika ini terjadi.', 2)
    cw = (W - 2 * M - 20) / 3; ch = y - ybot
    for k, t in enumerate(EM7_SIT):
        x = M + k * (cw + 10)
        card(c, x, y - ch, cw, ch, white, K.T['mid'])
        para(c, t, x + 10, y - 8, cw - 20, sty(11.5, 14, 'CB'))
        th_ = ch - 66
        termometer(c, x + 40, y - ch + 12, th_)
        for j, lab in enumerate(['sedikit kesal', 'kesal', 'marah sekali']):
            text(c, x + 64, y - ch + 12 + 14 + (th_ - 24) * (j + 1) / 3 - 4, lab, 10, 'C', MUTED)

# ================================================================ EM8 Napas tenang
def p_em8(c, sh, y, ybot):
    y = instr(c, y, 'Saat perasaan terasa besar, napas pelan membantu tubuh tenang. Ikuti garisnya dengan jari sambil bernapas, lalu tebalkan dengan pensil.')
    gap = 10; n = 3
    hh = (y - ybot - 2 * gap) / n
    # 1. cium bunga, tiup lilin
    yt = y; card(c, M, yt - hh, W - 2 * M, hh, K.T['tint'], K.T['mid'])
    text(c, M + 12, yt - 20, '1. Cium bunga, tiup lilin', 13, 'CB', K.T['main'])
    icon(c, 'bunga', M + 70, yt - hh / 2 - 8, 60); text(c, M + 70, yt - hh + 10, 'tarik napas lewat hidung', 10, 'C', MUTED, 'c')
    icon(c, 'lilin', W - M - 80, yt - hh / 2 - 8, 62); text(c, W - M - 80, yt - hh + 10, 'tiup pelan lewat mulut', 10, 'C', MUTED, 'c')
    x0, x1 = M + 130, W - M - 140; mid = yt - hh / 2 - 6
    pts = [(x0 + t * (x1 - x0), mid + 22 * math.sin(t * math.pi)) for t in [k / 60 for k in range(61)]]
    dashed_path(c, pts, 2.6, TRACE, 6)
    text(c, (x0 + x1) / 2, mid - 20, 'Ulangi 5 kali. Warnai satu lingkaran setiap selesai:', 10.5, 'C', INK, 'c')
    for k in range(5):
        c.setStrokeColor(K.T['main']); c.setFillColor(white); c.setLineWidth(1.2); c.circle((x0 + x1) / 2 - 60 + k * 30, mid - 40, 9, stroke=1, fill=1)
    # 2. napas pelangi
    yt = y - (hh + gap); card(c, M, yt - hh, W - 2 * M, hh, K.T['tint'], K.T['mid'])
    text(c, M + 12, yt - 20, '2. Napas pelangi', 13, 'CB', K.T['main'])
    cx = W / 2; base = yt - hh + 22; R = min(hh - 50, 180)
    cols = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
    for k, col in enumerate(cols):
        rr = R - k * 9
        c.saveState(); c.setStrokeColor(col); c.setLineWidth(5); c.arc(cx - rr * 1.4, base - rr, cx + rr * 1.4, base + rr, 0, 180); c.restoreState()
    rr = R + 14
    pts = arc_pts(cx, base, rr * 1.4, rr, 180, 0, 70)
    dashed_path(c, pts, 2.6, TRACE, 6)
    text(c, cx - rr * 1.4 - 6, base + 30, 'naik:', 10.5, 'CB', INK, 'r'); text(c, cx - rr * 1.4 - 6, base + 17, 'tarik napas', 10.5, 'C', INK, 'r')
    text(c, cx + rr * 1.4 + 6, base + 30, 'turun:', 10.5, 'CB', INK); text(c, cx + rr * 1.4 + 6, base + 17, 'buang napas', 10.5, 'C', INK)
    # 3. napas kotak
    yt = y - 2 * (hh + gap); card(c, M, yt - hh, W - 2 * M, hh, K.T['tint'], K.T['mid'])
    text(c, M + 12, yt - 20, '3. Napas kotak (hitung 1, 2, 3, 4 di setiap sisi)', 13, 'CB', K.T['main'])
    s = hh - 64; x0 = W / 2 - s / 2; y0 = yt - hh + 22
    sq = [(x0, y0), (x0, y0 + s), (x0 + s, y0 + s), (x0 + s, y0), (x0, y0)]
    dashed_path(c, sq, 2.6, TRACE, 6)
    labs = [('tarik napas', x0 - 8, y0 + s / 2, 'r'), ('tahan', x0 + s / 2, y0 + s + 6, 'c'), ('buang napas', x0 + s + 8, y0 + s / 2, 'l'), ('tahan', x0 + s / 2, y0 - 13, 'c')]
    for t, tx, ty, al in labs: text(c, tx, ty - 4, t, 11, 'CB', K.T['main'], al)
    arrow_up = [(x0 - 3, y0 + s * 0.3), (x0 - 3, y0 + s * 0.7)]
    c.saveState(); c.setStrokeColor(K.T['main']); c.setFillColor(K.T['main']); c.setLineWidth(1.6)
    c.line(x0 + 14, y0 + s * 0.35, x0 + 14, y0 + s * 0.65)
    poly(c, [(x0 + 14, y0 + s * 0.69), (x0 + 9, y0 + s * 0.6), (x0 + 19, y0 + s * 0.6)], K.T['main'], stroke=False)
    c.restoreState()

# ================================================================ EM9 Teman yang peduli
EM9 = [('Lina jatuh dan lututnya berdarah.', ['Menertawakan Lina', 'Memanggil guru dan bertanya "Sakit?"'], 1),
       ('Budi duduk sendirian dan terlihat sedih.', ['Mengajak Budi bermain bersama', 'Pura-pura tidak melihat'], 0),
       ('Mainan Tono rusak, ia menangis.', ['Bilang "Cengeng!"', 'Bilang "Ayo kita coba perbaiki"'], 1),
       ('Teman baru belum kenal siapa-siapa.', ['Mengajak berkenalan', 'Menjauhinya'], 0)]
EM9_KATA = [('"Kamu baik-baik saja?"', True), ('"Kamu tidak boleh ikut!"', False), ('"Aku temani, ya."', True),
            ('"Ayo main bersama."', True), ('"Dasar penakut!"', False), ('"Maaf, aku tidak sengaja."', True)]

def p_em9(c, sh, y, ybot):
    y = sub(c, y, 'Temanmu sedang tidak senang. Apa yang sebaiknya kamu lakukan? Lingkari huruf jawaban yang baik.', 1)
    n = len(EM9); rh = 84
    for i, (t, opts, ans) in enumerate(EM9):
        yt = y - i * rh
        card(c, M, yt - rh + 6, W - 2 * M, rh - 8, white, K.T['mid'])
        face(c, M + 30, yt - rh / 2 + 1, 20, ['sedih', 'sedih', 'sedih', 'malu'][i])
        text(c, M + 62, yt - 28, t, 13, 'CB')
        x = M + 62
        for k, o in enumerate(opts):
            c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.circle(x + 9, yt - 54, 9, stroke=1, fill=1)
            text(c, x + 9, yt - 58, 'ab'[k], 11.5, 'CB', INK, 'c'); text(c, x + 24, yt - 58, o, 12.5)
            x += 215
    y -= n * rh + 8
    y = sub(c, y, 'Kata-kata mana yang membuat teman senang? Lingkari centang atau silang.', 2)
    cw = (W - 2 * M - 10) / 2; rh = min(48, (y - ybot) / 3)
    for i, (t, ok) in enumerate(EM9_KATA):
        r, q = divmod(i, 2)
        x = M + q * (cw + 10); yt = y - r * rh
        card(c, x, yt - rh + 4, cw, rh - 6, K.T['tint'], K.T['mid'])
        text(c, x + 12, yt - rh / 2 - 3, t, 12.5, 'CB')
        yes_no(c, x + cw - 72, yt - rh / 2 + 1)

# ================================================================ EM10 Kartu tebak perasaan
def p_em10(c, sh, y, ybot):
    y = instr(c, y, 'Warnai, lalu gunting kartunya di garis putus-putus. Ayo main Tebak Perasaan bersama keluarga!')
    gap = 0; cw = (W - 2 * M) / 3; ch = (y - ybot - 70) / 2
    for i, m in enumerate(MOODS):
        r, q = divmod(i, 3)
        x = M + q * cw; yt = y - r * ch
        face(c, x + cw / 2, yt - ch / 2 + 12, min(cw, ch) / 2 - 30, m, fill=white)
        text(c, x + cw / 2, yt - ch + 16, m, 16, 'CB', K.T['main'], 'c')
    c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1); c.setDash(5, 4)
    for k in range(4): c.line(M + k * cw, y, M + k * cw, y - 2 * ch)
    for k in range(3): c.line(M, y - k * ch, W - M, y - k * ch)
    c.restoreState()
    gunting(c, M - 4, y - 2 * ch - 2, 22, RED, 0)
    y -= 2 * ch + 12
    st = sty(11.5, 14.5)
    para(c, '<b>Cara main:</b> Kartu ditumpuk terbalik. Satu orang mengambil kartu, lalu memperagakan wajah dan gerak tubuh tanpa bicara. '
            'Yang lain menebak nama perasaannya. Yang menebak benar bercerita: "Aku pernah merasa ... saat ..."', M + 6, y, W - 2 * M - 12, st)

# ================================================================ data lembar
SHEETS = [
 dict(code='EM1', kind='MENGENAL', title='Nama Perasaan', sub='Mengenal enam perasaan dari wajah \u00b7 TK sampai kelas 1', fn=p_em1,
      tips='Bacakan dua kata di bawah setiap wajah, lalu minta anak memilih. Ajak anak menirukan wajahnya. Di bagian 2 tidak ada jawaban benar atau salah, tanyakan saja ceritanya.',
      kunci='Bagian 1: ' + ', '.join(f'{"abcdef"[i]}) {m}' for i, (m, _) in enumerate(EM1)) + '. Bagian 2: jawaban anak sendiri.',
      amati='Anak menyebut nama perasaan dari wajah: senang, sedih, marah, takut, kaget, dan malu.'),
 dict(code='EM2', kind='MENGENAL', title='Lengkapi Wajahnya', sub='Menggambar mulut dan alis sesuai perasaan \u00b7 TK sampai kelas 1', fn=p_em2,
      tips='Sebelum menggambar, minta anak membuat wajah itu sendiri dan merasakan bentuk mulut dan alisnya. Gambar tidak harus rapi, yang penting cirinya terlihat.',
      kunci='Contoh ciri: ' + '; '.join(f'{m}: {EM2_HINT[m]}' for m in EM2) + '.',
      amati='Anak menggambar bentuk mulut yang berbeda untuk senang dan sedih, dan bisa menjelaskan gambarnya.'),
 dict(code='EM3', kind='MENGENAL', title='Cermin Wajahku', sub='Melihat dan menggambar wajah sendiri \u00b7 TK sampai kelas 1', fn=p_em3,
      tips='Pakai cermin kecil atau kamera depan ponsel. Tanyakan: "Saat sedih, alismu bergerak ke mana?" Lembar ini membantu anak mengenali perasaan dari wajahnya sendiri.',
      kunci='Tidak ada jawaban benar atau salah. Anak menggambar wajahnya saat senang, sedih, marah, dan kaget.',
      amati='Anak bisa membuat dan menggambar wajah yang berbeda untuk empat perasaan.'),
 dict(code='EM4', kind='MEMAHAMI', title='Kenapa Ia Merasa Begitu?', sub='Menghubungkan kejadian dengan perasaan \u00b7 TK sampai kelas 1', fn=p_em4,
      tips='Bacakan setiap cerita. Setelah anak menarik garis, tanyakan: "Kalau kamu yang mengalami, kamu merasa apa?" Jawaban anak boleh berbeda jika alasannya masuk akal, misalnya kaget dan takut.',
      kunci='; '.join(f'{i + 1}) {m}' for i, (_, _, m) in enumerate(EM4)) + ' (jawaban umum; boleh berbeda jika alasannya masuk akal).',
      amati='Anak menjelaskan perasaan dengan alasannya, misalnya "Dodi sedih karena balonnya terbang."'),
 dict(code='EM5', kind='MEMAHAMI', title='Perasaanku Hari Ini', sub='Menyebut perasaan dan alasannya \u00b7 TK sampai kelas 1', fn=p_em5,
      tips='Isi bagian 1 dan 2 bersama. Anak TK bercerita, orang dewasa yang menulis. Bagian 3 diisi setiap malam selama satu minggu, misalnya sebelum tidur. Semua perasaan boleh muncul, termasuk sedih dan marah.',
      kunci='Tidak ada jawaban benar atau salah. Kalimat lengkap contohnya: "Hari ini aku merasa senang karena bermain dengan kakak."',
      amati='Anak menyebut perasaannya dan alasannya dalam satu kalimat.'),
 dict(code='EM6', kind='MEMAHAMI', title='Tubuhku Memberi Tanda', sub='Mengenali tanda perasaan di tubuh \u00b7 TK sampai kelas 1', fn=p_em6,
      tips='Bacakan setiap tanda dan peragakan, misalnya mengepalkan tangan. Mengenali tanda di tubuh membantu anak tahu kapan perlu menenangkan diri, sebelum marahnya terlalu besar.',
      kunci='; '.join(f'{i + 1}) {a}' for i, (_, a, _) in enumerate(EM6)) + '.',
      amati='Anak bisa menyebut satu tanda di tubuhnya saat marah atau takut.'),
 dict(code='EM7', kind='MENENANGKAN', title='Saat Aku Marah', sub='Memilih cara yang baik saat marah \u00b7 TK sampai kelas 1', fn=p_em7,
      tips='Sampaikan bahwa marah itu wajar, tetapi tidak boleh menyakiti diri sendiri, orang lain, atau merusak barang. Di bagian 2 tidak ada jawaban benar atau salah. Tanyakan cara mana dari bagian 1 yang bisa dipakai saat marah sekali.',
      kunci='Bagian 1: ' + ', '.join(f'{t} ({"centang" if ok else "silang"})' for t, ok in EM7) + '. Bagian 2: jawaban anak sendiri.',
      amati='Anak menyebut paling sedikit dua cara yang baik untuk meredakan marah.'),
 dict(code='EM8', kind='MENENANGKAN', title='Napas Tenang', sub='Tiga cara bernapas pelan untuk menenangkan diri \u00b7 TK sampai kelas 1', fn=p_em8,
      tips='Latih saat anak sedang tenang, supaya mudah dipakai saat sedang marah, takut, atau sedih. Contohkan dulu: tarik napas lewat hidung pelan-pelan, buang lewat mulut lebih pelan lagi.',
      kunci='Tidak ada jawaban benar atau salah. Anak mengikuti garis sambil bernapas: bunga dan lilin 5 kali, pelangi naik dan turun, kotak 4 sisi.',
      amati='Anak bisa menarik napas pelan dan membuangnya lebih lama tanpa dibantu.'),
 dict(code='EM9', kind='PEDULI', title='Teman yang Peduli', sub='Memahami perasaan teman dan menolong \u00b7 TK sampai kelas 1', fn=p_em9,
      tips='Tanyakan: "Kalau kamu yang jatuh, kamu ingin teman melakukan apa?" Pertanyaan ini melatih anak membayangkan perasaan orang lain. Puji anak saat ia menolong teman di rumah atau di sekolah.',
      kunci='Bagian 1: ' + '; '.join(f'{i + 1}) {"ab"[a]}. {o[a]}' for i, (_, o, a) in enumerate(EM9)) + '. Bagian 2: ' + ', '.join(f'{t} ({"centang" if ok else "silang"})' for t, ok in EM9_KATA) + '.',
      amati='Anak memilih tindakan yang menolong dan bisa menjelaskan mengapa teman merasa lebih baik.'),
 dict(code='EM10', kind='BERMAIN', title='Kartu Tebak Perasaan', sub='Permainan memperagakan dan menebak perasaan \u00b7 TK sampai kelas 1', fn=p_em10,
      tips='Gunting kartunya dulu dan tempel di kertas tebal supaya awet. Main bergiliran, orang dewasa juga ikut memperagakan. Permainan ini melatih anak membaca wajah dan bahasa tubuh orang lain.',
      kunci='Tidak ada jawaban benar atau salah. Ada 6 kartu: ' + ', '.join(MOODS) + '.',
      amati='Anak menebak perasaan dari wajah dan gerak tubuh orang lain, lalu bercerita tentang pengalamannya.'),
]

# ================================================================ pemeriksaan
def cek():
    for m, opts in EM1: assert m in opts and len(set(opts)) == 2
    assert sorted(EM4_RIGHT) == sorted(m for _, _, m in EM4) and all(EM4_RIGHT[i] != EM4[i][2] for i in range(len(EM4)))
    for _, a, opts in EM6: assert a in opts and len(set(opts)) == 3
    assert sorted(a for _, a, _ in EM6) == sorted(MOODS)
    assert sum(ok for _, ok in EM7) == 4 and sum(ok for _, ok in EM9_KATA) == 4
    for _, o, a in EM9: assert 0 <= a < len(o)
    assert set(EM2) == set(MOODS) and set(EM3) <= set(MOODS)
    return True

def build_cover(c):
    K.T = K.themes['MENGENAL']
    band = 310
    c.setFillColor(Color(0.96, 0.94, 1.0)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', K.T['main'])
    text(c, M + 4, H - 120, 'Mengenal Emosi', 48, 'CB')
    text(c, M + 4, H - 152, 'Mengenal, memahami, dan menenangkan perasaan', 16, 'C', INK)
    text(c, M + 4, H - 182, '10 lembar  \u00b7  TK sampai kelas 1 SD  \u00b7  kunci dan panduan', 14, 'CB', MUTED)
    for k, m in enumerate(MOODS):
        cx = M + 40 + k * 88
        face(c, cx, H - 248, 32, m); text(c, cx, H - 296, m, 11.5, 'CB', K.T['main'], 'c')
    y = cover_list(c, SHEETS, H - band - 38, kind_label=lambda s: s['kind'].capitalize())
    st = sty(11, 14.5)
    bh = 92
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Kerjakan bersama anak dan bacakan perintahnya. Satu lembar sekitar 10-15 menit.<br/>'
            '2. Semua perasaan boleh dirasakan. Yang dilatih adalah menyebut perasaan dan memilih cara yang baik.<br/>'
            '3. Banyak lembar tidak punya jawaban benar atau salah. Kunci dan tanda "sudah bisa" ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Materi sejalan dengan elemen Jati Diri pada Capaian Pembelajaran PAUD Kurikulum Merdeka (mengenali dan mengelola emosi, '
            'serta menunjukkan kepedulian kepada orang lain). Lembar ini melanjutkan lembar Perasaanku di seri Siap Masuk SD dan tidak mengulangnya. '
            'Lembar ini bukan alat tes psikologi. Jika anak terus-menerus sangat sedih, takut, atau marah, bicarakan dengan guru atau tenaga kesehatan.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

def bintang_page(c):
    build_bintang(c, SHEETS, 'MENGENAL', '<b>Hebat!</b> Kamu makin pandai mengenal perasaanmu. Seri lain ada di deswara.id/worksheet.',
                  '<b>Mengajar kelas TK atau bimbel anak?</b> Catat kehadiran dan perkembangan anak, kirim laporan ke orang tua, dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.')

if __name__ == '__main__':
    cek()
    build_all_tk(sys.argv[1], SHEETS, 'Mengenal Emosi', 'Mengenal-Emosi', build_cover, pages_after=[('Lembar-Bintang', bintang_page)])
