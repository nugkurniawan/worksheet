# Aksara Jawa 2

10 lembar latihan aksara Jawa untuk kelas 5-6 SD, berwarna, lanjutan seri [Aksara Jawa](../aksara-jawa/) (J1-J10):
J11 Wignyan dan Layar, J12 Sandhangan Cecak, J13 Sandhangan Pangkon, J14 Ayo Maca Panyigeg, J15 Pasangan Ha sampai La, J16 Pasangan Pa sampai Nga, J17 Maca Tembung Pasangan, J18 Cakra, Keret, Pengkal, J19 Nulis Tembung, J20 Maca lan Nulis Ukara.

## File

- `pdf/Aksara-Jawa-2-lengkap.pdf` : sampul, tabel pasangan, semua lembar, dan kunci jawaban dalam satu PDF
- `pdf/Tabel-Pasangan.pdf` : tabel 20 aksara dengan pasangannya, sandhangan panyigeg dan wyanjana, bisa ditempel di kelas
- `pdf/Kunci-Jawaban.pdf` : kunci jawaban untuk guru atau orang tua (2 halaman)
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman, termasuk `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF
- `sumber/alih.py` : alih aksara Latin bersuku kata ke aksara Jawa (panyigeg, pasangan, cakra, keret, pengkal)
- `sumber/jawa.py` : penyusun aksara Jawa (HarfBuzz + fontTools), karena reportlab tidak bisa menyusun sandhangan dan pasangan
- `sumber/icons.py`, `sumber/icons2.py` : gambar ikon sederhana
- `sumber/font/` : Noto Sans Javanese (SIL Open Font License, lihat `OFL.txt`)

## Membuat ulang

```
python3 -m pip install reportlab uharfbuzz fonttools
python3 aksara-jawa-2/sumber/gen.py aksara-jawa-2/pdf
```

Catatan: skrip menulis `per-lembar/` di dalam folder keluaran yang diberikan.
