# Huruf Hijaiyah TK/TPQ

10 lembar berwarna untuk mengenal huruf hijaiyah, usia 4-7 tahun (TK dan TPQ):
H1 Alif sampai Kho, H2 Dal sampai Shod, H3 Dhod sampai Qof, H4 Kaf sampai Ya (mengenal dan menebalkan),
H5 Hitung Titiknya, H6 Huruf Kembar, H7 Jodohkan Nama Huruf, H8 Cari yang Sama, H9 Kereta Huruf (urutan kanan ke kiri),
H10 Membaca dengan Fathah (seperti Iqro jilid 1).

Nama huruf mengikuti cara baca yang lazim di TPQ: Alif, Ba, Ta, Tsa, Jim, Ḥa, Kho, Dal, Dzal, Ro, Za, Sin, Syin, Shod, Dhod,
Tho, Zho, 'Ain, Ghoin, Fa, Qof, Kaf, Lam, Mim, Nun, Wau, Ha, Ya, ditambah Lam Alif dan Hamzah. Ḥa (titik di bawah H) adalah
huruf ke-6, ditulis begitu agar tidak tertukar dengan Ha (huruf ke-27).

## File

- `pdf/Huruf-Hijaiyah-lengkap.pdf` : sampul, tabel huruf, semua lembar, kunci, dan lembar bintang (14 halaman)
- `pdf/Tabel-Huruf-Hijaiyah.pdf` : tabel 28 huruf ditambah Lam Alif dan Hamzah, bisa ditempel di dinding
- `pdf/Kunci-dan-Panduan.pdf` : kunci jawaban dan tanda anak sudah bisa
- `pdf/Lembar-Bintang.pdf` : lembar penghargaan untuk diwarnai
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman, termasuk `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (kunci dihitung dan dicek dengan assert)
- `sumber/arab.py` : penyusun huruf Arab (HarfBuzz + fontTools), karena reportlab tidak bisa menyusun huruf Arab
- `sumber/icons.py` : bentuk bintang (disalin dari seri Calistung)
- `sumber/font/` : Noto Naskh Arabic v2.021 (SIL Open Font License, lihat `OFL.txt`)

## Membuat ulang

```
python3 -m pip install reportlab uharfbuzz fonttools
python3 hijaiyah-tk/sumber/gen.py hijaiyah-tk/pdf
```

Catatan: skrip menulis `per-lembar/` di dalam folder keluaran yang diberikan.
