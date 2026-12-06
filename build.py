#!/usr/bin/env python3
"""NI06 v2 — build the Sunday 6 December 2026 front page.

Draws entry.png (1024x1024) with PIL from the story records below.
Deterministic: no clock, no randomness, fixed record order.
Usage: python3 build.py [outdir]   (default: out, or $MAKEFUN_OUTPUT_DIR)
"""
import os
import sys
from typing import NamedTuple

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 46)
NAVY = (20, 38, 77)
RED = (176, 30, 36)
CREAM = (239, 230, 207)
GREY = (90, 90, 100)
SEA = (207, 224, 234)
LAND = (216, 201, 163)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False, serif=False, italic=False):
    if italic:
        return ImageFont.truetype(SERIF_IT, size)
    if serif:
        return ImageFont.truetype(SERIF, size)
    return ImageFont.truetype(SANS_B if bold else SANS, size)


class Lead(NamedTuple):
    num: int
    kicker: str
    headline: str
    deck: str
    pill: str
    source: str
    scene: str


class Mid(NamedTuple):
    num: int
    kicker: str
    headline: str
    deck: str
    pill: str
    scene: str


class Brief(NamedTuple):
    place: str
    text: str


class Number(NamedTuple):
    big: str
    caption: str


class Beat(NamedTuple):
    time: str
    text: str


LEADS = [
    Lead(1, "MIDDLE EAST — STRAIT OF HORMUZ",
         "Iran says five oil tankers are on fire in Hormuz",
         "IRGC navy says the ships ran crude on “unauthorised routes” "
         "and switched off their tracking. The claim is not verified; "
         "UKMTO reported three vessels struck in the area.",
         "CLAIM", "IRGC via Al Jazeera, IRNA", "hormuz"),
    Lead(2, "MIDDLE EAST — ISRAEL",
         "Eisenkot's deadline to oust Netanyahu",
         "Six of Bennett's MKs join his Yashar: 27 seats, level with "
         "Likud. He must show the president a coalition by midnight — "
         "or ask for more time.",
         "REPORTED", "Anadolu, Al Jazeera", "israel"),
    Lead(3, "EUROPE — PORTUGAL",
         "Floods sweep cars through Azores streets",
         "Torrential rain swamps São Miguel island: 13 people lightly "
         "hurt, 23 displaced, cars carried down streets in Lagoa, the "
         "hardest-hit town.",
         "CONFIRMED", "Al Jazeera, RTP / Lusa", "azores"),
    Lead(4, "AFRICA — THE GAMBIA",
         "Gambia counts its marbles: result due",
         "One marble per voter, dropped in a drum per candidate. Barrow "
         "leads the early count with 49.0%; the electoral commission "
         "announces the result on Sunday.",
         "COUNTING", "The Alkamba Times", "gambia"),
]

MIDS = [
    Mid(5, "HORMUZ", "F-16 down: friendly fire probed",
        "Pentagon weighs friendly fire; the pilot was saved by a drone "
        "boat.", "REPORTED", "f16"),
    Mid(6, "DOHA", "Doha Forum: trust on the table",
        "Day 2: 6,750 people, 126 countries; Guterres takes the Forum "
        "Award.", "REPORTED", "doha"),
    Mid(7, "UKRAINE", "Putin: no deal before spring",
        "Ratcliffe: Russia will fight through winter before any Ukraine "
        "deal.", "REPORTED", "ukraine"),
    Mid(8, "GAZA", "IDF: two Hamas men killed",
        "IDF says one operative killed in Khan Yunis, one in Gaza City.",
        "REPORTED", "gaza"),
    Mid(9, "FUJAIRAH", "Tanker hit off Fujairah",
        "Tanker struck by a projectile; fire out. Desh Viraat "
        "also hit.", "CONFIRMED", "fujairah"),
    Mid(10, "ABU DHABI", "Hadjar on pole for F1 finale",
        "Hadjar's first pole; champion Antonelli starts beside him "
        "tonight.", "TODAY", "f1"),
    Mid(11, "GENEVA", "Gukesh must win game 10",
        "Gukesh, with White, trails Sindarov 5.5–3.5 after nine of 14 "
        "games.", "TODAY", "chess"),
    Mid(12, "RIYADH", "Missile at Riyadh intercepted",
        "Third straight night of attacks; coalition strikes Sanaa, vows "
        "a response.", "ONGOING", "riyadh"),
    Mid(13, "SPACE", "Gaia maps 2 billion stars",
        "ESA releases half of Gaia's 11-year data: about two billion "
        "stars mapped.", "CONFIRMED", "gaia"),
    Mid(14, "BEIRUT", "Beirut protests turn violent",
        "80+ security personnel hurt in protests; Hezbollah vows to "
        "continue.", "REPORTED", "lebanon"),
]

BRIEFS = [
    Brief("SYDNEY", "Heatwave hits 41°C; Bondi airspace curbs run today, 3–10:30 p.m."),
    Brief("INDIA", "Modi at police chiefs' talks in Tirupati; KL Rahul ODI vice-captain."),
    Brief("UNESCO", "Henna named Intangible Cultural Heritage; India's total reaches 17."),
    Brief("BALI", "Indonesia shows a $194bn investment pipeline at the New Asia Forum."),
    Brief("WASHINGTON", "Trump pardons jazz icon Billie Holiday posthumously (1947 case)."),
    Brief("CRIMEA", "CLAIM: Atesh partisans say they cut power to a Russian base overnight."),
    Brief("DOHA", "Araghchi hints at a nuclear doctrine shift; defends protest crackdown."),
    Brief("THE HAGUE", "Witness tells ICC Duterte controlled Davao police amid killings."),
    Brief("FOOTBALL", "Chelsea beat 10-man Liverpool 3-0."),
    Brief("US FOOTBALL", "Indiana beats UCLA 31-21: Big Ten title and a playoff berth."),
    Brief("NEW YORK", "Chef Liang Jie Cai dies after a subway attack; a boy of 12 charged."),
    Brief("LOS ANGELES", "Roscoe's House of Chicken and Waffles pauses Southern California ops."),
    Brief("NEW YORK", "Pioneer Works cancels its Press Play festival after a sponsor boycott."),
    Brief("PYONGYANG", "Rodong Sinmun calls Kim's China visit “historic”."),
    Brief("WASHINGTON", "CIA chief: Iran will have no oil revenue by month's end."),
    Brief("GAZA", "Winter storms flooded the tent camps again this week."),
]

NUMBERS = [
    Number("5", "tankers ablaze, Iran claims"),
    Number("49.0%", "Barrow leads Gambia count"),
    Number("13 · 23", "hurt, displaced in Azores floods"),
    Number("27–27", "Yashar level with Likud"),
    Number("2bn", "stars in ESA's Gaia map"),
]

TIMELINE = [
    Beat("03:00", "Gambia: Barrow 49.0%"),
    Beat("03:40", "Azores floods reported"),
    Beat("13:00", "F1 finale lights out"),
    Beat("14:00", "Chess game 10"),
    Beat("21:59", "Eisenkot deadline"),
]

PINS = {  # story number -> (x, y) on the map panel
    1: (258, 784), 2: (232, 764), 3: (166, 750), 4: (176, 814),
    5: (272, 794), 6: (246, 794), 7: (212, 748), 8: (226, 784),
    9: (262, 806), 10: (276, 810), 11: (196, 758), 12: (232, 806),
    14: (248, 772),
}

PILL_COLORS = {
    "CLAIM": (176, 30, 36), "REPORTED": (85, 85, 95),
    "CONFIRMED": (15, 118, 110), "COUNTING": (29, 78, 158),
    "TODAY": (107, 33, 168), "ONGOING": (150, 100, 20),
}


def wrap(text, fnt, width):
    """Greedy word wrap; returns list of lines, each fitting width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(text, fnt, width, max_lines, what):
    lines = wrap(text, fnt, width)
    assert len(lines) <= max_lines, "%s: %d lines > %d: %r" % (
        what, len(lines), max_lines, lines)
    for ln in lines:
        assert fnt.getlength(ln) <= width, \
            "%s: line too wide (%0.1f > %d): %r" % (
                what, fnt.getlength(ln), width, ln)
    return lines


def pill(d, x, y, label, fnt):
    w = int(fnt.getlength(label)) + 12
    h = 14
    d.rounded_rectangle([x, y, x + w, y + h], radius=7,
                        fill=PILL_COLORS[label])
    d.text((x + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return w


def badge(d, x, y, num, r=9):
    d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY,
              outline=(255, 255, 255), width=1)
    fnt = font(10, bold=True)
    tw = fnt.getlength(str(num))
    d.text((x - tw / 2, y - 6), str(num), font=fnt, fill=(255, 255, 255))


# ---------------------------------------------------------------- scenes
def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 32, 64))
    d.ellipse([x + w - 34, y + 8, x + w - 14, y + 28], fill=(235, 230, 200))
    sea_y = y + int(h * 0.62)
    d.rectangle([x, y + sea_y - y, x + w, y + h], fill=(24, 58, 96))
    for i, hx in enumerate((x + 12, x + w // 2 - 30, x + w - 78)):
        d.rectangle([hx, sea_y - 14, hx + 66, sea_y + 2], fill=(12, 12, 18))
        d.rectangle([hx + 44, sea_y - 26, hx + 52, sea_y - 14],
                    fill=(12, 12, 18))
        if i < 2:
            fx = hx + 18
            d.polygon([(fx, sea_y - 26), (fx + 8, sea_y - 48),
                       (fx + 16, sea_y - 26)], fill=(255, 140, 0))
            d.ellipse([fx + 2, sea_y - 58, fx + 14, sea_y - 44],
                      fill=(120, 120, 120))
            d.ellipse([fx + 8, sea_y - 68, fx + 18, sea_y - 56],
                      fill=(150, 150, 150))


def scene_israel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 220, 190))
    d.rectangle([x + 18, y + h - 46, x + w - 18, y + h - 34],
                fill=(190, 170, 130))
    for i in range(5):
        cx = x + 30 + i * 38
        d.rectangle([cx, y + h - 78, cx + 12, y + h - 46],
                    fill=(245, 240, 225))
    d.rectangle([x + 22, y + h - 88, x + w - 22, y + h - 78],
                fill=(245, 240, 225))
    d.pieslice([x + w // 2 - 22, y + 26, x + w // 2 + 22, y + 62],
               180, 360, fill=(200, 180, 140))
    bx, by = x + w - 92, y + 10
    d.rectangle([bx, by + 34, bx + 26, by + 62], fill=NAVY)
    d.rectangle([bx + 34, by + 34, bx + 60, by + 62], fill=RED)
    f = font(11, bold=True)
    d.text((bx + 4, by + 18), "27", font=f, fill=NAVY)
    d.text((bx + 38, by + 18), "27", font=f, fill=RED)
    d.text((bx - 8, by + 64), "YASHAR · LIKUD", font=font(8, bold=True),
           fill=INK)


def scene_azores(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 190, 220))
    d.polygon([(x, y + 60), (x + 90, y + 20), (x + 180, y + 55),
               (x + w, y + 30), (x + w, y + h), (x, y + h)],
              fill=(110, 160, 90))
    for hx, hy in ((x + 24, y + 44), (x + 108, y + 30), (x + 180, y + 48)):
        d.rectangle([hx, hy, hx + 40, hy + 22], fill=(245, 245, 240))
        d.polygon([(hx - 4, hy), (hx + 20, hy - 14), (hx + 44, hy)],
                  fill=(176, 60, 50))
    wy = y + h - 34
    d.rectangle([x, wy, x + w, y + h], fill=(120, 85, 50))
    d.rectangle([x + 30, wy - 8, x + 66, wy + 4], fill=(200, 40, 40))
    d.ellipse([x + 38, wy + 2, x + 48, wy + 12], fill=(20, 20, 20))
    d.ellipse([x + 52, wy + 2, x + 62, wy + 12], fill=(20, 20, 20))
    for i in range(8):
        rx = x + 12 + i * 28
        d.line([rx, y + 8, rx - 6, y + 30], fill=(200, 220, 240), width=2)


def scene_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 235, 200))
    for i, col in enumerate(((230, 190, 40), (40, 90, 180), (200, 50, 50))):
        dx = x + 22 + i * 68
        d.rectangle([dx, y + 46, dx + 52, y + h - 16], fill=col)
        d.ellipse([dx - 2, y + 38, dx + 54, y + 52], fill=col)
        d.ellipse([dx + 18, y + 26, dx + 34, y + 42], fill=(255, 255, 255),
                  outline=INK, width=1)
    d.ellipse([x + w // 2 - 4, y + 8, x + w // 2 + 12, y + 24],
              fill=(255, 255, 255), outline=INK, width=1)
    d.text((x + 8, y + h - 14), "1 MARBLE = 1 VOTE",
           font=font(9, bold=True), fill=INK)


def scene_f16(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 180, 220))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(30, 70, 120))
    d.pieslice([x + 22, y + 2, x + 52, y + 18], 180, 360,
               fill=(255, 255, 255))
    d.line([x + 37, y + 10, x + 30, y + 22], fill=(220, 220, 220), width=1)
    d.line([x + 37, y + 10, x + 44, y + 22], fill=(220, 220, 220), width=1)
    jx, jy = x + 96, y + 16
    d.polygon([(jx, jy), (jx + 44, jy + 5), (jx + 44, jy + 9),
               (jx, jy + 7)], fill=(90, 90, 100))
    d.polygon([(jx + 12, jy - 5), (jx + 28, jy + 3), (jx + 12, jy + 7)],
              fill=(70, 70, 80))
    d.rectangle([x + 128, y + h - 14, x + 162, y + h - 8],
                fill=(120, 120, 120))


def scene_doha(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 235))
    base = y + h - 4
    for i, th in enumerate((16, 26, 20, 30)):
        tx = x + 14 + i * 46
        col = (60, 90, 140) if i % 2 == 0 else (90, 120, 170)
        d.rectangle([tx, base - th, tx + 34, base], fill=col)
        for wy in range(base - th + 4, base - 2, 8):
            d.rectangle([tx + 5, wy, tx + 29, wy + 3],
                        fill=(255, 240, 180))
    d.line([x + 24, y + 4, x + 24, y + 12], fill=(176, 30, 36), width=2)
    d.polygon([(x + 24, y + 4), (x + 38, y + 8), (x + 24, y + 12)],
              fill=(176, 30, 36))


def scene_ukraine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 235, 245))
    d.polygon([(x, y + h), (x + w, y + h), (x + w, y + 26),
               (x + 110, y + 30), (x, y + 22)], fill=(255, 255, 255))
    d.line([x + 24, y + 26, x + 34, y + 12], fill=(60, 50, 40), width=3)
    d.line([x + 34, y + 12, x + 46, y + 24], fill=(60, 50, 40), width=3)
    d.line([x + 34, y + 12, x + 34, y + 6], fill=(60, 50, 40), width=3)
    px, py = x + w - 72, y + 6
    d.rectangle([px, py, px + 58, py + 26], fill=(255, 255, 255),
                outline=INK, width=2)
    d.text((px + 6, py + 2), "SPRING", font=font(10, bold=True), fill=INK)
    d.line([px + 4, py + 16, px + 54, py + 22], fill=RED, width=2)
    d.text((px + 2, py + 28), "NO DEAL YET", font=font(8, bold=True),
           fill=RED)


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 200, 210))
    for i in range(3):
        tx = x + 12 + i * 60
        d.polygon([(tx, y + 28), (tx + 24, y + 10), (tx + 48, y + 28)],
                  fill=(245, 242, 230))
        d.rectangle([tx, y + 28, tx + 48, y + 34], fill=(230, 225, 205))
    d.rectangle([x, y + h - 7, x + w, y + h], fill=(120, 95, 65))
    for i in range(6):
        rx = x + 10 + i * 32
        d.line([rx, y + 2, rx - 4, y + 12], fill=(170, 190, 210), width=2)


def scene_fujairah(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 165, 200))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(25, 60, 100))
    hx = x + 40
    d.rectangle([hx, y + 22, hx + 104, y + 32], fill=(15, 15, 20))
    d.rectangle([hx + 76, y + 12, hx + 86, y + 22], fill=(15, 15, 20))
    d.polygon([(hx + 28, y + 22), (hx + 36, y + 8), (hx + 44, y + 22)],
              fill=(255, 140, 0))
    d.ellipse([hx + 30, y + 2, hx + 42, y + 10], fill=(130, 130, 130))
    bx = x + w - 44
    d.rectangle([bx, y + 26, bx + 32, y + 32], fill=(255, 255, 255))
    d.arc([bx - 12, y + 6, bx + 20, y + 32], 200, 340,
          fill=(255, 255, 255), width=2)


def scene_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 30, 40))
    d.rectangle([x, y + h - 8, x + w, y + h - 3], fill=(60, 60, 70))
    for i in range(3):
        for j in range(2):
            col = (20, 20, 20) if (i + j) % 2 == 0 else (255, 255, 255)
            d.rectangle([x + 10 + i * 8, y + 6 + j * 8,
                         x + 18 + i * 8, y + 14 + j * 8], fill=col)
    cx, cy = x + 96, y + 18
    d.rectangle([cx - 50, cy, cx + 50, cy + 8], fill=(220, 30, 40))
    d.ellipse([cx - 38, cy + 5, cx - 22, cy + 15], fill=(15, 15, 15))
    d.ellipse([cx + 22, cy + 5, cx + 38, cy + 15], fill=(15, 15, 15))
    d.rectangle([cx + 42, cy - 6, cx + 50, cy + 4], fill=(200, 200, 200))
    d.rectangle([x + w - 32, y + 4, x + w - 8, y + 20], fill=(255, 255, 255),
                outline=INK)
    d.text((x + w - 28, y + 6), "P1", font=font(10, bold=True), fill=RED)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 225, 200))
    sq = 10
    ox, oy = x + 8, y + 1
    for r in range(4):
        for c in range(4):
            col = (245, 240, 225) if (r + c) % 2 == 0 else NAVY
            d.rectangle([ox + c * sq, oy + r * sq,
                         ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
    d.ellipse([ox + 3, oy + 3, ox + 17, oy + 17], fill=(255, 255, 255),
              outline=INK, width=1)
    d.text((ox + 7, oy + 5), "K", font=font(9, bold=True), fill=INK)
    d.ellipse([ox + 23, oy + 23, ox + 37, oy + 37], fill=(30, 30, 40),
              outline=(255, 255, 255), width=1)
    d.text((ox + 27, oy + 25), "Q", font=font(9, bold=True),
           fill=(255, 255, 255))
    d.text((x + 60, y + 6), "5.5–3.5", font=font(11, bold=True), fill=INK)
    d.text((x + 60, y + 22), "GAME 10", font=font(9, bold=True), fill=RED)


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 48))
    base = y + h - 4
    for i, th in enumerate((12, 20, 16, 10)):
        tx = x + 14 + i * 44
        d.rectangle([tx, base - th, tx + 30, base], fill=(50, 60, 90))
        for wy in range(base - th + 3, base - 2, 7):
            d.rectangle([tx + 5, wy, tx + 25, wy + 3],
                        fill=(255, 230, 150))
    d.arc([x + 20, y + 2, x + w - 10, y + 34], 200, 340, fill=(255, 80, 60),
          width=2)
    bx, by = x + w - 40, y + 8
    d.line([bx - 8, by, bx + 8, by], fill=(255, 220, 0), width=2)
    d.line([bx, by - 8, bx, by + 8], fill=(255, 220, 0), width=2)
    d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=(255, 220, 0))


def scene_gaia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(8, 10, 24))
    import math
    for i in range(48):
        sx = x + (i * 37) % w
        sy = y + (i * 53) % h
        r = 1 + (i % 3) // 2
        d.ellipse([sx, sy, sx + r, sy + r],
                  fill=(255, 255, 255) if i % 4 else (150, 200, 255))
    cx, cy = x + w // 2, y + h // 2
    for k in range(24):
        a = k * 0.55
        rr = 3 + k * 0.8
        px = cx + int(rr * math.cos(a))
        py = cy + int(rr * math.sin(a) * 0.5)
        d.ellipse([px, py, px + 2, py + 2], fill=(200, 220, 255))
    d.rectangle([x + 10, y + 6, x + 26, y + 12], fill=(200, 200, 210))
    d.line([x + 26, y + 9, x + 38, y + 5], fill=(200, 200, 210), width=2)


def scene_lebanon(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 205, 190))
    for i in range(5):
        hx = x + 14 + i * 32
        d.ellipse([hx, y + 16, hx + 16, y + 30], fill=(40, 40, 50))
        d.polygon([(hx - 3, y + h - 2), (hx + 19, y + h - 2),
                   (hx + 16, y + 30), (hx, y + 30)], fill=(40, 40, 50))
    for px, col in ((x + 24, RED), (x + 88, NAVY), (x + 152, (30, 120, 60))):
        d.line([px, y + 10, px, y + 26], fill=(60, 50, 40), width=2)
        d.rectangle([px - 12, y + 4, px + 12, y + 16], fill=col)
    d.ellipse([x + 118, y + 2, x + 134, y + 12], fill=(160, 160, 160))
    d.ellipse([x + 128, y + 8, x + 144, y + 18], fill=(180, 180, 180))


SCENES = {
    "hormuz": scene_hormuz, "israel": scene_israel,
    "azores": scene_azores, "gambia": scene_gambia,
    "f16": scene_f16, "doha": scene_doha, "ukraine": scene_ukraine,
    "gaza": scene_gaza, "fujairah": scene_fujairah, "f1": scene_f1,
    "chess": scene_chess, "riyadh": scene_riyadh, "gaia": scene_gaia,
    "lebanon": scene_lebanon,
}


# ---------------------------------------------------------------- layout
def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # top strip
    d.rectangle([0, 0, W, 18], fill=NAVY)
    strip = "THE WORLD ON ONE PAGE  ·  EVERY ITEM DATED  ·  " \
        "NEWS OF SUNDAY, IN ANY TIME ZONE"
    f = font(10, bold=True)
    d.text(((W - f.getlength(strip)) / 2, 3), strip, font=f,
           fill=(255, 255, 255))

    # masthead
    title = "Sunday 6 December 2026"
    tf = font(52, serif=True)
    assert tf.getlength(title) <= 780, "masthead too wide"
    d.text((10, 24), title, font=tf, fill=INK)
    d.rectangle([800, 22, 1014, 80], fill=NAVY)
    f20 = font(20, bold=True)
    t1 = "30 DATED STORIES"
    d.text((800 + (214 - f20.getlength(t1)) / 2, 28), t1, font=f20,
           fill=(255, 255, 255))
    f11 = font(11, bold=True)
    t2 = "6 CONTINENTS · 10 FIELDS"
    d.text((800 + (214 - f11.getlength(t2)) / 2, 56), t2, font=f11,
           fill=(230, 220, 180))
    d.line([10, 86, 1014, 86], fill=INK, width=2)

    # subline
    sub = ("Iran claims five tankers ablaze · Eisenkot's midnight deadline "
           "· Azores floods · Gambia counts its marbles")
    sf = font(14, serif=True, italic=True)
    assert sf.getlength(sub) <= 1004, "subline too wide"
    d.text(((W - sf.getlength(sub)) / 2, 90), sub, font=sf, fill=INK)

    # numbers strip
    d.rectangle([10, 108, 1014, 152], fill=NAVY)
    cw = 1004 / 5
    for i, num in enumerate(NUMBERS):
        x0 = 10 + i * cw
        if i:
            d.line([x0, 114, x0, 146], fill=(120, 130, 160), width=1)
        nf = font(26, serif=True)
        txt = num.big
        d.text((x0 + (cw - nf.getlength(txt)) / 2, 112), txt, font=nf,
               fill=(255, 255, 255))
        cf = font(10)
        cap = num.caption
        assert cf.getlength(cap) <= cw - 8, "number caption too wide"
        d.text((x0 + (cw - cf.getlength(cap)) / 2, 140), cap, font=cf,
               fill=(220, 215, 190))

    # timeline
    d.rectangle([10, 156, 1014, 180], fill=CREAM)
    d.line([10, 156, 1014, 156], fill=INK, width=1)
    d.line([10, 180, 1014, 180], fill=INK, width=1)
    lf = font(11, bold=True)
    d.text((14, 164), "SUNDAY IN UTC", font=lf, fill=NAVY)
    bw = (1014 - 160) / 5
    for i, beat in enumerate(TIMELINE):
        bx = 160 + i * bw
        tf2 = font(11, bold=True)
        lines = fit(beat.text, font(10), bw - 44, 1, "timeline %s" % beat.time)
        d.text((bx, 161), beat.time, font=tf2, fill=RED)
        for j, ln in enumerate(lines):
            d.text((bx + 42, 161 + j * 11), ln, font=font(10), fill=INK)

    # leads
    ly = 188
    colw, gap = 242, 10
    for i, lead in enumerate(LEADS):
        x0 = 10 + i * (colw + gap)
        assert x0 + colw <= 1014, "lead col %d overruns margin" % i
        SCENES[lead.scene](d, x0, ly, colw, 128)
        d.rectangle([x0, ly + 128 - 18, x0 + colw, ly + 128], fill=NAVY)
        pf = font(9, bold=True)
        tag = {1: "STRAIT OF HORMUZ", 2: "JERUSALEM", 3: "SÃO MIGUEL",
               4: "BANJUL"}[lead.num]
        d.text((x0 + 6, ly + 128 - 15), tag, font=pf, fill=(255, 255, 255))
        badge(d, x0 + 14, ly + 14, lead.num)
        ky = ly + 136
        kf = font(10, bold=True)
        klines = fit(lead.kicker, kf, colw, 2, "lead kicker %d" % lead.num)
        for j, ln in enumerate(klines):
            d.text((x0, ky + j * 12), ln, font=kf, fill=RED)
        hy = ky + 12 * len(klines) + 2
        hf = font(17, serif=True)
        hlines = fit(lead.headline, hf, colw, 3, "lead headline %d" % lead.num)
        for j, ln in enumerate(hlines):
            d.text((x0, hy + j * 20), ln, font=hf, fill=INK)
        dy = hy + 20 * len(hlines) + 4
        df = font(11)
        dlines = fit(lead.deck, df, colw, 5, "lead deck %d" % lead.num)
        for j, ln in enumerate(dlines):
            d.text((x0, dy + j * 13), ln, font=df, fill=(40, 40, 55))
        py = 452
        pw = pill(d, x0, py, lead.pill, font(9, bold=True))
        sf2 = font(9)
        src = lead.source
        assert sf2.getlength(src) <= colw - pw - 8, "lead source too wide"
        d.text((x0 + pw + 6, py + 2), src, font=sf2, fill=GREY)

    # mids
    d.text((10, 468), "MORE ON SUNDAY — 10 MORE STORIES",
           font=font(11, bold=True), fill=NAVY)
    d.line([10, 480, 1014, 480], fill=INK, width=1)
    mw, mgap = 196, 6
    # root cause of the v2 overflow: with mgap 10 the grid spanned
    # 10..1030 — past the canvas edge (1024) and the 1014 margin, so
    # the rightmost column's longest lines were clipped. mgap 6 keeps
    # the grid at 10..1014 with the cell width unchanged (mw 192 would
    # have pushed mid 5's headline onto a second line).
    assert 10 + 5 * mw + 4 * mgap <= 1014, "mid grid overruns margin"
    for i, mid in enumerate(MIDS):
        col, row = i % 5, i // 5
        x0 = 10 + col * (mw + mgap)
        assert x0 + mw <= 1014, "mid col %d overruns margin" % col
        y0 = 484 + row * 116
        SCENES[mid.scene](d, x0, y0, mw, 42)
        badge(d, x0 + 12, y0 + 12, mid.num, r=8)
        ky = y0 + 46
        kf = font(9, bold=True)
        d.text((x0, ky), mid.kicker, font=kf, fill=RED)
        hf = font(11, bold=True)
        hlines = fit(mid.headline, hf, mw, 1, "mid headline %d" % mid.num)
        hy = ky + 12
        for j, ln in enumerate(hlines):
            d.text((x0, hy + j * 13), ln, font=hf, fill=INK)
        dy = hy + 13 * len(hlines) + 2
        df = font(9)
        dlines = fit(mid.deck, df, mw, 2, "mid deck %d" % mid.num)
        for j, ln in enumerate(dlines):
            d.text((x0, dy + j * 11), ln, font=df, fill=(40, 40, 55))
        pill(d, x0, y0 + 98, mid.pill, font(8, bold=True))

    # bottom band: map + briefs
    d.line([10, 716, 1014, 716], fill=INK, width=1)
    d.text((10, 722), "WHERE SUNDAY HAPPENED — pins = story nos.",
           font=font(11, bold=True), fill=NAVY)
    d.rectangle([10, 742, 336, 926], fill=SEA)
    d.rectangle([10, 742, 336, 926], outline=INK, width=1)
    continents = [
        [(30, 762), (92, 750), (122, 772), (112, 812), (72, 822),
         (42, 802), (26, 778)],
        [(96, 838), (126, 842), (122, 888), (102, 902), (90, 868)],
        [(176, 756), (212, 750), (216, 772), (192, 782), (176, 772)],
        [(180, 796), (216, 790), (226, 836), (206, 872), (186, 846)],
        [(222, 752), (302, 746), (322, 776), (302, 816), (262, 806),
         (232, 786)],
        [(282, 872), (316, 866), (322, 892), (292, 898)],
    ]
    for poly in continents:
        d.polygon(poly, fill=LAND, outline=(150, 135, 100))
    # pins: check spacing, then draw
    items = sorted(PINS.items())
    for a in range(len(items)):
        for b in range(a + 1, len(items)):
            (xa, ya), (xb, yb) = items[a][1], items[b][1]
            assert ((xa - xb) ** 2 + (ya - yb) ** 2) ** 0.5 >= 14, \
                "pins %d and %d too close" % (items[a][0], items[b][0])
    for num, (px, py) in items:
        badge(d, px, py, num, r=8)

    # briefs
    d.text((346, 722), "ALSO ON SUNDAY 6 DECEMBER — 16 MORE STORIES",
           font=font(12, bold=True), fill=NAVY)
    d.line([346, 738, 1014, 738], fill=INK, width=1)
    bf = font(10)
    bfb = font(10, bold=True)
    colw2 = 330
    for i, brief in enumerate(BRIEFS):
        col, row = i % 2, i // 2
        x0 = 346 + col * (colw2 + 8)
        y0 = 744 + row * 23
        head = brief.place + " — "
        full = head + brief.text
        lines = fit(full, bf, colw2, 2, "brief %d" % (i + 15))
        # bold the place part on the first line
        first = lines[0]
        if first.startswith(head):
            d.text((x0, y0), head, font=bfb, fill=INK)
            d.text((x0 + bfb.getlength(head), y0),
                   first[len(head):], font=bf, fill=INK)
        else:
            d.text((x0, y0), first, font=bf, fill=INK)
        if len(lines) > 1:
            d.text((x0, y0 + 11), lines[1], font=bf, fill=INK)

    # date check
    d.rectangle([10, 934, 1014, 982], outline=RED, width=2)
    dc = ("DATE CHECK — This page is SUNDAY 6 DECEMBER 2026. Big stories "
          "of 4–5 Dec, NOT Sunday news, so left out: Fort Hood firing-squad "
          "execution (Sat) · Reko Diq mine attack, 8 killed (Sat) · China "
          "Jikeng tunnel fire, 26 dead (Fri) · Sarov nuclear-centre fire, "
          "5 killed (Fri).")
    dcf = font(11)
    dlines = fit(dc, dcf, 984, 3, "date check")
    y = 940
    for j, ln in enumerate(dlines):
        if j == 0:
            head = "DATE CHECK — "
            d.text((18, y), head, font=font(11, bold=True), fill=RED)
            d.text((18 + font(11, bold=True).getlength(head), y),
                   ln[len(head):], font=dcf, fill=INK)
        else:
            d.text((18, y), ln, font=dcf, fill=INK)
        y += 14

    # footer
    ff = font(9)
    f1 = ("Every story above happened, was first reported, or is scheduled "
          "on Sunday 6 December 2026 (any time zone). Times are UTC.")
    f2 = ("Tags: OFFICIAL = from the authority · CONFIRMED = several "
          "outlets · REPORTED = one outlet · CLAIM = as claimed, not "
          "verified · COUNTING = count under way · TODAY = happens today.")
    f3 = ("Sources: Al Jazeera, IRNA, AP, Reuters, Anadolu Agency, "
          "RTP/Lusa, The Alkamba Times, Jerusalem Post, QNA, The Guardian, "
          "Chess.com, AFP, UKMTO. All drawings are original.")
    for j, ln in enumerate((f1, f2, f3)):
        assert ff.getlength(ln) <= 1004, "footer line %d too wide" % j
        d.text((10, 988 + j * 11), ln, font=ff, fill=GREY)
    assert 988 + 3 * 11 <= 1024, "layout overruns canvas"
    return img


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    img = draw()
    path = os.path.join(outdir, "entry.png")
    img.save(path, format="PNG")
    size = os.path.getsize(path)
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
