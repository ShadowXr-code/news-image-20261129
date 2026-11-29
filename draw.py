#!/usr/bin/env python3
"""Draw the front page of THE WORLD IN ONE DAY for Sunday 29 November 2026.

A newspaper front page drawn with PIL: masthead and date, a lead story
on the tanker fire in the Strait of Hormuz, then Spain's election,
Trump and Putin, SpaceX's Starmind approval, Black Friday spending,
and an also-today strip. Every fact is as reported on 29 November 2026.
Run: python3 draw.py  -> writes entry.png (1024x1024) in this directory.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 34
CW = W - 2 * M

PAPER = (246, 240, 226)
INK = (24, 24, 24)
RED = (176, 32, 32)
GREY = (88, 88, 88)
SEA = (38, 68, 92)
SKY = (198, 212, 222)
ORANGE = (228, 108, 28)
YELLOW = (233, 179, 58)
GREEN = (46, 139, 87)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text(d, x, y, lines, fnt, fill=INK, lh=None):
    if lh is None:
        lh = int(fnt.size * 1.22)
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(d, x0, x1, y, width=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ------------------------------------------------------------------ icons
def icon_ballot(d, x, y, s=28):
    d.rectangle([x + 2, y + s * 0.38, x + s - 2, y + s - 2],
                outline=INK, width=2, fill=(255, 255, 255))
    d.line([(x + s * 0.22, y + s * 0.16), (x + s * 0.45, y + s * 0.34),
            (x + s * 0.88, y)], fill=RED, width=3)


def icon_globe(d, x, y, s=28):
    d.ellipse([x + 1, y + 1, x + s - 1, y + s - 1], outline=INK, width=2)
    d.ellipse([x + s * 0.30, y + 1, x + s * 0.70, y + s - 1],
              outline=INK, width=2)
    d.line([(x + 1, y + s * 0.5), (x + s - 1, y + s * 0.5)],
           fill=INK, width=2)


def icon_satellite(d, x, y, s=28):
    d.rectangle([x + s * 0.38, y + s * 0.30, x + s * 0.62, y + s * 0.70],
                fill=INK)
    d.rectangle([x, y + s * 0.38, x + s * 0.32, y + s * 0.62],
                outline=INK, width=2, fill=(120, 160, 200))
    d.rectangle([x + s * 0.68, y + s * 0.38, x + s, y + s * 0.62],
                outline=INK, width=2, fill=(120, 160, 200))
    d.line([(x + s * 0.5, y + s * 0.70), (x + s * 0.5, y + s)],
           fill=INK, width=2)


def icon_tag(d, x, y, s=28):
    d.polygon([(x, y + s * 0.25), (x + s * 0.55, y),
               (x + s, y + s * 0.45), (x + s * 0.45, y + s)],
              fill=YELLOW, outline=INK)
    d.ellipse([x + s * 0.58, y + s * 0.22, x + s * 0.72, y + s * 0.36],
              fill=PAPER, outline=INK)


# ------------------------------------------------------- lead illustration
def draw_hormuz(d, x, y, w, h):
    """A burning tanker in the Strait of Hormuz, with a Brent price box."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.polygon([(x, y + h * 0.32), (x + w * 0.30, y + h * 0.18),
               (x + w * 0.60, y + h * 0.32), (x + w, y + h * 0.22),
               (x + w, y + h * 0.36), (x, y + h * 0.36)],
              fill=(138, 148, 138))
    d.rectangle([x, y + h * 0.36, x + w, y + h], fill=SEA)
    for i in range(5):
        yy = y + h * (0.48 + 0.10 * i)
        d.line([(x + 12, yy), (x + w - 12, yy)], fill=(72, 106, 136), width=2)
    # tanker hull, deck and funnel — larger and lower, so the flames
    # stay inside the strip (cy is the waterline, flames rise to y + 5)
    cx, cy, s = x + w * 0.30, y + h * 0.75, 84
    d.polygon([(cx - s, cy), (cx + s, cy), (cx + s * 0.85, cy + s * 0.26),
               (cx - s * 0.85, cy + s * 0.26)], fill=INK)
    d.rectangle([cx - s * 0.55, cy - s * 0.26, cx + s * 0.55, cy],
                fill=(62, 62, 62))
    d.rectangle([cx + s * 0.32, cy - s * 0.52, cx + s * 0.52, cy - s * 0.26],
                fill=RED)
    # flames and smoke above the burning tanker
    d.polygon([(cx - s * 0.42, cy - s * 0.26),
               (cx - s * 0.14, cy - s * 0.80),
               (cx + s * 0.18, cy - s * 0.26)], fill=ORANGE)
    d.polygon([(cx - s * 0.16, cy - s * 0.26),
               (cx + s * 0.04, cy - s * 0.62),
               (cx + s * 0.32, cy - s * 0.26)], fill=YELLOW)
    d.polygon([(cx - s * 0.06, cy - s * 0.26),
               (cx + s * 0.10, cy - s * 0.44),
               (cx + s * 0.20, cy - s * 0.26)], fill=(200, 40, 30))
    for ox, oy, r in ((-s * 0.20, -s * 0.72, 8), (s * 0.10, -s * 0.74, 7),
                      (s * 0.34, -s * 0.68, 6)):
        d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r],
                  fill=(118, 118, 118))
    # fire reflected on the water under the hull
    d.polygon([(cx - s * 0.30, cy + s * 0.26),
               (cx + s * 0.30, cy + s * 0.26),
               (cx + s * 0.12, cy + s * 0.28),
               (cx - s * 0.12, cy + s * 0.28)], fill=ORANGE)
    # a spiked mine in the water, just ahead of the bow at the waterline
    mx, my, r = cx + s * 1.45, cy + 2, 11
    for k in range(8):
        a = k * math.pi / 4
        d.line([(mx, my), (mx + (r + 9) * math.cos(a),
                           my + (r + 9) * math.sin(a))], fill=INK, width=4)
    d.ellipse([mx - r, my - r, mx + r, my + r], fill=INK)
    d.ellipse([mx - r * 0.35, my - r * 0.45, mx + r * 0.10, my - r * 0.05],
              fill=(90, 90, 90))
    # ripples around the mine, so it sits in the water
    d.arc([mx - 26, my - 8, mx + 26, my + 10], 0, 180, fill=(150, 180, 205),
          width=2)
    d.arc([mx - 36, my - 4, mx + 36, my + 14], 0, 180, fill=(150, 180, 205),
          width=2)
    # Brent price box, top right of the picture
    bx, by, bw, bh = x + w - 218, y + 10, 206, 52
    d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255),
                outline=INK, width=2)
    pf = font(SANS_B, 22)
    d.text((bx + 12, by + 6), "BRENT  $95.44", font=pf, fill=INK)
    sf = font(SANS, 15)
    d.text((bx + 12, by + 32), "after touching $98", font=sf, fill=GREY)


# ------------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    title = font(SERIF_B, 54)
    d.text(((W - title.getlength("THE WORLD IN ONE DAY")) / 2, 22),
           "THE WORLD IN ONE DAY", font=title, fill=INK)
    rule(d, M, W - M, 98, 3)
    date_f = font(SANS_B, 24)
    dateline = "SUNDAY 29 NOVEMBER 2026"
    d.text(((W - date_f.getlength(dateline)) / 2, 106), dateline,
           font=date_f, fill=RED)
    rule(d, M, W - M, 142, 2)

    # ---- lead story
    y = 154
    kick = font(SANS_B, 19)
    d.text((M, y), "THE STRAIT OF HORMUZ  •  OIL", font=kick, fill=RED)
    y += 30
    head = font(SERIF_B, 38)
    y = draw_text(d, M, y,
                  wrap("ANOTHER TANKER BURNS AFTER HITTING A MINE",
                       head, CW), head, lh=46)
    y += 4
    stand = font(SERIF, 19)
    y = draw_text(d, M, y,
                  wrap("A tanker catches fire in the eastern Strait of "
                       "Hormuz overnight, the latest mine strike on "
                       "shipping there. Brent settled at $95.44 after "
                       "touching $98, and OPEC+ meets online today to set "
                       "2027 output quotas.",
                       stand, CW), stand, lh=25)
    draw_hormuz(d, M, y + 8, CW, 96)
    rule(d, M, W - M, y + 118, 2)

    # ---- two-column stories
    col_w = (CW - 24) // 2

    def story(x, top, kicker, icon, headline, body, head_size=25):
        kx = x + 34
        icon(d, x, top + 1)
        kf = font(SANS_B, 18)
        d.text((kx, top), kicker, font=kf, fill=RED)
        hf = font(SERIF_B, head_size)
        yy = draw_text(d, x, top + 28, wrap(headline, hf, col_w), hf, lh=31)
        bf = font(SERIF, 17)
        draw_text(d, x, yy + 4, wrap(body, bf, col_w), bf, lh=22)

    mid_y = y + 132
    story(M, mid_y, "SPAIN", icon_ballot,
          "SPAIN VOTES IN A SNAP ELECTION",
          "Spain votes today in an election called after the government "
          "failed to pass emergency housing measures. Polls favour "
          "Feijóo's People's Party, likely needing Vox support.")
    story(M + col_w + 24, mid_y, "TRUMP  •  PUTIN", icon_globe,
          "TRUMP SAYS HE URGED PUTIN TO HALT",
          "Trump says he urged Putin, at a meeting in China last week, "
          "to halt military action in Europe and pull back aggression "
          "against European territories.")
    rule(d, M, W - M, mid_y + 178, 2)

    bot_y = mid_y + 192
    story(M, bot_y, "SPACE", icon_satellite,
          "STARMIND: A MILLION SATELLITES CLEARED",
          "The US regulator approves SpaceX's Starmind orbital AI "
          "data-centre network — up to one million satellites.")
    story(M + col_w + 24, bot_y, "BLACK FRIDAY", icon_tag,
          "BLACK FRIDAY: A RECORD $13.1 BILLION",
          "US online spending on Black Friday hits a record $13.1 "
          "billion, up 11% on last year, Adobe Analytics reports.")
    rule(d, M, W - M, bot_y + 178, 2)

    # ---- also today
    ay = bot_y + 192
    af = font(SANS_B, 18)
    d.text((M, ay), "ALSO TODAY", font=af, fill=RED)
    bf = font(SANS, 15)
    end_y = draw_text(d, M, ay + 26,
                      wrap("LA shaken by a 5.0 quake off Manhattan Beach; a Delta "
                           "flight aborted its landing.  •  Netanyahu offers "
                           "Eisenkot the first term in a rotating unity government.  "
                           "•  Argentina loses its bid to halt Sea Lion drilling; "
                           "France enters recession; US growth revised up to 4.3%; "
                           "Taiwan opposition keeps Taipei; Arsenal host Man City, "
                           "16:30.",
                           bf, CW), bf, lh=20)
    rule(d, M, W - M, end_y + 8, 1, fill=GREY)
    foot = font(SANS, 13)
    footer = "THE WORLD IN ONE DAY  •  SUNDAY 29 NOVEMBER 2026"
    d.text(((W - foot.getlength(footer)) / 2, end_y + 14), footer,
           font=foot, fill=GREY)
    return img


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    build().save(os.path.join(here, "entry.png"), optimize=True)
    print("wrote entry.png")
