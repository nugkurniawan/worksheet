# -*- coding: utf-8 -*-
# Membuat gambar kecil (PNG) dari font Noto Color Emoji (Google, SIL Open Font License 1.1).
# Pakai: python3 buat_emoji.py   (font di /usr/share/fonts/truetype/noto/NotoColorEmoji.ttf, atau set EMOJI_FONT)
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get('EMOJI_FONT', '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf')
EMOJI = {
 'berdoa': '\U0001F932', 'nasi': '\U0001F35A', 'piring': '\U0001F37D\uFE0F', 'sabun': '\U0001F9FC', 'lari': '\U0001F3C3',
 'kursi': '\U0001FA91', 'sikat-gigi': '\U0001FAA5', 'hp': '\U0001F4F1', 'tempat-tidur': '\U0001F6CF\uFE0F', 'bulan': '\U0001F319',
 'matahari': '\u2600\uFE0F', 'sapu': '\U0001F9F9', 'rumah': '\U0001F3E0', 'pintu': '\U0001F6AA', 'buku': '\U0001F4DA',
 'pensil': '\u270F\uFE0F', 'tas': '\U0001F392', 'toilet': '\U0001F6BD', 'air': '\U0001F4A7', 'mainan': '\U0001F9F8',
 'salaman': '\U0001F91D', 'sepatu': '\U0001F45F', 'mandi': '\U0001F6C1', 'weker': '\u23F0', 'masjid': '\U0001F54C',
 'telinga': '\U0001F442', 'teriak': '\U0001F4E2', 'marah': '\U0001F620', 'pancuran': '\U0001F6BF',
 'susu': '\U0001F95B', 'coret': '\U0001F58D\uFE0F', 'bersin': '\U0001F927', 'lambai': '\U0001F44B',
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
