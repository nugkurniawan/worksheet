# -*- coding: utf-8 -*-
# Cek ulang kunci paket 2 dengan perhitungan. Jalankan: python3 cek_jawaban.py
import os, sys, re
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SHEETS

S = {s['code']: s for s in SHEETS}
n = 0
def q(code, no): return (S[code]['A'] + S[code]['B'])[no - 1]
def plain(o):
    if isinstance(o, tuple): return f'{o[1]}/{o[2]}'
    return re.sub('<[^>]+>', '', o)
def chk(code, no, expect):
    global n
    x = q(code, no); assert x['t'] == 'mc'
    got = plain(x['opts'][x['ans']])
    assert got == expect, (code, no, got, expect)
    assert [plain(o) for o in x['opts']].count(expect) == 1, (code, no, 'opsi ganda')
    n += 1
def chk_set(code, no, truth):
    global n
    x = q(code, no); assert x['t'] == 'mcm' and len(truth) == len(x['opts'])
    assert sorted(x['ans']) == [i for i, t in enumerate(truth) if t], (code, no); n += 1
def chk_tf(code, no, vals):
    global n
    assert [r[1] for r in q(code, no)['rows']] == vals, (code, no); n += 1
R = lambda v: str(v).replace('-', '−')

# N7 bilangan bulat
chk('N7', 1, R(-8 + 15)); chk('N7', 2, R(6 - (-9))); chk('N7', 3, R(-4 * 7))
pts = dict(q('N7', 4)['fig'][3]); assert pts['Q'] == -3 and list(pts.values()).count(-3) == 1; chk('N7', 4, 'titik Q')
chk('N7', 5, ', '.join(R(v) for v in sorted([3, -7, 0, -2, 5])))
chk('N7', 6, R(-3 + 11) + '°C')
assert -120 + 45 - 70 == -145; chk('N7', 7, '145 m di bawah permukaan laut')
t = {'P': -12, 'Q': 3, 'R': -5, 'S': -8}
chk_tf('N7', 8, [min(t, key=t.get) == 'P', t['R'] < t['S'], t['Q'] - t['R'] == 8, t['S'] + 10 == -18])
chk('N7', 9, str(12 * 4 + 5 * (-2) + 3 * 0))
chk_set('N7', 10, [v < 0 for v in [-5 + 9, 3 - 10, -6 * -2, -20 // 4, -1 - (-1)]])

# N8 pecahan
chk('N8', 1, '5/6'); assert Fr(1, 2) + Fr(1, 3) == Fr(5, 6)
assert Fr(3, 4) - Fr(1, 6) == Fr(7, 12); chk('N8', 2, '7/12')
assert Fr(2, 3) * Fr(3, 5) == Fr(2, 5); chk('N8', 3, '2/5')
assert Fr(3, 4) / Fr(1, 2) == Fr(3, 2); chk('N8', 4, '3/2')
assert Fr('4.5') - Fr('1.75') == Fr('2.75'); chk('N8', 5, '2,75')
assert 2 - 2 * Fr(3, 4) == Fr(1, 2); chk('N8', 6, '1/2 kg')
assert 6 / Fr(3, 4) == 8; chk('N8', 7, '8 potong')
sisa = Fr(3, 2) - Fr(1, 4) - Fr(1, 2)
chk_set('N8', 8, [sisa == Fr(3, 4), sisa == Fr('0.75'), Fr(1, 4) + Fr(1, 2) == 1, Fr(1, 2) == 2 * Fr(1, 4), sisa > 1])
j, cb = Fr(2, 5) * 600, Fr(1, 4) * 600; k = 600 - j - cb
chk_tf('N8', 9, [j == 240, k / 600 == Fr(7, 20), cb > k, k == 200])
assert 100000 - (Fr(5, 2) * 16000 + Fr(1, 4) * 80000) == 40000; chk('N8', 10, 'Rp40.000')

# N9 perbandingan & skala
chk('N9', 1, '2 : 3'); assert Fr(12, 18) == Fr(2, 3)
assert 4 * 100000 == 4 * 100000 and 4 * 100000 / 100000 == 4; chk('N9', 2, '4 km')
assert 15 * 100000 / 5 == 300000; chk('N9', 3, '1 : 300.000')
assert Fr(3, 8) * 32 == 12; chk('N9', 4, '12 anak')
assert 4 * 100 == 400; chk('N9', 5, '4 m')
assert Fr(2, 4) * 14 == 7; chk('N9', 6, '7 gelas')
assert (6 + 4) * 300000 / 100000 == 30; chk('N9', 7, '30 km')
u = 84000 // 7; ra = 4 * u
chk_tf('N9', 8, [ra == 48000, 84000 - ra == 36000, 84000 + ra == 140000, False])
assert 60 * 100000 / 1000000 == 6 and 60 * 100000 / 2000000 == 3; chk('N9', 9, 'Jarak pada peta P 6 cm dan pada peta Q 3 cm')
u = 18 // 3; ay = 5 * u; tot = ay + 18
chk_set('N9', 10, [ay == 30, tot == 48, ay - 18 == 2, Fr(18, tot) == Fr(3, 8), Fr(ay, tot) == Fr(3, 5)])

# N10 kecepatan, waktu, debit
chk('N10', 1, f'{60 * 3} km'); assert Fr(150) / Fr(5, 2) == 60; chk('N10', 2, '60 km/jam')
chk('N10', 3, str(2 * 60 + 15)); assert Fr(18, 12) == Fr(3, 2); chk('N10', 4, '1 jam 30 menit')
chk('N10', 5, f'{30 // 5} liter/menit')
menit = (11 * 60 + 15) - (7 * 60 + 45); assert Fr(280 * 60, menit) == 80; chk('N10', 6, '80 km/jam')
assert 36 / (10 + 8) == 2; chk('N10', 7, '10.00')
dur = (9 * 60) - (6 * 60 + 30); v = Fr(150 * 60, dur)
t75 = 6 * 60 + 30 + 150 * 60 // 75
chk_tf('N10', 8, [dur == 150, v == 50, t75 == 8 * 60 + 30, v * Fr(1, 2) == 50])
assert 15 * 60 + 50 + 120 // 8 == 16 * 60 + 5; chk('N10', 9, '16.05')
mpm = Fr(1200, 20)
chk_set('N10', 10, [mpm == 60, mpm * 60 / 1000 == Fr('3.6'), mpm * 10 == 600, 6 * 60 + 50 + 20 == 7 * 60 + 20, Fr('1.2') * 1000 == 120])

# N11 lingkaran & sudut (pi = 22/7)
PI = Fr(22, 7)
chk('N11', 1, '14 cm'); assert PI * 14 == 44; chk('N11', 2, '44 cm')
assert PI * 7 * 7 == 154; chk('N11', 3, '154 cm²')
assert q('N11', 4)['fig'] == ('clock', 3, 0); chk('N11', 4, f'{3 * 30}°')
chk('N11', 5, 'tumpul'); assert 90 < 120 < 180
assert PI * 28 / 4 == 22; chk('N11', 6, '22 pohon')
assert 2 * PI * 35 * 100 / 100 == 220; chk('N11', 7, '220 m')
ang = lambda h: min(h * 30, 360 - h * 30)
chk_tf('N11', 8, [ang(6) == 180, ang(2) == 60, ang(4) < 90, 15 * 6 == 180])
assert PI * 70 * 70 / 2 == 7700; chk('N11', 9, '7.700 cm²')
kP, lP, kQ, lQ = 2 * PI * 7, PI * 49, PI * 28, PI * 14 * 14
chk_set('N11', 10, [kP == 44, kQ == 2 * kP, lQ == 2 * lP, lQ == 616, 2 * 7 == 7])

# N12 data
d = [7, 8, 6, 9, 10]; chk('N12', 1, str(Fr(sum(d), len(d))))
d = [36, 37, 38, 37, 39, 37, 38, 36]; mo = Counter(d).most_common(2); assert mo[0][1] > mo[1][1]; chk('N12', 2, str(mo[0][0]))
d = sorted([4, 9, 6, 8, 3, 7, 5]); chk('N12', 3, str(d[len(d) // 2]))
H = dict(q('N12', 4)['fig'][1]); assert sum(H.values()) == 100
chk('N12', 4, f"{H['Olahraga'] * 40 // 100} siswa"); chk('N12', 5, f"{(H['Membaca'] - H['Menggambar']) * 40 // 100} siswa")
E = dict(S['N12']['B_intro'][2]); days = list(E)
chk('N12', 6, max(E, key=E.get))
naik = {f'{a} ke {b}': E[b] - E[a] for a, b in zip(days, days[1:])}; chk('N12', 7, max(naik, key=naik.get))
assert sum(E.values()) == 210; chk('N12', 8, f'{sum(E.values()) // 5} gelas')
chk_tf('N12', 9, [E['Kamis'] == 2 * E['Senin'], sum(E.values()) == 210, E['Rabu'] > E['Selasa'], E['Jumat'] > E['Rabu']])
chk('N12', 10, str(6 * 82 - 5 * 80))

# L7 hitungan dari label & poster
chk('L7', 2, f'{4 * 130} kkal')
chk('L7', 6, 'Rp' + f'{2 * 25000 + 2 * 15000:,}'.replace(',', '.'))
chk('L7', 8, 'Rp' + f'{(30 * 12000 + 2 * 20000) * 9 // 10:,}'.replace(',', '.'))
chk_tf('L7', 9, [True, 25000 == 20000, False, 15000 - 12000 == 3000])

# sebaran kunci PG dan bentuk soal
cnt = Counter(); kinds = Counter()
for s in SHEETS:
    assert len(s['A']) == 5 and len(s['B']) == 5, s['code']
    for x in s['A'] + s['B']:
        kinds[x['t']] += 1
        if x['t'] == 'mc':
            cnt['ABCD'[x['ans']]] += 1; assert len(x['opts']) == 4, (s['code'], x['q'][:30])
            assert len(set(plain(o) for o in x['opts'])) == 4
        if x['t'] == 'mcm': assert 2 <= len(x['ans']) < len(x['opts'])
        if x['t'] == 'tf': v = [r[1] for r in x['rows']]; assert True in v and False in v
print(f'{n} pemeriksaan hitungan lolos. Sebaran kunci PG: {dict(sorted(cnt.items()))}. Bentuk soal: {dict(kinds)}')
