# Cita-citaku

10 lembar mewarnai untuk mengenal pekerjaan, untuk anak TK/PAUD usia 4-6 tahun. Setiap lembar berisi anak dengan pakaian dan alat kerjanya, satu kalimat pendek untuk dibacakan, dan nama pekerjaan dengan huruf titik-titik untuk ditebalkan. Semua lembar hitam putih (hemat tinta) dan dicetak di kertas A4.

CC1 Dokter, CC2 Guru, CC3 Petani, CC4 Polisi (dengan lampu lalu lintas), CC5 Pemadam Kebakaran, CC6 Pilot, CC7 Koki, CC8 Nelayan, CC9 Astronaut. CC10 Cita-citaku Sendiri: anak menggambar dirinya saat sudah besar dan menulis cita-citanya. Laki-laki dan perempuan digambar bergantian; setiap pekerjaan bisa dilakukan keduanya.

Halaman Panduan berisi pertanyaan obrolan untuk setiap pekerjaan.

Semua gambar digambar sendiri dengan skrip (`sumber/cita.py`, `sumber/orang.py`), tidak memakai gambar atau karakter dari pihak lain. Kegiatan ini sejalan dengan Capaian Pembelajaran PAUD Kurikulum Merdeka (Jati Diri; Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni).

## File

- `pdf/Cita-citaku-lengkap.pdf` : 12 halaman (sampul, 10 lembar, panduan)
- `pdf/Kunci-dan-Panduan.pdf` : pertanyaan obrolan dan tanda anak sudah bisa
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman (100 dpi) dan `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (`python3 gen.py <folder keluaran>`), `sumber/montase.py` : pembuat pratinjau, `sumber/cita.py` : gambar pekerjaan, `sumber/orang.py` : anak, `sumber/huruf.py` : huruf untuk ditebalkan, `sumber/garis.py`, `sumber/kit.py`, `sumber/halaman.py`, `sumber/gambar.py` : alat gambar dan kerangka halaman bersama seri mewarnai
