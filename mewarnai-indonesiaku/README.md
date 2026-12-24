# Indonesiaku

10 lembar mewarnai untuk mengenal budaya Indonesia, untuk anak TK/PAUD usia 4-6 tahun. Setiap gambar diberi nama dan asal daerahnya, serta satu kata titik-titik untuk ditebalkan. Semua lembar hitam putih (hemat tinta) dan dicetak di kertas A4.

- Pakaian adat: IN1 Jawa Tengah (beskap dan blangkon, kebaya dan sanggul, kain jarik), IN2 Bali (udeng, kamen dan saput, kebaya dan selendang), IN3 Minangkabau, Sumatra Barat (deta dan kain samping, tingkuluak)
- Rumah adat: IN4 Joglo (Jawa Tengah) dan Rumah Gadang (Sumatra Barat), IN5 Honai (Papua) dan Tongkonan (Sulawesi Selatan)
- Alat musik: IN6 Angklung (Jawa Barat) dan Kendang (Jawa), IN7 Sasando (Nusa Tenggara Timur) dan Tifa (Papua dan Maluku)
- Makanan khas: IN8 Tumpeng (Jawa) dan Sate Madura (Jawa Timur), IN9 Rendang (Sumatra Barat) dan Pempek (Sumatra Selatan)
- IN10 Bendera Merah Putih

Halaman Panduan berisi cerita singkat tentang setiap gambar untuk dibacakan orang tua atau guru.

Semua gambar digambar sendiri dengan skrip (`sumber/indonesia.py`), tidak memakai foto, gambar, atau karakter dari pihak lain. Gambar dibuat sederhana dan lucu untuk anak, jadi bukan gambar rinci yang lengkap. Kegiatan ini sejalan dengan Capaian Pembelajaran PAUD Kurikulum Merdeka (Jati Diri, termasuk mengenal identitas dan budaya bangsa; Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni).

## File

- `pdf/Indonesiaku-lengkap.pdf` : 12 halaman (sampul, 10 lembar, panduan)
- `pdf/Kunci-dan-Panduan.pdf` : cerita singkat tiap gambar dan tanda anak sudah bisa
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman (100 dpi) dan `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (`python3 gen.py <folder keluaran>`), `sumber/montase.py` : pembuat pratinjau, `sumber/indonesia.py` : gambar pakaian adat, rumah adat, alat musik, makanan, bendera, `sumber/orang.py` : anak, `sumber/huruf.py` : huruf untuk ditebalkan, `sumber/garis.py`, `sumber/kit.py`, `sumber/halaman.py`, `sumber/gambar.py` : alat gambar dan kerangka halaman bersama seri mewarnai
