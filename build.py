#!/usr/bin/env python3
"""NI06 v6 — "Sunday 6 December 2026" world-news broadsheet, 1024x1024.

Renders entry.png (PIL only, deterministic: no time, no randomness,
records in fixed order). Run: python3 build.py  ->  writes entry.png
beside this file. main.py (stdlib only) then delivers that file.
"""

import os
import sys
from typing import NamedTuple

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def _font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: _font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
F_SANS_B = lambda s: _font("DejaVuSans-Bold.ttf", s)     # noqa: E731
F_SANS = lambda s: _font("DejaVuSans.ttf", s)            # noqa: E731

# ---------------------------------------------------------------- palette
PAPER = "#f7f2e7"
INK = "#1a1a2e"
NAVY = "#14264d"
RED = "#b01e24"
CREAM = "#efe6cf"
SEA = "#cfe0ea"
GREY = "#5a5a66"
GREEN = "#1e7d32"
PURPLE = "#6a1b9a"
AMBER = "#b26a00"
TEAL = "#0f766e"
DARKBLUE = "#1f3a6e"

PILL_COLORS = {
    "CLAIM": RED,
    "REPORTED": DARKBLUE,
    "CONFIRMED": GREEN,
    "COUNTING": PURPLE,
    "SCHEDULED": AMBER,
    "TODAY": TEAL,
}

W, H = 1024, 1024

# ---------------------------------------------------------------- data
class Lead(NamedTuple):
    num: int
    kicker: str
    headline: str
    deck: str
    why: str
    pill: str
    source: str
    place: str


class Mid(NamedTuple):
    num: int
    kicker: str
    headline: str
    deck: str
    pill: str
    source: str


class Brief(NamedTuple):
    place: str
    text: str
    tag: str


LEADS = [
    Lead(1, "1 \u00b7 MIDDLE EAST \u2014 STRAIT OF HORMUZ",
         "Iran says five oil tankers are on fire in Hormuz",
         "IRGC navy says the ships ran crude on \u201cunauthorised routes\u201d with "
         "tracking off. Not verified; UKMTO reported three struck. Desh "
         "Viraat hit off Fujairah.",
         "A fifth of the world\u2019s oil moves through the strait.",
         "CLAIM", "IRGC via Al Jazeera, IRNA", "STRAIT OF HORMUZ"),
    Lead(2, "2 \u00b7 MIDDLE EAST \u2014 ISRAEL",
         "Eisenkot\u2019s deadline to oust Netanyahu",
         "Six of Bennett\u2019s MKs join his Yashar: 27 seats, level with "
         "Likud. He must show the president a coalition by midnight \u2014 or ask "
         "for more time.",
         "A deal could end Netanyahu\u2019s long rule.",
         "REPORTED", "Anadolu, Al Jazeera", "JERUSALEM"),
    Lead(3, "3 \u00b7 EUROPE \u2014 PORTUGAL",
         "Floods sweep cars through Azores streets",
         "Torrential rain swamps S\u00e3o Miguel island: 13 people lightly hurt, "
         "23 displaced, cars carried down streets in Lagoa, the hardest-hit "
         "town.",
         "Cars and streets swamped on the islands\u2019 main island.",
         "CONFIRMED", "Al Jazeera, RTP, Lusa", "S\u00c3O MIGUEL"),
    Lead(4, "4 \u00b7 AFRICA \u2014 THE GAMBIA",
         "Gambia counts its marbles: result due",
         "One marble per voter, dropped in a drum per candidate. Barrow "
         "leads the early count with 49.0%; the electoral commission announces "
         "the result on Sunday.",
         "A Barrow win means 15 years in power.",
         "COUNTING", "The Alkamba Times", "BANJUL"),
]

MIDS = [
    Mid(5, "5 \u00b7 INDIA", "7 states to ratify women\u2019s quota",
        "Seven states start ratifying the quota law from Monday; 33% of "
        "seats for women.", "SCHEDULED", "Times of India"),
    Mid(6, "6 \u00b7 AUSTRALIA", "South Australia bakes at 46\u00b0C",
        "South Australia hits 46\u00b0C on Sunday; heat tops 40\u00b0C across the "
        "mainland.", "CONFIRMED", "The Guardian, ABC News"),
    Mid(7, "7 \u00b7 CHINA", "US: China\u2019s space test \u2018brazen\u2019",
        "Paparo says China fired a weapon from orbit in October and tried "
        "to mask it.", "REPORTED", "Reuters"),
    Mid(8, "8 \u00b7 TECH", "AI models found encryption flaws",
        "Unreleased models at OpenAI and Anthropic found weak maths behind "
        "online encryption.", "CONFIRMED", "AP"),
    Mid(9, "9 \u00b7 INDIA\u2013CANADA", "Modi to Ottawa, trade deal \u2018close\u2019",
        "Canada says a trade pact is \u2018very close\u2019 before Modi\u2019s visit on "
        "11\u201312 December.", "REPORTED", "Times of India"),
    Mid(10, "10 \u00b7 ABU DHABI", "Hadjar on pole for F1 finale",
        "Hadjar\u2019s first pole; champion Antonelli starts beside him "
        "tonight.", "TODAY", "Reuters"),
    Mid(11, "11 \u00b7 LEBANON \u2014 BEIRUT", "Hezbollah protest blocks Beirut",
        "Beirut roads blocked for a fifth day; 80+ security hurt as "
        "Qassem vows more.", "REPORTED", "Reuters, IANS"),
    Mid(12, "12 \u00b7 VENEZUELA \u2014 GUANARE", "Machado convoy hit in Venezuela",
        "Chavistas stone cars on her pilgrimage; nobody hurt, interim "
        "president urges calm.", "REPORTED", "Reuters, RT\u00c9"),
]

BRIEFS = [
    Brief("GAZA", "IDF says two Hamas operatives killed in Gaza.", "IDF"),
    Brief("RIYADH", "Houthi missile at Riyadh downed; third night.", "Reuters"),
    Brief("SYDNEY", "41\u00b0C heatwave; Bondi curbs 3\u201310:30 p.m.", "ABC"),
    Brief("INDIA", "Modi at police chiefs\u2019 talks; KL Rahul ODI deputy.", "TOI"),
    Brief("UNESCO", "Henna named heritage; India now has 17.", "UNESCO"),
    Brief("BALI", "Indonesia shows a $194bn investment pipeline.", "ANTARA"),
    Brief("WASHINGTON", "Trump pardons jazz icon Billie Holiday.", "AP"),
    Brief("CRIMEA", "CLAIM: Partisans say they cut power to a base.", "KI"),
    Brief("DOHA", "Araghchi hints at a nuclear doctrine shift.", "AJ"),
    Brief("THE HAGUE", "Witness: Duterte ran Davao police killings.", "ICC"),
    Brief("FOOTBALL", "Chelsea beat 10-man Liverpool 3-0.", "BBC"),
    Brief("US FOOTBALL", "Indiana beats UCLA 31-21, wins Big Ten.", "ESPN"),
    Brief("NEW YORK", "Chef Liang Jie Cai dies after subway attack.", "NYT"),
    Brief("LOS ANGELES", "Roscoe\u2019s pauses Southern California ops.", "AP"),
    Brief("NEW YORK", "Pioneer Works cancels Press Play festival.", "NYT"),
    Brief("PYONGYANG", "Kim\u2019s China visit called \u201chistoric\u201d.", "TASS"),
    Brief("WASHINGTON", "CIA: Iran\u2019s oil revenue ends this month.", "NBC"),
    Brief("GAZA", "Winter storms flood tent camps again.", "AJ"),
    Brief("F-16", "Friendly-fire probe; pilot saved by drone boat.", "JP"),
    Brief("DOHA", "Forum day 2: 6,750 people, 126 countries.", "QNA"),
    Brief("JAPAN", "M4.6 quake off Tatsug\u014d; no tsunami warning.", "USGS"),
]

NUMBERS = [
    ("5", "tankers ablaze, Iran claims"),
    ("27\u201327", "Yashar level with Likud"),
    ("7", "states to ratify women\u2019s quota"),
    ("0 of 9", "nuclear powers at UN AI talks"),
    ("20", "Indian sailors dead this year"),
    ("$45bn", "US munitions gap, Pentagon"),
]

TIMELINE = [
    ("00:01", "IRGC tanker claim"),
    ("00:21", "Azores flood videos"),
    ("00:42", "Eisenkot +6 MKs"),
    ("03:00", "Barrow 49%"),
    ("13:00", "F1 finale lights out"),
    ("21:59", "Eisenkot deadline"),
]

DATE_CHECK = (
    "This page is SUNDAY 6 DECEMBER 2026. Big stories of 4\u20135 Dec, NOT Sunday "
    "news, so left out: Fort Hood firing-squad execution (Sat) \u00b7 Reko Diq mine "
    "attack, 8 killed (Sat) \u00b7 China Jikeng tunnel fire, 26 dead (Fri) \u00b7 Sarov "
    "nuclear-centre fire, 5 killed (Fri) \u00b7 Waltz named press secretary (Fri) \u00b7 "
    "Bethlehem tree lit (Sat) \u00b7 Man Utd bus blockade (Sat)."
)

FOOTER = (
    "Every story above happened, was first reported, or is scheduled on Sunday 6 "
    "December 2026 (any time zone). Times are UTC. Tags: OFFICIAL = from the "
    "authority \u00b7 CONFIRMED = several outlets \u00b7 REPORTED = one outlet \u00b7 CLAIM = "
    "as claimed, not verified \u00b7 COUNTING = count under way \u00b7 TODAY = happens "
    "today \u00b7 SCHEDULED = set for a later date \u00b7 ONGOING = still happening. "
    "Sources: Al Jazeera, IRNA, AP, Reuters, Anadolu Agency, RTP/Lusa, The Alkamba "
    "Times, Jerusalem Post, QNA, The Guardian, AFP, UKMTO, Times of India, ABC "
    "News, USGS, RT\u00c9. All drawings are original."
)

# ---------------------------------------------------------------- text fit
def wrap(text, font, maxw):
    """Greedy word wrap; asserts every produced line fits maxw."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if font.getlength(trial) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for ln in lines:
        assert font.getlength(ln) <= maxw, f"line too wide: {ln!r}"
    return lines


def fit(text, font, maxw, what):
    w = font.getlength(text)
    assert w <= maxw, f"{what} too wide ({w:.1f} > {maxw}): {text!r}"
    return w

# ---------------------------------------------------------------- map
def _proj(lon, lat):
    return (14 + (lon + 170) / 360 * 318, 774 + (75 - lat) / 130 * 156)


CONTINENTS = {
    "americas": "#d8c9a3",
    "europe": "#b9c4a3",
    "africa": "#e0c48f",
    "asia": "#d3b98a",
    "australia": "#c9b18a",
}

POLYS = [
    ("americas", [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60),
                  (-135, 58), (-130, 54), (-125, 49), (-124, 42), (-120, 34),
                  (-114, 29), (-110, 24), (-105, 20), (-97, 16), (-92, 15),
                  (-86, 12), (-83, 9), (-80, 8), (-77, 8), (-80, 13),
                  (-84, 16), (-87, 21), (-90, 21), (-91, 19), (-97, 26),
                  (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32),
                  (-76, 35), (-74, 40), (-70, 42), (-66, 45), (-60, 47),
                  (-65, 50), (-60, 52), (-64, 58), (-68, 58), (-72, 62),
                  (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-110, 68),
                  (-125, 70), (-140, 70), (-155, 71), (-165, 68)]),
    ("americas", [(-77, 8), (-80, 4), (-81, -3), (-80, -6), (-77, -12),
                  (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44),
                  (-74, -50), (-70, -54), (-66, -55), (-68, -50), (-65, -45),
                  (-62, -41), (-58, -35), (-52, -32), (-48, -28), (-41, -23),
                  (-35, -18), (-35, -9), (-40, -5), (-44, -3), (-50, 0),
                  (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12),
                  (-76, 10)]),
    ("europe", [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50),
                (2, 51), (5, 53), (8, 57), (10, 59), (6, 60), (5, 62),
                (10, 64), (13, 66), (18, 69), (25, 71), (30, 70), (32, 68),
                (28, 65), (24, 60), (21, 55), (18, 54), (14, 54), (12, 50),
                (14, 45), (19, 42), (23, 40), (26, 38), (23, 36), (16, 38),
                (15, 40), (12, 42), (10, 44), (8, 44), (3, 43), (0, 40),
                (-2, 37), (-6, 36), (-9, 37)]),
    ("europe", [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-2, 57), (0, 53),
                (1, 51), (-2, 51), (-4, 50)]),
    ("europe", [(-22, 64), (-18, 63), (-14, 64), (-15, 66), (-19, 66),
                (-22, 65)]),
    ("africa", [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15),
                (-16, 12), (-13, 8), (-8, 5), (-4, 5), (2, 6), (6, 4),
                (9, 4), (9, 0), (12, -5), (13, -10), (12, -17), (14, -22),
                (16, -28), (19, -34), (25, -34), (28, -33), (32, -29),
                (35, -24), (40, -16), (40, -10), (42, -4), (46, 0), (51, 2),
                (51, 11), (46, 11), (43, 12), (40, 15), (39, 18), (37, 22),
                (35, 28), (33, 31), (30, 32), (25, 32), (20, 32), (15, 32),
                (10, 34), (6, 37), (0, 36)]),
    ("asia", [(27, 41), (30, 36), (36, 36), (35, 31), (39, 21), (43, 12),
              (45, 13), (48, 14), (52, 15), (55, 17), (57, 20), (59, 23),
              (57, 26), (54, 26), (52, 25), (50, 26), (48, 29), (48, 30),
              (56, 27), (58, 25), (61, 25), (66, 25), (68, 23), (70, 21),
              (72, 20), (73, 16), (75, 13), (77, 8), (80, 7), (80, 10),
              (80, 15), (83, 18), (86, 20), (89, 22), (92, 20), (94, 17),
              (97, 15), (98, 11), (99, 8), (101, 6), (103, 2), (104, 1),
              (103, 3), (101, 7), (100, 10), (100, 13), (103, 10), (105, 9),
              (106, 11), (109, 13), (109, 16), (106, 20), (108, 21),
              (110, 20), (112, 21), (114, 22), (116, 23), (118, 25),
              (120, 28), (121, 31), (120, 34), (122, 37), (124, 40),
              (127, 40), (130, 42), (132, 43), (135, 44), (138, 46),
              (141, 50), (142, 54), (141, 59), (137, 55), (135, 59),
              (130, 62), (125, 68), (120, 70), (115, 72), (110, 73),
              (105, 76), (100, 76), (95, 75), (90, 75), (85, 74), (80, 73),
              (75, 72), (70, 72), (68, 70), (66, 69), (62, 68), (58, 68),
              (55, 68), (50, 69), (45, 68), (40, 67), (35, 66), (32, 69),
              (30, 64), (28, 60), (30, 55), (32, 52), (35, 50), (38, 48),
              (40, 46), (42, 44), (40, 42), (36, 41), (33, 41), (30, 41),
              (27, 41)]),
    ("asia", [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35),
              (140, 37), (141, 39), (141, 41), (143, 42), (141, 44),
              (140, 42), (139, 39), (137, 37), (135, 34), (133, 34),
              (131, 32)]),
    ("australia", [(113, -22), (114, -30), (115, -33), (118, -35),
                   (124, -33), (129, -32), (132, -32), (135, -35),
                   (138, -35), (140, -38), (142, -39), (146, -39),
                   (148, -38), (150, -37), (150, -34), (153, -32),
                   (153, -27), (150, -23), (146, -19), (142, -15),
                   (142, -11), (137, -12), (135, -12), (132, -11),
                   (130, -13), (126, -14), (122, -17), (118, -20),
                   (114, -22)]),
    ("africa", [(44, -16), (47, -15), (50, -16), (50, -20), (48, -24),
                (45, -25), (43, -22)]),
    ("australia", [(167, -45), (170, -43), (174, -41), (176, -38),
                   (178, -38), (175, -40), (172, -43), (168, -46)]),
    ("asia", [(95, 5), (100, 0), (104, -3), (106, -6), (103, -5), (99, 0),
              (96, 4)]),
    ("asia", [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (113, -3),
              (110, -1)]),
    ("asia", [(131, -1), (136, -2), (141, -3), (141, -8), (136, -8),
              (132, -4)]),
]

PINS = {
    1: (222, 820), 2: (188, 824), 3: (140, 816), 4: (150, 846),
    5: (233, 837), 6: (298, 894), 7: (256, 820), 8: (80, 816),
    9: (97, 807), 10: (210, 836), 11: (204, 814), 12: (106, 852),
}

ARABIA = [(35, 31), (39, 21), (43, 12), (45, 13), (48, 14), (52, 15),
          (55, 17), (57, 20), (59, 23), (57, 26), (54, 26), (52, 25),
          (50, 26), (48, 29), (48, 30), (44, 29), (42, 25), (39, 29),
          (36, 32)]
LEVANT = [(34, 31), (36, 31), (36, 33), (34, 33)]

ZOOM_PINS = {2: (202, 894), 11: (220, 882), 10: (256, 908), 1: (268, 890)}


def _check_pins(pins, mind, what):
    items = sorted(pins.items())
    for (n1, (x1, y1)), (n2, (x2, y2)) in zip(items, items[1:]):
        pass
    for i, (n1, (x1, y1)) in enumerate(items):
        for n2, (x2, y2) in items[i + 1:]:
            d = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
            assert d >= mind, f"{what} pins {n1}/{n2} only {d:.1f}px apart"


# ---------------------------------------------------------------- lead scenes
def _place_band(d, x, y, w, label):
    """Navy place-tag band across the bottom 16px of a lead scene."""
    d.rectangle([x, y + 88, x + w - 1, y + 103], fill=NAVY)
    d.text((x + 6, y + 91), label, font=F_SANS_B(9), fill="white")


def scene_hormuz(d, x, y):
    d.rectangle([x, y, x + 241, y + 103], fill="#0e1e3a")
    for sx, sy in ((18, 10), (52, 22), (96, 8), (150, 16), (196, 26)):
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill="white")
    d.ellipse([x + 212, y + 8, x + 226, y + 22], fill="#f5e9c8")
    d.rectangle([x, y + 62, x + 241, y + 103], fill="#14355f")
    for wx in range(0, 242, 26):
        d.arc([x + wx, y + 66, x + wx + 22, y + 76], 180, 360, fill="white")
    hulls = [(12, 78, 62), (88, 70, 58), (168, 80, 56)]
    for k, (hx, hy, hw) in enumerate(hulls):
        d.rectangle([x + hx, y + hy, x + hx + hw, y + hy + 14], fill="#101418")
        d.rectangle([x + hx, y + hy, x + hx + hw, y + hy + 4], fill="#7a3b2e")
        d.rectangle([x + hx + hw // 2 - 3, y + hy - 8, x + hx + hw // 2 + 3,
                     y + hy], fill="white")
        for px in range(hx + 6, hx + hw - 4, 12):
            d.ellipse([x + px, y + hy + 7, x + px + 2, y + hy + 9],
                      fill="#ffd76a")
    for fx, fh in ((30, 34), (186, 30)):
        d.polygon([(x + fx, y + 78), (x + fx + 7, y + 78 - fh),
                   (x + fx + 14, y + 78)], fill="#ff7a1a")
        d.polygon([(x + fx + 3, y + 78), (x + fx + 7, y + 78 - fh + 12),
                   (x + fx + 11, y + 78)], fill="#ffd23e")
        d.ellipse([x + fx - 6, y + 78 - fh - 14, x + fx + 8, y + 78 - fh - 2],
                  fill="#8a8f96")
        d.ellipse([x + fx + 2, y + 78 - fh - 22, x + fx + 14, y + 78 - fh - 10],
                  fill="#6a6f76")
        d.ellipse([x + fx - 2, y + 92, x + fx + 18, y + 100], fill="#ff7a1a")
    _place_band(d, x, y, 242, "STRAIT OF HORMUZ")


def scene_israel(d, x, y):
    for i in range(88):
        t = i / 87
        r = int(0xA8 + (0xD7 - 0xA8) * t)
        g = int(0xC8 + (0xE5 - 0xC8) * t)
        b = int(0xE0 + (0xEE - 0xE0) * t)
        d.line([x, y + i, x + 241, y + i], fill=(r, g, b))
    # Knesset: white building, navy outline, columns + pediment + dome
    d.rectangle([x + 8, y + 46, x + 128, y + 88], fill="white",
                outline=NAVY, width=2)
    for cx in range(18, 124, 14):
        d.line([x + cx, y + 54, x + cx, y + 80], fill=NAVY, width=2)
    d.polygon([(x + 8, y + 46), (x + 68, y + 26), (x + 128, y + 46)],
              fill="white", outline=NAVY)
    d.pieslice([x + 54, y + 18, x + 82, y + 38], 180, 360, fill="white",
               outline=NAVY)
    for sy in (84, 80, 76):
        d.line([x + 4, y + sy, x + 132, y + sy], fill=NAVY, width=1)
    # 27 / 27 bars, right side; bars end y+76, labels at y+79
    for bx, col in ((150, NAVY), (186, "#7a1e22")):
        d.rectangle([x + bx, y + 30, x + bx + 28, y + 76], fill=col)
        d.text((x + bx + 14, y + 48), "27", font=F_SANS_B(13), fill="white",
               anchor="mm")
    d.text((x + 164, y + 79), "YASHAR", font=F_SANS_B(7), fill=INK,
           anchor="ma")
    d.text((x + 200, y + 79), "LIKUD", font=F_SANS_B(7), fill=INK,
           anchor="ma")
    # midnight clock, top right
    d.ellipse([x + 214, y + 6, x + 234, y + 26], fill="white", outline=INK)
    d.line([x + 224, y + 16, x + 224, y + 9], fill=INK, width=2)
    d.line([x + 224, y + 16, x + 224, y + 9], fill=INK, width=2)
    _place_band(d, x, y, 242, "JERUSALEM")


def scene_azores(d, x, y):
    d.rectangle([x, y, x + 241, y + 103], fill="#9db3c4")
    d.ellipse([x + 14, y + 6, x + 66, y + 22], fill="#e8edf0")
    d.ellipse([x + 150, y + 10, x + 210, y + 26], fill="#dfe6ea")
    d.polygon([(x, y + 58), (x + 70, y + 30), (x + 150, y + 58),
               (x + 150, y + 104), (x, y + 104)], fill="#5d8a4a")
    d.polygon([(x + 90, y + 62), (x + 170, y + 36), (x + 242, y + 62),
               (x + 242, y + 104), (x + 90, y + 104)], fill="#4a7a3e")
    houses = [(18, 44), (104, 40), (182, 46)]
    for hx, hy in houses:
        d.rectangle([x + hx, y + hy, x + hx + 34, y + hy + 20], fill="white",
                    outline=INK)
        d.polygon([(x + hx - 3, y + hy), (x + hx + 17, y + hy - 12),
                   (x + hx + 37, y + hy)], fill="#b01e24")
        d.rectangle([x + hx + 14, y + hy + 10, x + hx + 20, y + hy + 20],
                    fill="#3a2e22")
    d.rectangle([x, y + 70, x + 241, y + 103], fill="#8a6d4b")
    for wx in range(0, 242, 30):
        d.arc([x + wx, y + 74, x + wx + 26, y + 84], 180, 360, fill="white")
        d.arc([x + wx + 8, y + 88, x + wx + 34, y + 98], 180, 360,
              fill="#e8dcc8")
    # tilted red car, half-sunk in the flood
    d.polygon([(x + 96, y + 82), (x + 128, y + 76), (x + 132, y + 86),
               (x + 100, y + 92)], fill="#c22a2a")
    d.polygon([(x + 104, y + 78), (x + 122, y + 75), (x + 124, y + 81),
               (x + 106, y + 84)], fill="#7ec3e8")
    d.ellipse([x + 102, y + 88, x + 108, y + 94], fill="#1a1a1a")
    d.ellipse([x + 122, y + 84, x + 128, y + 90], fill="#1a1a1a")
    for rx in range(6, 242, 24):
        d.line([x + rx, y + 4, x + rx - 10, y + 66], fill="#c8d6de", width=1)
    _place_band(d, x, y, 242, "S\u00c3O MIGUEL")


def scene_gambia(d, x, y):
    d.rectangle([x, y, x + 241, y + 103], fill="#f6e8a8")
    d.ellipse([x + 208, y + 8, x + 226, y + 26], fill="#ffd23e",
              outline="#e8a800")
    drums = [(30, "#f2c200"), (102, "#2a6fc2"), (174, "#c22a2a")]
    for dx, col in drums:
        d.rectangle([x + dx, y + 46, x + dx + 44, y + 88], fill=col,
                    outline=INK)
        d.ellipse([x + dx, y + 40, x + dx + 44, y + 52], fill=col,
                  outline=INK)
        d.ellipse([x + dx + 16, y + 30, x + dx + 28, y + 42], fill="white",
                  outline=INK)
        d.ellipse([x + dx + 6, y + 60, x + dx + 14, y + 68], fill="white",
                  outline=INK)
    d.ellipse([x + 118, y + 18, x + 128, y + 28], fill="white", outline=INK)
    d.rectangle([x, y + 88, x + 241, y + 103], fill="#4a7a3e")
    _place_band(d, x, y, 242, "BANJUL")
    d.text((x + 236, y + 91), "1 MARBLE = 1 VOTE", font=F_SANS_B(8),
           fill="white", anchor="ra")

# ---------------------------------------------------------------- mid scenes
def scene_india(d, x, y):
    d.rectangle([x, y, x + 241, y + 51], fill="#f3e6c8")
    d.rectangle([x + 52, y + 22, x + 190, y + 46], fill="#b5653a")
    for cx in range(60, 186, 16):
        d.line([x + cx, y + 26, x + cx, y + 44], fill="#f3e6c8", width=2)
    d.rectangle([x + 96, y + 18, x + 146, y + 46], fill="#c9703f")
    d.pieslice([x + 104, y + 2, x + 138, y + 24], 180, 360, fill="#a34d2a",
               outline="#7a3a20")
    d.rectangle([x + 118, y + 30, x + 124, y + 44], fill="#3a2e22")
    d.rectangle([x + 196, y + 6, x + 236, y + 20], fill="white",
                outline=NAVY)
    d.text((x + 216, y + 13), "7 / 28", font=F_SANS_B(9), fill=NAVY,
           anchor="mm")
    for i, col in enumerate(("#ff9933", "#f7f2e7", "#138808")):
        d.rectangle([x, y + 46 + i * 2, x + 241, y + 47 + i * 2], fill=col)


def scene_australia(d, x, y):
    d.rectangle([x, y, x + 241, y + 51], fill="#fde8c8")
    d.ellipse([x + 8, y + 4, x + 38, y + 34], fill="#ff7a1a",
              outline="#e85d04")
    d.rectangle([x + 66, y + 10, x + 72, y + 36], fill="#c22a2a")
    d.ellipse([x + 62, y + 34, x + 76, y + 48], fill="#c22a2a")
    d.text((x + 82, y + 18), "46\u00b0", font=F_SANS_B(13), fill="#c22a2a")
    d.rectangle([x, y + 40, x + 241, y + 51], fill="#a34d2a")
    d.polygon([(x + 150, y + 40), (x + 156, y + 26), (x + 162, y + 40)],
              fill="#ff7a1a")
    d.polygon([(x + 153, y + 40), (x + 156, y + 30), (x + 159, y + 40)],
              fill="#ffd23e")
    d.rectangle([x + 196, y + 18, x + 200, y + 40], fill="#2e5d33")
    d.ellipse([x + 186, y + 8, x + 210, y + 22], fill="#2e5d33")
    d.ellipse([x + 196, y + 2, x + 216, y + 16], fill="#3a7a3e")


def scene_china(d, x, y):
    d.rectangle([x, y, x + 241, y + 51], fill="#0a0f1e")
    for sx, sy in ((12, 6), (40, 14), (90, 8), (130, 18), (170, 6)):
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill="white")
    d.rectangle([x + 176, y + 10, x + 206, y + 22], fill="#9aa0a8",
                outline="#d7dce2")
    d.rectangle([x + 156, y + 13, x + 176, y + 19], fill="#2a6fc2")
    d.rectangle([x + 206, y + 13, x + 226, y + 19], fill="#2a6fc2")
    for i in range(0, 200, 8):
        px = x + 20 + i
        py = y + 40 - int(14 * (1 - ((i - 100) / 100) ** 2))
        d.ellipse([px, py, px + 2, py + 2], fill="white")
    d.polygon([(x + 48, y + 30), (x + 62, y + 26), (x + 66, y + 30),
               (x + 62, y + 34)], fill="#c8ccd2")
    d.polygon([(x + 40, y + 32), (x + 48, y + 30), (x + 48, y + 34),
               (x + 40, y + 36)], fill="#ff7a1a")
    d.polygon([(x + 34, y + 31), (x + 40, y + 30), (x + 40, y + 35),
               (x + 34, y + 36)], fill="#ffd23e")
    d.pieslice([x + 60, y + 38, x + 182, y + 90], 180, 360, fill="#2a6fc2")


def scene_ai(d, x, y):
    d.rectangle([x, y, x + 241, y + 51], fill="#101a33")
    for tx in (16, 30, 196, 210):
        d.line([x + tx, y + 12, x + tx, y + 40], fill="#35c8d8", width=1)
        d.ellipse([x + tx - 2, y + 10, x + tx + 2, y + 14], fill="#35c8d8")
        d.ellipse([x + tx - 2, y + 38, x + tx + 2, y + 42], fill="#35c8d8")
    d.text((x + 52, y + 10), "01", font=F_SANS_B(8), fill="#35c8d8")
    d.text((x + 178, y + 36), "01", font=F_SANS_B(8), fill="#35c8d8")
    d.arc([x + 104, y + 8, x + 138, y + 30], 180, 360, fill="#ffd23e",
          width=4)
    d.rectangle([x + 98, y + 24, x + 144, y + 46], fill="#ffd23e",
                outline="#b8860b")
    d.line([x + 121, y + 24, x + 116, y + 31, x + 124, y + 36, x + 118,
            y + 46], fill=RED, width=2)
    d.ellipse([x + 117, y + 30, x + 125, y + 38], fill=INK)


def scene_modi(d, x, y):
    d.rectangle([x, y, x + 241, y + 51], fill="#dfe9f2")
    d.rectangle([x + 104, y + 14, x + 138, y + 51], fill="#8a97a3")
    d.polygon([(x + 104, y + 14), (x + 121, y + 2), (x + 138, y + 14)],
              fill="#8a97a3")
    d.line([x + 40, y + 6, x + 40, y + 48], fill=INK, width=2)
    d.line([x + 200, y + 6, x + 200, y + 48], fill=INK, width=2)
    for i, col in enumerate(("#ff9933", "#f7f2e7", "#138808")):
        d.rectangle([x + 42, y + 8 + i * 7, x + 78, y + 14 + i * 7], fill=col)
    d.ellipse([x + 56, y + 13, x + 62, y + 19], fill=NAVY)
    for i, col in enumerate((RED, "#f7f2e7", RED)):
        d.rectangle([x + 162, y + 8 + i * 7, x + 198, y + 14 + i * 7],
                    fill=col)
    d.ellipse([x + 176, y + 12, x + 184, y + 20], fill=RED)
    d.rectangle([x + 148, y + 36, x + 196, y + 48], fill="white",
                outline=NAVY)
    d.text((x + 172, y + 42), "11\u201312 DEC", font=F_SANS_B(8), fill=NAVY,
           anchor="mm")


def scene_f1(d, x, y):
    d.rectangle([x, y, x + 241, y + 51], fill="#20242c")
    for wx in range(0, 242, 24):
        d.rectangle([x + wx, y + 40, x + wx + 12, y + 43], fill="white")
    d.polygon([(x + 60, y + 40), (x + 74, y + 30), (x + 150, y + 30),
               (x + 168, y + 40)], fill="#c22a2a")
    d.rectangle([x + 66, y + 24, x + 104, y + 31], fill="#c22a2a")
    d.rectangle([x + 152, y + 20, x + 158, y + 31], fill="#c22a2a")
    d.rectangle([x + 146, y + 16, x + 158, y + 21], fill="#c22a2a")
    d.rectangle([x + 76, y + 26, x + 96, y + 31], fill="#7ec3e8")
    for wx in (72, 100, 132, 154):
        d.ellipse([x + wx, y + 38, x + wx + 10, y + 48], fill="#101418",
                  outline="#555a60")
    d.ellipse([x + 110, y + 31, x + 124, y + 45], fill="white",
              outline=INK)
    d.text((x + 117, y + 38), "7", font=F_SANS_B(9), fill=INK, anchor="mm")
    d.rectangle([x + 36, y + 8, x + 62, y + 22], fill="white", outline=INK)
    d.text((x + 49, y + 15), "P1", font=F_SANS_B(11), fill=INK, anchor="mm")
    d.line([x + 216, y + 8, x + 216, y + 40], fill="white", width=2)
    for r in range(2):
        for c in range(2):
            if (r + c) % 2 == 0:
                d.rectangle([x + 218 + c * 7, y + 8 + r * 7, x + 224 + c * 7,
                             y + 14 + r * 7], fill="#101418")
            else:
                d.rectangle([x + 218 + c * 7, y + 8 + r * 7, x + 224 + c * 7,
                             y + 14 + r * 7], fill="white")


def scene_beirut(d, x, y):
    d.rectangle([x, y, x + 241, y + 51], fill="#6b5b73")
    d.rectangle([x + 4, y + 10, x + 44, y + 44], fill="#3a3340")
    d.rectangle([x + 198, y + 6, x + 238, y + 44], fill="#3a3340")
    for wx, wy in ((10, 16), (26, 24), (204, 12), (220, 22), (230, 32)):
        d.rectangle([x + wx, y + wy, x + wx + 4, y + wy + 5], fill="#ffd76a")
    for fx in (84, 98, 112, 126, 140):
        d.ellipse([x + fx, y + 24, x + fx + 6, y + 30], fill="#241f28")
        d.rectangle([x + fx + 1, y + 30, x + fx + 5, y + 44], fill="#241f28")
    d.rectangle([x + 88, y + 14, x + 104, y + 24], fill="#ffd23e",
                outline=INK)
    d.rectangle([x + 128, y + 16, x + 144, y + 26], fill="white",
                outline=INK)
    d.line([x + 96, y + 24, x + 96, y + 30], fill=INK, width=1)
    d.line([x + 136, y + 26, x + 136, y + 30], fill=INK, width=1)
    d.rectangle([x, y + 44, x + 241, y + 51], fill="#4a4030")
    d.ellipse([x + 168, y + 36, x + 184, y + 44], fill="#1a1a1a")
    d.polygon([(x + 172, y + 36), (x + 176, y + 26), (x + 180, y + 36)],
              fill="#ff7a1a")
    d.polygon([(x + 174, y + 36), (x + 176, y + 30), (x + 178, y + 36)],
              fill="#ffd23e")
    d.line([x + 176, y + 26, x + 178, y + 14], fill="#9aa0a8", width=2)
    d.ellipse([x + 162, y + 44, x + 192, y + 50], fill="#ff7a1a")


def scene_machado(d, x, y):
    d.rectangle([x, y, x + 241, y + 51], fill="#e8c39a")
    d.ellipse([x + 12, y + 4, x + 34, y + 26], fill="#f2d8b0")
    # white basilica, centre-right, dome + cross + arched doorway
    d.rectangle([x + 128, y + 18, x + 196, y + 40], fill="white",
                outline="#8a7a5c")
    d.pieslice([x + 148, y + 2, x + 176, y + 20], 180, 360, fill="white",
               outline="#8a7a5c")
    d.line([x + 162, y + 0, x + 162, y + 6], fill="#8a7a5c", width=2)
    d.line([x + 158, y + 3, x + 166, y + 3], fill="#8a7a5c", width=2)
    d.pieslice([x + 156, y + 28, x + 168, y + 40], 180, 360, fill="#c9b18a")
    # road band + centre line
    d.rectangle([x, y + 40, x + 241, y + 51], fill="#6a6a6a")
    for wx in range(6, 242, 26):
        d.rectangle([x + wx, y + 45, x + wx + 12, y + 47], fill="white")
    # two cars on the road
    d.rectangle([x + 30, y + 30, x + 78, y + 42], fill="#2a2e38")
    d.rectangle([x + 38, y + 24, x + 68, y + 31], fill="#2a2e38")
    d.rectangle([x + 44, y + 26, x + 62, y + 31], fill="#7ec3e8")
    d.rectangle([x + 84, y + 30, x + 122, y + 42], fill="white",
                outline=INK)
    d.rectangle([x + 90, y + 24, x + 112, y + 31], fill="white",
                outline=INK)
    d.rectangle([x + 94, y + 26, x + 108, y + 31], fill="#7ec3e8")
    for wx in (34, 66, 88, 110):
        d.ellipse([x + wx, y + 40, x + wx + 8, y + 48], fill="#101418")
    # three small red figures at the far left edge
    for fx in (4, 12, 20):
        d.ellipse([x + fx, y + 30, x + fx + 4, y + 34], fill="#b01e24")
        d.rectangle([x + fx, y + 34, x + fx + 4, y + 42], fill="#b01e24")
    # stones mid-air above the cars + dust puffs
    for sx, sy in ((86, 18), (96, 14), (106, 20), (116, 15)):
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill="#5a5a5a")
    d.ellipse([x + 124, y + 36, x + 132, y + 41], fill="#e8dcc8")
    d.ellipse([x + 130, y + 38, x + 136, y + 42], fill="#e8dcc8")


LEAD_SCENES = {1: scene_hormuz, 2: scene_israel, 3: scene_azores,
               4: scene_gambia}
MID_SCENES = {5: scene_india, 6: scene_australia, 7: scene_china,
              8: scene_ai, 9: scene_modi, 10: scene_f1, 11: scene_beirut,
              12: scene_machado}


def draw_pill(d, x, y, label, size=9, h=13):
    f = F_SANS_B(size)
    w = int(f.getlength(label)) + 10
    d.rounded_rectangle([x, y, x + w, y + h], radius=3,
                        fill=PILL_COLORS[label])
    d.text((x + w / 2, y + h / 2), label, font=f, fill="white", anchor="mm")
    return w

# ---------------------------------------------------------------- assembly
def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # top rule strip
    d.rectangle([0, 0, W - 1, 17], fill=NAVY)
    strip_txt = ("THE WORLD ON ONE PAGE \u00b7 EVERY ITEM DATED \u00b7 NEWS OF "
                 "SUNDAY, IN ANY TIME ZONE")
    fit(strip_txt, F_SANS_B(10), W - 20, "top strip")
    d.text((W / 2, 4), strip_txt, font=F_SANS_B(10), fill="white",
           anchor="ma")

    # masthead
    title = "Sunday 6 December 2026"
    fit(title, F_SERIF_B(52), 780, "masthead title")
    d.text((10, 20), title, font=F_SERIF_B(52), fill=INK, anchor="la")
    d.rectangle([800, 18, 1014, 84], fill=NAVY)
    d.text((907, 30), "33 DATED STORIES", font=F_SANS_B(19), fill="white",
           anchor="ma")
    d.text((907, 58), "6 CONTINENTS \u00b7 10 FIELDS", font=F_SANS(11),
           fill="white", anchor="ma")

    # subline
    sub = ("Iran claims five tankers ablaze \u00b7 Eisenkot\u2019s midnight "
           "deadline \u00b7 Azores floods \u00b7 Gambia counts its marbles")
    fit(sub, F_SERIF_B(14), 1004, "subline")
    d.text((W / 2, 86), sub, font=F_SERIF_B(14), fill=INK, anchor="ma")

    # numbers strip (y 102-148, separate row from the timeline)
    d.rectangle([10, 102, 1014, 148], fill=NAVY)
    cell_w = (1014 - 10) / 6
    for i, (big, cap) in enumerate(NUMBERS):
        cx = 10 + i * cell_w
        if i:
            d.line([cx, 106, cx, 144], fill=CREAM, width=1)
        fit(big, F_SERIF_B(24), cell_w - 12, f"strip number {big!r}")
        fit(cap, F_SANS(10), cell_w - 12, f"strip caption {cap!r}")
        d.text((cx + 8, 107), big, font=F_SERIF_B(24), fill="white",
               anchor="la")
        d.text((cx + 8, 136), cap, font=F_SANS(10), fill=CREAM, anchor="la")
    assert 10 + 6 * cell_w == 1014

    # timeline band (y 148-174, its own row, no overlap with the strip)
    d.rectangle([10, 148, 1014, 174], fill=CREAM)
    d.line([10, 148, 1014, 148], fill=INK, width=1)
    d.line([10, 173, 1014, 173], fill=INK, width=1)
    d.text((10, 157), "SUNDAY IN UTC", font=F_SANS_B(11), fill=NAVY,
           anchor="la")
    beat_w = (1014 - 112) / 6
    for i, (t, txt) in enumerate(TIMELINE):
        bx = 112 + i * beat_w
        tw = F_SANS_B(11).getlength(t)
        xw = F_SANS(10.5).getlength(txt)
        assert tw + 4 + xw <= beat_w, f"timeline beat {t} {txt!r} too wide"
        d.text((bx, 157), t, font=F_SANS_B(11), fill=RED, anchor="la")
        d.text((bx + tw + 4, 157), txt, font=F_SANS(10.5), fill=INK,
               anchor="la")

    # leads
    for i, lead in enumerate(LEADS):
        x = 10 + i * 252
        LEAD_SCENES[lead.num](d, x, 174)
        d.text((x, 282), lead.kicker, font=F_SANS_B(10.5), fill=RED,
               anchor="la")
        fit(lead.kicker, F_SANS_B(10.5), 242, "lead kicker")
        hl = wrap(lead.headline, F_SERIF_B(17), 242)
        assert len(hl) <= 3, f"lead {lead.num} headline {len(hl)} lines"
        hy = 296
        for ln in hl:
            d.text((x, hy), ln, font=F_SERIF_B(17), fill=INK, anchor="la")
            hy += 20
        dk = wrap(lead.deck, F_SANS(11), 242)
        assert len(dk) <= 4, f"lead {lead.num} deck {len(dk)} lines"
        dy = hy + 4
        for ln in dk:
            d.text((x, dy), ln, font=F_SANS(11), fill=INK, anchor="la")
            dy += 14
        wy = dy + 6
        d.text((x, wy), "WHY IT MATTERS", font=F_SANS_B(9), fill=RED,
               anchor="la")
        wl = wrap(lead.why, F_SANS(10.5), 242)
        assert len(wl) <= 2, f"lead {lead.num} why {len(wl)} lines"
        wy += 13
        for ln in wl:
            d.text((x, wy), ln, font=F_SANS(10.5), fill=INK, anchor="la")
            wy += 13
        assert wy <= 460, f"lead {lead.num} content ends y={wy}"
        pw = draw_pill(d, x, 462, lead.pill, size=9, h=13)
        d.text((x + pw + 6, 464), lead.source, font=F_SANS(9), fill=GREY,
               anchor="la")
    assert 766 + 242 <= 1014

    # mids header
    d.text((10, 481), "MORE ON SUNDAY \u2014 8 MORE STORIES",
           font=F_SANS_B(12), fill=NAVY, anchor="la")

    # mids
    for i, mid in enumerate(MIDS):
        cx = 10 + (i % 4) * 252
        ry = 496 + (i // 4) * 128
        MID_SCENES[mid.num](d, cx, ry)
        d.ellipse([cx + 2, ry + 2, cx + 22, ry + 22], fill=NAVY)
        d.text((cx + 12, ry + 12), str(mid.num), font=F_SANS_B(11),
               fill="white", anchor="mm")
        fit(mid.kicker, F_SANS_B(9.5), 242, "mid kicker")
        d.text((cx, ry + 56), mid.kicker, font=F_SANS_B(9.5), fill=RED,
               anchor="la")
        fit(mid.headline, F_SANS_B(12.5), 242, "mid headline")
        d.text((cx, ry + 70), mid.headline, font=F_SANS_B(12.5), fill=INK,
               anchor="la")
        dl = wrap(mid.deck, F_SANS(10.5), 242)
        assert len(dl) <= 2, f"mid {mid.num} deck {len(dl)} lines"
        dy = ry + 84
        for ln in dl:
            d.text((cx, dy), ln, font=F_SANS(10.5), fill=INK, anchor="la")
            dy += 13
        assert dy <= ry + 110, f"mid {mid.num} deck ends y={dy - ry}"
        pw = draw_pill(d, cx, ry + 111, mid.pill, size=8, h=11)
        d.text((cx + pw + 5, ry + 112), mid.source, font=F_SANS(8.5),
               fill=GREY, anchor="la")
    assert 10 + 3 * 252 + 242 <= 1014

    # map panel
    d.text((10, 754), "WHERE SUNDAY HAPPENED \u2014 pins = story nos.",
           font=F_SANS_B(11), fill=NAVY, anchor="la")
    d.rectangle([14, 774, 332, 930], fill=SEA)
    for region, pts in POLYS:
        d.polygon([_proj(lon, lat) for lon, lat in pts],
                  fill=CONTINENTS[region], outline="#8a7a5c")
    _check_pins(PINS, 12, "map")
    for n, (px, py) in sorted(PINS.items()):
        assert 14 <= px <= 332 and 774 <= py <= 930, f"pin {n} off map"
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=NAVY)
        d.text((px, py), str(n), font=F_SANS_B(9), fill="white", anchor="mm")
    # Middle East zoom inset
    d.rectangle([178, 856, 288, 928], fill="white", outline=RED, width=2)
    d.text((183, 860), "MIDDLE EAST ZOOM", font=F_SANS_B(8), fill=NAVY,
           anchor="la")
    d.rectangle([182, 870, 284, 924], fill=SEA)
    d.polygon([(182 + (lon - 25) / 40 * 102, 870 + (42 - lat) / 30 * 56)
               for lon, lat in ARABIA], fill="#d3b98a", outline="#8a7a5c")
    d.polygon([(182 + (lon - 25) / 40 * 102, 870 + (42 - lat) / 30 * 56)
               for lon, lat in LEVANT], fill="#b9c4a3", outline="#8a7a5c")
    _check_pins(ZOOM_PINS, 14, "zoom")
    for n, (px, py) in sorted(ZOOM_PINS.items()):
        assert 178 <= px <= 288 and 856 <= py <= 928, f"zoom pin {n} off inset"
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=NAVY)
        d.text((px, py), str(n), font=F_SANS_B(8), fill="white", anchor="mm")

    # briefs panel
    d.text((346, 754), "ALSO ON SUNDAY 6 DECEMBER \u2014 21 MORE STORIES",
           font=F_SANS_B(11), fill=NAVY, anchor="la")
    for i, b in enumerate(BRIEFS):
        col = 0 if i < 11 else 1
        row = i if i < 11 else i - 11
        bx = 346 + col * 338
        by = 772 + row * 15
        head = b.place + " \u2014 "
        hw = F_SANS_B(10).getlength(head)
        tw = F_SANS(10).getlength(b.text)
        gw = F_SANS_B(8.5).getlength(b.tag)
        assert hw + tw + gw + 6 <= 330, f"brief {i + 13} too wide"
        d.text((bx, by), head, font=F_SANS_B(10), fill=INK, anchor="la")
        d.text((bx + hw, by), b.text, font=F_SANS(10), fill=INK, anchor="la")
        d.text((bx + 330, by), b.tag, font=F_SANS_B(8.5), fill=GREY,
               anchor="ra")

    # DATE CHECK
    d.rectangle([10, 934, 1014, 984], fill="white", outline=RED, width=2)
    d.text((20, 944), "DATE CHECK", font=F_SANS_B(11), fill=RED, anchor="la")
    dc = wrap(DATE_CHECK, F_SANS(11), 884)
    assert len(dc) <= 3, f"date check {len(dc)} lines"
    dy = 940
    for ln in dc:
        d.text((120, dy), ln, font=F_SANS(11), fill=INK, anchor="la")
        dy += 15
    assert dy - 15 + 12 <= 982, f"date check bottom y={dy - 3}"

    # footer
    fl = wrap(FOOTER, F_SANS(9.5), 1004)
    assert len(fl) <= 3, f"footer {len(fl)} lines"
    fy = 984
    for ln in fl:
        d.text((10, fy), ln, font=F_SANS(9.5), fill=GREY, anchor="la")
        fy += 10
    assert fy <= 1014, f"layout ends y={fy}"
    return img


def main():
    img = draw()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
