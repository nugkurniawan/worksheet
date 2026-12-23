# -*- coding: utf-8 -*-
# Membuat gambar hewan (PNG) dari font Noto Color Emoji (Google, SIL Open Font License 1.1).
# Pakai: python3 buat_emoji.py   (font di /usr/share/fonts/truetype/noto/NotoColorEmoji.ttf, atau set EMOJI_FONT)
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get('EMOJI_FONT', '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf')
EMOJI = {
 'kucing': '\U0001F408', 'anjing': '\U0001F415', 'sapi': '\U0001F404', 'kambing': '\U0001F410', 'ayam': '\U0001F413',
 'harimau': '\U0001F405', 'gajah': '\U0001F418', 'monyet': '\U0001F412', 'kupu-kupu': '\U0001F98B', 'ikan': '\U0001F41F',
 'semut': '\U0001F41C', 'laba-laba': '\U0001F577', 'ular': '\U0001F40D', 'bebek': '\U0001F986', 'kuda': '\U0001F40E',
 'burung': '\U0001F426', 'kura-kura': '\U0001F422', 'siput': '\U0001F40C', 'elang': '\U0001F985', 'hiu': '\U0001F988',
 'lumba-lumba': '\U0001F42C', 'cacing': '\U0001FAB1', 'tikus': '\U0001F400', 'kelinci': '\U0001F407', 'buaya': '\U0001F40A',
 'katak': '\U0001F438', 'gurita': '\U0001F419', 'paus': '\U0001F40B', 'unta': '\U0001F42B', 'penguin': '\U0001F427',
 'beruang kutub': '\U0001F43B\u200D\u2744\uFE0F', 'orangutan': '\U0001F9A7', 'badak': '\U0001F98F', 'kelelawar': '\U0001F987',
 'ulat': '\U0001F41B', 'telur ayam': '\U0001F95A', 'menetas': '\U0001F423', 'anak ayam': '\U0001F425',
 'rumput': '\U0001F33F', 'wortel': '\U0001F955', 'pisang': '\U0001F34C', 'bunga': '\U0001F33C',
 'lebah': '\U0001F41D', 'kepiting': '\U0001F980',
}

def main():
    f = ImageFont.truetype(FONT, 109)
    out = os.path.join(HERE, 'emoji'); os.makedirs(out, exist_ok=True)
    for k, v in EMOJI.items():
        im = Image.new('RGBA', (180, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((4, 4), v, font=f, embedded_color=True)
        bb = im.getbbox(); assert bb, k
        im.crop(bb).save(os.path.join(out, k.replace(' ', '-') + '.png'), optimize=True)
    print(len(EMOJI), 'gambar')

if __name__ == '__main__':
    main()
