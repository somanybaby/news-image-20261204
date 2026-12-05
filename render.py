#!/usr/bin/env python3
"""Renderer for news-image-20261204: one PNG front page for Friday 4 Dec 2026.

Pillow only, no network, no outside assets. Layout, copy and every drawn
mark are fixed in this file, so two runs write identical bytes.
Run from this folder:  python3 render.py   (writes entry.png beside it)
"""

from PIL import Image, ImageDraw, ImageFont

S = 1024
PAPER = (246, 241, 229)
CARD = (252, 250, 243)
INK = (24, 26, 33)
SUB = (92, 96, 110)
EDGE = (199, 190, 168)
RED = (188, 42, 31)
NAVY = (25, 53, 97)
TEAL = (13, 113, 105)
GOLD = (171, 118, 20)
GREEN = (40, 118, 62)
VIOLET = (96, 64, 140)
SEA = (214, 230, 238)
LAND = (233, 220, 188)

FD = "/usr/share/fonts/truetype/noto/"
SERIF = FD + "NotoSerif-Black.ttf"
BLACK = FD + "NotoSans-Black.ttf"
XB = FD + "NotoSans-ExtraBold.ttf"
BOLD = FD + "NotoSans-Bold.ttf"
SEMI = FD + "NotoSans-SemiBold.ttf"
REG = FD + "NotoSans-Regular.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def tw(d, s, fnt):
    b = d.textbbox((0, 0), s, font=fnt)
    return b[2] - b[0]


def wrap(d, s, fnt, max_w):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if tw(d, t, fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, s, fnt, fill, max_w, leading):
    for ln in wrap(d, s, fnt, max_w):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def card(d, box, fill=CARD):
    d.rounded_rectangle(box, radius=8, fill=fill, outline=EDGE, width=2)


def kicker(d, x, y, s, color):
    d.rectangle([x, y + 2, x + 10, y + 20], fill=color)
    d.text((x + 17, y), s, font=f(XB, 16), fill=color)


def headline(d, x, y, s, size, max_w, leading=None):
    return para(d, x, y, s, f(BLACK, size), INK, max_w, leading or size + 5)


def stat(d, x, y, big, small, color, big_size=40):
    d.text((x, y), big, font=f(BLACK, big_size), fill=color)
    d.text((x + 2, y + big_size + 4), small, font=f(SEMI, 14), fill=SUB)
    return y + big_size + 24


def masthead(d):
    d.text((28, 22), "THE WORLD IN ONE DAY", font=f(SERIF, 52), fill=INK)
    d.text((30, 82), "FRIDAY, DECEMBER 4, 2026", font=f(BLACK, 21), fill=RED)
    sub = "Mines claimed in Hormuz  •  AI shares slide  •  A blast at Russia's atom city"
    d.text((30, 108), sub, font=f(SEMI, 16), fill=SUB)
    d.rectangle([28, 134, 996, 138], fill=INK)
    d.rectangle([28, 142, 996, 144], fill=RED)


def tanker(d, x, y, scale=1.0, flame=False):
    w, h = int(46 * scale), int(13 * scale)
    d.polygon([(x, y + h), (x + 6, y), (x + w - 8, y), (x + w, y + h)], fill=NAVY)
    d.rectangle([x + int(30 * scale), y - int(8 * scale),
                 x + int(38 * scale), y], fill=NAVY)
    if flame:
        fx, fy = x + int(14 * scale), y - int(16 * scale)
        d.polygon([(fx, fy + 16), (fx + 7, fy), (fx + 14, fy + 16)], fill=RED)
        d.polygon([(fx + 4, fy + 16), (fx + 7, fy + 6), (fx + 10, fy + 16)],
                  fill=(240, 160, 40))


def mine(d, x, y, r=7):
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        d.line([x, y, x + dx * (r + 5), y + dy * (r + 5)], fill=RED, width=3)
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED)


def strait_map(d, box):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=8, fill=SEA, outline=EDGE, width=2)
    d.polygon([(x0, y0), (x1, y0), (x1, y0 + 46), (x0 + 150, y0 + 84),
               (x0, y0 + 66)], fill=LAND)
    d.polygon([(x0, y1), (x1, y1), (x1, y1 - 40), (x0 + 190, y1 - 78),
               (x0, y1 - 58)], fill=LAND)
    d.text((x0 + 12, y0 + 8), "IRAN", font=f(XB, 15), fill=INK)
    d.text((x1 - 62, y1 - 26), "OMAN", font=f(XB, 15), fill=INK)
    d.text((x0 + 12, y1 - 26), "GULF", font=f(SEMI, 13), fill=NAVY)
    d.text((x1 - 96, y0 + 8), "ARABIAN SEA", font=f(SEMI, 13), fill=NAVY)
    tanker(d, x0 + 44, y0 + 96, 1.0, flame=True)
    tanker(d, x0 + 140, y0 + 78, 0.9, flame=True)
    tanker(d, x0 + 232, y0 + 104, 1.0, flame=True)
    mine(d, x0 + 116, y0 + 118)
    mine(d, x0 + 206, y0 + 96)
    mine(d, x0 + 292, y0 + 122)
    d.arc([x0 + 22, y0 + 112, x0 + 72, y0 + 146], 300, 160, fill=TEAL, width=4)
    d.polygon([(x0 + 24, y0 + 122), (x0 + 14, y0 + 134), (x0 + 34, y0 + 136)],
              fill=TEAL)
    d.text((x0 + 86, y1 - 52), "3 hit (Iran says)  •  2 turned back",
            font=f(BOLD, 14), fill=INK)


def lead(d):
    card(d, [28, 156, 996, 372])
    kicker(d, 48, 170, "LEAD STORY  •  ENERGY & THE GULF", RED)
    headline(d, 48, 194, "Iran says mines hit 3 tankers in Hormuz", 32, 520)
    para(d, 48, 264,
         "Tehran's Revolutionary Guards said three oil tankers struck "
         "naval mines overnight and burned; two more turned back. "
         "Reuters could not verify the claim — no ships were named.",
         f(REG, 17), INK, 520, 23)
    d.text((48, 338), "~1/4 of seaborne oil", font=f(BLACK, 19), fill=RED)
    d.text((290, 338), "Brent $91.44 -1.61%", font=f(BLACK, 19), fill=NAVY)
    strait_map(d, [596, 176, 976, 352])
    d.rounded_rectangle([806, 186, 966, 214], radius=5, fill=RED)
    d.text((822, 191), "UNVERIFIED CLAIM", font=f(XB, 15), fill=(255, 255, 255))


def chip_icon(d, x, y):
    d.rounded_rectangle([x, y, x + 54, y + 54], radius=7, outline=NAVY, width=5)
    d.rectangle([x + 16, y + 16, x + 38, y + 38], fill=NAVY)
    for i in range(4):
        px = x + 8 + i * 13
        d.line([px, y - 9, px, y], fill=NAVY, width=4)
        d.line([px, y + 54, px, y + 63], fill=NAVY, width=4)
        py = y + 8 + i * 13
        d.line([x - 9, py, x, py], fill=NAVY, width=4)
        d.line([x + 54, py, x + 63, py], fill=NAVY, width=4)
    pts = [(x + 76, y + 6), (x + 100, y + 20), (x + 118, y + 14), (x + 142, y + 40)]
    d.line(pts, fill=RED, width=5)
    d.polygon([(x + 142, y + 40), (x + 128, y + 38), (x + 140, y + 27)], fill=RED)


def ai_card(d):
    card(d, [28, 386, 560, 606])
    kicker(d, 48, 398, "MARKETS  •  THE AI TRADE", NAVY)
    headline(d, 48, 422, "Nvidia filing delay rattles AI stocks", 26, 320)
    chip_icon(d, 410, 426)
    para(d, 48, 486,
         "Nvidia fell 7.8% after reports it will delay its quarterly "
         "filing; OpenAI revenue ran ~20% below its Q4 target. "
         "Bitcoin broke $50,000 for the first time in two years.",
         f(REG, 16), INK, 492, 22)
    stat(d, 48, 556, "-2.37%", "Nasdaq  •  24,186.78", RED, 24)
    stat(d, 216, 556, "-1.47%", "S&P 500  •  7,297", RED, 24)
    stat(d, 384, 556, "<$50k", "Bitcoin  •  2-yr low", RED, 24)


def atom_icon(d, x, y):
    d.ellipse([x + 22, y + 22, x + 34, y + 34], fill=RED)
    d.ellipse([x, y + 14, x + 56, y + 42], outline=RED, width=4)
    d.ellipse([x + 14, y, x + 42, y + 56], outline=RED, width=4)
    d.line([x + 4, y + 6, x + 52, y + 50], fill=RED, width=4)
    d.line([x + 52, y + 6, x + 4, y + 50], fill=RED, width=4)


def sarov_card(d):
    card(d, [574, 386, 996, 606])
    kicker(d, 594, 398, "RUSSIA  •  NUCLEAR SAFETY", RED)
    headline(d, 594, 422, "Blast kills 5 at Russia's atom city", 26, 260)
    atom_icon(d, 884, 420)
    para(d, 594, 486,
         "A gunpowder charge self-detonated at Sarov, the "
         "closed nuclear-weapons city (Arzamas-16). "
         "Radiation is normal, Moscow says.",
         f(REG, 16), INK, 382, 22)
    stat(d, 594, 552, "5", "workers killed", RED, 28)
    d.rounded_rectangle([690, 560, 822, 592], radius=6, fill=GREEN)
    d.text((706, 566), "NO LEAK", font=f(XB, 17), fill=(255, 255, 255))
    d.text((842, 564), "Finland: no", font=f(SEMI, 13), fill=SUB)
    d.text((842, 580), "radiation found", font=f(SEMI, 13), fill=SUB)


def fake_stamp(img, cx, cy):
    stamp = Image.new("RGBA", (150, 52), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rounded_rectangle([3, 3, 147, 49], radius=7, outline=RED, width=5)
    sd.text((28, 8), "FAKE", font=f(BLACK, 28), fill=RED)
    rot = stamp.rotate(12, expand=True, resample=Image.BICUBIC)
    img.paste(rot, (cx - rot.width // 2, cy - rot.height // 2), rot)


def russia_card(d):
    card(d, [28, 620, 640, 806])
    kicker(d, 48, 632, "EUROPE  •  UKRAINE WAR", VIOLET)
    headline(d, 48, 656, "Moscow rows with London & Paris over 'fake' call", 25, 372)
    para(d, 48, 716,
             "Russia summoned both ambassadors over a transcript "
             "it calls proof of a plot. London and Paris say "
             "forgery; Kyiv was hit again on Friday.",
             f(REG, 16), INK, 388, 22)
    d.text((48, 784), "2 dead  •  11 wounded in Kyiv", font=f(BLACK, 18), fill=RED)
    d.rounded_rectangle([448, 656, 620, 706], radius=10, fill=(238, 240, 246),
                        outline=EDGE, width=2)
    d.polygon([(468, 706), (468, 720), (488, 706)], fill=(238, 240, 246))
    d.text((466, 672), "the “Oct 16 call”", font=f(SEMI, 15), fill=SUB)
    d.text((448, 762), "EU aid ~€1.79bn reported", font=f(BOLD, 14), fill=NAVY)


def papua_card(d):
    card(d, [654, 620, 996, 806])
    kicker(d, 674, 632, "ASIA  •  INDONESIA", GOLD)
    headline(d, 674, 656, "Papua unrest toll reaches 62", 25, 252)
    para(d, 674, 718,
             "Riots followed the Dec 1 anniversary; "
             "39 died in Wamena alone.",
             f(REG, 16), INK, 302, 22)
    stat(d, 674, 758, "62", "dead  •  69 injured", RED, 22)
    stat(d, 806, 758, "11,111", "displaced", NAVY, 22)
    fx, fy = 940, 656
    d.polygon([(fx, fy + 44), (fx + 12, fy + 10), (fx + 24, fy + 44)], fill=RED)
    d.polygon([(fx + 7, fy + 44), (fx + 12, fy + 24), (fx + 17, fy + 44)],
              fill=(240, 160, 40))
    d.rectangle([fx - 8, fy + 44, fx + 32, fy + 52], fill=INK)


def train_icon(d, x, y):
    d.rounded_rectangle([x, y, x + 64, y + 44], radius=9, outline=TEAL, width=5)
    d.rectangle([x + 9, y + 10, x + 55, y + 24], fill=TEAL)
    d.ellipse([x + 14, y + 30, x + 22, y + 38], fill=TEAL)
    d.ellipse([x + 42, y + 30, x + 50, y + 38], fill=TEAL)
    d.line([x - 6, y + 52, x + 70, y + 52], fill=INK, width=4)


def kim_card(d):
    card(d, [28, 820, 348, 972])
    kicker(d, 46, 830, "EAST ASIA", TEAL)
    headline(d, 46, 852, "Kim rides home from Beijing", 20, 212)
    train_icon(d, 262, 852)
    para(d, 46, 902,
         "The first state visit to China in 44 years ended "
         "with ties hailed at a “new higher stage”.",
         f(REG, 15), INK, 284, 20)


def plane_icon(d, x, y):
    d.polygon([(x, y + 26), (x + 44, y + 10), (x + 66, y + 4),
               (x + 52, y + 20), (x + 66, y + 34), (x + 44, y + 28),
               (x + 14, y + 36)], fill=GREEN)
    d.line([x + 8, y + 44, x + 62, y + 44], fill=INK, width=3)


def venezuela_card(d):
    card(d, [362, 820, 682, 972])
    kicker(d, 380, 830, "LATIN AMERICA", GREEN)
    headline(d, 380, 852, "Exiled winner returns to Caracas", 20, 212)
    plane_icon(d, 596, 852)
    para(d, 380, 902,
         "González, 77, flew home after 27 months in Spain "
         "to crowds and a pledge to free prisoners.",
         f(REG, 15), INK, 284, 20)


def dome_icon(d, x, y):
    d.arc([x, y, x + 64, y + 52], 180, 360, fill=NAVY, width=5)
    d.line([x + 32, y - 8, x + 32, y + 6], fill=NAVY, width=4)
    d.rectangle([x - 4, y + 26, x + 68, y + 32], fill=NAVY)
    for i in range(4):
        px = x + 6 + i * 16
        d.line([px, y + 32, px, y + 48], fill=NAVY, width=4)


def mideast_card(d):
    card(d, [696, 820, 996, 972])
    kicker(d, 714, 830, "MIDDLE EAST", NAVY)
    headline(d, 714, 852, "Israel nears a new government", 20, 204)
    dome_icon(d, 918, 852)
    para(d, 714, 902,
         "Eisenkot: 48 seats to Netanyahu's 53; deadline "
         "Dec 6. Beirut clashed; Gaza flooded.",
         f(REG, 15), INK, 264, 20)


def ticker(d):
    d.rectangle([28, 984, 996, 986], fill=INK)
    line1 = ("BRIEFS  •  US jobs -6,000 in Nov (expected +90,000), jobless 4.0%   •   "
             "Nikkei -1,680, below 60,000   •   Syrian navy chief + 3 killed at Saudi base")
    line2 = ("World's largest wildlife crossing opens over LA's 101 ($114m, 10 lanes)   •   "
             "Nepal declares 3,915 flood-missing dead   •   Pallister wins 1,500m gold")
    d.text((28, 990), line1, font=f(SEMI, 12), fill=INK)
    d.text((28, 1006), line2, font=f(SEMI, 12), fill=SUB)


def main():
    img = Image.new("RGB", (S, S), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    lead(d)
    ai_card(d)
    sarov_card(d)
    russia_card(d)
    papua_card(d)
    kim_card(d)
    venezuela_card(d)
    mideast_card(d)
    fake_stamp(img, 534, 726)
    d = ImageDraw.Draw(img)
    ticker(d)
    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
