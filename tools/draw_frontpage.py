#!/usr/bin/env python3
"""Draw the news-image-20261203 front page: one 1024x1024 PNG summing up
Thursday 3 December 2026's world news. Deterministic: no network, no clock,
no randomness. Run: python3 tools/draw_frontpage.py  -> writes entry.png
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (158, 24, 24)
BLUE = (24, 58, 110)
GREY = (92, 88, 80)
NIGHT = (18, 28, 52)
GOLD = (176, 132, 32)
SEA = (28, 68, 96)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, width, fill=INK, leading=None):
    lh = leading or int(f.size * 1.28)
    for line in wrap(d, text, f, width):
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def rule(d, x0, y, x1, w=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 36  # margin
R = W - M

# ---- masthead ----
d.text((W // 2, 30), "THE WORLD TODAY", font=font(SERIF, 84),
       fill=INK, anchor="ma")
rule(d, M, 128, R, 4)
rule(d, M, 134, R, 1)
d.text((W // 2, 142), "THURSDAY  ·  3 DECEMBER 2026",
       font=font(SANS_B, 30), fill=RED, anchor="ma")
d.text((W // 2, 180), "THE DAY'S NEWS IN ONE PAGE",
       font=font(SANS, 19), fill=GREY, anchor="ma")
rule(d, M, 212, R, 2)

# ---- lead story: Kyiv strikes + NATO warning ----
LY = 230
d.text((M, LY), "24 KILLED AS DRONES", font=font(SERIF, 44), fill=INK)
d.text((M, LY + 50), "HIT KYIV", font=font(SERIF, 44), fill=INK)
d.text((M, LY + 100), "NATO WARNS WAR MAY SPREAD", font=font(SERIF, 32), fill=INK)
d.text((M, LY + 148), "UKRAINE  ·  BRUSSELS", font=font(SANS_B, 18), fill=RED)
para(d, M, LY + 176,
     "Russian daytime strikes kill 24 across Ukraine, 10 in "
     "Kyiv; a drone hits near the Opera House and damages "
     "the German Embassy. At NATO, Rubio warns the war "
     "could 'metastasize' beyond Ukraine.",
     font(SANS, 21), 560, leading=27)

# lead illustration: dusk skyline, drones, explosion
ix0, iy0, ix1, iy1 = 640, 230, R, 452
d.rectangle([ix0, iy0, ix1, iy1], fill=NIGHT)
for sx, sy, sr in [(720, 268, 2), (780, 248, 2), (838, 262, 2),
                   (905, 244, 2), (950, 280, 2), (700, 300, 1), (860, 300, 1),
                   (930, 320, 2), (660, 330, 1)]:
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 255, 255))
# skyline
for bx, bw, bh in [(0, 52, 70), (58, 40, 100), (104, 60, 56), (170, 44, 88),
                   (220, 52, 64), (278, 46, 96)]:
    d.rectangle([ix0 + bx, iy1 - bh, ix0 + bx + bw, iy1], fill=(38, 44, 66))
    for wy in range(iy1 - bh + 8, iy1 - 8, 14):
        for wx in range(ix0 + bx + 8, ix0 + bx + bw - 6, 14):
            d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 214, 110))
# explosion over the skyline
cx, cy = 800, 330
for ang in range(0, 360, 30):
    r = 36 if ang % 60 == 0 else 22
    x2 = cx + r * math.cos(math.radians(ang))
    y2 = cy + r * math.sin(math.radians(ang)) * 0.8
    d.polygon([(cx, cy), (x2, y2),
               (cx + 12 * math.cos(math.radians(ang + 30)),
                cy + 12 * math.sin(math.radians(ang + 30)) * 0.8)],
              fill=GOLD)
d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 220, 120))
# drone silhouette
d.polygon([(880, 262), (950, 262), (940, 272), (890, 272)], fill=(150, 150, 160))
d.line([(876, 258), (954, 258)], fill=(180, 180, 190), width=3)
d.ellipse([872, 254, 884, 262], fill=(180, 180, 190))
d.ellipse([946, 254, 958, 262], fill=(180, 180, 190))
d.text((ix0 + 8, iy0 + 8), "DRONES OVER KYIV",
       font=font(SANS_B, 13), fill=(255, 255, 255))

rule(d, M, 536, R, 2)

# ---- row 2: two columns ----
RY = 552
CW = (R - M - 24) // 2

# left: Epstein files bill
x = M
d.text((x, RY), "EPSTEIN FILES BILL PASSES", font=font(SERIF, 26), fill=INK)
py0, py1 = RY + 40, RY + 120
d.rectangle([x, py0, x + CW, py1], fill=(58, 74, 96))
# Capitol dome
dome_cx = x + CW // 2
d.rectangle([x + 60, py1 - 26, x + CW - 60, py1], fill=(232, 228, 218))
d.rectangle([x + 110, py1 - 44, x + CW - 110, py1 - 26], fill=(232, 228, 218))
d.pieslice([dome_cx - 42, py0 + 2, dome_cx + 42, py1 - 20], 180, 360,
           fill=(232, 228, 218))
for cx2 in range(x + 70, x + CW - 60, 22):
    d.rectangle([cx2, py1 - 22, cx2 + 8, py1 - 10], fill=(58, 74, 96))
para(d, x, RY + 130,
     "The US Senate passes a second Epstein files bill "
     "unanimously; the House voted 419-4. It now sits on "
     "President Trump's desk.",
     font(SANS, 19), CW, leading=25)

# right: climate 2C
x = M + CW + 24
d.text((x, RY), "PLANET PASSES 2°C", font=font(SERIF, 26), fill=INK)
d.rectangle([x, py0, x + CW, py1], fill=(158, 40, 32))
# thermometer
tx = x + 60
d.rectangle([tx, py0 + 12, tx + 22, py1 - 26], fill=(255, 255, 255))
d.rectangle([tx + 4, py0 + 30, tx + 18, py1 - 30], fill=(200, 60, 40))
d.ellipse([tx - 8, py1 - 40, tx + 30, py1 - 2], fill=(200, 60, 40))
d.ellipse([tx - 8, py1 - 40, tx + 30, py1 - 2], outline=(255, 255, 255), width=2)
d.text((x + 120, py0 + 14), "+2.05°C", font=font(SANS_B, 34), fill=(255, 255, 255))
d.text((x + 120, py0 + 52), "NOVEMBER 2026",
       font=font(SANS_B, 16), fill=(255, 220, 200))
para(d, x, RY + 130,
     "November is the first month ever more than 2°C "
     "above pre-industrial levels, Copernicus data show — "
     "a record jump, driven by El Niño.",
     font(SANS, 19), CW, leading=25)

rule(d, M, 768, R, 2)

# ---- row 3: three columns ----
TY = 784
TCW = (R - M - 48) // 3
cols = [
    ("BOAT SINKS: 224 DEAD", BLUE, "SEA  ·  MAURITANIA",
     "A migrant boat from Senegal capsizes off Nouadhibou; "
     "224 of 395 aboard die, 171 survive."),
    ("CHESS: GAME 7 DRAWN", BLUE, "WORLD TITLE  ·  GAME 7",
     "Gukesh draws Game 7 with Sindarov, who still leads "
     "the world championship match."),
    ("EU BOARDS SHADOW TANKER", BLUE, "ARABIAN SEA",
     "EU forces board the sanctioned tanker Soufia 1, "
     "confirming it sails flagless."),
]
for i, (head, colour, kick, body) in enumerate(cols):
    x = M + i * (TCW + 24)
    d.rectangle([x, TY, x + TCW, TY + 8], fill=colour)
    y = para(d, x, TY + 18, head, font(SANS_B, 20), TCW, leading=25)
    d.text((x, y + 2), kick, font=font(SANS_B, 13), fill=RED)
    para(d, x, y + 22, body, font(SANS, 17), TCW, leading=23)

rule(d, M, 940, R, 2)

# ---- footer: also today ----
d.text((M, 952), "ALSO TODAY", font=font(SANS_B, 18), fill=RED)
para(d, M, 976,
     "Spotify Wrapped 2026 out — Bad Bunny top artist again  ·  "
     "Sinner out of the Australian Open after knee surgery  ·  "
     "Pantone's Aqua Splash show opens today in Miami  ·  "
     "UK Parliament bans smart glasses on its grounds",
     font(SANS, 16), R - M, leading=21)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
