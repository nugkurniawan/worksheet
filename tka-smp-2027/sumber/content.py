# -*- coding: utf-8 -*-
# Isi 10 worksheet Latihan Model TKA SMP/MTs 2027 (kelas 9).
# Jenis soal: mc (pilihan ganda, 1 jawaban), mcm (pilih semua yang benar), tf (Benar/Salah)
# Opsi pecahan ditulis ('f', pembilang, penyebut). Pangkat ditulis dengan <super>.
# Cakupan mengikuti kisi-kisi TKA SMP (Permendikdasmen No. 9 Tahun 2025, dirangkum tirto.id):
#   Matematika: bilangan, aljabar, geometri dan pengukuran, data dan peluang.
#   Bahasa Indonesia: teks informasi dan teks fiksi.

def F(n, d): return ('f', n, d)
def p(b, e): return f'{b}<super>{e}</super>'

SHEETS = []

# ------------------------------------------------------------------ M1
SHEETS.append(dict(
 code='M1', kind='NUMERASI', title='Pangkat, Akar, dan Notasi Ilmiah',
 materi='Bilangan real: bilangan bulat, perpangkatan, bentuk akar, notasi ilmiah, bilangan irasional',
 tips='Ingat tiga sifat pangkat: kalikan berarti pangkat dijumlah, bagi berarti pangkat dikurang, dan (−3)<super>2</super> berbeda dengan −3<super>2</super>. Tulis sifat itu di pojok kertas sebelum mengerjakan.',
 A=[
  dict(t='mc', q=f'Hasil dari <font size="14"><b>{p(2,5)} × {p(2,3)} : {p(2,4)}</b></font> adalah ...',
       opts=['8', '16', '32', '64'], ans=1,
       why='Pangkat dijumlah lalu dikurang: 2<super>5 + 3 − 4</super> = 2<super>4</super> = 16.'),
  dict(t='mc', q='Bentuk paling sederhana dari <font size="14"><b>√72</b></font> adalah ...',
       opts=['2√18', '3√8', '6√2', '8√3'], ans=2,
       why='72 = 36 × 2, jadi √72 = √36 × √2 = 6√2. Bentuk 2√18 dan 3√8 nilainya sama, tetapi belum paling sederhana.'),
  dict(t='mc', q='Bilangan <b>0,00045</b> jika ditulis dalam notasi ilmiah (bentuk baku) adalah ...',
       opts=['4,5 × ' + p(10, '−3'), '4,5 × ' + p(10, '−4'), '4,5 × ' + p(10, '−5'), '45 × ' + p(10, 4)], ans=1,
       why='Koma digeser 4 tempat ke kanan agar menjadi 4,5, maka pangkatnya −4: 0,00045 = 4,5 × 10<super>−4</super>.'),
  dict(t='mc', q=f'Hasil dari <font size="14"><b>{p("(−3)", 2)} − {p(3, 2)}</b></font> adalah ...',
       opts=['−18', '0', '9', '18'], ans=1,
       why='(−3)<super>2</super> = 9 dan 3<super>2</super> = 9. Jadi 9 − 9 = 0.'),
  dict(t='mc', q='Urutan bilangan berikut dari yang <b>terkecil</b> adalah ...<br/><b>−0,5&nbsp;&nbsp;&nbsp;&nbsp;−3/4&nbsp;&nbsp;&nbsp;&nbsp;0,7&nbsp;&nbsp;&nbsp;&nbsp;2/3</b>',
       opts=['−0,5;  −3/4;  2/3;  0,7', '−3/4;  −0,5;  2/3;  0,7', '−3/4;  −0,5;  0,7;  2/3', '−0,5;  −3/4;  0,7;  2/3'], ans=1,
       why='Ubah ke desimal: −3/4 = −0,75; −0,5; 2/3 ≈ 0,67; 0,7. Bilangan negatif yang lebih jauh dari nol lebih kecil.'),
 ],
 B=[
  dict(t='mc', q='Jarak Bumi ke Matahari sekitar <b>1,5 × ' + p(10, 8) + ' km</b>. Cahaya merambat sekitar <b>3 × ' + p(10, 5) + ' km per detik</b>. Waktu yang diperlukan cahaya Matahari untuk sampai ke Bumi sekitar ...',
       opts=['50 detik', '500 detik', '5.000 detik', '50.000 detik'], ans=1,
       why='Waktu = jarak : kecepatan = (1,5 × 10<super>8</super>) : (3 × 10<super>5</super>) = 0,5 × 10<super>3</super> = 500 detik, kira-kira 8 menit 20 detik.'),
  dict(t='mcm', q='Bilangan mana saja yang merupakan <b>bilangan irasional</b>? <b>Centang semua jawaban yang benar.</b>',
       opts=['√2', 'π', '√16', '0,333...', '√5'], ans=[0, 1, 4],
       why='Bilangan irasional tidak dapat ditulis sebagai pecahan a/b. √16 = 4 dan 0,333... = 1/3 termasuk bilangan rasional.'),
  dict(t='tf', q='Sebuah virus berukuran <b>1 × ' + p(10, '−7') + ' m</b>, sedangkan sebuah bakteri berukuran <b>2 × ' + p(10, '−6') + ' m</b>. Centang <b>Benar</b> atau <b>Salah</b>.',
       rows=[('Panjang bakteri 20 kali panjang virus.', True),
             ('1 × 10<super>−7</super> m sama dengan 0,000001 m.', False),
             ('Virus berukuran lebih besar daripada bakteri.', False),
             ('Jika 1.000 virus dijajarkan, panjangnya 1 × 10<super>−4</super> m.', True)],
       why='(2 × 10<super>−6</super>) : (1 × 10<super>−7</super>) = 20. 10<super>−7</super> = 0,0000001 (bukan 0,000001). Virus lebih kecil. 1.000 × 10<super>−7</super> = 10<super>−4</super>.'),
  dict(t='mc', q='Sebuah ubin persegi memiliki luas <b>48 cm²</b>. Keliling ubin tersebut adalah ...',
       opts=['4√3 cm', '8√3 cm', '16√3 cm', '48 cm'], ans=2,
       why='Sisi = √48 = √16 × √3 = 4√3 cm. Keliling = 4 × 4√3 = 16√3 cm.'),
  dict(t='mc', q='Suhu di puncak gunung pada pagi hari <b>−4°C</b>. Siang hari suhu naik <b>11°C</b>, lalu malam hari turun <b>9°C</b> dari suhu siang. Suhu pada malam hari adalah ...',
       opts=['−24°C', '−2°C', '2°C', '6°C'], ans=1,
       why='−4 + 11 = 7°C pada siang hari. 7 − 9 = −2°C pada malam hari.'),
 ]))

# ------------------------------------------------------------------ M2
SHEETS.append(dict(
 code='M2', kind='NUMERASI', title='Harga, Bunga, dan Skala',
 materi='Bilangan: perbandingan senilai dan berbalik nilai, skala, persen, untung-rugi, bunga tunggal',
 tips='Sebelum menghitung, tanyakan: kalau yang satu bertambah, yang lain ikut bertambah atau justru berkurang? Itu cara cepat membedakan perbandingan senilai dan berbalik nilai.',
 A=[
  dict(t='mc', q='Skala sebuah peta <b>1 : 250.000</b>. Jarak dua kota pada peta <b>6 cm</b>. Jarak sebenarnya kedua kota adalah ...',
       opts=['1,5 km', '15 km', '25 km', '150 km'], ans=1,
       why='Jarak sebenarnya = 6 × 250.000 = 1.500.000 cm = 15 km (1 km = 100.000 cm).'),
  dict(t='mc', q='Harga <b>3 buku</b> tulis Rp13.500. Harga <b>8 buku</b> yang sama adalah ...',
       opts=['Rp32.000', 'Rp36.000', 'Rp40.500', 'Rp45.000'], ans=1,
       why='Harga 1 buku = Rp13.500 : 3 = Rp4.500. Harga 8 buku = 8 × Rp4.500 = Rp36.000.'),
  dict(t='mc', q='Sebuah pekerjaan dapat diselesaikan <b>12 orang</b> dalam <b>10 hari</b>. Jika dikerjakan <b>15 orang</b> dengan kecepatan kerja yang sama, pekerjaan itu selesai dalam ...',
       opts=['6 hari', '8 hari', '9 hari', '12,5 hari'], ans=1,
       why='Perbandingan berbalik nilai: 12 × 10 = 15 × n, jadi n = 120 : 15 = 8 hari.'),
  dict(t='mc', q='Pedagang membeli tas seharga <b>Rp80.000</b> dan menjualnya <b>Rp92.000</b>. Persentase keuntungannya adalah ...',
       opts=['12%', '13%', '15%', '20%'], ans=2,
       why='Untung = Rp12.000. Persen untung = 12.000 : 80.000 × 100% = 15% (dihitung dari harga beli).'),
  dict(t='mc', q='Raka menabung <b>Rp2.000.000</b> di bank dengan bunga tunggal <b>6% per tahun</b>. Besar bunga setelah <b>8 bulan</b> adalah ...',
       opts=['Rp80.000', 'Rp96.000', 'Rp120.000', 'Rp160.000'], ans=0,
       why='Bunga 1 tahun = 6% × Rp2.000.000 = Rp120.000. Bunga 8 bulan = 8/12 × Rp120.000 = Rp80.000.'),
 ],
 B=[
  dict(t='mcm', q='Resep kue untuk <b>12 orang</b> memerlukan <b>300 g tepung</b> dan <b>4 butir telur</b>. Bu Ani ingin membuat kue untuk <b>30 orang</b>. Pernyataan mana saja yang benar? <b>Centang semua jawaban yang benar.</b>',
       opts=['Tepung yang diperlukan 750 g', 'Telur yang diperlukan 10 butir', 'Tepung yang diperlukan 900 g', 'Telur yang diperlukan 12 butir', 'Semua bahan dikalikan 2,5'], ans=[0, 1, 4],
       why='30 : 12 = 2,5. Tepung 300 × 2,5 = 750 g dan telur 4 × 2,5 = 10 butir.'),
  dict(t='mc', q='Harga sebuah sepatu <b>Rp250.000</b>. Toko A memberi diskon 20%, lalu diskon lagi 10% dari harga setelah diskon pertama. Toko B memberi diskon 30% sekaligus. Pernyataan yang benar adalah ...',
       opts=['Toko A lebih murah, harganya Rp175.000', 'Toko B lebih murah, selisihnya Rp5.000', 'Harga di kedua toko sama, yaitu Rp175.000', 'Toko A lebih murah, selisihnya Rp5.000'], ans=1,
       why='Toko A: 250.000 × 0,8 = 200.000, lalu 200.000 × 0,9 = Rp180.000. Toko B: 250.000 × 0,7 = Rp175.000. Toko B lebih murah Rp5.000. Diskon 20% + 10% bertahap tidak sama dengan diskon 30%.'),
  dict(t='tf', q='Motor Pak Udin menghabiskan <b>1 liter</b> bensin untuk <b>45 km</b>. Jarak rumah ke kantornya <b>9 km</b>, dan ia pergi-pulang <b>5 hari</b> dalam seminggu. Misalkan harga bensin <b>Rp10.000 per liter</b>. Centang <b>Benar</b> atau <b>Salah</b>.',
       rows=[('Setiap hari kerja, bensin yang terpakai untuk pergi-pulang 0,4 liter.', True),
             ('Dalam seminggu, bensin yang terpakai 2 liter.', True),
             ('Biaya bensin seminggu Rp25.000.', False),
             ('Jarak tempuh dan bensin yang terpakai termasuk perbandingan berbalik nilai.', False)],
       why='Sehari 18 km : 45 = 0,4 liter. Seminggu 5 × 0,4 = 2 liter = Rp20.000. Makin jauh jarak, makin banyak bensin: perbandingan senilai.'),
  dict(t='mc', q='Bu Rina meminjam uang di koperasi <b>Rp6.000.000</b> dengan bunga tunggal <b>1% per bulan</b>. Pinjaman dan bunganya dicicil sama besar selama <b>12 bulan</b>. Besar cicilan setiap bulan adalah ...',
       opts=['Rp500.000', 'Rp560.000', 'Rp572.000', 'Rp620.000'], ans=1,
       why='Bunga 12 bulan = 12 × 1% × 6.000.000 = Rp720.000. Total = Rp6.720.000. Cicilan = 6.720.000 : 12 = Rp560.000.'),
  dict(t='mc', q='Jarak sebenarnya dua kota <b>45 km</b>. Pada peta, jarak kedua kota <b>9 cm</b>. Skala peta tersebut adalah ...',
       opts=['1 : 5.000', '1 : 50.000', '1 : 500.000', '1 : 5.000.000'], ans=2,
       why='45 km = 4.500.000 cm. Skala = 9 : 4.500.000 = 1 : 500.000.'),
 ]))

# ------------------------------------------------------------------ M3
SHEETS.append(dict(
 code='M3', kind='NUMERASI', title='Persamaan dan Pertidaksamaan',
 materi='Aljabar: bentuk aljabar, persamaan dan pertidaksamaan linear satu variabel, sistem persamaan linear dua variabel',
 tips='Untuk soal cerita, tulis dulu "misalkan x = ..." sebelum menghitung. Setelah dapat jawaban, masukkan kembali ke soal untuk memastikan hasilnya cocok.',
 A=[
  dict(t='mc', q='Bentuk sederhana dari <font size="14"><b>3(2x − 4) − (x − 5)</b></font> adalah ...',
       opts=['5x − 17', '5x − 7', '5x + 1', '7x − 7'], ans=1,
       why='6x − 12 − x + 5 = 5x − 7. Tanda minus di depan kurung mengubah −5 menjadi +5.'),
  dict(t='mc', q='Penyelesaian dari <font size="14"><b>4x − 7 = 2x + 9</b></font> adalah ...',
       opts=['x = 1', 'x = 4', 'x = 8', 'x = 16'], ans=2,
       why='4x − 2x = 9 + 7, sehingga 2x = 16 dan x = 8.'),
  dict(t='mc', q='Hasil dari <font size="14"><b>(x + 3)(x − 5)</b></font> adalah ...',
       opts=['x<super>2</super> − 2x − 15', 'x<super>2</super> + 2x − 15', 'x<super>2</super> − 8x − 15', 'x<super>2</super> − 2x + 15'], ans=0,
       why='x × x + x × (−5) + 3 × x + 3 × (−5) = x<super>2</super> − 5x + 3x − 15 = x<super>2</super> − 2x − 15.'),
  dict(t='mc', q='Himpunan penyelesaian dari <b>3x − 5 &lt; 10</b>, dengan x bilangan asli, adalah ...',
       opts=['{1, 2, 3, 4}', '{1, 2, 3, 4, 5}', '{0, 1, 2, 3, 4}', '{5, 6, 7, ...}'], ans=0,
       why='3x &lt; 15, jadi x &lt; 5. Bilangan asli yang kurang dari 5: 1, 2, 3, 4. Angka 5 tidak termasuk dan 0 bukan bilangan asli.'),
  dict(t='mc', q='Diketahui <b>x + y = 12</b> dan <b>x − y = 4</b>. Nilai <b>2x + y</b> adalah ...',
       opts=['16', '20', '24', '28'], ans=1,
       why='Jumlahkan kedua persamaan: 2x = 16, jadi x = 8 dan y = 4. Nilai 2x + y = 16 + 4 = 20.'),
 ],
 B=[
  dict(t='mc', q='Harga <b>2 pensil dan 3 buku</b> Rp19.000. Harga <b>1 pensil dan 2 buku</b> Rp12.000. Harga <b>1 pensil dan 1 buku</b> adalah ...',
       opts=['Rp6.000', 'Rp7.000', 'Rp8.000', 'Rp9.000'], ans=1,
       why='Dari persamaan kedua, p = 12.000 − 2b. Substitusi: 2(12.000 − 2b) + 3b = 19.000, sehingga b = 5.000 dan p = 2.000. Jumlahnya Rp7.000.'),
  dict(t='mc', q='Keliling sebuah kebun berbentuk persegi panjang <b>54 m</b>. Panjangnya <b>5 m lebih</b> dari lebarnya. Luas kebun tersebut adalah ...',
       opts=['154 m²', '176 m²', '180 m²', '216 m²'], ans=1,
       why='2(l + 5 + l) = 54, jadi 4l + 10 = 54 dan l = 11 m, p = 16 m. Luas = 16 × 11 = 176 m².'),
  dict(t='mcm', q='Dani membawa uang <b>Rp50.000</b>. Ia ingin membeli beberapa buku tulis seharga <b>Rp4.500</b> per buah, dan sisa uangnya paling sedikit <b>Rp10.000</b> untuk ongkos pulang. Misalkan banyak buku adalah n. Pernyataan mana saja yang benar? <b>Centang semua jawaban yang benar.</b>',
       opts=['50.000 − 4.500n ≥ 10.000', '4.500n ≤ 40.000', 'Dani dapat membeli 9 buku', 'Dani paling banyak membeli 8 buku', '4.500n ≥ 40.000'], ans=[0, 1, 3],
       why='Sisa uang minimal Rp10.000, jadi 50.000 − 4.500n ≥ 10.000 atau 4.500n ≤ 40.000. n ≤ 8,8 sehingga paling banyak 8 buku. 9 buku = Rp40.500, sisa hanya Rp9.500.'),
  dict(t='tf', q='Tarif taksi terdiri atas biaya awal <b>Rp7.000</b> ditambah <b>Rp4.000 per km</b>. Centang <b>Benar</b> atau <b>Salah</b>.',
       rows=[('Biaya perjalanan 5 km adalah Rp27.000.', True),
             ('Penumpang yang membayar Rp43.000 menempuh 9 km.', True),
             ('Biaya perjalanan 10 km sama dengan dua kali biaya perjalanan 5 km.', False),
             ('Rumus biayanya T = 4.000 + 7.000k, dengan k jarak dalam km.', False)],
       why='Rumusnya T = 7.000 + 4.000k. 5 km: Rp27.000. (43.000 − 7.000) : 4.000 = 9 km. 10 km: Rp47.000, bukan 2 × 27.000 = Rp54.000, karena biaya awal hanya dihitung sekali.'),
  dict(t='mc', q='Umur ayah sekarang <b>3 kali</b> umur Rina. <b>12 tahun lagi</b>, umur ayah menjadi <b>2 kali</b> umur Rina. Umur Rina sekarang adalah ...',
       opts=['10 tahun', '12 tahun', '14 tahun', '16 tahun'], ans=1,
       why='Misalkan umur Rina r. 3r + 12 = 2(r + 12), sehingga 3r + 12 = 2r + 24 dan r = 12 tahun. Cek: ayah 36, 12 tahun lagi 48 = 2 × 24.'),
 ]))

# ------------------------------------------------------------------ M4
SHEETS.append(dict(
 code='M4', kind='NUMERASI', title='Fungsi, Grafik, dan Pola',
 materi='Aljabar: relasi dan fungsi, gradien dan persamaan garis, barisan aritmetika dan geometri',
 tips='Untuk soal pola, tulis tiga suku pertama dalam tabel, lalu cari selisih atau rasionya. Untuk grafik garis, baca dulu titik potong dengan sumbu-y.',
 A=[
  dict(t='mc', q='Diketahui fungsi <b>f(x) = 3x − 5</b>. Nilai <b>f(−2)</b> adalah ...',
       opts=['−11', '−1', '1', '11'], ans=0,
       why='f(−2) = 3 × (−2) − 5 = −6 − 5 = −11.'),
  dict(t='mc', q='Relasi berikut yang merupakan <b>fungsi</b> dari himpunan {1, 2, 3} ke himpunan {a, b, c} adalah ...',
       opts=['{(1, a), (1, b), (2, c)}', '{(1, a), (2, b), (3, a)}', '{(1, a), (2, a), (2, b)}', '{(1, b), (3, c), (1, c)}'], ans=1,
       why='Fungsi memasangkan setiap anggota daerah asal tepat satu kali. Relasi {(1, a), (2, b), (3, a)} memenuhi; anggota daerah hasil boleh dipakai dua kali. Pilihan lain memasangkan 1 atau 2 dua kali, atau ada anggota yang tidak punya pasangan.'),
  dict(t='mc', q='Suku ke-20 dari barisan <b>5, 9, 13, 17, ...</b> adalah ...',
       opts=['77', '80', '81', '85'], ans=2,
       why='Beda = 4. U<sub>20</sub> = 5 + (20 − 1) × 4 = 5 + 76 = 81.'),
  dict(t='mc', q='Gradien garis yang melalui titik <b>(2, 3)</b> dan <b>(6, 11)</b> adalah ...',
       opts=[F(1, 2), '2', '−2', '4'], ans=1,
       why='m = (11 − 3) : (6 − 2) = 8 : 4 = 2.'),
  dict(t='mc', q='Fungsi <b>f(x) = ax + b</b> memiliki nilai <b>f(1) = 5</b> dan <b>f(3) = 11</b>. Nilai <b>f(5)</b> adalah ...',
       opts=['15', '16', '17', '18'], ans=2,
       why='f(3) − f(1) = 2a = 6, jadi a = 3 dan b = 2. f(5) = 3 × 5 + 2 = 17.'),
 ],
 B_intro=('table', 'Tagihan air PDAM sebuah rumah (contoh)', ['Pemakaian air', 'Tagihan'],
          [['0 m³', 'Rp15.000'], ['10 m³', 'Rp35.000'], ['20 m³', 'Rp55.000'], ['30 m³', 'Rp75.000']]),
 B=[
  dict(t='mc', q='Tagihan pada tabel naik dengan pola tetap. Jika x adalah pemakaian air (m³), rumus tagihannya adalah ...',
       opts=['f(x) = 15.000x + 2.000', 'f(x) = 2.000x + 15.000', 'f(x) = 20.000x + 15.000', 'f(x) = 3.500x'], ans=1,
       why='Setiap tambah 10 m³, tagihan naik Rp20.000, jadi Rp2.000 per m³. Saat 0 m³ tagihan Rp15.000 (biaya tetap). f(x) = 2.000x + 15.000.'),
  dict(t='tf', q='Gunakan tabel tagihan air di atas. Centang <b>Benar</b> atau <b>Salah</b>.',
       rows=[('Ada biaya tetap Rp15.000 walaupun air tidak dipakai.', True),
             ('Pemakaian 25 m³ ditagih Rp65.000.', True),
             ('Tagihan naik Rp20.000 untuk setiap tambahan 1 m³.', False),
             ('Tagihan Rp95.000 berarti pemakaian air 40 m³.', True)],
       why='f(25) = 50.000 + 15.000 = Rp65.000. Kenaikan per 1 m³ hanya Rp2.000. f(40) = 80.000 + 15.000 = Rp95.000.'),
  dict(t='mc', q='Meja disusun berjajar memanjang. Satu meja dikelilingi <b>6 kursi</b>, dua meja <b>10 kursi</b>, tiga meja <b>14 kursi</b>, dan seterusnya. Jika disusun <b>15 meja</b>, banyak kursi adalah ...',
       opts=['60', '62', '64', '90'], ans=1,
       why='Polanya bertambah 4: U<sub>n</sub> = 4n + 2. U<sub>15</sub> = 60 + 2 = 62. Pilihan 90 (15 × 6) salah karena kursi di sambungan meja hilang.'),
  dict(t='mcm', q='Perhatikan barisan <b>2, 6, 18, 54, ...</b> Pernyataan mana saja yang benar? <b>Centang semua jawaban yang benar.</b>',
       opts=['Rasionya 3', 'Suku ke-6 adalah 486', 'Suku ke-5 adalah 108', 'Jumlah 4 suku pertama adalah 80', 'Barisan ini barisan aritmetika'], ans=[0, 1, 3],
       why='Setiap suku dikali 3 (barisan geometri). U<sub>5</sub> = 162 dan U<sub>6</sub> = 486. 2 + 6 + 18 + 54 = 80.'),
  dict(t='mc', q='Perhatikan grafik garis <b>g</b> di samping. Persamaan garis g adalah ...',
       fig=('coord', (0, 4), (2, 0)),
       opts=['y = 2x + 4', 'y = −2x + 4', 'y = 4x + 2', 'y = −½x + 4'], ans=1,
       why='Garis memotong sumbu-y di (0, 4) dan sumbu-x di (2, 0). Gradien = (0 − 4) : (2 − 0) = −2. Persamaannya y = −2x + 4.'),
 ]))

# ------------------------------------------------------------------ M5
SHEETS.append(dict(
 code='M5', kind='NUMERASI', title='Bangun Datar dan Bangun Ruang',
 materi='Geometri dan pengukuran: Pythagoras, sudut, lingkaran, kesebangunan, transformasi, tabung dan kerucut',
 tips='Gambar sketsa kecil untuk setiap soal cerita geometri, lalu tulis ukuran yang diketahui pada gambar. Hafalkan tripel Pythagoras 3-4-5, 5-12-13, dan 8-15-17.',
 A=[
  dict(t='mc', q='Perhatikan segitiga siku-siku di samping. Panjang sisi miring <b>c</b> adalah ...',
       fig=('righttri', '12 cm', '9 cm', 'c'),
       opts=['13 cm', '15 cm', '17 cm', '21 cm'], ans=1,
       why='c<super>2</super> = 9<super>2</super> + 12<super>2</super> = 81 + 144 = 225, jadi c = 15 cm.'),
  dict(t='mc', q='Dua sudut saling <b>berpelurus</b>. Besar sudut pertama <b>(2x + 15)°</b> dan sudut kedua <b>(x + 15)°</b>. Besar sudut yang <b>lebih besar</b> adalah ...',
       opts=['50°', '65°', '115°', '130°'], ans=2,
       why='Sudut berpelurus berjumlah 180°: 3x + 30 = 180, jadi x = 50. Sudut pertama 115° dan sudut kedua 65°.'),
  dict(t='mc', q='Luas lingkaran yang berdiameter <b>14 cm</b> adalah ... (π = 22/7)',
       opts=['44 cm²', '154 cm²', '308 cm²', '616 cm²'], ans=1,
       why='Jari-jari 7 cm. Luas = 22/7 × 7 × 7 = 154 cm². Jawaban 616 cm² didapat jika diameter dipakai sebagai jari-jari.'),
  dict(t='mc', q='Titik <b>A(3, −2)</b> dicerminkan terhadap <b>sumbu-x</b>. Bayangan titik A adalah ...',
       opts=['(3, 2)', '(−3, −2)', '(−3, 2)', '(−2, 3)'], ans=0,
       why='Pencerminan terhadap sumbu-x: (x, y) menjadi (x, −y). Jadi A\'(3, 2).'),
  dict(t='mc', q='Volume tabung dengan jari-jari alas <b>7 cm</b> dan tinggi <b>10 cm</b> adalah ... (π = 22/7)',
       opts=['440 cm³', '1.540 cm³', '3.080 cm³', '4.620 cm³'], ans=1,
       why='V = π × r<super>2</super> × t = 22/7 × 49 × 10 = 1.540 cm³.'),
 ],
 B=[
  dict(t='mc', q='Sebuah tangga sepanjang <b>13 m</b> disandarkan pada dinding tegak. Kaki tangga berjarak <b>5 m</b> dari dinding. Tinggi ujung atas tangga dari tanah adalah ...',
       fig=('ladder',),
       opts=['8 m', '12 m', '14 m', '18 m'], ans=1,
       why='Tinggi = √(13<super>2</super> − 5<super>2</super>) = √(169 − 25) = √144 = 12 m.'),
  dict(t='mc', q='Pada saat yang sama, bayangan tiang bendera <b>6 m</b> dan bayangan tongkat setinggi <b>1,5 m</b> adalah <b>2 m</b>. Tinggi tiang bendera adalah ...',
       opts=['4 m', '4,5 m', '8 m', '9 m'], ans=1,
       why='Kesebangunan: tinggi tiang : 6 = 1,5 : 2. Tinggi tiang = 6 × 1,5 : 2 = 4,5 m.'),
  dict(t='mcm', q='Kaleng susu berbentuk tabung memiliki diameter <b>10 cm</b> dan tinggi <b>14 cm</b> (π = 3,14). Pernyataan mana saja yang benar? <b>Centang semua jawaban yang benar.</b>',
       opts=['Jari-jari kaleng 5 cm', 'Volume kaleng 1.099 cm³', 'Luas selimut kaleng 439,6 cm²', 'Volume kaleng 4.396 cm³', 'Luas alas kaleng 314 cm²'], ans=[0, 1, 2],
       why='r = 5 cm. V = 3,14 × 25 × 14 = 1.099 cm³. Selimut = 2 × 3,14 × 5 × 14 = 439,6 cm². Luas alas = 3,14 × 25 = 78,5 cm². 4.396 cm³ didapat jika salah memakai diameter sebagai jari-jari.'),
  dict(t='tf', q='Cetakan nasi tumpeng berbentuk kerucut memiliki jari-jari alas <b>21 cm</b> dan tinggi <b>28 cm</b> (π = 22/7). Centang <b>Benar</b> atau <b>Salah</b>.',
       rows=[('Panjang garis pelukisnya 35 cm.', True),
             ('Volume kerucut 38.808 cm³.', False),
             ('Volume kerucut sama dengan volume tabung yang alas dan tingginya sama.', False),
             ('Luas alas kerucut 1.386 cm².', True)],
       why='s = √(21<super>2</super> + 28<super>2</super>) = √1.225 = 35 cm. V = 1/3 × 22/7 × 441 × 28 = 12.936 cm³; 38.808 adalah volume tabungnya (3 kali lipat). Luas alas = 22/7 × 441 = 1.386 cm².'),
  dict(t='mc', q='Segitiga PQR dengan titik <b>P(1, 2)</b> ditranslasikan oleh <b>(3, −4)</b>. Koordinat bayangan titik P adalah ...',
       opts=['(4, −2)', '(−2, 6)', '(4, 6)', '(3, −8)'], ans=0,
       why='Translasi (a, b): (x, y) menjadi (x + a, y + b). P\'(1 + 3, 2 − 4) = (4, −2).'),
 ]))

# ------------------------------------------------------------------ M6
SHEETS.append(dict(
 code='M6', kind='NUMERASI', title='Statistika dan Peluang',
 materi='Data dan peluang: rata-rata, median, modus, membaca diagram, peluang teoretik dan empirik',
 tips='Untuk median, urutkan data dulu. Untuk peluang, tulis semua hasil yang mungkin, lalu hitung yang diminta. Peluang selalu antara 0 dan 1.',
 A=[
  dict(t='mc', q='Rata-rata dari data <b>7, 8, 6, 9, 8, 10, 8</b> adalah ...',
       opts=['7', '8', '8,5', '9'], ans=1,
       why='Jumlah = 56, banyak data = 7. Rata-rata = 56 : 7 = 8.'),
  dict(t='mc', q='Median dari data <b>5, 9, 3, 7, 6, 8</b> adalah ...',
       opts=['6', '6,5', '7', '7,5'], ans=1,
       why='Urutkan: 3, 5, 6, 7, 8, 9. Banyak data genap, median = (6 + 7) : 2 = 6,5.'),
  dict(t='mc', q='Nilai ulangan 8 siswa: <b>70, 80, 75, 80, 90, 70, 80, 85</b>. Modus data tersebut adalah ...',
       opts=['70', '75', '80', '90'], ans=2,
       why='Nilai 80 muncul 3 kali, paling sering dibandingkan nilai lain.'),
  dict(t='mc', q='Sebuah dadu dilempar sekali. Peluang muncul mata dadu <b>bilangan prima</b> adalah ...',
       opts=[F(1, 6), F(1, 3), F(1, 2), F(2, 3)], ans=2,
       why='Mata dadu prima: 2, 3, 5 (3 dari 6 kemungkinan). Peluang = 3/6 = 1/2. Angka 1 bukan bilangan prima.'),
  dict(t='mc', q='Kantong berisi <b>4 kelereng merah, 5 biru, dan 3 hijau</b>. Satu kelereng diambil secara acak. Peluang terambil kelereng <b>biru</b> adalah ...',
       opts=[F(1, 5), F(1, 3), F(5, 12), F(5, 7)], ans=2,
       why='Seluruh kelereng 12, yang biru 5. Peluang = 5/12.'),
 ],
 B_intro=('bar', 'Olahraga favorit 40 siswa kelas 9', [('Sepak bola', 12), ('Bulu tangkis', 10), ('Voli', 8), ('Basket', 6), ('Renang', 4)], 2, 14, 'Banyak siswa'),
 B=[
  dict(t='mc', q='Persentase siswa yang memilih <b>bulu tangkis</b> adalah ...',
       opts=['10%', '20%', '25%', '30%'], ans=2,
       why='10 dari 40 siswa = 10/40 × 100% = 25%.'),
  dict(t='tf', q='Gunakan diagram batang di atas. Centang <b>Benar</b> atau <b>Salah</b>.',
       rows=[('Modus data adalah sepak bola.', True),
             ('Banyak siswa yang memilih voli dan basket sama dengan yang memilih sepak bola dan renang.', False),
             ('Jika satu siswa dipilih acak, peluang ia memilih renang adalah 1/10.', True),
             ('Jika dibuat diagram lingkaran, sudut untuk sepak bola adalah 108°.', True)],
       why='Voli + basket = 14, sepak bola + renang = 16. Peluang renang = 4/40 = 1/10. Sudut sepak bola = 12/40 × 360° = 108°.'),
  dict(t='mcm', q='Rata-rata nilai <b>5 siswa</b> adalah <b>80</b>. Kemudian satu siswa baru bergabung dengan nilai <b>92</b>. Pernyataan mana saja yang benar? <b>Centang semua jawaban yang benar.</b>',
       opts=['Jumlah nilai 5 siswa semula 400', 'Rata-rata nilai 6 siswa menjadi 82', 'Rata-rata nilai 6 siswa menjadi 86', 'Jumlah nilai 6 siswa 492', 'Rata-rata nilai tidak berubah'], ans=[0, 1, 3],
       why='Jumlah semula 5 × 80 = 400. Jumlah baru 400 + 92 = 492. Rata-rata baru 492 : 6 = 82. Angka 86 didapat dari (80 + 92) : 2, cara yang keliru.'),
  dict(t='mc', q='Sebuah koin dilempar <b>50 kali</b>. Sisi angka muncul <b>22 kali</b>. Peluang empirik muncul sisi <b>gambar</b> adalah ...',
       opts=['0,28', '0,44', '0,5', '0,56'], ans=3,
       why='Sisi gambar muncul 50 − 22 = 28 kali. Peluang empirik = 28/50 = 0,56. Nilai 0,5 adalah peluang teoretik.'),
  dict(t='mc', q='Dua dadu dilempar bersamaan. Peluang jumlah kedua mata dadu sama dengan <b>7</b> adalah ...',
       opts=[F(1, 12), F(1, 6), F(7, 36), F(1, 3)], ans=1,
       why='Pasangan berjumlah 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1), ada 6 dari 36 kemungkinan. Peluang = 6/36 = 1/6.'),
 ]))

# ------------------------------------------------------------------ B1
SHEETS.append(dict(
 code='B1', kind='LITERASI', title='Hujan Asam',
 materi='Teks informasi: informasi tersurat dan tersirat, ide pokok, urutan proses, membaca tabel',
 tips='Baca pertanyaan dulu, baru baca teksnya. Garis bawahi kata kunci di teks yang menjawab pertanyaan. Untuk soal tabel, cocokkan angka di tabel dengan keterangan di bawahnya.',
 A_text=('Mengapa Hujan Bisa Menjadi Asam?', [
  'Air hujan yang bersih sebenarnya sudah sedikit asam karena bercampur dengan karbon dioksida di udara. Hujan baru disebut <b>hujan asam</b> jika keasamannya lebih tinggi dari biasanya, yaitu ketika pH air hujan kurang dari 5,6.',
  'Hujan asam terutama disebabkan oleh gas sulfur dioksida dan nitrogen oksida. Gas-gas ini dihasilkan dari pembakaran batu bara, minyak bumi, dan bahan bakar kendaraan. Letusan gunung berapi juga menghasilkan gas tersebut. Di udara, gas itu bereaksi dengan uap air sehingga terbentuk asam sulfat dan asam nitrat, lalu ikut turun bersama hujan.',
  'Hujan asam berdampak buruk. Daun tanaman dapat rusak, air danau menjadi terlalu asam bagi ikan, dan bangunan dari batu kapur atau logam lebih cepat keropos. Karena gas penyebabnya dapat terbawa angin, hujan asam bisa turun jauh dari sumber pencemarnya.',
  'Hujan asam dapat dikurangi dengan menghemat listrik, memakai angkutan umum, dan memasang penyaring gas buang di pabrik.']),
 A=[
  dict(t='mc', q='Menurut teks, hujan disebut hujan asam jika pH air hujan ...',
       opts=['lebih dari 7', 'tepat 5,6', 'kurang dari 5,6', 'sama dengan pH air minum'], ans=2,
       why='Paragraf pertama: hujan asam terjadi ketika pH air hujan kurang dari 5,6.'),
  dict(t='mc', q='Ide pokok paragraf kedua adalah ...',
       opts=['Dampak hujan asam bagi ikan', 'Penyebab terjadinya hujan asam', 'Cara mengurangi hujan asam', 'Letusan gunung berapi'], ans=1,
       why='Paragraf kedua menjelaskan gas penyebab, sumber gas, dan cara gas itu berubah menjadi asam.'),
  dict(t='mc', q='Perhatikan peristiwa berikut.<br/>(1) Asam turun bersama air hujan.<br/>(2) Bahan bakar dibakar dan menghasilkan gas.<br/>(3) Terbentuk asam sulfat dan asam nitrat.<br/>(4) Gas bereaksi dengan uap air di udara.<br/>Urutan proses terjadinya hujan asam yang tepat adalah ...',
       opts=['(2), (4), (3), (1)', '(2), (3), (4), (1)', '(4), (2), (3), (1)', '(1), (2), (4), (3)'], ans=0,
       why='Gas dihasilkan dari pembakaran (2), bereaksi dengan uap air (4), membentuk asam (3), lalu turun bersama hujan (1).'),
  dict(t='mc', q='Daerah yang tidak memiliki banyak pabrik tetap bisa terkena hujan asam. Penyebabnya adalah ...',
       opts=['Daerah itu memakai banyak air hujan', 'Gas penyebab hujan asam dapat terbawa angin dari tempat lain', 'Hujan di daerah itu selalu asam sejak dulu', 'Ikan di danau menghasilkan asam'], ans=1,
       why='Paragraf ketiga: gas penyebabnya dapat terbawa angin sehingga hujan asam bisa turun jauh dari sumber pencemarnya.'),
  dict(t='mcm', q='Dampak hujan asam mana saja yang <b>disebutkan</b> dalam teks? <b>Centang semua jawaban yang benar.</b>',
       opts=['Daun tanaman rusak', 'Air danau terlalu asam bagi ikan', 'Terjadi banjir besar', 'Bangunan batu kapur lebih cepat keropos', 'Suhu bumi naik'], ans=[0, 1, 3],
       why='Paragraf ketiga menyebut tiga dampak: daun rusak, danau terlalu asam bagi ikan, dan bangunan batu kapur atau logam keropos. Banjir dan kenaikan suhu tidak disebut.'),
 ],
 B_table=dict(title='Catatan pH air hujan Klub Sains SMP Harapan (data contoh)', head=['Hari', 'pH air hujan'],
              rows=[['Senin', '6,0'], ['Selasa', '5,2'], ['Rabu', '5,8'], ['Kamis', '4,9'], ['Jumat', '5,5']],
              note='Makin kecil angka pH, makin asam air hujan. Gunakan juga teks "Mengapa Hujan Bisa Menjadi Asam?" di halaman depan.',
              colw=[0.4, 0.6]),
 B=[
  dict(t='mcm', q='Pada hari apa saja klub mencatat <b>hujan asam</b>? <b>Centang semua jawaban yang benar.</b>',
       opts=['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat'], ans=[1, 3, 4],
       why='Hujan asam jika pH kurang dari 5,6: Selasa (5,2), Kamis (4,9), dan Jumat (5,5). Rabu (5,8) dan Senin (6,0) tidak.'),
  dict(t='mc', q='Hujan yang <b>paling asam</b> tercatat pada hari ...',
       opts=['Senin', 'Selasa', 'Kamis', 'Jumat'], ans=2,
       why='pH terkecil adalah 4,9 pada hari Kamis. Makin kecil pH, makin asam. Senin justru paling tidak asam.'),
  dict(t='tf', q='Gunakan teks dan tabel. Centang <b>Benar</b> atau <b>Salah</b>.',
       rows=[('Hujan hari Senin lebih asam daripada hujan hari Rabu.', False),
             ('Ada tiga hari yang tergolong hujan asam.', True),
             ('Tabel membuktikan bahwa hujan asam disebabkan oleh pabrik di dekat sekolah.', False),
             ('Hujan hari Rabu tidak tergolong hujan asam.', True)],
       why='pH Senin 6,0 lebih besar dari Rabu 5,8, jadi Senin kurang asam. Tabel hanya mencatat pH, tidak menunjukkan penyebabnya.'),
  dict(t='mc', q='Seorang siswa berkata, "Hujan asam hanya terjadi di kota besar yang banyak pabriknya." Tanggapan yang paling sesuai dengan teks adalah ...',
       opts=['Benar, karena pabrik satu-satunya penyebab hujan asam', 'Kurang tepat, karena gas penyebabnya bisa terbawa angin dan juga berasal dari kendaraan serta gunung berapi', 'Benar, karena desa tidak pernah turun hujan', 'Kurang tepat, karena hujan asam hanya terjadi di laut'], ans=1,
       why='Teks menyebut sumber gas: batu bara, minyak bumi, kendaraan, dan gunung berapi. Gas juga dapat terbawa angin.'),
  dict(t='mc', q='Tindakan siswa yang <b>sesuai dengan teks</b> untuk ikut mengurangi hujan asam adalah ...',
       opts=['Menampung air hujan untuk diminum', 'Membakar sampah di halaman', 'Naik angkutan umum atau bersepeda ke sekolah', 'Menutup jendela saat hujan'], ans=2,
       why='Paragraf terakhir menyebut cara mengurangi hujan asam: hemat listrik, memakai angkutan umum, dan memasang penyaring gas buang.'),
 ]))

# ------------------------------------------------------------------ B2
SHEETS.append(dict(
 code='B2', kind='LITERASI', title='Sepatu Bima',
 materi='Teks fiksi (cerpen): latar, watak tokoh, konflik, majas, perasaan tokoh, prediksi, amanat',
 tips='Watak tokoh jarang ditulis langsung. Cari buktinya dari tindakan, ucapan, dan pikiran tokoh. Tanyakan, "Apa yang dilakukan tokoh ini, dan apa artinya tentang dirinya?"',
 A_text=('Sepatu Bima', [
  'Sore itu langit Sukamaju berwarna jingga. Bima duduk di teras rumahnya sambil memandangi sepatu larinya. Bagian depan sepatu itu sudah menganga seperti mulut buaya yang kelaparan. Padahal, tiga hari lagi ia harus mewakili sekolahnya dalam lomba lari 800 meter tingkat kabupaten.',
  'Dari dapur terdengar suara wajan beradu dengan sutil. Ibu sedang menggoreng pisang untuk dijual besok pagi. Bima tahu, uang hasil jualan bulan ini sudah dipakai untuk membayar listrik dan membeli buku adiknya.',
  '"Kenapa melamun, Bim?" tanya Ibu sambil membawa sepiring pisang goreng. "Tidak apa-apa, Bu," jawab Bima. Ia cepat-cepat menyembunyikan sepatunya di balik punggung.',
  'Malam harinya, Bima mengambil jarum dan benang dari laci. Dengan hati-hati ia menjahit bagian sepatu yang robek. Jarinya beberapa kali tertusuk jarum, tetapi ia terus menjahit sampai larut malam.']),
 A=[
  dict(t='mc', q='Latar waktu pada awal cerita adalah ...',
       opts=['pagi hari', 'siang hari', 'sore hari', 'tengah malam'], ans=2,
       why='Kalimat pertama: "Sore itu langit Sukamaju berwarna jingga."'),
  dict(t='mc', q='Ungkapan <i>"menganga seperti mulut buaya yang kelaparan"</i> menggambarkan bahwa sepatu Bima ...',
       opts=['berwarna hijau seperti buaya', 'robek terbuka lebar di bagian depan', 'masih baru dan kuat', 'terlalu besar untuk kaki Bima'], ans=1,
       why='Majas perumpamaan ini membandingkan robekan sepatu dengan mulut buaya yang terbuka lebar.'),
  dict(t='mc', q='Mengapa Bima menyembunyikan sepatunya dan menjawab "Tidak apa-apa"?',
       opts=['Ia malu sepatunya kotor', 'Ia tidak ingin menambah beban pikiran Ibu yang uangnya sudah habis untuk kebutuhan lain', 'Ia marah kepada Ibu', 'Ia ingin memberi kejutan kepada Ibu'], ans=1,
       why='Paragraf kedua: Bima tahu uang jualan sudah dipakai untuk listrik dan buku adiknya. Ia tidak ingin Ibu terbebani (informasi tersirat).'),
  dict(t='mc', q='Watak Bima yang tampak pada paragraf terakhir adalah ...',
       opts=['gigih dan tidak mudah menyerah', 'malas dan suka menunda', 'sombong dan keras kepala', 'penakut dan mudah cemas'], ans=0,
       why='Walaupun jarinya tertusuk jarum, Bima terus menjahit sampai larut malam. Ini menunjukkan kegigihan.'),
  dict(t='mcm', q='Informasi mana saja yang <b>sesuai</b> dengan cerita? <b>Centang semua jawaban yang benar.</b>',
       opts=['Bima akan ikut lomba lari 800 meter', 'Lomba diadakan di tingkat kabupaten', 'Lomba diadakan dua hari lagi', 'Ibu menjual pisang goreng', 'Uang jualan Ibu dipakai untuk membeli sepatu adik'], ans=[0, 1, 3],
       why='Lomba diadakan tiga hari lagi, bukan dua. Uang jualan dipakai untuk listrik dan buku adik, bukan sepatu.'),
 ],
 B_text=('Sepatu Bima (lanjutan)', [
  'Pagi harinya, Pak Hendra, guru olahraga, melihat jahitan di sepatu Bima. "Sepatu ini tidak akan kuat dipakai berlari 800 meter," katanya pelan. Bima hanya menunduk.',
  'Siang itu Pak Hendra bercerita kepada teman-teman sekelas Bima. Tanpa sepengetahuan Bima, Laras, sang ketua kelas, mengajak teman-temannya menyisihkan sebagian uang saku. Dalam dua hari, terkumpul cukup uang untuk membeli sepasang sepatu lari sederhana.',
  'Pada hari lomba, Laras menyerahkan sebuah kotak kepada Bima. "Ini dari kami semua. Larilah untuk kelas kita," katanya. Mata Bima berkaca-kaca. Ia memeluk kotak itu erat-erat.',
  'Saat pistol tanda mulai berbunyi, Bima melesat secepat angin. Di tikungan terakhir, ia teringat jarinya yang tertusuk jarum, pisang goreng Ibu, dan senyum teman-temannya. Kakinya melangkah semakin kencang menuju garis akhir.']),
 B=[
  dict(t='mc', q='Konflik utama dalam cerita "Sepatu Bima" adalah ...',
       opts=['Bima bertengkar dengan Laras', 'Bima ingin ikut lomba, tetapi sepatunya rusak dan ia tidak ingin membebani ibunya', 'Pak Hendra melarang Bima ikut lomba', 'Bima kalah dalam lomba lari'], ans=1,
       why='Masalah utama tokoh adalah sepatu yang rusak menjelang lomba, sementara keluarganya tidak punya uang lebih.'),
  dict(t='mc', q='Perasaan Bima saat menerima kotak dari Laras adalah ...',
       opts=['kecewa dan marah', 'terharu dan bahagia', 'takut dan cemas', 'bosan dan tidak peduli'], ans=1,
       why='Mata Bima berkaca-kaca dan ia memeluk kotak itu erat-erat. Ini tanda terharu dan bahagia.'),
  dict(t='tf', q='Centang <b>Benar</b> atau <b>Salah</b> sesuai isi cerita.',
       rows=[('Pak Hendra yang membelikan sepatu baru untuk Bima.', False),
             ('Uang sepatu dikumpulkan dari uang saku teman sekelas.', True),
             ('Bima mengetahui rencana teman-temannya sejak awal.', False),
             ('Cerita ini menggunakan sudut pandang orang ketiga.', True)],
       why='Laras dan teman-teman yang mengumpulkan uang, "tanpa sepengetahuan Bima". Pencerita memakai nama tokoh dan kata "ia", jadi sudut pandang orang ketiga.'),
  dict(t='mc', q='Berdasarkan paragraf terakhir, peristiwa yang <b>paling mungkin</b> terjadi berikutnya adalah ...',
       opts=['Bima berhenti berlari karena lelah', 'Bima berlari sekuat tenaga sampai garis akhir', 'Bima pulang sebelum lomba selesai', 'Laras menggantikan Bima berlari'], ans=1,
       why='Kalimat terakhir: kakinya melangkah semakin kencang menuju garis akhir. Semangat Bima justru bertambah.'),
  dict(t='mcm', q='Amanat mana saja yang <b>sesuai</b> dengan cerita? <b>Centang semua jawaban yang benar.</b>',
       opts=['Kesulitan dapat dihadapi dengan usaha dan kegigihan', 'Teman yang baik saling membantu saat ada yang kesulitan', 'Semua masalah sebaiknya disembunyikan dari siapa pun', 'Hargai perjuangan orang tua', 'Lomba hanya untuk siswa yang mampu membeli perlengkapan mahal'], ans=[0, 1, 3],
       why='Bima gigih menjahit sepatunya, teman-temannya membantu, dan Bima memikirkan kerja keras Ibu. Dua pilihan lain bertentangan dengan isi cerita.'),
 ]))

# ------------------------------------------------------------------ B3
SHEETS.append(dict(
 code='B3', kind='LITERASI', title='Tokoh dan Pendapat',
 materi='Teks biografi dan teks opini: kronologi, informasi tersurat, menerapkan isi teks, fakta dan opini, menilai argumen',
 tips='Pada teks opini, pisahkan pendapat penulis dari alasan yang mendukungnya. Argumen kuat untuk membantah adalah argumen yang menjawab alasan utama penulis.',
 A_text=('Ki Hajar Dewantara, Bapak Pendidikan Nasional', [
  'Ki Hajar Dewantara lahir di Yogyakarta pada 2 Mei 1889 dengan nama Raden Mas Soewardi Soerjaningrat. Ia pernah bekerja sebagai wartawan dan berani mengkritik pemerintah kolonial Belanda melalui tulisannya.',
  'Pada 1913, ia menulis artikel berjudul "Seandainya Aku Seorang Belanda". Artikel itu menyindir rencana Belanda merayakan kemerdekaannya dengan memungut biaya dari rakyat jajahan. Akibatnya, ia diasingkan ke Belanda bersama Ernest Douwes Dekker dan Tjipto Mangoenkoesoemo. Ketiganya dikenal sebagai Tiga Serangkai.',
  'Sepulang dari pengasingan, ia mendirikan Perguruan Taman Siswa di Yogyakarta pada 3 Juli 1922 agar rakyat biasa dapat bersekolah. Semboyannya terkenal hingga kini: <i>ing ngarsa sung tuladha</i> (di depan memberi teladan), <i>ing madya mangun karsa</i> (di tengah membangun semangat), dan <i>tut wuri handayani</i> (di belakang memberi dorongan).',
  'Setelah Indonesia merdeka, ia menjadi Menteri Pengajaran yang pertama. Ki Hajar Dewantara wafat pada 26 April 1959. Tanggal lahirnya, 2 Mei, diperingati sebagai Hari Pendidikan Nasional.']),
 A=[
  dict(t='mc', q='Perguruan Taman Siswa didirikan pada tahun ...',
       opts=['1889', '1913', '1922', '1959'], ans=2,
       why='Paragraf ketiga: Taman Siswa didirikan di Yogyakarta pada 3 Juli 1922.'),
  dict(t='mc', q='Ki Hajar Dewantara diasingkan ke Belanda karena ...',
       opts=['mendirikan Taman Siswa', 'tulisannya menyindir pemerintah kolonial Belanda', 'menjadi Menteri Pengajaran', 'menolak menjadi wartawan'], ans=1,
       why='Paragraf kedua: artikel "Seandainya Aku Seorang Belanda" menyindir Belanda. Akibatnya ia diasingkan.'),
  dict(t='mc', q='Bu Sinta membiarkan siswanya mencoba membuat percobaan sendiri. Ia berdiri di belakang dan memberi semangat ketika siswa kesulitan. Sikap Bu Sinta sesuai dengan semboyan ...',
       opts=['ing ngarsa sung tuladha', 'ing madya mangun karsa', 'tut wuri handayani', 'Tiga Serangkai'], ans=2,
       why='Tut wuri handayani berarti di belakang memberi dorongan, sesuai dengan sikap Bu Sinta.'),
  dict(t='mc', q='Perhatikan peristiwa berikut.<br/>(1) Menjadi Menteri Pengajaran.<br/>(2) Diasingkan ke Belanda.<br/>(3) Mendirikan Taman Siswa.<br/>(4) Lahir di Yogyakarta.<br/>Urutan peristiwa yang tepat adalah ...',
       opts=['(4), (3), (2), (1)', '(4), (2), (3), (1)', '(2), (4), (3), (1)', '(4), (2), (1), (3)'], ans=1,
       why='Lahir 1889 (4), diasingkan 1913 (2), mendirikan Taman Siswa 1922 (3), menjadi menteri setelah Indonesia merdeka (1).'),
  dict(t='mcm', q='Informasi mana saja yang <b>terdapat</b> dalam teks? <b>Centang semua jawaban yang benar.</b>',
       opts=['Nama asli Ki Hajar Dewantara', 'Tanggal wafat Ki Hajar Dewantara', 'Jumlah murid pertama Taman Siswa', 'Asal-usul Hari Pendidikan Nasional', 'Nama sekolah tempat ia belajar'], ans=[0, 1, 3],
       why='Teks menyebut nama asli, tanggal wafat (26 April 1959), dan alasan 2 Mei menjadi Hari Pendidikan Nasional. Jumlah murid dan sekolahnya tidak disebut.'),
 ],
 B_text=('Perlukah Ponsel Dibawa ke Sekolah?', [
  'Belakangan ini banyak sekolah membuat aturan tentang ponsel. Ada sekolah yang melarang siswa membawa ponsel, ada pula yang membolehkan dengan syarat tertentu.',
  'Menurut saya, ponsel sebaiknya boleh dibawa, tetapi disimpan di loker selama jam pelajaran. Ponsel dibutuhkan untuk menghubungi orang tua sepulang sekolah, terutama bagi siswa yang rumahnya jauh. Selain itu, beberapa tugas menuntut siswa mencari informasi di internet.',
  'Namun, ponsel juga bisa mengganggu. Notifikasi media sosial dan gim membuat siswa sulit berkonsentrasi. Oleh karena itu, aturan yang jelas lebih baik daripada larangan total. Sekolah, siswa, dan orang tua sebaiknya menyusun aturan itu bersama-sama.']),
 B=[
  dict(t='mc', q='Pendapat utama penulis adalah ...',
       opts=['Ponsel harus dilarang di sekolah', 'Ponsel boleh dibawa, tetapi disimpan di loker selama jam pelajaran', 'Siswa bebas memakai ponsel kapan saja', 'Ponsel hanya untuk bermain gim'], ans=1,
       why='Paragraf kedua: "Menurut saya, ponsel sebaiknya boleh dibawa, tetapi disimpan di loker selama jam pelajaran."'),
  dict(t='mcm', q='Alasan mana saja yang dipakai penulis untuk <b>mendukung</b> pendapatnya? <b>Centang semua jawaban yang benar.</b>',
       opts=['Untuk menghubungi orang tua sepulang sekolah', 'Ada tugas yang menuntut mencari informasi di internet', 'Harga ponsel sekarang murah', 'Untuk bermain gim saat istirahat', 'Ponsel membuat siswa sulit berkonsentrasi'], ans=[0, 1],
       why='Dua alasan pendukung ada di paragraf kedua. Pilihan E adalah kelemahan ponsel yang diakui penulis, bukan alasan pendukung.'),
  dict(t='tf', q='Centang <b>Benar</b> atau <b>Salah</b> sesuai teks "Perlukah Ponsel Dibawa ke Sekolah?".',
       rows=[('Penulis setuju ponsel dilarang total di sekolah.', False),
             ('Penulis mengakui bahwa ponsel bisa mengganggu konsentrasi.', True),
             ('Kalimat "Ada sekolah yang melarang siswa membawa ponsel" merupakan fakta.', True),
             ('Kalimat "Ponsel sebaiknya boleh dibawa" merupakan fakta.', False)],
       why='Penulis menolak larangan total. Keberadaan sekolah yang melarang ponsel dapat dibuktikan (fakta). Kalimat dengan kata "sebaiknya" adalah opini.'),
  dict(t='mc', q='Argumen yang paling kuat untuk <b>membantah</b> pendapat penulis adalah ...',
       opts=['Ponsel harganya mahal', 'Sekolah sudah menyediakan telepon untuk menghubungi orang tua dan komputer untuk mengerjakan tugas', 'Saya tidak suka ponsel', 'Banyak orang dewasa memakai ponsel'], ans=1,
       why='Argumen tentang telepon dan komputer sekolah langsung menjawab dua alasan utama penulis. Pilihan lain tidak berkaitan dengan alasan penulis atau hanya berupa perasaan.'),
  dict(t='mc', q='Kata <b>"Namun"</b> pada awal paragraf ketiga berfungsi untuk ...',
       opts=['menambahkan contoh', 'menunjukkan urutan waktu', 'menunjukkan pertentangan dengan paragraf sebelumnya', 'menyimpulkan seluruh teks'], ans=2,
       why='"Namun" adalah kata penghubung pertentangan. Paragraf kedua membahas manfaat ponsel, paragraf ketiga membahas gangguannya.'),
 ]))

# ------------------------------------------------------------------ B4
SHEETS.append(dict(
 code='B4', kind='LITERASI', title='Siaga Bencana',
 materi='Teks prosedur dan infografis: urutan langkah, informasi tersurat dan tersirat, menerapkan informasi, simpulan',
 tips='Ajak anak mempraktikkan langkah di teks, misalnya menentukan meja yang kuat dan jalur ke titik kumpul di rumah atau sekolah. Teks prosedur paling mudah diingat jika dipraktikkan.',
 A_text=('Yang Harus Dilakukan Saat Gempa Bumi', [
  'Indonesia terletak di pertemuan beberapa lempeng bumi sehingga sering mengalami gempa. Gempa tidak dapat diramalkan, tetapi kita dapat mengurangi risikonya dengan mengetahui cara menyelamatkan diri.',
  'Jika berada di dalam gedung, jangan panik. Merunduklah, berlindung di bawah meja yang kuat, dan berpegangan pada kaki meja. Lindungi kepala dan jauhi kaca, lemari, serta benda yang dapat jatuh.',
  'Setelah guncangan berhenti, keluarlah dengan tertib melalui tangga. Jangan memakai lift. Pergilah ke titik kumpul di tempat terbuka.',
  'Jika berada di luar gedung, jauhi bangunan, tiang listrik, dan pohon besar. Jika berada di pantai dan guncangan terasa kuat atau lama, segera menuju tempat yang tinggi karena dapat terjadi tsunami.']),
 A=[
  dict(t='mc', q='Saat gempa terjadi dan kamu berada di dalam kelas, tindakan pertama yang tepat menurut teks adalah ...',
       opts=['Berlari keluar lewat lift', 'Berlindung di bawah meja kuat', 'Berdiri di dekat jendela kaca', 'Mengambil tas di lemari'], ans=1,
       why='Paragraf kedua: merunduk, berlindung di bawah meja yang kuat, dan berpegangan pada kaki meja sambil melindungi kepala.'),
  dict(t='mc', q='Mengapa kita tidak boleh memakai lift setelah gempa?',
       opts=['Lift terlalu lambat', 'Lift bisa macet atau rusak', 'Lift hanya untuk guru', 'Lift memperkuat gempa'], ans=1,
       why='Teks tidak menyebut alasannya secara langsung (informasi tersirat). Guncangan dapat merusak lift atau memadamkan listrik sehingga lift macet dan orang terjebak.'),
  dict(t='mc', q='Urutan tindakan yang benar saat gempa terjadi di dalam gedung adalah ...',
       opts=['keluar lewat tangga, berlindung, menuju titik kumpul', 'berlindung, keluar lewat tangga setelah guncangan berhenti, menuju titik kumpul', 'menuju titik kumpul, berlindung, keluar lewat tangga', 'berlindung, menuju titik kumpul, keluar lewat lift'], ans=1,
       why='Paragraf kedua dan ketiga: berlindung dulu, keluar lewat tangga setelah guncangan berhenti, lalu ke titik kumpul.'),
  dict(t='mc', q='Tujuan utama teks tersebut adalah ...',
       opts=['menjelaskan penyebab tsunami', 'memberi petunjuk menyelamatkan diri', 'menceritakan korban gempa', 'meramalkan kapan gempa terjadi'], ans=1,
       why='Teks berisi langkah-langkah (teks prosedur) untuk menyelamatkan diri saat gempa.'),
  dict(t='mcm', q='Jika gempa terjadi saat kamu berada <b>di luar gedung</b>, apa saja yang harus <b>dijauhi</b>? <b>Centang semua jawaban yang benar.</b>',
       opts=['Bangunan', 'Lapangan terbuka', 'Tiang listrik', 'Pohon besar', 'Titik kumpul'], ans=[0, 2, 3],
       why='Paragraf keempat: jauhi bangunan, tiang listrik, dan pohon besar. Lapangan terbuka dan titik kumpul justru tempat yang aman.'),
 ],
 B_table=dict(title='Isi Tas Siaga Bencana', head=['Barang', 'Kegunaan'],
              rows=[['Dokumen penting dalam plastik kedap air', 'Menyimpan bukti identitas dan surat penting'],
                    ['Air minum dan makanan tahan lama', 'Bertahan hidup sampai bantuan datang'],
                    ['Kotak P3K dan obat pribadi', 'Pertolongan pertama dan pengobatan rutin'],
                    ['Senter dan baterai cadangan', 'Penerangan saat listrik padam'],
                    ['Peluit', 'Memberi tanda untuk meminta tolong'],
                    ['Pakaian ganti dan selimut', 'Menjaga tubuh tetap kering dan hangat']],
              note='Tas siaga bencana disiapkan <b>sebelum</b> bencana terjadi, berisi kebutuhan untuk bertahan sekitar 3 x 24 jam. Letakkan di tempat yang mudah dijangkau.',
              colw=[0.48, 0.52]),
 B=[
  dict(t='mc', q='Menurut infografis, peluit digunakan untuk ...',
       opts=['memanggil hewan peliharaan', 'memberi tanda untuk meminta tolong', 'membangunkan tetangga setiap pagi', 'mengganti senter'], ans=1,
       why='Baris "Peluit" pada tabel: memberi tanda untuk meminta tolong.'),
  dict(t='mc', q='Kapan tas siaga bencana sebaiknya disiapkan?',
       opts=['Sebelum bencana terjadi', 'Saat guncangan gempa terjadi', 'Setelah tiba di titik kumpul', 'Setelah bantuan datang'], ans=0,
       why='Catatan di bawah tabel: tas siaga disiapkan sebelum bencana terjadi.'),
  dict(t='tf', q='Gunakan infografis di atas. Centang <b>Benar</b> atau <b>Salah</b>.',
       rows=[('Dokumen dibungkus plastik kedap air agar tidak rusak terkena air.', True),
             ('Isi tas siaga cukup untuk bertahan sekitar tiga hari.', True),
             ('Tas siaga sebaiknya disimpan di tempat tersembunyi yang sulit dijangkau.', False),
             ('Senter diperlukan karena listrik bisa padam.', True)],
       why='3 x 24 jam = tiga hari. Tas harus diletakkan di tempat yang mudah dijangkau agar bisa langsung dibawa.'),
  dict(t='mcm', q='Rina menyiapkan tas siaga untuk keluarganya. Neneknya rutin minum obat darah tinggi. Barang mana saja yang <b>sesuai</b> dimasukkan berdasarkan infografis? <b>Centang semua jawaban yang benar.</b>',
       opts=['Obat rutin Nenek', 'Air minum', 'Senter dan baterai cadangan', 'Televisi kecil', 'Mainan elektronik'], ans=[0, 1, 2],
       why='Obat pribadi, air minum, dan senter ada dalam daftar. Televisi dan mainan elektronik tidak termasuk kebutuhan bertahan hidup.'),
  dict(t='mc', q='Simpulan yang tepat dari teks gempa dan infografis tas siaga adalah ...',
       opts=['Gempa dapat dicegah jika kita membawa tas siaga', 'Bersiap sebelum bencana dan tahu cara bertindak saat bencana dapat mengurangi risiko', 'Tas siaga hanya diperlukan oleh orang yang tinggal di pantai', 'Kita cukup menunggu bantuan tanpa persiapan'], ans=1,
       why='Teks gempa mengajarkan tindakan saat bencana, infografis mengajarkan persiapan sebelum bencana. Keduanya bertujuan mengurangi risiko. Gempa sendiri tidak dapat dicegah.'),
 ]))


# ------------------------------------------------------------------ sebaran kunci
# Opsi angka diubah agar tetap urut naik tetapi letak kuncinya beragam.
_NUM = {
 ('M1', 1): (['4', '8', '16', '32'], 2),
 ('M1', 4): (['−27', '−18', '−9', '0'], 3),
 ('M1', 6): (['5 detik', '50 detik', '500 detik', '5.000 detik'], 2),
 ('M1', 10): (['−24°C', '−6°C', '−2°C', '2°C'], 2),
 ('M2', 1): (['15 km', '25 km', '150 km', '1.500 km'], 0),
 ('M2', 2): (['Rp27.000', 'Rp31.500', 'Rp32.000', 'Rp36.000'], 3),
 ('M2', 3): (['8 hari', '9 hari', '12,5 hari', '15 hari'], 0),
 ('M2', 9): (['Rp500.000', 'Rp510.000', 'Rp550.000', 'Rp560.000'], 3),
 ('M3', 5): (['12', '16', '18', '20'], 3),
 ('M3', 6): (['Rp7.000', 'Rp8.000', 'Rp9.000', 'Rp10.000'], 0),
 ('M3', 7): (['110 m²', '154 m²', '176 m²', '216 m²'], 2),
 ('M3', 10): (['12 tahun', '14 tahun', '16 tahun', '18 tahun'], 0),
 ('M4', 4): (['−2', '−½', '½', '2'], 3),
 ('M4', 5): (['14', '15', '16', '17'], 3),
 ('M4', 8): (['58', '60', '62', '90'], 2),
 ('M5', 1): (['15 cm', '17 cm', '21 cm', '25 cm'], 0),
 ('M5', 5): (['220 cm³', '440 cm³', '770 cm³', '1.540 cm³'], 3),
 ('M5', 6): (['8 m', '10 m', '12 m', '18 m'], 2),
 ('M6', 2): (['6,5', '7', '7,5', '8'], 0),
 ('M6', 3): (['70', '75', '78', '80'], 3),
 ('M6', 6): (['20%', '25%', '30%', '40%'], 1),
}
# Soal teks yang urutan opsinya bermakna (urut waktu/angka) tidak diputar.
_KEEP = {('B2', 1), ('B3', 1), ('M3', 2), ('M4', 4), ('B1', 7)}

def _balance():
    from collections import Counter
    for s in SHEETS:
        qs = s['A'] + s['B']
        for (code, no), (opts, ans) in _NUM.items():
            if code == s['code']:
                qs[no - 1]['opts'] = opts; qs[no - 1]['ans'] = ans
    fixed = Counter(); free = []
    for s in SHEETS:
        for i, q in enumerate(s['A'] + s['B']):
            if q['t'] != 'mc': continue
            num = all(isinstance(o, tuple) or o[:1].isdigit() or o[:1] in '−R' and o[1:2].isdigit() or o[:2] == 'Rp' for o in q['opts'])
            if num or (s['code'], i + 1) in _KEEP: fixed[q['ans']] += 1
            else: free.append(q)
    cnt = Counter(fixed)
    for q in free:
        n = len(q['opts'])
        tgt = min(range(n), key=lambda k: (cnt[k], k))
        r = (q['ans'] - tgt) % n
        q['opts'] = q['opts'][r:] + q['opts'][:r]; q['ans'] = tgt
        cnt[tgt] += 1
_balance()
