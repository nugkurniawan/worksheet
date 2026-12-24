# -*- coding: utf-8 -*-
# Seri Indonesiaku (deswara.id/worksheet): mewarnai pakaian adat, rumah adat, alat musik, makanan khas, dan bendera
# Merah Putih, dengan nama dan asal daerahnya, serta kata untuk ditebalkan. Semua gambar digambar sendiri (indonesia.py).
# Pakai: python3 gen.py <folder keluaran>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from halaman import *
import huruf
from indonesia import BAJU, RUMAH, MUSIK, MAKAN, BENDERA

CFG['series'] = 'INDONESIAKU'

def label_block(c, x, y, w, name, asal, word):
    """nama dan asal daerah, lalu kata titik-titik untuk ditebalkan"""
    text(c, x + w / 2, y + 92, name, 15, 'CB', INK, 'c')
    text(c, x + w / 2, y + 76, asal, 11.5, 'CI', MUTED, 'c')
    ut = 17
    while huruf.width(word) * ut > w - 30 and ut > 9: ut -= 0.5
    ww = huruf.width(word) * ut
    b = y + 4 + ut * (1.0 if any(ch in 'gjpqy' for ch in word) else 0.3)
    huruf.guide(c, x + 12, x + w - 12, b, ut)
    huruf.draw(c, word, x + w / 2 - ww / 2, b, ut, 'trace')

def sheet_two(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    items = sh['items']; side = sh.get('layout') == 'side'
    gap = 12; lab = 112
    if side:
        pw = (x1 - x0 - 24 - gap) / 2; ph = y1 - y0 - 24
        rects = [(x0 + 12 + k * (pw + gap), y0 + 12, pw, ph) for k in range(2)]
    else:
        pw = x1 - x0 - 24; ph = (y1 - y0 - 24 - gap) / 2
        rects = [(x0 + 12, y1 - 12 - (k + 1) * ph - k * gap, pw, ph) for k in range(2)]
    for (rx, ry, rw, rh), (obj, name, asal, word) in zip(rects, items):
        box(c, rx, ry, rw, rh, 10)
        if side:
            put(c, obj, rx + 10, ry + lab + 4, rw - 20, rh - lab - 14)
            c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(rx + 10, ry + lab, rx + rw - 10, ry + lab)
            label_block(c, rx + (rw - min(rw, 300)) / 2, ry + 4, min(rw, 300), name, asal, word)
        else:
            lw = 205
            put(c, obj, rx + 8, ry + 8, rw - lw - 20, rh - 16)
            c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(rx + rw - lw - 6, ry + 12, rx + rw - lw - 6, ry + rh - 12)
            label_block(c, rx + rw - lw, ry + rh / 2 - 52, lw - 6, name, asal, word)

def sheet_flag(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    lab = 112
    box(c, x0 + 12, y0 + 12, x1 - x0 - 24, y1 - y0 - 24, 10)
    put(c, BENDERA, x0 + 22, y0 + lab + 16, x1 - x0 - 44, y1 - y0 - lab - 40)
    c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(x0 + 22, y0 + lab + 12, x1 - 22, y0 + lab + 12)
    label_block(c, x0 + (x1 - x0) / 2 - 160, y0 + 16, 320, 'Bendera Merah Putih', 'bendera negara Indonesia', 'merah putih')

SHEETS = [
 dict(code='IN1', kind='PAKAIAN ADAT', title='Pakaian Adat Jawa Tengah', cover='Beskap, blangkon, kebaya, jarik', layout='side',
      items=[(BAJU['jawa laki-laki'], 'Beskap dan blangkon', 'Jawa Tengah', 'beskap'), (BAJU['jawa perempuan'], 'Kebaya dan sanggul', 'Jawa Tengah', 'kebaya')],
      tips='Laki-laki memakai beskap (jas berkancing miring) dan blangkon (penutup kepala). Perempuan memakai kebaya dan rambut disanggul. '
           'Keduanya memakai kain jarik bermotif batik. Ajak anak mewarnai motif batik dengan warna cokelat atau sesukanya.'),
 dict(code='IN2', kind='PAKAIAN ADAT', title='Pakaian Adat Bali', cover='Udeng, kamen, kebaya, selendang', layout='side',
      items=[(BAJU['bali laki-laki'], 'Udeng dan kamen', 'Bali', 'udeng'), (BAJU['bali perempuan'], 'Kebaya dan selendang', 'Bali', 'selendang')],
      tips='Laki-laki Bali memakai udeng (ikat kepala), baju putih, dan kamen (kain) dengan saput di atasnya. Perempuan memakai kebaya, kamen, '
           'selendang di pinggang, dan bunga di sanggul. Pakaian ini dipakai saat upacara dan hari besar.'),
 dict(code='IN3', kind='PAKAIAN ADAT', title='Pakaian Adat Minangkabau', cover='Tingkuluak, deta, kain samping', layout='side',
      items=[(BAJU['minang laki-laki'], 'Deta dan kain samping', 'Sumatra Barat', 'deta'), (BAJU['minang perempuan'], 'Tingkuluak', 'Sumatra Barat', 'tingkuluak')],
      tips='Pakaian adat Minangkabau dari Sumatra Barat. Perempuan (Bundo Kanduang) memakai tingkuluak, penutup kepala yang bentuknya seperti tanduk. '
           'Laki-laki memakai deta (ikat kepala) dan kain samping di pinggang. Bentuk tanduk juga ada pada atap rumah gadang (IN4).'),
 dict(code='IN4', kind='RUMAH ADAT', title='Joglo dan Rumah Gadang', cover='Rumah adat Jawa Tengah dan Sumatra Barat',
      items=[(RUMAH['joglo'], 'Joglo', 'Jawa Tengah', 'joglo'), (RUMAH['rumah gadang'], 'Rumah Gadang', 'Sumatra Barat', 'rumah gadang')],
      tips='Joglo punya atap tinggi di bagian tengah yang ditopang tiang-tiang kayu. Rumah gadang berdiri di atas tiang dan atapnya melengkung '
           'runcing (gonjong) seperti tanduk kerbau. Tanyakan: rumah mana yang punya tangga?'),
 dict(code='IN5', kind='RUMAH ADAT', title='Honai dan Tongkonan', cover='Rumah adat Papua dan Sulawesi Selatan',
      items=[(RUMAH['honai'], 'Honai', 'Papua', 'honai'), (RUMAH['tongkonan'], 'Tongkonan', 'Sulawesi Selatan', 'tongkonan')],
      tips='Honai adalah rumah bulat beratap jerami dari pegunungan Papua; pintunya kecil supaya rumah tetap hangat. Tongkonan adalah rumah adat Toraja '
           'di Sulawesi Selatan; atapnya melengkung seperti perahu dan dindingnya penuh ukiran. Anak boleh mewarnai ukiran dengan banyak warna.'),
 dict(code='IN6', kind='ALAT MUSIK', title='Angklung dan Kendang', cover='Alat musik Jawa Barat dan Jawa', layout='side',
      items=[(MUSIK['angklung'], 'Angklung', 'Jawa Barat', 'angklung'), (MUSIK['kendang'], 'Kendang', 'Jawa', 'kendang')],
      tips='Angklung terbuat dari bambu dan dimainkan dengan digoyangkan. Kendang adalah gendang dari kayu dan kulit yang ditabuh dengan tangan, '
           'dipakai dalam gamelan. Ajak anak menirukan bunyinya: angklung "klung-klung", kendang "dung-tak".'),
 dict(code='IN7', kind='ALAT MUSIK', title='Sasando dan Tifa', cover='Alat musik NTT dan Papua', layout='side',
      items=[(MUSIK['sasando'], 'Sasando', 'Nusa Tenggara Timur', 'sasando'), (MUSIK['tifa'], 'Tifa', 'Papua dan Maluku', 'tifa')],
      tips='Sasando dari Pulau Rote, Nusa Tenggara Timur, dimainkan dengan dipetik; senarnya dikelilingi daun lontar yang membuat bunyinya keras. '
           'Tifa adalah gendang panjang dari Papua dan Maluku yang ditabuh dengan tangan. Mana yang dipetik, mana yang ditabuh?'),
 dict(code='IN8', kind='MAKANAN KHAS', title='Tumpeng dan Sate', cover='Makanan khas Jawa dan Madura',
      items=[(MAKAN['tumpeng'], 'Tumpeng', 'Jawa', 'tumpeng'), (MAKAN['sate'], 'Sate Madura', 'Madura, Jawa Timur', 'sate')],
      tips='Tumpeng adalah nasi berbentuk kerucut dengan lauk di sekelilingnya, biasa dibuat untuk syukuran. Sate adalah daging yang ditusuk lalu '
           'dibakar, disajikan dengan bumbu kacang dan lontong. Tanyakan lauk apa saja yang anak lihat di sekeliling tumpeng.'),
 dict(code='IN9', kind='MAKANAN KHAS', title='Rendang dan Pempek', cover='Makanan khas Sumatra Barat dan Sumatra Selatan',
      items=[(MAKAN['rendang'], 'Rendang', 'Sumatra Barat', 'rendang'), (MAKAN['pempek'], 'Pempek', 'Sumatra Selatan', 'pempek')],
      tips='Rendang adalah daging yang dimasak lama dengan santan dan bumbu sampai cokelat gelap, dari Minangkabau di Sumatra Barat. '
           'Pempek dari Palembang, Sumatra Selatan, dibuat dari ikan dan sagu, dimakan dengan kuah cuko. Makanan apa yang khas dari daerahmu?'),
 dict(code='IN10', kind='MERAH PUTIH', title='Bendera Merah Putih', cover='Bendera negara Indonesia',
      instr='Warnai bagian atas bendera dengan merah, bagian bawah biarkan putih. Warnai juga anak-anak yang hormat bendera.',
      tips='Bendera Indonesia berwarna merah di atas dan putih di bawah. Ajak anak menyebut warnanya dan menirukan sikap hormat bendera. '
           'Cocok dikerjakan menjelang 17 Agustus atau upacara hari Senin.'),
]
for s in SHEETS:
    s.setdefault('instr', 'Warnai gambarnya. Baca nama dan asal daerahnya, lalu tebalkan kata titik-titik di bawahnya.')
    s['sub'] = 'Mengenal budaya Indonesia sambil mewarnai \u00b7 usia 4-6 tahun'

def build_sheet(c, sh):
    (sheet_flag if sh['code'] == 'IN10' else sheet_two)(c, sh)

def build_cover(c):
    cover(c, 'Indonesiaku', 'Mewarnai pakaian adat, rumah adat, alat musik, dan makanan khas',
          '10 lembar  \u00b7  TK/PAUD usia 4-6 tahun  \u00b7  hitam putih, hemat tinta',
          [BAJU['jawa perempuan'], RUMAH['rumah gadang'], MUSIK['angklung'], MAKAN['tumpeng'], BAJU['minang perempuan']], SHEETS,
          '1. Cetak hitam putih di kertas A4. Satu lembar sekali duduk, sekitar 15-20 menit.<br/>'
          '2. Bacakan nama dan asal daerah setiap gambar. Anak mewarnai, lalu menebalkan kata titik-titik dari titik hitam.<br/>'
          '3. Halaman Panduan berisi cerita singkat tentang setiap gambar untuk dibacakan orang tua atau guru.',
          'Mengenal keragaman budaya Indonesia dan cinta tanah air sejalan dengan Capaian Pembelajaran PAUD Kurikulum Merdeka '
          '(Nilai Agama dan Budi Pekerti; Jati Diri; Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni). Semua gambar dibuat sendiri untuk deswara.id.')

def build_kunci(c):
    top = kunci_head(c, 'Panduan', 'Cerita singkat tentang setiap gambar, untuk dibacakan kepada anak.')
    rows = [
        ('Pakaian adat Jawa Tengah (IN1)', 'Beskap adalah jas berkancing miring, blangkon adalah penutup kepala dari kain batik. Perempuan memakai kebaya dan sanggul. Keduanya memakai jarik.'),
        ('Pakaian adat Bali (IN2)', 'Udeng adalah ikat kepala laki-laki Bali. Kamen adalah kain yang dililitkan. Perempuan memakai kebaya, selendang di pinggang, dan bunga di sanggul.'),
        ('Pakaian adat Minangkabau (IN3)', 'Tingkuluak adalah penutup kepala perempuan yang bentuknya seperti tanduk. Laki-laki memakai deta di kepala dan kain samping di pinggang.'),
        ('Joglo, Jawa Tengah (IN4)', 'Rumah kayu dengan atap tinggi di tengah yang ditopang tiang. Bagian depannya terbuka untuk menerima tamu.'),
        ('Rumah gadang, Sumatra Barat (IN4)', 'Rumah panggung beratap gonjong yang runcing melengkung seperti tanduk kerbau.'),
        ('Honai, Papua (IN5)', 'Rumah bulat beratap jerami di pegunungan Papua. Pintunya kecil dan tidak berjendela supaya hangat.'),
        ('Tongkonan, Sulawesi Selatan (IN5)', 'Rumah adat Toraja beratap melengkung seperti perahu, berdiri di atas tiang, dindingnya penuh ukiran.'),
        ('Angklung, Jawa Barat (IN6)', 'Alat musik dari tabung bambu yang dibunyikan dengan digoyangkan. Satu angklung berbunyi satu nada.'),
        ('Kendang, Jawa (IN6)', 'Gendang dari kayu dengan kulit di kedua sisinya, ditabuh dengan telapak tangan dalam gamelan.'),
        ('Sasando, Nusa Tenggara Timur (IN7)', 'Alat musik petik dari Pulau Rote. Tabung bambunya dikelilingi daun lontar.'),
        ('Tifa, Papua dan Maluku (IN7)', 'Gendang panjang berbentuk seperti jam pasir, ditabuh dengan tangan untuk mengiringi tarian.'),
        ('Tumpeng, Jawa (IN8)', 'Nasi berbentuk kerucut dengan lauk di sekelilingnya, dibuat untuk syukuran.'),
        ('Sate Madura, Jawa Timur (IN8)', 'Potongan daging yang ditusuk dan dibakar, dimakan dengan bumbu kacang dan lontong.'),
        ('Rendang, Sumatra Barat (IN9)', 'Daging yang dimasak lama dengan santan dan bumbu sampai kering dan cokelat.'),
        ('Pempek, Sumatra Selatan (IN9)', 'Makanan dari ikan dan sagu khas Palembang, dimakan dengan kuah cuko.'),
        ('Bendera Merah Putih (IN10)', 'Bendera negara Indonesia: merah di atas berarti berani, putih di bawah berarti suci.'),
    ]
    y = top - 6; st = sty(10.5, 13.4)
    for t, d in rows:
        y = para(c, '<b>' + t + '.</b> ' + d, M, y, W - 2 * M, st) - 5
    y -= 8
    para(c, '<b>Tanda anak sudah bisa</b><br/>'
            '\u2022 Menyebut nama benda dan menunjuk gambarnya.<br/>'
            '\u2022 Tahu bahwa Indonesia punya banyak daerah dengan pakaian, rumah, musik, dan makanan yang berbeda.<br/>'
            '\u2022 Menebalkan kata dari titik hitam.', M, y, W - 2 * M, sty(10.5, 13.4))
    footer(c, 'Panduan')

if __name__ == '__main__':
    build_all(sys.argv[1], 'Indonesiaku', 'Indonesiaku', build_cover, build_sheet, SHEETS, build_kunci)
    print('ok')
