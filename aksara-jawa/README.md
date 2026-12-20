# Aksara Jawa

10 lembar latihan aksara Jawa (hanacaraka) untuk kelas 3-5 SD, berwarna:
J1 Aksara Ha sampai La, J2 Aksara Pa sampai Nga, J3 Menebalkan Ha sampai La, J4 Menebalkan Pa sampai Nga, J5 Urutan Hanacaraka, J6 Sandhangan Wulu dan Suku, J7 Sandhangan Taling dan Pepet, J8 Taling Tarung dan Ulangan, J9 Ayo Maca Tembung, J10 Nulis lan Maca Ukara.

## File

- `pdf/Aksara-Jawa-lengkap.pdf` : sampul, tabel aksara, semua lembar, dan kunci jawaban dalam satu PDF
- `pdf/Tabel-Aksara-Jawa.pdf` : tabel 20 aksara nglegena dan sandhangan swara, bisa ditempel di kelas
- `pdf/Kunci-Jawaban.pdf` : kunci jawaban untuk guru atau orang tua
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman, termasuk `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF
- `sumber/jawa.py` : penyusun aksara Jawa (HarfBuzz + fontTools), karena reportlab tidak bisa menyusun sandhangan
- `sumber/icons.py` : gambar ikon sederhana
- `sumber/font/` : Noto Sans Javanese (SIL Open Font License, lihat `OFL.txt`)

## Membuat ulang

```
python3 -m pip install reportlab uharfbuzz fonttools
python3 aksara-jawa/sumber/gen.py aksara-jawa/pdf
```

Catatan: skrip menulis `per-lembar/` di dalam folder keluaran yang diberikan.
