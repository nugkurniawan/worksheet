# -*- coding: utf-8 -*-
# Cek ulang kunci numerasi dengan perhitungan. Jalankan: python3 cek_jawaban.py
import os, sys, math, re, itertools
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

# M1
assert 2**5 * 2**3 // 2**4 == 16; chk('M1', 1, '16')
assert 72 == 36 * 2; chk('M1', 2, '6√2')
assert abs(4.5e-4 - 0.00045) < 1e-15; chk('M1', 3, '4,5 × 10−4')
assert (-3)**2 - 3**2 == 0; chk('M1', 4, '0')
assert sorted([Fr(-1, 2), Fr(-3, 4), Fr(7, 10), Fr(2, 3)]) == [Fr(-3, 4), Fr(-1, 2), Fr(2, 3), Fr(7, 10)]; chk('M1', 5, '−3/4;  −0,5;  2/3;  0,7')
assert Fr(15, 10) * 10**8 / (3 * 10**5) == 500; chk('M1', 6, '500 detik')
chk_set('M1', 7, [0, 1, 4])  # √2, π, √5 irasional; √16 = 4, 0,333.. = 1/3
assert Fr(2, 10**6) / Fr(1, 10**7) == 20 and Fr(1, 10**7) != Fr(1, 10**6) and 1000 * Fr(1, 10**7) == Fr(1, 10**4)
chk_tf('M1', 8, [True, False, False, True])
assert 16 * 3 == 48; chk('M1', 9, '16√3 cm')   # sisi 4√3, keliling 16√3
assert -4 + 11 - 9 == -2; chk('M1', 10, '−2°C')

# M2
assert 6 * 250000 == 1500000 and 1500000 / 100000 == 15; chk('M2', 1, '15 km')
assert 13500 // 3 * 8 == 36000; chk('M2', 2, 'Rp36.000')
assert Fr(12 * 10, 15) == 8; chk('M2', 3, '8 hari')
assert Fr(92000 - 80000, 80000) * 100 == 15; chk('M2', 4, '15%')
assert 2000000 * Fr(6, 100) * Fr(8, 12) == 80000; chk('M2', 5, 'Rp80.000')
assert Fr(30, 12) == Fr(5, 2) and 300 * Fr(5, 2) == 750 and 4 * Fr(5, 2) == 10; chk_set('M2', 6, [0, 1, 4])
a = 250000 * Fr(8, 10) * Fr(9, 10); b = 250000 * Fr(7, 10); assert a == 180000 and b == 175000; chk('M2', 7, 'Toko B lebih murah, selisihnya Rp5.000')
day = Fr(18, 45); wk = 5 * day; assert day == Fr(2, 5) and wk == 2 and wk * 10000 == 20000
chk_tf('M2', 8, [True, True, False, False])
assert (6000000 + 12 * 6000000 // 100) // 12 == 560000; chk('M2', 9, 'Rp560.000')
assert 4500000 / 9 == 500000; chk('M2', 10, '1 : 500.000')

# M3
x = Fr(7)
assert 3 * (2 * x - 4) - (x - 5) == 5 * x - 7; chk('M3', 1, '5x − 7')
assert 4 * 8 - 7 == 2 * 8 + 9; chk('M3', 2, 'x = 8')
for t in range(-5, 6): assert (t + 3) * (t - 5) == t * t - 2 * t - 15
chk('M3', 3, 'x2 − 2x − 15')
assert [v for v in range(1, 20) if 3 * v - 5 < 10] == [1, 2, 3, 4]; chk('M3', 4, '{1, 2, 3, 4}')
xx, yy = 8, 4; assert xx + yy == 12 and xx - yy == 4 and 2 * xx + yy == 20; chk('M3', 5, '20')
sol = [(p_, b_) for p_ in range(0, 20001, 500) for b_ in range(0, 20001, 500) if 2 * p_ + 3 * b_ == 19000 and p_ + 2 * b_ == 12000]
assert sol == [(2000, 5000)]; chk('M3', 6, 'Rp7.000')
l = Fr(54 - 10, 4); assert l == 11 and (l + 5) * l == 176; chk('M3', 7, '176 m²')
ok = [k for k in range(0, 20) if 50000 - 4500 * k >= 10000]; assert max(ok) == 8 and 9 not in ok
chk_set('M3', 8, [0, 1, 3])
T = lambda k: 7000 + 4000 * k
assert T(5) == 27000 and (43000 - 7000) / 4000 == 9 and T(10) != 2 * T(5)
chk_tf('M3', 9, [True, True, False, False])
r = [r for r in range(1, 60) if 3 * r + 12 == 2 * (r + 12)]; assert r == [12]; chk('M3', 10, '12 tahun')

# M4
f = lambda v: 3 * v - 5; assert f(-2) == -11; chk('M4', 1, '−11')
def is_func(rel, dom={1, 2, 3}):
    ks = [k for k, _ in rel]; return sorted(ks) == sorted(dom)
rels = [[(1, 'a'), (1, 'b'), (2, 'c')], [(1, 'a'), (2, 'b'), (3, 'a')], [(1, 'a'), (2, 'a'), (2, 'b')], [(1, 'b'), (3, 'c'), (1, 'c')]]
assert [is_func(rr) for rr in rels] == [False, True, False, False]; chk('M4', 2, '{(1, a), (2, b), (3, a)}')
assert 5 + 19 * 4 == 81; chk('M4', 3, '81')
assert Fr(11 - 3, 6 - 2) == 2; chk('M4', 4, '2')
aa = Fr(11 - 5, 2); bb = 5 - aa; assert aa == 3 and bb == 2 and aa * 5 + bb == 17; chk('M4', 5, '17')
tab = {0: 15000, 10: 35000, 20: 55000, 30: 75000}; g = lambda v: 2000 * v + 15000
assert all(g(k) == v for k, v in tab.items()); chk('M4', 6, 'f(x) = 2.000x + 15.000')
assert g(0) == 15000 and g(25) == 65000 and g(1) - g(0) != 20000 and g(40) == 95000
chk_tf('M4', 7, [True, True, False, True])
kursi = lambda m: 4 * m + 2; assert [kursi(1), kursi(2), kursi(3)] == [6, 10, 14] and kursi(15) == 62; chk('M4', 8, '62')
U = lambda k: 2 * 3**(k - 1); assert U(5) == 162 and U(6) == 486 and sum(U(k) for k in range(1, 5)) == 80
chk_set('M4', 9, [0, 1, 3])
m = Fr(0 - 4, 2 - 0); assert m == -2 and q('M4', 10)['fig'][1:] == ((0, 4), (2, 0)); chk('M4', 10, 'y = −2x + 4')

# M5
assert math.isqrt(9**2 + 12**2) == 15 and 15**2 == 225; chk('M5', 1, '15 cm')
xs = Fr(180 - 30, 3); assert xs == 50 and max(2 * xs + 15, xs + 15) == 115; chk('M5', 2, '115°')
assert Fr(22, 7) * 7 * 7 == 154; chk('M5', 3, '154 cm²')
chk('M5', 4, '(3, 2)')
assert Fr(22, 7) * 49 * 10 == 1540; chk('M5', 5, '1.540 cm³')
assert 13**2 - 5**2 == 144; chk('M5', 6, '12 m')
assert Fr(6) * Fr(15, 10) / 2 == Fr(9, 2); chk('M5', 7, '4,5 m')
pi = Fr(314, 100)
assert pi * 25 * 14 == 1099 and 2 * pi * 5 * 14 == Fr(4396, 10) and pi * 100 * 14 == 4396 and pi * 25 == Fr(785, 10)
chk_set('M5', 8, [0, 1, 2])
P7 = Fr(22, 7); assert 21**2 + 28**2 == 35**2
vk = Fr(1, 3) * P7 * 441 * 28; assert vk == 12936 and P7 * 441 * 28 == 38808 and P7 * 441 == 1386
chk_tf('M5', 9, [True, False, False, True])
assert (1 + 3, 2 - 4) == (4, -2); chk('M5', 10, '(4, −2)')

# M6
d = [7, 8, 6, 9, 8, 10, 8]; assert Fr(sum(d), len(d)) == 8; chk('M6', 1, '8')
d = sorted([5, 9, 3, 7, 6, 8]); assert Fr(d[2] + d[3], 2) == Fr(13, 2); chk('M6', 2, '6,5')
d = [70, 80, 75, 80, 90, 70, 80, 85]; assert max(set(d), key=d.count) == 80 and d.count(80) == 3; chk('M6', 3, '80')
assert Fr(len([v for v in range(1, 7) if v in (2, 3, 5)]), 6) == Fr(1, 2); chk('M6', 4, '1/2')
assert Fr(5, 4 + 5 + 3) == Fr(5, 12); chk('M6', 5, '5/12')
bar = dict(S['M6']['B_intro'][2]); assert sum(bar.values()) == 40
assert Fr(bar['Bulu tangkis'], 40) * 100 == 25; chk('M6', 6, '25%')
assert max(bar, key=bar.get) == 'Sepak bola' and bar['Voli'] + bar['Basket'] != bar['Sepak bola'] + bar['Renang']
assert Fr(bar['Renang'], 40) == Fr(1, 10) and Fr(bar['Sepak bola'], 40) * 360 == 108
chk_tf('M6', 7, [True, False, True, True])
assert 5 * 80 == 400 and Fr(400 + 92, 6) == 82; chk_set('M6', 8, [0, 1, 3])
assert Fr(50 - 22, 50) == Fr(56, 100); chk('M6', 9, '0,56')
pairs = [(i, j) for i in range(1, 7) for j in range(1, 7)]; assert Fr(sum(i + j == 7 for i, j in pairs), 36) == Fr(1, 6); chk('M6', 10, '1/6')

# B1 (tabel pH)
ph = {r[0]: float(r[1].replace(',', '.')) for r in S['B1']['B_table']['rows']}
asam = [k for k, v in ph.items() if v < 5.6]; assert asam == ['Selasa', 'Kamis', 'Jumat']; chk_set('B1', 6, [1, 3, 4])
assert min(ph, key=ph.get) == 'Kamis'; chk('B1', 7, 'Kamis')
assert ph['Senin'] > ph['Rabu'] and len(asam) == 3 and ph['Rabu'] >= 5.6
chk_tf('B1', 8, [False, True, False, True])

# kunci literasi lain: pastikan ada jawaban dan opsi unik
for s in SHEETS:
    for i, x in enumerate(s['A'] + s['B']):
        if x['t'] in ('mc', 'mcm'):
            ps = [plain(o) for o in x['opts']]; assert len(set(ps)) == len(ps), (s['code'], i + 1)
        assert x['why']
    assert len(s['A']) == 5 and len(s['B']) == 5, s['code']

# sebaran kunci PG tunggal
from collections import Counter
print('sebaran kunci PG:', dict(sorted(Counter('ABCDE'[x['ans']] for s in SHEETS for x in s['A'] + s['B'] if x['t'] == 'mc').items())))
print(n, 'pemeriksaan kunci lolos')
