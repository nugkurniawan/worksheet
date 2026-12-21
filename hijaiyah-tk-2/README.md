# Huruf Hijaiyah 2 TK/TPQ

10 lembar berwarna lanjutan seri [Huruf Hijaiyah](../hijaiyah-tk/) (yang berhenti di fathah), usia 5-7 tahun (TK dan TPQ):
H11 Mengenal Kasrah, H12 Mengenal Dhommah, H13 Tebalkan Harakat, H14 Apa Harakatnya?, H15 Ba Bi Bu,
H16 Dengar dan Lingkari, H17 Mengenal Tanwin (fathatain, kasratain, dhommatain), H18 Jodohkan Tanwin,
H19 Gabung Jadi Kata, H20 Kata Bertanwin (dengan gambar).

Cara baca mengikuti yang lazim di TPQ dan buku Iqro: huruf tebal berharakat fathah dibaca dengan bunyi o (ro, qo),
dengan kasrah dan dhommah tetap i dan u. Kata di H19 dan H20 hanya memakai fathah, kasrah, dhommah, dan tanwin
(tanpa sukun, mad, atau tasydid). Kata-kata itu kata sehari-hari, bukan kutipan ayat.

## File

- `pdf/Huruf-Hijaiyah-2-lengkap.pdf` : sampul, tabel harakat dan tanwin, semua lembar, kunci, dan lembar bintang (14 halaman)
- `pdf/Tabel-Harakat-dan-Tanwin.pdf` : 6 tanda baca dan tabel a-i-u untuk 10 huruf, bisa ditempel di dinding
- `pdf/Kunci-dan-Panduan.pdf` : kunci jawaban dan tanda anak sudah bisa
- `pdf/Lembar-Bintang.pdf` : lembar penghargaan untuk diwarnai
- `per-lembar/` : PDF per lembar
- `pratinjau/` : PNG tiap halaman, termasuk `00-semua-lembar.png`
- `sumber/gen.py` : skrip pembuat PDF (bacaan dan kunci dihitung dari data dan dicek dengan assert)
- `sumber/arab.py` : penyusun huruf Arab (HarfBuzz + fontTools), disalin dari seri Huruf Hijaiyah
- `sumber/icons.py`, `sumber/gambar.py` : gambar sederhana buatan sendiri (bintang, bulan, ikan, daun, susu, anggur, pohon)
- `sumber/font/` : Noto Naskh Arabic v2.021 (SIL Open Font License, lihat `OFL.txt`)

## Membuat ulang

```
python3 -m pip install reportlab uharfbuzz fonttools
python3 hijaiyah-tk-2/sumber/gen.py hijaiyah-tk-2/pdf
```

Catatan: skrip menulis `per-lembar/` di dalam folder keluaran yang diberikan.
