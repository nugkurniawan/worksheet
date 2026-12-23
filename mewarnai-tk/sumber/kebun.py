# -*- coding: utf-8 -*-
# WR10 Kebun: bunga, lebah, dan kupu-kupu.
import math
from garis import *
from kupu_angka import UPPER, LOWER

AW, AH = 500, 540

def daun(a, x, y, ang, L=60, W=24):
    t = math.radians(ang); ux, uy = math.cos(t), math.sin(t); px, py = -uy, ux
    tip = (x + ux * L, y + uy * L)
    d = 'M %g %g C %g %g %g %g %g %g C %g %g %g %g %g %g Z' % (
        x, y, x + ux * L * 0.3 + px * W, y + uy * L * 0.3 + py * W, x + ux * L * 0.8 + px * W * 0.6, y + uy * L * 0.8 + py * W * 0.6, *tip,
        x + ux * L * 0.8 - px * W * 0.6, y + uy * L * 0.8 - py * W * 0.6, x + ux * L * 0.3 - px * W, y + uy * L * 0.3 - py * W, x, y)
    a.shape(d, MID)
    a.line('M %g %g L %g %g' % (x + ux * 8, y + uy * 8, x + ux * L * 0.75, y + uy * L * 0.75), THIN)

def lebah(a, cx, cy):
    a.ellipse(cx - 12, cy - 34, 18, 26, MID); a.ellipse(cx + 14, cy - 36, 18, 26, MID)       # sayap
    a.shape('M %g %g L %g %g L %g %g Z' % (cx - 40, cy - 6, cx - 58, cy + 2, cx - 40, cy + 10), THIN, fill=INKL)   # sengat
    body = ellipse_d(cx, cy, 44, 32)
    a.shape(body, OUT)
    a.clip(body)
    for x in (cx - 22, cx + 2):
        a.shape('M %g %g C %g %g %g %g %g %g L %g %g C %g %g %g %g %g %g Z' % (
            x, cy - 40, x + 8, cy - 12, x + 8, cy + 12, x, cy + 40, x + 12, cy + 40, x + 20, cy + 12, x + 20, cy - 12, x + 12, cy - 40), MID)
    a.unclip()
    a.shape(body, OUT, fill=None)
    a.line('M %g %g C %g %g %g %g %g %g' % (cx + 30, cy - 24, cx + 34, cy - 40, cx + 40, cy - 50, cx + 48, cy - 54), THIN)
    a.circle(cx + 50, cy - 56, 5, THIN)
    a.eye(cx + 26, cy - 4, 6, 8)
    a.line('M %g %g C %g %g %g %g %g %g' % (cx + 26, cy + 12, cx + 30, cy + 16, cx + 34, cy + 16, cx + 38, cy + 12), THIN)

def draw(a):
    # rumput
    a.line('M 10 506 L 490 506', MID)
    for x0 in (20, 160, 330, 460):
        a.line('M %g 506 C %g 492, %g 482, %g 474 M %g 506 C %g 488, %g 476, %g 466 M %g 506 C %g 492, %g 484, %g 478' % (
            x0, x0 - 2, x0 - 6, x0 - 12, x0 + 8, x0 + 8, x0 + 10, x0 + 12, x0 + 16, x0 + 18, x0 + 22, x0 + 28), THIN)
    # tulip kiri
    a.line('M 96 506 C 96 440, 98 360, 100 270', OUT)
    daun(a, 98, 470, -125, 70, 22); daun(a, 98, 430, -50, 62, 20)
    a.shape('M 62 232 C 58 300, 142 300, 138 232 L 118 252 L 100 220 L 82 252 Z', OUT)
    # bunga besar tengah
    a.line('M 250 506 C 248 430, 252 360, 250 290', OUT)
    daun(a, 250, 450, -145, 84, 28); daun(a, 250, 400, -30, 80, 26)
    for k in range(10):
        t = math.radians(k * 36)
        cx, cy = 250 + 56 * math.cos(t), 226 + 56 * math.sin(t)
        d = ellipse_d(0, 0, 34, 17)
        pts = []
        a.shape(_rot_ellipse(cx, cy, 34, 18, k * 36), MID)
    a.circle(250, 226, 40, OUT)
    a.face(250, 222, 0.78)
    # bunga kecil kanan
    a.line('M 404 506 C 404 450, 402 400, 404 340', OUT)
    daun(a, 404, 470, -40, 62, 20)
    for k in range(8):
        t = math.radians(k * 45 + 22.5)
        a.circle(404 + 34 * math.cos(t), 310 + 34 * math.sin(t), 20, MID)
    a.circle(404, 310, 24, OUT)
    for dx, dy in ((-8, -8), (8, -8), (0, 0), (-8, 8), (8, 8)):
        a.dot(404 + dx, 310 + dy, 3)
    # lebah dan kupu-kupu
    lebah(a, 110, 112)
    f = lambda d: move(d, 150, -60, 0.36, 250, 250)
    for side in (0, 1):
        g = (lambda d: d) if side == 0 else (lambda d: mirror(d, 250))
        a.shape(f(g(UPPER)), MID); a.shape(f(g(LOWER)), MID)
    for s in (1, -1):
        a.line(f('M %g 120 C %g 90, %g 70, %g 58' % (250 - 8 * s, 250 - 16 * s, 250 - 30 * s, 250 - 44 * s)), THIN)
        a.shape(f(ellipse_d(250 - 48 * s, 54, 10, 10)), THIN)
    a.shape(f(ellipse_d(250, 252, 17, 104)), MID)
    a.shape(f(ellipse_d(250, 132, 28, 28)), MID)
    # jejak terbang lebah
    a.c.saveState(); a.c.setDash(2 * a.s, 9 * a.s)
    a.line('M 170 130 C 200 160, 230 120, 210 100 C 190 82, 230 60, 270 80', THIN)
    a.c.restoreState()

def _rot_ellipse(cx, cy, rx, ry, deg):
    t = math.radians(deg); ct, st = math.cos(t), math.sin(t)
    pts = [(rx * math.cos(u * math.pi / 24), ry * math.sin(u * math.pi / 24)) for u in range(48)]
    pts = [(cx + x * ct - y * st, cy + x * st + y * ct) for x, y in pts]
    return blob_d(pts, 1.0)
