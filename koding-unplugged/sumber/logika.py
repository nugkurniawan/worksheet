# -*- coding: utf-8 -*-
# Seri 4 deswara.id/worksheet: logika dan pemeriksaan kunci jawaban.
# Semua kunci di lembar dihitung dari sini, lalu dicek dengan assert.
from collections import deque
from itertools import product

D = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}

def jalan(start, prog, batu=(), cols=6, rows=6):
    """jalankan program panah; kembalikan daftar sel, atau None jika menabrak/keluar"""
    x, y = start; path = [(x, y)]
    for t in prog:
        dx, dy = D[t]; x, y = x + dx, y + dy
        if not (0 <= x < cols and 0 <= y < rows) or (x, y) in batu: return None
        path.append((x, y))
    return path

def bfs(start, goal, batu, cols=6, rows=6):
    q = deque([(start, '')]); seen = {start}
    while q:
        p, s = q.popleft()
        if p == goal: return s
        for k, (dx, dy) in D.items():
            n = (p[0] + dx, p[1] + dy)
            if 0 <= n[0] < cols and 0 <= n[1] < rows and n not in batu and n not in seen:
                seen.add(n); q.append((n, s + k))

def ulang(n, isi): return isi * n

def rle(row):
    out = []; i = 0
    while i < len(row):
        j = i
        while j < len(row) and row[j] == row[i]: j += 1
        out.append(f'{j - i}{row[i]}'); i = j
    return ' '.join(out)

def unrle(code):
    s = ''
    for part in code.split():
        s += part[-1] * int(part[:-1])
    return s

def biner(n, bits=4): return format(n, f'0{bits}b')

def dijkstra(edges, a, b):
    import heapq
    g = {}
    for (u, v, w) in edges: g.setdefault(u, []).append((v, w)); g.setdefault(v, []).append((u, w))
    best = {a: (0, [a])}; h = [(0, a, [a])]; done = set(); routes = []
    dist = {a: 0}
    while h:
        d, u, p = heapq.heappop(h)
        if u in done: continue
        done.add(u)
        if u == b: return d, p
        for v, w in g[u]:
            if v not in done and d + w < dist.get(v, 1e9):
                dist[v] = d + w; heapq.heappush(h, (d + w, v, p + [v]))

def all_routes(edges, a, b):
    g = {}
    for (u, v, w) in edges: g.setdefault(u, []).append((v, w)); g.setdefault(v, []).append((u, w))
    out = []
    def go(u, p, d):
        if u == b: out.append((d, p)); return
        for v, w in g[u]:
            if v not in p: go(v, p + [v], d + w)
    go(a, [a], 0)
    return sorted(out)

# ------------------------------------------------------------ K2 pola
K2_SEQ1 = 3; K2_SEQ1_N = [K2_SEQ1 + 4 * i for i in range(6)]          # 3 7 11 15 19 23
K2_SEQ2 = [2 * 2 ** i for i in range(6)]                                # 2 4 8 16 32 64
K2_GRID = [[(c - r) % 3 == 0 for c in range(7)] for r in range(5)]     # baris terakhir diisi anak
def geser(s, k): return ''.join(chr((ord(ch) - 65 + k) % 26 + 65) for ch in s)
K2_SANDI_ENC = ('KODE', geser('KODE', 2))
K2_SANDI_DEC = (geser('BERHASIL', 2), 'BERHASIL')
K2_TANGGA = [n * (n + 1) // 2 for n in range(1, 6)]                     # 1 3 6 10 15

# ------------------------------------------------------------ K3 abstraksi (jaringan jalan)
K3_NODES = {'Rumah': (0, 1), 'Pasar': (1.1, 2), 'Masjid': (1.1, 0), 'Balai desa': (2.3, 0.3), 'Sekolah': (2.9, 1.7)}
K3_EDGES = [('Rumah', 'Pasar', 3), ('Rumah', 'Masjid', 2), ('Pasar', 'Sekolah', 4), ('Masjid', 'Balai desa', 2),
            ('Balai desa', 'Sekolah', 2), ('Masjid', 'Pasar', 2), ('Pasar', 'Balai desa', 3)]

# ------------------------------------------------------------ K4 robot
K4G1 = dict(start=(0, 5), batu={(1, 4), (2, 5), (4, 2), (1, 1), (5, 4), (4, 0)},
            prog='UURRRUUL', labels={'A': (2, 1), 'B': (3, 1), 'C': (2, 0), 'D': (4, 3)})
K4G2 = dict(start=(0, 0), kunci=(4, 1), pintu=(5, 5),
            batu={(2, 0), (2, 1), (1, 3), (2, 3), (3, 3), (5, 2), (4, 0)})

# ------------------------------------------------------------ K5 perulangan
K5G = dict(start=(0, 5), prog=ulang(3, 'RU'), labels={'A': (2, 2), 'B': (3, 2), 'C': (3, 3)})

# ------------------------------------------------------------ K6 jika-maka
K6_ANGKA = [72, 18, 35, 50, 91, 44, 27]
def sortir(n):
    if n > 50: return 'A'
    return 'B' if n % 2 == 0 else 'C'
K6_NILAI = [('Ani', 80), ('Budi', 74), ('Citra', 75), ('Dodi', 90), ('Eka', 60)]
K6_KOLAM = [('Fikri', 132, 10), ('Gita', 145, 11), ('Hana', 128, 12), ('Indra', 138, 9)]
def boleh(t, u): return t < 140 and u < 12

# ------------------------------------------------------------ K7 debugging
K7G = dict(start=(0, 5), bintang=(4, 1), batu={(3, 3), (1, 4), (5, 5), (0, 2), (5, 1), (4, 3)},
           prog_benar='RRUUUURR', prog_bug='RRUURURR')

# ------------------------------------------------------------ K8 piksel
K8_HATI = ['PPPPPPPPPP', 'PMMMPPMMMP', 'MMPMMMMMMM', 'MMMMMMMMMM', 'MMMMMMMMMM',
           'PMMMMMMMMP', 'PPMMMMMMPP', 'PPPMMMMPPP', 'PPPPMMPPPP', 'PPPPPPPPPP']
K8_PANAH = ['PPHPP', 'PHHHP', 'HPHPH', 'PPHPP', 'PPHPP']

# ------------------------------------------------------------ K9 biner
K9_KE_BINER = [5, 9, 12, 15]
K9_KE_DES = ['1010', '0111', '1101']
K9_KATA = 'PINTAR'
K9_LAMPU = '1011'

def periksa():
    # K2
    assert K2_SEQ1_N[4:] == [19, 23] and K2_SEQ2[4] == 32
    assert [c for c in range(7) if K2_GRID[4][c]] == [1, 4]
    assert K2_SANDI_ENC[1] == 'MQFG' and K2_SANDI_DEC[0] == 'DGTJCUKN'
    assert K2_TANGGA[3:] == [10, 15]
    # K3
    r = all_routes(K3_EDGES, 'Rumah', 'Sekolah')
    assert r[0] == (6, ['Rumah', 'Masjid', 'Balai desa', 'Sekolah']) and r[1][0] > 6, r[:3]
    # K4
    g = K4G1; p = jalan(g['start'], g['prog'], g['batu'])
    assert p and p[-1] == g['labels']['A']
    for k, v in g['labels'].items(): assert v not in g['batu']
    g = K4G2
    s1 = bfs(g['start'], g['kunci'], g['batu']); s2 = bfs(g['kunci'], g['pintu'], g['batu'])
    assert len(s1) == 7 and len(s2) == 5, (s1, s2)
    assert jalan(g['start'], 'DDRRRUR', g['batu'])[-1] == g['kunci'] and jalan(g['kunci'], 'DDDDR', g['batu'])[-1] == g['pintu']
    # K5
    p = jalan(K5G['start'], K5G['prog'], ()); assert p[-1] == K5G['labels']['B']
    assert ulang(4, ['merah', 'biru', 'biru']).count('biru') == 8
    # K6
    assert [n for n in K6_ANGKA if sortir(n) == 'A'] == [72, 91]
    assert [n for n in K6_ANGKA if sortir(n) == 'B'] == [18, 50, 44]
    assert [n for n in K6_ANGKA if sortir(n) == 'C'] == [35, 27]
    assert [n for n, v in K6_NILAI if v >= 75] == ['Ani', 'Citra', 'Dodi']
    assert [n for n, t, u in K6_KOLAM if boleh(t, u)] == ['Fikri', 'Indra']
    # K7
    g = K7G
    pb = jalan(g['start'], g['prog_benar'], g['batu']); assert pb and pb[-1] == g['bintang']
    pbug = jalan(g['start'], g['prog_bug'], g['batu']); assert pbug is None  # menabrak batu di langkah 5
    fixes = []
    for i in range(len(g['prog_bug'])):
        for t in 'UDLR':
            q = g['prog_bug'][:i] + t + g['prog_bug'][i + 1:]
            pp = jalan(g['start'], q, g['batu'])
            if q != g['prog_bug'] and pp and pp[-1] == g['bintang']: fixes.append((i + 1, t))
    assert fixes == [(5, 'U')], fixes
    # K8
    for row in K8_HATI: assert len(row) == 10 and unrle(rle(row)) == row
    for row in K8_PANAH: assert len(row) == 5
    # K9
    assert [biner(n) for n in K9_KE_BINER] == ['0101', '1001', '1100', '1111']
    assert [int(b, 2) for b in K9_KE_DES] == [10, 7, 13]
    assert int(K9_LAMPU, 2) == 11
    return True

if __name__ == '__main__':
    periksa()
    print('K4G2', bfs(K4G2['start'], K4G2['kunci'], K4G2['batu']), bfs(K4G2['kunci'], K4G2['pintu'], K4G2['batu']))
    print('K7 bug path', jalan(K7G['start'], K7G['prog_bug'], K7G['batu']))
    print('hati', [rle(r) for r in K8_HATI], sum(r.count('M') for r in K8_HATI))
    print('panah', [rle(r) for r in K8_PANAH])
    print('kata', [format(ord(ch) - 64, '05b') for ch in K9_KATA])
    print(all_routes(K3_EDGES, 'Rumah', 'Sekolah')[:4])
    print('semua kunci lolos')
