# -*- coding: utf-8 -*-
# Seri Huruf dan Gambar A-Z (deswara.id/worksheet): mewarnai gambar, mewarnai huruf berongga, menebalkan huruf.
# Semua gambar digambar sendiri dengan path (hewan.py, benda.py), huruf dari garis tengah buatan sendiri (huruf.py).
# Pakai: python3 gen.py <folder keluaran>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from halaman import *
import huruf
from hewan import HEWAN
from benda import BENDA

CFG['series'] = 'HURUF DAN GAMBAR A-Z'
P = dict(HEWAN, **BENDA)
KATA = [('A', 'ayam'), ('B', 'bola'), ('C', 'cicak'), ('D', 'domba'), ('E', 'es krim'), ('F', 'flamingo'), ('G', 'gajah'),
        ('H', 'hiu'), ('I', 'ikan'), ('J', 'jerapah'), ('K', 'kelinci'), ('L', 'layang-layang'), ('M', 'mobil'), ('N', 'nanas'),
        ('O', 'onde-onde'), ('P', 'payung'), ('Q', 'Quran'), ('R', 'roti'), ('S', 'sapi'), ('T', 'topi'), ('U', 'ular'),
        ('V', 'vas bunga'), ('W', 'wortel'), ('X', 'xilofon'), ('Y', 'yoyo'), ('Z', 'zebra')]
KD = dict(KATA)

def letter_row(c, x0, y0, w, h, L):
    word = KD[L]; low = L.lower()
    pw = min(165, h * 1.15)
    box(c, x0, y0, pw, h, 10)
    put(c, P[word], x0 + 6, y0 + 30, pw - 12, h - 38, pad=4)
    # kata: huruf awal tebal
    fs = 19 if len(word) < 10 else 15
    first, rest = word[0], word[1:]
    tw = pdfmetrics.stringWidth(first, 'CB', fs + 5) + pdfmetrics.stringWidth(rest, 'C', fs)
    tx = x0 + pw / 2 - tw / 2
    text(c, tx, y0 + 9, first, fs + 5, 'CB', INKL)
    text(c, tx + pdfmetrics.stringWidth(first, 'CB', fs + 5), y0 + 9, rest, fs, 'C', INK)
    # huruf berongga besar (kapital dan kecil), tegak di tengah baris
    big = h > 220
    hx = x0 + pw + 12; hw = 175 if big else 128
    desc = low in 'gjpqy'
    u = min((h - 16) / (3.0 if desc else 2.2), (hw - 16) / (huruf.width(L) + huruf.width(low) + 0.45 + 0.42), 58 if big else 40)
    tot = huruf.width(L) * u + 0.45 * u + huruf.width(low) * u
    hb = y0 + (h - 2 * u) / 2 + (u * 0.5 if desc else 0)
    xx = huruf.draw(c, L, hx + (hw - tot) / 2, hb, u, 'hollow')
    huruf.draw(c, low, xx + u * 0.45, hb, u, 'hollow')
    # dua garis menebalkan: kapital dan kecil
    tx0 = hx + hw + 16; tx1 = x0 + w - 4
    ut = min(h / 7.6, 28 if big else 22)
    for k, (ch, top) in enumerate(((L, True), (low, False))):
        mid = y0 + h / 2; blk = 6.2 * ut
        base = mid + blk / 2 - 2.2 * ut if top else mid - blk / 2 + 1.05 * ut
        huruf.guide(c, tx0, tx1, base, ut)
        n = 4
        ws = huruf.width(ch) * ut
        while n > 2 and n * ws + (n - 1) * ut * 0.9 > tx1 - tx0 - 10: n -= 1
        gap = (tx1 - tx0 - 12 - n * ws) / (n - 1)
        x = tx0 + 6
        for m in range(n):
            huruf.draw(c, ch, x, base, ut, 'solid' if m == 0 else 'trace'); x += ws + gap

def aku_row(c, x0, y0, w, h):
    pw = min(165, h * 1.15)
    box(c, x0, y0, pw, h, 10, dash=(4, 3))
    text(c, x0 + pw / 2, y0 + 9, 'gambar dirimu', 13, 'CI', MUTED, 'c')
    hx = x0 + pw + 12
    text(c, hx, y0 + h - 24, 'Huruf awal namaku', 17, 'CB', INK)
    bs = h - 48
    c.saveState(); c.setStrokeColor(OUTLINE); c.setLineWidth(1.8); c.setDash(5, 4)
    c.roundRect(hx, y0 + 8, bs, bs, 10, stroke=1, fill=0); c.restoreState()
    tx0 = hx + bs + 16; tx1 = x0 + w - 4; ut = min(h / 7.6, 22)
    text(c, tx0, y0 + h - 56, 'Tulis namamu:', 12, 'C', MUTED)
    huruf.guide(c, tx0, tx1, y0 + 8 + ut * 1.1, ut)

def sheet_letters(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    letters = sh['letters']; n = len(letters)
    pad = 12; gap = 10
    rh = (y1 - y0 - 2 * pad - gap * (n - 1)) / n
    if sh.get('aku'): n += 1; rh = (y1 - y0 - 2 * pad - gap * (n - 1)) / n
    for k, L in enumerate(letters + ('*' if sh.get('aku') else '')):
        ry = y1 - pad - (k + 1) * rh - k * gap
        if L == '*': aku_row(c, x0 + 12, ry, x1 - x0 - 24, rh); continue
        letter_row(c, x0 + 12, ry, x1 - x0 - 24, rh, L)
        if k < n - 1:
            c.setStrokeColor(LINE); c.setLineWidth(0.8); c.setDash(2, 3); c.line(x0 + 16, ry - gap / 2, x1 - 16, ry - gap / 2); c.setDash()

REVIEW = ['bola', 'ikan', 'mobil', 'sapi', 'topi', 'wortel']

def sheet_review(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    cols, rows = 3, 2; gx, gy = 12, 12
    cw = (x1 - x0 - 24 - gx * (cols - 1)) / cols; chh = (y1 - y0 - 24 - gy * (rows - 1)) / rows
    for k, word in enumerate(REVIEW):
        cx = x0 + 12 + (k % cols) * (cw + gx); cy = y1 - 12 - (k // cols + 1) * chh - (k // cols) * gy
        box(c, cx, cy, cw, chh, 10)
        put(c, P[word], cx + 8, cy + 66, cw - 16, chh - 76, pad=4)
        # kotak huruf awal + sisa kata
        u = 15; bs = 44
        rest = word[1:]
        tw = bs + 6 + pdfmetrics.stringWidth(rest, 'CB', 24)
        bx = cx + cw / 2 - tw / 2
        c.saveState(); c.setStrokeColor(OUTLINE); c.setLineWidth(1.6); c.setDash(4, 3)
        c.roundRect(bx, cy + 12, bs, bs, 7, stroke=1, fill=0); c.restoreState()
        text(c, bx + bs + 6, cy + 24, rest, 24, 'CB', INK)

SHEETS = []
GROUPS = ['ABC', 'DEF', 'GHI', 'JKL', 'MNO', 'PQR', 'STU', 'VWX', 'YZ']
TIPS = {
 'ABC': 'Ucapkan bunyi hurufnya, bukan namanya saja: "a" seperti di ayam, "b" seperti di bola, "c" seperti di cicak. '
        'Tebalkan huruf mulai dari titik hitam, dari atas ke bawah.',
 'DEF': 'Sebutkan kata lain yang huruf awalnya sama, misalnya dadu, ember, foto. Flamingo adalah burung berkaki panjang yang bulunya merah muda.',
 'GHI': 'Ajak anak mencari benda di rumah yang berawalan g, h, atau i. Hiu dan ikan sama-sama hidup di air; tanyakan bedanya.',
 'JKL': 'Huruf j dan l kecil mirip; tunjukkan bahwa j punya titik dan ekor. Kata layang-layang ditulis dengan tanda hubung.',
 'MNO': 'Huruf m dan n kecil mirip; hitung "bukit"-nya bersama anak (m punya dua, n punya satu). Onde-onde adalah kue bulat bertabur wijen.',
 'PQR': 'Huruf Q jarang dipakai di kata bahasa Indonesia; Quran ditulis dengan huruf kapital. Huruf p dan q kecil seperti bayangan cermin.',
 'STU': 'Ucapkan "sss" seperti suara ular untuk huruf s. Ajak anak menulis huruf awal namanya sendiri di bagian bawah lembar.',
 'VWX': 'Huruf v, w, dan x jarang dipakai di awal kata bahasa Indonesia. Xilofon dibaca "silofon", tetapi ditulis dengan huruf x.',
 'YZ': 'Di baris terakhir, anak menggambar dirinya, menulis huruf awal namanya di kotak, lalu mencoba menulis namanya. Tuliskan contoh nama anak di kertas lain bila perlu.',
}
for k, g in enumerate(GROUPS):
    words = [KD[L] for L in g]
    SHEETS.append(dict(code='HG%d' % (k + 1), kind='HURUF', letters=g, aku=(g == 'YZ'),
        title='Huruf ' + ', '.join(g[:-1]) + ', dan ' + g[-1] if len(g) > 2 else 'Huruf %s dan %s' % tuple(g),
        cover=', '.join(words) + (', huruf awal namaku' if g == 'YZ' else ''), sub='Mewarnai gambar, mewarnai huruf, menebalkan huruf \u00b7 usia 4-6 tahun',
        instr='Warnai gambar dan huruf besarnya. Lalu tebalkan huruf titik-titik dari titik hitam.' if g != 'YZ' else
              'Warnai, lalu tebalkan huruf titik-titik. Di bawah, gambar dirimu dan tulis huruf awal namamu.',
        tips=TIPS[g]))
SHEETS.append(dict(code='HG10', kind='HURUF AWAL', title='Huruf Awal Apa?', cover='Tulis huruf awal, lalu warnai',
    sub='Menulis huruf awal kata dan mewarnai \u00b7 usia 5-6 tahun',
    instr='Lihat gambarnya. Tulis huruf awalnya di kotak, lalu warnai gambarnya.',
    tips='Ucapkan kata pelan-pelan dan tekankan bunyi pertamanya: "b... bola". Anak boleh melihat lembar sebelumnya. '
         'Jawaban ada di halaman Kunci.'))

def build_sheet(c, sh):
    (sheet_review if sh['code'] == 'HG10' else sheet_letters)(c, sh)

def build_cover(c):
    cover(c, 'Huruf dan Gambar A-Z', 'Warnai gambarnya, warnai hurufnya, tebalkan hurufnya',
          '10 lembar  \u00b7  TK/PAUD usia 4-6 tahun  \u00b7  hitam putih, hemat tinta',
          [P['ayam'], P['bola'], P['gajah'], P['kelinci'], P['zebra']], SHEETS,
          '1. Cetak hitam putih di kertas A4. Satu lembar sekali duduk, sekitar 15-20 menit.<br/>'
          '2. Warnai gambar dan huruf berongga dengan krayon. Tebalkan huruf titik-titik dari titik hitam.<br/>'
          '3. HG1-HG9 memuat 26 huruf (HG9: Y, Z, dan huruf awal nama anak). HG10 latihan huruf awal; jawabannya di Kunci.',
          'Mengenal bunyi huruf awal kata, mengenal huruf kapital dan huruf kecil, serta menebalkan huruf sejalan dengan Capaian '
          'Pembelajaran PAUD Kurikulum Merdeka (Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni). '
          'Semua gambar dan bentuk huruf dibuat sendiri untuk deswara.id.')

def build_kunci(c):
    top = kunci_head(c, 'Kunci dan Panduan', 'Jawaban HG10 dan daftar 26 huruf beserta gambarnya.')
    bw = (W - 2 * M - 2 * 12) / 3; bh = 118
    for k, word in enumerate(REVIEW):
        x = M + (k % 3) * (bw + 12); y = top - (k // 3 + 1) * bh - (k // 3) * 12
        box(c, x, y, bw, bh, 10)
        put(c, P[word], x + 8, y + 8, bw * 0.48, bh - 16)
        huruf.draw(c, word[0], x + bw * 0.55, y + bh / 2 - 6, 22, 'solid')
        text(c, x + bw - 10, y + 12, word, 13, 'CB', INK, 'r')
    y = top - 2 * bh - 12 - 26
    text(c, M, y, 'Huruf dan gambarnya', 14, 'CB'); y -= 10
    cw = (W - 2 * M) / 4; rh = 17
    for k, (L, w) in enumerate(KATA):
        x = M + (k % 4) * cw; yy = y - (k // 4 + 1) * rh
        text(c, x + 4, yy, L + ' ' + L.lower(), 12, 'CB', INK); text(c, x + 40, yy, w, 12, 'C', INK)
    y -= 7 * rh + 22
    para(c, '<b>Tanda anak sudah bisa</b><br/>'
            '\u2022 Menyebut bunyi huruf awal dari nama gambar (bola dimulai dengan "b").<br/>'
            '\u2022 Memasangkan huruf kapital dengan huruf kecilnya (A dengan a).<br/>'
            '\u2022 Menebalkan huruf mulai dari titik hitam, tanpa banyak keluar garis.<br/><br/>'
            '<b>Kalau anak kesulitan</b><br/>'
            'Tulis huruf besar di udara atau di punggung tangan anak dengan jari sebelum menebalkan. '
            'Satu lembar boleh dibagi dua kali duduk. Pujilah usahanya, bukan rapinya.',
         M, y, W - 2 * M, sty(11, 14.5))
    footer(c, 'Kunci dan panduan')

if __name__ == '__main__':
    build_all(sys.argv[1], 'Huruf dan Gambar A-Z', 'Huruf-dan-Gambar-AZ', build_cover, build_sheet, SHEETS, build_kunci)
    print('ok')
