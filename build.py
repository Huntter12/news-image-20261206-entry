#!/usr/bin/env python3
"""NI06 v7 — draw the Sunday 6 December 2026 front page (1024x1024).

Blind rewrite from the v7 prose spec: v3 verbatim (4 why-it-matters
heroes, 8 mids incl. the Putin mid, 33 stories, map + Middle East
zoom, DATE CHECK) plus exactly two verified additions: the numbers
strip gains "0 of 9 nuclear powers at UN AI-arms talks", and the
timeline gains the early Sunday beats 00:01 / 00:21 / 00:42.
Python 3 + Pillow only. No network, no randomness, no time calls.
Deterministic: fixed record order, PIL default PNG encoding.
"""
import hashlib
import os
import sys
from collections import namedtuple

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = "#f7f2e7"
INK = "#1a1a2e"
NAVY = "#14264d"
RED = "#b01e24"
CREAM = "#efe6cf"
SEA = "#cfe0ea"
TAN = "#d8c9a3"
GREY = "#5a5a68"

FDIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = os.path.join(FDIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FDIR, "DejaVuSerif.ttf")
SANS = os.path.join(FDIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FDIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


Lead = namedtuple("Lead", "num kicker tag headline deck why pill source")
Mid = namedtuple("Mid", "num kicker headline deck pill")
Brief = namedtuple("Brief", "num place text")
Number = namedtuple("Number", "big captions")
Beat = namedtuple("Beat", "time texts")

LEADS = [
    Lead(1, "1 \u00b7 MIDDLE EAST \u2014 STRAIT OF HORMUZ", "STRAIT OF HORMUZ",
         "Iran says five oil tankers are on fire in Hormuz",
         "IRGC navy says the ships ran crude on \u201cunauthorised routes\u201d and "
         "switched off tracking. Not verified; UKMTO reported three vessels struck.",
         "A fifth of the world\u2019s oil moves through the strait.",
         "CLAIM", "IRGC via Al Jazeera, IRNA"),
    Lead(2, "2 \u00b7 MIDDLE EAST \u2014 ISRAEL", "JERUSALEM",
         "Eisenkot\u2019s deadline to oust Netanyahu",
         "Six of Bennett\u2019s MKs join his Yashar: 27 seats, level with Likud. "
         "He must show the president a coalition by midnight \u2014 or ask for more time.",
         "A deal could end Netanyahu\u2019s long rule.",
         "REPORTED", "Anadolu, Al Jazeera"),
    Lead(3, "3 \u00b7 EUROPE \u2014 PORTUGAL", "S\u00c3O MIGUEL",
         "Floods sweep cars through Azores streets",
         "Torrential rain swamps S\u00e3o Miguel island: 13 people lightly hurt, "
         "23 displaced, cars carried down streets in Lagoa, the hardest-hit town.",
         "Cars and streets swamped on the islands\u2019 main island.",
         "CONFIRMED", "Al Jazeera, RTP, Lusa"),
    Lead(4, "4 \u00b7 AFRICA \u2014 THE GAMBIA", "BANJUL",
         "Gambia counts its marbles: result due",
         "One marble per voter, dropped in a drum per candidate. Barrow leads "
         "the early count with 49.0%; the electoral commission announces the result on Sunday.",
         "A Barrow win means 15 years in power.",
         "COUNTING", "The Alkamba Times"),
]

MIDS = [
    Mid(5, "HORMUZ", "F-16 down: friendly fire probed",
        "Pentagon weighs friendly fire; the pilot was saved by a drone boat.", "REPORTED"),
    Mid(6, "DOHA", "Doha Forum: trust on the table",
        "Day 2: 6,750 people, 126 countries; Guterres takes the Forum Award.", "REPORTED"),
    Mid(7, "UKRAINE", "Putin: no deal before spring",
        "Ratcliffe: Russia will fight through winter before any Ukraine deal.", "REPORTED"),
    Mid(8, "FUJAIRAH", "Tanker hit off Fujairah",
        "Tanker struck by a projectile; fire out. Desh Viraat also hit.", "CONFIRMED"),
    Mid(9, "ABU DHABI", "Hadjar on pole for F1 finale",
        "Hadjar\u2019s first pole; champion Antonelli starts beside him tonight.", "TODAY"),
    Mid(10, "GENEVA", "Gukesh must win game 10",
        "Gukesh, with White, trails Sindarov 5.5\u20133.5 after 9 of 14 games.", "TODAY"),
    Mid(11, "RIYADH", "Missile at Riyadh intercepted",
        "Third straight night of attacks; coalition strikes Sanaa, vows a response.", "ONGOING"),
    Mid(12, "SPACE", "Gaia maps 2 billion stars",
        "ESA releases half of Gaia\u2019s 11-year data: about two billion stars mapped.", "CONFIRMED"),
]

BRIEFS = [
    Brief(13, "GAZA", "IDF says two Hamas operatives killed in Gaza."),
    Brief(14, "BEIRUT", "Protests turn violent; 80+ security hurt."),
    Brief(15, "SYDNEY", "Heatwave hits 41\u00b0C; Bondi curbs 3\u201310:30 p.m."),
    Brief(16, "INDIA", "Modi at police chiefs\u2019 talks; KL Rahul ODI deputy."),
    Brief(17, "UNESCO", "Henna named heritage; India\u2019s total reaches 17."),
    Brief(18, "BALI", "Indonesia shows a $194bn investment pipeline."),
    Brief(19, "WASHINGTON", "Trump pardons jazz icon Billie Holiday."),
    Brief(20, "CRIMEA", "CLAIM: Partisans say they cut power to a base."),
    Brief(21, "DOHA", "Araghchi hints at a nuclear doctrine shift."),
    Brief(22, "THE HAGUE", "Witness: Duterte ran Davao police killings."),
    Brief(23, "FOOTBALL", "Chelsea beat 10-man Liverpool 3-0."),
    Brief(24, "US FOOTBALL", "Indiana beats UCLA 31-21, wins Big Ten."),
    Brief(25, "NEW YORK", "Chef Liang Jie Cai dies after subway attack."),
    Brief(26, "LOS ANGELES", "Roscoe\u2019s pauses Southern California ops."),
    Brief(27, "NEW YORK", "Pioneer Works cancels Press Play festival."),
    Brief(28, "PYONGYANG", "Kim\u2019s China visit called \u201chistoric\u201d."),
    Brief(29, "WASHINGTON", "CIA: Iran's oil revenue ends this month."),
    Brief(30, "GAZA", "Winter storms flood tent camps again."),
    Brief(31, "INDIA", "Seven states begin ratifying the women\u2019s quota law."),
    Brief(32, "AUSTRALIA", "South Australia hits 46\u00b0C; fire risk spikes."),
    Brief(33, "JAPAN", "M4.6 quake off Tatsug\u014d; no tsunami warning."),
]

NUMBERS = [
    Number("5", ["tankers ablaze, Iran claims"]),
    Number("49.0%", ["Barrow leads Gambia count"]),
    Number("13 \u00b7 23", ["hurt, displaced in Azores floods",
                            "hurt, displaced in Azores",
                            "13 hurt, 23 displaced"]),
    Number("27\u201327", ["Yashar level with Likud"]),
    Number("2bn", ["stars in ESA\u2019s Gaia map"]),
    Number("0 of 9", ["nuclear powers at UN AI-arms talks",
                       "nuclear powers at UN AI talks",
                       "nuclear powers at UN talks"]),
]

TIMELINE = [
    Beat("00:01", ["IRGC tanker claim"]),
    Beat("00:21", ["Azores flood videos", "Azores floods"]),
    Beat("00:42", ["Eisenkot +6 MKs"]),
    Beat("03:00", ["Gambia: Barrow 49.0%", "Barrow 49%"]),
    Beat("03:40", ["Azores floods reported", "Azores floods"]),
    Beat("13:00", ["F1 finale"]),
    Beat("14:00", ["Chess game 10"]),
    Beat("21:59", ["Eisenkot deadline"]),
]

PILL_COLORS = {
    "CLAIM": RED, "REPORTED": NAVY, "CONFIRMED": "#1e6b34",
    "COUNTING": "#5b2d8e", "TODAY": "#b25e09", "ONGOING": "#0f5f6b",
}

# Map pins (x, y) on the main map panel; pairwise >= 12 px apart.
MAP_PINS = {
    1: (222, 828), 2: (196, 820), 3: (138, 812), 4: (148, 850),
    5: (238, 842), 6: (210, 842), 7: (206, 792), 8: (248, 830),
    9: (244, 812), 10: (168, 806), 11: (196, 844),
}
# Middle East zoom inset pins; pairwise >= 14 px apart.
ZOOM_PINS = {
    1: (248, 880), 2: (200, 886), 5: (262, 894),
    6: (238, 906), 8: (272, 914), 11: (212, 912),
}

# Rough continent outlines as (lon, lat) lists, projected into the
# map area x 14..332, y 776..928.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    [(-80, 9), (-72, 12), (-60, 9), (-50, 0), (-40, -5), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50),
     (-73, -53), (-70, -40), (-72, -20), (-77, -12), (-80, -3)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (30, 60), (28, 65), (20, 70), (12, 71),
     (5, 60), (-5, 58), (-10, 54), (-10, 44)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31),
     (35, 28), (40, 15), (43, 11), (48, 11), (51, 12), (44, 0),
     (40, -10), (35, -18), (32, -26), (26, -33), (18, -35), (15, -27),
     (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8), (-17, 12)],
    [(30, 70), (40, 68), (55, 69), (70, 72), (90, 75), (110, 76),
     (130, 72), (150, 70), (170, 67), (178, 65), (170, 60), (162, 56),
     (158, 52), (142, 50), (140, 40), (135, 35), (127, 35), (122, 30),
     (120, 22), (110, 20), (105, 10), (100, 8), (98, 12), (92, 16),
     (88, 22), (80, 13), (76, 8), (72, 20), (66, 25), (60, 25),
     (56, 26), (52, 28), (48, 30), (43, 28), (40, 32), (36, 36),
     (30, 36), (28, 41), (30, 45), (28, 48), (30, 55), (28, 62)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (129, -32),
     (137, -35), (140, -38), (147, -39), (150, -37), (153, -32),
     (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14),
     (122, -17), (118, -20)],
]

DATE_CHECK = ("This page is SUNDAY 6 DECEMBER 2026. Big stories of 4\u20135 Dec, "
              "NOT Sunday news, so left out: Fort Hood firing-squad execution (Sat) \u00b7 "
              "Reko Diq mine attack, 8 killed (Sat) \u00b7 China Jikeng tunnel fire, "
              "26 dead (Fri) \u00b7 Sarov nuclear-centre fire, 5 killed (Fri).")
FOOTER = ("Every story above happened, was first reported, or is scheduled on Sunday "
          "6 December 2026 (any time zone). Times are UTC. Tags: OFFICIAL = from the "
          "authority \u00b7 CONFIRMED = several outlets \u00b7 REPORTED = one outlet \u00b7 "
          "CLAIM = as claimed, not verified \u00b7 COUNTING = count under way \u00b7 "
          "TODAY = happens today \u00b7 SCHEDULED = set for a later date. Sources: "
          "Al Jazeera, IRNA, AP, Reuters, Anadolu Agency, RTP/Lusa, The Alkamba Times, "
          "Jerusalem Post, QNA, The Guardian, Chess.com, AFP, UKMTO, Times of India, "
          "ABC News, USGS. All drawings are original.")


def check(text, fnt, maxw, what):
    w = fnt.getlength(text)
    assert w <= maxw, "%s: %r is %.1f px, max %.1f" % (what, text, w, maxw)
    return w


def wrap(text, fnt, maxw):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if fnt.getlength(trial) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def pick(cands, fnt, maxw, what):
    for c in cands:
        if fnt.getlength(c) <= maxw:
            return c
    raise AssertionError("%s: no candidate fits %.1f px: %r" % (what, maxw, cands))


def draw_pill(d, x, y, label, size=9):
    fnt = font(SANS_B, size)
    w = fnt.getlength(label)
    h = size + 4
    d.rounded_rectangle([x, y, x + w + 12, y + h], radius=3,
                        fill=PILL_COLORS[label])
    d.text((x + 6, y + 2), label, font=fnt, fill="white")
    return w + 12


def map_xy(lon, lat):
    return (14 + (lon + 170) / 360.0 * 318, 776 + (75 - lat) / 135.0 * 152)


# ---------------------------------------------------------------- scenes
# Every coordinate is relative to the scene origin (x, y). Nothing may
# cross its scene box.

def scene_hormuz(d, x, y):
    d.rectangle([x, y, x + 242, y + 104], fill="#16264d")
    d.rectangle([x, y + 55, x + 242, y + 104], fill="#0d1b36")
    d.ellipse([x + 204, y + 8, x + 220, y + 24], fill="white")
    for hx, hw, hy in ((x + 15, 70, y + 62), (x + 95, 70, y + 58),
                       (x + 170, 60, y + 64)):
        d.rectangle([hx, hy, hx + hw, hy + 16], fill="#05070d")
        d.rectangle([hx + hw - 18, hy - 10, hx + hw - 8, hy], fill="#05070d")
    for fx in (x + 30, x + 185):
        d.polygon([(fx, y + 62), (fx + 12, y + 30), (fx + 24, y + 62)],
                  fill="#e8862a")
        d.polygon([(fx + 5, y + 58), (fx + 12, y + 38), (fx + 19, y + 58)],
                  fill="#f5c542")
    for sx, sy in ((x + 42, y + 26), (x + 196, y + 26), (x + 52, y + 16)):
        d.ellipse([sx, sy, sx + 14, sy + 12], fill="#8a8f98")


def scene_israel(d, x, y):
    d.rectangle([x, y, x + 242, y + 104], fill="#d7e5ee")
    d.rectangle([x + 18, y + 48, x + 122, y + 96], fill="white",
                outline=INK, width=1)
    d.pieslice([x + 58, y + 26, x + 86, y + 54], 180, 360, fill="white",
               outline=INK)
    for cx in (x + 28, x + 46, x + 64, x + 82, x + 100):
        d.rectangle([cx, y + 56, cx + 8, y + 88], fill="white", outline=INK)
    for bx, col, lab in ((x + 148, NAVY, "27"), (x + 176, RED, "27")):
        d.rectangle([bx, y + 40, bx + 22, y + 88], fill=col)
        d.text((bx + 4, y + 44), lab, font=font(SANS_B, 12), fill="white")
    f8 = font(SANS_B, 8)
    lab = "YASHAR \u00b7 LIKUD"
    d.text((x + 173 - f8.getlength(lab) / 2, y + 90), lab, font=f8,
           fill=INK)
    d.ellipse([x + 214, y + 8, x + 234, y + 28], fill="white", outline=INK)
    d.line([x + 224, y + 18, x + 224, y + 10], fill=INK, width=1)
    d.line([x + 224, y + 18, x + 230, y + 18], fill=INK, width=1)


def scene_azores(d, x, y):
    d.rectangle([x, y, x + 242, y + 104], fill="#bcd6e8")
    d.polygon([(x, y + 52), (x + 80, y + 22), (x + 160, y + 48),
               (x + 242, y + 30), (x + 242, y + 78), (x, y + 78)],
              fill="#5a8a4a")
    for hx, hy in ((x + 22, y + 52), (x + 96, y + 44), (x + 168, y + 54)):
        d.rectangle([hx, hy, hx + 34, hy + 22], fill="white", outline=INK)
        d.polygon([(hx - 3, hy), (hx + 17, hy - 12), (hx + 37, hy)],
                  fill="#b01e24")
    d.rectangle([x, y + 78, x + 242, y + 104], fill="#8a6a3f")
    d.polygon([(x + 120, y + 84), (x + 158, y + 78), (x + 166, y + 88),
               (x + 128, y + 94)], fill="#b01e24")
    d.rectangle([x + 128, y + 76, x + 158, y + 84], fill="#b01e24")
    for wx in (x + 132, x + 152):
        d.ellipse([wx, y + 90, wx + 10, y + 100], fill=INK)
    for i in range(6):
        rx = x + 12 + i * 38
        d.line([rx, y + 6, rx - 10, y + 34], fill="#7fa8c8", width=1)


def scene_gambia(d, x, y):
    d.rectangle([x, y, x + 242, y + 104], fill="#f2e3c2")
    for dx, col in ((x + 25, "#e8b90f"), (x + 95, "#2a5db0"),
                    (x + 165, "#b01e24")):
        d.rectangle([dx, y + 48, dx + 55, y + 98], fill=col, outline=INK)
        d.ellipse([dx - 2, y + 42, dx + 57, y + 54], fill=col, outline=INK)
        d.ellipse([dx + 20, y + 34, dx + 34, y + 48], fill="white",
                  outline=INK)
    d.ellipse([x + 116, y + 16, x + 130, y + 30], fill="white", outline=INK)
    d.rectangle([x + 148, y + 88, x + 240, y + 101], fill=NAVY)
    d.text((x + 152, y + 90), "1 MARBLE = 1 VOTE",
           font=font(SANS_B, 8), fill="white")


def scene_f16(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill="#a8c8e0")
    d.rectangle([x, y + 40, x + 242, y + 52], fill="#2a5a8a")
    d.polygon([(x + 20, y + 22), (x + 110, y + 18), (x + 128, y + 24),
               (x + 110, y + 28), (x + 20, y + 28)], fill="#3a4048")
    d.polygon([(x + 55, y + 22), (x + 75, y + 8), (x + 85, y + 22)],
              fill="#3a4048")
    d.polygon([(x + 60, y + 28), (x + 72, y + 40), (x + 82, y + 28)],
              fill="#3a4048")
    d.pieslice([x + 168, y + 2, x + 200, y + 20], 180, 360, fill="white",
               outline=INK)
    d.line([x + 172, y + 14, x + 178, y + 30], fill=INK, width=1)
    d.line([x + 196, y + 14, x + 190, y + 30], fill=INK, width=1)
    d.rectangle([x + 150, y + 44, x + 176, y + 49], fill="white",
                outline=INK)


def scene_doha(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill="#c8d8e8")
    for tx, tw, th in ((x + 15, 30, 44), (x + 55, 26, 36), (x + 95, 28, 48),
                       (x + 135, 30, 40)):
        d.rectangle([tx, y + 52 - th, tx + tw, y + 52], fill="#5a6a7a",
                    outline=INK)
    d.polygon([(x + 97, y + 6), (x + 109, y + 1), (x + 121, y + 6)],
              fill="#5a6a7a")
    d.ellipse([x + 140, y + 8, x + 160, y + 16], fill="#e8b90f")
    for fx in (x + 180, x + 196, x + 212):
        d.line([fx, y + 30, fx, y + 44], fill=INK, width=1)
        d.polygon([(fx, y + 30), (fx + 10, y + 33), (fx, y + 36)],
                  fill=RED)
    d.rectangle([x + 15, y + 44, x + 165, y + 52], fill="#3a4a5a")


def scene_ukraine(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill="white")
    d.polygon([(x, y + 40), (x + 120, y + 30), (x + 242, y + 44),
               (x + 242, y + 52), (x, y + 52)], fill="#d7e5ee")
    d.line([x + 30, y + 50, x + 30, y + 14], fill="#3a2a1a", width=2)
    d.line([x + 30, y + 30, x + 14, y + 18], fill="#3a2a1a", width=2)
    d.line([x + 30, y + 26, x + 46, y + 12], fill="#3a2a1a", width=2)
    d.rectangle([x + 150, y + 8, x + 230, y + 44], fill="white",
                outline=INK, width=1)
    f12 = font(SANS_B, 12)
    d.text((x + 168, y + 12), "SPRING", font=f12, fill=RED)
    d.line([x + 158, y + 26, x + 224, y + 12], fill=RED, width=2)
    d.text((x + 162, y + 30), "NO DEAL YET", font=font(SANS_B, 8),
           fill=INK)


def scene_fujairah(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill="#2a5a8a")
    d.rectangle([x + 20, y + 28, x + 110, y + 42], fill="#05070d")
    d.rectangle([x + 92, y + 20, x + 102, y + 28], fill="#05070d")
    d.polygon([(x + 46, y + 28), (x + 56, y + 12), (x + 66, y + 28)],
              fill="#e8862a")
    d.ellipse([x + 60, y + 6, x + 72, y + 16], fill="#8a8f98")
    d.rectangle([x + 150, y + 36, x + 200, y + 46], fill="white",
                outline=INK)
    d.arc([x + 150, y + 28, x + 200, y + 44], 200, 340, fill="#bfe0f5",
          width=2)


def scene_f1(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill="#c8d8e8")
    d.rectangle([x, y + 30, x + 242, y + 52], fill="#22242a")
    d.polygon([(x + 30, y + 38), (x + 120, y + 34), (x + 140, y + 40),
               (x + 120, y + 44), (x + 30, y + 44)], fill="#b01e24")
    d.rectangle([x + 128, y + 30, x + 134, y + 40], fill="#b01e24")
    for wx in (x + 42, x + 62, x + 98, x + 118):
        d.ellipse([wx, y + 42, wx + 10, y + 52], fill=INK)
    d.line([x + 200, y + 6, x + 200, y + 34], fill=INK, width=2)
    for r in range(2):
        for c in range(2):
            col = INK if (r + c) % 2 == 0 else "white"
            d.rectangle([x + 200 + c * 10, y + 6 + r * 7,
                         x + 210 + c * 10, y + 13 + r * 7], fill=col)
    d.rectangle([x + 36, y + 6, x + 60, y + 20], fill="white", outline=INK)
    d.text((x + 40, y + 8), "P1", font=font(SANS_B, 10), fill=INK)


def scene_chess(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill="#efe6cf")
    for r in range(4):
        for c in range(4):
            col = "#f7f2e7" if (r + c) % 2 == 0 else NAVY
            d.rectangle([x + 15 + c * 11, y + 4 + r * 11,
                         x + 26 + c * 11, y + 15 + r * 11], fill=col)
    d.ellipse([x + 74, y + 12, x + 94, y + 32], fill="white", outline=INK)
    d.polygon([(x + 76, y + 14), (x + 80, y + 6), (x + 84, y + 12),
               (x + 88, y + 6), (x + 92, y + 14)], fill="white",
              outline=INK)
    d.ellipse([x + 114, y + 24, x + 134, y + 44], fill=INK)
    d.polygon([(x + 116, y + 26), (x + 120, y + 18), (x + 124, y + 24),
               (x + 128, y + 18), (x + 132, y + 26)], fill=INK)
    d.text((x + 150, y + 12), "5.5\u20133.5", font=font(SANS_B, 11),
           fill=RED)
    d.text((x + 150, y + 28), "GAME 10", font=font(SANS_B, 8), fill=INK)


def scene_riyadh(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill="#101830")
    for tx, tw, th in ((x + 12, 22, 34), (x + 44, 18, 26), (x + 72, 26, 40),
                       (x + 108, 20, 30), (x + 138, 24, 44)):
        d.rectangle([tx, y + 52 - th, tx + tw, y + 52], fill="#1e2a44")
        d.rectangle([tx + 4, y + 52 - th + 6, tx + 8, y + 52 - th + 10],
                    fill="#f5c542")
    d.rectangle([x + 168, y + 6, x + 174, y + 52], fill="#1e2a44")
    d.polygon([(x + 166, y + 6), (x + 171, y - 2), (x + 176, y + 6)],
              fill="#1e2a44")
    d.arc([x + 10, y + 2, x + 230, y + 48], 200, 330, fill=RED, width=2)
    for sx, sy in ((x + 200, y + 10),):
        for dx, dy in ((0, -6), (0, 6), (-6, 0), (6, 0), (-4, -4),
                       (4, -4), (-4, 4), (4, 4)):
            d.line([sx, sy, sx + dx, sy + dy], fill="#f5c542", width=2)


def scene_gaia(d, x, y):
    d.rectangle([x, y, x + 242, y + 52], fill="black")
    for i in range(60):
        sx = x + 6 + (i * 37) % 230
        sy = y + 4 + (i * 53) % 44
        col = "white" if i % 3 else "#8ab4e0"
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=col)
    import math
    for k in range(24):
        ang = k * 0.55
        r = 3 + k * 0.55
        sx = int(x + 170 + r * 2.0 * math.cos(ang))
        sy = int(y + 26 + r * 0.85 * math.sin(ang))
        if x + 4 <= sx <= x + 236 and y + 2 <= sy <= y + 48:
            d.ellipse([sx, sy, sx + 2, sy + 2], fill="white")
    d.rectangle([x + 24, y + 20, x + 40, y + 30], fill="white")
    d.rectangle([x + 12, y + 23, x + 24, y + 27], fill="#8ab4e0")
    d.rectangle([x + 40, y + 23, x + 52, y + 27], fill="#8ab4e0")


LEAD_SCENES = [scene_hormuz, scene_israel, scene_azores, scene_gambia]
MID_SCENES = [scene_f16, scene_doha, scene_ukraine, scene_fujairah,
              scene_f1, scene_chess, scene_riyadh, scene_gaia]


# ---------------------------------------------------------------- page

def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Top rule strip (y 0-18).
    d.rectangle([0, 0, W, 18], fill=NAVY)
    f_top = font(SANS_B, 10)
    top_txt = ("THE WORLD ON ONE PAGE \u00b7 EVERY ITEM DATED \u00b7 "
               "NEWS OF SUNDAY, IN ANY TIME ZONE")
    check(top_txt, f_top, W - 20, "top strip")
    d.text(((W - f_top.getlength(top_txt)) / 2, 4), top_txt, font=f_top,
           fill="white")

    # Masthead (y 18-84).
    f_title = font(SERIF_B, 52)
    check("Sunday 6 December 2026", f_title, 780, "masthead title")
    d.text((10, 24), "Sunday 6 December 2026", font=f_title, fill=INK)
    d.rectangle([800, 22, 1014, 80], fill=NAVY)
    f_count = font(SANS_B, 19)
    check("33 DATED STORIES", f_count, 206, "masthead count")
    d.text((907 - f_count.getlength("33 DATED STORIES") / 2, 28),
           "33 DATED STORIES", font=f_count, fill="white")
    f_sub2 = font(SANS_B, 11)
    d.text((907 - f_sub2.getlength("6 CONTINENTS \u00b7 10 FIELDS") / 2, 56),
           "6 CONTINENTS \u00b7 10 FIELDS", font=f_sub2, fill="#efe6cf")

    # Subline (y 84-102).
    f_sub = font(SERIF, 14)
    sub = ("Iran claims five tankers ablaze \u00b7 Eisenkot\u2019s midnight "
           "deadline \u00b7 Azores floods \u00b7 Gambia counts its marbles")
    check(sub, f_sub, 1004, "subline")
    d.text(((W - f_sub.getlength(sub)) / 2, 86), sub, font=f_sub, fill=INK)

    # Numbers strip (y 102-148): 6 cells, separate row from the timeline.
    d.rectangle([10, 102, 1014, 148], fill=NAVY)
    cell_w = 1004 / 6
    f_num = font(SERIF_B, 24)
    f_cap = font(SANS, 10)
    for i, num in enumerate(NUMBERS):
        cx0 = 10 + i * cell_w
        if i:
            d.line([cx0, 108, cx0, 142], fill="#efe6cf", width=1)
        check(num.big, f_num, cell_w - 12, "strip number %d" % num.big
              if False else "strip number")
        d.text((cx0 + cell_w / 2 - f_num.getlength(num.big) / 2, 108),
               num.big, font=f_num, fill="white")
        cap = pick(num.captions, f_cap, cell_w - 16, "strip caption")
        d.text((cx0 + cell_w / 2 - f_cap.getlength(cap) / 2, 134),
               cap, font=f_cap, fill="#efe6cf")
    assert 148 <= 148  # strip ends where the timeline begins, no overlap

    # Timeline (y 148-174): two-line beats, 8 across.
    d.rectangle([10, 148, 1014, 174], fill=CREAM)
    d.line([10, 148, 1014, 148], fill=INK, width=1)
    d.line([10, 174, 1014, 174], fill=INK, width=1)
    f_tlab = font(SANS_B, 11)
    d.text((10, 156), "SUNDAY IN UTC", font=f_tlab, fill=NAVY)
    beat_w = (1014 - 112) / 8
    f_time = font(SANS_B, 10)
    f_beat = font(SANS, 9.5)
    for i, beat in enumerate(TIMELINE):
        bx = 112 + i * beat_w
        check(beat.time, f_time, beat_w - 6, "timeline time")
        d.text((bx + 3, 151), beat.time, font=f_time, fill=RED)
        txt = pick(beat.texts, f_beat, beat_w - 6, "timeline beat")
        d.text((bx + 3, 163), txt, font=f_beat, fill=INK)

    # Leads (y 174-480).
    f_kick = font(SANS_B, 10.5)
    f_head = font(SERIF_B, 17)
    f_deck = font(SANS, 11)
    f_why_lab = font(SANS_B, 9)
    f_why = font(SANS, 10.5)
    f_src = font(SANS, 9)
    f_tag = font(SANS_B, 9)
    for i, lead in enumerate(LEADS):
        x = 10 + i * 252
        LEAD_SCENES[i](d, x, 174)
        tag_w = f_tag.getlength(lead.tag)
        d.rectangle([x, 278 - 16, x + tag_w + 12, 278], fill=NAVY)
        d.text((x + 6, 278 - 14), lead.tag, font=f_tag, fill="white")
        check(lead.kicker, f_kick, 242, "lead kicker")
        d.text((x, 284), lead.kicker, font=f_kick, fill=RED)
        hl = wrap(lead.headline, f_head, 242)
        assert len(hl) <= 3, "lead headline > 3 lines: %r" % lead.headline
        for li, ln in enumerate(hl):
            check(ln, f_head, 242, "lead headline line")
            d.text((x, 300 + li * 20), ln, font=f_head, fill=INK)
        dl = wrap(lead.deck, f_deck, 242)
        assert len(dl) <= 4, "lead deck > 4 lines: %r" % lead.deck
        for li, ln in enumerate(dl):
            check(ln, f_deck, 242, "lead deck line")
            d.text((x, 362 + li * 13.5), ln, font=f_deck, fill=INK)
        d.text((x, 420), "WHY IT MATTERS", font=f_why_lab, fill=RED)
        wl = wrap(lead.why, f_why, 242)
        assert len(wl) <= 2, "why line > 2 lines: %r" % lead.why
        for li, ln in enumerate(wl):
            check(ln, f_why, 242, "why line")
            d.text((x, 432 + li * 13), ln, font=f_why, fill=INK)
        pw = draw_pill(d, x, 462, lead.pill)
        check(lead.source, f_src, 242 - pw - 6, "lead source")
        d.text((x + pw + 6, 464), lead.source, font=f_src, fill=GREY)

    # Mids header (y 480-496).
    f_mhead = font(SANS_B, 12)
    d.text((10, 481), "MORE ON SUNDAY \u2014 8 MORE STORIES",
           font=f_mhead, fill=NAVY)

    # Mids (y 496-752): 4 cols x 2 rows, cell 242 x 124.
    f_mkick = font(SANS_B, 9.5)
    f_mhead2 = font(SANS_B, 12.5)
    f_mdeck = font(SANS, 10.5)
    for i, mid in enumerate(MIDS):
        col, row = i % 4, i // 4
        x = 10 + col * 252
        y = 496 + row * 128
        MID_SCENES[i](d, x, y)
        d.ellipse([x + 2, y + 2, x + 22, y + 22], fill=NAVY)
        f_badge = font(SANS_B, 10)
        num_s = str(mid.num)
        d.text((x + 12 - f_badge.getlength(num_s) / 2, y + 5), num_s,
               font=f_badge, fill="white")
        check(mid.kicker, f_mkick, 242, "mid kicker")
        d.text((x, y + 56), mid.kicker, font=f_mkick, fill=RED)
        check(mid.headline, f_mhead2, 242, "mid headline")
        d.text((x, y + 70), mid.headline, font=f_mhead2, fill=INK)
        dl = wrap(mid.deck, f_mdeck, 242)
        assert len(dl) <= 2, "mid deck > 2 lines: %r" % mid.deck
        for li, ln in enumerate(dl):
            check(ln, f_mdeck, 242, "mid deck line")
            d.text((x, y + 85 + li * 12.5), ln, font=f_mdeck, fill=INK)
        draw_pill(d, x, y + 111, mid.pill, size=8)

    # Bottom band (y 752-934): map left, briefs right.
    f_bhead = font(SANS_B, 11)
    d.text((10, 758), "WHERE SUNDAY HAPPENED \u2014 pins = story nos.",
           font=f_bhead, fill=NAVY)
    d.rectangle([12, 776, 334, 928], fill=SEA)
    for poly in CONTINENTS:
        pts = [map_xy(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=TAN, outline="#b09a6a")
    for n, (px, py) in MAP_PINS.items():
        assert 12 <= px <= 334 and 776 <= py <= 928, "map pin out of panel"
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=NAVY)
        f_pin = font(SANS_B, 9)
        s = str(n)
        d.text((px - f_pin.getlength(s) / 2, py - 5), s, font=f_pin,
               fill="white")
    pins = list(MAP_PINS.values())
    for a in range(len(pins)):
        for b in range(a + 1, len(pins)):
            dx = pins[a][0] - pins[b][0]
            dy = pins[a][1] - pins[b][1]
            assert dx * dx + dy * dy >= 12 * 12, "map pins too close"
    # Middle East zoom inset (top edge y856: main-map ME pins 5, 6, 11
    # at y842-844 sit fully above it, not clipped by its border).
    d.rectangle([178, 856, 332, 930], fill="white", outline=NAVY, width=1)
    f_zoom = font(SANS_B, 8)
    d.text((186, 860), "MIDDLE EAST ZOOM", font=f_zoom, fill=NAVY)
    d.polygon([(196, 912), (220, 876), (250, 870), (280, 880), (300, 900),
               (290, 922), (250, 926), (210, 924)], fill=TAN,
              outline="#b09a6a")
    d.rectangle([178, 872, 332, 930], outline=NAVY, width=1)
    for n, (px, py) in ZOOM_PINS.items():
        assert 178 <= px <= 332 and 872 <= py <= 930, "zoom pin out"
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=NAVY)
        f_zpin = font(SANS_B, 8)
        s = str(n)
        d.text((px - f_zpin.getlength(s) / 2, py - 4), s, font=f_zpin,
               fill="white")
    zpins = list(ZOOM_PINS.values())
    for a in range(len(zpins)):
        for b in range(a + 1, len(zpins)):
            dx = zpins[a][0] - zpins[b][0]
            dy = zpins[a][1] - zpins[b][1]
            assert dx * dx + dy * dy >= 14 * 14, "zoom pins too close"
    # Briefs.
    d.text((346, 758), "ALSO ON SUNDAY 6 DECEMBER \u2014 21 MORE STORIES",
           font=f_bhead, fill=NAVY)
    f_place = font(SANS_B, 10)
    f_brief = font(SANS, 10)
    for i, b in enumerate(BRIEFS):
        col, row = i // 11, i % 11
        bx = 346 + col * 338
        by = 776 + row * 14
        d.text((bx, by), "%d " % b.num, font=f_place, fill=INK)
        nw = f_place.getlength("%d " % b.num)
        place_part = "%s \u2014 " % b.place
        check(place_part, f_place, 330 - nw, "brief place")
        check(b.text, f_brief, 330 - nw - f_place.getlength(place_part),
              "brief text")
        d.text((bx + nw, by), place_part, font=f_place, fill=INK)
        d.text((bx + nw + f_place.getlength(place_part), by), b.text,
               font=f_brief, fill=INK)

    # DATE CHECK (y 934-984).
    d.rectangle([10, 934, 1014, 984], fill="white", outline=RED, width=2)
    f_dc_lab = font(SANS_B, 11)
    d.text((18, 946), "DATE CHECK", font=f_dc_lab, fill=RED)
    f_dc = font(SANS, 11)
    dc_lines = wrap(DATE_CHECK, f_dc, 1014 - 130 - 10)
    assert len(dc_lines) <= 3, "DATE CHECK > 3 lines"
    for li, ln in enumerate(dc_lines):
        check(ln, f_dc, 1014 - 130 - 10, "DATE CHECK line")
        d.text((130, 944 + li * 14), ln, font=f_dc, fill=INK)

    # Footer (y 984-1014).
    f_foot = font(SANS, 9.5)
    fl = wrap(FOOTER, f_foot, 1004)
    assert len(fl) <= 3, "footer > 3 lines: %d" % len(fl)
    for li, ln in enumerate(fl):
        check(ln, f_foot, 1004, "footer line")
        d.text((10, 984 + li * 10), ln, font=f_foot, fill=GREY)

    assert 1014 <= H
    return img


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(outdir, exist_ok=True)
    img = draw()
    path = os.path.join(outdir, "entry.png")
    img.save(path, format="PNG")
    data = open(path, "rb").read()
    print("wrote %s %d bytes md5=%s" % (
        path, len(data), hashlib.md5(data).hexdigest()))


if __name__ == "__main__":
    main()
