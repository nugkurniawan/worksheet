# -*- coding: utf-8 -*-
# Blok umum untuk seri kelas 5-6 (pecahan bertumpuk, deret soal, tabel isian, kartu soal cerita, garis isian, urutan).
# Dipakai seri Desimal dan Persen, Volume Kubus dan Balok, serta Kecepatan, Jarak, dan Waktu.
from blok import *

CUBE = '\u00b3'

def angka(x, dec=None):
    """bilangan gaya Indonesia: titik ribuan, koma desimal"""
    if isinstance(x, str): return x
    if dec is None:
        if abs(x - round(x)) < 1e-9: s = f'{int(round(x)):,}'.replace(',', '.')
        else:
            s = f'{x:.6f}'.rstrip('0').rstrip('.')
            a, b = s.split('.')
            s = f'{int(a):,}'.replace(',', '.') + ',' + b
        return s
    s = f'{x:,.{dec}f}'
    return s.replace(',', '#').replace('.', ',').replace('#', '.')

def rp(n):
    return 'Rp' + angka(n)

# ---------------------------------------------------------------- pecahan bertumpuk
FB = (24, 17)     # kotak pembilang/penyebut

def _part_w(p, size):
    if p == '[]': return FB[0]
    if p.startswith('[') and p.endswith(']'): return max(FB[0], pdfmetrics.stringWidth(p[1:-1], 'CB', size) + 8)
    return pdfmetrics.stringWidth(p, 'CB', size)

def frac_w(spec, size=14):
    whole = ''
    if ' ' in spec: whole, spec = spec.split(' ', 1)
    n, d = spec.split('/')
    fs = size * 0.86
    w = max(_part_w(n, fs), _part_w(d, fs)) + 6
    if whole: w += pdfmetrics.stringWidth(whole, 'CB', size) + 3
    return w

def _part(c, p, cx, y0, fs):
    """gambar pembilang/penyebut di tengah cx, kiri bawah kotak di y0"""
    if p.startswith('[') and p.endswith(']'):
        v = p[1:-1]; w = _part_w(p, fs)
        c.saveState(); c.setStrokeColor(K.T['main']); c.setLineWidth(1.1); c.setFillColor(white); c.setDash(2.5, 2)
        c.roundRect(cx - w / 2, y0, w, FB[1], 4, stroke=1, fill=1); c.restoreState()
        if v: text(c, cx, y0 + 4, v, fs, 'CB', K.T['main'], 'c')
    else:
        text(c, cx, y0 + 4, p, fs, 'CB', INK, 'c')

def frac(c, x, cy, spec, size=14, col=None):
    """pecahan bertumpuk dengan kiri di x dan garis di cy. spec '3/10', '[]/10', '[]/[]', '2 1/2'. Kembali ke x akhir."""
    whole = ''
    if ' ' in spec: whole, spec = spec.split(' ', 1)
    if whole:
        text(c, x, cy - size * 0.34, whole, size, 'CB', INK); x += pdfmetrics.stringWidth(whole, 'CB', size) + 3
    n, d = spec.split('/')
    fs = size * 0.86
    w = max(_part_w(n, fs), _part_w(d, fs)) + 6
    cx = x + w / 2
    _part(c, n, cx, cy + 2.5, fs)
    _part(c, d, cx, cy - 2.5 - FB[1], fs)
    c.setStrokeColor(col or INK); c.setLineWidth(1.2); c.line(x + 1, cy, x + w - 1, cy)
    return x + w

def tok_w(t, size=15, bw=28, bh=24, gap=5):
    if t.startswith('F:'): return frac_w(t[2:], size)
    if t == '()' or (t.startswith('(') and t.endswith(')') and len(t) > 2): return bh + 2
    if t.startswith('[') and t.endswith(']'):
        v = t[1:-1]; return max(bw, pdfmetrics.stringWidth(v, 'CB', size) + 12) if v else bw
    return pdfmetrics.stringWidth(t, 'CB', size)

def eqx(c, x, cy, toks, size=15, bw=28, bh=24, gap=5):
    """seperti eq(), ditambah token 'F:3/10' untuk pecahan bertumpuk"""
    for t in toks:
        if t.startswith('F:'):
            x = frac(c, x, cy, t[2:], size) + gap
        else:
            x = eq(c, x, cy, [t], size, bw, bh, gap) + gap
    return x - gap

def eqx_w(toks, size=15, bw=28, bh=24, gap=5):
    return sum(tok_w(t, size, bw, bh) for t in toks) + gap * (len(toks) - 1)

# ---------------------------------------------------------------- blok
def blk_deret(c, y, b):
    """kisi soal: b['items'] daftar token, b['kolom'] banyak kolom, b['tinggi_baris']"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    items = b['items']; ncol = b.get('kolom', 2); rh = b.get('tinggi_baris', 40)
    size = b.get('size', 15); bw = b.get('bw', 30)
    cw = (W - 2 * M) / ncol
    nrow = (len(items) + ncol - 1) // ncol
    num = b.get('nomor', True)
    for i, toks in enumerate(items):
        r, q = divmod(i, ncol) if not b.get('turun') else (i % nrow, i // nrow)
        x = M + q * cw + 6; cy = y - r * rh - rh / 2
        if num:
            text(c, x, cy - 4.5, f'{i + 1}.' if not b.get('huruf') else 'abcdefghij'[i] + '.', 12, 'CB', K.T['main']); x += 20
        eqx(c, x, cy, toks, size, bw)
    return y - nrow * rh - 6

def cell(c, x, y, w, h, v, size=12.5, bold=False, left=False):
    """isi sel tabel; v None = kotak isian, 'F:..' = pecahan"""
    if v is None:
        bwid = min(w - 16, 140); abox(c, x + w / 2 - bwid / 2, y + 3, bwid, h - 6, dashed=True)
    elif isinstance(v, str) and v.startswith('F:'):
        global FB
        old = FB
        if '[' in v: FB = (26, 14)
        fw = frac_w(v[2:], size + 1); frac(c, x + w / 2 - fw / 2, y + h / 2, v[2:], size + 1)
        FB = old
    elif v != '':
        f = 'CB' if bold else 'C'
        if left: text(c, x + 10, y + h / 2 - 4.5, str(v), size, f, INK)
        else: text(c, x + w / 2, y + h / 2 - 4.5, str(v), size, f, INK, 'c')

def table2(c, x, ytop, cols, rows, widths, rh=24, size=12.5, hh=None):
    tw = sum(widths); hh = hh or rh
    c.setFillColor(K.T['main']); c.rect(x, ytop - hh, tw, hh, stroke=0, fill=1)
    xx = x
    for cl, w_ in zip(cols, widths):
        text(c, xx + w_ / 2, ytop - hh / 2 - 4, cl, 11.5, 'CB', white, 'c'); xx += w_
    for r, row in enumerate(rows):
        yr = ytop - hh - rh * (r + 1)
        c.setFillColor(white if r % 2 else K.T['tint']); c.setStrokeColor(K.T['mid']); c.setLineWidth(0.8)
        c.rect(x, yr, tw, rh, stroke=1, fill=1)
        xx = x
        for k, (v, w_) in enumerate(zip(row, widths)):
            cell(c, xx, yr, w_, rh, v, size, bold=(k == 0), left=False); xx += w_
    xx = x; c.setStrokeColor(K.T['mid'])
    for w_ in widths[:-1]:
        xx += w_; c.line(xx, ytop - hh, xx, ytop - hh - rh * len(rows))
    return ytop - hh - rh * len(rows)

def blk_tab(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', '')) if b.get('judul') else y
    tw = sum(b['lebar']); x = (W - tw) / 2
    yb = table2(c, x, y, b['kolom'], b['rows'], b['lebar'], b.get('rh', 26), b.get('size', 12.5), b.get('hh'))
    return yb - 12

def blk_isian(c, y, b):
    if b.get('judul'): y = blk_head(c, y, b['judul'], b.get('sub', ''))
    for pre, post, _ in b['rows']:
        w1 = pdfmetrics.stringWidth(pre, 'C', 12.5)
        text(c, M + 6, y - 14, pre, 12.5)
        bl = b.get('panjang', 90)
        dotline(c, M + 12 + w1, M + 12 + w1 + bl, y - 16)
        text(c, M + 18 + w1 + bl, y - 14, post, 12.5)
        y -= 24
    return y - 4

def blk_garis(c, y, b, ybot):
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    h = b.get('tinggi') or (y - ybot - 2)
    card(c, M, y - h, W - 2 * M, h, fill=K.T['tint'], stroke=K.T['mid'])
    labs = b.get('label', [])
    nrow = len(labs) if labs else int((h - 14) // 30)
    gap = min(36, (h - 16) / nrow) if labs else 30
    for k in range(nrow):
        x0 = M + 12; yy = y - gap + 2 - k * gap
        lab = labs[k] if labs else ''
        if lab: text(c, x0, yy + 2, lab, 12, 'CB'); x0 += pdfmetrics.stringWidth(lab, 'CB', 12) + 8
        dotline(c, x0, W - M - 14, yy, MUTED)
    return y - h - (10 if b.get('tinggi') else 0)

def blk_soal(c, y, b, ybot):
    """kartu soal cerita dua kolom; rows = (soal, jawaban, satuan)"""
    if b.get('judul'): y = blk_head(c, y, b['judul'], b.get('sub', ''))
    rows = b['rows']; gap = 12; cw = (W - 2 * M - gap) / 2
    nr = (len(rows) + 1) // 2
    ch = (y - ybot - (nr - 1) * 10) / nr
    for i, (body, ans, unit) in enumerate(rows):
        r, q = divmod(i, 2)
        x = M + q * (cw + gap); yt = y - r * (ch + 10)
        card(c, x, yt - ch, cw, ch)
        number_bubble(c, x + 18, yt - 18, str(i + 1))
        para(c, body, x + 36, yt - 9, cw - 46, sty(11.5, 14.5))
        text(c, x + 14, yt - ch + 42, 'Cara:', 10, 'C', MUTED); dotline(c, x + 44, x + cw - 14, yt - ch + 41)
        if ch > 120:
            dotline(c, x + 14, x + cw - 14, yt - ch + 62)
        uw = pdfmetrics.stringWidth(unit, 'C', 11.5); bw = 92
        xj = x + cw - 14 - uw - 6 - bw - 6 - pdfmetrics.stringWidth('Jawab:', 'CB', 11.5)
        xx = eq(c, xj, yt - ch + 18, ['Jawab:', '[]'], size=11.5, bw=bw, bh=22)
        text(c, xx + 6, yt - ch + 14, unit, 11.5, 'C', INK)
    return ybot

def blk_urut(c, y, b):
    """urutkan: tampilkan bilangan acak lalu kotak kosong bernomor"""
    y = blk_head(c, y, b['judul'], b.get('sub', ''))
    for soal, ans in b['rows']:
        x = M + 6
        for k, s in enumerate(soal):
            pw = pdfmetrics.stringWidth(s, 'CB', 13) + 18
            c.setFillColor(K.T['tint']); c.setStrokeColor(K.T['mid']); c.roundRect(x, y - 22, pw, 20, 6, stroke=1, fill=1)
            text(c, x + pw / 2, y - 16.5, s, 13, 'CB', INK, 'c'); x += pw + 6
        text(c, x + 6, y - 16.5, '\u2192', 14, 'CB', K.T['main'])
        n = len(ans); x0 = x + 26; bw = (W - M - x0 - (n - 1) * 8) / n
        for k in range(n):
            abox(c, x0 + k * (bw + 8), y - 23, bw, 22, dashed=True)
        y -= 32
    return y - 2

def blk_kartu(c, y, b):
    """kartu bergambar dalam kisi: b['items'] = [(fungsi_gambar, [baris token, ...])], b['kolom'], b['tinggi']"""
    if b.get('judul'): y = blk_head(c, y, b['judul'], b.get('sub', ''))
    items = b['items']; ncol = b.get('kolom', 3); ch = b['tinggi']; gap = 10
    cw = (W - 2 * M - (ncol - 1) * gap) / ncol
    nrow = (len(items) + ncol - 1) // ncol
    lh = b.get('lh', 30); size = b.get('size', 13.5); bw = b.get('bw', 30)
    for i, (fn, lines) in enumerate(items):
        r, q = divmod(i, ncol)
        x = M + q * (cw + gap); yt = y - r * (ch + gap)
        card(c, x, yt - ch, cw, ch)
        if b.get('huruf', True):
            number_bubble(c, x + 15, yt - 15, 'abcdefghij'[i] if b.get('abjad', True) else str(i + 1), r=10, size=12)
        ph = ch - len(lines) * lh - 8
        fn(c, x + 6, yt - ph - 2, cw - 12, ph - 6)
        for k, toks in enumerate(lines):
            cy = yt - ph - k * lh - lh / 2 - 2
            w_ = eqx_w(toks, size, bw)
            eqx(c, x + (cw - w_) / 2, cy, toks, size, bw)
    return y - nrow * ch - (nrow - 1) * gap - 10

def blk_teks(c, y, b):
    y = blk_head(c, y, b['judul'], b.get('sub', '')) if b.get('judul') else y
    return para(c, b['teks'], M + 6, y, W - 2 * M - 12, sty(12, 15.5)) - 8

# ---------------------------------------------------------------- lembar
EXTRA = {}

def sheet_fn(c, sh, y, ybot):
    y = instr(c, y, sh['ayo'])
    for b in sh['blok']:
        t = b['t']
        if t in EXTRA: y = EXTRA[t](c, y, b, ybot)
        elif t == 'kotak': y = blk_kotak(c, y, b, ybot)
        elif t == 'garis': y = blk_garis(c, y, b, ybot)
        elif t == 'soal': y = blk_soal(c, y, b, ybot)
        elif t == 'tab': y = blk_tab(c, y, b)
        elif t == 'deret': y = blk_deret(c, y, b)
        elif t == 'urut': y = blk_urut(c, y, b)
        elif t == 'kartu': y = blk_kartu(c, y, b)
        elif t == 'teks': y = blk_teks(c, y, b)
        elif t == 'isian': y = blk_isian(c, y, b)
        else: y = RENDER[t](c, y, b)
    if y < ybot - 2: print('OVERFLOW', sh['code'], round(y - ybot), file=sys.stderr)
    else: print('sisa', sh['code'], round(y - ybot), file=sys.stderr)

def key_text_for(SHEETS, extra=None):
    def key_text(code):
        s = next(x for x in SHEETS if x['code'] == code)
        out = []; last = ''
        for b in s['blok']:
            t = b['t']
            lab = (b.get('judul') or '').strip()
            if lab.startswith('Bagian') or lab.startswith('Langkah'): last = lab
            elif not lab and t in ('isian', 'pg', 'bs'): lab = last
            pre = (lab + ': ') if lab else ''
            if t == 'isian': out.append(pre + '; '.join(a for _, _, a in b['rows'] if a))
            elif t == 'pg': out.append(f"{pre}{LETTERS[b['ans']]}. {b['opsi'][b['ans']]}")
            elif t == 'bs': out.append(pre + ', '.join('B' if v else 'S' for _, v in b['rows']))
            elif t in ('deret', 'kartu', 'tab', 'urut', 'soal') and b.get('kunci'):
                out.append(pre + b['kunci'])
            elif t == 'soal': out.append((pre or 'Soal cerita: ') + '; '.join(f'{i + 1}) {a} {u}'.rstrip() for i, (_, a, u) in enumerate(b['rows'])))
            elif b.get('kunci'): out.append(pre + b['kunci'])
        if extra and code in extra: out.insert(0, extra[code])
        return '. '.join(o.rstrip('.') for o in out) + '.'
    return key_text

def numbered(ans):
    return '; '.join(f'{i + 1}) {a}' for i, a in enumerate(ans))

def lettered(ans):
    return '; '.join(f'{"abcdefghij"[i]}) {a}' for i, a in enumerate(ans))

def build_all(out, SHEETS, name, fname, cover):
    from kerangka import make, build_sheet, build_kunci
    os.makedirs(os.path.join(out, 'per-lembar'), exist_ok=True)
    key_text = SHEETS[0]['_key']
    pages = [cover] + [lambda c, s=s: build_sheet(c, s) for s in SHEETS] + [lambda c: build_kunci(c, SHEETS, key_text)]
    make(os.path.join(out, fname + '-lengkap.pdf'), pages, name + ' - deswara.id')
    for s in SHEETS:
        slug = s['code'] + '-' + ''.join(ch for ch in s['title'].replace(' ', '-') if ch not in ',<>:"/\\|?*')  # tanpa karakter terlarang nama file Windows
        make(os.path.join(out, 'per-lembar', slug + '.pdf'), [lambda c, s=s: build_sheet(c, s)], s['title'] + ' - ' + name + ' - deswara.id')
    make(os.path.join(out, 'Kunci-dan-Panduan.pdf'), [lambda c: build_kunci(c, SHEETS, key_text)], 'Kunci dan Panduan - ' + name + ' - deswara.id')
    print('ok')
