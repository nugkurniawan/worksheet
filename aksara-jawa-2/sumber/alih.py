# -*- coding: utf-8 -*-
# Alih aksara Latin -> aksara Jawa untuk seri 2 (panyigeg, pasangan, sandhangan wyanjana).
# Masukan: suku kata dipisah '-', kata dipisah spasi, misalnya 'ma-nuk ma-bur'.
# Vokal: a i u o, \u00e9 (taling), \u00ea (pepet). Aksara Jawa ditulis bersambung,
# jadi konsonan mati di tengah frasa membuat aksara berikutnya menjadi pasangan.

CONS = {'h': '\ua9b2', 'n': '\ua9a4', 'c': '\ua995', 'r': '\ua9ab', 'k': '\ua98f',
        'd': '\ua9a2', 't': '\ua9a0', 's': '\ua9b1', 'w': '\ua9ae', 'l': '\ua9ad',
        'p': '\ua9a5', 'dh': '\ua99d', 'j': '\ua997', 'y': '\ua9aa', 'ny': '\ua99a',
        'm': '\ua9a9', 'g': '\ua992', 'b': '\ua9a7', 'th': '\ua99b', 'ng': '\ua994'}
WULU, SUKU, TALING, PEPET, TARUNG = '\ua9b6', '\ua9b8', '\ua9ba', '\ua9bc', '\ua9b4'
CECAK, LAYAR, WIGNYAN, PANGKON = '\ua981', '\ua982', '\ua983', '\ua9c0'
CAKRA, KERET, PENGKAL = '\ua9bf', '\ua9bd', '\ua9be'
VOW = {'a': '', 'i': WULU, 'u': SUKU, '\u00e9': TALING, '\u00ea': PEPET, 'o': TALING + TARUNG}
DIGRAPH = ('ng', 'ny', 'dh', 'th')


def _split(syl):
    """pisah suku kata jadi (onset, vokal, koda); onset/koda berupa daftar konsonan"""
    toks, i = [], 0
    while i < len(syl):
        if syl[i:i + 2] in DIGRAPH:
            toks.append(syl[i:i + 2]); i += 2
        else:
            toks.append(syl[i]); i += 1
    vi = [k for k, t in enumerate(toks) if t in VOW]
    if len(vi) != 1:
        raise ValueError('suku kata harus punya satu vokal: ' + syl)
    v = vi[0]
    return toks[:v], toks[v], toks[v + 1:]


def syllable_body(onset, vowel):
    """aksara untuk onset + vokal (tanpa koda). Onset kosong -> aksara ha."""
    if not onset:
        onset = ['h']
    for t in onset:
        if t not in CONS:
            raise ValueError('konsonan tidak dikenal: ' + t)
    if onset[-1] == 'r' and vowel == '\u00ea':
        if len(onset) == 1:
            raise ValueError('r\u00ea ditulis dengan pa c\u00earek, hindari di seri ini')
        head = onset[:-1]
        out = CONS[head[0]] + ''.join('\ua9c0' + CONS[t] for t in head[1:])
        return out + KERET
    if onset == ['l'] and vowel == '\u00ea':
        raise ValueError('l\u00ea ditulis dengan nga l\u00ealet, hindari di seri ini')
    if len(onset) >= 2 and onset[-1] == 'r':
        head = onset[:-1]
        return CONS[head[0]] + ''.join(PANGKON + CONS[t] for t in head[1:]) + CAKRA + VOW[vowel]
    if len(onset) >= 2 and onset[-1] == 'y':
        head = onset[:-1]
        return CONS[head[0]] + ''.join(PANGKON + CONS[t] for t in head[1:]) + PENGKAL + VOW[vowel]
    out = CONS[onset[0]] + ''.join(PANGKON + CONS[t] for t in onset[1:])
    return out + VOW[vowel]


def jawa(latin):
    """'ma-nuk ma-bur' -> aksara Jawa bersambung"""
    sylls = [s for w in latin.lower().split() for s in w.split('-')]
    parts = [_split(s) for s in sylls]
    out = ''
    for i, (on, v, co) in enumerate(parts):
        out += syllable_body(on, v)
        last = i == len(parts) - 1
        if not co:
            continue
        if len(co) > 1:
            raise ValueError('koda lebih dari satu konsonan: ' + sylls[i])
        k = co[0]
        if k == 'h':
            out += WIGNYAN
        elif k == 'r':
            out += LAYAR
        elif k == 'ng':
            out += CECAK
        else:
            # di akhir: pangkon. Di tengah: pangkon (virama) membuat aksara berikutnya jadi pasangan.
            out += CONS[k] + PANGKON
    return out


def latin(latin):
    """bacaan Latin tanpa tanda suku kata"""
    return latin.replace('-', '')
