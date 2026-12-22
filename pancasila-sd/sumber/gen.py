# -*- coding: utf-8 -*-
# deswara.id/worksheet: Pendidikan Pancasila kelas 1-3 SD (Y1-Y10).
# Bunyi sila memakai rumusan resmi Pancasila (Pembukaan UUD 1945). Lambang sila: bintang, rantai, pohon beringin,
# kepala banteng, padi dan kapas. cek() memeriksa kunci dan teks sila.
# Pakai: python3 gen.py <folder keluaran>   (font Carlito: set FONT_DIR bila tidak di /usr/share/fonts/truetype/crosextra/)
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kerangka import *
from blok import *

K.series = 'PENDIDIKAN PANCASILA SD'
K.themes = {
 'PANCASILA':  dict(main=Color(0.80, 0.16, 0.18), tint=Color(1.0, 0.93, 0.92), mid=Color(0.96, 0.70, 0.68)),
 'SIKAP':      dict(main=Color(0.18, 0.60, 0.40), tint=Color(0.90, 0.97, 0.92), mid=Color(0.62, 0.86, 0.70)),
 'ATURAN':     dict(main=Color(0.20, 0.50, 0.86), tint=Color(0.91, 0.95, 1.0), mid=Color(0.66, 0.80, 0.97)),
 'TANAH AIR':  dict(main=Color(0.93, 0.50, 0.14), tint=Color(1.0, 0.95, 0.88), mid=Color(0.99, 0.80, 0.58)),
}
K.T = K.themes['PANCASILA']

SILA = ['Ketuhanan Yang Maha Esa',
        'Kemanusiaan yang adil dan beradab',
        'Persatuan Indonesia',
        'Kerakyatan yang dipimpin oleh hikmat kebijaksanaan dalam permusyawaratan/perwakilan',
        'Keadilan sosial bagi seluruh rakyat Indonesia']
LAMBANG = ['bintang', 'rantai', 'pohon beringin', 'kepala banteng', 'padi dan kapas']
BLACK = Color(0.12, 0.12, 0.12); GOLD = Color(0.96, 0.75, 0.12); SRED = Color(0.82, 0.14, 0.16)

# ================================================================ lambang sila
def star(c, cx, cy, r, col):
    p = c.beginPath()
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.42
        (p.moveTo if k == 0 else p.lineTo)(cx + rr * math.cos(a), cy + rr * math.sin(a))
    p.close(); c.setFillColor(col); c.drawPath(p, stroke=0, fill=1)

def sym(c, k, cx, cy, s):
    """Lambang sila ke-(k+1) di kotak sisi s."""
    bg = [BLACK, SRED, white, SRED, white][k]
    c.setFillColor(bg); c.setStrokeColor(INK); c.setLineWidth(1.2); c.roundRect(cx - s / 2, cy - s / 2, s, s, s * 0.12, stroke=1, fill=1)
    if k == 0: star(c, cx, cy - s * 0.02, s * 0.36, GOLD)
    elif k == 1:
        n = 12; R = s * 0.32
        c.setStrokeColor(GOLD); c.setLineWidth(s * 0.04)
        for i in range(n):
            a = 2 * math.pi * i / n; x = cx + R * math.cos(a); y = cy + R * math.sin(a); d = s * 0.065
            if i % 2: c.circle(x, y, d, stroke=1, fill=0)
            else: c.rect(x - d, y - d, 2 * d, 2 * d, stroke=1, fill=0)
    elif k == 2:
        c.setFillColor(BROWN); c.rect(cx - s * 0.05, cy - s * 0.38, s * 0.1, s * 0.34, stroke=0, fill=1)
        c.setFillColor(DGREEN)
        for dx, dy, r in ((0, 0.12, 0.24), (-0.18, 0.02, 0.15), (0.18, 0.02, 0.15), (-0.1, 0.24, 0.13), (0.1, 0.24, 0.13)):
            c.circle(cx + dx * s, cy + dy * s, r * s, stroke=0, fill=1)
    elif k == 3:
        c.setFillColor(BLACK)
        p = c.beginPath(); p.moveTo(cx - s * 0.2, cy + s * 0.12); p.lineTo(cx + s * 0.2, cy + s * 0.12); p.lineTo(cx + s * 0.12, cy - s * 0.3)
        p.lineTo(cx - s * 0.12, cy - s * 0.3); p.close(); c.drawPath(p, stroke=0, fill=1)
        c.setStrokeColor(BLACK); c.setLineWidth(s * 0.07); c.setLineCap(1)
        for sg in (-1, 1):
            p = c.beginPath(); p.moveTo(cx + sg * s * 0.16, cy + s * 0.1)
            p.curveTo(cx + sg * s * 0.36, cy + s * 0.14, cx + sg * s * 0.38, cy + s * 0.28, cx + sg * s * 0.3, cy + s * 0.36); c.drawPath(p, stroke=1, fill=0)
            c.setFillColor(BLACK); c.ellipse(cx + sg * s * 0.2 - s * 0.08, cy + s * 0.0, cx + sg * s * 0.2 + s * 0.08, cy + s * 0.12, stroke=0, fill=1)
        c.setFillColor(white); c.circle(cx - s * 0.08, cy - s * 0.02, s * 0.03, stroke=0, fill=1); c.circle(cx + s * 0.08, cy - s * 0.02, s * 0.03, stroke=0, fill=1)
    else:
        c.setStrokeColor(DGREEN); c.setLineWidth(s * 0.025)
        for sg in (-1, 1):
            x0 = cx + sg * s * 0.17
            p = c.beginPath(); p.moveTo(x0, cy - s * 0.38); p.curveTo(x0 - sg * s * 0.04, cy, x0, cy + s * 0.2, x0 - sg * s * 0.06, cy + s * 0.38); c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(GOLD)
        for i in range(7):
            y = cy - s * 0.26 + i * s * 0.09
            for sx in (-1, 1): c.ellipse(cx - s * 0.17 + sx * s * 0.035 - s * 0.03, y - s * 0.018, cx - s * 0.17 + sx * s * 0.035 + s * 0.03, y + s * 0.018, stroke=0, fill=1)
        for i in range(4):
            y = cy - s * 0.22 + i * s * 0.17
            c.setFillColor(DGREEN); c.circle(cx + s * 0.17, y - s * 0.03, s * 0.035, stroke=0, fill=1)
            c.setFillColor(Color(0.97, 0.97, 0.97)); c.setStrokeColor(MUTED); c.setLineWidth(0.6); c.circle(cx + s * 0.17, y + s * 0.025, s * 0.055, stroke=1, fill=1)

def flag(c, x, y, w, h, colored=False):
    c.setStrokeColor(INK); c.setLineWidth(1.3)
    if colored:
        c.setFillColor(SRED); c.rect(x, y + h / 2, w, h / 2, stroke=0, fill=1)
    c.setFillColor(white) if not colored else None
    c.rect(x, y, w, h, stroke=1, fill=0); c.line(x, y + h / 2, x + w, y + h / 2)
    c.setLineWidth(3); c.setStrokeColor(BROWN); c.line(x, y - 30, x, y + h + 6)

# ================================================================ blok khusus
def blk_jodoh(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    items = b['kiri']; order = b['kanan']
    rh = b.get('rh', 64); s = rh - 12; n = len(items)
    for i in range(n):
        yy = y - (i + 0.5) * rh
        number_bubble(c, M + 12, yy, str(i + 1), r=11, size=12)
        para(c, items[i], M + 30, yy + 8, 90, sty(13, 15, 'CB'))
        c.setFillColor(K.T['main']); c.circle(M + 120, yy, 5, stroke=0, fill=1)
        k = order[i]
        c.circle(W - M - 220, yy, 5, stroke=0, fill=1)
        sym(c, k, W - M - 170, yy, s) if b.get('sym', True) else None
        text(c, W - M - 130, yy - 4, b['label'][k], 12, 'C')
    return y - n * rh - 8

def blk_kalimat(c, y, b):
    """Teks dengan titik-titik untuk diisi; teks memakai ___ sebagai tempat isian."""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    for i, (t, _) in enumerate(b['rows']):
        number_bubble(c, M + 12, y - 9, str(i + 1), r=10, size=11)
        y = para(c, t.replace('___', '. . . . . . . . . . . . . .'), M + 30, y + 1, W - 2 * M - 34, sty(13.5, 19)) - 8
    return y - 2

def blk_bank(c, y, b):
    h = 28
    c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(1); c.roundRect(M, y - h, W - 2 * M, h, 7, stroke=1, fill=1)
    text(c, M + 12, y - h + 10, b.get('label', 'Pilihan kata:'), 11, 'CB', K.T['main'])
    text(c, M + 100, y - h + 10, '   \u00b7   '.join(b['kata']), 12.5, 'CB', INK)
    return y - h - 10

def sheet_fn(c, sh, y, ybot):
    y = instr(c, y, sh['ayo'])
    for b in sh['blok']:
        t = b['t']
        if t == 'kotak': y = blk_kotak(c, y, b, ybot)
        elif t == 'jodoh': y = blk_jodoh(c, y, b)
        elif t == 'kalimat': y = blk_kalimat(c, y, b)
        elif t == 'bank': y = blk_bank(c, y, b)
        else: y = RENDER[t](c, y, b)
    if y < ybot - 2: print('OVERFLOW', sh['code'], round(y - ybot), file=sys.stderr)
    else: print('sisa', sh['code'], round(y - ybot), file=sys.stderr)

def sila_card(c, x, y, w, h):
    rh = h / 5
    for k in range(5):
        yy = y + h - (k + 0.5) * rh
        sym(c, k, x + 30, yy, rh - 10)
        para(c, f'<b>{k + 1}.</b> {SILA[k]}', x + 58, yy + 8, w - 70, sty(12, 14.5))

def gambar_kotak(prompt):
    def fn(c, x, y, w, h):
        text(c, x + 12, y + h - 18, prompt, 11, 'C', MUTED)
    return fn

def flag_fn(c, x, y, w, h):
    flag(c, x + 40, y + 40, 150, 100)
    para(c, 'Warnai bendera Merah Putih. Bagian atas merah, bagian bawah putih.', x + 230, y + h - 22, w - 250, sty(12, 15))
    para(c, 'Merah berarti <b>berani</b>. Putih berarti <b>suci</b>.', x + 230, y + h - 70, w - 250, sty(12, 15))

# ================================================================ data
Y1_ORDER = [2, 0, 4, 1, 3]
SHEETS = [
 dict(code='Y1', kind='PANCASILA', level='Kelas 1', title='Lambang Pancasila', sub='Garuda Pancasila dan lambang setiap sila',
      ayo='Lambang negara kita adalah Garuda Pancasila. Di dada Garuda ada perisai dengan lima lambang. Setiap lambang adalah lambang satu sila.',
      blok=[dict(t='jodoh', judul='Ayo jodohkan', sub='tarik garis dari nomor sila ke lambangnya', kiri=[f'Sila ke-{k + 1}' for k in range(5)], kanan=Y1_ORDER, label=LAMBANG, rh=62),
            dict(t='pg', judul='Pilih jawaban', tanya='Burung pada lambang negara kita adalah burung ...', opsi=['merpati', 'garuda', 'elang'], ans=1),
            dict(t='isian', judul='Semboyan', rows=[('Semboyan di pita yang dicengkeram Garuda:', '', 'Bhinneka Tunggal Ika')], panjang=160),
            dict(t='pg', judul='Arti semboyan', tanya='Bhinneka Tunggal Ika artinya ...', opsi=['berbeda-beda tetapi tetap satu', 'bersatu kita teguh', 'rajin pangkal pandai'], ans=0)],
      tips='Lambang sila: 1 bintang, 2 rantai, 3 pohon beringin, 4 kepala banteng, 5 padi dan kapas. Bhinneka Tunggal Ika berasal dari bahasa Jawa Kuno dan artinya berbeda-beda tetapi tetap satu. Tunjukkan gambar Garuda Pancasila di kelas atau di buku agar anak melihat lambang aslinya.',
      amati='Anak bisa memasangkan setiap sila dengan lambangnya dan menyebut semboyan Bhinneka Tunggal Ika beserta artinya.'),
 dict(code='Y2', kind='PANCASILA', level='Kelas 1-2', title='Bunyi Pancasila', sub='Lima sila Pancasila',
      ayo='Pancasila adalah dasar negara Indonesia. Panca artinya lima, sila artinya dasar. Bacalah bunyi Pancasila bersama orang tuamu.',
      blok=[dict(t='kotak', judul='Bunyi Pancasila', tinggi=220, fn=sila_card),
            dict(t='bank', kata=['Esa', 'beradab', 'Persatuan', 'hikmat', 'sosial']),
            dict(t='kalimat', judul='Lengkapi bunyi sila', sub='tanpa melihat kotak di atas', rows=[
                ('Ketuhanan Yang Maha ___', 'Esa'), ('Kemanusiaan yang adil dan ___', 'beradab'), ('___ Indonesia', 'Persatuan'),
                ('Kerakyatan yang dipimpin oleh ___ kebijaksanaan dalam permusyawaratan/perwakilan', 'hikmat'), ('Keadilan ___ bagi seluruh rakyat Indonesia', 'sosial')]),
            dict(t='pg', judul='Hari Lahir Pancasila', tanya='Hari Lahir Pancasila diperingati setiap tanggal ...', opsi=['1 Juni', '17 Agustus', '1 Oktober'], ans=0)],
      tips='Bunyi sila di lembar ini sama dengan rumusan resmi di Pembukaan UUD 1945, termasuk huruf kapitalnya. Hari Lahir Pancasila diperingati setiap 1 Juni. Tanggal 1 Oktober adalah Hari Kesaktian Pancasila, jadi anak tidak perlu bingung bila mendengar keduanya.',
      amati='Anak bisa melengkapi bunyi kelima sila dengan kata yang tepat.'),
 dict(code='Y3', kind='SIKAP', level='Kelas 1-2', title='Sila Pertama dan Kedua', sub='Taat beribadah dan saling menyayangi',
      ayo='Sila pertama mengajak kita percaya kepada Tuhan dan menghormati agama orang lain. Sila kedua mengajak kita menyayangi dan menghargai sesama manusia.',
      blok=[dict(t='pilih', judul='Baik atau tidak baik?', sub='lingkari jawabanmu', pilihan=('baik', 'tidak baik'), rows=[
                ('Berdoa sebelum dan sesudah belajar.', 'baik'), ('Menghormati teman yang sedang beribadah.', 'baik'),
                ('Mengejek teman yang agamanya berbeda.', 'tidak baik'), ('Menolong teman yang jatuh.', 'baik'),
                ('Menertawakan teman yang salah menjawab.', 'tidak baik'), ('Meminta maaf ketika berbuat salah.', 'baik'),
                ('Berbicara kasar kepada orang tua.', 'tidak baik')]),
            dict(t='pilih', judul='Sila ke berapa?', pilihan=('1', '2'), rows=[('Rajin beribadah sesuai agama.', '1'), ('Menjenguk teman yang sakit.', '2'), ('Berbagi makanan dengan teman yang tidak membawa bekal.', '2')]),
            dict(t='kotak', judul='Gambarlah', fn=gambar_kotak('Gambar dirimu sedang menolong orang lain.'))],
      tips='Sila pertama tidak meminta anak memilih agama tertentu, tetapi mengajak taat beribadah sesuai agama masing-masing dan menghormati pemeluk agama lain. Bicarakan pengalaman nyata anak, misalnya teman di kelas yang berbeda agama.',
      amati='Anak bisa membedakan sikap baik dan tidak baik dan menghubungkannya dengan sila pertama dan kedua.'),
 dict(code='Y4', kind='SIKAP', level='Kelas 1-2', title='Sila Ketiga', sub='Persatuan dan bermain bersama',
      ayo='Sila ketiga mengajak kita bersatu dan rukun walaupun berbeda suku, bahasa, agama, atau warna kulit.',
      blok=[dict(t='pilih', judul='Rukun atau tidak rukun?', pilihan=('rukun', 'tidak rukun'), rows=[
                ('Bermain bersama semua teman tanpa memilih-milih.', 'rukun'), ('Tidak mau berteman dengan anak dari suku lain.', 'tidak rukun'),
                ('Mengikuti upacara bendera dengan tertib.', 'rukun'), ('Bertengkar karena berebut mainan.', 'tidak rukun'),
                ('Bekerja sama membersihkan kelas.', 'rukun'), ('Memakai produk buatan Indonesia.', 'rukun')]),
            dict(t='bs', judul='Benar atau salah', rows=[('Indonesia memiliki banyak suku bangsa dan bahasa daerah.', True), ('Teman yang berbeda bahasa daerah tidak boleh diajak bermain.', False),
                                                      ('Lambang sila ketiga adalah pohon beringin.', True)]),
            dict(t='kotak', judul='Tulislah', garis=True, fn=gambar_kotak('Tulis nama tiga temanmu dan satu hal yang kamu sukai dari mereka.'))],
      tips='Pohon beringin melambangkan tempat berteduh bagi seluruh rakyat, dengan akar yang menjalar ke mana-mana seperti keberagaman Indonesia yang tetap bersatu. Memakai produk dalam negeri juga termasuk cinta tanah air dan persatuan.',
      amati='Anak bisa menyebut contoh sikap rukun dan menghargai teman yang berbeda.'),
 dict(code='Y5', kind='SIKAP', level='Kelas 2-3', title='Sila Keempat dan Kelima', sub='Musyawarah dan bersikap adil',
      ayo='Sila keempat mengajak kita bermusyawarah, yaitu berunding bersama untuk mengambil keputusan. Sila kelima mengajak kita bersikap adil kepada semua orang.',
      blok=[dict(t='pg', judul='Cerita', tanya='Kelas 2 akan memilih ketua kelas. Ada dua calon. Cara yang sesuai dengan sila keempat adalah ...',
                 opsi=['ketua dipilih oleh anak yang paling besar', 'semua anak bermusyawarah atau memilih bersama', 'ketua dipilih dengan bertengkar'], ans=1),
            dict(t='pilih', judul='Sudah adil atau belum?', pilihan=('adil', 'tidak adil'), rows=[
                ('Kue dibagi sama besar untuk setiap anak.', 'adil'), ('Menerima hasil musyawarah walaupun usulanku tidak dipilih.', 'adil'),
                ('Hanya sahabatku yang boleh meminjam pensilku, teman lain tidak.', 'tidak adil'), ('Piket kelas dibagi bergiliran untuk semua anak.', 'adil'),
                ('Memaksa teman mengikuti kemauanku.', 'tidak adil')]),
            dict(t='pilih', judul='Sila ke berapa?', pilihan=('4', '5'), rows=[('Berunding untuk menentukan tempat wisata kelas.', '4'), ('Menggunakan barang milik bersama dengan hati-hati dan bergantian.', '5')]),
            dict(t='kotak', judul='Ceritakan', garis=True, fn=gambar_kotak('Pernahkah kamu bermusyawarah di rumah atau di kelas? Tentang apa?'))],
      tips='Musyawarah berarti mendengarkan pendapat semua anggota, lalu mengambil keputusan bersama. Bila musyawarah tidak menemukan kesepakatan, keputusan bisa diambil dengan pemungutan suara (voting). Hasilnya diterima dengan lapang dada.',
      amati='Anak bisa menjelaskan arti musyawarah dan memberi contoh sikap adil sehari-hari.'),
 dict(code='Y6', kind='SIKAP', level='Kelas 2-3', title='Sikap Sesuai Pancasila', sub='Menghubungkan sikap dengan sila',
      ayo='Setiap sila punya contoh sikap dalam kehidupan sehari-hari. Bacalah setiap perbuatan, lalu lingkari nomor silanya.',
      blok=[dict(t='kotak', judul='Ingat lagi', tinggi=200, fn=sila_card),
            dict(t='pilih', judul='Lingkari nomor sila', pilihan=('1', '2', '3', '4', '5'), rows=[
                ('Dina berdoa sebelum makan.', '1'), ('Rudi membantu nenek menyeberang jalan.', '2'), ('Kami bangga memakai batik dan menyanyikan lagu daerah.', '3'),
                ('Keluarga Sari berunding untuk memilih tempat liburan.', '4'), ('Ibu guru memberi kesempatan bertanya kepada semua murid.', '5'),
                ('Andi menghormati teman yang sedang berpuasa.', '1'), ('Siti menyumbangkan bajunya untuk korban banjir.', '2'),
                ('Hasil rapat kelas diterima oleh semua anggota.', '4')])],
      tips='Beberapa perbuatan bisa berkaitan dengan lebih dari satu sila. Misalnya menyumbang untuk korban banjir juga menunjukkan persatuan. Kunci memberi jawaban yang paling dekat. Bila anak memilih sila lain dan bisa menjelaskan alasannya, hargai jawabannya.',
      amati='Anak bisa mengaitkan perbuatan sehari-hari dengan sila yang sesuai.'),
 dict(code='Y7', kind='ATURAN', level='Kelas 1-2', title='Aturan di Rumah dan Sekolah', sub='Mematuhi aturan bersama',
      ayo='Aturan dibuat agar kita aman, tertib, dan nyaman. Ada aturan di rumah, di sekolah, dan di jalan.',
      blok=[dict(t='pilih', judul='Patuh atau melanggar?', pilihan=('patuh', 'melanggar'), rows=[
                ('Membuang sampah di tempat sampah.', 'patuh'), ('Datang ke sekolah terlambat setiap hari.', 'melanggar'), ('Menyeberang jalan di zebra cross.', 'patuh'),
                ('Mencoret-coret dinding kelas.', 'melanggar'), ('Merapikan mainan setelah bermain.', 'patuh'), ('Bermain gawai sampai larut malam padahal sudah waktunya tidur.', 'melanggar')]),
            dict(t='pg', judul='Pilih jawaban', tanya='Apa akibatnya kalau semua orang membuang sampah sembarangan?', opsi=['lingkungan menjadi bersih', 'lingkungan kotor dan bisa banjir', 'tidak terjadi apa-apa'], ans=1),
            dict(t='pg', judul='Rambu lalu lintas', tanya='Saat lampu lalu lintas berwarna merah, kendaraan harus ...', opsi=['berhenti', 'berjalan cepat', 'membunyikan klakson'], ans=0),
            dict(t='kotak', judul='Aturan di rumahku', garis=True, fn=gambar_kotak('Tulis tiga aturan di rumahmu.'))],
      tips='Ajak anak membuat aturan rumah bersama, misalnya jam belajar dan jam bermain gawai. Aturan yang dibuat bersama biasanya lebih mudah dipatuhi. Mematuhi aturan juga bagian dari mengamalkan Pancasila.',
      amati='Anak bisa membedakan sikap patuh dan melanggar aturan dan menyebutkan aturan di rumahnya.'),
 dict(code='Y8', kind='ATURAN', level='Kelas 2-3', title='Hak dan Kewajiban', sub='Yang boleh kita dapat dan yang harus kita lakukan',
      ayo='Hak adalah sesuatu yang boleh kita dapatkan. Kewajiban adalah sesuatu yang harus kita lakukan. Hak dan kewajiban harus seimbang.',
      blok=[dict(t='pilih', judul='Hak atau kewajiban?', pilihan=('hak', 'kewajiban'), rows=[
                ('Mendapat pendidikan di sekolah.', 'hak'), ('Mengerjakan tugas dari guru.', 'kewajiban'), ('Mendapat kasih sayang dari orang tua.', 'hak'),
                ('Menjaga kebersihan kelas.', 'kewajiban'), ('Bermain dan beristirahat.', 'hak'), ('Menghormati orang tua dan guru.', 'kewajiban'),
                ('Mendapat makanan yang sehat.', 'hak'), ('Melaksanakan piket kelas.', 'kewajiban')]),
            dict(t='pg', judul='Cerita', tanya='Beni ingin bermain bola (hak), tetapi PR-nya belum selesai (kewajiban). Sebaiknya Beni ...',
                 opsi=['bermain dulu sampai sore', 'menyelesaikan PR dulu, lalu bermain', 'tidak mengerjakan PR'], ans=1),
            dict(t='kotak', judul='Di rumahku', garis=True, fn=gambar_kotak('Tulis satu hakmu dan satu kewajibanmu di rumah.'))],
      tips='Hak anak antara lain mendapat pendidikan, kasih sayang, kesehatan, dan waktu bermain. Kewajibannya antara lain belajar, menghormati orang tua dan guru, serta menjaga kebersihan. Tekankan bahwa kewajiban sebaiknya dikerjakan lebih dulu sebelum menuntut hak.',
      amati='Anak bisa membedakan hak dan kewajiban dan memberi contoh di rumah dan di sekolah.'),
 dict(code='Y9', kind='SIKAP', level='Kelas 2-3', title='Gotong Royong dan Keberagaman', sub='Bekerja sama dan menghargai perbedaan',
      ayo='Gotong royong artinya bekerja sama untuk kepentingan bersama. Indonesia memiliki banyak suku, bahasa, agama, dan budaya. Perbedaan itu membuat Indonesia kaya.',
      blok=[dict(t='pilih', judul='Gotong royong atau bukan?', pilihan=('ya', 'bukan'), rows=[
                ('Warga membersihkan selokan bersama-sama.', 'ya'), ('Membantu tetangga yang sedang pindah rumah.', 'ya'),
                ('Hanya menonton saat teman-teman membersihkan kelas.', 'bukan'), ('Bersama-sama menghias kelas untuk lomba 17 Agustus.', 'ya')]),
            dict(t='pg', judul='Pilih jawaban', tanya='Manfaat gotong royong adalah ...', opsi=['pekerjaan cepat selesai dan terasa ringan', 'pekerjaan menjadi lama', 'membuat bertengkar'], ans=0),
            dict(t='bs', judul='Benar atau salah', rows=[('Batik, angklung, dan wayang adalah budaya Indonesia.', True), ('Kita hanya boleh berteman dengan anak yang sama sukunya.', False),
                                                      ('Setiap daerah di Indonesia memiliki lagu daerah dan pakaian adat.', True)]),
            dict(t='kotak', judul='Kenali budaya daerahmu', garis=True, fn=gambar_kotak('Tulis nama daerahmu, satu lagu daerah, dan satu makanan khasnya.'))],
      tips='Pakaian adat, lagu daerah, tarian, dan makanan khas adalah contoh keberagaman budaya. Ajak anak bercerita tentang budaya daerah asal keluarganya atau daerah tempat tinggalnya.',
      amati='Anak bisa memberi contoh gotong royong dan menghargai keberagaman budaya Indonesia.'),
 dict(code='Y10', kind='TANAH AIR', level='Kelas 1-3', title='Cinta Tanah Air', sub='Bendera, lagu kebangsaan, dan hari kemerdekaan',
      ayo='Indonesia adalah tanah air kita. Kita menunjukkan cinta tanah air dengan menghormati bendera, menyanyikan lagu kebangsaan, dan belajar dengan rajin.',
      blok=[dict(t='kotak', judul='Bendera Merah Putih', tinggi=150, fn=flag_fn),
            dict(t='pg', judul='Pilih jawaban', tanya='Lagu kebangsaan Indonesia adalah ...', opsi=['Indonesia Raya', 'Hari Merdeka', 'Garuda Pancasila'], ans=0),
            dict(t='pg', judul='Pilih jawaban', tanya='Pencipta lagu Indonesia Raya adalah ...', opsi=['W.R. Supratman', 'Ibu Kasur', 'C. Simanjuntak'], ans=0),
            dict(t='isian', judul='Hari kemerdekaan', rows=[('Indonesia merdeka pada tanggal', '.', '17 Agustus 1945')], panjang=140),
            dict(t='pilih', judul='Sikap saat upacara', pilihan=('tepat', 'tidak tepat'), rows=[
                ('Berdiri tegak dan memberi hormat saat bendera dikibarkan.', 'tepat'), ('Bercanda dan mengobrol saat lagu Indonesia Raya dinyanyikan.', 'tidak tepat'),
                ('Menyanyikan lagu Indonesia Raya dengan sungguh-sungguh.', 'tepat')])],
      tips='Bendera Merah Putih juga disebut Sang Saka Merah Putih. Lagu Indonesia Raya diciptakan oleh Wage Rudolf Supratman dan pertama kali diperdengarkan pada Kongres Pemuda II, 28 Oktober 1928. Lagu "Hari Merdeka" diciptakan oleh H. Mutahar dan "Garuda Pancasila" oleh Sudharnoto, keduanya lagu nasional, bukan lagu kebangsaan.',
      amati='Anak tahu warna dan arti bendera, lagu kebangsaan dan penciptanya, serta tanggal kemerdekaan Indonesia.'),
]
for s in SHEETS: s['fn'] = sheet_fn

def cek():
    assert len(SILA) == 5 and SILA[3].endswith('permusyawaratan/perwakilan')
    assert sorted(SHEETS[0]['blok'][0]['kanan']) == [0, 1, 2, 3, 4]
    for s in SHEETS:
        for b in s['blok']:
            if b['t'] == 'pilih':
                for _, a in b['rows']: assert a in b['pilihan'], (s['code'], a)
            if b['t'] == 'pg': assert 0 <= b['ans'] < len(b['opsi'])
            if b['t'] == 'kalimat':
                for (t, a), full in zip(b['rows'], SILA): assert t.replace('___', a) == full, (t, full)
            if b['t'] == 'bank': assert True
    return True

def key_text(code):
    s = next(x for x in SHEETS if x['code'] == code)
    out = []
    for b in s['blok']:
        t = b['t']
        if t == 'jodoh': out.append('Jodohkan: ' + ', '.join(f'sila {k + 1} {LAMBANG[k]}' for k in range(5)))
        elif t == 'pilih': out.append(b['judul'] + ': ' + ', '.join(a for _, a in b['rows']))
        elif t == 'pg': out.append(f"{b['judul']}: {LETTERS[b['ans']]}. {b['opsi'][b['ans']]}")
        elif t == 'bs': out.append(b['judul'] + ': ' + ', '.join('B' if v else 'S' for _, v in b['rows']))
        elif t == 'kalimat': out.append(b['judul'] + ': ' + ', '.join(a for _, a in b['rows']))
        elif t == 'isian': out.append(b['judul'] + ': ' + '; '.join(a for _, _, a in b['rows'] if a))
        elif t == 'kotak' and b.get('fn') not in (sila_card, flag_fn): out.append(b['judul'] + ': jawaban bebas')
    if code == 'Y10': out.insert(0, 'Bendera: atas merah, bawah putih')
    return '. '.join(out) + '.'

def build_cover(c):
    K.T = K.themes['PANCASILA']
    band = 320
    c.setFillColor(Color(0.62, 0.10, 0.13)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(K.themes)
    for k, key in enumerate(keys):
        c.setFillColor(K.themes[key]['main']); c.rect(k * W / len(keys), H - band - 9, W / len(keys), 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', Color(0.98, 0.82, 0.30))
    text(c, M + 4, H - 116, 'Pendidikan', 48, 'CB', white)
    text(c, M + 4, H - 160, 'Pancasila', 48, 'CB', white)
    text(c, M + 4, H - 192, 'Lambang, sila, sikap, aturan, dan cinta tanah air', 16, 'C', white)
    text(c, M + 4, H - 218, '10 lembar  \u00b7  kelas 1-3  \u00b7  kunci dan panduan', 14, 'CB', Color(1.0, 0.85, 0.80))
    for k in range(5): sym(c, k, M + 34 + k * 68, H - band + 64, 54)
    flag(c, W - M - 120, H - band + 40, 96, 64, colored=True)
    y = cover_list(c, SHEETS, H - band - 38)
    st = sty(11, 14.5)
    bh = 104
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, W - 2 * M, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, W - 2 * M - 28, sty(13))
    para(c, '1. Y1-Y2 mengenalkan lambang dan bunyi Pancasila. Bacakan untuk anak yang belum lancar membaca.<br/>'
            '2. Y3-Y6 contoh sikap sesuai setiap sila. Kaitkan dengan kejadian nyata di rumah dan di sekolah.<br/>'
            '3. Y7-Y10 aturan, hak dan kewajiban, gotong royong, keberagaman, dan cinta tanah air.<br/>'
            '4. Soal menggambar dan menulis bebas tidak punya satu jawaban benar. Kunci dan panduan ada di halaman akhir.',
         M + 14, y - 32, W - 2 * M - 28, st)
    y -= bh + 12
    para(c, '<i>Bunyi sila sesuai rumusan Pancasila dalam Pembukaan UUD 1945. Materi mengikuti Pendidikan Pancasila fase A dan B (kelas 1-4). '
            'Gambar lambang di lembar ini disederhanakan untuk anak. Tunjukkan juga gambar Garuda Pancasila yang resmi.</i>', M, y, W - 2 * M, sty(10, 13, color=MUTED))
    footer(c, 'Sampul')

if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    name = 'Pendidikan Pancasila SD'
    pages = [build_cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, 'Pendidikan-Pancasila-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
