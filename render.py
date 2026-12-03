#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Deterministic: no network, no clock, no randomness. Every scene is drawn
by hand with Pillow primitives -- no downloaded pictures or screenshots.
The news was researched on 3 December 2026 from Reuters, BBC, CNN and AP;
see NEWS-RESEARCH-20261203.md for the sourcing. Run: python3 render.py
(writes entry.png next to this file)
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/noto"

PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
NAVY_DK = (22, 44, 74)
GREY = (90, 86, 78)
CARD = (255, 253, 247)
RULE = (26, 26, 26)
GOLD = (201, 162, 39)
SEA = (10, 34, 56)


def load_font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = load_font("NotoSerif-Black.ttf", 52)
F_DATE = load_font("NotoSans-Bold.ttf", 20)
F_SUB = load_font("NotoSans-Regular.ttf", 15)
F_KICK = load_font("NotoSans-Bold.ttf", 13)
F_H_LEAD = load_font("NotoSerif-Bold.ttf", 28)
F_H_GRID = load_font("NotoSerif-Bold.ttf", 21)
F_BODY = load_font("NotoSans-Regular.ttf", 15)
F_BODY_SM = load_font("NotoSans-Regular.ttf", 14)
F_ALSO = load_font("NotoSans-Regular.ttf", 14)
F_ALSO_B = load_font("NotoSans-Bold.ttf", 14)
F_FOOT = load_font("NotoSans-Regular.ttf", 13)
F_FOOT_B = load_font("NotoSans-Bold.ttf", 15)


def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap; returns the lines that fit in `max_w` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_para(draw, x, y, text, fnt, max_w, fill, leading=None):
    """Draw a wrapped paragraph; return the y just below its last line."""
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in wrap_text(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def panel(draw, x, y, w, h, fill=CARD, outline=(200, 192, 176)):
    draw.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=1)


def night_sky(draw, x, y, w, h, bg):
    draw.rectangle([x, y, x + w, y + h], fill=bg)
    for sx, sy in [(10, 10), (52, 26), (104, 8), (160, 20), (214, 12), (268, 24),
                   (322, 10), (376, 22), (430, 8), (484, 18), (540, 10)]:
        if sx < w - 4:
            draw.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2],
                         fill=(255, 255, 255))


def scene_kyiv(d, x, y, w, h):
    """Kyiv at night: opera house with columns, embassy block, drone, glow."""
    night_sky(d, x, y, w, h, (16, 20, 44))
    base = y + h
    # opera house: pediment, dome, columns
    ox, ow = x + 18, 150
    d.polygon([(ox, base - 52), (ox + ow // 2, base - 74), (ox + ow, base - 52)],
              fill=(70, 60, 50))
    d.ellipse([ox + ow // 2 - 14, base - 84, ox + ow // 2 + 14, base - 62],
              fill=(90, 78, 64))
    d.rectangle([ox, base - 52, ox + ow, base], fill=(58, 50, 42))
    for cx in range(ox + 12, ox + ow - 8, 24):
        d.rectangle([cx, base - 48, cx + 8, base], fill=(200, 185, 150))
    # embassy block, right of the opera house
    bx = x + w - 190
    d.rectangle([bx, base - 58, x + w - 8, base], fill=(24, 30, 58))
    for wy in range(base - 50, base - 6, 12):
        for wx in range(bx + 8, x + w - 14, 16):
            if (wx + wy) % 31 < 15:
                d.rectangle([wx, wy, wx + 6, wy + 7], fill=(255, 214, 110))
    # drone silhouettes with red lights
    for dx, dy, s in [(330, 26, 14), (430, 40, 12), (520, 20, 13)]:
        d.line([(x + dx - s, y + dy), (x + dx + s, y + dy)],
               fill=(200, 200, 210), width=2)
        d.line([(x + dx, y + dy - 5), (x + dx, y + dy + 5)],
               fill=(200, 200, 210), width=2)
        d.ellipse([x + dx - 2, y + dy - 2, x + dx + 2, y + dy + 2],
                  fill=(255, 60, 50))
    # explosion glow in the street, in front of the embassy block
    ex, ey = x + w - 66, y + h - 26
    for r, col in [(20, (120, 60, 20)), (14, (220, 110, 30)), (8, (255, 190, 80))]:
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=col)
    d.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=(255, 240, 170))


def scene_hormuz(d, x, y, w, h):
    """Strait of Hormuz: dark sea, tanker, projectile arc, flame."""
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    # moon, kept clear of the projectile arc's start (top right)
    d.ellipse([x + 14, y + 8, x + 38, y + 32], fill=(240, 230, 190))
    # sea horizon
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(7, 24, 42))
    for wx in range(x + 8, x + w - 8, 26):
        d.line([(wx, y + h - 18), (wx + 14, y + h - 18)], fill=(60, 110, 150), width=2)
    # tanker: hull, deck, bridge tower
    tx, ty = x + 30, y + h - 52
    d.polygon([(tx, ty + 18), (tx + 210, ty + 18), (tx + 196, ty + 34),
               (tx + 14, ty + 34)], fill=(40, 44, 52))
    d.rectangle([tx + 14, ty, tx + 196, ty + 18], fill=(70, 74, 84))
    d.rectangle([tx + 168, ty - 22, tx + 196, ty], fill=(90, 94, 104))
    for wx in range(tx + 22, tx + 160, 18):
        d.rectangle([wx, ty + 5, wx + 8, ty + 12], fill=(255, 214, 110))
    # projectile arc: a curve falling from the sky onto the tanker
    pts = []
    for t in range(0, 21):
        fx = t / 20.0
        px = x + w - 30 - fx * 170
        py = y + 12 + (fx ** 2) * (h - 64)
        pts.append((px, py))
    for i in range(0, len(pts) - 1, 2):
        d.line([pts[i], pts[i + 1]], fill=(255, 90, 70), width=3)
    # flame burst at impact point
    fx, fy = pts[-1]
    for r, col in [(13, (200, 80, 20)), (8, (255, 150, 40)), (4, (255, 230, 120))]:
        d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=col)


def scene_beijing(d, x, y, w, h):
    """Great Hall: columns, red carpet, Chinese and North Korean flags."""
    d.rectangle([x, y, x + w, y + h], fill=(245, 238, 222))
    # hall facade: pediment + columns
    d.polygon([(x + 60, y + 14), (x + w // 2, y + 2), (x + w - 60, y + 14)],
              fill=(150, 30, 30))
    for cx in range(x + 70, x + w - 70, 44):
        d.rectangle([cx, y + 16, cx + 12, y + h - 22], fill=(200, 180, 140))
    d.rectangle([x + 60, y + h - 22, x + w - 60, y + h - 14], fill=(170, 40, 40))
    # red carpet
    d.polygon([(x + w // 2 - 34, y + h - 14), (x + w // 2 + 34, y + h - 14),
               (x + w // 2 + 52, y + h), (x + w // 2 - 52, y + h)], fill=(185, 28, 28))
    # flags: China (red, stars) left, North Korea (blue-white-red) right
    for fx, flag in [(x + 14, "cn"), (x + w - 46, "kp")]:
        d.rectangle([fx + 14, y + 4, fx + 16, y + h - 24], fill=(120, 120, 120))
        if flag == "cn":
            d.rectangle([fx + 16, y + 4, fx + 46, y + 26], fill=(222, 41, 16))
            d.ellipse([fx + 20, y + 8, fx + 26, y + 14], fill=(255, 222, 0))
            for sx, sy in [(30, 8), (34, 14), (30, 19), (24, 16)]:
                d.ellipse([fx + sx, y + sy, fx + sx + 2, y + sy + 2],
                          fill=(255, 222, 0))
        else:
            d.rectangle([fx, y + 4, fx + 30, y + 26], fill=(255, 255, 255))
            d.rectangle([fx, y + 4, fx + 30, y + 9], fill=(30, 80, 160))
            d.rectangle([fx, y + 21, fx + 30, y + 26], fill=(30, 80, 160))
            d.rectangle([fx, y + 11, fx + 30, y + 19], fill=(220, 30, 30))
            d.ellipse([fx + 11, y + 11, fx + 19, y + 19], fill=(255, 255, 255))
            d.ellipse([fx + 13, y + 13, fx + 17, y + 17], fill=(220, 30, 30))


def scene_senate(d, x, y, w, h):
    """Capitol dome behind a green AI chip with pins."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    # capitol dome silhouette
    cx = x + w // 2
    d.rectangle([cx - 90, y + h - 8, cx + 90, y + h], fill=(120, 130, 145))
    d.ellipse([cx - 42, y + 6, cx + 42, y + 44], fill=(120, 130, 145))
    d.rectangle([cx - 30, y + 24, cx + 30, y + h - 8], fill=(120, 130, 145))
    d.rectangle([cx - 2, y - 2, cx + 2, y + 8], fill=(120, 130, 145))
    # green chip, centre foreground
    chx, chy, chw, chh = x + w // 2 - 58, y + 12, 116, 40
    for px in range(chx + 8, chx + chw - 4, 14):
        d.line([(px, chy - 5), (px, chy)], fill=(40, 90, 50), width=2)
        d.line([(px, chy + chh), (px, chy + chh + 5)], fill=(40, 90, 50), width=2)
    d.rectangle([chx, chy, chx + chw, chy + chh], fill=(20, 120, 70))
    d.rectangle([chx + 10, chy + 8, chx + chw - 10, chy + chh - 8],
                outline=(255, 255, 255), width=2)
    d.text((chx + 34, chy + 12), "AI", font=load_font("NotoSans-Bold.ttf", 16),
           fill=(255, 255, 255))


def scene_delhi(d, x, y, w, h):
    """Parliament colonnade with a big 850."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    # circular parliament drum: colonnade
    cx, cy = x + 96, y + h - 4
    d.ellipse([cx - 78, cy - 44, cx + 78, cy + 6], fill=(180, 150, 110))
    d.rectangle([cx - 78, cy - 26, cx + 78, cy + 2], fill=(160, 130, 92))
    for px in range(cx - 70, cx + 70, 18):
        d.rectangle([px, cy - 24, px + 7, cy], fill=(245, 238, 222))
    d.rectangle([cx - 88, cy - 30, cx + 88, cy - 24], fill=(140, 112, 78))
    # flag pole with saffron-white-green band, outlined so white reads
    d.rectangle([x + w - 66, y + 4, x + w - 64, y + h - 6], fill=(90, 90, 90))
    d.rectangle([x + w - 64, y + 6, x + w - 34, y + 24], outline=(150, 150, 150))
    d.rectangle([x + w - 64, y + 6, x + w - 34, y + 12], fill=(255, 153, 51))
    d.rectangle([x + w - 64, y + 12, x + w - 34, y + 18], fill=(255, 255, 255))
    d.rectangle([x + w - 64, y + 18, x + w - 34, y + 24], fill=(19, 136, 8))
    # big 850
    d.text((x + 240, y + 6), "850", font=load_font("NotoSans-Bold.ttf", 34),
           fill=(185, 28, 28))


def scene_court(d, x, y, w, h):
    """Courthouse columns with a sealed document."""
    d.rectangle([x, y, x + w, y + h], fill=(228, 232, 238))
    # columns
    for cx in range(x + 16, x + 150, 34):
        d.rectangle([cx, y + 8, cx + 12, y + h - 8], fill=(150, 158, 170))
        d.rectangle([cx - 3, y + 4, cx + 15, y + 9], fill=(130, 138, 150))
        d.rectangle([cx - 3, y + h - 12, cx + 15, y + h - 7], fill=(130, 138, 150))
    # document with red seal
    dx, dy = x + w - 150, y + 8
    d.rectangle([dx, dy, dx + 116, dy + 44], fill=(255, 255, 255),
                outline=(120, 120, 120))
    for ly in range(dy + 8, dy + 40, 8):
        d.line([(dx + 10, ly), (dx + 84, ly)], fill=(90, 90, 90), width=1)
    d.ellipse([dx + 88, dy + 22, dx + 106, dy + 40], fill=(185, 28, 28))
    d.text((dx + 94, dy + 27), "2", font=load_font("NotoSans-Bold.ttf", 12),
           fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24  # margin

    # ---------- masthead ----------
    d.text((M, 18), "THE WORLD IN ONE DAY", font=F_TITLE, fill=INK)
    d.text((M, 82), "THURSDAY, 3 DECEMBER 2026", font=F_DATE, fill=RED)
    # globe icon, top right
    gx, gy, gr = 940, 52, 30
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=NAVY, width=3)
    d.ellipse([gx - 12, gy - gr, gx + 12, gy + gr], outline=NAVY, width=2)
    d.line([(gx - gr, gy), (gx + gr, gy)], fill=NAVY, width=2)
    d.arc([gx - gr, gy - 16, gx + gr, gy + 16], 200, 340, fill=NAVY, width=2)
    d.arc([gx - gr, gy - 16, gx + gr, gy + 16], 20, 160, fill=NAVY, width=2)
    d.text((M, 110), "The day's world news, in one picture  ·  Reported 2–3 December 2026",
           font=F_SUB, fill=GREY)
    d.line([(M, 138), (W - M, 138)], fill=RULE, width=3)
    d.line([(M, 143), (W - M, 143)], fill=RULE, width=1)

    # ---------- lead row ----------
    ly, lh = 154, 272
    # left: Ukraine lead card
    lx, lw = M, 616
    panel(d, lx, ly, lw, lh)
    scene_kyiv(d, lx + 1, ly + 1, lw - 2, 104)
    ty = ly + 114
    d.text((lx + 16, ty), "UKRAINE", font=F_KICK, fill=RED)
    ty += 20
    ty = draw_para(d, lx + 16, ty, "25 killed as Russia pounds Ukraine",
                   F_H_LEAD, lw - 32, INK, leading=32)
    ty += 2
    ty = draw_para(d, lx + 16, ty,
                   "A day of Shahed drone strikes killed at least 25 people across "
                   "Ukraine, officials said. A drone came down beside Germany's "
                   "embassy in Kyiv, shattering its windows and damaging the "
                   "National Opera, where a musician was killed. Six died at a bus "
                   "station in Kharkiv.",
                   F_BODY, lw - 32, INK)
    draw_para(d, lx + 16, ty + 4,
              "At NATO talks, Marco Rubio warned the war risks spreading.",
              F_BODY, lw - 32, INK)

    # right: Gulf dark card
    rx, rw = 656, 344
    d.rectangle([rx, ly, rx + rw, ly + lh], fill=NAVY)
    scene_hormuz(d, rx + 1, ly + 1, rw - 2, 104)
    ty = ly + 114
    d.text((rx + 16, ty), "GULF", font=F_KICK, fill=(255, 214, 110))
    ty += 20
    ty = draw_para(d, rx + 16, ty, "Ships hit at Hormuz; missile at Riyadh downed",
                   F_H_GRID, rw - 32, (255, 255, 255), leading=25)
    ty += 2
    draw_para(d, rx + 16, ty,
              "A projectile hit an LNG carrier in the Strait of Hormuz, UKMTO "
              "said; two tankers caught fire after hitting mines, Iran says. A "
              "coalition shot down a Houthi missile aimed at Riyadh.",
              F_BODY_SM, rw - 32, (235, 240, 248))

    # ---------- 2x2 grid ----------
    gy, gh, gap = 442, 178, 16
    gw = (W - 2 * M - gap) // 2  # 480
    grid = [
        (M, gy, "KIM IN BEIJING", "Kim's first state visit to China",
         "Kim Jong Un held tea talks with Xi Jinping at Zhongnanhai on "
         "Wednesday, pledging closer ties, then left Beijing for Tianjin. "
         "The first state visit by a North Korean leader since Kim Il Sung "
         "in 1982.", scene_beijing),
        (M + gw + gap, gy, "NVIDIA", "Nvidia chief faces the Senate today",
         "Jensen Huang testifies in public at 10:00 ET on AI chip export "
         "controls, after Republicans said he was evasive in a closed-door "
         "House session on Tuesday. Lawmakers say he acknowledged chips "
         "were smuggled into China.", scene_senate),
        (M, gy + gh + gap, "INDIA", "India votes on an 850-seat parliament",
         "The Rajya Sabha votes today on raising the Lok Sabha to 850 seats "
         "and bringing in a one-third women's quota. The lower house passed "
         "the package on Tuesday, 363–166; the government needs 163 of 244 "
         "votes.", scene_delhi),
        (M + gw + gap, gy + gh + gap, "EPSTEIN", "Senate passes second Epstein files bill",
         "The US Senate unanimously passed a bill on Wednesday letting "
         "survivors, states and Congress sue the Justice Department over "
         "withheld Epstein records. It now goes to President Trump. The "
         "House passed it 419–4 on Tuesday.", scene_court),
    ]
    for x, y, kick, head, body, scene in grid:
        panel(d, x, y, gw, gh)
        scene(d, x + 1, y + 1, gw - 2, 56)
        ty = y + 60
        d.text((x + 14, ty), kick, font=F_KICK, fill=RED)
        ty += 16
        ty = draw_para(d, x + 14, ty, head, F_H_GRID, gw - 28, INK, leading=22)
        draw_para(d, x + 14, ty + 2, body, F_BODY_SM, gw - 28, INK, leading=17)

    # ---------- ALSO strip ----------
    ay, ah = 828, 92
    d.rectangle([M, ay, W - M, ay + ah], fill=(20, 20, 20))
    d.text((M + 14, ay + 10), "ALSO", font=F_ALSO_B, fill=(255, 214, 110))
    also = [
        ("MAURITANIA", "More than 100 feared dead after a migrant boat disaster "
         "off Mauritania, IOM said. A local toll of 224 is unconfirmed."),
        ("SPACE", "The Pentagon confirmed China tested a kinetic space weapon in "
         "orbit in late October. Beijing has not confirmed it."),
        ("SHADOW FLEET", "An EU force boarded a suspected Russian 'shadow fleet' "
         "tanker in the Arabian Sea — the first such EU boarding."),
    ]
    ax = M + 86
    colw = (W - M - ax - 14) // 3
    for i, (k, t) in enumerate(also):
        cx = ax + i * colw
        d.text((cx, ay + 10), k, font=F_ALSO_B, fill=(255, 255, 255))
        draw_para(d, cx, ay + 30, t, F_ALSO, colw - 16, (225, 225, 225), leading=18)

    # ---------- footer ----------
    fy = 936
    d.line([(M, fy), (W - M, fy)], fill=RULE, width=1)
    d.text((M, fy + 10), "Sources: Reuters \u00b7 BBC \u00b7 CNN \u00b7 AP",
           font=F_FOOT_B, fill=INK)
    draw_para(d, M, fy + 32,
              "Reported 2–3 December 2026. Figures as reported that day; "
              "claims by the warring sides are unverified.",
              F_FOOT, 700, GREY, leading=17)
    d.text((W - M - 210, fy + 10), "3 DECEMBER 2026", font=F_FOOT_B, fill=RED)

    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
