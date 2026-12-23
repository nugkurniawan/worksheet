# -*- coding: utf-8 -*-
# deswara.id/worksheet: Soal Cerita Matematika kelas 3-4 SD (SC1-SC10), campuran empat operasi.
# Batas bilangan mengikuti Matematika fase B Kurikulum Merdeka: penjumlahan dan pengurangan sampai 1.000, perkalian dan pembagian sampai 100,
# serta uang dengan ribuan sebagai satuan (total di bawah Rp10.000).
# Setiap soal punya rumus jawaban; cek() menghitung ulang semua jawaban dan memeriksa batas bilangannya sebelum PDF dibuat.
# Pakai: python3 gen.py <folder keluaran>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blok_umum import *

K.series = 'SOAL CERITA MATEMATIKA'
K.themes = {
 'LANGKAH':       dict(main=Color(0.55, 0.36, 0.80), tint=Color(0.95, 0.92, 1.0), mid=Color(0.82, 0.74, 0.96)),
 'TAMBAH KURANG': dict(main=Color(0.20, 0.60, 0.42), tint=Color(0.91, 0.97, 0.93), mid=Color(0.66, 0.87, 0.74)),
 'KALI BAGI':     dict(main=Color(0.22, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'DUA LANGKAH':   dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
 'CAMPURAN':      dict(main=Color(0.86, 0.36, 0.30), tint=Color(1.0, 0.94, 0.92), mid=Color(0.97, 0.76, 0.71)),
}
K.T = K.themes['LANGKAH']
DIV = ':'

# Setiap soal: (teks, satuan, langkah) ; langkah = daftar (a, op, b). Hasil langkah sebelumnya ditulis 'H'.
def hitung(steps, check=True):
    h = None; out = []
    for a, op, b in steps:
        a = h if a == 'H' else a; b = h if b == 'H' else b
        if op == '+': r = a + b
        elif op == '-': r = a - b
        elif op == 'x': r = a * b
        elif op == ':':
            assert a % b == 0, (a, b); r = a // b
        else: raise ValueError(op)
        if check:
            if op in '+-': assert 0 <= r and a <= 1000 and b <= 1000 and r <= 1000, (a, op, b)
            else: assert (a * b if op == 'x' else a) <= 100, (a, op, b)
        out.append((a, op, b, r)); h = r
    return h, out

OPS = {'+': '+', '-': MINUS, 'x': TIMES, ':': DIV}

def langkah_str(steps):
    _, out = hitung(steps, False)
    return ', lalu '.join(f'{angka(a)} {OPS[op]} {angka(b)} = {angka(r)}' for a, op, b, r in out)

# Soal uang memakai ribuan sebagai satuan: angkanya dihitung dalam ribu rupiah, lalu ditulis sebagai rupiah.
def rb(n): return rp(n * 1000)

# ================================================================ data soal
SC1_CONTOH = ('Di kebun ada 236 pohon jati dan 145 pohon mahoni. Berapa banyak pohon seluruhnya?', 'pohon', [(236, '+', 145)])
SC1 = [('Kak Rani punya 520 lembar kertas lipat. Sebanyak 165 lembar dipakai untuk prakarya. Berapa lembar kertas yang tersisa?', 'lembar', [(520, '-', 165)]),
       ('Setiap kotak berisi 6 kue. Ibu membeli 8 kotak. Berapa banyak kue yang dibeli Ibu?', 'kue', [(8, 'x', 6)])]
SC2 = [('Perpustakaan sekolah punya 245 buku cerita dan 318 buku pelajaran. Berapa banyak buku seluruhnya?', 'buku', [(245, '+', 318)]),
       ('Pak Darto memanen 386 jeruk hari Senin dan 427 jeruk hari Selasa. Berapa jeruk yang dipanen dalam dua hari?', 'jeruk', [(386, '+', 427)]),
       ('Pita merah panjangnya 156 cm. Pita biru 89 cm lebih panjang daripada pita merah. Berapa panjang pita biru?', 'cm', [(156, '+', 89)]),
       ('Kelas 3 punya 128 siswa dan kelas 4 punya 135 siswa. Berapa banyak siswa kelas 3 dan kelas 4?', 'siswa', [(128, '+', 135)]),
       ('Ani punya 475 manik-manik. Kakak memberinya 150 manik-manik lagi. Berapa manik-manik Ani sekarang?', 'manik-manik', [(475, '+', 150)]),
       ('Kereta membawa 548 penumpang. Di stasiun berikutnya naik 197 penumpang dan tidak ada yang turun. Berapa penumpang sekarang?', 'penumpang', [(548, '+', 197)])]
SC3 = [('Toko punya 650 butir telur. Hari ini terjual 275 butir. Berapa butir telur yang tersisa?', 'butir', [(650, '-', 275)]),
       ('Jarak rumah Dika ke sekolah 820 m. Jarak rumah Tia ke sekolah 465 m. Berapa meter selisihnya?', 'm', [(820, '-', 465)]),
       ('Rina ingin membaca 300 halaman bulan ini. Ia sudah membaca 184 halaman. Berapa halaman lagi yang harus dibaca?', 'halaman', [(300, '-', 184)]),
       ('Panitia menyiapkan 900 kursi. Sebanyak 736 kursi sudah terisi. Berapa kursi yang masih kosong?', 'kursi', [(900, '-', 736)]),
       ('Buku cerita Lia tebalnya 256 halaman. Lia sudah membaca 98 halaman. Berapa halaman yang belum dibaca?', 'halaman', [(256, '-', 98)]),
       ('Ayah membeli 500 bibit ikan lele. Sebanyak 47 bibit mati. Berapa bibit yang masih hidup?', 'bibit', [(500, '-', 47)])]
SC4 = [('Ada 6 kotak donat. Setiap kotak berisi 8 donat. Berapa banyak donat seluruhnya?', 'donat', [(6, 'x', 8)]),
       ('Di aula ada 7 baris kursi. Setiap baris berisi 9 kursi. Berapa banyak kursi di aula?', 'kursi', [(7, 'x', 9)]),
       ('Satu minggu ada 7 hari. Berapa hari dalam 4 minggu?', 'hari', [(4, 'x', 7)]),
       ('Seekor ayam punya 2 kaki. Berapa banyak kaki 15 ekor ayam?', 'kaki', [(15, 'x', 2)]),
       ('Satu bungkus berisi 10 permen. Ibu membeli 9 bungkus. Berapa banyak permen yang dibeli Ibu?', 'permen', [(9, 'x', 10)]),
       ('Doni minum 8 gelas air setiap hari. Berapa gelas air yang diminum Doni dalam 5 hari?', 'gelas', [(5, 'x', 8)])]
SC5 = [('Ada 48 kue. Kue itu dibagi sama banyak ke 6 piring. Berapa kue di setiap piring?', 'kue', [(48, ':', 6)]),
       ('Sebanyak 72 siswa dibagi menjadi 8 kelompok sama banyak. Berapa siswa di setiap kelompok?', 'siswa', [(72, ':', 8)]),
       ('Ada 35 buku. Setiap rak diisi 5 buku. Berapa rak yang diperlukan?', 'rak', [(35, ':', 5)]),
       ('Pita sepanjang 90 cm dipotong-potong. Setiap potong panjangnya 10 cm. Berapa banyak potongan pita?', 'potong', [(90, ':', 10)]),
       ('Sebanyak 56 kelereng dibagi sama banyak kepada 7 anak. Berapa kelereng yang didapat setiap anak?', 'kelereng', [(56, ':', 7)]),
       ('Pak Tani menanam 100 bibit cabai dalam 10 baris sama banyak. Berapa bibit di setiap baris?', 'bibit', [(100, ':', 10)])]
SC6 = [('Ada 24 apel di keranjang. Ibu menambah 18 apel lagi. Berapa apel sekarang?', [(24, '+', 18)]),
       ('Ada 9 meja. Setiap meja punya 4 kaki. Berapa banyak kaki meja?', [(9, 'x', 4)]),
       ('Uang Sinta Rp800. Ia membeli permen Rp500. Berapa sisa uangnya?', [(800, '-', 500)]),
       ('Ada 45 jeruk dibagi rata ke 5 keranjang. Berapa jeruk di setiap keranjang?', [(45, ':', 5)]),
       ('Tinggi Budi 132 cm, tinggi adiknya 98 cm. Berapa selisih tinggi mereka?', [(132, '-', 98)]),
       ('Satu kotak pensil berisi 12 pensil. Berapa pensil dalam 8 kotak?', [(8, 'x', 12)]),
       ('Di kolam ada 64 ikan. Ikan dipindah ke 8 akuarium sama banyak. Berapa ikan setiap akuarium?', [(64, ':', 8)]),
       ('Hari ini 315 orang datang ke pameran, kemarin 287 orang. Berapa orang dalam dua hari?', [(315, '+', 287)])]
SC7 = [('Pak Joko punya 450 bibit pohon. Ia membeli 230 bibit lagi, lalu menanam 380 bibit. Berapa bibit yang belum ditanam?', 'bibit', [(450, '+', 230), ('H', '-', 380)]),
       ('Di perpustakaan ada 640 buku. Sebanyak 175 buku dipinjam, lalu 90 buku dikembalikan. Berapa buku di perpustakaan sekarang?', 'buku', [(640, '-', 175), ('H', '+', 90)]),
       ('Ana punya 125 kelereng. Beni punya 40 kelereng lebih banyak daripada Ana. Berapa kelereng mereka berdua?', 'kelereng', [(125, '+', 40), ('H', '+', 125)]),
       ('Toko kue membuat 600 kue. Pagi hari terjual 245 kue dan siang hari 198 kue. Berapa kue yang belum terjual?', 'kue', [(245, '+', 198), (600, '-', 'H')])]
SC8 = [('Ibu membeli 4 kotak telur. Setiap kotak berisi 12 butir. Di jalan, 7 butir pecah. Berapa butir telur yang masih utuh?', 'butir', [(4, 'x', 12), ('H', '-', 7)]),
       ('Ibu membeli 3 ikat rambutan. Setiap ikat berisi 25 buah. Rambutan dibagi rata kepada 5 anak. Berapa rambutan yang didapat setiap anak?', 'buah', [(3, 'x', 25), ('H', ':', 5)]),
       ('Harga satu buku tulis Rp3.000. Dika membeli 3 buku dan membayar dengan uang Rp10.000. Berapa uang kembaliannya?', 'rupiah', [(3, 'x', 3), (10, '-', 'H')]),
       ('Sebanyak 32 siswa dibagi menjadi 4 kelompok sama banyak. Lalu setiap kelompok mendapat 2 anggota baru. Berapa siswa di setiap kelompok sekarang?', 'siswa', [(32, ':', 4), ('H', '+', 2)])]
SC8_UANG = {2}     # nomor soal (mulai 0) yang dihitung dalam ribuan rupiah
SC9 = [('bagian', 'Dalam satu kotak ada 345 manik merah dan 278 manik biru. Berapa manik seluruhnya?', [(345, '+', 278)]),
       ('banding', 'Tali Sari panjangnya 520 cm. Tali Rudi 185 cm lebih pendek. Berapa panjang tali Rudi?', [(520, '-', 185)]),
       ('kelompok', 'Ada 5 vas. Setiap vas berisi 7 bunga. Berapa bunga seluruhnya?', [(5, 'x', 7)]),
       ('bagi', 'Sebanyak 54 buku dibagi sama banyak ke 6 rak. Berapa buku di setiap rak?', [(54, ':', 6)])]
SC10 = [('Harga sebuah pensil Rp2.000 dan sebuah penghapus Rp1.500. Rina membeli keduanya. Berapa rupiah yang harus dibayar?', 'rupiah', [(2000, '+', 1500)]),
        ('Sebuah bus bisa membawa 9 baris penumpang. Setiap baris 4 orang. Berapa penumpang yang bisa dibawa bus itu?', 'penumpang', [(9, 'x', 4)]),
        ('Di sekolah ada 760 siswa. Sebanyak 395 siswa laki-laki. Berapa banyak siswa perempuan?', 'siswa', [(760, '-', 395)]),
        ('Ayah membawa 84 mangga untuk dibagi sama banyak ke 7 tetangga. Berapa mangga untuk setiap tetangga?', 'mangga', [(84, ':', 7)]),
        ('Kelas Tono mengumpulkan 238 botol bekas minggu ini dan 176 botol minggu lalu. Berapa botol yang terkumpul?', 'botol', [(238, '+', 176)]),
        ('Setiap hari Nisa menabung Rp1.000. Berapa tabungan Nisa setelah 8 hari? Lalu ia membeli buku Rp5.000. Berapa sisa tabungannya?', 'rupiah', [(8, 'x', 1), ('H', '-', 5)])]
SC10_UANG = {0, 5}

def ans(steps, uang=False):
    h, _ = hitung(steps, check=not uang)
    return rb(h) if uang else angka(h)

# ================================================================ blok khusus
def blk_langkah(c, y, b, ybot):
    """contoh lengkap dan kartu berlangkah"""
    T = K.T
    st = sty(11.5, 14.5)
    # contoh
    t, unit_, steps = SC1_CONTOH
    h, out = hitung(steps)
    a, op, bb, r = out[0]
    ch = 118
    card(c, M, y - ch, W - 2 * M, ch, T['tint'], T['mid'], 'Contoh')
    yb0 = para(c, '<b>Soal:</b> ' + t, M + 12, y - 10, W - 2 * M - 110, st)
    lines = [('Diketahui', f'pohon jati {a}, pohon mahoni {bb}'), ('Ditanya', 'banyak pohon seluruhnya'),
             ('Kalimat matematika', f'{a} {OPS[op]} {bb} = {r}'), ('Jadi', f'banyak pohon seluruhnya {r} {unit_}.')]
    yy = yb0 - 14
    for lab, val in lines:
        text(c, M + 14, yy, lab + ':', 11.5, 'CB', T['main']); text(c, M + 140, yy, val, 11.5, 'C'); yy -= 17
    y -= ch + 10
    n = len(b['soal']); gap = 10
    ch = (y - ybot - (n - 1) * gap) / n
    for i, (t, unit_, steps) in enumerate(b['soal']):
        yt = y - i * (ch + gap)
        card(c, M, yt - ch, W - 2 * M, ch)
        number_bubble(c, M + 18, yt - 18, str(i + 1))
        yb_ = para(c, t, M + 38, yt - 9, W - 2 * M - 50, sty(12, 15, 'CB'))
        sp = min(34, (yb_ - (yt - ch) - 30) / 4)
        yy = yb_ - sp
        for lab in ['Diketahui', 'Ditanya']:
            text(c, M + 14, yy, lab + ':', 11.5, 'CB', T['main']); dotline(c, M + 140, W - M - 14, yy - 2); yy -= sp
        text(c, M + 14, yy, 'Kalimat matematika:', 11.5, 'CB', T['main'])
        eq(c, M + 140, yy + 4, ['[]', '()', '[]', '=', '[]'], 13, 48, 22)
        yy -= sp
        text(c, M + 14, yy, 'Jadi,', 11.5, 'CB', T['main']); dotline(c, M + 140, W - M - 14, yy - 2)
    return ybot

def blk_pilihop(c, y, b, ybot):
    rows = b['rows']; rh = (y - ybot) / len(rows)
    for i, (t, steps) in enumerate(rows):
        yt = y - i * rh; mid = yt - rh / 2
        card(c, M, yt - rh + 4, W - 2 * M, rh - 8, white, K.T['mid'])
        number_bubble(c, M + 16, mid, str(i + 1), r=10, size=12)
        para(c, t, M + 32, mid + 15, 268, sty(11.5, 14))
        x = M + 312
        for o in ['+', MINUS, TIMES, DIV]:
            c.setStrokeColor(K.T['main']); c.setLineWidth(1.2); c.setFillColor(K.T['tint']); c.circle(x + 11, mid, 11, stroke=1, fill=1)
            text(c, x + 11, mid - 5, o, 15, 'CB', INK, 'c'); x += 28
        eq(c, x + 6, mid, ['=', '[]'], 13, 58, 24)
    return ybot

def bar(c, x, y, w, h, lab, col, dashed=False):
    c.saveState(); c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(1)
    if dashed: c.setDash(3, 2.5)
    c.rect(x, y, w, h, stroke=1, fill=1); c.restoreState()
    if lab: text(c, x + w / 2, y + h / 2 - 4.5, lab, 12.5, 'CB', INK, 'c')

def brace(c, x0, x1, y, lab, up=False):
    d = 7 if up else -7
    c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.3)
    c.line(x0, y, x0, y + d); c.line(x0, y + d, x1, y + d); c.line(x1, y, x1, y + d)
    c.restoreState()
    text(c, (x0 + x1) / 2, y + d + (4 if up else -14), lab, 12.5, 'CB', K.T['main'], 'c')

def blk_model(c, y, b, ybot):
    rows = b['rows']; gap = 10; cw = (W - 2 * M - gap) / 2
    ch = (y - ybot - gap) / 2
    A = Color(0.80, 0.90, 1.0); B_ = Color(1.0, 0.88, 0.70)
    for i, (kind, t, steps) in enumerate(rows):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 16, yt - 16, str(i + 1), r=10, size=12)
        yb_ = para(c, t, x + 32, yt - 8, cw - 42, sty(11.5, 14))
        h, out = hitung(steps)
        bx = x + 22; bw = cw - 44; by = yb_ - 56; bh = 24
        if kind == 'bagian':
            a, _, bb, _ = out[0]; w1 = bw * a / (a + bb)
            bar(c, bx, by, w1, bh, str(a), A); bar(c, bx + w1, by, bw - w1, bh, str(bb), B_)
            brace(c, bx, bx + bw, by + bh, '?', up=True)
        elif kind == 'banding':
            a, _, bb, _ = out[0]
            bar(c, bx, by + 14, bw, bh, str(a), A); text(c, bx - 4, by + 22, 'Sari', 9.5, 'C', MUTED, 'r')
            w2 = bw * (a - bb) / a
            bar(c, bx, by - 18, w2, bh, '?', B_); bar(c, bx + w2, by - 18, bw - w2, bh, str(bb), white, True)
            text(c, bx - 4, by - 10, 'Rudi', 9.5, 'C', MUTED, 'r')
        elif kind == 'kelompok':
            n, _, k, _ = out[0]
            for j in range(n): bar(c, bx + j * bw / n, by, bw / n, bh, str(k), A)
            brace(c, bx, bx + bw, by + bh, '?', up=True)
        elif kind == 'bagi':
            tot, _, n, _ = out[0]
            for j in range(n): bar(c, bx + j * bw / n, by, bw / n, bh, '?' if j == 0 else '', B_)
            brace(c, bx, bx + bw, by + bh, str(tot), up=True)
        text(c, x + 14, yt - ch + 82, 'Kalimat matematika:', 10.5, 'CB', K.T['main'])
        eq(c, x + 14, yt - ch + 56, ['[]', '()', '[]', '=', '[]'], 12.5, 44, 22)
        eq(c, x + cw - 140, yt - ch + 18, ['Jawab:', '[]'], 11.5, 86, 22)
    return ybot

EXTRA.update(langkah=blk_langkah, pilihop=blk_pilihop, model=blk_model)

def soal_rows(L, uang=set()):
    return [(t, ans(s, i in uang), '' if i in uang else u) for i, (t, u, s) in enumerate(L)]

def soal_key(L, uang=set()):
    return numbered([langkah_str(s) + (' ribu, jadi ' + ans(s, True) if i in uang else '') for i, (t, u, s) in enumerate(L)])

SHEETS = [
 dict(code='SC1', kind='LANGKAH', level='Kelas 3', title='Langkah Menjawab Soal Cerita', sub='Diketahui, ditanya, kalimat matematika, jadi',
      ayo='Baca soal dua kali. Tulis yang diketahui dan yang ditanya. Pilih operasinya, hitung, lalu tulis kalimat jawaban.',
      blok=[dict(t='langkah', soal=SC1, kunci=numbered([f'diketahui kertas {SC1[0][2][0][0]} lembar, dipakai {SC1[0][2][0][2]} lembar; ditanya sisa kertas; {langkah_str(SC1[0][2])}; jadi sisa kertas {ans(SC1[0][2])} lembar',
                                                       f'diketahui 8 kotak, setiap kotak 6 kue; ditanya banyak kue; {langkah_str(SC1[1][2])}; jadi Ibu membeli {ans(SC1[1][2])} kue']))],
      tips='Biasakan anak membaca soal dua kali sebelum menghitung. Kata "tersisa" biasanya berarti pengurangan, dan "setiap kotak berisi" berarti perkalian. Tetapi tetap pikirkan ceritanya, jangan hanya mencari kata kunci.',
      amati='Anak menuliskan yang diketahui dan ditanya, memilih operasi yang tepat, dan menulis kalimat jawaban lengkap dengan satuannya.'),
 dict(code='SC2', kind='TAMBAH KURANG', level='Kelas 3', title='Soal Cerita Penjumlahan', sub='Menggabungkan dan menambah sampai 1.000',
      ayo='Jika dua kumpulan digabung atau ada yang ditambahkan, pakai penjumlahan. Hitung bersusun jika perlu.',
      blok=[dict(t='soal', rows=soal_rows(SC2), kunci=soal_key(SC2))],
      tips='Soal nomor 3 memakai kata "lebih panjang daripada". Gambar dua pita supaya anak melihat bahwa pita biru = pita merah + 89 cm. Minta anak memeriksa jawaban dengan memperkirakan dulu, misalnya 245 + 318 kira-kira 250 + 300 = 550.',
      amati='Anak menjumlahkan bilangan sampai 1.000 dengan menyimpan, dan menulis satuan pada jawaban.'),
 dict(code='SC3', kind='TAMBAH KURANG', level='Kelas 3', title='Soal Cerita Pengurangan', sub='Sisa, selisih, dan kurangnya',
      ayo='Pengurangan dipakai untuk mencari sisa, selisih (beda) dua bilangan, atau berapa lagi yang kurang.',
      blok=[dict(t='soal', rows=soal_rows(SC3), kunci=soal_key(SC3))],
      tips='Soal 2 (selisih) dan soal 3 (berapa lagi) juga dijawab dengan pengurangan, walaupun tidak ada yang hilang. Soal 4 dan 6 memerlukan meminjam dari angka 0, misalnya 900 dikurangi 736. Periksa jawaban dengan penjumlahan: 164 + 736 = 900.',
      amati='Anak mengenali tiga makna pengurangan (sisa, selisih, kurangnya) dan memeriksa jawaban dengan penjumlahan.'),
 dict(code='SC4', kind='KALI BAGI', level='Kelas 3', title='Soal Cerita Perkalian', sub='Kelompok yang sama banyak',
      ayo='Jika ada beberapa kelompok yang isinya sama banyak, pakai perkalian. Contoh: 3 piring, setiap piring 5 kue, jadi 3 \u00d7 5 = 15 kue.',
      blok=[dict(t='soal', rows=soal_rows(SC4), kunci=soal_key(SC4))],
      tips='Minta anak menggambar kelompok kecil jika belum yakin, misalnya 6 kotak berisi 8 titik. Soal 4 (15 \u00d7 2) bisa dihitung sebagai 15 + 15. Soal 5 memakai kelipatan 10 yang mudah.',
      amati='Anak mengenali cerita kelompok sama banyak dan menulis kalimat perkalian yang tepat.'),
 dict(code='SC5', kind='KALI BAGI', level='Kelas 3', title='Soal Cerita Pembagian', sub='Membagi sama banyak',
      ayo='Jika sesuatu dibagi sama banyak, atau dikelompokkan dengan isi yang sama, pakai pembagian. Periksa dengan perkalian.',
      blok=[dict(t='soal', rows=soal_rows(SC5), kunci=soal_key(SC5))],
      tips='Ada dua jenis cerita pembagian. Soal 1, 2, 5, 6: dibagi ke beberapa kelompok, dicari isi setiap kelompok. Soal 3 dan 4: isi setiap kelompok diketahui, dicari banyak kelompok. Periksa jawaban: 8 \u00d7 6 = 48.',
      amati='Anak memakai pembagian untuk kedua jenis cerita dan memeriksa jawaban dengan perkalian.'),
 dict(code='SC6', kind='CAMPURAN', level='Kelas 3-4', title='Pilih Operasinya', sub='Tambah, kurang, kali, atau bagi?',
      ayo='Baca ceritanya. Lingkari operasi yang tepat, lalu tulis jawabannya di kotak.',
      blok=[dict(t='pilihop', rows=SC6, kunci=numbered([langkah_str(s) for _, s in SC6]))],
      tips='Tanyakan pada setiap soal: "Apakah digabung, diambil, dikelompokkan sama banyak, atau dibagi rata?" Soal 3 memakai uang dalam rupiah, jadi jawabannya Rp300. Soal 6 (8 \u00d7 12) bisa dihitung 8 \u00d7 10 + 8 \u00d7 2.',
      amati='Anak memilih operasi yang tepat untuk setiap cerita sebelum menghitung.'),
 dict(code='SC7', kind='DUA LANGKAH', level='Kelas 4', title='Dua Langkah: Tambah dan Kurang', sub='Soal yang perlu dua kali menghitung',
      ayo='Beberapa soal perlu dua langkah. Hitung langkah pertama, tulis hasilnya, lalu pakai hasil itu untuk langkah kedua.',
      blok=[dict(t='soal', rows=soal_rows(SC7), kunci=soal_key(SC7))],
      tips='Minta anak menulis dua kalimat matematika di baris "Cara". Soal 3: cari dulu kelereng Beni (125 + 40), lalu jumlahkan dengan kelereng Ana. Soal 4 juga bisa dihitung 600 \u2212 245 \u2212 198, hasilnya sama.',
      amati='Anak membagi soal menjadi dua langkah dan memakai hasil langkah pertama dengan benar.'),
 dict(code='SC8', kind='DUA LANGKAH', level='Kelas 4', title='Dua Langkah: Kali dan Bagi', sub='Perkalian atau pembagian, lalu tambah atau kurang',
      ayo='Cari dulu yang bisa dihitung, misalnya banyak semua telur. Setelah itu lanjutkan ke langkah kedua.',
      blok=[dict(t='soal', rows=soal_rows(SC8, SC8_UANG), kunci=soal_key(SC8, SC8_UANG))],
      tips='Soal 3 memakai ribuan sebagai satuan: 3 buku \u00d7 Rp3.000 = 9 ribu, lalu 10 ribu \u2212 9 ribu = 1 ribu, jadi kembaliannya Rp1.000. Soal 2: hitung dulu semua rambutan (3 \u00d7 25), baru dibagi 5.',
      amati='Anak menyelesaikan soal dua langkah yang memakai perkalian atau pembagian, termasuk soal uang.'),
 dict(code='SC9', kind='LANGKAH', level='Kelas 3-4', title='Gambar Model Batang', sub='Memahami soal dengan gambar batang',
      ayo='Gambar batang membantu melihat isi soal. Tanda ? menunjukkan bagian yang dicari. Lihat batangnya, tulis kalimat matematika, lalu jawab.',
      blok=[dict(t='model', rows=SC9, kunci=numbered([langkah_str(s) for _, _, s in SC9]))],
      tips='Model batang: dua bagian digabung (soal 1), dua batang dibandingkan (soal 2), kelompok sama banyak (soal 3), dan dibagi sama rata (soal 4). Ajak anak menggambar model batang sendiri untuk soal cerita lain.',
      amati='Anak membaca model batang dan menghubungkannya dengan operasi yang tepat.'),
 dict(code='SC10', kind='CAMPURAN', level='Kelas 3-4', title='Soal Cerita Campuran', sub='Latihan semua operasi, termasuk uang',
      ayo='Pakai langkah yang sudah dipelajari: baca, tulis yang diketahui dan ditanya, pilih operasi, hitung, lalu tulis jawaban.',
      blok=[dict(t='soal', rows=soal_rows(SC10, SC10_UANG), kunci=soal_key(SC10, SC10_UANG))],
      tips='Soal 1 dan 6 memakai uang. Untuk soal 1, Rp2.000 + Rp1.500 bisa dihitung 2 ribu + 1 ribu 5 ratus. Soal 6 adalah soal dua langkah: tabungan 8 hari dulu, baru dikurangi harga buku.',
      amati='Anak menyelesaikan soal cerita campuran dengan teliti dan menulis jawaban beserta satuannya.'),
]
for s in SHEETS: s['fn'] = sheet_fn

# ================================================================ pemeriksaan
def cek():
    hitung(SC1_CONTOH[2]); [hitung(s) for _, _, s in SC1]
    for L in (SC2, SC3, SC4, SC5, SC7): [hitung(s) for _, _, s in L]
    [hitung(s) for _, s in SC6]; [hitung(s) for _, _, s in SC9]
    for i, (_, _, s) in enumerate(SC8): hitung(s, check=i not in SC8_UANG)
    for i, (_, _, s) in enumerate(SC10): hitung(s, check=i not in SC10_UANG)
    got = {k: [hitung(s, False)[0] for *_, s in L] for k, L in [('SC2', SC2), ('SC3', SC3), ('SC4', SC4), ('SC5', SC5), ('SC7', SC7), ('SC8', SC8), ('SC10', SC10)]}
    want = {'SC2': [563, 813, 245, 263, 625, 745], 'SC3': [375, 355, 116, 164, 158, 453], 'SC4': [48, 63, 28, 30, 90, 40],
            'SC5': [8, 9, 7, 9, 8, 10], 'SC7': [300, 555, 290, 157], 'SC8': [41, 15, 1, 10], 'SC10': [3500, 36, 365, 12, 414, 3]}
    assert got == want, got
    assert [hitung(s)[0] for _, s in SC6] == [42, 36, 300, 9, 34, 96, 8, 602]
    assert [hitung(s)[0] for _, _, s in SC9] == [623, 335, 35, 9]
    # soal uang di bawah Rp10.000
    assert ans(SC8[2][2], True) == 'Rp1.000' and ans(SC10[5][2], True) == 'Rp3.000' and angka(hitung(SC10[0][2], False)[0]) == '3.500'
    return True

SC10_ROWS = soal_rows(SC10, SC10_UANG)
SC10_ROWS[0] = (SC10[0][0], rp(3500), '')
SHEETS[9]['blok'][0]['rows'] = SC10_ROWS
SHEETS[9]['blok'][0]['kunci'] = numbered(['2.000 + 1.500 = 3.500, jadi Rp3.500'] + [langkah_str(s) for *_, s in SC10[1:5]] + ['8 \u00d7 1 = 8 ribu, lalu 8 \u2212 5 = 3 ribu, jadi Rp3.000'])
SHEETS[7]['blok'][0]['kunci'] = numbered([langkah_str(s) if i not in SC8_UANG else '3 \u00d7 3 = 9 ribu, lalu 10 \u2212 9 = 1 ribu, jadi Rp1.000' for i, (_, _, s) in enumerate(SC8)])
SHEETS[0]['_key'] = key_text_for(SHEETS, None)

def build_cover(c):
    K.T = K.themes['LANGKAH']
    band = 320
    c.setFillColor(Color(0.28, 0.18, 0.45)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.78, 0.25))
    text(c, M + 4, H - 116, 'Soal Cerita', 44, 'CB', white)
    text(c, M + 4, H - 158, 'Matematika', 44, 'CB', white)
    text(c, M + 4, H - 190, 'Tambah, kurang, kali, dan bagi', 16, 'C', white)
    text(c, M + 4, H - 216, '10 lembar  \u00b7  kelas 3-4  \u00b7  kunci dan panduan', 13.5, 'CB', Color(0.86, 0.78, 1.0))
    c.setFillColor(white); c.roundRect(W - M - 210, H - band + 24, 210, 230, 10, stroke=0, fill=1)
    K.T = K.themes['KALI BAGI']
    for j in range(4): bar(c, W - M - 190 + j * 42.5, H - band + 150, 42.5, 26, '6', Color(0.80, 0.90, 1.0))
    brace(c, W - M - 190, W - M - 20, H - band + 176, '?', up=True)
    text(c, W - M - 105, H - band + 118, '4 kotak, setiap kotak 6 kue', 11, 'C', INK, 'c')
    text(c, W - M - 105, H - band + 80, '4 \u00d7 6 = 24', 20, 'CB', K.T['main'], 'c')
    text(c, W - M - 105, H - band + 52, 'Jadi, ada 24 kue.', 12, 'CB', INK, 'c')
    K.T = K.themes['LANGKAH']
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Mulai dari SC1: langkah diketahui, ditanya, kalimat matematika, dan jadi.<br/>'
            '2. SC2-SC5 untuk kelas 3: satu operasi. SC6 dan SC9: memilih operasi dan model batang.<br/>'
            '3. SC7-SC8 untuk kelas 4: soal dua langkah. SC10: latihan campuran, termasuk uang.<br/>'
            '4. Satu lembar sekitar 20-30 menit. Kunci, cara, dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Batas bilangan mengikuti Matematika fase B Kurikulum Merdeka: penjumlahan dan pengurangan sampai 1.000, perkalian dan pembagian sampai 100, '
            'dan uang dengan ribuan sebagai satuan. Lembar ini tidak mengulang soal cerita di seri Perkalian dan Pembagian SD dan Penjumlahan dan Pengurangan SD. '
            'Semua jawaban dihitung ulang dengan program sebelum lembar ini dibuat.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    build_all(sys.argv[1], SHEETS, 'Soal Cerita Matematika', 'Soal-Cerita-Matematika', build_cover)
