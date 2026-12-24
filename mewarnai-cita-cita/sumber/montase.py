# Pratinjau: PNG tiap halaman (100 dpi) dan montase 5x2 semua lembar.
# Pakai: python3 montase.py <folder keluaran> <nama PDF lengkap> <kode lembar dipisah koma> [ada-kunci 1/0]
import os, sys, subprocess, glob
from PIL import Image
out, pdf, codes = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
kunci = len(sys.argv) < 5 or sys.argv[4] == '1'
pr = os.path.join(out, 'pratinjau'); os.makedirs(pr, exist_ok=True)
for f in glob.glob(os.path.join(pr, '*.png')): os.remove(f)
tmp = os.path.join(pr, 'tmp')
subprocess.run(['pdftoppm', '-r', '100', '-png', os.path.join(out, 'pdf', pdf), tmp], check=True)
pages = sorted(glob.glob(tmp + '-*.png'))
names = ['00-sampul'] + codes + (['kunci-dan-panduan'] if kunci else [])
assert len(pages) == len(names), (len(pages), len(names))
for p, n in zip(pages, names): os.replace(p, os.path.join(pr, n + '.png'))
W, H, cols, rows, g = 2672, 1500, 5, 2, 34
tw = (W - g * (cols + 1)) // cols; th = (H - g * (rows + 1)) // rows
sheet = Image.new('RGB', (W, H), (247, 244, 237))
for k, code in enumerate(codes):
    im = Image.open(os.path.join(pr, code + '.png')).convert('RGB')
    s = min(tw / im.width, th / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x = g + (k % cols) * (tw + g) + (tw - im.width) // 2; y = g + (k // cols) * (th + g) + (th - im.height) // 2
    sheet.paste(im, (x, y))
sheet.save(os.path.join(pr, '00-semua-lembar.png'))
print('ok')
