# Cari dan Warnai

10 lembar gambar ramai untuk anak TK/PAUD usia 4-6 tahun. Di setiap gambar bersembunyi lima benda yang ditunjukkan di kotak bawah. Anak mencari bendanya, mewarnai benda yang ditemukan, mencentang kotaknya, lalu mewarnai seluruh gambar. Semua lembar hitam putih (hemat tinta) dan dicetak di kertas A4.

Gambar: CW1 Taman Bermain, CW2 Kamar Tidurku, CW3 Di Dapur, CW4 Kebun Sayur, CW5 Di Pantai, CW6 Di Bawah Laut, CW7 Di Hutan, CW8 Kelasku, CW9 Langit Malam, CW10 Di Pasar. Halaman Kunci menandai letak semua benda dengan lingkaran.

Semua gambar digambar sendiri dengan skrip (`sumber/adegan.py`, benda kecil di `sumber/ikon.py`), tidak memakai gambar, karakter, atau sumber dari pihak lain. Mencari benda melatih ketelitian dan persepsi visual, sejalan dengan Capaian Pembelajaran PAUD Kurikulum Merdeka (Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni).

## File

- `pdf/Cari-dan-Warnai-lengkap.pdf` : 12 halaman (sampul, 10 lembar, kunci)
- `pdf/Kunci-dan-Panduan.pdf` : letak benda tersembunyi di setiap gambar
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman (100 dpi) dan `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (`python3 gen.py <folder keluaran>`), `sumber/montase.py` : pembuat pratinjau, `sumber/adegan.py` : sepuluh gambar ramai dan pencatat letak benda tersembunyi, `sumber/ikon.py`, `sumber/orang.py`, `sumber/hewan.py` : benda, anak, dan hewan, `sumber/garis.py`, `sumber/kit.py`, `sumber/halaman.py`, `sumber/gambar.py` : alat gambar dan kerangka halaman bersama seri mewarnai
