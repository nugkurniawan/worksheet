# -*- coding: utf-8 -*-
# deswara.id/worksheet: Unggah-ungguh Basa Jawa kelas 4-6 SD (U1-U10).
# Ragam basa Jawa baku (Surakarta/Yogyakarta). Pasangan tembung dicek ke:
#   Horne, Javanese-English Dictionary (Yale, 1974) dan Sugahara & Rahayu, An Introduction to Javanese 1 (TUFS, 2017).
# Semua gambar dibuat sendiri dengan bentuk dasar reportlab (dasar.py + gambar.py dari seri lain deswara.id/worksheet).
# Pakai: python3 gen.py <folder keluaran>
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import Color, white
from reportlab.pdfbase import pdfmetrics
import dasar as D
from dasar import (W, H, M, INK, MUTED, LINE, GREEN, RED, sty, para, para_h, text, star_pts, header, footer)
import gambar as G
from gambar import person, body_child

D.SERIES = 'UNGGAH-UNGGUH BASA JAWA KELAS 4-6'
D.URL = URL = 'deswara.id/worksheet'
D.THEMES = THEMES = {
    'UNGGAH-UNGGUH': dict(main=Color(0.66, 0.29, 0.20), tint=Color(1.0, 0.94, 0.91), mid=Color(0.94, 0.77, 0.70)),
    'TEMBUNG':       dict(main=Color(0.10, 0.50, 0.48), tint=Color(0.90, 0.97, 0.96), mid=Color(0.62, 0.85, 0.82)),
    'PACELATHON':    dict(main=Color(0.42, 0.35, 0.78), tint=Color(0.94, 0.92, 1.0), mid=Color(0.78, 0.73, 0.96)),
}
NAME = 'Unggah-ungguh Basa Jawa Kelas 4-6 SD'
CW = W - 2 * M
GLOSS = '#6a6e76'
LEVELS = ['Ngoko lugu', 'Ngoko alus', 'Krama lugu', 'Krama alus']
LV_COL = [Color(0.40, 0.68, 0.32), Color(0.20, 0.58, 0.70), Color(0.93, 0.58, 0.18), Color(0.70, 0.28, 0.22)]


def T(): return D.T
def sw(s, size, font='CB'): return pdfmetrics.stringWidth(s, font, size)


# ================================================================ kosakata (sumber: lihat kepala berkas)
BADAN = [  # ngoko, krama, krama inggil, Indonesia
    ('sirah', 'sirah', 'mustaka', 'kepala'),
    ('rambut', 'rambut', 'rikma', 'rambut'),
    ('kuping', 'kuping', 'talingan', 'telinga'),
    ('irung', 'irung', 'grana', 'hidung'),
    ('lambe', 'lambe', 'lathi', 'bibir'),
    ('untu', 'untu', 'waja', 'gigi'),
    ('gulu', 'gulu', 'jangga', 'leher'),
    ('tangan', 'tangan', 'asta', 'tangan'),
    ('weteng', 'weteng', 'padharan', 'perut'),
    ('sikil', 'suku', 'sampeyan', 'kaki'),
]
KRIYA = [
    ('mangan', 'nedha', 'dhahar', 'makan'),
    ('ngombe', 'ngombe', 'ngunjuk', 'minum'),
    ('turu', 'tilem', 'sare', 'tidur'),
    ('tangi', 'tangi', 'wungu', 'bangun'),
    ('lunga', 'kesah', 'tindak', 'pergi'),
    ('teka', 'dhateng', 'rawuh', 'datang'),
    ('mulih', 'mantuk', 'kondur', 'pulang'),
    ('adus', 'adus', 'siram', 'mandi'),
    ('tuku', 'tumbas', 'mundhut', 'membeli'),
    ('weruh', 'sumerep', 'priksa', 'melihat, tahu'),
    ('kandha', 'sanjang', 'ngendika', 'berkata'),
    ('nggawa', 'mbekta', 'ngasta', 'membawa'),
    ('duwe', 'gadhah', 'kagungan', 'punya'),
    ('lara', 'sakit', 'gerah', 'sakit'),
]
ARAN = [
    ('omah', 'griya', 'dalem', 'rumah'),
    ('klambi', 'rasukan', 'ageman', 'baju'),
    ('jeneng', 'nami', 'asma', 'nama'),
    ('umur', 'umur', 'yuswa', 'umur'),
    ('anak', 'anak', 'putra', 'anak'),
    ('adhi', 'adhi', 'rayi', 'adik'),
    ('aku', 'kula', '\u2013', 'saya'),
    ('kowe', 'sampeyan', 'panjenengan', 'kamu, Anda'),
    ('dheweke', 'piyambakipun', 'panjenenganipun', 'dia'),
]
ARAN2 = [('sega', 'sekul', 'nasi'), ('banyu', 'toya', 'air'), ('dhuwit', 'arta', 'uang'), ('dina', 'dinten', 'hari'),
         ('esuk', 'enjing', 'pagi'), ('pasar', 'peken', 'pasar')]
TUGAS = [  # ngoko, krama, Indonesia
    ('ora', 'boten', 'tidak'), ('iya', 'inggih', 'ya'), ('arep', 'badhe', 'akan'), ('wis', 'sampun', 'sudah'),
    ('durung', 'dereng', 'belum'), ('ana', 'wonten', 'ada'), ('ngendi', 'pundi', 'mana'), ('saka', 'saking', 'dari'),
    ('menyang', 'dhateng', 'ke'), ('iki', 'punika / menika', 'ini'), ('apa', 'punapa / menapa', 'apa'),
    ('karo', 'kaliyan', 'dengan'), ('saiki', 'sapunika / samenika', 'sekarang'), ('isih', 'taksih', 'masih'),
    ('mengko', 'mangke', 'nanti'), ('banget', 'sanget', 'sangat'), ('lagi', 'nembe', 'sedang'), ('mau', 'wau', 'tadi'),
    ('sapa', 'sinten', 'siapa'), ('dhisik', 'rumiyin', 'dulu'), ('uga', 'ugi', 'juga'), ('anyar', 'enggal', 'baru'),
]
ANDHAP = [  # ngoko, krama andhap, katrangan
    ('kandha', 'matur', 'berkata kepada orang yang dihormati'),
    ('njaluk', 'nyuwun', 'meminta kepada orang yang dihormati'),
    ('menehi', 'caos / nyaosi', 'memberi kepada orang yang dihormati'),
    ('marani', 'sowan', 'berkunjung kepada orang yang dihormati'),
    ('melu', 'ndherek', 'ikut orang yang dihormati'),
    ('aku (wangsulan)', 'dalem', 'jawaban saat dipanggil: \u201cDalem, Bu.\u201d'),
]

# ================================================================ isi lembar
SHEETS = [
 dict(code='U1', kind='UNGGAH-UNGGUH', title='Undha-usuk Basa',
      sub='Patang tingkatan basa Jawa  (empat tingkatan bahasa Jawa)',
      blocks=[
        ('instr', 'A', 'Wacanen andharan ing ngisor iki.', 'Bacalah penjelasan berikut.'),
        ('ladder', [
            ('Kabeh tembunge ngoko.', 'kanca raket; wong tuwa utawa guru marang bocah', 'Aku wis mangan.'),
            ('Ngoko + krama inggil kanggo wong sing diajeni.', 'crita bab guru utawa wong tuwa marang kanca', 'Pak Guru wis dhahar.'),
            ('Kabeh tembunge krama, tanpa krama inggil.', 'wong sing durung akrab; wong tuwa marang wong enom sing drajate luwih dhuwur', 'Kula sampun nedha.'),
            ('Krama kacampuran krama inggil.', 'bocah marang wong tuwa, murid marang guru', 'Bapak sampun dhahar.'),
        ]),
        ('rule', 'Kula sampun dhahar.', 'Kula sampun nedha.',
         '<b>Elinga!</b> Krama inggil kanggo ngajeni wong liya, <b>ora kena</b> kanggo awake dhewe. '
         '<font name="CI" size="10.5" color="%s">(Krama inggil untuk menghormati orang lain, tidak boleh untuk diri sendiri.)</font>' % GLOSS),
        ('instr', 'B', 'Ukara iki kalebu basa apa? Bunderana.',
         'Kalimat ini termasuk tingkatan apa? Lingkari.'),
        ('pick_level', [
            ('Aku arep lunga menyang sekolah.', 0),
            ('Kula badhe kesah dhateng sekolahan.', 2),
            ('Simbah lagi sare.', 1),
            ('Bapak sampun kondur saking kantor.', 3),
            ('Adhiku wis turu.', 0),
            ('Ibu badhe tindak dhateng dalemipun Bu Lurah.', 3),
            ('Pak Guru wis rawuh.', 1),
            ('Sampeyan sampun nedha?', 2),
        ]),
      ],
      tips='Ajak anak membaca tangga di atas dari bawah ke atas: makin ke atas makin halus. Tunjukkan bahwa ngoko alus tetap berbahasa ngoko, '
           'hanya kata untuk orang yang dihormati yang diganti krama inggil.',
      amati='bisa menyebut empat tingkatan dan memberi satu contoh kapan masing-masing dipakai.'),

 dict(code='U2', kind='TEMBUNG', title='Peranganing Awak',
      sub='Tembung kanggo anggota awak  (kata untuk anggota tubuh)',
      blocks=[('u2', None)],
      choose=[
        ('Pak Guru ngangkat', 'tangane', 'astane', '.', 1),
        ('Saben esuk aku sikat', 'untu', 'waja', '.', 0),
        ('', 'Rambute', 'Rikmane', ' Simbah wis putih kabeh.', 1),
        ('', 'Kupingku', 'Talinganku', ' krungu swarane pitik.', 0),
      ],
      tips='Krama inggil anggota tubuh hanya untuk orang yang dihormati. Untuk tubuh sendiri: "untu kula", bukan "waja kula".',
      amati='bisa menyebut krama inggil minimal tujuh anggota tubuh tanpa melihat tabel.'),

 dict(code='U3', kind='TEMBUNG', title='Tembung Kriya Saben Dina',
      sub='Tembung kanggo pakaryan saben dina  (kata kerja sehari-hari)',
      blocks=[
        ('instr', 'A', 'Lengkapana tabel nganggo tembung ing kothak.', 'Lengkapi tabel dengan kata di kotak.'),
        ('table', KRIYA, {(1, 2), (2, 1), (4, 2), (6, 1), (8, 2), (9, 1), (11, 2), (12, 2)}),
        ('instr', 'B', 'Isenana. Wong sing diajeni: krama inggil. Awake dhewe: krama.',
         'Isi. Orang yang dihormati: krama inggil. Diri sendiri: krama.'),
        ('fill', [
            ('Simbah nembe', 'turu', '.', 'sare'),
            ('Bapak sampun', 'mulih', 'saking kantor.', 'kondur'),
            ('Ibu badhe', 'tuku', 'sayuran wonten peken.', 'mundhut'),
            ('Pak Guru sampun', 'teka', '.', 'rawuh'),
            ('Bu Guru nembe', 'lara', '.', 'gerah'),
            ('Eyang Kakung nembe', 'adus', '.', 'siram'),
            ('Kula badhe', 'mangan', 'rumiyin.', 'nedha'),
            ('Kula boten', 'duwe', 'arta.', 'gadhah'),
        ]),
      ],
      tips='Untuk bagian B, tanyakan dulu: "Ini tentang siapa?" Orang yang dihormati pakai krama inggil, diri sendiri pakai krama.',
      amati='bisa memilih nedha untuk diri sendiri dan dhahar untuk orang tua tanpa ragu.'),

 dict(code='U4', kind='TEMBUNG', title='Tembung Aran lan Sesulih',
      sub='Tembung barang, jeneng, lan tembung ganti wong  (kata benda dan kata ganti orang)',
      blocks=[
        ('instr', 'A', 'Lengkapana tabel nganggo tembung ing kothak.', 'Lengkapi tabel dengan kata di kotak.'),
        ('table', ARAN, {(0, 2), (1, 1), (2, 2), (4, 2), (7, 2)}),
        ('table2', ARAN2),
        ('instr', 'B', 'Bener (B) utawa luput (S)? Yen luput, benerna.',
         'Benar atau salah? Kalau salah, perbaiki.'),
        ('bs', [
            ('Nami kula Rina.', True, ''),
            ('Asma kula Dimas.', False, 'Nami kula Dimas.'),
            ('Yuswanipun Simbah sampun sepuh.', True, ''),
            ('Dalem kula wonten ing Kendal.', False, 'Griya kula wonten ing Kendal.'),
            ('Agemanipun Bu Guru sae sanget.', True, ''),
            ('Rasukan kula enggal.', True, ''),
        ]),
        ('instr', 'C', 'Wangsulana pitakon iki nganggo krama.', 'Jawab pertanyaan ini dengan bahasa krama.'),
        ('write_q', [
            ('Asmanipun panjenengan sinten?', 'Nami kula ... (nama anak).'),
            ('Griyanipun sampeyan wonten pundi?', 'Griya kula wonten ... (alamat anak).'),
        ]),
      ],
      tips='Ingatkan aturan emasnya: asma, dalem, ageman, yuswa untuk orang lain yang dihormati; nami, griya, rasukan, umur untuk diri sendiri.',
      amati='bisa memperkenalkan diri dengan "Nami kula ..." dan bertanya "Asmanipun panjenengan sinten?".'),

 dict(code='U5', kind='UNGGAH-UNGGUH', title='Krama Andhap',
      sub='Tembung kanggo ngasorake awake dhewe  (kata untuk merendahkan diri sendiri)',
      blocks=[
        ('info', '<b>Krama inggil</b> ngajeni <b>wong liya</b>: Bu Guru <b>ngendika</b>. '
                 '<b>Krama andhap</b> ngasorake <b>awake dhewe</b> marang wong sing diajeni: kula <b>matur</b>. '
                 '<font name="CI" size="10.5" color="%s">(Krama inggil meninggikan orang lain; krama andhap merendahkan diri sendiri '
                 'di hadapan orang yang dihormati.)</font>' % GLOSS),
        ('andhap', ANDHAP),
        ('instr', 'A', 'Bunderana tembung sing trep.', 'Lingkari kata yang tepat.'),
        ('choose', [
            ('Kula badhe', 'matur', 'ngendika', 'dhateng Bapak.', 0),
            ('Bu Guru', 'matur', 'ngendika', 'supados kula sinau.', 1),
            ('Kula', 'nyuwun', 'mundhut', 'arta dhateng Ibu.', 0),
            ('Dinten Minggu kula badhe', 'sowan', 'rawuh', 'dhateng dalemipun Simbah.', 0),
            ('Pak Lurah badhe', 'sowan', 'rawuh', 'wonten sekolahan.', 1),
            ('Kula', 'nyaosi', 'maringi', 'teh dhateng Simbah.', 0),
            ('Bapak', 'nyaosi', 'maringi', 'kula buku enggal.', 1),
            ('Kula', 'ndherek', 'tindak', 'Ibu dhateng peken.', 0),
        ]),
        ('instr', 'B', 'Ukara iki luput. Benerna!', 'Kalimat ini salah. Perbaikilah!'),
        ('fix', [
            ('Kula sampun dhahar, Bu.', 'Kula sampun nedha, Bu.'),
            ('Kula badhe kondur rumiyin, Pak.', 'Kula badhe mantuk rumiyin, Pak.'),
            ('Bu Guru matur dhateng kula.', 'Bu Guru ngendika dhateng kula.'),
        ]),
      ],
      tips='Pola mudahnya: kalau pelakunya orang yang dihormati, pakai krama inggil (ngendika, maringi, rawuh). '
           'Kalau pelakunya diri sendiri kepada orang yang dihormati, pakai krama andhap (matur, nyaosi, sowan).',
      amati='bisa membedakan matur dan ngendika dalam kalimat yang diucapkan sendiri.'),

 dict(code='U6', kind='TEMBUNG', title='Tembung Krama Saben Dina',
      sub='Tembung cilik sing kerep dienggo ing ukara  (kata-kata kecil yang sering dipakai)',
      blocks=[
        ('instr', 'A', 'Golekana tembung krama ing kothak aksara, banjur tulisen ing sandhinge tembung ngoko.',
         'Cari kata krama di kotak huruf, lalu tulis di samping kata ngokonya.'),
        ('wsearch', None),
        ('instr', 'B', 'Owahana dadi krama.', 'Ubahlah menjadi bahasa krama.'),
        ('phrases', [
            ('ora ana', 'boten wonten'),
            ('arep menyang ngendi?', 'badhe dhateng pundi?'),
            ('saka ngendi?', 'saking pundi?'),
            ('iya, isih', 'inggih, taksih'),
            ('karo sapa?', 'kaliyan sinten?'),
            ('ana apa?', 'wonten menapa? (punapa)'),
            ('iki apa?', 'menika menapa? (punika punapa)'),
            ('uga ana', 'ugi wonten'),
        ]),
      ],
      tips='Kata-kata kecil inilah yang membuat kalimat terasa krama. Latih secara lisan: Anda ucapkan kata ngoko, anak menjawab kramanya secepatnya.',
      amati='bisa menjawab "Badhe dhateng pundi?" dengan kalimat krama yang utuh.'),

 dict(code='U7', kind='UNGGAH-UNGGUH', title='Karo Sapa Nganggo Apa?',
      sub='Milih basa miturut sing diajak guneman  (memilih sesuai lawan bicara)',
      blocks=[
        ('instr', 'A', 'Basa apa sing trep? Bunderana.', 'Tingkatan apa yang tepat? Lingkari.'),
        ('scenes', [
            ('Dimas ngajak dolanan kanca sakelase.', 'boy', 'brother', 0),
            ('Dimas pamit marang Bapak arep mangkat sekolah.', 'boy', 'father', 3),
            ('Dimas crita marang kancane yen Bu Guru lagi gerah.', 'boy', 'girl', 1),
            ('Bu Guru ngongkon Dimas maca buku.', 'mother', 'boy', 0),
            ('Simbah Kakung ngomong marang Pak Lurah sing luwih enom.', 'grandfather', 'father', 2),
            ('Dimas matur marang Bu Guru bab PR.', 'boy', 'mother', 3),
        ]),
        ('instr', 'B', 'Tulisen siji ukara sing kok aturake marang Ibu esuk iki nganggo krama alus.',
         'Tulis satu kalimat yang kamu ucapkan kepada Ibu pagi ini dengan krama alus.'),
        ('write_free', 'Tuladha: "Ibu, kula nyuwun pamit badhe kesah dhateng sekolahan."', 2),
      ],
      tips='Pertanyaan kuncinya dua: siapa yang bicara dan kepada siapa, lalu siapa yang dibicarakan. '
           'Nomor 5 sering membuat ragu: orang tua kepada orang yang lebih muda tetapi berkedudukan tinggi memakai krama lugu.',
      amati='bisa menjelaskan kenapa memakai tingkatan itu, bukan hanya menebak.'),

 dict(code='U8', kind='UNGGAH-UNGGUH', title='Ngowahi Ukara',
      sub='Ngowahi ukara ngoko dadi krama  (mengubah kalimat ngoko menjadi krama)',
      blocks=[
        ('example', 'Aku arep mangan.', [('Aku', 'Kula'), ('arep', 'badhe'), ('mangan', 'nedha')], 'Kula badhe nedha.'),
        ('instr', 'A', 'Owahana ukara iki miturut basa ing kurung.', 'Ubah kalimat ini sesuai tingkatan di dalam kurung.'),
        ('convert', [
            ('Aku arep tuku buku.', 'krama lugu', 'Kula badhe tumbas buku.'),
            ('Adhiku lagi turu.', 'krama lugu', 'Adhi kula nembe tilem.'),
            ('Simbah wis teka.', 'krama alus', 'Simbah sampun rawuh.'),
            ('Kowe wis mangan durung?', 'krama alus, marang Bapak', 'Panjenengan sampun dhahar dereng?'),
            ('Ibu durung mulih saka pasar.', 'krama alus', 'Ibu dereng kondur saking peken.'),
            ('Aku ora duwe dhuwit.', 'krama lugu', 'Kula boten gadhah arta.'),
            ('Kowe arep menyang ngendi?', 'krama alus, marang Pak Guru', 'Panjenengan badhe tindak dhateng pundi?'),
            ('Aku isih sinau.', 'krama lugu', 'Kula taksih sinau.'),
            ('Bapak lagi lara.', 'krama alus', 'Bapak nembe gerah.'),
            ('Aku arep ngombe banyu.', 'krama lugu', 'Kula badhe ngombe toya.'),
        ]),
      ],
      tips='Ganti kata satu per satu seperti contoh. Untuk krama alus, cari dulu siapa yang dihormati di kalimat itu: '
           'hanya kata untuk orang itu yang memakai krama inggil.',
      amati='bisa mengubah kalimat sendiri tanpa melihat kamus kecil.'),

 dict(code='U9', kind='PACELATHON', title='Pacelathon ing Omah',
      sub='Guneman karo Ibu lan Simbah  (percakapan di rumah)',
      blocks=[
        ('instr', 'A', 'Wacanen lan isenana nganggo tembung ing kothak.',
         'Baca dan isi dengan kata di kotak.'),
        ('wordbank', ['Inggih', 'adus', 'dhahar', 'wungu', 'nyuwun', 'griyanipun', 'nedha', 'tangi', 'dalemipun']),
        ('dialog', [
            ('mother', 'Ibu', 'Dimas, kowe wis adus?'),
            ('boy', 'Dimas', '[1], Bu. Kula sampun [2].'),
            ('mother', 'Ibu', 'Ayo mangan bareng.'),
            ('boy', 'Dimas', 'Simbah sampun [3] dereng, Bu?'),
            ('mother', 'Ibu', 'Durung. Simbah lagi wae [4].'),
            ('grandmother', 'Simbah', 'Le, ayo mangan bareng.'),
            ('boy', 'Dimas', 'Inggih, Mbah. Matur nuwun.'),
            ('boy', 'Dimas', 'Bu, kula [5] pamit. Kula badhe sinau kelompok wonten [6] Rani.'),
            ('mother', 'Ibu', 'Iya. Aja nganti sore, ya.'),
        ], ['Inggih', 'adus', 'dhahar', 'wungu', 'nyuwun', 'griyanipun']),
        ('instr', 'B', 'Bunderana jawaban sing bener.', 'Lingkari jawaban yang benar.'),
        ('pick_level', [
            ('Ibu ngomong marang Dimas nganggo basa ...', 0),
            ('Ukara "Simbah lagi wae wungu" kalebu basa ...', 1),
            ('Dimas matur marang Ibu nganggo basa ...', 3),
        ]),
        ('instr', 'C', 'Yagene Dimas milih griyanipun, dudu dalemipun?', 'Mengapa Dimas memilih griyanipun, bukan dalemipun?'),
        ('write_free', None, 1),
      ],
      kunci_c='Amarga Rani kancane (padha umure), dudu wong sing kudu diajeni nganggo krama inggil.',
      tips='Mainkan percakapan ini bergantian: Anda menjadi Ibu, anak menjadi Dimas, lalu tukar peran. '
           'Perhatikan bahwa Ibu memakai ngoko kepada anak, tetapi tetap memakai wungu untuk Simbah.',
      amati='bisa memerankan Dimas dengan lancar dan memakai "Inggih", bukan "Iya", kepada Ibu.'),

 dict(code='U10', kind='PACELATHON', title='Ing Sekolah lan Tata Krama',
      sub='Guneman karo Bu Guru lan tata krama  (percakapan dan sopan santun)',
      blocks=[
        ('instr', 'A', 'Isenana titik-titik nganggo tembung ing kothak.', 'Isi titik-titik dengan kata di kotak.'),
        ('wordbank', ['matur', 'sakit', 'ndherek', 'Matur nuwun', 'ngendika', 'gerah', 'tindak']),
        ('dialog', [
            ('girl', 'Rani', 'Nuwun sewu, Bu. Kula badhe [1].'),
            ('mother', 'Bu Guru', 'Iya, Rani. Ana apa?'),
            ('girl', 'Rani', 'Dimas boten mlebet sekolah, Bu. Piyambakipun [2].'),
            ('mother', 'Bu Guru', 'Oh, mesakake. Mengko sore aku arep tilik Dimas. Kowe arep melu?'),
            ('girl', 'Rani', 'Inggih, Bu. Kula badhe [3].'),
            ('mother', 'Bu Guru', 'Ya wis, mengko ngenteni aku ing ngarep sekolah, ya.'),
            ('girl', 'Rani', 'Inggih, Bu. [4].'),
        ], ['matur', 'sakit', 'ndherek', 'Matur nuwun']),
        ('instr', 'B', 'Wenehana tandha V ing tumindak sing becik lan tandha X ing tumindak sing ora becik.',
         'Beri tanda V untuk perbuatan baik dan X untuk yang tidak baik.'),
        ('check', [
            ('Uluk salam lan salaman nalika ketemu guru.', True),
            ('Mbungkuk lan matur "nuwun sewu" nalika liwat ing ngarepe wong tuwa.', True),
            ('Nyelani omongane wong tuwa sing lagi ngendika.', False),
            ('Mangsuli "Dalem" nalika ditimbali Ibu.', True),
            ('Lungguh ing meja nalika ana tamu.', False),
            ('Matur nuwun sawise diparingi barang.', True),
            ('Menehi utawa nampani barang nganggo tangan tengen.', True),
            ('Bengok-bengok nalika guneman karo guru.', False),
        ]),
      ],
      tips='Nomor 2 sengaja memakai sakit, bukan gerah: Dimas teman sebaya Rani, jadi tidak memakai krama inggil walau Rani berbicara kepada guru. '
           'Unggah-ungguh bukan hanya kata, tetapi juga sikap tubuh seperti membungkuk dan tangan kanan.',
      amati='bisa menjelaskan kenapa sakit, bukan gerah, dan mempraktikkan sikap di bagian B.'),
]

# ================================================================ pemeriksaan isi
def cek():
    words = {}
    for tab in (BADAN, KRIYA, ARAN):
        for row in tab:
            words.setdefault('ng', set()).add(row[0]); words.setdefault('kr', set()).add(row[1]); words.setdefault('ki', set()).add(row[2])
    ki = words['ki']
    # krama inggil tidak boleh dipakai untuk "kula" pada kunci krama lugu
    for s in SHEETS:
        for b in s['blocks']:
            if b[0] == 'convert':
                for ng, tgt, ans in b[1]:
                    if 'lugu' in tgt:
                        assert not (set(w.strip('?.,').lower() for w in ans.split()) & ki), ans
            if b[0] == 'fill':
                for pre, hint, post, ans in b[1]:
                    row = [r for r in KRIYA if r[0] == hint][0]
                    want = row[1] if pre.startswith('Kula') else row[2]
                    assert ans == want, (pre, ans)
            if b[0] == 'table':
                for (r, cidx) in b[2]: assert r < len(b[1]) and cidx in (1, 2)
            if b[0] == 'dialog':
                txt = ' '.join(l[2] for l in b[1])
                for i, a in enumerate(b[2], 1): assert '[%d]' % i in txt
                bank = [x for x in s['blocks'] if x[0] == 'wordbank'][0][1]
                for a in b[2]: assert a in bank
    # semua kata U3 fill & U8 convert ada di tabel kosakata
    allw = set()
    for tab in (BADAN, KRIYA, ARAN):
        for row in tab: allw.update(row[:3])
    for row in TUGAS: allw.update(x.strip() for x in row[1].split('/')); allw.add(row[0])
    for row in ARAN2: allw.update(row[:2])
    for row in ANDHAP: allw.update(x.strip() for x in row[1].split('/'))
    print('cek isi ok', file=sys.stderr)


# ================================================================ alat gambar
def chip(c, x, cy, s, size=12, fill=None, w=None, color=INK, font='CB', stroke=None):
    w = w or sw(s, size, font) + 16
    c.setFillColor(fill or white); c.setStrokeColor(stroke or T()['main']); c.setLineWidth(1.1)
    c.roundRect(x, cy - size * 0.85, w, size * 1.7, size * 0.85, stroke=1, fill=1)
    text(c, x + w / 2, cy - size * 0.33, s, size, font, color, 'c')
    return w


def dotted(c, x0, x1, y, col=MUTED):
    c.saveState(); c.setStrokeColor(col); c.setLineWidth(0.9); c.setDash(1.2, 2.6); c.line(x0, y, x1, y); c.restoreState()


def instr(c, y, tag, jw, idn):
    msg = '%s <font name="CI" size="10.5" color="%s">(%s)</font>' % (jw, GLOSS, idn)
    st = sty(12.5, 15.5, 'CB')
    h = para_h(msg, CW - 52, st) + 10
    c.setFillColor(T()['tint']); c.roundRect(M, y - h, CW, h, 6, stroke=0, fill=1)
    c.setFillColor(T()['main']); c.roundRect(M, y - h, 34, h, 6, stroke=0, fill=1)
    text(c, M + 17, y - h / 2 - 5.5, tag, 15, 'CB', white, 'c')
    para(c, msg, M + 44, y - 5, CW - 52, st)
    return y - h - 8


def tips_box(c, s):
    msg = '<b>Untuk pendamping:</b> ' + s['tips']
    st = sty(10.2, 13.2)
    h = para_h(msg, CW - 24, st) + 14
    y0 = M + 20
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.setStrokeColor(Color(0.98, 0.80, 0.35)); c.setLineWidth(1)
    c.roundRect(M, y0, CW, h, 7, stroke=1, fill=1)
    para(c, msg, M + 12, y0 + h - 7, CW - 24, st)
    return y0 + h


def num(c, x, y, n, r=10, size=11.5):
    c.setStrokeColor(T()['main']); c.setLineWidth(1.2); c.setFillColor(white); c.circle(x, y, r, stroke=1, fill=1)
    text(c, x, y - size * 0.35, str(n), size, 'CB', INK, 'c')


# ================================================================ blok
def b_info(c, y, html):
    st = sty(12, 15.5)
    h = para_h(html, CW - 28, st) + 16
    c.setFillColor(T()['tint']); c.setStrokeColor(T()['mid']); c.setLineWidth(1.1); c.roundRect(M, y - h, CW, h, 8, stroke=1, fill=1)
    para(c, html, M + 14, y - 8, CW - 28, st)
    return y - h - 10


def b_ladder(c, y, rows):
    st = sty(10.6, 13)
    bh = 60; gap = 5
    for i in range(4):
        k = 3 - i  # krama alus di atas
        desc, kanggo, tul = rows[k]
        yy = y - i * (bh + gap)
        indent = (3 - k) * 16
        x = M + indent; w = CW - indent
        c.setFillColor(LV_COL[k]); c.roundRect(x, yy - bh, 112, bh, 8, stroke=0, fill=1)
        text(c, x + 56, yy - 24, LEVELS[k], 14, 'CB', white, 'c')
        text(c, x + 56, yy - 40, ['paling ora alus', '', '', 'paling alus'][k], 9.5, 'CI', white, 'c')
        c.setFillColor(white); c.setStrokeColor(LV_COL[k]); c.setLineWidth(1.2); c.roundRect(x + 118, yy - bh, w - 118, bh, 8, stroke=1, fill=1)
        tx = x + 128; tw = w - 128 - 150
        yt = para(c, desc, tx, yy - 6, tw, sty(11, 13.5, 'CB'))
        para(c, '<b>Kanggo:</b> ' + kanggo, tx, yt - 2, tw, st)
        c.setFillColor(Color(0.97, 0.97, 0.98)); c.roundRect(x + w - 146, yy - bh + 8, 138, bh - 16, 6, stroke=0, fill=1)
        text(c, x + w - 140, yy - 22, 'Tuladha:', 9.5, 'C', MUTED)
        para(c, '<i>%s</i>' % tul, x + w - 140, yy - 27, 128, sty(11.5, 14, 'CB', LV_COL[k]))
    # panah
    c.setStrokeColor(MUTED); c.setLineWidth(1.2)
    return y - 4 * (bh + gap) - 4


def b_rule(c, y, bad, good, note):
    h = 52
    c.setFillColor(Color(1.0, 0.97, 0.86)); c.setStrokeColor(Color(0.98, 0.80, 0.35)); c.setLineWidth(1)
    c.roundRect(M, y - h, CW, h, 8, stroke=1, fill=1)
    para(c, note, M + 12, y - 7, 290, sty(11, 13.5))
    x = M + 318
    for ok, s in ((False, bad), (True, good)):
        mark(c, x + 9, y - (17 if not ok else 37), ok)
        text(c, x + 24, y - (21 if not ok else 41), s, 12.5, 'CB', RED if not ok else Color(0.16, 0.55, 0.25))
    return y - h - 10


def mark(c, cx, cy, ok, r=8):
    c.saveState(); c.setLineCap(1); c.setLineJoin(1)
    col = Color(0.16, 0.55, 0.25) if ok else RED
    c.setFillColor(col); c.circle(cx, cy, r, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(2)
    if ok:
        p = c.beginPath(); p.moveTo(cx - r * 0.45, cy); p.lineTo(cx - r * 0.1, cy - r * 0.4); p.lineTo(cx + r * 0.5, cy + r * 0.4); c.drawPath(p, stroke=1, fill=0)
    else:
        c.line(cx - r * 0.4, cy - r * 0.4, cx + r * 0.4, cy + r * 0.4); c.line(cx - r * 0.4, cy + r * 0.4, cx + r * 0.4, cy - r * 0.4)
    c.restoreState()


def level_chips(c, xr, cy, size=10.5):
    """empat pilihan tingkat, rata kanan di xr"""
    ws = [sw(l, size) + 14 for l in LEVELS]
    x = xr - sum(ws) - 5 * 3
    for l, w in zip(LEVELS, ws):
        chip(c, x, cy, l, size, w=w); x += w + 5
    return xr - sum(ws) - 15


def b_pick_level(c, y, items, start=1):
    rh = 23.5
    for i, (s, _) in enumerate(items):
        n = start + i
        cy = y - rh / 2 - 2
        num(c, M + 10, cy + 1, n)
        xl = level_chips(c, W - M, cy)
        fs = 12.5
        while sw(s, fs, 'C') > xl - (M + 28) - 4 and fs > 9.5: fs -= 0.5
        text(c, M + 28, cy - 4.3, s, fs, 'C')
        y -= rh
    return y - 6


def b_table(c, y, rows, blanks, x=M, w=CW, rh=16.4, fs=11, bank=True):
    heads = ['Ngoko', 'Krama', 'Krama inggil', 'Artine']
    fr = [0.24, 0.25, 0.27, 0.24]
    cols = [x]
    for f in fr: cols.append(cols[-1] + f * w)
    c.setFillColor(T()['main']); c.roundRect(x, y - rh, w, rh, 4, stroke=0, fill=1)
    for k, hd in enumerate(heads): text(c, cols[k] + 7, y - rh + 5, hd, fs, 'CB', white)
    for r, row in enumerate(rows):
        yy = y - (r + 2) * rh
        c.setFillColor(white if r % 2 == 0 else T()['tint']); c.rect(x, yy, w, rh, stroke=0, fill=1)
        for k in range(4):
            v = row[k]
            if (r, k) in blanks:
                dotted(c, cols[k] + 6, cols[k + 1] - 8, yy + 4)
            else:
                text(c, cols[k] + 7, yy + 5, v, fs if k < 3 else fs - 1, 'CB' if k < 3 else 'C', INK if k < 3 else MUTED)
    c.setStrokeColor(T()['mid']); c.setLineWidth(0.8)
    c.rect(x, y - (len(rows) + 1) * rh, w, (len(rows) + 1) * rh, stroke=1, fill=0)
    for k in range(1, 4): c.line(cols[k], y - (len(rows) + 1) * rh, cols[k], y - rh)
    y = y - (len(rows) + 1) * rh - 8
    if bank:
        words = sorted([rows[r][k] for (r, k) in blanks])
        y = b_wordbank(c, y, words)
    return y


def b_wordbank(c, y, words, x=M, w=CW, label='Kothak tembung'):
    size = 12
    lw = sw(label, 10.5, 'CB') + 14
    # tata baris
    lines = [[]]; cur = x + lw + 10
    for wd in words:
        ww = sw(wd, size) + 16
        if cur + ww > x + w - 8 and lines[-1]:
            lines.append([]); cur = x + lw + 10
        lines[-1].append(wd); cur += ww + 6
    h = 14 + 26 * len(lines)
    c.setFillColor(white); c.setStrokeColor(T()['main']); c.setLineWidth(1.2); c.setDash(4, 3)
    c.roundRect(x, y - h, w, h, 8, stroke=1, fill=1); c.setDash()
    text(c, x + 10, y - h / 2 - 4, label, 10.5, 'CB', T()['main'])
    for li, ln in enumerate(lines):
        cx = x + lw + 10
        for wd in ln:
            cx += chip(c, cx, y - 20 - li * 26, wd, size, fill=T()['tint']) + 6
    return y - h - 10


def b_choose(c, y, items, start=1, rh=27, fs=12.5):
    for i, (pre, a, b, post, _) in enumerate(items):
        n = start + i
        cy = y - rh / 2
        num(c, M + 10, cy + 1, n)
        x = M + 28
        if pre:
            text(c, x, cy - 4.3, pre, fs, 'C'); x += sw(pre, fs, 'C') + 6
        wa = chip(c, x, cy, a, fs - 1, fill=T()['tint']); x += wa + 3
        text(c, x + 1, cy - 4.3, '/', fs, 'C', MUTED); x += 9
        wb = chip(c, x, cy, b, fs - 1, fill=T()['tint']); x += wb + (2 if post.startswith('.') else 6)
        text(c, x, cy - 4.3, post.lstrip() if not post.startswith('.') else post, fs, 'C')
        assert x + sw(post, fs, 'C') < W - M, ('lebar', pre, post)
        y -= rh
    return y - 6


def b_fill(c, y, items, rh=23, fs=12.5):
    half = (len(items) + 1) // 2
    for i, (pre, hint, post, _) in enumerate(items):
        n = i + 1
        cy = y - rh / 2
        num(c, M + 10, cy + 1, n)
        x = M + 28
        text(c, x, cy - 4.3, pre, fs, 'C'); x += sw(pre, fs, 'C') + 6
        dotted(c, x, x + 95, cy - 5); x += 99
        text(c, x, cy - 4.3, post, fs, 'C'); x += sw(post, fs, 'C') + 10
        text(c, x, cy - 4.3, '(%s)' % hint, fs - 1.5, 'CI', MUTED)
        y -= rh
    return y - 6


def b_bs(c, y, items, rh=24, fs=12.5):
    for i, (s, ok, fix) in enumerate(items):
        cy = y - rh / 2
        num(c, M + 10, cy + 1, i + 1)
        text(c, M + 28, cy - 4.3, s, fs, 'C')
        x = M + 245
        for k, ch in enumerate('BS'):
            c.setStrokeColor(T()['main']); c.setLineWidth(1.2); c.setFillColor(T()['tint']); c.circle(x + 10 + k * 26, cy, 10, stroke=1, fill=1)
            text(c, x + 10 + k * 26, cy - 4.3, ch, 12, 'CB', INK, 'c')
        dotted(c, x + 54, W - M, cy - 6)
        y -= rh
    return y - 6


def b_write_q(c, y, items, fs=12.5):
    for i, (q, _) in enumerate(items):
        num(c, M + 10, y - 9, i + 1)
        text(c, M + 28, y - 13.5, q, fs, 'CB')
        dotted(c, M + 28, W - M, y - 34)
        y -= 40
    return y - 2


def b_write_free(c, y, example, n):
    if example:
        text(c, M + 4, y - 10, example, 11, 'CI', MUTED); y -= 16
    for k in range(n):
        y -= 26; dotted(c, M + 4, W - M, y)
    return y - 10


def b_andhap(c, y, rows):
    rh = 20; x = M
    cols = [x, x + 120, x + 235, x + CW]
    c.setFillColor(T()['main']); c.roundRect(x, y - rh, CW, rh, 4, stroke=0, fill=1)
    for k, hd in enumerate(['Ngoko', 'Krama andhap', 'Dienggo kanggo']): text(c, cols[k] + 8, y - rh + 6, hd, 11.5, 'CB', white)
    for r, (ng, ka, ket) in enumerate(rows):
        yy = y - (r + 2) * rh
        c.setFillColor(white if r % 2 == 0 else T()['tint']); c.rect(x, yy, CW, rh, stroke=0, fill=1)
        text(c, cols[0] + 8, yy + 6, ng, 11.5, 'CB'); text(c, cols[1] + 8, yy + 6, ka, 11.5, 'CB', T()['main'])
        text(c, cols[2] + 8, yy + 6, ket, 10.5, 'C', MUTED)
    c.setStrokeColor(T()['mid']); c.setLineWidth(0.8); c.rect(x, y - (len(rows) + 1) * rh, CW, (len(rows) + 1) * rh, stroke=1, fill=0)
    return y - (len(rows) + 1) * rh - 10


def b_fix(c, y, items, fs=12.5):
    for i, (bad, _) in enumerate(items):
        cy = y - 12
        num(c, M + 10, cy + 1, i + 1)
        mark(c, M + 34, cy, False, 7)
        text(c, M + 46, cy - 4.3, bad, fs, 'C')
        mark(c, M + 262, cy, True, 7)
        dotted(c, M + 274, W - M, cy - 6)
        y -= 28
    return y - 4


def b_example(c, y, src, pairs, res):
    h = 64
    c.setFillColor(T()['tint']); c.setStrokeColor(T()['mid']); c.setLineWidth(1.1); c.roundRect(M, y - h, CW, h, 8, stroke=1, fill=1)
    text(c, M + 12, y - 18, 'Tuladha', 11, 'CB', T()['main'])
    text(c, M + 12, y - 40, src, 13.5, 'CB')
    x = M + 130
    for a, b in pairs:
        wa = max(sw(a, 12, 'C'), sw(b, 12, 'CB')) + 18
        text(c, x + wa / 2, y - 22, a, 12, 'C', MUTED, 'c')
        text(c, x + wa / 2, y - 35, '\u2193', 11, 'C', MUTED, 'c')
        text(c, x + wa / 2, y - 50, b, 12, 'CB', T()['main'], 'c')
        x += wa
    text(c, x + 14, y - 40, '\u2192', 16, 'CB', MUTED)
    text(c, x + 36, y - 40, res, 13.5, 'CB', T()['main'])
    text(c, x + 36, y - 54, '(krama lugu)', 9.5, 'CI', MUTED)
    return y - h - 10


def b_convert(c, y, items, fs=12.5):
    for i, (ng, tgt, _) in enumerate(items):
        num(c, M + 10, y - 9, i + 1)
        text(c, M + 28, y - 13.5, ng, fs, 'CB')
        text(c, M + 36 + sw(ng, fs, 'CB'), y - 13.5, '(%s)' % tgt, 10.5, 'CI', T()['main'])
        dotted(c, M + 28, W - M, y - 36)
        y -= 44
    return y - 2


def b_dialog(c, y, lines, answers):
    def fmt(s):
        for i in range(1, 9):
            s = s.replace('[%d]' % i, '<font color="#%s"><b>(%d)</b></font> ..................' % (hexcol(T()['main']), i))
        return s
    st = sty(12.5, 16)
    for (kind, name, s) in lines:
        h = max(27, para_h(fmt(s), CW - 140, st) + 9)
        cy = y - h / 2
        c.saveState()
        p = c.beginPath(); p.circle(M + 16, cy, 13); c.clipPath(p, stroke=0, fill=0)
        c.setFillColor(T()['tint']); c.rect(M, cy - 16, 32, 32, stroke=0, fill=1)
        o = G.PEOPLE[kind]; hh = 82 * o['h']; rr = hh * (0.14 if o['h'] < 0.8 else 0.11)
        person(c, M + 16, cy - 3 - (hh - rr), 82, kind)
        c.restoreState()
        c.setStrokeColor(T()['mid']); c.setLineWidth(1.1); c.circle(M + 16, cy, 13, stroke=1, fill=0)
        text(c, M + 38, cy - 4, name, 11.5, 'CB', T()['main'])
        c.setFillColor(white); c.setStrokeColor(T()['mid']); c.roundRect(M + 100, y - h + 2, CW - 100, h - 4, 8, stroke=1, fill=1)
        para(c, fmt(s), M + 110, y - 6.5, CW - 120, st)
        y -= h + 2
    return y - 7


def hexcol(col):
    return '%02x%02x%02x' % (int(col.red * 255), int(col.green * 255), int(col.blue * 255))


def b_check(c, y, items, fs=11.5):
    colw = CW / 2; rh = 36
    for i, (s, _) in enumerate(items):
        r, k = divmod(i, 2)
        x = M + k * colw; yy = y - r * rh
        c.setStrokeColor(T()['main']); c.setLineWidth(1.4); c.setFillColor(white); c.roundRect(x, yy - 24, 20, 20, 4, stroke=1, fill=1)
        para(c, '%d. %s' % (i + 1, s), x + 28, yy - 2, colw - 40, sty(fs, 13.5))
    return y - ((len(items) + 1) // 2) * rh - 4


def b_phrases(c, y, items, fs=12.5):
    colw = CW / 2
    for i, (ng, _) in enumerate(items):
        r, k = divmod(i, 2)
        x = M + k * colw; cy = y - r * 30 - 12
        num(c, x + 10, cy + 1, i + 1)
        text(c, x + 28, cy - 4.3, ng, fs, 'CB')
        x2 = x + 30 + sw(ng, fs, 'CB') + 6
        text(c, x2, cy - 4.3, '\u2192', fs, 'C', MUTED)
        dotted(c, x2 + 16, x + colw - 14, cy - 6)
    return y - ((len(items) + 1) // 2) * 30 - 6


# ---------------------------------------------------------------- cari kata (U6)
WS_WORDS = ['BOTEN', 'INGGIH', 'BADHE', 'SAMPUN', 'DERENG', 'WONTEN', 'PUNDI', 'SAKING', 'KALIYAN', 'TAKSIH']
WS_NGOKO = ['ora', 'iya', 'arep', 'wis', 'durung', 'ana', 'ngendi', 'saka', 'karo', 'isih']
WS_N = 11


def make_grid():
    rnd = random.Random(2027)
    for attempt in range(2000):
        g = [[None] * WS_N for _ in range(WS_N)]
        place = {}
        ok = True
        for wd in sorted(WS_WORDS, key=len, reverse=True):
            done = False
            for _ in range(300):
                d = rnd.choice('HV')
                if d == 'H': r, c0 = rnd.randrange(WS_N), rnd.randrange(WS_N - len(wd) + 1)
                else: r, c0 = rnd.randrange(WS_N - len(wd) + 1), rnd.randrange(WS_N)
                cells = [(r, c0 + k) if d == 'H' else (r + k, c0) for k in range(len(wd))]
                if all(g[a][b] in (None, wd[k]) for k, (a, b) in enumerate(cells)):
                    for k, (a, b) in enumerate(cells): g[a][b] = wd[k]
                    place[wd] = cells; done = True; break
            if not done: ok = False; break
        if not ok: continue
        letters = 'ABDEGHIJKLMNOPRSTUWY'
        for a in range(WS_N):
            for b in range(WS_N):
                if g[a][b] is None: g[a][b] = rnd.choice(letters)
        rows = [''.join(r) for r in g]
        cols = [''.join(g[a][b] for a in range(WS_N)) for b in range(WS_N)]
        lines = rows + cols + [x[::-1] for x in rows + cols]
        if all(sum(l.count(wd) for l in lines) == 1 for wd in WS_WORDS):
            return g, place
    raise SystemExit('grid gagal')


GRID, GPLACE = make_grid()


def draw_grid(c, x, ytop, cell, hl=False):
    n = WS_N
    c.setFillColor(white); c.setStrokeColor(T()['mid']); c.setLineWidth(1.2)
    c.roundRect(x - 6, ytop - n * cell - 6, n * cell + 12, n * cell + 12, 8, stroke=1, fill=1)
    hls = set()
    if hl:
        for cells in GPLACE.values(): hls.update(cells)
    for a in range(n):
        for b in range(n):
            if (a, b) in hls:
                c.setFillColor(T()['mid']); c.rect(x + b * cell, ytop - (a + 1) * cell, cell, cell, stroke=0, fill=1)
            text(c, x + b * cell + cell / 2, ytop - a * cell - cell * 0.72, GRID[a][b], cell * 0.56, 'CB', INK, 'c')


def b_wsearch(c, y):
    cell = 23
    draw_grid(c, M + 6, y - 6, cell)
    x = M + WS_N * cell + 40
    for i, ng in enumerate(WS_NGOKO):
        cy = y - 14 - i * 25.5
        num(c, x + 10, cy + 1, i + 1)
        text(c, x + 28, cy - 4.3, ng, 13, 'CB')
        text(c, x + 90, cy - 4.3, '=', 13, 'C', MUTED)
        dotted(c, x + 106, W - M, cy - 6)
    return y - WS_N * cell - 22


# ---------------------------------------------------------------- adegan (U7)
def b_scenes(c, y, items):
    colw = (CW - 12) / 2; ch = 124
    for i, (desc, ka, kb, _) in enumerate(items):
        r, k = divmod(i, 2)
        x = M + k * (colw + 12); yt = y - r * (ch + 10)
        c.setFillColor(white); c.setStrokeColor(T()['mid']); c.setLineWidth(1.2); c.roundRect(x, yt - ch, colw, ch, 9, stroke=1, fill=1)
        c.setFillColor(T()['tint']); c.roundRect(x + 8, yt - 84, 92, 76, 7, stroke=0, fill=1)
        person(c, x + 32, yt - 80, 66, ka)
        person(c, x + 76, yt - 80, 66, kb)
        num(c, x + 16, yt - 16, i + 1, 9, 10.5)
        para(c, desc, x + 108, yt - 10, colw - 118, sty(11.5, 14.5))
        # pilihan 2 x 2
        ws = (colw - 24) / 2
        for j, l in enumerate(LEVELS):
            rr, kk = divmod(j, 2)
            chip(c, x + 8 + kk * (ws + 8), yt - 99 - rr * 19, l, 10, w=ws)
    return y - 3 * (ch + 10) - 2


# ---------------------------------------------------------------- U2 (tabel + gambar + pilihan)
U2_BLANKS = {(1, 2), (3, 2), (5, 2), (7, 2), (8, 2), (9, 1)}
U2_PIC = [('sirah', 'head'), ('kuping', 'ear'), ('irung', 'nose'), ('lambe', 'mouth'), ('gulu', 'neck'),
          ('tangan', 'hand'), ('weteng', 'belly'), ('sikil', 'foot')]


def b_u2(c, y, s):
    y = instr(c, y, 'A', 'Lengkapana tabel nganggo tembung ing kothak.', 'Lengkapi tabel dengan kata di kotak.')
    y = b_table(c, y, BADAN, U2_BLANKS, rh=16)
    y = instr(c, y, 'B', 'Tulisen tembung krama inggil miturut nomer ing gambar.', 'Tulis krama inggil sesuai nomor.')
    # gambar anak
    ph = 160
    c.setFillColor(T()['tint']); c.roundRect(M, y - ph, 196, ph, 9, stroke=0, fill=1)
    bx, bb, bhgt = M + 98, y - ph + 8, ph - 18
    pts = body_child(c, bx, bb, bhgt)
    r = bhgt * 0.13; hx, hy = bx, bb + bhgt - r
    pts['neck'] = (bx + 2, hy - r - bhgt * 0.015)
    pts['belly'] = (bx, bb + bhgt * 0.58)
    lab = {'head': (M + 26, hy + r * 0.7), 'ear': (M + 172, hy + 6), 'nose': (M + 26, hy - 6), 'mouth': (M + 172, hy - r * 0.75),
           'neck': (M + 26, hy - r - 10), 'hand': (M + 172, bb + bhgt * 0.47), 'belly': (M + 26, bb + bhgt * 0.6), 'foot': (M + 172, bb + 12)}
    for i, (ng, key) in enumerate(U2_PIC):
        px, py = pts[key]; lx, ly = lab[key]
        c.setStrokeColor(T()['main']); c.setLineWidth(1); c.line(lx, ly, px, py)
        c.setFillColor(T()['main']); c.circle(px, py, 2.2, stroke=0, fill=1)
        num(c, lx, ly, i + 1, 9, 10.5)
    # baris jawaban
    x = M + 214; cw2 = (W - M - x) / 2
    for i in range(8):
        r_, k_ = divmod(i, 2)
        xx = x + k_ * cw2; cy = y - 15 - r_ * 38
        num(c, xx + 10, cy, i + 1)
        dotted(c, xx + 26, xx + cw2 - 12, cy - 6)
        text(c, xx + 26, cy - 20, '(%s)' % U2_PIC[i][0], 10, 'CI', MUTED)
    y -= ph + 10
    y = instr(c, y, 'C', 'Bunderana tembung sing trep.', 'Lingkari kata yang tepat.')
    return b_choose(c, y, s['choose'], rh=23.5)


# ================================================================ halaman lembar
def build_sheet(c, s):
    y = header(c, s)
    ybot = tips_box(c, s) + 6
    for b in s['blocks']:
        k = b[0]
        if k == 'instr': y = instr(c, y, b[1], b[2], b[3])
        elif k == 'ladder': y = b_ladder(c, y, b[1])
        elif k == 'rule': y = b_rule(c, y, b[1], b[2], b[3])
        elif k == 'pick_level': y = b_pick_level(c, y, b[1])
        elif k == 'table': y = b_table(c, y, b[1], b[2])
        elif k == 'table2': y = b_table2(c, y, b[1])
        elif k == 'fill': y = b_fill(c, y, b[1])
        elif k == 'bs': y = b_bs(c, y, b[1])
        elif k == 'write_q': y = b_write_q(c, y, b[1])
        elif k == 'write_free': y = b_write_free(c, y, b[1], b[2])
        elif k == 'info': y = b_info(c, y, b[1])
        elif k == 'andhap': y = b_andhap(c, y, b[1])
        elif k == 'choose': y = b_choose(c, y, b[1])
        elif k == 'fix': y = b_fix(c, y, b[1])
        elif k == 'example': y = b_example(c, y, b[1], b[2], b[3])
        elif k == 'convert': y = b_convert(c, y, b[1])
        elif k == 'wordbank': y = b_wordbank(c, y, b[1])
        elif k == 'dialog': y = b_dialog(c, y, b[1], b[2])
        elif k == 'check': y = b_check(c, y, b[1])
        elif k == 'phrases': y = b_phrases(c, y, b[1])
        elif k == 'wsearch': y = b_wsearch(c, y)
        elif k == 'scenes': y = b_scenes(c, y, b[1])
        elif k == 'u2': y = b_u2(c, y, s)
        else: raise ValueError(k)
    tag = 'OVERFLOW' if y < ybot else 'sisa'
    print(tag, s['code'], round(y - ybot), file=sys.stderr)
    assert sw(s['sub'], 11.5, 'C') < CW - 100, ('sub panjang', s['code'])
    footer(c, s['code'] + ' \u00b7 ' + s['title'])


def b_table2(c, y, rows):
    text(c, M, y - 10, 'Tembung liya (ngoko \u2192 krama):', 11.5, 'CB', T()['main'])
    x = M + 196; y0 = y
    for i, (ng, kr, idn) in enumerate(rows):
        s = '%s \u2192 %s' % (ng, kr)
        w = sw(s, 11) + 14
        if x + w > W - M: x = M; y -= 22
        chip(c, x, y - 7, s, 11, w=w, fill=T()['tint']); x += w + 6
    return y - 24


# ================================================================ kunci
LV = lambda i: LEVELS[i].lower()


def kunci_text(s):
    out = []
    n_sec = 0
    for b in s['blocks']:
        k = b[0]
        if k == 'instr':
            n_sec += 1; cur = b[1]; continue
        a = None
        if k == 'pick_level': a = ', '.join('%d %s' % (i + 1, LV(v)) for i, (_, v) in enumerate(b[1]))
        elif k == 'table': a = ', '.join('%s \u2192 %s' % (b[1][r][0], b[1][r][kk]) for (r, kk) in sorted(b[2]))
        elif k == 'fill': a = ', '.join('%d %s' % (i + 1, x[3]) for i, x in enumerate(b[1]))
        elif k == 'bs': a = '; '.join('%d %s' % (i + 1, 'B' if ok else 'S (%s)' % fx) for i, (_, ok, fx) in enumerate(b[1]))
        elif k == 'write_q': a = '; '.join('%d %s' % (i + 1, x[1]) for i, x in enumerate(b[1]))
        elif k == 'choose': a = ', '.join('%d %s' % (i + 1, x[1 + x[4]]) for i, x in enumerate(b[1]))
        elif k == 'fix': a = '; '.join('%d %s' % (i + 1, x[1]) for i, x in enumerate(b[1]))
        elif k == 'convert': a = '; '.join('%d %s' % (i + 1, x[2]) for i, x in enumerate(b[1]))
        elif k == 'dialog': a = ', '.join('(%d) %s' % (i + 1, x) for i, x in enumerate(b[2]))
        elif k == 'check': a = ', '.join('%d %s' % (i + 1, 'V' if ok else 'X') for i, (_, ok) in enumerate(b[1]))
        elif k == 'phrases': a = '; '.join('%d %s' % (i + 1, x[1]) for i, x in enumerate(b[1]))
        elif k == 'wsearch': a = ', '.join('%d %s' % (i + 1, w.lower()) for i, w in enumerate(WS_WORDS)) + ' (posisi di gambar kecil)'
        elif k == 'scenes': a = ', '.join('%d %s' % (i + 1, LV(x[3])) for i, x in enumerate(b[1]))
        elif k == 'write_free' and b[1]: a = 'jawaban bebas, periksa: Ibu disapa dengan krama inggil (panjenengan, tindak, dhahar), diri sendiri dengan krama (kula, nyuwun, kesah).'
        elif k == 'write_free': a = s.get('kunci_c', '')
        elif k == 'u2':
            out.append('<b>A</b> ' + ', '.join('%s \u2192 %s' % (BADAN[r][0], BADAN[r][kk]) for (r, kk) in sorted(U2_BLANKS)))
            out.append('<b>B</b> ' + ', '.join('%d %s' % (i + 1, [x[2] for x in BADAN if x[0] == ng][0]) for i, (ng, _) in enumerate(U2_PIC)))
            out.append('<b>C</b> ' + ', '.join('%d %s' % (i + 1, x[1 + x[4]]) for i, x in enumerate(s['choose'])))
            continue
        if a: out.append('<b>%s</b> %s' % (cur, a))
    return '  \u00b7  '.join(out).replace('.;', ';').replace('.);', ');').replace('?.', '?')


def kunci_head(c, cont=False):
    c.setFillColor(INK); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KUNCI DAN PANDUAN', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    if cont:
        text(c, M, H - 60, 'Kunci dan Panduan (lanjutan)', 20, 'CB'); return H - 76
    text(c, M, H - 64, 'Kunci dan Panduan Pendamping', 23, 'CB')
    text(c, M, H - 82, 'Jawaban setiap lembar, catatan bahasa, dan tanda bahwa anak sudah bisa.', 11, 'C', MUTED)
    return H - 98


NOTES = ('<b>Catatan bahasa.</b> Seri ini memakai ragam baku Surakarta/Yogyakarta seperti buku pelajaran Bahasa Jawa di Jawa Tengah. '
         'Beberapa kata punya varian yang sama-sama benar: <i>punika/menika</i>, <i>punapa/menapa</i>, <i>sapunika/samenika</i>, '
         '<i>nama/nami</i>, <i>boten/mboten</i>. Untuk <i>mulih</i>, krama yang dipakai di sini <i>mantuk</i>; <i>wangsul</i> (krama dari <i>bali</i>) '
         'juga lazim dipakai, jadi boleh dianggap benar. Kata dicek ke Horne, <i>Javanese-English Dictionary</i> (1974) dan buku ajar '
         '<i>An Introduction to Javanese 1</i> (TUFS, 2017). Bila guru di sekolah memakai varian lain, ikuti guru.')


def build_kunci(c):
    D.T = THEMES['UNGGAH-UNGGUH']
    y = kunci_head(c); st = sty(10.2, 13.3); pages = 1
    items = [(s, '<b>%s</b> %s<br/><b>Sudah bisa jika:</b> %s' % (s['title'] + ('' if s['title'].endswith('?') else '.'), kunci_text(s), s['amati'])) for s in SHEETS]
    items.append((None, NOTES))
    for s, body in items:
        wtxt = CW - (62 if s else 0)
        h = para_h(body, wtxt, st)
        if s and s['code'] == 'U6': h = max(h, 150)
        if y - h < M + 26:
            footer(c, 'Kunci dan panduan %d' % pages); c.showPage(); pages += 1; y = kunci_head(c, True)
        if s:
            th = THEMES[s['kind']]
            c.setFillColor(th['main']); c.roundRect(M, y - 22, 46, 22, 5, stroke=0, fill=1)
            text(c, M + 23, y - 15.5, s['code'], 11.5, 'CB', white, 'c')
            if s['code'] == 'U6':
                D.T = THEMES['TEMBUNG']
                wtxt = CW - 62 - 150
                para(c, body, M + 58, y + 1, wtxt, st)
                draw_grid(c, W - M - 132, y - 2, 12, hl=True)
                h = max(para_h(body, wtxt, st), 140)
            else:
                para(c, body, M + 58, y + 1, wtxt, st)
        else:
            c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - h - 8, CW, h + 12, 6, stroke=0, fill=1)
            para(c, body, M + 8, y - 2, CW - 16, st)
            h += 8
        y -= max(h, 24) + 9
        c.setStrokeColor(LINE); c.setLineWidth(0.5); c.line(M + 58, y + 4, W - M, y + 4)
    footer(c, 'Kunci dan panduan %d' % pages)
    return pages


# ================================================================ kamus cilik
def build_kamus(c):
    D.T = THEMES['TEMBUNG']
    c.setFillColor(THEMES['TEMBUNG']['main']); c.rect(0, H - 30, W, 30, stroke=0, fill=1)
    text(c, M, H - 19, 'KAMUS CILIK', 10, 'CB', white); text(c, W - M, H - 19, URL, 10, 'C', white, 'r')
    text(c, M, H - 62, 'Kamus Cilik Unggah-ungguh', 23, 'CB')
    text(c, M, H - 80, 'Kabeh tembung ing seri iki. Tempelen ing meja sinau.  (Semua kata di seri ini. Tempel di meja belajar.)', 10.5, 'C', MUTED)
    y = H - 96
    colw = (CW - 14) / 2
    fs = 9.6; rh = 13.2

    def table(x, y, title, rows, heads, fr):
        text(c, x, y - 10, title, 11.5, 'CB', T()['main']); y -= 16
        cols = [x]
        for f in fr: cols.append(cols[-1] + f * colw)
        c.setFillColor(T()['main']); c.rect(x, y - rh, colw, rh, stroke=0, fill=1)
        for k, hd in enumerate(heads): text(c, cols[k] + 4, y - rh + 3.6, hd, fs, 'CB', white)
        for r, row in enumerate(rows):
            yy = y - (r + 2) * rh
            c.setFillColor(white if r % 2 == 0 else T()['tint']); c.rect(x, yy, colw, rh, stroke=0, fill=1)
            for k, v in enumerate(row):
                text(c, cols[k] + 4, yy + 3.6, v, fs if k < len(row) - 1 else fs - 0.6, 'C' if k == len(row) - 1 else 'CB',
                     MUTED if k == len(row) - 1 else INK)
        c.setStrokeColor(T()['mid']); c.setLineWidth(0.6); c.rect(x, y - (len(rows) + 1) * rh, colw, (len(rows) + 1) * rh, stroke=1, fill=0)
        return y - (len(rows) + 1) * rh - 8

    h3 = ['Ngoko', 'Krama', 'Krama inggil', 'Artine']; f3 = [0.24, 0.25, 0.3, 0.21]
    yl = table(M, y, 'Anggota awak', BADAN, h3, f3)
    yl = table(M, yl, 'Tembung kriya', KRIYA, h3, f3)
    yl = table(M, yl, 'Krama andhap', [(a, b, '') for a, b, _ in ANDHAP], ['Ngoko', 'Krama andhap', ''], [0.4, 0.45, 0.15])
    xr = M + colw + 14
    yr = table(xr, y, 'Tembung aran lan sesulih', ARAN, h3, [0.22, 0.27, 0.32, 0.19])
    yr = table(xr, yr, 'Tembung liya', [(a, b, i) for a, b, i in TUGAS + [(x[0], x[1], x[2]) for x in ARAN2]],
               ['Ngoko', 'Krama', 'Artine'], [0.27, 0.46, 0.27])
    print('kamus kiri', round(yl - M - 20), 'kanan', round(yr - M - 20), file=sys.stderr)
    para(c, '<b>Ingat:</b> krama inggil untuk orang yang dihormati, tidak untuk diri sendiri. Tanda \u2013 berarti tidak dipakai.',
         M, max(min(yl, yr), M + 40), CW, sty(9.5, 12, color=MUTED))
    footer(c, 'Kamus cilik')


# ================================================================ sampul
def build_cover(c):
    D.T = THEMES['UNGGAH-UNGGUH']
    band = 300
    c.setFillColor(Color(0.99, 0.95, 0.90)); c.rect(0, H - band, W, band, stroke=0, fill=1)
    keys = list(THEMES)
    for k, key in enumerate(keys):
        c.setFillColor(THEMES[key]['main']); c.rect(k * W / 3, H - band - 9, W / 3, 9, stroke=0, fill=1)
    text(c, M + 4, H - 58, URL.upper(), 13, 'CB', THEMES['UNGGAH-UNGGUH']['main'])
    text(c, M + 4, H - 112, 'Unggah-ungguh', 46, 'CB')
    text(c, M + 4, H - 150, 'Basa Jawa', 40, 'CB', THEMES['UNGGAH-UNGGUH']['main'])
    text(c, M + 4, H - 180, 'Ngoko lan krama ing guneman saben dina', 15.5, 'C', INK)
    text(c, M + 4, H - 200, 'Kelas 4, 5, lan 6 SD', 15.5, 'C', INK)
    text(c, M + 4, H - 228, '10 lembar  \u00b7  kamus cilik  \u00b7  kunci lan panduan', 13, 'CB', MUTED)
    # adegan sampul: anak salaman dengan kakek
    c.setFillColor(white); c.setStrokeColor(THEMES['UNGGAH-UNGGUH']['mid']); c.setLineWidth(1.4)
    c.roundRect(W - M - 196, H - 282, 196, 240, 14, stroke=1, fill=1)
    person(c, W - M - 136, H - 270, 190, 'grandfather')
    person(c, W - M - 58, H - 270, 190, 'boy')
    D.T = THEMES['PACELATHON']
    bub = 'Sugeng enjing, Mbah.'
    bw = sw(bub, 12.5) + 22
    c.setFillColor(THEMES['PACELATHON']['tint']); c.setStrokeColor(THEMES['PACELATHON']['main']); c.setLineWidth(1.2)
    c.roundRect(W - M - 196 - bw + 120, H - 74, bw, 26, 12, stroke=1, fill=1)
    text(c, W - M - 196 + 120 - bw / 2, H - 65.5, bub, 12.5, 'CB', INK, 'c')
    y = H - band - 36
    text(c, M, y, 'Isi seri', 15, 'CB'); y -= 12
    colx = [M, W / 2 + 6]
    for i, s in enumerate(SHEETS):
        th = THEMES[s['kind']]
        cx = colx[0 if i < 5 else 1]; yy = y - 22 - (i % 5) * 38
        c.setFillColor(th['main']); c.roundRect(cx, yy - 12, 44, 28, 6, stroke=0, fill=1)
        text(c, cx + 22, yy - 4, s['code'], 13, 'CB', white, 'c')
        text(c, cx + 54, yy + 3, s['title'], 12.5, 'CB')
        text(c, cx + 54, yy - 10, s['kind'].lower(), 9.5, 'C', th['main'])
    y = y - 22 - 5 * 38 + 4
    st = sty(10.8, 14.2)
    bh = 112
    c.setFillColor(Color(0.96, 0.96, 0.97)); c.roundRect(M, y - bh, CW, bh, 8, stroke=0, fill=1)
    para(c, '<b>Cara memakai</b>', M + 14, y - 10, CW - 28, sty(13))
    para(c, '1. Satu lembar sekali duduk, sekitar 20 menit. Urutannya U1 sampai U10: tingkatan, kosakata, lalu percakapan.<br/>'
            '2. Perintah ditulis dalam bahasa Jawa seperti buku pelajaran, dengan terjemahan kecil di dalam kurung.<br/>'
            '3. Sediakan <b>Kamus Cilik</b> di dekat anak. Boleh dilihat saat mengerjakan, makin lama makin jarang.<br/>'
            '4. Ucapkan kalimatnya keras-keras. Unggah-ungguh dilatih dengan berbicara, bukan hanya menulis.',
         M + 14, y - 32, CW - 28, st)
    y -= bh + 12
    para(c, '<i>Ragam bahasa: Jawa baku Surakarta/Yogyakarta seperti di buku pelajaran Bahasa Jawa Jawa Tengah. Tingkatan memakai istilah ngoko lugu, '
            'ngoko alus, krama lugu, dan krama alus. Pasangan kata dicek ke kamus Horne (1974) dan buku ajar TUFS (2017). Pelengkap seri Aksara Jawa 1 dan 2 '
            'di deswara.id/worksheet.</i>', M, y, CW, sty(9.8, 12.8, color=MUTED))
    footer(c, 'Sampul')


# ================================================================ main
def make(path_, pages, title):
    c = canvas.Canvas(path_, pagesize=A4)
    c.setAuthor('deswara.id'); c.setTitle(title)
    for p in pages:
        p(c); c.showPage()
    c.save()


if __name__ == '__main__':
    cek()
    out = sys.argv[1]
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    pages = [build_cover, build_kamus] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [build_kunci]
    make(os.path.join(out, 'Unggah-ungguh-Basa-Jawa-lengkap.pdf'), pages, NAME + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + s['title'].replace(' ', '-').replace('?', '')
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + NAME + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [build_kunci], 'Kunci dan Panduan - ' + NAME + ' - deswara.id')
    make(os.path.join(out, 'Kamus-Cilik.pdf'), [build_kamus], 'Kamus Cilik - ' + NAME + ' - deswara.id')
    print('ok')
