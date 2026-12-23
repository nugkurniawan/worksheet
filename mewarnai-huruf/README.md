# Huruf dan Gambar A-Z

10 lembar mewarnai sambil mengenal huruf untuk anak TK/PAUD usia 4-6 tahun. Setiap huruf punya satu gambar lucu bergaris tebal untuk diwarnai, huruf kapital dan huruf kecil berongga untuk diwarnai, serta huruf titik-titik untuk ditebalkan mulai dari titik hitam. Semua lembar hitam putih (hemat tinta) dan dicetak di kertas A4.

Huruf dikemas tiga per lembar supaya 26 huruf muat di 9 lembar:
HG1 A B C (ayam, bola, cicak), HG2 D E F (domba, es krim, flamingo), HG3 G H I (gajah, hiu, ikan), HG4 J K L (jerapah, kelinci, layang-layang), HG5 M N O (mobil, nanas, onde-onde), HG6 P Q R (payung, Quran, roti), HG7 S T U (sapi, topi, ular), HG8 V W X (vas bunga, wortel, xilofon), HG9 Y Z (yoyo, zebra) ditambah baris "Huruf awal namaku" (anak menggambar dirinya dan menulis huruf awal namanya).
HG10 Huruf Awal Apa? adalah latihan: anak menulis huruf awal enam gambar lalu mewarnainya.

Semua gambar digambar sendiri dengan skrip (path garis), dan bentuk huruf untuk ditebalkan juga dibuat sendiri (`sumber/huruf.py`). Tidak memakai gambar, karakter, atau sumber dari pihak lain. Kegiatan ini sejalan dengan Capaian Pembelajaran PAUD Kurikulum Merdeka (Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni; serta Jati Diri untuk motorik halus).

## File

- `pdf/Huruf-dan-Gambar-AZ-lengkap.pdf` : 12 halaman (sampul, 10 lembar, kunci dan panduan)
- `pdf/Kunci-dan-Panduan.pdf` : jawaban HG10, daftar 26 huruf dan gambarnya, tanda anak sudah bisa
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman (100 dpi) dan `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (`python3 gen.py <folder keluaran>`), `sumber/montase.py` : pembuat pratinjau (`python3 montase.py <folder> Huruf-dan-Gambar-AZ-lengkap.pdf HG1,...,HG10`), `sumber/hewan.py` dan `sumber/benda.py` : gambar, `sumber/huruf.py` : huruf garis tengah untuk ditebalkan dan huruf berongga, `sumber/garis.py`, `sumber/kit.py`, `sumber/halaman.py`, `sumber/gambar.py` : alat gambar dan kerangka halaman bersama seri mewarnai
