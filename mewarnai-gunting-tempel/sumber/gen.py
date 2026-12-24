# -*- coding: utf-8 -*-
# Seri Warnai, Gunting, Tempel (deswara.id/worksheet): mahkota, topeng hewan, boneka jari, dan jam tangan kertas.
# Garis putus-putus = garis gunting, bidang arsir = tempat lem. Semua gambar digambar sendiri.
# Pakai: python3 gen.py <folder keluaran>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from halaman import *
from garis import heart_d, star_d, ellipse_d
from topeng import PAKAI
from hewan import HEWAN
import orang

CFG['series'] = 'WARNAI, GUNTING, TEMPEL'

def cut_rect(c, x, y, w, h, r=8):
    c.saveState(); cut_style(c); c.roundRect(x, y, w, h, r, stroke=1, fill=0); c.restoreState()
    scissors(c, x + 16, y + h, 9)

def strip(c, x, y, w, h, motif='bintang', glue='kanan', label=None):
    """pita panjang untuk dilingkarkan: garis gunting, motif untuk diwarnai, bidang lem"""
    cut_rect(c, x, y, w, h, 6)
    gw = 46
    gx = x + w - gw - 4 if glue == 'kanan' else x + 4
    glue_area(c, gx, y + 4, gw, h - 8)
    a = Art(c, 0, 0, 1, 0)
    x0 = x + 14 if glue == 'kanan' else x + gw + 14
    x1 = x0 + (w - gw - 28)
    n = int((x1 - x0) // (h * 0.95))
    for k in range(n):
        cx = x0 + (k + 0.5) * (x1 - x0) / n; cy = y + h / 2
        a = Art(c, cx - h * 0.35, cy - h * 0.35, h * 0.7 / 100, 100)
        if motif == 'bintang': (a.shape(star_d(50, 54, 44), 6) if k % 2 == 0 else a.circle(50, 50, 30, 6))
        elif motif == 'hati': (a.shape(heart_d(50, 52, 40), 6) if k % 2 == 0 else a.circle(50, 50, 22, 6))
        elif motif == 'bunga':
            from kit import petal_flower
            petal_flower(a, 50, 50, 44, 5, 5.5) if k % 2 == 0 else a.shape(star_d(50, 54, 38), 6)
        elif motif == 'titik': a.circle(50, 50, 28, 6)
    if label: text(c, x + (w - gw) / 2 if glue == 'kanan' else x + gw + (w - gw) / 2, y - 12, label, 9.5, 'CI', MUTED, 'c')

def sheet_crown(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    ob = PAKAI[sh['obj']]
    ch = 230
    a = put(c, ob, x0 + 16, y1 - 14 - ch, x1 - x0 - 32, ch)
    text(c, x0 + 22, y1 - 26, 'gunting di garis tebal', 9.5, 'CI', MUTED)
    sw = x1 - x0 - 32; sh_h = 54
    yy = y1 - 14 - ch - 40
    text(c, x0 + 16, yy, 'Pita mahkota (2 buah). Tempel di kiri dan kanan mahkota, sesuaikan dengan ukuran kepala.', 11, 'CB', INK)
    for k in range(2):
        strip(c, x0 + 16, yy - 24 - (k + 1) * sh_h - k * 26, sw, sh_h, sh['motif'], 'kanan' if k == 0 else 'kiri')
    # cara merakit
    by = y0 + 14; bh = yy - 24 - 2 * sh_h - 26 - 18 - by
    if bh > 60:
        steps = ['1. Warnai', '2. Gunting', '3. Tempel pita', '4. Pakai!']
        bw = (x1 - x0 - 32 - 3 * 10) / 4
        for k, s in enumerate(steps):
            bx = x0 + 16 + k * (bw + 10)
            box(c, bx, by, bw, bh, 8)
            text(c, bx + bw / 2, by + bh / 2 - 5, s, 13, 'CB', INK, 'c')

def sheet_mask(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    put(c, PAKAI[sh['obj']], x0 + 14, y0 + 30, x1 - x0 - 28, y1 - y0 - 44)
    text(c, x0 + 16, y0 + 12, 'Garis putus-putus di mata: lubang mata, digunting orang dewasa.  \u25ce = dilubangi untuk tali.', 10, 'CI', MUTED)

def puppet_card(c, x, y, w, h, obj, name=None):
    cut_rect(c, x, y + 44, w, h - 44, 10)
    put(c, obj, x + 8, y + 52 + (16 if name else 0), w - 16, h - 64 - (16 if name else 0))
    if name: text(c, x + w / 2, y + 54, name, 14, 'CB', INK, 'c')
    strip(c, x + 4, y + 4, w - 8, 30, 'titik', 'kanan')

FAMILY = [('Ayah', dict(hair='cepak', top='kemeja', bottom='celana',
                        over_head=lambda t: t.shape('M 100 117 C 92 111, 82 113, 79 121 C 88 119, 94 121, 100 119 C 106 121, 112 119, 121 121 C 118 113, 108 111, 100 117 Z', 3.0))),
          ('Ibu', dict(hair='hijab', bottom='gamis', arms=('depan', 'depan'))),
          ('Kakak', dict(hair='kuncir', bottom='rok', sleeve='pendek')),
          ('Adik', dict(hair='pendek', bottom='pendek', sleeve='pendek', mouth='tawa', arms=('samping', 'samping')))]

def mk_person(kw):
    return Obj(200, 340, lambda a: orang.kid(orang.T(a), **kw))

def sheet_puppets(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    gx, gy = 14, 14
    cw = (x1 - x0 - 24 - gx) / 2; chh = (y1 - y0 - 24 - gy) / 2
    for k, (name, obj) in enumerate(sh['items']):
        cx = x0 + 12 + (k % 2) * (cw + gx); cy = y1 - 12 - (k // 2 + 1) * chh - (k // 2) * gy
        puppet_card(c, cx, cy, cw, chh, obj, name if sh.get('names') else None)

def sheet_watch(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    hh = (y1 - y0 - 30) / 2
    for k, t in enumerate(('Jam bangun pagiku', 'Jam berangkat sekolahku')):
        yb = y1 - 12 - (k + 1) * hh - k * 6
        text(c, x0 + 18, yb + hh - 18, t + ':  gambar jarum jamnya', 12.5, 'CB', INK)
        cw = x1 - x0 - 44; chh = hh - 70
        cut_rect(c, x0 + 22, yb + 26, cw, chh, 14)
        put(c, PAKAI['jam tangan'], x0 + 30, yb + 30, cw - 16, chh - 8)
        glue_area(c, x0 + 30, yb + 30 + chh / 2 - 18, 34, 36)
    text(c, x0 + 16, y0 + 12, 'Tempel ujung yang berarsir di balik ujung lainnya setelah jam dilingkarkan di pergelangan tangan.', 10, 'CI', MUTED)

MASK_INSTR = 'Warnai topengnya. Minta orang dewasa menggunting garis luar dan lubang mata, lalu pasang tali di kiri dan kanan.'
MASK_TIPS = ('Pakai gunting kecil berujung tumpul dan dampingi anak. Lubang mata dan lubang tali sebaiknya digunting atau dilubangi '
             'orang dewasa. Topeng lebih kuat bila ditempel dulu ke kertas karton sebelum digunting. Tali bisa dari karet gelang atau benang wol.')
PUP_INSTR = 'Warnai boneka dan cincinnya. Gunting di garis putus-putus. Lingkarkan cincin di jari, lem, lalu tempel bonekanya.'

SHEETS = [
 dict(code='GT1', kind='MAHKOTA', title='Mahkota Raja dan Ratu', cover='Mahkota berhias permata', obj='mahkota raja', motif='bintang', f=sheet_crown,
      instr='Warnai mahkota dan pitanya. Gunting di garis tebal dan garis putus-putus, lalu tempel pita di kedua sisi mahkota.',
      tips='Dampingi anak saat menggunting dan pakai gunting berujung tumpul. Bagian puncak mahkota yang runcing boleh digunting lebih '
           'longgar oleh orang dewasa. Ukur keliling kepala anak dengan pita, lalu tempel ujungnya dengan lem atau selotip.'),
 dict(code='GT2', kind='MAHKOTA', title='Mahkota Bunga', cover='Mahkota dengan lima bunga', obj='mahkota bunga', motif='bunga', f=sheet_crown,
      instr='Warnai bunga, daun, dan pitanya. Gunting di garis tebal dan garis putus-putus, lalu tempel pita di kedua sisi.',
      tips='Bunga boleh diwarnai berbeda-beda. Mahkota bunga cocok untuk peringatan Hari Kartini atau ulang tahun. '
           'Untuk tangan kecil, potong dulu kertas menjadi bagian kecil supaya mudah dipegang.'),
 dict(code='GT3', kind='TOPENG', title='Topeng Kucing', cover='Topeng wajah kucing', obj='kucing', f=sheet_mask, instr=MASK_INSTR, tips=MASK_TIPS),
 dict(code='GT4', kind='TOPENG', title='Topeng Singa', cover='Topeng singa berambut lebat', obj='singa', f=sheet_mask, instr=MASK_INSTR,
      tips='Ajak anak mewarnai surai singa dengan cokelat atau jingga, lalu menirukan suara singa. ' + MASK_TIPS.split('. ', 1)[1]),
 dict(code='GT5', kind='TOPENG', title='Topeng Kelinci', cover='Topeng kelinci bertelinga panjang', obj='kelinci', f=sheet_mask, instr=MASK_INSTR,
      tips='Telinga kelinci panjang dan mudah sobek; tempel dulu lembar ini ke karton atau kertas tebal. ' + MASK_TIPS.split('. ', 1)[1]),
 dict(code='GT6', kind='TOPENG', title='Topeng Beruang', cover='Topeng beruang bertelinga bulat', obj='beruang', f=sheet_mask, instr=MASK_INSTR,
      tips='Pakai topeng-topeng ini untuk bercerita atau bermain peran bersama teman. ' + MASK_TIPS),
 dict(code='GT7', kind='BONEKA JARI', title='Boneka Jari Hewan Ternak', cover='Ayam, sapi, domba, kelinci', f=sheet_puppets, instr=PUP_INSTR,
      items=[(None, HEWAN['ayam']), (None, HEWAN['sapi']), (None, HEWAN['domba']), (None, HEWAN['kelinci'])],
      tips='Anak cukup menggunting kotak putus-putus yang lurus, tidak perlu mengikuti bentuk hewan. Ukur cincin di jari anak sebelum dilem. '
           'Mainkan sambil menyanyikan lagu hewan dan menirukan suaranya.'),
 dict(code='GT8', kind='BONEKA JARI', title='Boneka Jari Keluargaku', cover='Ayah, ibu, kakak, adik', f=sheet_puppets, instr=PUP_INSTR, names=True,
      items=[(n, mk_person(kw)) for n, kw in FAMILY],
      tips='Ajak anak mewarnai baju sesuai baju keluarganya sendiri. Anak juga boleh mengganti nama dan menggambar kacamata, kumis, '
           'atau rambut supaya mirip anggota keluarganya. Pakai untuk bercerita tentang kegiatan keluarga di rumah.'),
 dict(code='GT9', kind='BONEKA JARI', title='Boneka Jari Kebun Binatang', cover='Gajah, jerapah, zebra, ular', f=sheet_puppets, instr=PUP_INSTR,
      items=[(None, HEWAN['gajah']), (None, HEWAN['jerapah']), (None, HEWAN['zebra']), (None, HEWAN['ular'])],
      tips='Ajak anak bercerita: hewan mana yang paling besar, paling tinggi, dan paling panjang? Simpan boneka jari di dalam amplop '
           'supaya bisa dimainkan lagi.'),
 dict(code='GT10', kind='JAM TANGAN', title='Jam Tangan Kertas', cover='Dua jam tangan untuk dipakai', f=sheet_watch,
      instr='Gambar jarum jamnya, lalu warnai. Gunting di garis putus-putus dan lingkarkan di pergelangan tanganmu.',
      tips='Bantu anak menggambar jarum pendek (jam) dan jarum panjang (menit), misalnya jam 6 tepat untuk bangun pagi. '
           'Tidak perlu tepat; yang penting anak mengenal bahwa jam punya angka 1 sampai 12.'),
]
for s in SHEETS:
    s['sub'] = {'MAHKOTA': 'Mewarnai, menggunting, menempel mahkota', 'TOPENG': 'Mewarnai dan memakai topeng hewan',
                'BONEKA JARI': 'Mewarnai dan membuat boneka jari', 'JAM TANGAN': 'Mewarnai dan membuat jam tangan'}[s['kind']] + ' \u00b7 usia 4-6 tahun'

def build_sheet(c, sh):
    sh['f'](c, sh)

def build_cover(c):
    cover(c, 'Warnai, Gunting, Tempel', 'Mahkota, topeng hewan, boneka jari, dan jam tangan kertas',
          '10 lembar  \u00b7  TK/PAUD usia 4-6 tahun  \u00b7  hitam putih, hemat tinta',
          [PAKAI['mahkota raja'], PAKAI['singa'], HEWAN['ayam'], mk_person(FAMILY[2][1]), PAKAI['jam tangan']], SHEETS,
          '1. Cetak di kertas A4, lebih baik kertas tebal (HVS 100 gram atau karton tipis). Warnai dulu, baru digunting.<br/>'
          '2. Garis putus-putus dan garis tebal paling luar = garis gunting. Bidang berarsir bertulisan LEM = tempat lem.<br/>'
          '3. Pakai gunting kecil berujung tumpul dan selalu dampingi anak. Lubang mata topeng digunting orang dewasa.',
          'Menggunting, menempel, dan merakit melatih motorik halus dan koordinasi mata-tangan, sejalan dengan Capaian Pembelajaran PAUD '
          'Kurikulum Merdeka (Jati Diri; Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni). Semua gambar dibuat sendiri untuk deswara.id.')

def build_kunci(c):
    top = kunci_head(c, 'Panduan Merakit', 'Cara membuat setiap kerajinan, dan cara menggunting dengan aman.')
    st = sty(11, 14.5)
    para(c, '<b>Aman saat menggunting</b><br/>'
            '\u2022 Pakai gunting kecil berujung tumpul. Anak duduk saat menggunting, tidak berjalan sambil membawa gunting.<br/>'
            '\u2022 Ajari pegangan: ibu jari di lubang kecil, dua jari di lubang besar, ujung gunting menjauh dari badan.<br/>'
            '\u2022 Tangan yang lain memegang dan memutar kertas, bukan guntingnya.<br/>'
            '\u2022 Lubang mata topeng dan lubang tali dikerjakan orang dewasa.<br/><br/>'
            '<b>Mahkota (GT1, GT2)</b><br/>'
            'Gunting mahkota di garis tebal paling luar dan dua pita di garis putus-putus. Tempel satu pita di sisi kiri mahkota dan satu di sisi kanan '
            '(bidang LEM di belakang mahkota). Lingkarkan di kepala anak, lalu tempel kedua ujung pita yang bertemu. Potong sisa pita bila kepanjangan.<br/><br/>'
            '<b>Topeng (GT3-GT6)</b><br/>'
            'Tempel lembar ke karton bila ada. Gunting garis luar topeng. Orang dewasa menggunting lubang mata (garis putus-putus) dan melubangi dua titik '
            'bertanda lingkaran. Ikat karet gelang atau benang wol di kedua lubang.<br/><br/>'
            '<b>Boneka jari (GT7-GT9)</b><br/>'
            'Gunting kotak boneka dan pita cincin di garis putus-putus. Lingkarkan pita di jari anak, tempel bidang LEM, lalu lepaskan. '
            'Tempel boneka di depan cincin. Satu lembar menjadi empat boneka untuk bercerita.<br/><br/>'
            '<b>Jam tangan (GT10)</b><br/>'
            'Gambar jarum jam: jarum pendek menunjuk jam, jarum panjang menunjuk menit. Gunting di garis putus-putus, lingkarkan di pergelangan tangan, '
            'lalu tempel ujung berarsir di bawah ujung lainnya.<br/><br/>'
            '<b>Tanda anak sudah bisa</b><br/>'
            '\u2022 Membuka dan menutup gunting dengan satu tangan.<br/>'
            '\u2022 Menggunting garis lurus sampai ujung tanpa banyak keluar garis.<br/>'
            '\u2022 Menempel bagian sesuai tanda LEM dan merakit dengan sedikit bantuan.',
         M, top - 4, W - 2 * M, st)
    footer(c, 'Panduan merakit')

if __name__ == '__main__':
    build_all(sys.argv[1], 'Warnai Gunting Tempel', 'Warnai-Gunting-Tempel', build_cover, build_sheet, SHEETS, build_kunci)
    print('ok')
