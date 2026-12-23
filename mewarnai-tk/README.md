# Mewarnai TK/PAUD

10 lembar mewarnai untuk anak TK/PAUD usia 4-6 tahun. Gambarnya lucu, bergaris hitam tebal, dan bidangnya lebar supaya mudah diwarnai tangan kecil. Semua lembar hitam putih (hemat tinta) dan dicetak di kertas A4.

Mewarnai bebas: WR1 Kucing Lucu (hewan peliharaan), WR2 Buah dan Sayur (semangka, pisang, wortel), WR3 Bus Sekolah (kendaraan), WR4 Ke Sekolah (tas, buku, pensil), WR5 Rumahku (rumah, pohon, matahari), WR9 Di Bawah Laut (gurita, kura-kura, ikan badut, bintang laut), WR10 Kebun Bunga (bunga, lebah, kupu-kupu).
Mewarnai dengan aturan: WR6 Kupu-kupu Angka (warnai sesuai angka 1-5), WR7 Pelangi Huruf (warnai sesuai huruf a i u e o), WR8 Burung Hantu Simetri (tebalkan setengah gambar lalu warnai).

Semua gambar digambar sendiri dengan skrip (path garis di `sumber/garis.py`), tidak memakai gambar, karakter, atau sumber dari pihak lain. Kegiatan mewarnai sejalan dengan Capaian Pembelajaran PAUD Kurikulum Merdeka (elemen Jati Diri untuk motorik halus serta Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni).

## File

- `pdf/Mewarnai-TK-lengkap.pdf` : 12 halaman (sampul, 10 lembar, kunci dan panduan)
- `pdf/Kunci-dan-Panduan.pdf` : contoh hasil berwarna WR6 dan WR7, gambar lengkap WR8, dan tanda anak sudah bisa
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman (100 dpi) dan `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (`python3 gen.py <folder keluaran>`), `sumber/montase.py` : pembuat pratinjau, `sumber/garis.py` : alat gambar garis (isi putih, garis tebal, wajah lucu, titik-titik untuk simetri), satu berkas gambar per lembar (`kucing.py`, `buah.py`, `bus.py`, `sekolah.py`, `rumah.py`, `kupu_angka.py`, `pelangi.py`, `simetri.py`, `laut.py`, `kebun.py`), `sumber/gambar.py` : font dan teks bersama
