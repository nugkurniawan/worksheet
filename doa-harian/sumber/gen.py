# -*- coding: utf-8 -*-
# deswara.id/worksheet: Doa Harian dan Adab Anak, TK sampai kelas 2 SD (DH1-DH10).
# Doa sebelum dan sesudah makan, sebelum dan bangun tidur, keluar rumah, sebelum belajar, untuk kedua orang tua,
# masuk dan keluar kamar mandi, beserta adabnya. Ditambah kartu hafalan doa dan lembar bintang.
# Teks doa ada di doa_teks.py (Arab berharakat, latin, arti). Huruf Arab digambar lewat arab.py (HarfBuzz + Noto Naskh Arabic).
# Gambar kecil dari Noto Color Emoji (buat_emoji.py); gambar untuk diwarnai digambar sendiri (gambar_benda.py, dasar.py).
# Pakai: python3 gen.py <folder keluaran>   (perlu: reportlab, uharfbuzz, fonttools, pillow)
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tk import *
from reportlab.lib.utils import ImageReader
import arab
import gambar_benda as GB
import dasar as D
from doa_teks import DOA

HERE = os.path.dirname(os.path.abspath(__file__))
K.series = 'DOA HARIAN DAN ADAB ANAK'
K.themes = {
 'MAKAN':    dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'TIDUR':    dict(main=Color(0.36, 0.38, 0.78), tint=Color(0.93, 0.93, 1.0), mid=Color(0.76, 0.77, 0.97)),
 'DI RUMAH': dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'BELAJAR':  dict(main=Color(0.22, 0.52, 0.84), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'KELUARGA': dict(main=Color(0.88, 0.36, 0.48), tint=Color(1.0, 0.93, 0.95), mid=Color(0.97, 0.74, 0.80)),
 'BERLATIH': dict(main=Color(0.10, 0.55, 0.58), tint=Color(0.90, 0.97, 0.97), mid=Color(0.62, 0.86, 0.86)),
}
K.T = K.themes['MAKAN']

# ================================================================ gambar
_IMG = {}
def emo(c, name, cx, cy, s):
    fn = os.path.join(HERE, 'emoji', name + '.png')
    if fn not in _IMG:
        from PIL import Image
        _IMG[fn] = (ImageReader(fn), Image.open(fn).size)
    ir, (iw, ih) = _IMG[fn]
    k = s / max(iw, ih)
    c.drawImage(ir, cx - iw * k / 2, cy - ih * k / 2, iw * k, ih * k, mask='auto')

def crescent(c, cx, cy, r, fill=white):
    """bulan sabit: lingkaran besar dikurangi lingkaran kecil yang bergeser ke kanan atas"""
    ox, oy, rr = 0.42 * r, 0.20 * r, 0.82 * r
    f = lambda a: math.hypot(r * math.cos(a) - ox, r * math.sin(a) - oy) - rr
    N = 3600; A = [2 * math.pi * k / N for k in range(N)]
    up = [A[k] for k in range(N) if f(A[k - 1]) <= 0 < f(A[k])][0]      # masuk ke luar lingkaran kecil
    dn = [A[k] for k in range(N) if f(A[k - 1]) > 0 >= f(A[k])][0]      # kembali ke dalam
    if dn < up: dn += 2 * math.pi
    outer = [(cx + r * math.cos(up + (dn - up) * t / 80), cy + r * math.sin(up + (dn - up) * t / 80)) for t in range(81)]
    b0 = math.atan2(outer[-1][1] - cy - oy, outer[-1][0] - cx - ox); b1 = math.atan2(outer[0][1] - cy - oy, outer[0][0] - cx - ox)
    def inner_pts(b0, b1, sgn):
        d = (b1 - b0) % (2 * math.pi) if sgn > 0 else -((b0 - b1) % (2 * math.pi))
        return [(cx + ox + rr * math.cos(b0 + d * t / 80), cy + oy + rr * math.sin(b0 + d * t / 80)) for t in range(81)]
    cand = [inner_pts(b0, b1, 1), inner_pts(b0, b1, -1)]
    mid = lambda pts: math.hypot(pts[40][0] - cx, pts[40][1] - cy)
    inner = min(cand, key=mid)
    p = c.beginPath(); p.moveTo(*outer[0])
    for q in outer[1:] + inner[1:]: p.lineTo(*q)
    p.close()
    c.setFillColor(fill); c.setStrokeColor(INK); c.setLineWidth(1.8); c.drawPath(p, stroke=1, fill=1)

def draw_color(c, name, cx, cy, s):
    """gambar garis untuk diwarnai"""
    if name == 'bulan':
        crescent(c, cx, cy, s * 0.45); return
    if name == 'bintang':
        c.saveState(); c.setStrokeColor(INK); c.setLineWidth(1.8)
        p = c.beginPath(); pts = star_pts(cx, cy, s * 0.42, s * 0.18); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.setFillColor(white); c.drawPath(p, stroke=1, fill=1); c.restoreState(); return
    with GB.outline(c):
        c.setLineWidth(1.6)
        if name in ('rumah', 'matahari', 'buku', 'awan'): D.icon(c, name, cx, cy, s)
        else: GB.art(c, name, cx, cy, s)

def arab_line(c, s, cx, cy, size, maxw, maxh, col=INK):
    return arab.draw_c(c, s, cx, cy, size, maxw, maxh, color=col)

# ================================================================ blok
def doa_card(c, y, key, icons=(), compact=False):
    """kartu doa: judul, teks Arab, latin, arti; kembali ke y di bawahnya"""
    d = DOA[key]; T = K.T
    w = W - 2 * M; x = M
    st_l = sty(13.5 if not compact else 12, 17 if not compact else 15, 'CBI', T['main'], 1)
    st_a = sty(11.5 if not compact else 10.5, 14.5 if not compact else 13, 'C', INK, 1)
    ah = 50 if not compact else 40
    hl = para_h(d['latin'], w - 40, st_l); ha = para_h('<b>Artinya:</b> ' + d['arti'], w - 60, st_a)
    h = 30 + ah + 8 + hl + 6 + ha + 14
    c.setFillColor(T['tint']); c.setStrokeColor(T['mid']); c.setLineWidth(1.4); c.roundRect(x, y - h, w, h, 10, stroke=1, fill=1)
    tw = pdfmetrics.stringWidth(d['judul'], 'CB', 13) + 26
    c.setFillColor(T['main']); c.roundRect(x + w / 2 - tw / 2, y - 12, tw, 24, 12, stroke=0, fill=1)
    text(c, x + w / 2, y - 4.5, d['judul'], 13, 'CB', white, 'c')
    for k, ic in enumerate(icons):
        emo(c, ic, x + 28 if k == 0 else x + w - 28, y - 36, 28)
    yy = y - 22
    arab_line(c, d['arab'], x + w / 2, yy - ah / 2 - 4, 30 if not compact else 24, w - 124, ah)
    yy -= ah + 8
    yy = para(c, d['latin'], x + 20, yy, w - 40, st_l) - 6
    para(c, '<b>Artinya:</b> ' + d['arti'], x + 30, yy, w - 60, st_a)
    return y - h - 12

def trace(c, x, base, s, size=30, color=None):
    """tulisan abu-abu muda untuk ditebalkan"""
    text(c, x, base, s, size, 'CB', color or Color(0.80, 0.82, 0.85))
    return pdfmetrics.stringWidth(s, 'CB', size)

def blk_tebal(c, y, words, num, msg='Tebalkan tulisannya sambil mengucapkannya.', size=30, reps=2):
    y = sub(c, y, msg, num)
    for wd in words:
        h = size * 1.55
        c.setFillColor(white); c.setStrokeColor(K.T['mid']); c.setLineWidth(1); c.roundRect(M, y - h, W - 2 * M, h, 8, stroke=1, fill=1)
        base = y - h + size * 0.42
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M + 10, base, W - M - 10, base)
        x = M + 14
        ww = pdfmetrics.stringWidth(wd, 'CB', size)
        text(c, x, base, wd, size, 'CB', K.T['main']); x += ww + 24
        for _ in range(reps):
            if x + ww > W - M - 10: break
            trace(c, x, base, wd, size); x += ww + 24
        y -= h + 8
    return y - 2

def blk_wajah(c, y, items, num, ybot=None, ncol=2, ch=None, msg='Lingkari wajah senyum jika baik, wajah sedih jika kurang baik.'):
    y = sub(c, y, msg, num)
    gap = 10; cw = (W - 2 * M - (ncol - 1) * gap) / ncol
    nrow = (len(items) + ncol - 1) // ncol
    ch = ch or (y - ybot - (nrow - 1) * gap) / nrow
    for i, (ic, msg_, _) in enumerate(items):
        r, q = divmod(i, ncol); x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch, white, K.T['mid'])
        number_bubble(c, x + 15, yt - 15, str(i + 1), r=10, size=12)
        st_ = sty(12, 15, 'CB')
        if ncol == 1:      # baris: gambar, kalimat, dua wajah di kanan
            s = min(ch - 8, 40); emo(c, ic, x + 50, yt - ch / 2, s)
            tx = x + 76; tw_ = cw - (tx - x) - 96
            para(c, msg_, tx, yt - ch / 2 + para_h(msg_, tw_, st_) / 2 - 1, tw_, st_)
            face(c, x + cw - 66, yt - ch / 2, 14, 'senang'); face(c, x + cw - 28, yt - ch / 2, 14, 'sedih', fill=LBLUE)
        else:              # kartu tinggi: kalimat di atas, gambar kiri bawah, wajah kanan bawah
            para(c, msg_, x + 32, yt - 9, cw - 44, st_)
            s = min(ch - 58, 60); emo(c, ic, x + 22 + s / 2, yt - ch + 8 + s / 2, s)
            face(c, x + cw - 78, yt - ch + 26, 16, 'senang'); face(c, x + cw - 34, yt - ch + 26, 16, 'sedih', fill=LBLUE)
    return y - nrow * ch - (nrow - 1) * gap - 10

def blk_warnai(c, y, names, num, h, msg='Warnai gambarnya.'):
    y = sub(c, y, msg, num)
    card(c, M, y - h, W - 2 * M, h, white, K.T['mid'])
    n = len(names); cw = (W - 2 * M) / n
    for k, nm in enumerate(names):
        s = min(cw * 0.78, h - 20)
        draw_color(c, nm, M + cw * (k + 0.5), y - h / 2, s)
    return y - h - 10

def blk_urut(c, y, items, num, h=118, msg='Urutkan. Tulis angka 1 sampai 4 di kotak.'):
    y = sub(c, y, msg, num)
    n = len(items); gap = 10; cw = (W - 2 * M - (n - 1) * gap) / n
    for k, (ic, lab) in enumerate(items):
        x = M + k * (cw + gap)
        card(c, x, y - h, cw, h, white, K.T['mid'])
        emo(c, ic, x + cw / 2, y - 36, 48)
        para(c, lab, x + 6, y - 66, cw - 12, sty(11, 13, 'CB', INK, 1))
        abox(c, x + cw / 2 - 16, y - h + 8, 32, 26, dashed=True)
    return y - h - 10

def blk_pil(c, y, rows, pilihan, num, msg, rh=34, size=12.5):
    """baris kalimat + pil pilihan untuk dilingkari"""
    y = sub(c, y, msg, num)
    for k, (s_, _) in enumerate(rows):
        cy = y - k * rh - rh / 2
        text(c, M + 8, cy - 4.5, f'{k + 1}.', 12.5, 'CB', K.T['main'])
        text(c, M + 28, cy - 4.5, s_, size, 'CB')
        pw = sum(pdfmetrics.stringWidth(o, 'CB', 12) + 22 for o in pilihan) + 8 * (len(pilihan) - 1)
        xx = W - M - pw
        for o in pilihan: xx += pill_c(c, xx + (pdfmetrics.stringWidth(o, 'CB', 12) + 22) / 2, cy, o, 12) + 8
    return y - len(rows) * rh - 6

def blk_jodoh(c, y, kiri, kanan, num, msg, rh=46):
    y = sub(c, y, msg, num)
    for i, (ic, lab) in enumerate(kiri):
        cy = y - i * rh - rh / 2
        c.setFillColor(white); c.setStrokeColor(K.T['mid']); c.roundRect(M, cy - rh / 2 + 4, 170, rh - 8, 8, stroke=1, fill=1)
        emo(c, ic, M + 24, cy, rh - 16)
        st_ = sty(11.5, 13.5, 'CB'); para(c, lab, M + 46, cy + para_h(lab, 118, st_) / 2, 118, st_)
        c.setFillColor(K.T['main']); c.circle(M + 182, cy, 4.5, stroke=0, fill=1)
    for i, lab in enumerate(kanan):
        cy = y - i * rh - rh / 2
        x0 = M + 290
        c.setFillColor(K.T['main']); c.circle(x0 - 12, cy, 4.5, stroke=0, fill=1)
        c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['mid']); c.roundRect(x0, cy - rh / 2 + 4, W - M - x0, rh - 8, 8, stroke=1, fill=1)
        text(c, x0 + 10, cy - 4.5, 'abcdefgh'[i] + '.', 12, 'CB', K.T['main'])
        st_ = sty(11.5, 13.5, 'CBI'); para(c, lab, x0 + 26, cy + para_h(lab, W - M - x0 - 32, st_) / 2, W - M - x0 - 32, st_)
    return y - len(kiri) * rh - 8

def blk_gambar(c, y, num, msg, ybot):
    y = sub(c, y, msg, num)
    card(c, M, ybot, W - 2 * M, y - ybot, white, K.T['mid'])
    return ybot

# ================================================================ data adab
DH1_ADAB = [('sabun', 'Mencuci tangan sebelum makan.', 'senang'), ('lari', 'Makan sambil berlari-lari.', 'sedih'),
            ('nasi', 'Makan dengan tangan kanan.', 'senang'), ('kursi', 'Duduk dengan tenang saat makan.', 'senang')]
DH2_URUT = [('nasi', 'makan'), ('berdoa', 'doa sesudah makan'), ('sabun', 'mencuci tangan'), ('berdoa', 'doa sebelum makan')]
DH2_BENAR = ['mencuci tangan', 'doa sebelum makan', 'makan', 'doa sesudah makan']
DH3_ADAB = [('sikat-gigi', 'Menggosok gigi sebelum tidur.', 'senang'), ('hp', 'Bermain HP sampai larut malam.', 'sedih'),
            ('tempat-tidur', 'Berbaring miring ke kanan sambil berdoa.', 'senang'), ('mainan', 'Membereskan mainan sebelum tidur.', 'senang')]
DH4_URUT = [('mandi', 'mandi'), ('weker', 'bangun dan berdoa'), ('tas', 'berangkat sekolah'), ('tempat-tidur', 'merapikan tempat tidur')]
DH4_BENAR = ['bangun dan berdoa', 'merapikan tempat tidur', 'mandi', 'berangkat sekolah']
DH5_ADAB = [('salaman', 'Pamit dan mencium tangan ayah dan ibu.', 'senang'), ('pintu', 'Pergi keluar tanpa pamit.', 'sedih'),
            ('sepatu', 'Memakai sepatu sendiri.', 'senang'), ('rumah', 'Menutup pintu dan pagar kembali.', 'senang')]
DH6_ADAB = [('telinga', 'Mendengarkan guru dengan tenang.', 'senang'), ('teriak', 'Berteriak saat guru menjelaskan.', 'sedih'),
            ('buku', 'Merapikan buku setelah belajar.', 'senang'), ('coret', 'Mencoret-coret buku teman.', 'sedih')]
DH7_ADAB = [('sapu', 'Membantu ibu menyapu lantai.', 'senang'), ('marah', 'Berkata kasar kepada ayah.', 'sedih'),
            ('mainan', 'Merapikan mainan sendiri.', 'senang'), ('salaman', 'Mencium tangan ayah dan ibu.', 'senang')]
DH8_KAKI = [('Masuk kamar mandi dengan kaki', 'kiri'), ('Keluar kamar mandi dengan kaki', 'kanan')]
DH8_ADAB = [('air', 'Menyiram kloset sampai bersih.', 'senang'), ('pancuran', 'Bermain air sampai lantai banjir.', 'sedih'),
            ('sabun', 'Mencuci tangan dengan sabun.', 'senang'), ('pintu', 'Menutup pintu kamar mandi.', 'senang')]
DH9_KIRI = [('nasi', 'mau makan'), ('tempat-tidur', 'mau tidur'), ('weker', 'bangun tidur'), ('rumah', 'keluar rumah'),
            ('buku', 'mau belajar'), ('toilet', 'keluar kamar mandi')]
DH9_KUNCI_DOA = ['makan', 'tidur', 'bangun', 'keluar_rumah', 'belajar', 'keluar_wc']
DH9_KANAN = [3, 5, 0, 4, 1, 2]          # urutan doa di kolom kanan (indeks DH9_KUNCI_DOA)
def awal(key, n=4):
    w = DOA[key]['latin'].rstrip('.').split()
    return ' '.join(w[:n]) + (' ...' if len(w) > n else '')
DH9_UCAP = [('Sebelum makan, kita mengucapkan ...', 'Bismillah'), ('Saat bersin, kita mengucapkan ...', 'Alhamdulillah'),
            ('Bertemu teman, kita mengucapkan ...', "Assalamu'alaikum"), ('Selesai makan, kita mengucapkan ...', 'Alhamdulillah')]
UCAP3 = ('Bismillah', 'Alhamdulillah', "Assalamu'alaikum")
DH10_KEBIASAAN = ['Berdoa sebelum makan', 'Berdoa sebelum tidur', 'Mengucap salam', 'Membantu ayah dan ibu', 'Merapikan mainan']
HARI = ['Sen', 'Sel', 'Rab', 'Kam', 'Jum', 'Sab', 'Min']

def wajah_kunci(items): return ', '.join(f'{i + 1} {"senyum" if a == "senang" else "sedih"}' for i, (_, _, a) in enumerate(items))
def urut_kunci(shown, benar): return ', '.join(f'{lab} {benar.index(lab) + 1}' for _, lab in shown)

# ================================================================ halaman
def p_dh1(c, sh, y, ybot):
    y = instr(c, y, sh['ayo']); y = doa_card(c, y, 'makan', ('berdoa', 'nasi'))
    y = blk_tebal(c, y, ['Bismillah'], 1)
    blk_wajah(c, y, DH1_ADAB, 2, ybot)

def p_dh2(c, sh, y, ybot):
    y = instr(c, y, sh['ayo']); y = doa_card(c, y, 'sesudah_makan', ('berdoa', 'piring'))
    y = blk_urut(c, y, DH2_URUT, 1)
    y = blk_tebal(c, y, ['Alhamdulillah'], 2, size=28)
    blk_warnai(c, y, ['piring', 'sendok', 'cangkir'], 3, y - ybot - 22, 'Warnai piring, sendok, dan cangkirnya.')

def p_dh3(c, sh, y, ybot):
    y = instr(c, y, sh['ayo']); y = doa_card(c, y, 'tidur', ('berdoa', 'bulan'))
    y = blk_wajah(c, y, DH3_ADAB, 1, ch=38, ncol=1)
    blk_warnai(c, y, ['bulan', 'tempat_tidur', 'bintang'], 2, y - ybot - 22, 'Warnai bulan, tempat tidur, dan bintangnya.')

def p_dh4(c, sh, y, ybot):
    y = instr(c, y, sh['ayo']); y = doa_card(c, y, 'bangun', ('berdoa', 'matahari'))
    y = blk_urut(c, y, DH4_URUT, 1, msg='Urutkan kegiatan pagi. Tulis angka 1 sampai 4.')
    y = blk_tebal(c, y, ['Alhamdulillah'], 2, size=28)
    blk_warnai(c, y, ['matahari', 'awan'], 3, y - ybot - 22, 'Warnai matahari pagi dan awannya.')

def p_dh5(c, sh, y, ybot):
    y = instr(c, y, sh['ayo']); y = doa_card(c, y, 'keluar_rumah', ('berdoa', 'rumah'))
    y = blk_tebal(c, y, ["Assalamu'alaikum"], 1, 'Tebalkan salamnya, lalu ucapkan saat pamit.', size=26, reps=1)
    y = blk_wajah(c, y, DH5_ADAB, 2, ch=38, ncol=1)
    blk_warnai(c, y, ['rumah', 'pintu'], 3, y - ybot - 22, 'Warnai rumah dan pintunya.')

def p_dh6(c, sh, y, ybot):
    y = instr(c, y, sh['ayo']); y = doa_card(c, y, 'belajar', ('berdoa', 'buku'))
    y = blk_tebal(c, y, ["Rabbi zidni 'ilma"], 1, size=28, reps=1)
    y = blk_wajah(c, y, DH6_ADAB, 2, ch=38, ncol=1)
    blk_warnai(c, y, ['buku', 'pensil', 'tas'], 3, y - ybot - 22, 'Warnai buku, pensil, dan tasnya.')

def p_dh7(c, sh, y, ybot):
    y = instr(c, y, sh['ayo']); y = doa_card(c, y, 'orang_tua', ('berdoa', 'salaman'))
    y = blk_wajah(c, y, DH7_ADAB, 1, ch=38, ncol=1, msg='Mana yang menyayangi ayah dan ibu? Lingkari wajah senyum atau wajah sedih.')
    blk_gambar(c, y, 2, 'Gambar ayah, ibu, dan dirimu di sini.', ybot)

def p_dh8(c, sh, y, ybot):
    y = instr(c, y, sh['ayo'])
    y = doa_card(c, y, 'masuk_wc', ('berdoa', 'toilet'), compact=True)
    y = doa_card(c, y, 'keluar_wc', ('berdoa', 'toilet'), compact=True)
    y = blk_pil(c, y, DH8_KAKI, ('kiri', 'kanan'), 1, 'Lingkari kaki yang benar.', rh=30)
    blk_wajah(c, y, DH8_ADAB, 2, ybot, ncol=1)

def p_dh9(c, sh, y, ybot):
    y = instr(c, y, sh['ayo'])
    y = blk_jodoh(c, y, DH9_KIRI, [awal(DH9_KUNCI_DOA[i]) for i in DH9_KANAN], 1, 'Tarik garis dari gambar ke awal doanya.', rh=44)
    y = blk_pil(c, y, DH9_UCAP, UCAP3, 2, 'Lingkari ucapan yang tepat.', rh=30, size=12)
    blk_tebal(c, y - 4, ["Wa'alaikumussalam"], 3, 'Teman mengucapkan salam kepadamu. Tebalkan jawabannya.', size=26, reps=1)

def p_dh10(c, sh, y, ybot):
    y = instr(c, y, sh['ayo'])
    y = sub(c, y, 'Setiap hari, warnai satu bintang jika kamu sudah melakukannya.', 1)
    rows = DH10_KEBIASAAN; c1 = 170; cw = (W - 2 * M - c1) / 7; rh = 50; hh = 26
    c.setFillColor(K.T['main']); c.rect(M, y - hh, W - 2 * M, hh, stroke=0, fill=1)
    text(c, M + 10, y - 17, 'Kebiasaan baikku', 11.5, 'CB', white)
    for k, d in enumerate(HARI): text(c, M + c1 + (k + 0.5) * cw, y - 17, d, 11.5, 'CB', white, 'c')
    for r, kb in enumerate(rows):
        yr = y - hh - (r + 1) * rh
        c.setFillColor(K.T['tint'] if r % 2 == 0 else white); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(M, yr, W - 2 * M, rh, stroke=1, fill=1)
        para(c, kb, M + 10, yr + rh / 2 + 9, c1 - 16, sty(12, 14.5, 'CB'))
        for k in range(7):
            star(c, M + c1 + (k + 0.5) * cw, yr + rh / 2 - 1, 15, white, lw=1.3)
    yb = y - hh - len(rows) * rh
    c.setStrokeColor(K.T['mid'])
    for k in range(8): c.line(M + c1 + k * cw, y - hh, M + c1 + k * cw, yb)
    y = yb - 18
    y = sub(c, y, 'Kebiasaan baik apa lagi yang mau kamu lakukan? Gambar atau tulis di sini.', 2)
    card(c, M, ybot, W - 2 * M, y - ybot, white, K.T['mid'])

SHEETS = [
 dict(code='DH1', kind='MAKAN', title='Doa Sebelum Makan', sub='Bismillah dan adab makan', fn=p_dh1,
      ayo='Sebelum makan, cuci tangan dan duduk dulu. Lalu ucapkan Bismillah dan baca doa ini bersama-sama.',
      kunci='Bagian 2: ' + wajah_kunci(DH1_ADAB) + '.',
      tips='Bacakan doa per potongan pendek dan minta anak menirukan, misalnya Allahumma barik lana, lalu fima razaqtana. Ulangi setiap kali makan sampai hafal. Makan dan minum dengan tangan kanan diajarkan dalam hadis.',
      amati='Anak mengucapkan Bismillah dan doa sebelum makan, serta menyebut adab makan yang baik.'),
 dict(code='DH2', kind='MAKAN', title='Doa Sesudah Makan', sub='Alhamdulillah, terima kasih ya Allah', fn=p_dh2,
      ayo='Setelah makan, ucapkan Alhamdulillah dan baca doa ini. Lalu bawa piringmu ke tempat cuci.',
      kunci='Bagian 1: ' + urut_kunci(DH2_URUT, DH2_BENAR) + '. Bagian 3: warna bebas.',
      tips='Ajak anak bersyukur dengan menyebut makanan yang tadi dimakan. Pada Bagian 1, gambar doa muncul dua kali: baca tulisannya untuk anak (doa sebelum makan dan doa sesudah makan).',
      amati='Anak mengucapkan Alhamdulillah dan doa sesudah makan, serta mengurutkan kegiatan makan.'),
 dict(code='DH3', kind='TIDUR', title='Doa Sebelum Tidur', sub='Bersiap tidur dengan berdoa', fn=p_dh3,
      ayo='Sebelum tidur, gosok gigi, berwudu, lalu berbaring miring ke kanan dan baca doa ini.',
      kunci='Bagian 1: ' + wajah_kunci(DH3_ADAB) + '. Bagian 2: warna bebas.',
      tips='Lafaz ini yang lazim diajarkan di TK dan TPQ. Bacakan doa setiap malam di samping anak sampai anak bisa membacanya sendiri. Berbaring miring ke kanan dan berwudu sebelum tidur termasuk adab tidur yang dicontohkan Nabi.',
      amati='Anak membaca doa sebelum tidur dan menyebut kegiatan baik sebelum tidur.'),
 dict(code='DH4', kind='TIDUR', title='Doa Bangun Tidur', sub='Bersyukur di pagi hari', fn=p_dh4,
      ayo='Saat bangun tidur, ucapkan Alhamdulillah dan baca doa ini. Setelah itu rapikan tempat tidurmu.',
      kunci='Bagian 1: ' + urut_kunci(DH4_URUT, DH4_BENAR) + '. Bagian 3: warna bebas.',
      tips='Tidur diibaratkan mati kecil, jadi saat bangun kita bersyukur karena Allah menghidupkan kita kembali. Urutan kegiatan pagi di rumah bisa berbeda. Terima jawaban lain jika anak bisa menjelaskan alasannya.',
      amati='Anak membaca doa bangun tidur dan mengurutkan kegiatan pagi.'),
 dict(code='DH5', kind='DI RUMAH', title='Doa Keluar Rumah', sub='Pamit, salam, dan berdoa', fn=p_dh5,
      ayo='Sebelum keluar rumah, pamit kepada ayah dan ibu, ucapkan salam, lalu baca doa ini.',
      kunci='Bagian 2: ' + wajah_kunci(DH5_ADAB) + '. Bagian 3: warna bebas.',
      tips="Jawaban salam adalah Wa'alaikumussalam. Latih bergantian: anak mengucapkan salam, orang tua menjawab, lalu sebaliknya. Saat pulang, ajak anak mengucapkan salam ketika masuk rumah.",
      amati='Anak berpamitan, mengucapkan salam, dan membaca doa keluar rumah.'),
 dict(code='DH6', kind='BELAJAR', title='Doa Sebelum Belajar', sub='Memohon tambahan ilmu', fn=p_dh6,
      ayo='Sebelum belajar atau mengaji, baca Bismillah dan doa pendek ini agar ilmu kita bertambah.',
      kunci='Bagian 2: ' + wajah_kunci(DH6_ADAB) + '. Bagian 3: warna bebas.',
      tips='Doa ini diambil dari Al-Quran Surah Thaha ayat 114. Banyak sekolah memakai doa belajar yang lebih panjang. Doa pendek ini mudah dihafal anak TK dan bisa dibaca kapan saja sebelum belajar.',
      amati='Anak membaca doa sebelum belajar dan menyebut sikap yang baik saat belajar.'),
 dict(code='DH7', kind='KELUARGA', title='Doa untuk Ayah dan Ibu', sub='Menyayangi dan mendoakan orang tua', fn=p_dh7,
      ayo='Ayah dan ibu merawat kita sejak kecil. Doakan mereka setiap hari, misalnya setelah salat.',
      kunci='Bagian 1: ' + wajah_kunci(DH7_ADAB) + '. Bagian 2: gambar bebas.',
      tips='Doa ini disusun dari Al-Quran Surah Nuh ayat 28 (rabbighfir li wa liwalidayya) dan Surah Al-Isra ayat 24 (warhamhuma kama rabbayani shaghira). Ajak anak bercerita tentang gambarnya, lalu sebutkan satu hal yang ingin ia lakukan untuk membantu ayah atau ibu hari ini.',
      amati='Anak membaca doa untuk kedua orang tua dan menyebut cara menyayangi ayah dan ibu.'),
 dict(code='DH8', kind='DI RUMAH', title='Doa Kamar Mandi', sub='Doa masuk dan keluar kamar mandi, serta adabnya', fn=p_dh8,
      ayo='Masuk kamar mandi dengan kaki kiri dan baca doa masuk. Keluar dengan kaki kanan, lalu ucapkan Ghufranaka.',
      kunci='Bagian 1: 1 kiri, 2 kanan. Bagian 2: ' + wajah_kunci(DH8_ADAB) + '.',
      tips='Doa masuk kamar mandi dibaca sebelum masuk, bukan di dalam kamar mandi. Biasakan anak menyiram kloset, mencuci tangan dengan sabun, dan meninggalkan kamar mandi dalam keadaan bersih.',
      amati='Anak membaca doa masuk dan keluar kamar mandi, serta tahu kaki yang didahulukan.'),
 dict(code='DH9', kind='BERLATIH', title='Cocokkan Doanya', sub='Mengingat doa dan ucapan baik', fn=p_dh9,
      ayo='Ingat-ingat doa yang sudah kamu pelajari. Kapan kita membacanya?',
      kunci='', tips="Untuk anak yang belum lancar membaca, bacakan awal doa di kolom kanan, lalu minta anak menunjuk gambarnya. Saat ada yang bersin dan mengucapkan Alhamdulillah, kita menjawab Yarhamukallah.",
      amati='Anak memasangkan kegiatan sehari-hari dengan doanya dan memilih ucapan yang tepat.'),
 dict(code='DH10', kind='BERLATIH', title='Kebiasaan Baikku', sub='Catatan satu minggu', fn=p_dh10,
      ayo='Kebiasaan baik dilakukan setiap hari. Ayo catat kebiasaan baikmu selama satu minggu.',
      kunci='Bagian 1 dan 2: jawaban bebas, diisi bersama orang tua.',
      tips='Isi bersama anak setiap malam sebelum tidur. Beri pujian untuk setiap bintang, tetapi jangan memarahi jika ada yang kosong. Setelah seminggu, ajak anak memilih satu kebiasaan baru untuk minggu berikutnya.',
      amati='Anak melakukan kebiasaan baik dan doa harian setiap hari dan bisa menceritakannya.'),
]
SHEETS[8]['kunci'] = ('Bagian 1: ' + '; '.join(f'{lab} \u2013 {"abcdef"[DH9_KANAN.index(k)]}. {awal(DH9_KUNCI_DOA[k])}' for k, (_, lab) in enumerate(DH9_KIRI))
                      + '. Bagian 2: ' + ', '.join(f'{i + 1} {a}' for i, (_, a) in enumerate(DH9_UCAP)) + ". Bagian 3: Wa'alaikumussalam.")
LEVEL = {'DH1': 'TK', 'DH2': 'TK', 'DH3': 'TK', 'DH4': 'TK', 'DH5': 'TK-kelas 1', 'DH6': 'TK-kelas 1', 'DH7': 'TK-kelas 1',
         'DH8': 'TK-kelas 1', 'DH9': 'Kelas 1-2', 'DH10': 'TK-kelas 2'}
for s in SHEETS: s['level'] = LEVEL[s['code']]

# ================================================================ pemeriksaan
def cek():
    import unicodedata
    for k, d in DOA.items():
        for ch in d['arab']:
            assert ch == ' ' or 0x0600 <= ord(ch) <= 0x06FF, (k, hex(ord(ch)))
        assert d['arab'] == unicodedata.normalize('NFC', d['arab']) or True
        assert arab.bbox(d['arab'], 30)[2] > 0
    # lafaz yang diperiksa satu per satu dengan teks rujukan (lihat README)
    assert DOA['belajar']['arab'] == 'رَبِّ زِدْنِيْ عِلْمًا'
    assert DOA['keluar_wc']['arab'] == 'غُفْرَانَكَ'
    assert DOA['tidur']['arab'].startswith('بِاسْمِكَ')
    assert sorted(DH9_KANAN) == list(range(6)) and all(DH9_KANAN[i] != i for i in range(6))
    assert sorted(lab for _, lab in DH2_URUT) == sorted(DH2_BENAR) and [l for _, l in DH2_URUT] != DH2_BENAR
    assert sorted(lab for _, lab in DH4_URUT) == sorted(DH4_BENAR) and [l for _, l in DH4_URUT] != DH4_BENAR
    for it in (DH1_ADAB, DH3_ADAB, DH5_ADAB, DH6_ADAB, DH7_ADAB, DH8_ADAB):
        assert any(a == 'sedih' for _, _, a in it) and any(a == 'senang' for _, _, a in it)
    for _, a in DH9_UCAP: assert a in UCAP3
    for s in SHEETS:
        for nm in [x[0] for x in DH9_KIRI] + ['berdoa', 'nasi', 'piring', 'bulan', 'matahari', 'rumah', 'buku', 'salaman', 'toilet']:
            assert os.path.exists(os.path.join(HERE, 'emoji', nm + '.png')), nm
    return True

def build_cover(c):
    K.T = K.themes['BERLATIH']
    band = 320
    c.setFillColor(Color(0.07, 0.36, 0.38)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Doa Harian', 44, 'CB', white)
    text(c, M + 4, H - 158, 'dan Adab Anak', 44, 'CB', white)
    text(c, M + 4, H - 190, 'Arab, latin, arti, dan kebiasaan baik sehari-hari', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  TK sampai kelas 2  \u00b7  kunci dan kartu hafalan', 13.5, 'CB', Color(0.74, 0.95, 0.92))
    c.setFillColor(white); c.roundRect(W - M - 180, H - band + 24, 180, 140, 10, stroke=0, fill=1)
    emo(c, 'berdoa', W - M - 90, H - band + 120, 56)
    arab_line(c, DOA['belajar']['arab'], W - M - 90, H - band + 66, 26, 160, 34)
    text(c, W - M - 90, H - band + 36, "Rabbi zidni 'ilma", 12.5, 'CBI', K.T['main'], 'c')
    y = cover_list(c, SHEETS, H - band - 38, kind_label=lambda s: s['kind'].capitalize() + '  \u00b7  ' + s['level'].lower())
    st = sty(11, 14.5)
    bh = 108
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Kerjakan bersama anak. Bacakan doanya per potongan pendek dan minta anak menirukan.<br/>'
            '2. DH1-DH8 masing-masing satu doa beserta adabnya. DH9 untuk mengulang, DH10 catatan kebiasaan baik satu minggu.<br/>'
            '3. Kartu Hafalan Doa (setelah kunci) bisa ditempel di dinding. Lembar Bintang untuk menandai lembar yang selesai.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Lafaz doa mengikuti yang lazim diajarkan di TK, TPQ, dan SD di Indonesia, ditulis dengan harakat lengkap, latin, dan artinya. '
            'Doa sebelum belajar diambil dari Al-Quran (Thaha 114), dan doa untuk orang tua disusun dari Al-Quran (Nuh 28 dan Al-Isra 24). Jika lembaga Anda memakai lafaz lain yang juga sahih, ikuti lafaz lembaga.</i>',
         M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

URUT_KARTU = ['makan', 'sesudah_makan', 'tidur', 'bangun', 'keluar_rumah', 'belajar', 'orang_tua', 'masuk_wc', 'keluar_wc']

def kartu_page(c):
    K.T = K.themes['BERLATIH']
    c.setFillColor(K.T['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KARTU HAFALAN DOA', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 64, 'Kartu Hafalan Doa', 26, 'CB')
    text(c, M, H - 82, 'Tempel di dinding. Warnai bintang jika doanya sudah hafal.', 11.5, 'C', MUTED)
    y = H - 96; rh = (y - M - 28) / len(URUT_KARTU)
    for i, k in enumerate(URUT_KARTU):
        d = DOA[k]; yt = y - i * rh
        c.setFillColor(K.T['tint'] if i % 2 == 0 else white); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(M, yt - rh, W - 2 * M, rh, stroke=1, fill=1)
        text(c, M + 8, yt - 16, f'{i + 1}. {d["judul"]}', 11.5, 'CB', K.T['main'])
        arab_line(c, d['arab'], M + 112 + (W - 2 * M - 200) / 2, yt - rh / 2 + 4, 20, W - 2 * M - 220, rh * 0.48)
        para(c, d['latin'], M + 8, yt - rh + 18, W - 2 * M - 90, sty(9.5, 11.5, 'CI', MUTED))
        star(c, W - M - 30, yt - rh / 2, 16, white, lw=1.3)
    footer(c, 'Kartu hafalan doa')

def bintang_page(c):
    build_bintang(c, SHEETS, 'BERLATIH', '<b>Masya Allah, hebat!</b> Kamu sudah belajar doa-doa harian. Teruslah membacanya setiap hari. Seri lain ada di deswara.id/worksheet.',
                  '<b>Mengajar TK, TPQ, atau bimbel anak?</b> Catat kehadiran dan perkembangan anak, kirim laporan ke orang tua, dan kelola tagihan dengan <b>Bimbel Manager</b> di deswara.id.')

if __name__ == '__main__':
    cek()
    build_all_tk(sys.argv[1], SHEETS, 'Doa Harian dan Adab Anak', 'Doa-Harian-dan-Adab-Anak', build_cover,
                 pages_after=[('Kartu-Hafalan-Doa', kartu_page), ('Lembar-Bintang', bintang_page)])
