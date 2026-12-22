# -*- coding: utf-8 -*-
# deswara.id/worksheet: Menulis Kalimat dan Karangan kelas 2-4 SD (V1-V10).
# Aturan huruf kapital dan tanda baca mengikuti Ejaan yang Disempurnakan Edisi V (EYD V).
# cek() memeriksa kunci: huruf kapital, tanda baca akhir, susunan kata acak, dan kata di bank kata.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kerangka import *

K.series = 'MENULIS KALIMAT DAN KARANGAN SD'
K.themes = {
 'EJAAN':    dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'KALIMAT':  dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'PARAGRAF': dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'KARANGAN': dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['EJAAN']

def lines(c, x0, x1, y, n, gap=26):
    for k in range(n):
        y -= gap; c.setStrokeColor(LINE); c.setLineWidth(0.9); c.line(x0, y, x1, y)
    return y

def write_area(c, x0, x1, ytop, ybot, gap=26):
    y = ytop
    while y - gap >= ybot:
        y -= gap; c.setStrokeColor(LINE); c.setLineWidth(0.9); c.line(x0, y, x1, y)

def bs_row(c, y, s, labels=('B', 'S')):
    para(c, '\u2022  ' + s, M + 6, y, W - 2 * M - 90, sty(12.5, 15.5))
    for k, ch in enumerate(labels):
        c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.circle(W - M - 52 + k * 30, y - 9, 10, stroke=1, fill=1)
        text(c, W - M - 52 + k * 30, y - 13.3, ch, 12.5, 'CB', INK, 'c')
    return y - 24

def rule_card(c, y, items, h=None):
    st = sty(11.5, 14.5)
    hh = h or sum(para_h(t, W - 2 * M - 40, st) + 4 for t in items) + 18
    card(c, M, y - hh, W - 2 * M, hh, fill=K.T['tint'], stroke=K.T['mid'])
    yy = y - 10
    for i, t in enumerate(items):
        number_bubble(c, M + 16, yy - 7, str(i + 1), r=8, size=10)
        yy = para(c, t, M + 32, yy, W - 2 * M - 44, st) - 4
    return y - hh - 10

def word_bank(c, y, words, label='Pilihan kata:'):
    h = 28
    c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(1); c.roundRect(M, y - h, W - 2 * M, h, 7, stroke=1, fill=1)
    text(c, M + 12, y - h + 10, label, 11, 'CB', K.T['main'])
    text(c, M + 100, y - h + 10, '   \u00b7   '.join(words), 12.5, 'CB', INK)
    return y - h - 10

# ================================================================ data
V1_A = [('ani pergi ke pasar bersama ibu.', 'Ani pergi ke pasar bersama ibu.'),
        ('pada hari senin, kami mengikuti upacara.', 'Pada hari Senin, kami mengikuti upacara.'),
        ('paman tinggal di kota medan.', 'Paman tinggal di kota Medan.'),
        ('aku lahir pada bulan juni.', 'Aku lahir pada bulan Juni.'),
        ('budi dan sinta bermain di taman.', 'Budi dan Sinta bermain di taman.'),
        ('sungai musi mengalir di palembang.', 'Sungai Musi mengalir di Palembang.')]
V1_BS = [('Nama hari ditulis dengan huruf kapital, contohnya Senin.', True), ('Kata "pasar" pada kalimat 1 harus ditulis dengan huruf kapital.', False),
         ('Huruf pertama di awal kalimat selalu ditulis dengan huruf kapital.', True)]
V2_A = [('Siapa namamu', '?'), ('Ibu memasak sayur di dapur', '.'), ('Awas, ada ular', '!'), ('Kapan kamu berangkat', '?'), ('Hore, kita menang', '!'), ('Kakak membaca buku cerita', '.')]
V2_B = [('Ibu membeli tomat cabai dan bawang.', 'Ibu membeli tomat, cabai, dan bawang.'),
        ('Di kebun ada pohon mangga jambu dan pisang.', 'Di kebun ada pohon mangga, jambu, dan pisang.')]
V3 = ['Rina berangkat ke sekolah.', 'Ayah membaca koran di teras.', 'Kucing itu tidur di atas kursi.', 'Kami menanam pohon mangga.', 'Adik minum susu setiap pagi.', 'Bu guru menulis di papan tulis.']
V4_BANK = ['memasak', 'hinggap', 'menggosok', 'menanam', 'menulis', 'menendang']
V4 = [('Ibu', 'sayur di dapur.', 'memasak'), ('Burung kecil', 'di dahan pohon.', 'hinggap'), ('Aku', 'gigi sebelum tidur.', 'menggosok'),
      ('Petani', 'padi di sawah.', 'menanam'), ('Kakak', 'surat untuk Nenek.', 'menulis'), ('Adik', 'bola di halaman.', 'menendang')]
V4_B = ['Setiap pagi, aku', 'Di sekolah, aku suka', 'Kalau hujan turun,']
V5 = [('bola', 'Budi', 'lapangan'), ('buku', 'Sinta', 'perpustakaan'), ('kue', 'Ibu', 'dapur'), ('bunga', 'Nenek', 'taman')]
V6_BANK = ['dan', 'lalu', 'karena', 'tetapi']
V6 = [('Aku membeli pensil', 'penghapus.', 'dan'), ('Rani bangun tidur,', 'ia mandi.', 'lalu'), ('Jalanan basah', 'hujan turun semalam.', 'karena'),
      ('Adik ingin bermain di luar,', 'hujan turun deras.', 'tetapi'), ('Ibu mencuci beras,', 'menanaknya.', 'lalu'), ('Kami tidak jadi ke pantai', 'cuaca buruk.', 'karena')]
V6_B = [('Dina lapar. Dina makan nasi.', 'Dina lapar, lalu ia makan nasi. / Dina makan nasi karena lapar.'),
        ('Bajuku kotor. Bajuku dicuci.', 'Bajuku kotor, lalu dicuci. / Bajuku dicuci karena kotor.'),
        ('Rumahnya jauh. Ia selalu datang tepat waktu.', 'Rumahnya jauh, tetapi ia selalu datang tepat waktu.')]
V7_P1 = ['Kucingku bernama Belang.', 'Bulunya putih dengan belang cokelat.', 'Ia suka tidur di dekat jendela.', 'Pesawat terbang sangat cepat.', 'Setiap pagi, Belang mengeong minta makan.']
V7_P1_SUMBANG = 3
V7_P2 = ['Banyak manfaat pohon bagi kehidupan kita.', 'Pohon menghasilkan udara segar.', 'Akar pohon menahan tanah agar tidak longsor.', 'Buahnya juga dapat kita makan.']
V7_URUT = [('Setelah itu, aku mandi dan memakai seragam.', 3), ('Aku bangun pukul lima pagi.', 1), ('Lalu, aku merapikan tempat tidur.', 2), ('Terakhir, aku sarapan dan berangkat ke sekolah.', 4)]
V8_PANEL = [('daun', 'menanam biji'), ('ember', 'menyiram setiap hari'), ('matahari', 'tunas tumbuh'), ('bunga', 'bunga mekar')]

def shuffled(s, seed):
    w = s.split(); r = random.Random(seed)
    while True:
        x = w[:]; r.shuffle(x)
        if x != w: return x

def cek():
    for a, b in V1_A:
        assert a.lower() == b.lower() and b[0].isupper() and a[0].islower()
    for s, p in V2_A: assert p in '.?!' and s[-1] not in '.?!'
    for a, b in V2_B: assert a.replace(',', '') == b.replace(',', '') and b.count(',') == 2 and ', dan ' in b
    for i, s in enumerate(V3):
        sh = shuffled(s, i)
        assert sorted(sh) == sorted(s.split()) and sh != s.split()
        assert sum(1 for w in sh if w[0].isupper()) >= 1 and sum(w.endswith('.') for w in sh) == 1
    assert sorted(x[2] for x in V4) == sorted(V4_BANK)
    for pre, post, a in V6: assert a in V6_BANK
    assert all(pre.endswith(',') for pre, _, a in V6 if a == 'tetapi')
    assert sorted(n for _, n in V7_URUT) == [1, 2, 3, 4]
    return True

# ================================================================ lembar
def p_v1(c, sh, y, ybot):
    y = instr(c, y, 'Huruf kapital adalah huruf besar. Pakai huruf kapital di tempat yang tepat.')
    y = rule_card(c, y, ['Huruf pertama di <b>awal kalimat</b>. Contoh: <b>K</b>ami pergi ke sekolah.',
                         '<b>Nama orang</b>. Contoh: <b>D</b>ewi, <b>P</b>ak <b>A</b>hmad.',
                         '<b>Nama hari dan bulan</b>. Contoh: <b>S</b>enin, <b>A</b>gustus.',
                         '<b>Nama tempat</b>, seperti kota, sungai, dan gunung. Contoh: <b>S</b>urabaya, <b>G</b>unung <b>M</b>erapi.'])
    section_label(c, M, y - 12, 'Bagian A', 'tulis ulang dengan huruf kapital yang benar')
    y -= 20
    for i, (a, _) in enumerate(V1_A):
        number_bubble(c, M + 11, y - 9, str(i + 1), r=10, size=11)
        text(c, M + 28, y - 13, a, 13)
        c.setStrokeColor(LINE); c.setLineWidth(0.9); c.line(M + 28, y - 38, W - M, y - 38)
        y -= 46
    y -= 2
    section_label(c, M, y - 12, 'Bagian B', 'lingkari B jika benar, S jika salah')
    y -= 22
    for s, _ in V1_BS: y = bs_row(c, y, s)

def p_v2(c, sh, y, ybot):
    y = instr(c, y, 'Setiap kalimat diakhiri tanda baca. Titik (.) untuk kalimat berita, tanda tanya (?) untuk pertanyaan, dan tanda seru (!) untuk seruan atau perintah yang tegas.')
    gap = 10; cw = (W - 2 * M - 2 * gap) / 3
    for k, (sym, nm, ex) in enumerate([('.', 'titik', 'Aku suka apel.'), ('?', 'tanda tanya', 'Di mana tasmu?'), ('!', 'tanda seru', 'Wah, bagus sekali!')]):
        x = M + k * (cw + gap)
        card(c, x, y - 62, cw, 62, fill=K.T['tint'], stroke=K.T['mid'])
        text(c, x + 24, y - 44, sym, 34, 'CB', K.T['main'], 'c')
        text(c, x + 48, y - 24, nm, 12.5, 'CB'); text(c, x + 48, y - 44, ex, 11.5, 'C', MUTED)
    y -= 74
    section_label(c, M, y - 12, 'Bagian A', 'tulis tanda baca yang tepat di kotak')
    y -= 22
    colw = (W - 2 * M) / 2
    for i, (s, _) in enumerate(V2_A):
        r, q = divmod(i, 2)
        x = M + 6 + q * colw; yy = y - 12 - r * 36
        number_bubble(c, x + 9, yy, str(i + 1), r=9, size=10)
        text(c, x + 24, yy - 5, s, 13)
        abox(c, x + 28 + pdfmetrics.stringWidth(s, 'C', 13), yy - 12, 24, 24)
    y -= 3 * 36 + 8
    section_label(c, M, y - 12, 'Bagian B', 'tanda koma (,) memisahkan rincian. Tulis ulang dengan koma.')
    y -= 18
    card(c, M, y - 40, W - 2 * M, 40, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    text(c, M + 14, y - 25, 'Aku membawa buku, pensil, dan penghapus.', 13, 'CB', K.T['main'])
    y -= 50
    for i, (a, _) in enumerate(V2_B):
        number_bubble(c, M + 11, y - 9, str(i + 1), r=10, size=11)
        text(c, M + 28, y - 13, a, 13)
        c.setStrokeColor(LINE); c.line(M + 28, y - 38, W - M, y - 38)
        y -= 46
    y -= 4
    bh = y - ybot
    if bh > 60:
        card(c, M, ybot, W - 2 * M, bh)
        text(c, M + 14, ybot + bh - 20, 'Tulis satu kalimat tanya dan satu kalimat seru buatanmu sendiri.', 12.5, 'CB')
        write_area(c, M + 14, W - M - 14, ybot + bh - 24, ybot + 8)

def p_v3(c, sh, y, ybot):
    y = instr(c, y, 'Susun kata-kata menjadi kalimat yang benar. Petunjuk: kata yang diawali huruf kapital ada di depan, kata yang ada titiknya ada di akhir.')
    ch = (y - ybot - 5 * 8) / 6
    for i, s in enumerate(V3):
        yt = y - i * (ch + 8)
        card(c, M, yt - ch, W - 2 * M, ch)
        number_bubble(c, M + 16, yt - 16, str(i + 1), r=11, size=12)
        x = M + 36
        for w in shuffled(s, i):
            ww = pdfmetrics.stringWidth(w, 'CB', 13) + 16
            c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['main']); c.setLineWidth(1.1); c.roundRect(x, yt - 26, ww, 20, 5, stroke=1, fill=1)
            text(c, x + ww / 2, yt - 20, w, 13, 'CB', INK, 'c'); x += ww + 8
        c.setStrokeColor(LINE); c.setLineWidth(0.9); c.line(M + 36, yt - ch + 14, W - M - 14, yt - ch + 14)

def p_v4(c, sh, y, ybot):
    y = instr(c, y, 'Kalimat lengkap punya pelaku (siapa) dan kegiatan (melakukan apa). Lengkapi kalimat dengan kata yang tepat.')
    section_label(c, M, y - 12, 'Bagian A', 'pakai setiap kata satu kali')
    y -= 18
    y = word_bank(c, y, V4_BANK)
    for i, (pre, post, _) in enumerate(V4):
        yy = y - 14 - i * 34
        number_bubble(c, M + 11, yy + 4, str(i + 1), r=10, size=11)
        w1 = pdfmetrics.stringWidth(pre, 'C', 14)
        text(c, M + 30, yy, pre, 14); dotline(c, M + 36 + w1, M + 36 + w1 + 120, yy - 2)
        text(c, M + 42 + w1 + 120, yy, post, 14)
    y -= len(V4) * 34 + 10
    section_label(c, M, y - 12, 'Bagian B', 'lanjutkan dengan kata-katamu sendiri')
    y -= 22
    for i, pre in enumerate(V4_B):
        number_bubble(c, M + 11, y - 9, str(7 + i), r=10, size=11)
        text(c, M + 30, y - 14, pre, 14)
        c.setStrokeColor(LINE); c.line(M + 36 + pdfmetrics.stringWidth(pre, 'C', 14), y - 16, W - M, y - 16)
        c.line(M + 30, y - 42, W - M, y - 42)
        y -= 52
    bh = y - ybot
    if bh > 40:
        card(c, M, ybot, W - 2 * M, bh, fill=K.T['tint'], stroke=K.T['mid'])
        para(c, '<b>Periksa lagi:</b> apakah setiap kalimatmu diawali huruf kapital dan diakhiri tanda titik?', M + 14, ybot + bh - 10, W - 2 * M - 28, sty(11.5, 15))

def p_v5(c, sh, y, ybot):
    y = instr(c, y, 'Lihat gambar dan kata petunjuknya. Buat satu kalimat yang menjawab: siapa, melakukan apa, dan di mana.')
    eh = 56
    card(c, M, y - eh, W - 2 * M, eh, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh')
    pic(c, 'apel', M + 34, y - eh / 2, 36)
    text(c, M + 66, y - 20, 'Petunjuk: apel, Doni, meja makan', 11, 'C', MUTED)
    text(c, M + 66, y - 40, 'Doni makan apel di meja makan.', 13.5, 'CB', K.T['main'])
    y -= eh + 10
    ch = (y - ybot - 3 * 8) / 4
    for i, (pc, who, where) in enumerate(V5):
        yt = y - i * (ch + 8)
        card(c, M, yt - ch, W - 2 * M, ch)
        number_bubble(c, M + 16, yt - 16, str(i + 1), r=11, size=12)
        pic(c, pc, M + 60, yt - ch / 2, min(56, ch - 30))
        x2 = M + 110
        for k, (lab, v) in enumerate((('Siapa?', who), ('Benda', pc), ('Di mana?', where))):
            xx = x2 + k * 130
            text(c, xx, yt - 22, lab, 10, 'C', MUTED)
            c.setFillColor(K.T['tint']); c.roundRect(xx, yt - 44, 118, 18, 5, stroke=0, fill=1)
            text(c, xx + 8, yt - 39, v, 12, 'CB', INK)
        write_area(c, x2, W - M - 14, yt - 50, yt - ch + 6)

def p_v6(c, sh, y, ybot):
    y = instr(c, y, 'Kata hubung menggabungkan kata atau kalimat. <b>dan</b> = menambahkan, <b>lalu</b> = urutan, <b>karena</b> = alasan, <b>tetapi</b> = berlawanan. Sebelum "tetapi" selalu ada koma.')
    section_label(c, M, y - 12, 'Bagian A', 'isi dengan dan, lalu, karena, atau tetapi')
    y -= 18
    y = word_bank(c, y, V6_BANK, 'Kata hubung:')
    for i, (pre, post, _) in enumerate(V6):
        yy = y - 14 - i * 32
        number_bubble(c, M + 11, yy + 4, str(i + 1), r=10, size=11)
        w1 = pdfmetrics.stringWidth(pre, 'C', 13.5)
        text(c, M + 30, yy, pre, 13.5); dotline(c, M + 36 + w1, M + 36 + w1 + 70, yy - 2)
        text(c, M + 42 + w1 + 70, yy, post, 13.5)
    y -= len(V6) * 32 + 10
    section_label(c, M, y - 12, 'Bagian B', 'gabungkan dua kalimat menjadi satu dengan kata hubung')
    y -= 22
    for i, (a, _) in enumerate(V6_B):
        number_bubble(c, M + 11, y - 9, str(7 + i), r=10, size=11)
        text(c, M + 30, y - 14, a, 13.5, 'CB', K.T['main'])
        c.setStrokeColor(LINE); c.line(M + 30, y - 40, W - M, y - 40)
        y -= 50

def p_v7(c, sh, y, ybot):
    y = instr(c, y, 'Paragraf adalah kumpulan kalimat yang membicarakan satu hal. Kalimat utama berisi hal yang dibicarakan. Kalimat lain menjelaskan kalimat utama.')
    section_label(c, M, y - 12, 'Bagian A', 'temukan kalimat yang tidak cocok')
    y -= 20
    txt = ' '.join(f'<sup>{i + 1}</sup>{s}' for i, s in enumerate(V7_P1))
    h = para_h(txt, W - 2 * M - 28, sty(13, 18)) + 20
    card(c, M, y - h, W - 2 * M, h, fill=K.T['tint'], stroke=K.T['mid'])
    para(c, txt, M + 14, y - 10, W - 2 * M - 28, sty(13, 18))
    y -= h + 8
    eq(c, M + 8, y - 12, ['Kalimat nomor', '[]', 'tidak cocok dengan paragraf ini.'], size=12.5, bw=30, bh=22)
    y -= 26
    text(c, M + 8, y - 12, 'Alasannya:', 12.5); c.setStrokeColor(LINE); c.line(M + 80, y - 14, W - M, y - 14)
    y -= 32
    section_label(c, M, y - 12, 'Bagian B', 'kalimat utama')
    y -= 20
    txt = ' '.join(V7_P2)
    h = para_h(txt, W - 2 * M - 28, sty(13, 18)) + 20
    card(c, M, y - h, W - 2 * M, h, fill=K.T['tint'], stroke=K.T['mid'])
    para(c, txt, M + 14, y - 10, W - 2 * M - 28, sty(13, 18))
    y -= h + 8
    text(c, M + 8, y - 12, 'Kalimat utama paragraf ini adalah:', 12.5, 'CB')
    c.setStrokeColor(LINE); c.line(M + 8, y - 38, W - M, y - 38)
    y -= 50
    section_label(c, M, y - 12, 'Bagian C', 'urutkan menjadi paragraf. Tulis 1 sampai 4.')
    y -= 20
    for s, _ in V7_URUT:
        abox(c, M + 6, y - 22, 24, 22, dashed=True)
        text(c, M + 42, y - 15, s, 13)
        y -= 28
    y -= 6
    bh = y - ybot
    if bh > 60:
        card(c, M, ybot, W - 2 * M, bh)
        text(c, M + 14, ybot + bh - 20, 'Salin paragraf Bagian C dengan urutan yang benar.', 12.5, 'CB')
        write_area(c, M + 14, W - M - 14, ybot + bh - 24, ybot + 8)

def p_v8(c, sh, y, ybot):
    y = instr(c, y, 'Lihat keempat gambar berurutan. Tulis satu atau dua kalimat untuk setiap gambar. Pakai kata petunjuk di bawah gambar.')
    gap = 10; cw = (W - 2 * M - 3 * gap) / 4; ch = 104
    for i, (pc, cap) in enumerate(V8_PANEL):
        x = M + i * (cw + gap)
        card(c, x, y - ch, cw, ch)
        number_bubble(c, x + 14, y - 14, str(i + 1), r=10, size=11)
        pic(c, pc, x + cw / 2, y - 50, 50)
        text(c, x + cw / 2, y - ch + 10, cap, 10.5, 'CB', K.T['main'], 'c')
    y -= ch + 12
    text(c, M, y - 14, 'Judul:', 13, 'CB'); c.setStrokeColor(LINE); c.line(M + 46, y - 16, W - M, y - 16)
    y -= 30
    blk = (y - ybot - 3 * 6) / 4
    for i in range(4):
        yt = y - i * (blk + 6)
        number_bubble(c, M + 11, yt - 12, str(i + 1), r=10, size=11)
        write_area(c, M + 30, W - M, yt + 4, yt - blk + 2, gap=25)

def plan_boxes(c, y, prompts, h):
    gap = 10; cw = (W - 2 * M - gap) / 2
    rows = (len(prompts) + 1) // 2
    for i, p in enumerate(prompts):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (h + 8)
        card(c, x, yt - h, cw, h, fill=K.T['tint'], stroke=K.T['mid'])
        text(c, x + 12, yt - 18, p, 12, 'CB', K.T['main'])
    return y - rows * (h + 8) - 4

def checklist(c, y, items):
    text(c, M, y - 12, 'Periksa tulisanmu:', 12, 'CB', K.T['main'])
    x = M + 116
    for it in items:
        c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(white); c.roundRect(x, y - 16, 13, 13, 3, stroke=1, fill=1)
        text(c, x + 18, y - 13, it, 11); x += pdfmetrics.stringWidth(it, 'C', 11) + 34
    return y - 24

def p_v9(c, sh, y, ybot):
    y = instr(c, y, 'Tulis pengalamanmu yang menyenangkan, misalnya saat liburan, lomba, atau bermain bersama teman. Rencanakan dulu di kotak, baru menulis.')
    y = plan_boxes(c, y, ['Kapan?', 'Di mana?', 'Dengan siapa?', 'Bagaimana perasaanmu?'], 50)
    card(c, M, y - 60, W - 2 * M, 60, fill=K.T['tint'], stroke=K.T['mid'])
    text(c, M + 12, y - 18, 'Apa saja yang terjadi? (urutkan: mula-mula, lalu, akhirnya)', 12, 'CB', K.T['main'])
    y -= 70
    text(c, M, y - 14, 'Judul:', 13, 'CB'); c.setStrokeColor(LINE); c.line(M + 46, y - 16, W - M, y - 16)
    y -= 22
    write_area(c, M, W - M, y, ybot + 28)
    checklist(c, ybot + 24, ['huruf kapital', 'tanda titik', 'kata hubung', 'ada judul'])

def p_v10(c, sh, y, ybot):
    y = instr(c, y, 'Karangan deskripsi menggambarkan sesuatu sehingga pembaca bisa membayangkannya. Pilih hewan kesayanganmu atau hewan yang kamu kenal.')
    y = plan_boxes(c, y, ['Nama dan jenis hewan', 'Bentuk dan warna tubuh', 'Makanannya', 'Kebiasaan atau tingkahnya'], 50)
    card(c, M, y - 40, W - 2 * M, 40, fill=K.T['tint'], stroke=K.T['mid'], title='Contoh kalimat')
    text(c, M + 14, y - 25, 'Kelinciku bernama Salju. Bulunya putih dan lembut seperti kapas.', 12.5, 'CB', K.T['main'])
    y -= 50
    text(c, M, y - 14, 'Judul:', 13, 'CB'); c.setStrokeColor(LINE); c.line(M + 46, y - 16, W - M, y - 16)
    y -= 22
    write_area(c, M, W - M, y, ybot + 28)
    checklist(c, ybot + 24, ['huruf kapital', 'tanda titik', 'satu hal per paragraf', 'ada judul'])

SHEETS = [
 dict(code='V1', kind='EJAAN', level='Kelas 2', title='Huruf Kapital', sub='Awal kalimat, nama orang, hari, bulan, dan tempat', fn=p_v1,
      tips='Huruf kapital dipakai untuk huruf pertama kalimat dan untuk nama diri: nama orang, hari, bulan, dan tempat. Kata seperti "kota" dan "ibu" pada kalimat ini tidak ditulis kapital karena bukan nama, tetapi "Sungai Musi" ditulis kapital karena itu nama sungai.',
      amati='Anak memakai huruf kapital di awal kalimat dan pada nama diri, tetapi tidak pada kata biasa.'),
 dict(code='V2', kind='EJAAN', level='Kelas 2', title='Tanda Baca', sub='Titik, tanda tanya, tanda seru, dan koma', fn=p_v2,
      tips='Kalimat yang diawali kata tanya (siapa, kapan, di mana) diakhiri tanda tanya. Seruan seperti "Awas" dan "Hore" diakhiri tanda seru. Pada rincian tiga benda atau lebih, koma ditulis juga sebelum kata "dan", sesuai ejaan baku.',
      amati='Anak memilih tanda baca akhir sesuai jenis kalimat dan memakai koma pada rincian.'),
 dict(code='V3', kind='KALIMAT', level='Kelas 2', title='Menyusun Kata Acak', sub='Menyusun kata menjadi kalimat yang benar', fn=p_v3,
      tips='Petunjuk huruf kapital dan titik membantu anak menemukan kata pertama dan terakhir. Setelah selesai, minta anak membaca kalimatnya keras-keras untuk memeriksa apakah terdengar benar.',
      amati='Anak menyusun kata menjadi kalimat yang bermakna, diawali huruf kapital dan diakhiri titik.'),
 dict(code='V4', kind='KALIMAT', level='Kelas 2-3', title='Melengkapi Kalimat', sub='Pelaku dan kegiatan dalam kalimat', fn=p_v4,
      tips='Kalimat lengkap minimal punya pelaku (subjek) dan kegiatan (predikat). Di Bagian B tidak ada jawaban tunggal. Terima jawaban apa pun yang membentuk kalimat lengkap dan masuk akal.',
      amati='Anak memilih kata kerja yang cocok dan bisa melanjutkan kalimat dengan idenya sendiri.'),
 dict(code='V5', kind='KALIMAT', level='Kelas 2-3', title='Kalimat dari Gambar', sub='Siapa, melakukan apa, dan di mana', fn=p_v5,
      tips='Pertanyaan siapa, melakukan apa, dan di mana membantu anak membuat kalimat yang lengkap. Kata kerjanya dipilih sendiri oleh anak, misalnya Budi menendang bola di lapangan atau Budi bermain bola di lapangan.',
      amati='Anak menulis kalimat yang memuat pelaku, kegiatan, dan tempat.'),
 dict(code='V6', kind='KALIMAT', level='Kelas 3', title='Kata Hubung', sub='dan, lalu, karena, tetapi', fn=p_v6,
      tips='Sebelum "tetapi" selalu ada koma, sedangkan sebelum "karena" yang berada di tengah kalimat tidak perlu koma. Di Bagian B ada lebih dari satu jawaban benar. Contoh jawaban ada di kunci.',
      amati='Anak memilih kata hubung sesuai makna: menambah, urutan, alasan, atau berlawanan.'),
 dict(code='V7', kind='PARAGRAF', level='Kelas 3-4', title='Kalimat Utama dan Paragraf', sub='Satu paragraf membicarakan satu hal', fn=p_v7,
      tips='Kalimat utama biasanya ada di awal paragraf dan berisi hal yang dibicarakan. Kalimat yang membicarakan hal lain membuat paragraf tidak padu. Di Bagian C, kata "setelah itu", "lalu", dan "terakhir" adalah petunjuk urutan.',
      amati='Anak bisa menemukan kalimat utama, kalimat yang tidak cocok, dan mengurutkan kalimat menjadi paragraf.'),
 dict(code='V8', kind='KARANGAN', level='Kelas 3-4', title='Karangan Gambar Berseri', sub='Menulis cerita dari empat gambar berurutan', fn=p_v8,
      tips='Ajak anak menceritakan gambar secara lisan dulu, baru menulis. Pakai kata penghubung waktu seperti mula-mula, setelah itu, beberapa hari kemudian, dan akhirnya agar ceritanya runtut.',
      amati='Anak menulis cerita yang runtut sesuai urutan gambar dan memberi judul yang cocok.'),
 dict(code='V9', kind='KARANGAN', level='Kelas 3-4', title='Menulis Pengalaman', sub='Merencanakan lalu menulis karangan pengalaman', fn=p_v9,
      tips='Kotak rencana membantu anak mengumpulkan ide sebelum menulis. Tidak perlu panjang: tiga sampai lima kalimat sudah baik untuk kelas 3. Puji isi ceritanya dulu, baru bahas ejaannya dengan daftar periksa di bawah.',
      amati='Anak menulis pengalaman dengan urutan yang jelas dan memeriksa tulisannya sendiri dengan daftar periksa.'),
 dict(code='V10', kind='KARANGAN', level='Kelas 4', title='Karangan Deskripsi', sub='Menggambarkan hewan kesayangan', fn=p_v10,
      tips='Deskripsi yang baik memakai pancaindra: seperti apa bentuknya, warnanya, suaranya, dan rasanya saat disentuh. Minta pembaca lain di rumah menebak hewan yang dideskripsikan tanpa melihat judulnya.',
      amati='Anak menulis deskripsi dengan rincian bentuk, warna, makanan, dan kebiasaan hewan.'),
]

def key_text(code):
    if code == 'V1':
        return '; '.join(f'{i + 1}) {b}' for i, (_, b) in enumerate(V1_A)) + '. Bagian B: ' + ', '.join('B' if t else 'S' for _, t in V1_BS) + '.'
    if code == 'V2':
        return 'Bagian A: ' + ', '.join(f'{i + 1}) {p}' for i, (_, p) in enumerate(V2_A)) + '. Bagian B: ' + '; '.join(b for _, b in V2_B) + ' Kalimat buatan sendiri: bebas, kalimat tanya diakhiri ?, kalimat seru diakhiri !.'
    if code == 'V3':
        return '; '.join(f'{i + 1}) {s}' for i, s in enumerate(V3)) + '.'
    if code == 'V4':
        return 'Bagian A: ' + ', '.join(f'{i + 1}) {a}' for i, (_, _, a) in enumerate(V4)) + '. Bagian B: bebas, asal membentuk kalimat lengkap yang masuk akal.'
    if code == 'V5':
        return 'Contoh: 1) Budi menendang bola di lapangan. 2) Sinta membaca buku di perpustakaan. 3) Ibu membuat kue di dapur. 4) Nenek menyiram bunga di taman. Kata kerja boleh berbeda.'
    if code == 'V6':
        return 'Bagian A: ' + ', '.join(f'{i + 1}) {a}' for i, (_, _, a) in enumerate(V6)) + '. Bagian B (contoh): ' + ' '.join(f'{7 + i}) {b}' for i, (_, b) in enumerate(V6_B))
    if code == 'V7':
        u = ' '.join(s for s, _ in sorted(V7_URUT, key=lambda t: t[1]))
        return (f'Bagian A: kalimat nomor {V7_P1_SUMBANG + 1} ("{V7_P1[V7_P1_SUMBANG]}") tidak cocok karena tidak membicarakan kucing. '
                f'Bagian B: "{V7_P2[0]}" Bagian C: ' + ', '.join(str(n) for _, n in V7_URUT) + f' (dari atas ke bawah). Paragraf: {u}')
    if code == 'V8':
        return 'Jawaban bebas, mengikuti urutan: menanam biji, menyiram setiap hari, tunas tumbuh, bunga mekar. Contoh judul: Bunga Mawarku.'
    if code == 'V9':
        return 'Jawaban bebas. Nilai isi (ada kapan, di mana, siapa, urutan kejadian, perasaan) dan ejaan (huruf kapital, tanda titik).'
    if code == 'V10':
        return 'Jawaban bebas. Deskripsi memuat nama, bentuk dan warna, makanan, serta kebiasaan hewan.'

def build_cover(c):
    K.T = K.themes['EJAAN']
    band = 320
    c.setFillColor(Color(0.11, 0.24, 0.42)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Menulis Kalimat', 46, 'CB', white)
    text(c, M + 4, H - 160, 'dan Karangan', 46, 'CB', white)
    text(c, M + 4, H - 192, 'Dari huruf kapital sampai karangan pendek', 16, 'C', white)
    text(c, M + 4, H - 218, '10 lembar  \u00b7  kelas 2-4  \u00b7  sesuai EYD V  \u00b7  kunci dan panduan', 14, 'CB', Color(0.72, 0.86, 1.0))
    x = M + 4
    for w in ['Aku', 'suka', 'menulis', 'cerita', '.']:
        ww = pdfmetrics.stringWidth(w, 'CB', 20) + 22
        c.setFillColor(white); c.roundRect(x, H - band + 40, ww, 36, 8, stroke=0, fill=1)
        text(c, x + ww / 2, H - band + 51, w, 20, 'CB', INK, 'c'); x += ww + 10
    for k, nm in enumerate(['buku', 'bunga', 'matahari']):
        pic(c, nm, W - M - 140 + k * 56, H - band + 58, 44)
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. V1-V5 untuk kelas 2-3: huruf kapital, tanda baca, dan menyusun kalimat.<br/>'
            '2. V6-V8 untuk kelas 3-4: kata hubung, paragraf, dan karangan dari gambar.<br/>'
            '3. V9-V10 menulis karangan sendiri. Rencanakan dulu di kotak, baru menulis, lalu periksa dengan daftar periksa.<br/>'
            '4. Untuk karangan, puji isinya dulu, baru bahas ejaannya. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Aturan huruf kapital dan tanda baca mengikuti Ejaan Bahasa Indonesia yang Disempurnakan Edisi V (EYD V). '
            'Untuk soal menulis bebas, kunci memberi contoh jawaban. Jawaban lain yang benar dan masuk akal juga diterima.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Menulis Kalimat dan Karangan SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Menulis-Kalimat-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
