# Doa Harian dan Adab Anak

10 lembar berwarna untuk TK sampai kelas 2 SD: doa sehari-hari dengan tulisan Arab berharakat lengkap, latin, dan artinya, beserta adab yang menyertainya. Kegiatannya menebalkan tulisan, melingkari sikap yang baik, mengurutkan, menjodohkan, dan mewarnai.

Makan: DH1 Doa Sebelum Makan, DH2 Doa Sesudah Makan.
Tidur: DH3 Doa Sebelum Tidur, DH4 Doa Bangun Tidur.
Di rumah: DH5 Doa Keluar Rumah (dan salam), DH8 Doa Kamar Mandi (doa masuk dan keluar).
Belajar: DH6 Doa Sebelum Belajar.
Keluarga: DH7 Doa untuk Ayah dan Ibu.
Berlatih: DH9 Cocokkan Doanya (menjodohkan doa dan ucapan baik), DH10 Kebiasaan Baikku (catatan satu minggu).

Ditambah Kartu Hafalan Doa (9 doa dalam satu halaman, bisa ditempel di dinding) dan Lembar Bintang.

## Lafaz doa

Lafaz mengikuti yang lazim diajarkan di TK, TPQ, dan SD di Indonesia, dan diperiksa satu per satu dengan teks hadis dan ayat rujukannya:

- Sebelum makan: Allahumma barik lana fima razaqtana wa qina 'adzaban nar.
- Sesudah makan: Alhamdu lillahil ladzi ath'amana wa saqana wa ja'alana muslimin (HR. Abu Dawud dan Tirmidzi).
- Sebelum tidur: Bismikallahumma ahya wa bismika amut (lafaz yang lazim di TK dan TPQ; dalam HR. Muslim: Allahumma bismika ahya wa bismika amut).
- Bangun tidur: Alhamdu lillahil ladzi ahyana ba'da ma amatana wa ilaihin nusyur (HR. Bukhari).
- Keluar rumah: Bismillahi tawakkaltu 'alallah, la haula wa la quwwata illa billah (HR. Abu Dawud dan Tirmidzi).
- Sebelum belajar: Rabbi zidni 'ilma (QS. Thaha: 114).
- Untuk kedua orang tua: Rabbighfir li wa liwalidayya warhamhuma kama rabbayani shaghira (disusun dari QS. Nuh: 28 dan QS. Al-Isra: 24).
- Masuk kamar mandi: Allahumma inni a'udzu bika minal khubutsi wal khaba'its (HR. Bukhari dan Muslim). Keluar kamar mandi: Ghufranaka (HR. Abu Dawud dan Tirmidzi).

Teks Arab ada di `sumber/doa_teks.py`. Jika lembaga Anda memakai lafaz lain yang juga sahih, ubah teks di sana lalu jalankan ulang skripnya.

## Gambar dan huruf

Huruf Arab disusun dengan HarfBuzz memakai font Noto Naskh Arabic (SIL Open Font License, `sumber/font/OFL.txt`), lewat `sumber/arab.py` dari seri Huruf Hijaiyah. Gambar kecil diambil dari font Noto Color Emoji (Google, SIL Open Font License 1.1, lihat `sumber/emoji/LISENSI-noto-emoji.txt`). Gambar untuk diwarnai digambar sendiri oleh skrip (`sumber/gambar_benda.py` dan `sumber/dasar.py` dari seri Kosakata Bahasa Inggris SD).

## File

- `pdf/Doa-Harian-dan-Adab-Anak-lengkap.pdf` : 14 halaman (sampul, 10 lembar, kunci dan panduan, kartu hafalan doa, lembar bintang)
- `pdf/Kunci-dan-Panduan.pdf` : kunci, tips mendampingi, dan tanda "sudah bisa"
- `pdf/Kartu-Hafalan-Doa.pdf` : 9 doa dalam satu halaman
- `pdf/Lembar-Bintang.pdf` : lembar penghargaan
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman (100 dpi) dan `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (`python3 gen.py <folder keluaran>`, perlu reportlab, uharfbuzz, fonttools, pillow), `sumber/buat_emoji.py` : pembuat gambar kecil di `sumber/emoji/`
