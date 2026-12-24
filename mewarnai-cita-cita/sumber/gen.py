# -*- coding: utf-8 -*-
# Seri Cita-citaku (deswara.id/worksheet): mewarnai anak dengan pakaian kerja, membaca kalimat pendek, dan menebalkan
# nama pekerjaannya. CC10 menggambar cita-cita sendiri. Semua gambar digambar sendiri (cita.py, orang.py).
# Pakai: python3 gen.py <folder keluaran>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from halaman import *
import huruf
from cita import CITA

CFG['series'] = 'CITA-CITAKU'

def sheet_job(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    lab = 132
    box(c, x0 + 12, y0 + 12, x1 - x0 - 24, y1 - y0 - 24, 10)
    put(c, CITA[sh['obj']], x0 + 22, y0 + lab + 18, x1 - x0 - 44, y1 - y0 - lab - 40)
    c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(x0 + 24, y0 + lab + 12, x1 - 24, y0 + lab + 12)
    cx = (x0 + x1) / 2
    text(c, cx, y0 + lab - 14, sh['line'], 15, 'CB', INK, 'c')
    word = sh['word']; ut = 24
    while huruf.width(word) * ut > x1 - x0 - 120: ut -= 1
    ww = huruf.width(word) * ut
    b = y0 + 24 + (ut if any(ch in 'gjpqy' for ch in word) else ut * 0.4)
    huruf.guide(c, x0 + 40, x1 - 40, b, ut)
    x = huruf.draw(c, word, cx - ww / 2, b, ut, 'trace')

def sheet_free(c, sh):
    x0, y0, x1, y1 = frame(c, sh)
    lab = 150
    c.saveState(); c.setStrokeColor(OUTLINE); c.setLineWidth(1.6); c.setDash(6, 4)
    c.roundRect(x0 + 12, y0 + lab + 12, x1 - x0 - 24, y1 - y0 - lab - 24, 12, stroke=1, fill=0); c.restoreState()
    text(c, (x0 + x1) / 2, y0 + lab + 26, 'gambar dirimu saat sudah besar nanti', 12, 'CI', MUTED, 'c')
    from reportlab.lib.colors import white
    st = sty(17, 22, 'CB')
    text(c, x0 + 20, y0 + lab - 16, 'Aku ingin menjadi', 18, 'CB', INK)
    ut = 20
    huruf.guide(c, x0 + 190, x1 - 20, y0 + lab - 22, ut)
    text(c, x0 + 20, y0 + 74, 'Karena aku ingin', 15, 'CB', INK)
    for k in range(2):
        dotline(c, x0 + 150 - (0 if k == 0 else 130), x1 - 20, y0 + 72 - k * 34)
    text(c, x0 + 20, y0 + 20, 'Nama:', 12, 'C', MUTED)

SHEETS = [
 dict(code='CC1', obj='dokter', title='Aku Ingin Menjadi Dokter', cover='Dokter merawat orang sakit', word='dokter', line='Dokter memeriksa dan merawat orang sakit.',
      tips='Ceritakan bahwa dokter memakai stetoskop untuk mendengar detak jantung. Ajak anak bermain dokter-dokteran. Jas dokter biasanya putih, tetapi anak boleh mewarnai sesukanya.'),
 dict(code='CC2', obj='guru', title='Aku Ingin Menjadi Guru', cover='Guru mengajar di kelas', word='guru', line='Guru mengajar murid membaca dan berhitung.',
      tips='Tanyakan nama guru anak di sekolah dan pelajaran yang paling disukai. Ajak anak bergantian menjadi guru dan murid.'),
 dict(code='CC3', obj='petani', title='Aku Ingin Menjadi Petani', cover='Petani menanam padi', word='petani', line='Petani menanam padi dan sayur.',
      tips='Petani memakai caping supaya tidak kepanasan dan cangkul untuk menggemburkan tanah. Ceritakan bahwa nasi yang kita makan berasal dari padi yang ditanam petani.'),
 dict(code='CC4', obj='polisi', title='Aku Ingin Menjadi Polisi', cover='Polisi menjaga keamanan', word='polisi', line='Polisi menjaga keamanan dan mengatur lalu lintas.',
      tips='Bahas arti lampu lalu lintas: merah berhenti, kuning hati-hati, hijau jalan. Warnai lampunya sesuai urutan dari atas: merah, kuning, hijau.'),
 dict(code='CC5', obj='pemadam', title='Aku Ingin Menjadi Pemadam Kebakaran', cover='Pemadam memadamkan api', word='pemadam', line='Pemadam kebakaran memadamkan api.',
      tips='Ingatkan anak untuk tidak bermain api dan korek api. Pemadam kebakaran memakai helm dan jaket bergaris supaya aman dan mudah terlihat.'),
 dict(code='CC6', obj='pilot', title='Aku Ingin Menjadi Pilot', cover='Pilot menerbangkan pesawat', word='pilot', line='Pilot menerbangkan pesawat terbang.',
      tips='Tanyakan apakah anak pernah melihat atau naik pesawat. Pilot bisa laki-laki atau perempuan. Ajak anak menghitung jendela pesawat.'),
 dict(code='CC7', obj='koki', title='Aku Ingin Menjadi Koki', cover='Koki memasak makanan', word='koki', line='Koki memasak makanan yang enak.',
      tips='Ajak anak menyebut makanan kesukaannya. Ingatkan bahwa kompor dan panci yang panas hanya dipegang orang dewasa.'),
 dict(code='CC8', obj='nelayan', title='Aku Ingin Menjadi Nelayan', cover='Nelayan menangkap ikan', word='nelayan', line='Nelayan menangkap ikan di laut.',
      tips='Nelayan berangkat dengan perahu untuk menangkap ikan. Tanyakan ikan apa yang pernah anak makan, dan warnai laut dengan biru.'),
 dict(code='CC9', obj='astronot', title='Aku Ingin Menjadi Astronaut', cover='Astronaut terbang ke luar angkasa', word='astronaut', line='Astronaut terbang ke luar angkasa dengan roket.',
      tips='Astronaut memakai helm dan baju khusus karena di luar angkasa tidak ada udara untuk bernapas. Ajak anak menghitung bintang dan menyebut planet bercincin.'),
 dict(code='CC10', obj=None, kind='CITA-CITAKU', title='Cita-citaku Sendiri', cover='Gambar dan tulis cita-citamu',
      instr='Gambar dirimu saat sudah besar. Tulis cita-citamu di garis, lalu ceritakan alasannya.',
      tips='Tuliskan cita-cita anak di kertas lain sebagai contoh, lalu biarkan anak menyalinnya. Bagian "Karena aku ingin" boleh ditulis orang dewasa dari cerita anak. '
           'Semua cita-cita baik dan pantas dihargai.'),
]
for s in SHEETS:
    s.setdefault('kind', 'PEKERJAAN')
    s.setdefault('instr', 'Warnai gambarnya. Baca kalimatnya bersama orang dewasa, lalu tebalkan nama pekerjaannya.')
    s['sub'] = 'Mengenal pekerjaan sambil mewarnai \u00b7 usia 4-6 tahun'

def build_sheet(c, sh):
    (sheet_free if sh['obj'] is None else sheet_job)(c, sh)

def build_cover(c):
    cover(c, 'Cita-citaku', 'Mewarnai berbagai pekerjaan dan menulis cita-citaku',
          '10 lembar  \u00b7  TK/PAUD usia 4-6 tahun  \u00b7  hitam putih, hemat tinta',
          [CITA[k] for k in ('dokter', 'petani', 'pemadam', 'koki', 'astronot')], SHEETS,
          '1. Cetak hitam putih di kertas A4. Satu lembar sekali duduk, sekitar 15 menit.<br/>'
          '2. Warnai gambar, bacakan kalimatnya, lalu anak menebalkan nama pekerjaan dari titik hitam.<br/>'
          '3. CC10 untuk menggambar dan menulis cita-cita anak sendiri. Panduan obrolan ada di halaman terakhir.',
          'Mengenal pekerjaan di sekitar dan menghargai orang lain sejalan dengan Capaian Pembelajaran PAUD Kurikulum Merdeka '
          '(Jati Diri; Dasar-dasar Literasi, Matematika, Sains, Teknologi, Rekayasa, dan Seni). Semua gambar dibuat sendiri untuk deswara.id.')

def build_kunci(c):
    top = kunci_head(c, 'Panduan Obrolan', 'Pertanyaan untuk mengajak anak bercerita tentang setiap pekerjaan.')
    rows = [
        ('Dokter (CC1)', 'Siapa yang menolongmu saat sakit? Alat apa yang dipakai dokter?'),
        ('Guru (CC2)', 'Siapa nama gurumu? Apa yang paling kamu sukai di sekolah?'),
        ('Petani (CC3)', 'Dari mana nasi yang kita makan? Mengapa petani memakai caping?'),
        ('Polisi (CC4)', 'Apa arti lampu merah, kuning, dan hijau? Di mana kamu pernah melihat polisi?'),
        ('Pemadam kebakaran (CC5)', 'Mengapa kita tidak boleh bermain api? Apa nomor telepon darurat di tempat tinggalmu?'),
        ('Pilot (CC6)', 'Ke mana kamu ingin terbang dengan pesawat? Apa yang kamu lihat dari jendela pesawat?'),
        ('Koki (CC7)', 'Apa makanan kesukaanmu? Siapa yang memasak di rumahmu?'),
        ('Nelayan (CC8)', 'Ikan apa yang pernah kamu makan? Apa yang dibawa nelayan ke laut?'),
        ('Astronaut (CC9)', 'Apa saja yang ada di langit malam? Mengapa astronaut memakai helm?'),
        ('Cita-citaku (CC10)', 'Kamu ingin menjadi apa? Mengapa? Apa yang perlu kamu pelajari dari sekarang?'),
    ]
    y = top - 6; st = sty(11, 14.5)
    for t, d in rows:
        y = para(c, '<b>' + t + '.</b> ' + d, M, y, W - 2 * M, st) - 6
    y -= 10
    para(c, '<b>Tanda anak sudah bisa</b><br/>'
            '\u2022 Menyebut nama pekerjaan dan apa yang dikerjakannya.<br/>'
            '\u2022 Mengenali alat atau pakaian khusus setiap pekerjaan (stetoskop, caping, helm).<br/>'
            '\u2022 Menebalkan nama pekerjaan dari titik hitam.<br/>'
            '\u2022 Menceritakan cita-citanya sendiri dengan satu atau dua kalimat.<br/><br/>'
            '<b>Catatan</b><br/>Setiap pekerjaan bisa dilakukan laki-laki maupun perempuan. Hargai semua cita-cita anak, '
            'dan ingatkan bahwa cita-cita boleh berubah seiring waktu.', M, y, W - 2 * M, st)
    footer(c, 'Panduan')

if __name__ == '__main__':
    build_all(sys.argv[1], 'Cita-citaku', 'Cita-citaku', build_cover, build_sheet, SHEETS, build_kunci)
    print('ok')
