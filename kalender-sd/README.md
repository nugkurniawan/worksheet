# Hari, Bulan, dan Kalender SD

10 lembar mengenal waktu untuk kelas 1-2 SD: nama hari, kemarin dan besok, jadwal, nama bulan, banyak hari dalam sebulan, membaca kalender, tanggal penting, menghitung hari, dan soal cerita.

Hari: N1 Nama-nama Hari, N2 Kemarin, Hari Ini, Besok, N3 Jadwal dalam Seminggu.
Bulan: N4 Nama-nama Bulan, N5 Bulan Sebelum dan Sesudah, N6 Banyak Hari dalam Sebulan.
Kalender: N7 Membaca Kalender, N8 Tanggal Penting, N9 Berapa Hari Lagi?
Soal cerita: N10 Soal Cerita Waktu.

Semua kalender di lembar memakai tahun 2027 (Maret, April, Agustus) dan dimulai dari hari Minggu. Hari dan tanggalnya dibuat dengan modul calendar Python, dan semua jawaban diperiksa oleh skrip sebelum PDF dibuat.

## File

- `pdf/Kalender-lengkap.pdf` : 12 halaman (sampul, 10 lembar, kunci dan panduan)
- `pdf/Kunci-dan-Panduan.pdf` : kunci, tips mendampingi, dan tanda "sudah bisa"
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman (100 dpi) dan `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (`python3 gen.py <folder keluaran>`), `sumber/kerangka.py` : kerangka halaman, `sumber/blok.py` : blok isi, `sumber/gambar.py` : gambar dasar
