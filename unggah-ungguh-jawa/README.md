# Unggah-ungguh Basa Jawa

10 lembar latihan unggah-ungguh basa Jawa untuk kelas 4-6 SD, berwarna, ditulis dalam huruf Latin. Pelengkap seri [Aksara Jawa](../aksara-jawa/) dan [Aksara Jawa 2](../aksara-jawa-2/).
U1 Undha-usuk Basa, U2 Peranganing Awak, U3 Tembung Kriya Saben Dina, U4 Tembung Aran lan Sesulih, U5 Krama Andhap, U6 Tembung Krama Saben Dina, U7 Karo Sapa Nganggo Apa?, U8 Ngowahi Ukara, U9 Pacelathon ing Omah, U10 Ing Sekolah lan Tata Krama.

Tingkatan memakai istilah ngoko lugu, ngoko alus, krama lugu, dan krama alus. Ragam bahasa: Jawa baku Surakarta/Yogyakarta seperti buku pelajaran Bahasa Jawa di Jawa Tengah. Pasangan kata ngoko, krama, dan krama inggil dicek ke Horne, *Javanese-English Dictionary* (Yale, 1974) dan Sugahara & Rahayu, *An Introduction to Javanese 1* (TUFS, 2017).

## File

- `pdf/Unggah-ungguh-Basa-Jawa-lengkap.pdf` : sampul, kamus cilik, semua lembar, dan kunci dalam satu PDF (14 halaman)
- `pdf/Kamus-Cilik.pdf` : daftar semua kata ngoko, krama, krama inggil, dan krama andhap di seri ini, bisa ditempel di meja belajar
- `pdf/Kunci-dan-Panduan.pdf` : kunci jawaban dan panduan pendamping (2 halaman)
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman, termasuk `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF, berisi kosakata, soal, dan pemeriksaan kunci
- `sumber/dasar.py`, `sumber/gambar.py` : bingkai halaman dan gambar sederhana (disalin dari seri lain)

## Membuat ulang

```
python3 -m pip install reportlab
python3 unggah-ungguh-jawa/sumber/gen.py unggah-ungguh-jawa/pdf
```

Catatan: skrip menulis `per-lembar/` di dalam folder keluaran yang diberikan.
