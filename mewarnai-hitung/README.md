# Hitung lalu Warnai

10 lembar mewarnai sambil berhitung untuk anak TK/PAUD usia 4-6 tahun. Setiap lembar punya tiga baris tugas: baris "Warnai" (warnai sebanyak angka yang diminta, warnai angka berongganya, lalu tebalkan angkanya) dan baris "Hitung" (hitung gambarnya lalu tulis angkanya di kotak). Semua lembar hitam putih (hemat tinta) dan dicetak di kertas A4.

Angka naik pelan: HT1 Kebun Buah (1-3), HT2 Di Kolam (2-4), HT3 Di Langit (3-5), HT4 Di Taman (4-6), HT5 Pesta Ulang Tahun (3, 5, 6), HT6 Di Kandang (6-7), HT7 Di Laut (6-8), HT8 Mainanku (7-9), HT9 Di Pasar (8-10). HT10 Hitung Semua mengulang angka 1-10 secara acak dalam 10 kotak.

Semua gambar digambar sendiri dengan skrip (`sumber/ikon.py`), angka untuk ditebalkan juga dibuat sendiri (`sumber/huruf.py`). Tidak memakai gambar atau sumber dari pihak lain. Kegiatan ini sejalan dengan Capaian Pembelajaran PAUD Kurikulum Merdeka (Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni).

## File

- `pdf/Hitung-lalu-Warnai-lengkap.pdf` : 12 halaman (sampul, 10 lembar, kunci dan panduan)
- `pdf/Kunci-dan-Panduan.pdf` : jawaban semua baris "Hitung" dan HT10, tanda anak sudah bisa
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman (100 dpi) dan `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (`python3 gen.py <folder keluaran>`), `sumber/montase.py` : pembuat pratinjau, `sumber/ikon.py` : gambar kecil untuk dihitung, `sumber/huruf.py` : angka garis tengah, `sumber/garis.py`, `sumber/kit.py`, `sumber/halaman.py`, `sumber/gambar.py` : alat gambar dan kerangka halaman bersama seri mewarnai
