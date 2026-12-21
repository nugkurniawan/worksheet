# -*- coding: utf-8 -*-
# Cek ulang kunci paket 2 dengan perhitungan. Jalankan: python3 cek_jawaban.py
import os, sys, math, re
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import SHEETS

S = {s['code']: s for s in SHEETS}
n = 0
def q(code, no):
    s = S[code]; return (s['A'] + s['B'])[no - 1]
def opt(code, no):
    x = q(code, no); return x['opts'][x['ans']]
def plain(o):
    if isinstance(o, tuple): return f'{o[1]}/{o[2]}'
    return re.sub('<[^>]+>', '', o)
def chk(code, no, expect):
    global n
    got = plain(opt(code, no))
    assert got == expect, (code, no, got, expect); n += 1
def chk_set(code, no, idx):
    global n
    assert sorted(q(code, no)['ans']) == sorted(idx), (code, no); n += 1
def chk_tf(code, no, vals):
    global n
    assert [r[1] for r in q(code, no)['rows']] == vals, (code, no); n += 1
def chk_set_txt(code, no, texts):
    global n
    x = q(code, no); got = sorted(plain(x['opts'][i]) for i in x['ans'])
    assert got == sorted(texts), (code, no, got); n += 1
def lcm(*a):
    r = 1
    for v in a: r = r * v // math.gcd(r, v)
    return r
def isprime(v): return v > 1 and all(v % d for d in range(2, int(v ** 0.5) + 1))

# M7
assert 2**3 * 3**2 * 5 == 360 and 2**2 * 3**2 * 10 == 360 and 2**3 * 3 * 15 == 360 and 2**4 * 3 * 5 == 240
assert not isprime(10) and not isprime(15); chk('M7', 1, '23 × 32 × 5')
v = Fr(5, 2) + Fr(7, 4) - Fr(5, 8); assert v == Fr(29, 8) == 3 + Fr(5, 8); chk('M7', 2, '3⅝')
assert Fr(1, 4**2) * 8**0 == Fr(1, 16); chk('M7', 3, '1/16')
assert abs(6 / math.sqrt(3) - 2 * math.sqrt(3)) < 1e-12; chk('M7', 4, '2√3')
ex = 49.8 * 20.3 / 9.9; assert 100 < ex < 103 and 50 * 20 / 10 == 100; chk('M7', 5, '100')
assert lcm(12, 18, 30) == 180; chk('M7', 6, '19.03')
g = math.gcd(math.gcd(48, 36), 60); assert g == 12 and 48 // g == 4 and 36 // g == 3 and 60 // g == 5
chk_set_txt('M7', 7, ['Banyak paket paling banyak 12', 'Setiap paket berisi 4 buku', 'Setiap paket berisi 5 penghapus'])
items = [68900, 38750, 29200, 17800]; tot = sum(items)
assert sum(round(i / 1000) * 1000 for i in items) == 155000 and tot == 154650 and tot > 150000 and 150000 - (tot - 17800) == 13150
chk_tf('M7', 8, [True, False, True, True])
assert abs(math.sqrt(50) * math.sqrt(18) - 30) < 1e-9; chk('M7', 9, '30 m²')
assert 28 * 4 + 8 * -2 + (40 - 28 - 8) * -1 == 92; chk('M7', 10, '92')

# M8
assert Fr(3, 10) * 400000 == 120000; chk('M8', 1, 'Rp120.000')
assert Fr(180) / Fr(5, 2) == 72; chk('M8', 2, '72 km/jam')
assert Fr(240, 8) / 60 == Fr(1, 2); chk('M8', 3, '0,5 liter/detik')
assert Fr(52000 - 40000, 40000) * 100 == 30; chk('M8', 4, '30%')
assert Fr(27 - 12, 8 - 3) == 3; chk('M8', 5, '3 cm per hari')
u = 30 // 6; assert (u, 2 * u, 3 * u) == (5, 10, 15) and 3 * u == u + 2 * u and 2 * u != 3 * u
chk_set_txt('M8', 6, ['Semen yang diperlukan 5 ember', 'Pasir yang diperlukan 10 ember', 'Banyak kerikil sama dengan banyak semen dan pasir'])
assert Fr(135, 90) == Fr(3, 2); chk('M8', 7, '08.30')
assert (4600 - 4000) / 5 == 120 and Fr(600, 4000) == Fr(15, 100) and 4600 + 2 * 120 == 4840
chk_tf('M8', 8, [True, True, False, False])
assert 1200 / (25 - 5) == 60; chk('M8', 9, '60 menit')
assert 450 / (18 + 12) == 15; chk('M8', 10, '15 menit')

# M9
for a in range(-3, 4):
    for b in range(-3, 4): assert 5 * a - 3 * b + 2 * a + 7 * b - a == 6 * a + 4 * b
chk('M9', 1, '6a + 4b')
for x in range(-4, 5): assert 12 * x * x - 18 * x == 6 * x * (2 * x - 3)
chk('M9', 2, '6x(2x − 3)')
p_, q_ = -2, 3; assert 2 * p_**2 - 3 * p_ * q_ == 26; chk('M9', 3, '26')
assert [x for x in range(-10, 11) if -3 * x + 4 >= 19] == list(range(-10, -4)); chk('M9', 4, 'x ≤ −5')
for x in range(-4, 5): assert (2 * x + 5) * (2 * x - 5) == 4 * x * x - 25
chk('M9', 5, '4x2 − 25')
x = [x for x in range(0, 30) if 2 * (2 * x + 3) + (x + 4) == 45]; assert x == [7] and 2 * 7 + 3 == 17; chk('M9', 6, '17 cm')
ok = [k for k in range(0, 30) if 70 + 45 * k <= 800]; assert max(ok) == 16 and 70 + 45 * 16 == 790 and 70 + 45 * 17 == 835
chk_set('M9', 7, [i for i, o in enumerate(q('M9', 7)['opts']) if o in ('70 + 45n ≤ 800', 'Paling banyak 16 kotak dapat diangkut sekali jalan', 'Berat petugas dan 16 kotak adalah 790 kg')])
assert q('M9', 7)['ans'] == [0, 2, 4]
assert 4 * (4 + 6) == 40 and (52 - 12) / 4 == 10; chk_tf('M9', 8, [True, True, False, False])
b = [b for b in range(0, 30001, 500) if 5 * b + 2 * (b + 1500) == 24000]; assert b == [3000]; chk('M9', 9, 'Rp4.500')
assert [t for t in range(0, 20) if 15000 + 5000 * t < 8000 * t] == list(range(6, 20)) and 15000 + 5000 * 5 == 8000 * 5
chk('M9', 10, 'lebih dari 5 jam')

# M10
assert sorted({2 * x + 3 for x in (-1, 0, 1, 2)}) == [1, 3, 5, 7]; chk('M10', 1, '{1, 3, 5, 7}')
chk('M10', 2, 'y = 3x + 5')
assert sum(3 + 4 * i for i in range(10)) == 210 and 3 + 9 * 4 == 39; chk('M10', 3, '210')
assert Fr(-2, 4) == Fr(-1, 2); chk('M10', 4, '−½')
assert 2 * 3 - 6 == 0; chk('M10', 5, '(3, 0)')
data = dict(S['M10']['B_intro'][2]); hrs = {'07.00': 0, '07.30': 0.5, '08.00': 1, '08.30': 1.5, '09.00': 2}
assert data['08.00'] == data['08.30']; chk('M10', 6, '30 menit')
sp = [(data[b] - data[a]) / (hrs[b] - hrs[a]) for a, b in zip(list(hrs)[:-1], list(hrs)[1:])]
assert (data['08.00'] - data['07.00']) / 1 == 40 and max(sp) == sp[-1] == 60 and data['09.00'] == 70 and 70 / 2 == 35
chk_tf('M10', 7, [True, True, False, True])
assert sum(5000 + 2000 * i for i in range(12)) == 192000 and 5000 + 11 * 2000 == 27000; chk('M10', 8, 'Rp192.000')
A = lambda d: 50000 + 25000 * d; B = lambda d: 40000 * d
assert B(2) < A(2) and A(5) < B(5) and A(3) != B(3) and B(4) == 160000
chk_set_txt('M10', 9, ['Biaya di toko A dapat ditulis 50.000 + 25.000n', 'Sewa 2 hari lebih murah di toko B', 'Sewa 5 hari lebih murah di toko A'])
assert 3 * 1 - 1 == 2 and 3 * 3 - 1 == 8; chk('M10', 10, 'y = 3x − 1')

# M11
xs = [x for x in range(0, 60) if 2 * x + 3 * x + 10 + x + 20 == 180]; assert xs == [25] and max(50, 85, 45) == 85; chk('M11', 1, '85°')
assert 2 * 35 + 15 == 3 * 35 - 20 == 85; chk('M11', 2, '35')
a = Fr(270, 4); assert a == 3 * (90 - a) and 180 - a == Fr(225, 2); chk('M11', 3, '112,5°')
assert 6 * Fr(10, 4) == 15; chk('M11', 4, '15 cm')
chk('M11', 5, '1 persegi dan 4 segitiga')
assert 180 - 70 - 45 == 65; chk('M11', 6, '65°')
assert math.isqrt(16**2 + 30**2) ** 2 == 16**2 + 30**2 == 34**2; chk('M11', 7, '34 km')
assert 1.5**2 + 2**2 == 2.5**2 and Fr(1, 2) * 3 * 2 == 3 and 3 * 4 == 12 and 2 * 2.5 * 4 == 20
chk_tf('M11', 8, [True, False, True, False])
assert Fr(1, 3) * 144 * 8 == 384 and 144 * 8 == 1152; chk('M11', 9, '384 cm³')
assert 4 * 50 == 200 and Fr(90, 50) == Fr(9, 5) and 240 * 50**2 == 600000 and 600000 / 10000 == 60 and 240 * 50 / 10000 == 1.2
chk_set_txt('M11', 10, ['Pintu yang tingginya 4 cm pada model tingginya 2 m sebenarnya', 'Pintu yang lebarnya 90 cm sebenarnya lebarnya 1,8 cm pada model', 'Lantai model seluas 240 cm² luas sebenarnya 60 m²'])

# M12
d = [12, 7, 15, 9, 20, 11]; assert max(d) - min(d) == 13; chk('M12', 1, '13')
import itertools
assert Fr(sum(1 for t in itertools.product('AG', repeat=3) if t.count('A') == 2), 8) == Fr(3, 8); chk('M12', 2, '3/8')
assert round(1 - 0.35, 10) == 0.65; chk('M12', 3, '0,65')
assert Fr(2, 6) * 120 == 40; chk('M12', 4, '40')
f = {6: 3, 7: 5, 8: 8, 9: 4}; assert sum(f.values()) == 20 and Fr(sum(k * v for k, v in f.items()), 20) == Fr(765, 100); chk('M12', 5, '7,65')
pie = dict(S['M12']['B_intro'][2]); assert sum(pie.values()) == 100
assert 240 * pie['Bersepeda'] // 100 == 60; chk('M12', 6, '60 siswa')
assert 240 * pie['Diantar motor'] // 100 == 84 and pie['Angkutan umum'] + pie['Diantar mobil'] == pie['Jalan kaki'] and 360 * pie['Jalan kaki'] // 100 == 72 and pie['Diantar mobil'] == 5
chk_tf('M12', 7, [True, True, False, True])
tot = 30 * 78 + 20 * 83; assert 30 * 78 == 2340 and tot == 4000 and tot / 50 == 80 and abs(80 - 78) < abs(83 - 80)
chk_set_txt('M12', 8, ['Jumlah nilai kelas 9A adalah 2.340', 'Rata-rata gabungan kedua kelas 80', 'Jumlah nilai seluruh siswa 4.000'])
assert Fr(len([k for k in range(1, 21) if k % 4 == 0 or k % 6 == 0]), 20) == Fr(7, 20); chk('M12', 9, '7/20')
sz = [37] * 2 + [38] * 4 + [39] * 5 + [40] * 3 + [41]; assert len(sz) == 15 and sorted(sz)[7] == 39; chk('M12', 10, '39')

# Literasi: cek jawaban teks tertentu dan isi bacaan
chk('B5', 6, 'Pulau C')
rows = S['B5']['B_table']['rows']; pct = [int(r[3][:-1]) for r in rows]; wk = [int(r[2].split()[0]) for r in rows]
assert max(pct) == 70 and sorted(zip(wk, pct)) == sorted(zip(wk, pct), key=lambda t: t[1])
chk('B7', 7, 'Bazar sabun dan kerajinan')
import datetime; assert datetime.date(2027, 1, 30).weekday() == 5  # Sabtu
assert len(S['B8']['B_text'][1]) == 3 and all(b.count('<br/>') == 3 for b in S['B8']['B_text'][1])

# bentuk dan jumlah
cnt = {}
for s in SHEETS:
    assert len(s['A']) == 5 and len(s['B']) == 5, s['code']
    for x in s['A'] + s['B']:
        cnt[x['t']] = cnt.get(x['t'], 0) + 1
        if x['t'] == 'mcm': assert 1 <= len(x['ans']) < len(x['opts'])
assert sum(cnt.values()) == 100
from collections import Counter
print('Lolos', n, 'cek. Bentuk soal:', cnt, 'Kunci PG:', dict(Counter('ABCD'[x['ans']] for s in SHEETS for x in s['A'] + s['B'] if x['t'] == 'mc')))
