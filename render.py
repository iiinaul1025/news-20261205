#!/usr/bin/env python3
"""Draw a one-page illustrated newspaper for Saturday 5 December 2026.

Everything is drawn with PIL shapes and typeset from the story text
embedded below.  No network, no randomness: two runs are byte-identical.
Output: news_20261205.png (1024x1024) next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "news_20261205.png")

CREAM = (247, 240, 220)
PAPER2 = (241, 231, 205)
INK = (24, 23, 28)
MUTED = (92, 86, 76)
RED = (172, 28, 34)
NAVY = (18, 43, 82)
NAVY2 = (28, 66, 118)
GOLD = (190, 138, 38)
TEAL = (22, 112, 108)
SKY = (168, 205, 224)
SKY2 = (214, 232, 238)
SAND = (222, 190, 132)
ROCK = (128, 96, 74)
ROCK2 = (94, 68, 54)
GREEN = (74, 128, 72)
WHITE = (255, 253, 247)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _cache:
        path = os.path.join(FONT_DIR, name)
        if not os.path.exists(path):
            path = os.path.join(FONT_DIR, "DejaVuSans.ttf")
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def serif_b(size):
    return font("DejaVuSerif-Bold.ttf", size)


def serif(size):
    return font("DejaVuSerif.ttf", size)


def sans_b(size):
    return font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, width, text, fnt, fill=INK, leading=None, max_lines=None):
    leading = leading or int(fnt.size * 1.28)
    lines = wrap(d, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline(d, x, y, width, text, size=20, fill=INK, leading=None):
    return text_block(d, x, y, width, text, serif_b(size), fill,
                      leading or int(size * 1.12))


def kicker(d, x, y, text, fill=RED):
    d.rectangle([x, y + 1, x + 14, y + 5], fill=fill)
    d.text((x + 19, y - 3), text, font=sans_b(12), fill=fill)
    return y + 15


def rule(d, x0, x1, y, fill=INK, width=1):
    d.line([x0, y, x1, y], fill=fill, width=width)


def vrule(d, x, y0, y1, fill=(196, 184, 156)):
    d.line([x, y0, x, y1], fill=fill, width=1)


def caption(d, x, y, width, text):
    return text_block(d, x, y, width, text, sans(11), MUTED, leading=13)


def person(d, cx, cy, s, fill):
    d.ellipse([cx - s * 0.32, cy - s, cx + s * 0.32, cy - s * 0.36], fill=fill)
    d.line([cx, cy - s * 0.36, cx, cy + s * 0.45], fill=fill, width=max(2, int(s * 0.28)))
    d.line([cx, cy + s * 0.45, cx - s * 0.4, cy + s], fill=fill, width=max(2, int(s * 0.24)))
    d.line([cx, cy + s * 0.45, cx + s * 0.4, cy + s], fill=fill, width=max(2, int(s * 0.24)))


def starburst(d, cx, cy, r, fill=(240, 150, 40)):
    pts = []
    for i in range(16):
        ang = i * 3.14159265 / 8
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * __import__("math").cos(ang),
                    cy + rad * __import__("math").sin(ang)))
    d.polygon(pts, fill=fill)
    d.ellipse([cx - r * 0.28, cy - r * 0.28, cx + r * 0.28, cy + r * 0.28],
              fill=(255, 220, 120))


def smoke(d, cx, cy, scale=1.0, fill=(120, 118, 116)):
    for dx, dy, r in [(-14, 6, 13), (0, -4, 17), (15, 4, 12), (4, -18, 13)]:
        d.ellipse([cx + (dx - r) * scale, cy + (dy - r) * scale,
                   cx + (dx + r) * scale, cy + (dy + r) * scale], fill=fill)


# ---------------------------------------------------------------- scenes
def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY2)
    d.ellipse([x + w - 74, y + 10, x + w - 34, y + 50], fill=(246, 196, 84))
    # far ridge, then nearer terraced hill
    d.polygon([(x, y + h * .62), (x + w * .22, y + h * .20),
               (x + w * .42, y + h * .48), (x + w * .60, y + h * .14),
               (x + w * .80, y + h * .44), (x + w, y + h * .30),
               (x + w, y + h), (x, y + h)], fill=(150, 124, 96))
    d.polygon([(x, y + h), (x, y + h * .70), (x + w * .30, y + h * .52),
               (x + w * .55, y + h * .72), (x + w * .78, y + h * .58),
               (x + w, y + h * .74), (x + w, y + h)], fill=ROCK)
    for i in range(4):  # open-pit terraces
        yy = y + h * (0.66 + i * 0.085)
        d.line([x + 18 + i * 26, yy, x + w * .52 - i * 10, yy - 8],
               fill=SAND, width=5)
    # camp buildings on the flat, right side
    base = y + h - 16
    for bx, bw, bh, col in [(0.56, 62, 34, WHITE), (0.70, 48, 26, (232, 222, 198)),
                            (0.82, 58, 40, WHITE)]:
        xx = x + w * bx
        d.rectangle([xx, base - bh, xx + bw, base], fill=col, outline=INK)
        d.polygon([(xx - 3, base - bh), (xx + bw / 2, base - bh - 12),
                   (xx + bw + 3, base - bh)], fill=RED)
        for wx in range(int(xx) + 8, int(xx + bw) - 6, 14):
            d.rectangle([wx, base - bh + 9, wx + 7, base - bh + 18], fill=NAVY2)
    # crane and flag
    cx = x + w * .50
    d.line([cx, base, cx, y + 26], fill=INK, width=4)
    d.line([cx, y + 26, cx + 92, y + 26], fill=INK, width=4)
    d.line([cx + 78, y + 26, cx + 78, y + 58], fill=INK, width=2)
    d.rectangle([cx + 66, y + 58, cx + 90, y + 74], fill=GOLD, outline=INK)
    fx = x + 26
    d.line([fx, base, fx, y + 34], fill=INK, width=3)
    d.rectangle([fx, y + 34, fx + 34, y + 52], fill=(18, 92, 52))
    d.ellipse([fx + 12, y + 38, fx + 26, y + 50], fill=WHITE)
    d.rectangle([x, base, x + w, y + h], fill=(104, 78, 58))
    for i, px in enumerate(range(int(x + w * .58), int(x + w) - 14, 26)):
        person(d, px, base + 4, 7, INK if i % 2 else NAVY)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def scene_fort(d, x, y, w, h):
    # pale dawn sky in two bands; low sun rising behind the barracks roof
    d.rectangle([x, y, x + w, y + h], fill=(233, 220, 196))
    d.rectangle([x, y + h * .55, x + w, y + h], fill=(222, 204, 172))
    d.ellipse([x + w - 32, y + 5, x + w - 8, y + 29], fill=(242, 186, 96))
    ground = y + h - 16
    d.rectangle([x, ground, x + w, y + h], fill=(148, 130, 96))
    d.rectangle([x, ground, x + w, ground + 3], fill=(124, 108, 78))
    # low barracks block, right, with a door between two windows
    bx = x + w * .64
    d.rectangle([bx, ground - 40, x + w - 7, ground], fill=(198, 180, 150),
                outline=INK)
    d.polygon([(bx - 4, ground - 40), ((bx + x + w - 7) / 2, ground - 54),
               (x + w - 3, ground - 40)], fill=(110, 86, 64))
    d.rectangle([bx + 6, ground - 32, bx + 16, ground - 20], fill=NAVY2)
    d.rectangle([x + w - 24, ground - 32, x + w - 14, ground - 20], fill=NAVY2)
    d.rectangle([(bx + x + w - 7) / 2 - 6, ground - 26,
                 (bx + x + w - 7) / 2 + 6, ground], fill=NAVY)
    # flagpole with a gilt finial; the flag flies at half-staff, with a
    # clear gap of bare pole above it so the lowering reads at a glance
    fx = x + 20
    d.line([fx, ground, fx, y + 7], fill=INK, width=3)
    d.ellipse([fx - 3, y + 3, fx + 3, y + 9], fill=GOLD, outline=INK)
    fy, fw, fh = y + 26, 50, 28
    for i in range(7):
        d.rectangle([fx + 2, fy + i * fh / 7, fx + 2 + fw,
                     fy + (i + 1) * fh / 7],
                    fill=RED if i % 2 == 0 else WHITE)
    d.rectangle([fx + 2, fy, fx + 24, fy + 16], fill=NAVY)
    for sx in (fx + 7, fx + 13, fx + 19):
        for sy in (fy + 4, fy + 10):
            d.ellipse([sx - 1.5, sy - 1.5, sx + 1.5, sy + 1.5], fill=WHITE)
    d.rectangle([fx + 2, fy, fx + 2 + fw, fy + fh], outline=INK)
    # empty chair silhouette between flag and barracks, on its own shadow,
    # a folded flag resting on the seat
    cx = x + w * .52
    d.ellipse([cx - 20, ground - 3, cx + 20, ground + 4], fill=(124, 108, 78))
    d.rectangle([cx - 13, ground - 42, cx - 9, ground - 14], fill=INK)
    d.rectangle([cx + 9, ground - 42, cx + 13, ground - 14], fill=INK)
    for sy in (ground - 42, ground - 33, ground - 24):
        d.rectangle([cx - 13, sy, cx + 13, sy + 5], fill=INK)
    d.rectangle([cx - 15, ground - 15, cx + 15, ground - 10], fill=INK)
    d.line([cx - 11, ground - 10, cx - 11, ground], fill=INK, width=4)
    d.line([cx + 11, ground - 10, cx + 11, ground], fill=INK, width=4)
    d.polygon([(cx - 8, ground - 15), (cx + 8, ground - 15),
               (cx, ground - 23)], fill=NAVY, outline=WHITE)
    d.ellipse([cx - 1.5, ground - 19, cx + 1.5, ground - 16], fill=WHITE)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * .58], fill=SKY)
    d.rectangle([x, y + h * .58, x + w, y + h], fill=(30, 96, 140))
    for i in range(7):  # wave ticks
        yy = y + h * .66 + (i % 3) * 10
        xx = x + 12 + i * (w - 40) / 6
        d.arc([xx, yy, xx + 26, yy + 10], 180, 360, fill=SKY2, width=2)
    # headlands closing the strait
    d.polygon([(x, y + h * .58), (x, y + h * .18), (x + w * .20, y + h * .58)],
              fill=ROCK2)
    d.polygon([(x + w, y + h * .58), (x + w, y + h * .10),
               (x + w * .82, y + h * .58)], fill=ROCK)
    # tanker
    ty = y + h * .60
    d.polygon([(x + w * .26, ty), (x + w * .74, ty), (x + w * .68, ty + 20),
               (x + w * .32, ty + 20)], fill=(36, 38, 48))
    for i, col in enumerate([RED, TEAL, GOLD, NAVY2]):
        xx = x + w * .32 + i * w * .095
        d.rectangle([xx, ty - 16, xx + w * .085, ty], fill=col, outline=INK)
    d.rectangle([x + w * .68, ty - 34, x + w * .74, ty], fill=WHITE, outline=INK)
    smoke(d, x + w * .71, ty - 44, 0.55)
    # mines in the water
    for mx in (0.16, 0.50, 0.86):
        cx, cy = x + w * mx, y + h * .86
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=INK)
        for dx, dy in [(0, -13), (0, 13), (-13, 0), (13, 0), (-9, -9), (9, -9)]:
            d.line([cx, cy, cx + dx, cy + dy], fill=INK, width=2)
    # jet silhouette overhead
    jx, jy = x + w * .58, y + 20
    d.polygon([(jx - 34, jy + 6), (jx + 6, jy), (jx + 38, jy + 4),
               (jx + 8, jy + 8), (jx + 16, jy + 16), (jx + 2, jy + 10),
               (jx - 18, jy + 16), (jx - 12, jy + 8)], fill=NAVY)
    d.line([jx - 52, jy + 10, jx - 36, jy + 7], fill=WHITE, width=2)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def scene_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 104, 112))
    d.polygon([(x, y + h), (x + w * .18, y + 6), (x + w * .82, y + 6),
               (x + w, y + h)], fill=(70, 74, 80))
    d.pieslice([x + w * .16, y + 8, x + w * .84, y + h * 1.55], 180, 360,
               fill=(26, 24, 28))
    d.rectangle([x + w * .16, y + h * .48, x + w * .84, y + h], fill=(26, 24, 28))
    # bus silhouette and flames
    bx, by = x + w * .30, y + h - 14
    d.rounded_rectangle([bx, by - 24, bx + w * .42, by], 6, fill=(214, 170, 70),
                        outline=INK)
    for wx in range(int(bx) + 7, int(bx + w * .42) - 12, 16):
        d.rectangle([wx, by - 19, wx + 11, by - 10], fill=(40, 44, 56))
    for fx in (0.34, 0.50, 0.66):
        cx = x + w * fx
        d.polygon([(cx - 8, by - 22), (cx, by - 42), (cx + 8, by - 22)],
                  fill=(238, 116, 32))
        d.polygon([(cx - 4, by - 22), (cx, by - 34), (cx + 4, by - 22)],
                  fill=(250, 196, 70))
    smoke(d, x + w * .5, y + 13, 0.55, fill=(150, 148, 146))
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(188, 204, 218))
    ground = y + h - 14
    for bx, bw, bh in [(0.04, 30, 40), (0.24, 24, 30), (0.62, 28, 44),
                       (0.82, 26, 34)]:
        xx = x + w * bx
        d.rectangle([xx, ground - bh, xx + bw, ground], fill=(104, 112, 128),
                    outline=INK)
        for wy in range(int(ground - bh) + 7, int(ground) - 8, 13):
            for wx in range(int(xx) + 5, int(xx + bw) - 6, 11):
                d.rectangle([wx, wy, wx + 6, wy + 7], fill=(238, 220, 150))
    # dam wall and water in front
    d.polygon([(x + w * .36, ground), (x + w * .44, ground - 26),
               (x + w * .60, ground - 26), (x + w * .66, ground)], fill=(140, 140, 144),
              outline=INK)
    d.rectangle([x, ground, x + w, y + h], fill=(44, 110, 160))
    starburst(d, x + w * .52, y + 16, 13)
    smoke(d, x + w * .70, y + 14, 0.5)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def scene_sarov(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 216, 222))
    ground = y + h - 14
    d.rectangle([x, ground, x + w, y + h], fill=(110, 138, 96))
    for tx in range(int(x) + 8, int(x + w), 26):  # pine line
        d.polygon([(tx, ground), (tx + 8, ground - 24), (tx + 16, ground)],
                  fill=(52, 96, 58))
    d.rectangle([x + w * .30, ground - 34, x + w * .72, ground],
                fill=(226, 222, 208), outline=INK)
    d.rectangle([x + w * .30, ground - 41, x + w * .72, ground - 34], fill=RED)
    for wx in range(int(x + w * .34), int(x + w * .70) - 8, 16):
        d.rectangle([wx, ground - 26, wx + 9, ground - 14], fill=NAVY2)
    # atom mark over the roof
    cx, cy = x + w * .51, y + 13
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=NAVY)
    for box in ([cx - 18, cy - 6, cx + 18, cy + 6], [cx - 6, cy - 12, cx + 6, cy + 12]):
        d.ellipse(box, outline=NAVY, width=2)
    smoke(d, x + w * .84, y + 15, 0.5)
    starburst(d, x + w * .82, ground - 26, 11)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 182, 196))
    ground = y + h - 12
    d.rectangle([x, ground, x + w, y + h], fill=(96, 116, 132))
    for i in range(26):  # rain
        xx = x + 6 + (i * 37) % int(w - 12)
        yy = y + 4 + (i * 23) % int(h * .55)
        d.line([xx, yy, xx - 4, yy + 11], fill=NAVY2, width=2)
    for tx, tw, th, col in [(0.05, 52, 28, WHITE), (0.34, 60, 36, (236, 226, 204)),
                            (0.66, 52, 27, WHITE)]:
        xx = x + w * tx
        d.polygon([(xx, ground), (xx + tw / 2, ground - th), (xx + tw, ground)],
                  fill=col, outline=INK)
        d.polygon([(xx + tw / 2 - 8, ground), (xx + tw / 2, ground - th * .55),
                   (xx + tw / 2 + 8, ground)], fill=(70, 74, 84))
    for px in (0.18, 0.52, 0.84):  # flood puddles
        d.ellipse([x + w * px - 20, ground + 2, x + w * px + 20, ground + 10],
                  fill=(70, 140, 190))
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def scene_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 228, 188))
    ground = y + h - 12
    d.rectangle([x, ground, x + w, y + h], fill=SAND)
    d.ellipse([x + w - 46, y + 6, x + w - 14, y + 38], fill=(244, 178, 70))
    # ballot drum with a slot, marbles dropping in
    cx = x + w * .44
    d.rectangle([cx - 28, ground - 36, cx + 28, ground], fill=(120, 128, 138),
                outline=INK)
    d.ellipse([cx - 28, ground - 44, cx + 28, ground - 28], fill=(160, 168, 178),
              outline=INK)
    d.rectangle([cx - 12, ground - 39, cx + 12, ground - 35], fill=INK)
    for i, my in enumerate((ground - 60, ground - 50)):
        d.ellipse([cx - 5, my, cx + 5, my + 10], fill=RED if i == 0 else NAVY2,
                  outline=INK)
    for i, px in enumerate((0.10, 0.78, 0.90)):
        person(d, x + w * px, ground - 10, 11,
               [TEAL, RED, NAVY][i])
    # flag stripes on the drum
    for i, col in enumerate([RED, NAVY, GREEN]):
        d.rectangle([cx - 28, ground - 24 + i * 7, cx + 28, ground - 19 + i * 7],
                    fill=col)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def scene_asteroid(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 22, 48))
    for i in range(34):
        sx = x + 5 + (i * 53) % int(w - 10)
        sy = y + 5 + (i * 31) % int(h - 10)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=WHITE)
    # lumpy asteroid, lower right
    cx, cy, r = x + w * .68, y + h * .62, min(w, h) * .30
    pts = [(cx - r, cy - r * .4), (cx - r * .5, cy - r), (cx + r * .4, cy - r * .9),
           (cx + r, cy - r * .2), (cx + r * .8, cy + r * .7), (cx, cy + r),
           (cx - r * .8, cy + r * .6)]
    d.polygon(pts, fill=(150, 128, 104), outline=(220, 200, 168))
    for dx, dy, cr in [(-.3, -.2, .22), (.35, .25, .18), (.05, -.55, .14)]:
        d.ellipse([cx + r * dx - r * cr, cy + r * dy - r * cr,
                   cx + r * dx + r * cr, cy + r * dy + r * cr],
                  fill=(112, 92, 72))
    # probe with dish and sampling arm reaching to the rock
    px, py = x + w * .30, y + h * .34
    d.rectangle([px - 16, py - 11, px + 16, py + 11], fill=GOLD, outline=INK)
    d.pieslice([px - 34, py - 30, px - 2, py + 2], 110, 320, fill=WHITE,
               outline=INK)
    d.rectangle([px - 4, py - 30, px + 4, py - 11], fill=WHITE, outline=INK)
    d.line([px + 14, py + 8, cx - r * .55, cy - r * .55], fill=WHITE, width=3)
    d.ellipse([cx - r * .62, cy - r * .72, cx - r * .42, cy - r * .48],
              fill=RED, outline=WHITE)
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def icon_shield(d, cx, cy, s):
    d.polygon([(cx, cy - s), (cx + s * .8, cy - s * .6), (cx + s * .8, cy + s * .2),
               (cx, cy + s), (cx - s * .8, cy + s * .2), (cx - s * .8, cy - s * .6)],
              fill=TEAL, outline=INK)
    d.line([cx - s * .38, cy, cx - s * .08, cy + s * .36], fill=WHITE, width=4)
    d.line([cx - s * .08, cy + s * .36, cx + s * .44, cy - s * .34],
           fill=WHITE, width=4)


def icon_ball(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK, width=2)
    d.polygon([(cx, cy - r * .38), (cx + r * .36, cy - r * .1),
               (cx + r * .22, cy + r * .32), (cx - r * .22, cy + r * .32),
               (cx - r * .36, cy - r * .1)], fill=INK)
    for dx, dy in [(0, -1), (.95, -.3), (.6, .8), (-.6, .8), (-.95, -.3)]:
        d.line([cx, cy, cx + dx * r, cy + dy * r], fill=INK, width=2)


def icon_dachshund(d, x, y, s=1.0):
    body = (146, 92, 52)
    d.rounded_rectangle([x, y, x + 58 * s, y + 20 * s], 9 * s, fill=body,
                        outline=INK)
    d.ellipse([x + 50 * s, y - 12 * s, x + 76 * s, y + 12 * s], fill=body,
              outline=INK)
    d.polygon([(x + 70 * s, y - 2 * s), (x + 90 * s, y + 3 * s),
               (x + 70 * s, y + 9 * s)], fill=body, outline=INK)
    d.ellipse([x + 86 * s, y, x + 93 * s, y + 7 * s], fill=INK)
    d.ellipse([x + 62 * s, y - 6 * s, x + 68 * s, y], fill=INK)
    d.polygon([(x + 52 * s, y - 10 * s), (x + 62 * s, y - 10 * s),
               (x + 56 * s, y + 14 * s)], fill=(104, 62, 34), outline=INK)
    # Santa hat
    d.polygon([(x + 52 * s, y - 12 * s), (x + 72 * s, y - 14 * s),
               (x + 58 * s, y - 30 * s)], fill=RED, outline=INK)
    d.ellipse([x + 54 * s, y - 34 * s, x + 63 * s, y - 26 * s], fill=WHITE,
              outline=INK)
    for lx in (8, 44):
        d.rectangle([x + lx * s, y + 18 * s, x + (lx + 8) * s, y + 30 * s],
                    fill=body, outline=INK)
    d.line([x + 2 * s, y + 4 * s, x - 14 * s, y - 8 * s], fill=body, width=4)


def btc_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 30, 58), outline=(90, 120, 160))
    for i in range(1, 4):
        yy = y + h * i / 4
        d.line([x + 4, yy, x + w - 4, yy], fill=(40, 70, 110), width=1)
    pts = [(0.03, .16), (.16, .10), (.28, .24), (.40, .20), (.52, .38),
           (.63, .34), (.74, .55), (.85, .68), (.97, .86)]
    line = [(x + w * px, y + h * py) for px, py in pts]
    d.line(line, fill=(255, 120, 110), width=4)
    for px, py in line[::2]:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 190, 90))
    d.polygon([(x + w - 16, y + h - 8), (x + w - 4, y + h - 4),
               (x + w - 12, y + h - 18)], fill=(255, 120, 110))


# ---------------------------------------------------------------- layout
def card(d, x, y, w, kick, head, scene, body):
    yy = kicker(d, x, y, kick)
    yy = headline(d, x, yy, w, head, size=17, leading=19)
    scene(d, x, yy + 4, w, 62)
    text_block(d, x, yy + 70, w, body, sans(13), leading=15, max_lines=4)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=3)

    # ---- masthead
    rule(d, 20, 1004, 16, INK, 3)
    d.text((20, 22), "THE WORLD IN ONE DAY", font=serif_b(43), fill=INK)
    d.text((806, 24), "SATURDAY", font=sans_b(15), fill=RED)
    d.text((806, 43), "5 DECEMBER 2026", font=sans_b(15), fill=INK)
    d.text((806, 62), "29 stories · one page", font=sans(13), fill=MUTED)
    vrule(d, 792, 24, 80)
    d.text((20, 72), "Uneasy: a hostage siege, an execution, and a strait still closed.",
           font=serif(17), fill=NAVY)
    rule(d, 20, 1004, 98, INK, 3)
    rule(d, 20, 1004, 103, RED, 1)

    # ---- lead, left
    lx, lw = 20, 500
    y = kicker(d, lx, 112, "LEAD  ·  PAKISTAN")
    y = headline(d, lx, y, lw, "16 dead as siege ends at Reko Diq copper-gold camp",
                 size=31, leading=34)
    y = text_block(d, lx, y + 4, lw,
                   "Baloch separatist gunmen seized Barrick Mining's camp. "
                   "All seven were killed; eight hostages did not survive.",
                   serif(16), NAVY, leading=20)
    ty = y + 8
    text_block(d, lx, ty, 242,
               "The hostages killed were one Australian, two South Africans "
               "and five Pakistanis; one soldier also died. More than 950 "
               "workers had been secured or rescued from the copper-gold "
               "project, whose promise sits beside local anger over who "
               "benefits from Balochistan's wealth.",
               sans(13), leading=16)
    scene_mine(d, 274, ty, 246, 116)
    caption(d, 274, ty + 120, 246, "Reko Diq camp and terraced pit.")
    fy = 398
    rule(d, lx, lx + lw, fy, RED, 2)
    for i, (num, lab) in enumerate([("8", "hostages killed"),
                                    ("7 + 1", "gunmen, soldier dead"),
                                    ("950+", "workers secured")]):
        xx = lx + i * 168
        d.text((xx, fy + 5), num, font=serif_b(24), fill=RED if i == 0 else NAVY)
        d.text((xx, fy + 34), lab, font=sans_b(12), fill=INK)
    vrule(d, 532, 112, 446)

    # ---- secondaries, right
    rx, rw = 544, 460
    y = kicker(d, rx, 112, "FORT HOOD, TEXAS")
    y = headline(d, rx, y, rw, "First US military execution in 65 years",
                 size=21, leading=28)
    scene_fort(d, rx, y + 6, 170, 84)
    text_block(d, rx + 180, y + 6, rw - 180,
               "Nidal Hasan, who killed 13 at Fort Hood in 2009, was executed "
               "by firing squad at 1.17pm: 14 volunteers, four live rounds, "
               "nine blanks. Fifty-five victims and relatives watched; the "
               "Supreme Court denied a last appeal minutes before.",
               sans(13), leading=16)
    caption(d, rx, y + 94, 170, "Half-staff; empty chair.")
    rule(d, rx, rx + rw, 268, (196, 184, 156), 1)

    y = kicker(d, rx, 276, "STRAIT OF HORMUZ  ·  DOHA FORUM", NAVY)
    y = headline(d, rx, y, rw, "No exceptions on Hormuz",
                 size=23, leading=28)
    scene_hormuz(d, rx, y + 6, 190, 88)
    text_block(d, rx + 200, y + 6, rw - 200,
               "Foreign minister Araghchi offered no discounts to reopen the "
               "strait: Washington must choose \u201cdiplomacy or a new war\u201d. A US "
               "F-16 came down nearby on Friday; a drone boat rescued its "
               "pilot. Iran says friendly fire. Tankers hit off Fujairah; "
               "Indian crew of 33 safe.",
               sans(13), leading=16)
    caption(d, rx, y + 98, 190, "Tanker, mines, jet.")

    # ---- middle row: five illustrated stories
    rule(d, 20, 1004, 450, INK, 2)
    cards = [
        ("FUJIAN, CHINA", "Tunnel fire kills 26 in Fujian",
         scene_tunnel,
         "A truck fire in a highway tunnel killed 26 people, many of them "
         "in a bus. The driver was detained."),
        ("UKRAINE", "Strikes hit Kyiv and a dam",
         scene_kyiv,
         "Strikes hit a Kyiv shopping centre, the Kaniv dam and "
         "Zaporizhzhia; at least 12 died."),
        ("SAROV, RUSSIA", "Blast at nuclear centre kills 5",
         scene_sarov,
         "An explosion and fire at the nuclear weapons research centre "
         "killed five. Officials said radiation was normal."),
        ("GAZA", "Rain floods the tent camps",
         scene_gaza,
         "Heavy rain flooded camps sheltering about 1.4 million displaced "
         "Palestinians. A disaster was declared."),
        ("THE GAMBIA", "A vote cast in marbles",
         scene_gambia,
         "President Adama Barrow seeks a third term against six "
         "challengers. Voters drop marbles into metal drums."),
    ]
    for i, (kick, head, scene, body) in enumerate(cards):
        cx = 20 + i * 198
        card(d, cx, 458, 191, kick, head, scene, body)
        if i:
            vrule(d, cx - 4, 458, 640)

    # ---- markets band
    my = 648
    d.rectangle([20, my, 1004, my + 78], fill=NAVY)
    d.text((34, my + 8), "MARKETS & MACHINES", font=sans_b(13), fill=(255, 205, 110))
    d.text((34, my + 27), "Bitcoin < $41,000", font=serif_b(21), fill=WHITE)
    d.text((34, my + 55), "half its value a month ago", font=sans(13),
           fill=(205, 218, 238))
    btc_chart(d, 248, my + 8, 160, 44)
    d.text((248, my + 56), "TSMC Arizona: $265bn", font=sans_b(13),
           fill=(255, 205, 110))
    stats = [
        ("S&P 500  -1.47%", "7,297; Nasdaq -2.37% amid AI and quantum "
         "encryption fears."),
        ("Nvidia testimony", "Huang: \u201cI don't recall\u201d 138 times in 12 closed "
         "hours; filing delayed."),
        ("Jobs & prices", "US jobs -6,000; jobless 4.0%. Brent $91.63, "
         "gold $3,783."),
    ]
    for i, (head, body) in enumerate(stats):
        xx = 428 + i * 192
        d.text((xx, my + 9), head, font=sans_b(14), fill=(255, 205, 110))
        text_block(d, xx, my + 29, 180, body, sans(13), WHITE, leading=15,
                   max_lines=3)
        if i:
            d.line([xx - 7, my + 10, xx - 7, my + 68], fill=(70, 100, 145), width=1)

    # ---- science and health, left and centre
    sy = 736
    d.text((20, sy), "SCIENCE", font=sans_b(14), fill=NAVY)
    rule(d, 20, 320, sy + 19, NAVY, 2)
    scene_asteroid(d, 20, sy + 26, 116, 82)
    text_block(d, 144, sy + 26, 176,
               "China's Tianwen-2 collected the first samples from asteroid "
               "2016 HO3 (Kamoalewa), the smallest body ever sampled. "
               "Return due 2027.",
               sans(13), leading=16)
    caption(d, 20, sy + 112, 116, "Probe, arm, rock.")

    hx = 336
    d.text((hx, sy), "HEALTH & CLIMATE", font=sans_b(14), fill=TEAL)
    rule(d, hx, 636, sy + 19, TEAL, 2)
    icon_shield(d, hx + 22, sy + 50, 22)
    text_block(d, hx + 54, sy + 26, 246,
               "Generic lenacapavir, a twice-yearly HIV shot about 100% "
               "effective, reaches Zambia at ~$40 a person a year.",
               sans(13), leading=16)
    text_block(d, hx, sy + 92, 300,
               "UN: record El Niño drives floods and fires; suspected "
               "Somalia cholera +60% in 3 weeks.",
               sans(13), leading=16)
    vrule(d, 328, sy, 862)
    vrule(d, 644, sy, 958)

    # science notes strip
    ny = 864
    rule(d, 20, 636, ny, (196, 184, 156), 1)
    notes = [("GAIA", "ESA maps 2 billion stars."),
             ("MARS", "Hidden glaciers in craters."),
             ("40,000 YEARS", "Ivory birds in a German cave.")]
    for i, (head, body) in enumerate(notes):
        xx = 20 + i * 208
        d.text((xx, ny + 6), head, font=sans_b(12), fill=NAVY)
        text_block(d, xx, ny + 22, 196, body, sans(13), leading=15, max_lines=2)

    # ---- briefs rail, right
    bx, bw = 656, 348
    d.text((bx, sy), "THE BRIEFS", font=sans_b(14), fill=RED)
    rule(d, bx, bx + bw, sy + 19, RED, 2)
    briefs = [
        ("Tunisia", "Migrant boat sinks: 23 dead incl. 4 children; 15 rescued."),
        ("Nigeria", "Gunmen kill at least 50 in Plateau State."),
        ("Papua", "Indonesia unrest toll reaches 62."),
        ("Washington", "Bolton gets 6 months over classified material."),
        ("Davos", "Lagarde chosen to lead World Economic Forum."),
        ("Havana", "Plane drops leaflets calling for free elections."),
        ("New Delhi", "RBI raises interest rates 50bp."),
    ]
    yy = sy + 25
    for place, body in briefs:
        d.rectangle([bx, yy + 4, bx + 7, yy + 11], fill=RED)
        yy = text_block(d, bx + 14, yy, bw - 14, place.upper() + " — " + body,
                        sans(13), leading=15, max_lines=2)
        yy += 3

    # ---- sport and a lighter close
    py = 906
    d.rectangle([20, py, 636, 962], fill=PAPER2, outline=(196, 184, 156))
    d.text((30, py + 4), "SPORT & FINALE", font=sans_b(12), fill=RED)
    sport = ["Chelsea 3-0 Liverpool.",
             "Isack Hadjar: first F1 pole, Abu Dhabi.",
             "Irish women 2-0 Poland, Cup bound."]
    for i, line in enumerate(sport):
        xx = 30 + i * 150
        if i == 0:
            icon_ball(d, xx + 11, py + 34, 10)
            text_block(d, xx + 26, py + 20, 120, line, sans(13), leading=15,
                       max_lines=2)
        else:
            text_block(d, xx, py + 20, 142, line, sans(13), leading=15,
                       max_lines=2)
    icon_dachshund(d, 512, py + 20, 0.62)
    caption(d, 486, py + 42, 142, "Zagreb dachshunds.")

    # ---- footer
    rule(d, 20, 1004, 970, INK, 2)
    text_block(d, 20, 976, 700,
               "Sources checked for 5 Dec 2026: BBC · Guardian · DW · AP · CNN · "
               "USA Today · CBS · France 24 · Le Monde · Euronews · SCMP · PBS · "
               "Al Jazeera · CNBC. Casualty figures are officials' early counts.",
               sans(11), MUTED, leading=14)
    d.text((742, 976), "Drawn & typeset by program", font=sans_b(12), fill=INK)
    d.text((742, 993), "1024 x 1024 · no photographs", font=sans(12), fill=MUTED)

    img.save(OUT, optimize=True)
    print(OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
