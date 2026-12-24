# -*- coding: utf-8 -*-
# Hewan lucu bergaris tebal untuk seri mewarnai (deswara.id/worksheet). Satuan: kotak AW x AH, y ke bawah.
# Semua digambar sendiri dengan path, tanpa gambar atau karakter dari pihak lain.
from garis import *
from kit import *

def ayam(a):
    for x in (122, 168):
        a.line('M %g 240 L %g 278' % (x, x - 2), MID)
        a.line('M %g 278 L %g 288 M %g 278 L %g 292 M %g 278 L %g 288' % (x - 2, x - 20, x - 2, x - 1, x - 2, x + 16), MID)
    tail = ('M 214 150 C 222 98, 262 74, 282 92 C 296 106, 280 128, 262 134 C 292 136, 300 170, 278 186 '
            'C 262 198, 238 192, 222 186 Z')
    a.shape(tail, OUT)
    a.line('M 236 134 C 248 118, 262 108, 276 104', THIN); a.line('M 236 160 C 252 152, 270 150, 284 156', THIN)
    union(a, [ellipse_d(86, 42, 14, 14), ellipse_d(105, 33, 16, 16), ellipse_d(124, 44, 14, 14)], OUT)
    a.shape('M 72 76 L 38 92 L 72 106 Z', MID)
    a.line('M 72 91 L 48 92', THIN)
    a.ellipse(68, 116, 9, 14, MID)
    union(a, [ellipse_d(100, 90, 46, 46), ellipse_d(160, 184, 96, 72)], OUT)
    a.eye(96, 82, 8, 10)
    a.ellipse(118, 104, 9, 5.5, THIN)
    wing = 'M 140 178 C 164 146, 222 150, 232 188 C 216 224, 164 226, 140 178 Z'
    a.shape(wing, MID)
    a.line('M 162 194 C 180 206, 202 206, 218 196', THIN)
    a.line('M 172 176 C 188 184, 206 184, 222 178', THIN)

def cicak(a):
    a.shape('M 136 196 C 130 240, 144 274, 186 282 C 216 288, 244 276, 258 254 C 238 264, 212 266, 192 258 '
            'C 170 248, 162 224, 164 196 Z', OUT)
    for (x0, y0, x1, y1) in ((126, 116, 74, 84), (174, 116, 226, 84), (126, 186, 78, 214), (174, 186, 222, 214)):
        tube(a, 'M %g %g Q %g %g %g %g' % (x0, y0, (x0 + x1) / 2, y0 - 6, x1, y1), 22)
        dx = 1 if x1 > x0 else -1; dy = 1 if y1 > y0 else -1
        for (ox, oy) in ((dx * 4, dy * -14), (dx * 14, dy * -2), (dx * 4, dy * 12)):
            a.circle(x1 + ox, y1 + oy, 7, MID)
    body = ellipse_d(150, 152, 38, 64)
    a.shape(body, OUT)
    for (x, y, r) in ((140, 130, 7), (162, 150, 8), (142, 174, 6), (160, 194, 5)):
        a.circle(x, y, r, THIN)
    a.ellipse(150, 72, 46, 40, OUT)
    a.eye(130, 64, 9, 11); a.eye(170, 64, 9, 11)
    smile(a, 150, 88, 11); cheeks(a, 150, 84, 34, 8, 5)

def domba(a):
    for x in (112, 138, 196, 222):
        a.shape(rrect_d(x - 10, 196, 20, 70, 8), MID)
        a.ink(rrect_d(x - 10, 252, 20, 14, 5))
    cs = []
    import math
    for i in range(12):
        t = 2 * math.pi * i / 12
        cs.append(ellipse_d(172 + 82 * math.cos(t), 158 + 52 * math.sin(t), 34, 34))
    cs.append(ellipse_d(172, 158, 82, 52))
    union(a, cs, OUT)
    a.line('M 232 168 C 240 172, 248 170, 252 162', THIN)
    a.line('M 160 196 C 168 202, 178 202, 186 196', THIN)
    a.shape('M 58 126 C 30 118, 16 134, 28 146 C 38 154, 52 148, 62 140 Z', MID)
    a.shape(mirror('M 58 126 C 30 118, 16 134, 28 146 C 38 154, 52 148, 62 140 Z', 86), MID)
    a.ellipse(86, 156, 38, 46, OUT)
    union(a, [ellipse_d(66, 112, 15, 15), ellipse_d(86, 104, 17, 17), ellipse_d(106, 112, 15, 15)], MID)
    a.eye(72, 152, 7, 9); a.eye(100, 152, 7, 9)
    a.shape('M 80 176 C 80 171, 92 171, 92 176 C 92 181, 86 184, 86 184 C 86 184, 80 181, 80 176 Z', THIN)
    a.line('M 78 188 C 82 194, 90 194, 94 188', THIN)
    a.ellipse(60, 172, 7, 4.5, THIN); a.ellipse(112, 172, 7, 4.5, THIN)

def flamingo(a):
    a.line('M 168 176 L 170 286', MID)
    a.line('M 152 290 L 188 290', MID)
    a.line('M 182 176 L 212 222 L 172 232', MID)
    tail = 'M 220 132 C 250 128, 272 136, 282 152 C 262 156, 240 156, 220 150 Z'
    a.shape(tail, MID)
    body = 'M 112 126 C 120 96, 170 86, 214 108 C 240 122, 236 158, 214 172 C 180 192, 128 184, 114 160 C 108 150, 108 138, 112 126 Z'
    a.shape(body, OUT)
    a.shape('M 150 128 C 176 112, 210 120, 214 142 C 196 160, 166 158, 150 128 Z', MID)
    a.line('M 168 140 C 180 148, 194 150, 204 146', THIN)
    tube(a, 'M 126 132 C 92 112, 76 84, 98 62 C 114 46, 116 32, 104 26', 26)
    a.circle(98, 30, 24, OUT)
    beak = 'M 82 20 C 60 16, 40 28, 42 54 C 44 64, 54 64, 56 54 C 56 42, 64 38, 82 42 Z'
    a.shape(beak, MID)
    a.clip(beak); a.ink('M 30 46 L 70 46 L 70 80 L 30 80 Z'); a.unclip()
    a.shape(beak, MID, fill=None)
    a.eye(96, 26, 6, 8)
    a.ellipse(110, 40, 6, 4, THIN)

def gajah(a):
    a.shape('M 94 176 L 206 176 C 214 210, 218 250, 214 282 L 160 282 L 158 248 C 154 242, 146 242, 142 248 L 140 282 L 86 282 C 82 250, 86 210, 94 176 Z', OUT)
    for x in (100, 124, 176, 200):
        a.line('M %g 282 C %g 274, %g 274, %g 282' % (x - 8, x - 6, x + 6, x + 8), THIN)
    ear = 'M 92 92 C 40 70, 6 104, 18 150 C 28 190, 70 196, 98 172 Z'
    a.shape(ear, OUT); a.shape(mirror(ear, 150), OUT)
    a.line('M 78 108 C 50 104, 36 128, 44 152 C 50 170, 70 172, 84 164', THIN)
    a.line(mirror('M 78 108 C 50 104, 36 128, 44 152 C 50 170, 70 172, 84 164', 150), THIN)
    trunk = ('M 128 170 C 128 210, 120 236, 136 252 C 152 266, 184 256, 182 234 C 180 220, 164 220, 164 232 '
             'C 156 230, 158 206, 172 170 Z')
    a.shape(trunk, OUT)
    a.shape('M 150 54 C 204 54, 226 92, 224 132 C 222 166, 196 186, 172 186 L 128 186 C 104 186, 78 166, 76 132 C 74 92, 96 54, 150 54 Z', OUT)
    for y in (196, 214):
        a.line('M %g %g C %g %g %g %g %g %g' % (132, y, 140, y + 4, 156, y + 4, 166, y), THIN)
    a.eye(120, 124, 9, 12); a.eye(180, 124, 9, 12)
    cheeks(a, 150, 150, 46, 9, 5.5)
    a.line('M 134 80 C 138 72, 146 70, 150 76 C 154 70, 162 72, 166 80', THIN)

def hiu(a):
    a.shape('M 128 112 C 136 74, 158 56, 178 50 C 172 76, 172 98, 182 116 Z', OUT)
    a.shape('M 120 180 C 116 210, 128 226, 150 232 C 150 212, 156 196, 166 184 Z', MID)
    body = ('M 26 160 C 58 106, 164 92, 236 128 C 254 112, 272 86, 290 80 C 284 110, 280 140, 286 178 '
            'C 266 168, 250 162, 236 166 C 170 210, 66 206, 26 160 Z')
    a.shape(body, OUT)
    a.clip(body)
    a.line('M 20 166 C 80 196, 170 192, 236 160', MID)
    a.unclip()
    for x in (120, 134, 148):
        a.line('M %g 132 C %g 142, %g 152, %g 162' % (x, x + 5, x + 5, x), THIN)
    a.eye(76, 138, 10, 12)
    a.line('M 46 164 C 60 176, 80 178, 96 168', THIN)
    a.ellipse(84, 158, 9, 5, THIN)
    for (x, y, r) in ((44, 74, 9), (28, 104, 6), (60, 46, 6)):
        a.circle(x, y, r, MID)

def ikan(a):
    a.shape('M 214 150 C 246 108, 284 92, 292 106 C 282 132, 282 168, 292 194 C 284 208, 246 192, 214 150 Z', OUT)
    a.line('M 240 136 C 256 128, 270 124, 282 122', THIN); a.line('M 240 164 C 256 172, 270 176, 282 178', THIN)
    a.shape('M 110 92 C 122 60, 168 52, 196 76 C 176 84, 150 92, 130 100 Z', MID)
    a.shape('M 130 206 C 140 226, 166 232, 178 222 C 168 214, 156 208, 148 202 Z', MID)
    body = ellipse_d(136, 150, 96, 68)
    a.shape(body, OUT)
    a.clip(body)
    for (cx, cy) in ((150, 118), (180, 118), (136, 150), (166, 150), (196, 150), (150, 182), (180, 182)):
        a.line('M %g %g C %g %g %g %g %g %g' % (cx - 14, cy - 14, cx + 2, cy - 12, cx + 4, cy + 10, cx - 14, cy + 14), THIN)
    a.unclip()
    a.line('M 104 102 C 92 124, 92 176, 104 198', MID)
    a.eye(72, 138, 11, 13)
    a.line('M 44 164 C 50 172, 60 172, 66 166', THIN)
    a.ellipse(84, 162, 9, 5, THIN)
    for (x, y, r) in ((34, 92, 9), (22, 62, 6), (46, 40, 5)):
        a.circle(x, y, r, MID)

def jerapah(a):
    import math
    a.line('M 254 222 C 270 236, 274 256, 268 276', MID)
    a.ellipse(268, 282, 8, 12, MID)
    for x, y0 in ((116, 248), (146, 252), (206, 252), (236, 248)):
        a.shape(rrect_d(x - 11, y0, 22, 98, 8), MID)
        a.ink(rrect_d(x - 11, y0 + 84, 22, 14, 5))
    body = ellipse_d(176, 230, 88, 50)
    neck = 'M 82 96 C 92 140, 98 188, 104 232 L 170 214 C 150 174, 138 132, 132 96 Z'
    a.shape(body, OUT); a.shape(neck, OUT)
    a.shape(ellipse_d(176, 230, 82, 44), 0.1, stroke=False)
    def spots(clipd, pts):
        a.clip(clipd)
        for (x, y, r) in pts:
            p = [(x + r * (1 + 0.25 * math.sin(k * 2.1)) * math.cos(k * math.pi / 3), y + r * 0.8 * (1 + 0.2 * math.cos(k * 1.7)) * math.sin(k * math.pi / 3)) for k in range(6)]
            a.shape(blob_d(p, 0.9), THIN)
        a.unclip()
    spots(body, ((140, 216, 16), (182, 206, 15), (222, 222, 16), (160, 250, 14), (204, 254, 13), (112, 244, 11), (246, 246, 10)))
    spots(neck, ((106, 124, 11), (124, 160, 12), (112, 196, 11), (140, 204, 9)))
    a.line('M 92 54 L 86 20', MID); a.circle(86, 16, 9, MID)
    a.line('M 118 54 L 124 20', MID); a.circle(124, 16, 9, MID)
    a.shape('M 72 62 C 52 52, 40 58, 38 66 C 50 74, 64 72, 74 70 Z', MID)
    a.shape(mirror('M 72 62 C 52 52, 40 58, 38 66 C 50 74, 64 72, 74 70 Z', 105), MID)
    union(a, [ellipse_d(105, 70, 34, 30), ellipse_d(98, 100, 28, 22)], OUT)
    a.eye(92, 68, 7, 9); a.eye(118, 68, 7, 9)
    a.dot(90, 104, 3); a.dot(106, 104, 3)
    a.line('M 86 112 C 92 118, 102 118, 108 112', THIN)

def kelinci(a):
    for x in (114, 186):
        a.ellipse(x, 70, 24, 64, OUT)
        a.line('M %g 40 C %g 60, %g 84, %g 110' % (x, x - 8, x - 8, x), THIN)
    a.ellipse(150, 262, 72, 66, OUT)
    a.ellipse(150, 272, 42, 42, THIN)
    a.ellipse(112, 322, 32, 16, OUT); a.ellipse(188, 322, 32, 16, OUT)
    a.ellipse(116, 232, 16, 22, MID); a.ellipse(184, 232, 16, 22, MID)
    a.circle(150, 156, 64, OUT)
    a.eye(124, 148, 10, 12); a.eye(176, 148, 10, 12)
    a.shape('M 142 168 C 142 162, 158 162, 158 168 C 158 174, 150 178, 150 178 C 150 178, 142 174, 142 168 Z', THIN)
    a.line('M 150 178 L 150 184 M 138 184 C 142 192, 148 192, 150 184 C 152 192, 158 192, 162 184', THIN)
    a.shape(rrect_d(143, 190, 14, 12, 3), THIN * 0.8)
    cheeks(a, 150, 178, 42, 9, 5.5)
    for d in ('M 112 176 L 84 172', 'M 112 184 L 86 190'):
        a.line(d, THIN * 0.8); a.line(mirror(d, 150), THIN * 0.8)

def sapi(a):
    horn = 'M 100 78 C 84 62, 80 42, 90 30 C 100 44, 110 56, 124 66 Z'
    a.shape(horn, MID); a.shape(mirror(horn, 150), MID)
    ear = 'M 88 104 C 58 92, 34 102, 28 118 C 48 130, 74 126, 92 118 Z'
    a.shape(ear, OUT); a.shape(mirror(ear, 150), OUT)
    a.line('M 80 110 C 64 108, 50 112, 42 118', THIN); a.line(mirror('M 80 110 C 64 108, 50 112, 42 118', 150), THIN)
    head = 'M 150 60 C 210 60, 226 100, 222 150 C 220 180, 212 200, 206 212 L 94 212 C 88 200, 80 180, 78 150 C 74 100, 90 60, 150 60 Z'
    a.shape(head, OUT)
    a.clip(head)
    a.shape(blob_d([(70, 60), (120, 64), (128, 100), (104, 122), (76, 116)], 0.8), MID)
    a.shape(blob_d([(196, 150), (230, 140), (234, 190), (204, 196)], 0.8), MID)
    a.unclip()
    a.shape(head, OUT, fill=None)
    union(a, [ellipse_d(140, 62, 12, 12), ellipse_d(156, 58, 12, 12), ellipse_d(150, 70, 12, 10)], MID)
    a.eye(120, 138, 10, 12); a.eye(180, 138, 10, 12)
    a.ellipse(150, 228, 74, 46, OUT)
    a.ink(ellipse_d(124, 224, 8, 11)); a.ink(ellipse_d(176, 224, 8, 11))
    a.line('M 128 252 C 140 260, 160 260, 172 252', THIN)

def ular(a):
    path = 'M 62 236 C 58 286, 244 290, 240 236 C 236 192, 92 200, 96 162 C 100 122, 214 136, 212 96'
    a.shape('M 42 240 C 44 216, 56 198, 78 188 C 74 206, 80 224, 84 242 Z', MID)
    tube(a, path, 42)
    bands(a, path, 42, [0.08, 0.16, 0.24, 0.32, 0.40, 0.48, 0.56, 0.64, 0.72, 0.80, 0.88], THIN)
    a.line('M 250 86 L 276 90 M 276 90 L 288 82 M 276 90 L 286 100', MID)
    a.ellipse(214, 78, 42, 34, OUT)
    a.eye(198, 72, 8, 10); a.eye(230, 72, 8, 10)
    smile(a, 214, 92, 10)

def zebra(a):
    a.line('M 262 150 C 278 166, 282 188, 276 206', MID)
    a.ink('M 270 202 C 266 214, 272 228, 278 230 C 286 224, 288 212, 282 202 Z')
    legs = []
    for x, y0 in ((128, 184), (156, 188), (218, 188), (246, 184)):
        d = rrect_d(x - 11, y0, 22, 96, 8); legs.append(d)
        a.shape(d, MID)
    body = ellipse_d(188, 168, 88, 50)
    neck = 'M 86 104 C 98 134, 108 160, 122 192 L 178 158 C 158 136, 140 112, 130 92 Z'
    a.shape(body, OUT); a.shape(neck, OUT)
    a.shape(ellipse_d(188, 168, 82, 44), 0.1, stroke=False)
    a.clip(body)
    for k, x in enumerate((132, 158, 184, 210, 236, 258)):
        a.ink('M %g 108 C %g 140, %g 170, %g %g C %g 170, %g 140, %g 108 Z' % (x - 8, x - 2, x - 6, x + 4, 200 - (k % 2) * 16, x + 6, x + 12, x + 10))
    a.unclip()
    a.clip(neck)
    for k in range(4):
        y = 112 + k * 22
        a.ink('M 60 %g L 200 %g L 200 %g L 60 %g Z' % (y, y - 12, y - 3, y + 9))
    a.unclip()
    for d in legs:
        a.clip(d)
        for k in range(3):
            y = 214 + k * 18
            a.ink('M 100 %g L 260 %g L 260 %g L 100 %g Z' % (y, y, y + 7, y + 7))
        a.unclip()
        a.shape(d, MID, fill=None)
    for x, y0 in ((128, 184), (156, 188), (218, 188), (246, 184)):
        a.ink(rrect_d(x - 11, y0 + 82, 22, 14, 5))
    # kepala menghadap depan
    ear = 'M 76 54 C 60 30, 64 14, 72 12 C 84 22, 90 38, 90 52 Z'
    a.shape(ear, MID); a.shape(mirror(ear, 105), MID)
    for k, x in enumerate((84, 94, 105, 116, 126)):
        a.shape('M %g 46 L %g %g L %g 46 Z' % (x - 7, x, 18 + abs(k - 2) * 5, x + 7), THIN)
    head = 'M 105 34 C 132 34, 140 58, 136 84 C 134 100, 132 112, 130 120 L 80 120 C 78 112, 76 100, 74 84 C 70 58, 78 34, 105 34 Z'
    a.shape(head, OUT)
    a.clip(head)
    for y in (46, 60):
        a.ink('M 92 %g C 98 %g, 112 %g, 118 %g C 112 %g, 98 %g, 92 %g Z' % (y, y - 5, y - 5, y, y + 4, y + 4, y))
    for sx in (1, -1):
        a.ink(mirror('M 70 64 C 80 66, 88 72, 90 80 C 84 76, 76 74, 70 74 Z', 105) if sx < 0 else 'M 70 64 C 80 66, 88 72, 90 80 C 84 76, 76 74, 70 74 Z')
    a.unclip()
    a.shape(head, OUT, fill=None)
    a.eye(92, 82, 7, 9); a.eye(118, 82, 7, 9)
    a.ellipse(105, 120, 30, 20, OUT)
    a.ink(ellipse_d(95, 118, 4, 6)); a.ink(ellipse_d(115, 118, 4, 6))
    a.line('M 96 130 C 100 134, 110 134, 114 130', THIN)

HEWAN = {
    'ayam': Obj(300, 300, ayam), 'cicak': Obj(300, 300, cicak), 'domba': Obj(300, 280, domba),
    'flamingo': Obj(300, 300, flamingo), 'gajah': Obj(300, 290, gajah), 'hiu': Obj(300, 240, hiu),
    'ikan': Obj(300, 240, ikan), 'jerapah': Obj(300, 360, jerapah), 'kelinci': Obj(300, 340, kelinci),
    'sapi': Obj(300, 280, sapi), 'ular': Obj(300, 300, ular), 'zebra': Obj(300, 300, zebra),
}
